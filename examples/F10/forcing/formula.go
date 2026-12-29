package forcing

import "fmt"

// Kind is the main symbol of a formula.
type Kind int

// The kinds of formulas.
const (
	Top    Kind = iota // true
	Bot                // false
	Eq                 // Args[0] = Args[1]
	Atom               // relation Rel holds of Args
	And                // L and R
	Or                 // L or R
	Imp                // L implies R
	Exists             // there is Var of sort Sort with L
	Forall             // for all Var of sort Sort, L
)

// Formula is a formula of a language with several sorts. Its free
// variables are names; a quantifier binds Var, of the sort Sort.
type Formula struct {
	Kind Kind
	Rel  int
	Args []string
	Var  string
	Sort int
	L, R *Formula
}

// T is the formula true, and F is the formula false.
func T() *Formula { return &Formula{Kind: Top} }

// F is the formula false.
func F() *Formula { return &Formula{Kind: Bot} }

// Equal is the formula x = y.
func Equal(x, y string) *Formula { return &Formula{Kind: Eq, Args: []string{x, y}} }

// Rel is the atomic formula of the relation r on the variables xs.
func Rel(r int, xs ...string) *Formula { return &Formula{Kind: Atom, Rel: r, Args: xs} }

// Conj is a and b.
func Conj(a, b *Formula) *Formula { return &Formula{Kind: And, L: a, R: b} }

// Disj is a or b.
func Disj(a, b *Formula) *Formula { return &Formula{Kind: Or, L: a, R: b} }

// Implies is a implies b.
func Implies(a, b *Formula) *Formula { return &Formula{Kind: Imp, L: a, R: b} }

// Neg is not a, that is, a implies false.
func Neg(a *Formula) *Formula { return Implies(a, F()) }

// Some is "there is x of sort s with a".
func Some(x string, s int, a *Formula) *Formula {
	return &Formula{Kind: Exists, Var: x, Sort: s, L: a}
}

// All is "for all x of sort s, a".
func All(x string, s int, a *Formula) *Formula {
	return &Formula{Kind: Forall, Var: x, Sort: s, L: a}
}

// Relation is a subpresheaf of a product of sorts: In(c, xs) reports
// whether the tuple xs of elements at stage c lies in it.
type Relation struct {
	Sorts []int
	In    func(c int, xs []int) bool
}

// Model gives each sort a presheaf and each relation symbol a relation.
// For the clauses to describe the subobjects of the topos of sheaves, the
// sorts must be sheaves and the relations subsheaves for J.
type Model struct {
	C     *Cat
	J     Topology
	Sorts []Presheaf
	Rels  []Relation
}

// Val is an element X of the sort Sort.
type Val struct{ Sort, X int }

// Env gives each free variable an element at the current stage.
type Env map[string]Val

// restrict returns the elements x·f of the elements x of env.
func (M *Model) restrict(env Env, f int) Env {
	out := make(Env, len(env)+1)
	for name, v := range env {
		out[name] = Val{v.Sort, M.Sorts[v.Sort].Act[f][v.X]}
	}
	return out
}

// covers reports whether the arrows f into c with in(f) form a covering
// sieve. For the formulas of Forces this set is a sieve.
func (M *Model) covers(c int, in func(f int) bool) bool {
	var S Sieve
	for _, f := range M.C.Into(c) {
		if in(f) {
			S |= 1 << uint(f)
		}
	}
	return M.J[c][S]
}

// region clauses
// Forces reports whether the stage c forces phi, where env gives each free
// variable of phi an element at stage c.
func (M *Model) Forces(c int, env Env, phi *Formula) bool {
	C := M.C
	switch phi.Kind {
	case Top:
		return true
	case Bot: // the empty sieve covers c
		return M.J[c][0]
	case Eq:
		return env[phi.Args[0]].X == env[phi.Args[1]].X
	case Atom:
		xs := make([]int, len(phi.Args))
		for i, name := range phi.Args {
			xs[i] = env[name].X
		}
		return M.Rels[phi.Rel].In(c, xs)
	case And:
		return M.Forces(c, env, phi.L) && M.Forces(c, env, phi.R)
	case Or: // on a covering sieve, one of the two holds
		return M.covers(c, func(f int) bool {
			e := M.restrict(env, f)
			return M.Forces(C.Dom[f], e, phi.L) || M.Forces(C.Dom[f], e, phi.R)
		})
	case Imp: // at each later stage, L gives R
		for _, f := range C.Into(c) {
			e := M.restrict(env, f)
			if M.Forces(C.Dom[f], e, phi.L) && !M.Forces(C.Dom[f], e, phi.R) {
				return false
			}
		}
		return true
	case Exists: // on a covering sieve, a witness exists
		return M.covers(c, func(f int) bool {
			d := C.Dom[f]
			e := M.restrict(env, f)
			for b := 0; b < M.Sorts[phi.Sort].Size[d]; b++ {
				e[phi.Var] = Val{phi.Sort, b}
				if M.Forces(d, e, phi.L) {
					return true
				}
			}
			return false
		})
	case Forall: // at each later stage, for each element
		for _, f := range C.Into(c) {
			d := C.Dom[f]
			e := M.restrict(env, f)
			for b := 0; b < M.Sorts[phi.Sort].Size[d]; b++ {
				e[phi.Var] = Val{phi.Sort, b}
				if !M.Forces(d, e, phi.L) {
					return false
				}
			}
		}
		return true
	}
	panic(fmt.Sprintf("forcing: unknown kind %d", phi.Kind))
}

// endregion clauses

// Var is a variable of a context, with its sort.
type Var struct {
	Name string
	Sort int
}

// Tuples returns all tuples of elements at stage c of the sorts of ctx.
func (M *Model) Tuples(c int, ctx []Var) [][]int {
	out := [][]int{{}}
	for _, v := range ctx {
		var next [][]int
		for _, t := range out {
			for x := 0; x < M.Sorts[v.Sort].Size[c]; x++ {
				next = append(next, append(append([]int{}, t...), x))
			}
		}
		out = next
	}
	return out
}

// Truth returns, for each stage c, the tuples at c of the context ctx
// that force phi: the subobject [[ctx . phi]] stage by stage.
func (M *Model) Truth(ctx []Var, phi *Formula) [][][]int {
	out := make([][][]int, M.C.Objects)
	for c := range out {
		for _, t := range M.Tuples(c, ctx) {
			env := Env{}
			for i, v := range ctx {
				env[v.Name] = Val{v.Sort, t[i]}
			}
			if M.Forces(c, env, phi) {
				out[c] = append(out[c], t)
			}
		}
	}
	return out
}

// Stages returns the stages that force the sentence phi.
func (M *Model) Stages(phi *Formula) []int {
	var out []int
	for c := 0; c < M.C.Objects; c++ {
		if M.Forces(c, Env{}, phi) {
			out = append(out, c)
		}
	}
	return out
}

// Valid reports whether each stage forces the sentence phi.
func (M *Model) Valid(phi *Formula) bool { return len(M.Stages(phi)) == M.C.Objects }

// HoldsRel returns the relation "p is true" on the sort s of Ω_J, whose
// elements are the closed sieves in the list closed of Omega.
func (M *Model) HoldsRel(s int, closed [][]Sieve) Relation {
	return Relation{Sorts: []int{s}, In: func(c int, xs []int) bool {
		return closed[c][xs[0]] == M.C.Max(c)
	}}
}
