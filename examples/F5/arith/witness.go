package arith

import (
	"fmt"
	"math/big"

	"github.com/tamnd/math3-handbook/examples/F2/fol"
	"github.com/tamnd/math3-handbook/examples/F2/godel"
	"github.com/tamnd/math3-handbook/examples/F5/regm"
)

// Witness runs p on the input and returns the values of x1, ..., xk, y, c, d
// and t that make Formula(p, k) true: the run c0, ..., ct written as one
// sequence, coded by c and d with godel.FindBeta (alg:ginc-witness). It
// returns false when p does not halt within limit steps.
func Witness(p regm.Program, limit int, input ...int) (map[string]*big.Int, bool) {
	tr := regm.Trace(p, limit, input...)
	last := tr[len(tr)-1]
	if !p.Halted(last) {
		return nil, false
	}
	m := max(p.MaxReg(), len(input))
	var a []int64
	for _, cf := range tr {
		a = append(a, int64(cf.L))
		for r := 0; r <= m; r++ {
			a = append(a, int64(cf.Reg(r)))
		}
	}
	c, d := godel.FindBeta(a)
	env := map[string]*big.Int{"c": c, "d": d, "t": big.NewInt(int64(len(tr) - 1)),
		"y": big.NewInt(int64(last.Reg(0)))}
	for i, x := range input {
		env[fmt.Sprintf("x%d", i+1)] = big.NewInt(int64(x))
	}
	return env, true
}

// Value is the value of the term t under env, in big integers.
func Value(t *fol.Term, env map[string]*big.Int) *big.Int {
	if t.IsVar() {
		if v, ok := env[t.Var]; ok {
			return v
		}
		return new(big.Int)
	}
	switch t.Fun {
	case "0":
		return new(big.Int)
	case "S":
		return new(big.Int).Add(Value(t.Args[0], env), big.NewInt(1))
	case "+":
		return new(big.Int).Add(Value(t.Args[0], env), Value(t.Args[1], env))
	case "·":
		return new(big.Int).Mul(Value(t.Args[0], env), Value(t.Args[1], env))
	}
	panic("arith: unknown symbol " + t.Fun)
}

// Holds decides whether the formula f, with the B atoms and the leading
// unbounded ∃ already assigned in env, holds in the standard model. An atom
// B(c, d, i, w) is w = c mod (1 + (i+1)d). A bounded ∃u < b whose body starts
// with B(c, d, i, u) has one candidate, u = β(c, d, i), so Holds tries that
// one; any other bounded quantifier runs through its range, which must be
// below limit. It returns an error for a range that is too long.
func Holds(f *fol.Formula, env map[string]*big.Int, limit int64) (bool, error) {
	switch f.Kind {
	case fol.Bot:
		return false, nil
	case fol.Eq:
		return Value(f.Args[0], env).Cmp(Value(f.Args[1], env)) == 0, nil
	case fol.Atom:
		if f.Rel == "B" {
			return Value(f.Args[3], env).Cmp(beta(f, env)) == 0, nil
		}
		return Value(f.Args[0], env).Cmp(Value(f.Args[1], env)) < 0, nil
	case fol.Not:
		v, err := Holds(f.A, env, limit)
		return !v, err
	case fol.And, fol.Or, fol.Imp, fol.Iff:
		a, err := Holds(f.A, env, limit)
		if err != nil {
			return false, err
		}
		if f.Kind == fol.And && !a || f.Kind == fol.Or && a || f.Kind == fol.Imp && !a {
			return f.Kind != fol.And, nil
		}
		b, err := Holds(f.B, env, limit)
		return map[fol.Kind]bool{fol.And: a && b, fol.Or: a || b, fol.Imp: !a || b, fol.Iff: a == b}[f.Kind], err
	}
	x, bound, body := f.Var, Value(f.A.A.Args[1], env), f.A.B
	old, had := env[x]
	defer func() {
		if had {
			env[x] = old
		} else {
			delete(env, x)
		}
	}()
	if g := first(body); f.Kind == fol.Ex && g.Kind == fol.Atom && g.Rel == "B" &&
		g.Args[3].IsVar() && g.Args[3].Var == x {
		u := beta(g, env) // the only u with B(c, d, i, u)
		if u.Cmp(bound) >= 0 {
			return false, nil
		}
		env[x] = u
		return Holds(body, env, limit)
	}
	if !bound.IsInt64() || bound.Int64() > limit {
		return false, fmt.Errorf("arith: the range of %s is too long", x)
	}
	for a := int64(0); a < bound.Int64(); a++ {
		env[x] = big.NewInt(a)
		v, err := Holds(body, env, limit)
		if err != nil {
			return false, err
		}
		if v == (f.Kind == fol.Ex) { // a witness for ∃, or a counterexample for ∀
			return v, nil
		}
	}
	return f.Kind == fol.All, nil
}

// first is the first conjunct of f.
func first(f *fol.Formula) *fol.Formula {
	for f.Kind == fol.And {
		f = f.A
	}
	return f
}

// beta is β(c, d, i) for the atom B(c, d, i, w) under env.
func beta(f *fol.Formula, env map[string]*big.Int) *big.Int {
	c, d, i := Value(f.Args[0], env), Value(f.Args[1], env), Value(f.Args[2], env)
	m := new(big.Int).Mul(new(big.Int).Add(i, big.NewInt(1)), d)
	return new(big.Int).Mod(c, m.Add(m, big.NewInt(1)))
}

// Check builds the witness of a run of p and checks the matrix of
// Formula(p, k) on it.
func Check(p regm.Program, limit int, input ...int) (map[string]*big.Int, bool, error) {
	env, ok := Witness(p, limit, input...)
	if !ok {
		return nil, false, nil
	}
	_, body := Matrix(Formula(p, len(input)))
	v, err := Holds(body, env, int64(limit)+1)
	return env, v, err
}
