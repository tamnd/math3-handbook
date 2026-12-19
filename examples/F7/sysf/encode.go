package sysf

import (
	"fmt"
	"strconv"

	"github.com/tamnd/math3-handbook/examples/F7/ulc"
)

// region sysf-encode-types
// BoolT, NatT, ProdT, SumT and ListT are the encodings of the data types:
//
//	Bool  = ∀X.X → X → X
//	Nat   = ∀X.(X → X) → X → X
//	A × B = ∀X.(A → B → X) → X
//	A + B = ∀X.(A → X) → (B → X) → X
//	List A = ∀X.(A → X → X) → X → X
//
// The bound X is renamed when it is free in A or B.
func BoolT() *Type { return All("X", Fn(TV("X"), Fn(TV("X"), TV("X")))) }
func NatT() *Type  { return All("X", Fn(Fn(TV("X"), TV("X")), Fn(TV("X"), TV("X")))) }

func ProdT(a, b *Type) *Type {
	x := bound(a, b)
	return All(x, Fn(Fn(a, Fn(b, TV(x))), TV(x)))
}

func SumT(a, b *Type) *Type {
	x := bound(a, b)
	return All(x, Fn(Fn(a, TV(x)), Fn(Fn(b, TV(x)), TV(x))))
}

func ListT(a *Type) *Type {
	x := bound(a, a)
	return All(x, Fn(Fn(a, Fn(TV(x), TV(x))), Fn(TV(x), TV(x))))
}

// endregion

func bound(a, b *Type) string {
	if !FTV("X", a) && !FTV("X", b) {
		return "X"
	}
	return fresh("X", func(z string) bool { return FTV(z, a) || FTV(z, b) })
}

// region sysf-encode
// Defs is the library of encodings. An entry may use the names before it.
var Defs = [][2]string{
	{"id", "ΛX.λx:X.x"},
	{"true", "ΛX.λx:X.λy:X.x"},
	{"false", "ΛX.λx:X.λy:X.y"},
	{"not", "λb:Bool.b [Bool] false true"},
	{"succ", "λn:Nat.ΛX.λf:X → X.λx:X.f (n [X] f x)"},
	{"add", "λm:Nat.λn:Nat.m [Nat] succ n"},
	{"mul", "λm:Nat.λn:Nat.m [Nat] (add n) 0"},
	{"iszero", "λn:Nat.n [Bool] (λb:Bool.false) true"},
	{"pair", "ΛA.ΛB.λa:A.λb:B.ΛX.λk:A → B → X.k a b"},
	{"fst", "ΛA.ΛB.λp:A × B.p [A] (λa:A.λb:B.a)"},
	{"snd", "ΛA.ΛB.λp:A × B.p [B] (λa:A.λb:B.b)"},
	{"inl", "ΛA.ΛB.λa:A.ΛX.λf:A → X.λg:B → X.f a"},
	{"inr", "ΛA.ΛB.λb:B.ΛX.λf:A → X.λg:B → X.g b"},
	{"case", "ΛA.ΛB.ΛC.λs:A + B.λf:A → C.λg:B → C.s [C] f g"},
	{"step", "λp:Nat × Nat.pair [Nat] [Nat] (snd [Nat] [Nat] p) (succ (snd [Nat] [Nat] p))"},
	{"pred", "λn:Nat.fst [Nat] [Nat] (n [Nat × Nat] step (pair [Nat] [Nat] 0 0))"},
	{"nil", "ΛA.ΛX.λc:A → X → X.λn:X.n"},
	{"cons", "ΛA.λh:A.λt:List A.ΛX.λc:A → X → X.λn:X.c h (t [X] c n)"},
	{"map", "ΛA.ΛB.λf:A → B.λl:List A.l [List B] (λa:A.λr:List B.cons [B] (f a) r) (nil [B])"},
	{"append", "ΛA.λk:List A.λl:List A.k [List A] (cons [A]) l"},
	{"rev", "ΛA.λl:List A.l [List A → List A] (λa:A.λk:List A → List A.λr:List A.k (cons [A] a r)) (λr:List A.r) (nil [A])"},
	{"twice", "ΛA.λl:List A.append [A] l l"},
	{"exfalso", "ΛA.λe:∀X.X.e [A]"},
}

// endregion

var defs = map[string]*Term{}

func init() {
	for _, d := range Defs {
		m, err := Parse(d[1])
		if err != nil {
			panic(fmt.Sprintf("%s: %v", d[0], err))
		}
		defs[d[0]] = &Term{Kind: Const, Name: d[0], M: m}
	}
}

// Lookup gives the term of a name of Defs or of a numeral.
func Lookup(x string) (*Term, bool) {
	if d, ok := defs[x]; ok {
		return d, true
	}
	if n, err := strconv.Atoi(x); err == nil && n >= 0 && n <= 1000 {
		return &Term{Kind: Const, Name: x, M: Numeral(n)}, true
	}
	return nil, false
}

// Numeral gives the Church numeral ΛX.λf:X → X.λx:X.f (f ... (f x)) with n
// copies of f.
func Numeral(n int) *Term {
	body := Va("x")
	for range n {
		body = Ap(Va("f"), body)
	}
	return TL("X", La("f", Fn(TV("X"), TV("X")), La("x", TV("X"), body)))
}

// DecodeNat reads n from the erased normal form λf.λx.f (... (f x)), and
// DecodeBool reads a Boolean from λx.λy.x or λx.λy.y.
func DecodeNat(m *ulc.Term) (int, bool) {
	if m.Kind != ulc.Lam || m.Body.Kind != ulc.Lam {
		return 0, false
	}
	n, b := 0, m.Body.Body
	for b.Kind == ulc.App && b.Fun.Kind == ulc.Var && b.Fun.Index == 1 {
		n, b = n+1, b.Arg
	}
	return n, b.Kind == ulc.Var && b.Index == 0
}

func DecodeBool(m *ulc.Term) (bool, bool) {
	if m.Kind != ulc.Lam || m.Body.Kind != ulc.Lam || m.Body.Body.Kind != ulc.Var {
		return false, false
	}
	return m.Body.Body.Index == 1, true
}
