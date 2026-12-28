package fragments

import (
	"fmt"
	"maps"
)

// Env has the values of the free variables. A variable that is not there
// has the value 0.
type Env map[string]int

// Values has a number for each formula with a quantifier, by its text.
type Values map[string]int

// top is the largest value of a sum, a product or a successor in a run.
const top = 1 << 60

func (t *Term) val(e Env) int {
	if len(t.Args) == 0 {
		if t.Name == "" {
			return t.Num
		}
		return e[t.Name]
	}
	a := t.Args[0].val(e)
	switch t.Name {
	case "S":
		must(a < top, "a number above 2^60")
		return a + 1
	case "+":
		b := t.Args[1].val(e)
		must(a <= top-b, "a number above 2^60")
		return a + b
	}
	b := t.Args[1].val(e)
	must(b == 0 || a <= top/b, "a number above 2^60")
	return a * b
}

// Halving says that x halvings lead from y to 1, where the half of an odd
// number is 0.
func Halving(x, y int) bool {
	for ; x > 0; x-- {
		if y%2 != 0 || y == 0 {
			return false // the half is 0, and it stays 0
		}
		y /= 2
	}
	return y == 1
}

// Predicates has the meaning of the predicate signs.
var Predicates = map[string]func(a []int) bool{
	"P":    func(a []int) bool { return Halving(a[0], a[1]) },
	"D":    func(a []int) bool { return 3*a[1] <= a[0] && a[0] < 3*a[1]+3 }, // a[1] is the quotient by 3
	"less": func(a []int) bool { return a[0] < a[1] },
}

// True decides a formula without quantifiers.
func (f Line) True(e Env) bool {
	args := make([]int, len(f.Args))
	for i, a := range f.Args {
		args[i] = a.val(e)
	}
	return Predicates[f.Pred](args) != f.Neg
}

// TrueAt puts the number n for the variable of the quantifier.
func (f Line) TrueAt(e Env, n int) bool { return f.At(N(n)).True(e) }

// Witness finds numbers for the formulas with E in the end of p. The input
// has a number for each formula with A. It stops with an error after the
// given number of steps, or at a sum, a product or a successor above 2^60.
func (p *Proof) Witness(e Env, in Values, steps int) (out Values, err error) {
	defer func() {
		if r := recover(); r != nil {
			out, err = nil, fmt.Errorf("%v", r)
		}
	}()
	return p.find(e, in, &steps), nil
}

// found tells whether out has a witness for one of the formulas in g.
func found(g []Line, e Env, out Values) bool {
	for _, f := range g {
		if n, ok := out[f.String()]; ok && f.Q == 'E' && f.TrueAt(e, n) {
			return true
		}
	}
	return false
}

func set[K comparable](m map[K]int, k K, n int) map[K]int {
	m = maps.Clone(m)
	if m == nil {
		m = map[K]int{}
	}
	m[k] = n
	return m
}

// region find

// find follows the cases in the proof of the witnessing lemma.
func (p *Proof) find(e Env, in Values, steps *int) Values {
	*steps--
	must(*steps >= 0, "too many steps")
	key, not := p.F.String(), p.F.Not().String()
	switch p.Rule {
	case ExR:
		out := p.P[0].find(e, in, steps)
		if n, twice := out[key]; !twice || !p.F.TrueAt(e, n) {
			out = set(out, key, p.T.val(e))
		}
		return out
	case AllR:
		return p.P[0].find(set(e, p.X, in[key]), in, steps)
	case Cut:
		out := p.P[0].find(e, in, steps)
		if found(p.End, e, out) {
			return out
		}
		return p.P[1].find(e, set(in, not, out[key]), steps)
	case Ind:
		v := in[p.F.Put(p.X, N(0)).Not().String()] // h(0, v) = v
		next := p.F.Put(p.X, Fn("S", V(p.X))).String()
		for y := range p.T.val(e) {
			out := p.P[0].find(set(e, p.X, y), set(in, not, v), steps)
			if found(p.End, e, out) {
				return out
			}
			v = out[next] // h(S(y), v) = g(y, h(y, v))
		}
		return Values{p.F.Put(p.X, p.T).String(): v}
	}
	return Values{} // a leaf has no quantifiers
}

// endregion
