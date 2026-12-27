package acf

import (
	"math/big"
	"strings"
)

// Prem returns the pseudo-remainder of g by p != 0: with d = deg p,
// c the leading coefficient of p and k = max(deg g - d + 1, 0), it returns
// the r with c^k g = s p + r and deg r < d, computed by the steps of the
// proof of the lemma on pseudo-division.
func Prem(g, p UPoly) UPoly {
	d := p.Deg()
	if d < 0 {
		panic("acf: Prem by the zero polynomial")
	}
	e := g.Deg()
	if e < d {
		return g
	}
	k := e - d + 1
	c := p.Lead()
	r, steps := g, 0
	for r.Deg() >= d {
		s := r.Deg() - d
		r = r.Scale(c).Sub(p.Scale(r.Lead()).Shift(s))
		steps++
	}
	for ; steps < k; steps++ {
		r = r.Scale(c)
	}
	return r
}

// Kind is the kind of a node of a formula.
type Kind int

// The kinds of nodes. An atom Zero says A = 0, and NonZero says A != 0.
const (
	True Kind = iota
	False
	Zero
	NonZero
	And
	Or
)

// Formula is a quantifier-free formula in the parameters y.
type Formula struct {
	Kind Kind
	A    Poly
	Args []Formula
}

func truth(b bool) Formula {
	if b {
		return Formula{Kind: True}
	}
	return Formula{Kind: False}
}

// Eq returns the atom a = 0. A constant a gives true or false.
func Eq(a Poly) Formula {
	if v, ok := a.Const(); ok {
		return truth(v.Sign() == 0)
	}
	return Formula{Kind: Zero, A: a}
}

// Ne returns the atom a != 0. A constant a gives true or false.
func Ne(a Poly) Formula {
	if v, ok := a.Const(); ok {
		return truth(v.Sign() != 0)
	}
	return Formula{Kind: NonZero, A: a}
}

// join builds a conjunction or a disjunction and removes the constants
// that do not change its value.
func join(op Kind, fs []Formula) Formula {
	unit, zero := True, False
	if op == Or {
		unit, zero = False, True
	}
	var args []Formula
	for _, f := range fs {
		switch f.Kind {
		case unit:
		case zero:
			return f
		case op:
			args = append(args, f.Args...)
		default:
			args = append(args, f)
		}
	}
	switch len(args) {
	case 0:
		return Formula{Kind: unit}
	case 1:
		return args[0]
	}
	return Formula{Kind: op, Args: args}
}

// All returns the conjunction of the formulas.
func All(fs ...Formula) Formula { return join(And, fs) }

// Any returns the disjunction of the formulas.
func Any(fs ...Formula) Formula { return join(Or, fs) }

// someCoefficient says that some coefficient of u is not 0, as in steps 2
// and 4. For u = 0 it is false.
func someCoefficient(u UPoly) Formula {
	fs := make([]Formula, len(u))
	for k := range u {
		fs[k] = Ne(u[k])
	}
	return Any(fs...)
}

// Exists returns a quantifier-free formula E(P, q) in y that holds at b in
// an algebraically closed field if and only if some x has p(x, b) = 0 for
// all p in P and q(x, b) != 0. It follows the six steps of the algorithm.
func Exists(P []UPoly, q UPoly) Formula {
	var ps []UPoly // step 1
	for _, p := range P {
		if !p.IsZero() {
			ps = append(ps, p)
		}
	}
	if len(ps) == 0 { // step 2
		return someCoefficient(q)
	}
	i := 0 // step 3
	for j := range ps {
		if ps[j].Deg() < ps[i].Deg() {
			i = j
		}
	}
	p := ps[i]
	d, c := p.Deg(), p.Lead()
	p0 := append([]UPoly(nil), ps...)
	p0[i] = p.DropLead()
	var f Formula
	if len(ps) == 1 { // step 4
		f = someCoefficient(Prem(q.Pow(d), p))
	} else { // step 5
		p1 := make([]UPoly, len(ps))
		for j := range ps {
			p1[j] = p
			if j != i {
				p1[j] = Prem(ps[j], p)
			}
		}
		f = Exists(p1, q)
	}
	return Any(All(Eq(c), Exists(p0, q)), All(Ne(c), f)) // step 6
}

// Holds evaluates f at y = b. For m > 1 the values are taken modulo m, which
// is a point of a field of characteristic m when m is prime. For m = 0 they
// are integers, a point of a field of characteristic 0.
func (f Formula) Holds(b []int64, m int64) bool {
	switch f.Kind {
	case True:
		return true
	case False:
		return false
	case Zero, NonZero:
		bs := make([]*big.Int, len(b))
		for i, v := range b {
			bs[i] = big.NewInt(v)
		}
		v := f.A.Eval(bs)
		if m > 1 {
			v.Mod(v, big.NewInt(m))
		}
		return (v.Sign() == 0) == (f.Kind == Zero)
	case And:
		for _, g := range f.Args {
			if !g.Holds(b, m) {
				return false
			}
		}
		return true
	default:
		for _, g := range f.Args {
			if g.Holds(b, m) {
				return true
			}
		}
		return false
	}
}

// String writes f with the connectives and, or.
func (f Formula) String() string {
	switch f.Kind {
	case True:
		return "true"
	case False:
		return "false"
	case Zero:
		return f.A.String() + " = 0"
	case NonZero:
		return f.A.String() + " != 0"
	}
	op := " and "
	if f.Kind == Or {
		op = " or "
	}
	parts := make([]string, len(f.Args))
	for i, g := range f.Args {
		parts[i] = "(" + g.String() + ")"
	}
	return strings.Join(parts, op)
}
