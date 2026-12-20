package cic

// Decls holds the inductive declarations of the chapter, in the syntax of
// examples/F7/indt, in the order in which they are added.
var Decls = []string{
	"inductive Nat | zero : Nat | succ : (n : Nat) → Nat",
	"inductive Bool | false : Bool | true : Bool",
	"inductive Eq (α : Type) (x : α) : α → Prop | refl : Eq α x x",
	"inductive List (α : Type) | nil : List α | cons : (head : α) → (tail : List α) → List α",
	"inductive Vec (α : Type) : Nat → Type | nil : Vec α 0 | cons : (a : α) → (n : Nat) → (v : Vec α n) → Vec α (n + 1)",
}

// Defs holds the definitions of the chapter: a name, a type and a body.
var Defs = [][3]string{
	{"Nat.add", "Nat → Nat → Nat", "λ(n m : Nat). Nat.rec.{1} (λ(_ : Nat). Nat) n (λ(k ih : Nat). Nat.succ ih) m"},
	{"double", "Nat → Nat", "λ(n : Nat). Nat.add n n"},
}

// Rejected holds declarations that the kernel refuses, one for each check.
var Rejected = []string{
	"inductive D | lam : (f : D → D) → D",
	"inductive Rose | node : (cs : List Rose) → Rose",
	"inductive Big : Type | mk : (A : Type) → Big",
	"inductive V (α : Type) : Type | mk : V Nat",
}

// Mutual is the pair Tree, Forest of mutual inductive types, written as one
// family indexed by Bool: TF Bool.true is Tree and TF Bool.false is Forest.
const Mutual = "inductive TF : Bool → Type | node : (cs : TF Bool.false) → TF Bool.true | nil : TF Bool.false | cons : (t : TF Bool.true) → (f : TF Bool.false) → TF Bool.false"

// Chapter builds the environment of the chapter: Nat, Bool, Eq, List and
// Vec, the family TF, and the definitions of Defs.
func Chapter() (*Env, error) {
	e := NewEnv()
	for _, d := range Decls {
		if _, err := e.AddInductive(d); err != nil {
			return nil, err
		}
	}
	if _, err := e.AddInductive(Mutual); err != nil {
		return nil, err
	}
	for _, d := range Defs {
		if err := e.AddDef(d[0], d[1], d[2]); err != nil {
			return nil, err
		}
	}
	return e, nil
}
