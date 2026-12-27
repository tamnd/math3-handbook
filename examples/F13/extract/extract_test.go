package extract

import (
	"math/rand/v2"
	"slices"
	"testing"
)

var f = Var("f", Arrow(Nat, Nat))

// table is the function with the given values at the start and rest after them.
func table(rest int, vs ...int) func(int) int {
	return func(n int) int {
		if n < len(vs) {
			return vs[n]
		}
		return rest
	}
}

func randomTable(r *rand.Rand, size, top int) func(int) int {
	vs := make([]int, size)
	for i := range vs {
		vs[i] = r.IntN(top)
	}
	return table(r.IntN(top), vs...)
}

func numbers(t *testing.T, ws []*Term, e *Env, args ...Value) []int {
	t.Helper()
	var out []int
	for _, w := range ws {
		out = append(out, Call(Eval(w, e), args...).(int))
	}
	return out
}

// The term of the first proof, on 5, 3, 2, 2 and on random functions.
func TestNoDescent(t *testing.T) {
	d := NoDescent(f)
	ws := Witnesses(d, nil)
	if len(ws) != 1 {
		t.Fatalf("%d witnesses, want 1", len(ws))
	}
	fs := table(2, 5, 3, 2, 2)
	if got := numbers(t, ws, (*Env)(nil).With("f", Fun(fs))); got[0] != 2 {
		t.Errorf("place %d, want 2", got[0])
	}
	far := func(n int) int {
		if n == 1000 {
			return 0
		}
		return fs(n)
	}
	if got := numbers(t, ws, (*Env)(nil).With("f", Fun(far))); got[0] != 2 {
		t.Errorf("place %d, want 2 also when f(1000) = 0", got[0])
	}
	r := rand.New(rand.NewPCG(1, 7))
	for range 300 {
		g := randomTable(r, 12, 12)
		i := numbers(t, ws, (*Env)(nil).With("f", Fun(g)))[0]
		if g(i) > g(i+1) || i > g(0) || i != Walk(g, func(n int) int { return n + 1 }) {
			t.Errorf("place %d is wrong", i)
		}
	}
}

// The term N(f, K) of the proof that a smallest value exists is the walk.
func TestMinimum(t *testing.T) {
	ws := Witnesses(Minimum(f), nil)
	if len(ws) != 1 {
		t.Fatalf("%d witnesses, want 1", len(ws))
	}
	r := rand.New(rand.NewPCG(2, 7))
	for range 300 {
		g, K := randomTable(r, 15, 12), randomTable(r, 15, 15)
		n := numbers(t, ws, (*Env)(nil).With("f", Fun(g)), Fun(K))[0]
		if n != Walk(g, K) || g(n) > g(K(n)) {
			t.Errorf("place %d, the walk finds %d", n, Walk(g, K))
		}
	}
}

// After steps of the calculus the term of Minimum is the one in the text.
func TestMinimumTerm(t *testing.T) {
	K, m, p, n := Var("K", Arrow(Nat, Nat)), Var("m", Nat), Var("p", Arrow(Nat, Nat)), Var("n", Nat)
	fall := Chi(Not(LessEq(Ap(f, n), Ap(f, Ap(K, n)))))
	want := Lam(K, Ap(R(Arrow(Nat, Nat), Lam(n, n),
		Lam(m, Lam(p, Lam(n, If(Nat, fall, n, Ap(p, Ap(K, n)))))), Ap(f, O)), O))
	got := Witnesses(Minimum(f), nil)[0]
	if !sameTerm(normal(got), normal(want), nil) {
		t.Errorf("the extracted term is not the term of the text")
	}
	// NoDescent applies it to K = \n. S n.
	place := Witnesses(NoDescent(f), nil)[0]
	if !sameTerm(normal(place), normal(Ap(want, Lam(n, S(n)))), nil) {
		t.Errorf("NoDescent does not use the term with the successor")
	}
}

// normal does beta-steps, eta-steps and steps of the recursor.
func normal(t *Term) *Term {
	switch t.Kind {
	case Variable, Zero:
		return t
	case Succ:
		return S(normal(t.A))
	case Lambda:
		a := normal(t.A)
		if a.Kind == Apply && a.B.Kind == Variable && a.B.Name == t.Name && !occurs(a.A, t.Name) {
			return a.A
		}
		return Lam(Var(t.Name, t.Type), a)
	case Apply:
		g, a := normal(t.A), normal(t.B)
		if g.Kind == Lambda {
			return normal(Replace(g.A, g.Name, a))
		}
		return Ap(g, a)
	}
	switch n := normal(t.C); n.Kind {
	case Zero:
		return normal(t.A)
	case Succ:
		return normal(Ap(t.B, n.A, R(t.Type, t.A, t.B, n.A)))
	default:
		return R(t.Type, normal(t.A), normal(t.B), n)
	}
}

func occurs(t *Term, x string) bool {
	if t == nil {
		return false
	}
	return t.Kind == Variable && t.Name == x || occurs(t.A, x) || occurs(t.B, x) || occurs(t.C, x)
}

// Even or odd: side, half for even x, half for odd x.
func TestEvenOdd(t *testing.T) {
	ws := Witnesses(EvenOdd(), nil)
	for x := range 60 {
		want := []int{x % 2, x / 2, 0}
		if x%2 == 1 {
			want = []int{1, 0, x / 2}
		}
		if got := numbers(t, ws, nil, x); !slices.Equal(got, want) {
			t.Errorf("x = %d: %v, want %v", x, got, want)
		}
	}
}

func TestDivision(t *testing.T) {
	b := Var("b", Nat)
	ws := Witnesses(Division(b), nil)
	for x := range 40 {
		for c := range 9 {
			got := numbers(t, ws, (*Env)(nil).With("b", c), x)
			if want := []int{x / (c + 1), x % (c + 1)}; !slices.Equal(got, want) {
				t.Errorf("%d divided by %d: %v, want %v", x, c+1, got, want)
			}
		}
	}
}

func proofs() map[string]*Deriv {
	return map[string]*Deriv{
		"minimum": Minimum(f), "descent": NoDescent(f), "even": EvenOdd(), "division": Division(Var("b", Nat)),
	}
}

func freeVars(g *Formula, found map[string]*Type) {
	var term func(t *Term, bound []string)
	term = func(t *Term, bound []string) {
		if t == nil {
			return
		}
		if t.Kind == Variable && !slices.Contains(bound, t.Name) {
			found[t.Name] = t.Type
		}
		if t.Kind == Lambda {
			bound = append(slices.Clone(bound), t.Name)
		}
		term(t.A, bound)
		term(t.B, bound)
		term(t.C, bound)
	}
	term(g.S, nil)
	term(g.T, nil)
	if g.A != nil {
		freeVars(g.A, found)
	}
	if g.B != nil {
		freeVars(g.B, found)
	}
}

// Each leaf without quantifiers holds for random values of its variables.
func TestLeaves(t *testing.T) {
	r := rand.New(rand.NewPCG(3, 7))
	total := 0
	for name, d := range proofs() {
		for _, leaf := range Leaves(d) {
			total++
			vs := map[string]*Type{}
			freeVars(leaf, vs)
			for range 200 {
				var e *Env
				for x, ty := range vs {
					if ty.Arg == nil {
						e = e.With(x, r.IntN(6))
					} else {
						e = e.With(x, Fun(randomTable(r, 6, 6)))
					}
				}
				if !Holds(leaf, e) {
					t.Fatalf("%s: a leaf is false", name)
				}
			}
		}
	}
	if total != 13 {
		t.Errorf("%d leaves, want 13", total)
	}
}

// For the conclusion A of each proof, A_D(t, x) holds for random challenges x
// of level at most 1.
func TestMatrix(t *testing.T) {
	r := rand.New(rand.NewPCG(4, 7))
	for name, d := range proofs() {
		ws := Witnesses(d, nil)
		wit, chal := Types(d.End)
		if len(ws) != len(wit) {
			t.Fatalf("%s: %d terms for %d witnesses", name, len(ws), len(wit))
		}
		xs := vars("x", chal)
		g := Matrix(d.End, ws, xs)
		for range 60 {
			e := (*Env)(nil).With("f", Fun(randomTable(r, 8, 6))).With("b", r.IntN(6))
			for i, x := range xs {
				if chal[i].Arg == nil {
					e = e.With(x.Name, r.IntN(9))
				} else {
					e = e.With(x.Name, Fun(randomTable(r, 8, 8)))
				}
			}
			if !Holds(g, e) {
				t.Errorf("%s: the witness fails", name)
			}
		}
	}
}

// The falling sequence 1, 9/10, ..., 0 with k = 10: the extracted term gives
// the place n with a(n) - a(n + g(n)) < 1/10.
func TestMetastable(t *testing.T) {
	ws := Witnesses(Minimum(f), nil)
	place := func(k int, tenths func(int) int, g func(int) int) int {
		floor := func(n int) int { return tenths(n) * k / 10 }
		return numbers(t, ws, (*Env)(nil).With("f", Fun(floor)), Fun(func(n int) int { return n + g(n) }))[0]
	}
	one := func(int) int { return 1 }
	double := func(n int) int { return n + 1 }
	line := func(n int) int { return max(0, 10-n) }
	late := func(n int) int { return max(0, min(10, 25-n)) }
	for _, c := range []struct {
		a, g    func(int) int
		k, want int
	}{{line, one, 10, 10}, {line, one, 5, 1}, {late, one, 10, 0}, {late, double, 10, 0}, {line, double, 10, 15}} {
		if got := place(c.k, c.a, c.g); got != c.want {
			t.Errorf("place %d, want %d", got, c.want)
		}
	}
}

// For random falling sequences the place is at most h(h(...h(0))), k times,
// with h(n) = n + g(n), and the sequence falls there by less than 1/k.
func TestBound(t *testing.T) {
	r := rand.New(rand.NewPCG(5, 7))
	ws := Witnesses(Minimum(f), nil)
	for range 200 {
		k := 1 + r.IntN(8)
		a := make([]int, 40) // a falling sequence of numbers a(n)/1000
		v := 1000
		for i := range a {
			a[i] = v
			v -= r.IntN(1 + min(v, 200))
		}
		g := randomTable(r, 10, 5)
		h := func(n int) int { return n + g(n) }
		an := func(n int) int { return a[min(n, len(a)-1)] }
		floor := func(n int) int { return an(n) * k / 1000 }
		n := numbers(t, ws, (*Env)(nil).With("f", Fun(floor)), Fun(h))[0]
		bound := 0
		for range k {
			bound = h(bound)
		}
		if n > bound || (an(n)-an(h(n)))*k >= 1000 {
			t.Errorf("k = %d: place %d, bound %d", k, n, bound)
		}
	}
}

// The numbers of the examples in Sections 7.1, 7.4 and 7.6.
func TestSmallExamples(t *testing.T) {
	succ := func(n int) int { return n + 1 }
	if got := Walk(func(n int) int { return max(4-n, 0) * max(4-n, 0) }, succ); got != 4 {
		t.Errorf("squares: %d", got)
	}
	if got := Walk(table(4, 7, 6, 9, 4, 8, 8, 8, 4), func(n int) int { return 2*n + 1 }); got != 3 {
		t.Errorf("walk with 2i + 1: %d", got)
	}
	chain := func(n int) []int {
		out := []int{n}
		for d := n; ; {
			e := d - 1
			for e >= 2 && d%e != 0 {
				e--
			}
			if e < 2 {
				return out
			}
			out, d = append(out, e), e
		}
	}
	if got := chain(60); !slices.Equal(got, []int{60, 30, 15, 5}) {
		t.Errorf("divisors of 60: %v", got)
	}
	if got := chain(84); !slices.Equal(got, []int{84, 42, 21, 7}) {
		t.Errorf("divisors of 84: %v", got)
	}
	b := table(0, 0, 3, 1, 5, 2)
	if b(1+1) > 1 || b(0+1) <= 0 {
		t.Error("bounded: b = 1 passes the test and b = 0 does not")
	}
}

// Terms of the exercises: F_2, and the Ackermann function of F7.
func TestTerms(t *testing.T) {
	n, k, r := Var("n", Nat), Var("k", Nat), Var("r", Nat)
	g := Var("g", Arrow(Nat, Nat))
	n1 := Arrow(Nat, Nat)
	next := Lam(g, Lam(n, R(Nat, n, Lam(k, Lam(r, Ap(g, r))), S(n))))
	hier := func(m *Term) *Term { return R(n1, Lam(n, S(n)), Lam(k, next), m) }
	for i, want := range []int{1, 7, 23, 63} {
		if got := Eval(Ap(hier(Num(2)), Num(i)), nil); got != want {
			t.Errorf("F_2(%d) = %v, want %d", i, got, want)
		}
	}
	ackNext := Lam(g, Lam(n, R(Nat, Ap(g, Num(1)), Lam(k, Lam(r, Ap(g, r))), n)))
	m := Var("m", Nat)
	ack := Lam(m, R(n1, Lam(n, S(n)), Lam(k, ackNext), m))
	for _, c := range [][3]int{{1, 3, 5}, {2, 3, 9}, {3, 3, 61}} {
		if got := Eval(Ap(ack, Num(c[0]), Num(c[1])), nil); got != c[2] {
			t.Errorf("ack%v = %v", c, got)
		}
	}
	for _, c := range []struct {
		t     *Type
		level int
		s     string
	}{
		{n1, 1, "N -> N"}, {Arrow(n1, Nat), 2, "(N -> N) -> N"},
		{Arrow(n1, n1), 2, "(N -> N) -> N -> N"}, {Arrow(Arrow(n1, Nat), Nat), 3, "((N -> N) -> N) -> N"},
	} {
		if c.t.Level() != c.level || c.t.String() != c.s {
			t.Errorf("%s has level %d", c.t, c.t.Level())
		}
	}
}

// Each rule that discharges an assumption stops if the formula is wrong. The
// last four derivations break the condition on a variable.
func TestWrongAssumption(t *testing.T) {
	x, y := newVar("x", Nat), newVar("y", Nat)
	good, bad := Equal(O, O), Equal(O, S(O))
	some := Witness(Exists(y, Equal(y, O)), O, ByFact(good))
	for name, build := range map[string]func(){
		"suppose":      func() { Suppose("h", good, Assume("h", bad)) },
		"either left":  func() { Either(Left(ByFact(good), good), "h", Assume("h", bad), "k", ByFact(bad)) },
		"either right": func() { Either(Left(ByFact(good), good), "h", ByFact(bad), "k", Assume("k", bad)) },
		"take":         func() { Take(some, x, "h", Assume("h", Equal(x, S(O)))) },
		"induct":       func() { Induct(Equal(x, O), x, ByFact(good), "h", Assume("h", Equal(S(x), O)), O) },
		"gen":          func() { Suppose("h", Equal(x, O), Gen(x, Assume("h", Equal(x, O)))) },
		"take end":     func() { Take(some, x, "h", Assume("h", Equal(x, O))) },
		"take premise": func() {
			next := Witness(Exists(y, Equal(y, S(x))), S(x), ByFact(Equal(S(x), S(x))))
			Take(next, x, "h", Use(ByFact(Not(Equal(x, S(x)))), Assume("h", Equal(x, S(x)))))
		},
		"induct open": func() {
			gx := Equal(Ap(f, x), O)
			step := Use(ByFact(Then(gx, Equal(Ap(f, S(x)), O))), Assume("k", gx))
			Suppose("k", gx, Induct(gx, x, ByFact(Equal(Ap(f, O), O)), "h", step, O))
		},
	} {
		func() {
			defer func() {
				if recover() == nil {
					t.Errorf("%s: a wrong assumption is accepted", name)
				}
			}()
			build()
		}()
	}
}

// The same name may stand for an assumption outside and inside an induction,
// and a step may leave its hypothesis unused.
func TestNames(t *testing.T) {
	x, y, k := newVar("x", Nat), newVar("y", Nat), newVar("k", Nat)
	all := Forall(k, Equal(Ap(f, k), O))
	three := Equal(Ap(f, Num(3)), O)
	d := Suppose("ih", all, Induct(three, x, At(Assume("ih", all), Num(3)), "ih", Assume("ih", three), Num(5)))
	if got := numbers(t, Witnesses(d, nil), (*Env)(nil).With("f", Fun(table(0)))); !slices.Equal(got, []int{3}) {
		t.Errorf("challenge %v, want 3", got)
	}
	some := func(t *Term) *Formula { return Exists(y, Equal(t, y)) }
	e := Induct(some(x), x, Witness(some(O), O, ByFact(Equal(O, O))), "ih",
		Witness(some(S(x)), S(x), ByFact(Equal(S(x), S(x)))), Num(5))
	if got := numbers(t, Witnesses(e, nil), nil); !slices.Equal(got, []int{5}) {
		t.Errorf("witness %v, want 5", got)
	}
	h := Assume("h", all)
	u := Suppose("h", all, At(Induct(all, x, h, "ih", h, Num(2)), Num(3)))
	g := (*Env)(nil).With("f", Fun(func(i int) int { return i / 3 }))
	if got := numbers(t, Witnesses(u, nil), g); !slices.Equal(got, []int{3}) {
		t.Errorf("challenge %v, want 3", got)
	}
}

// The variable of a rule and a free variable outside may have the same name.
func TestVariables(t *testing.T) {
	n, a, b, k := newVar("n", Nat), newVar("a", Nat), newVar("b", Nat), newVar("k", Nat)
	all := Forall(a, Forall(b, Equal(Add(a, b), O)))
	again := Gen(n, Gen(k, At(At(Assume("h", all), n), k)))
	d := At(Gen(n, Suppose("h", all, At(At(again, S(n)), n))), Num(4))
	if got := numbers(t, Witnesses(d, nil), nil); !slices.Equal(got, []int{5, 4}) {
		t.Errorf("challenge %v, want 5, 4", got)
	}
	// Take opens "there is a with a = 5" with the name n, also used outside.
	one := Forall(a, Equal(a, O))
	some := Witness(Exists(a, Equal(a, Num(5))), Num(5), ByFact(Equal(Num(5), Num(5))))
	in := Take(some, n, "c", Gen(k, At(Assume("h", one), k)))
	e := At(Gen(n, Suppose("h", one, At(in, n))), Num(4))
	if got := numbers(t, Witnesses(e, nil), nil); !slices.Equal(got, []int{4}) {
		t.Errorf("challenge %v, want 4", got)
	}
}
