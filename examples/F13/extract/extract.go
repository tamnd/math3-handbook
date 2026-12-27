package extract

import "slices"

// region witnesses

// Witnesses gives the witnesses of the conclusion of d. The context has the
// witnesses of the open assumptions.
func Witnesses(d *Deriv, c Context) []*Term {
	switch d.Rule {
	case Hyp:
		return c[d.L].W
	case AndI:
		return slices.Concat(Witnesses(d.P[0], c), Witnesses(d.P[1], c))
	case ImpI: // V = \v. t(v) and X = \v \y. p(v, y)
		wit, _ := Types(d.End.A)
		_, chal := Types(d.End.B)
		v, y := vars("v", wit), vars("y", chal)
		in := c.with(d.L, d.End.A, v)
		p := attack(d.P[0], in, y, d.L)
		return slices.Concat(lams(v, Witnesses(d.P[0], in)), lams(slices.Concat(v, y), p))
	case ImpE: // V a
		wit, _ := Types(d.End)
		return each(Witnesses(d.P[0], c)[:len(wit)], Witnesses(d.P[1], c)...)
	case AllI:
		return lams([]*Term{d.X}, Witnesses(d.P[0], c))
	case AllE:
		return each(Witnesses(d.P[0], c), d.T)
	case Ind: // U(0) = a and U(x + 1) = g(x, U(x))
		in, v := inductionStep(d, c)
		wit, _ := Types(d.End)
		return recursion(wit, Witnesses(d.P[0], c), d.X, v, Witnesses(d.P[1], in), d.T)
	}
	return otherWitnesses(d, c)
}

// endregion

func inductionStep(d *Deriv, c Context) (Context, []*Term) {
	wit, _ := Types(d.End)
	v := vars("v", wit)
	return c.with(d.L, hypothesis(d), v), v
}

// hypothesis is the formula f(x) of an induction, read from f(x + 1).
func hypothesis(d *Deriv) *Formula { return d.P[1].hyp(d.L) }

func (d *Deriv) hyp(l string) *Formula {
	if d.Rule == Hyp && d.L == l {
		return d.End
	}
	for _, p := range d.P {
		if f := p.hyp(l); f != nil {
			return f
		}
	}
	return nil
}

func otherWitnesses(d *Deriv, c Context) []*Term {
	wit, _ := Types(d.End)
	switch d.Rule {
	case Fact:
		return nil
	case Cases: // side 0 if P holds
		return []*Term{Monus(Num(1), Chi(d.End.A))}
	case AndE1:
		return Witnesses(d.P[0], c)[:len(wit)]
	case AndE2:
		w := Witnesses(d.P[0], c)
		return w[len(w)-len(wit):]
	case OrI1:
		_, rest := split(d.End)
		return slices.Concat([]*Term{O}, Witnesses(d.P[0], c), zeros(rest))
	case OrI2:
		rest, _ := split(d.End)
		return slices.Concat([]*Term{Num(1)}, zeros(rest), Witnesses(d.P[0], c))
	case OrE:
		z, l, r := cases(d, c)
		return ifs(wit, z, Witnesses(d.P[1], l), Witnesses(d.P[2], r))
	case BotE:
		return zeros(wit)
	case ExI:
		return slices.Concat([]*Term{d.T}, Witnesses(d.P[0], c))
	case ExE: // c(q, a)
		in, q := opened(d, c)
		return replaceAll(Witnesses(d.P[1], in), d.X.Name, q)
	}
	panic("Witnesses: unknown rule")
}

// split gives the types of the witnesses of the two sides of "A or B".
func split(f *Formula) (a, b []*Type) {
	a, _ = Types(f.A)
	b, _ = Types(f.B)
	return a, b
}

// cases gives the side z of "A or B" and the contexts of the two derivations.
func cases(d *Deriv, c Context) (z *Term, l, r Context) {
	w := Witnesses(d.P[0], c)
	a, _ := split(d.P[0].End)
	f := d.P[0].End
	return w[0], c.with(d.L, f.A, w[1:1+len(a)]), c.with(d.M, f.B, w[1+len(a):])
}

// opened gives the context with the witness a of A(x), and the term q for x.
func opened(d *Deriv, c Context) (Context, *Term) {
	w := Witnesses(d.P[0], c)
	f := d.P[0].End
	return c.with(d.L, Subst(f.A, f.X.Name, d.X), w[1:]), w[0]
}

// region challenges

// Challenges turns a challenge y to the conclusion of d into challenges to
// the assumptions of d.
func Challenges(d *Deriv, c Context, y []*Term) map[string][]*Term {
	switch d.Rule {
	case Hyp:
		return map[string][]*Term{d.L: y}
	case AndI:
		_, x := Types(d.P[0].End)
		return merge(c, Challenges(d.P[0], c, y[:len(x)]), Challenges(d.P[1], c, y[len(x):]))
	case ImpI:
		wit, _ := Types(d.End.A)
		in := c.with(d.L, d.End.A, y[:len(wit)])
		return without(Challenges(d.P[0], in, y[len(wit):]), d.L)
	case ImpE: // a, y to the implication and X a y to its premise
		wit, _ := Types(d.End)
		a := Witnesses(d.P[1], c)
		x := each(Witnesses(d.P[0], c)[len(wit):], slices.Concat(a, y)...)
		return merge(c, Challenges(d.P[0], c, slices.Concat(a, y)), Challenges(d.P[1], c, x))
	case AllI:
		out := Challenges(d.P[0], c, y[1:])
		for l := range out {
			out[l] = replaceAll(out[l], d.X.Name, y[0])
		}
		return out
	case AllE:
		return Challenges(d.P[0], c, slices.Concat([]*Term{d.T}, y))
	case Ind:
		return inductionChallenges(d, c, y)
	}
	return otherChallenges(d, c, y)
}

// merge makes one challenge of two to the same assumption: s if the
// assumption fails at s, and t if not.
func merge(c Context, one, two map[string][]*Term) map[string][]*Term {
	for l, t := range two {
		if s, twice := one[l]; twice {
			_, chal := Types(c[l].F)
			one[l] = nil
			if len(chal) > 0 {
				one[l] = ifs(chal, Chi(Matrix(c[l].F, c[l].W, s)), s, t)
			}
		} else {
			one[l] = t
		}
	}
	return one
}

// endregion

func without(m map[string][]*Term, l string) map[string][]*Term {
	delete(m, l)
	return m
}

// attack is the challenge to one assumption, or zeros if it is not used.
func attack(d *Deriv, c Context, y []*Term, l string) []*Term {
	if s, used := Challenges(d, c, y)[l]; used {
		return s
	}
	_, chal := Types(c[l].F)
	return zeros(chal)
}

// inductionChallenges is the recursion S(0, y) = s(y) and S(x + 1, y) = the
// merge of r and S(x, p(x, U(x), y)), as a function of y.
func inductionChallenges(d *Deriv, c Context, y []*Term) map[string][]*Term {
	wit, chal := Types(d.End)
	start := Challenges(d.P[0], c, y)
	in, v := inductionStep(d, c)
	u := recursion(wit, Witnesses(d.P[0], c), d.X, v, Witnesses(d.P[1], in), d.X)
	z := vars("y", chal)
	step := Challenges(d.P[1], in, z)
	names := map[string]bool{}
	for l := range start {
		names[l] = true
	}
	for l := range step {
		names[l] = true
	}
	delete(names, d.L)
	out := map[string][]*Term{}
	for l := range names {
		_, ts := Types(c[l].F)
		fts := under(chal, ts)
		if len(fts) == 0 {
			out[l] = nil
			continue
		}
		old := vars("s", fts)
		p := each(old, attack(d.P[1], in, z, d.L)...)
		next := p
		if r, used := step[l]; used {
			next = merge(c, map[string][]*Term{l: r}, map[string][]*Term{l: p})[l]
		}
		for i := range v {
			next = replaceAll(next, v[i].Name, u[i])
		}
		first := attack(d.P[0], c, z, l)
		out[l] = each(recursion(fts, lams(z, first), d.X, old, lams(z, next), d.T), y...)
	}
	return out
}

func otherChallenges(d *Deriv, c Context, y []*Term) map[string][]*Term {
	switch d.Rule {
	case Fact, Cases:
		return map[string][]*Term{}
	case AndE1:
		_, rest := Types(d.P[0].End.B)
		return Challenges(d.P[0], c, slices.Concat(y, zeros(rest)))
	case AndE2:
		_, rest := Types(d.P[0].End.A)
		return Challenges(d.P[0], c, slices.Concat(zeros(rest), y))
	case OrI1:
		_, x := Types(d.End.A)
		return Challenges(d.P[0], c, y[:len(x)])
	case OrI2:
		_, x := Types(d.End.A)
		return Challenges(d.P[0], c, y[len(x):])
	case OrE:
		_, l, r := cases(d, c)
		p := slices.Concat(attack(d.P[1], l, y, d.L), attack(d.P[2], r, y, d.M))
		out := Challenges(d.P[0], c, p)
		out = merge(c, out, without(Challenges(d.P[1], l, y), d.L))
		return merge(c, out, without(Challenges(d.P[2], r, y), d.M))
	case BotE:
		return Challenges(d.P[0], c, nil)
	case ExI:
		return Challenges(d.P[0], c, y)
	case ExE:
		in, q := opened(d, c)
		p := replaceAll(attack(d.P[1], in, y, d.L), d.X.Name, q)
		rest := without(Challenges(d.P[1], in, y), d.L)
		for l := range rest {
			rest[l] = replaceAll(rest[l], d.X.Name, q)
		}
		return merge(c, Challenges(d.P[0], c, p), rest)
	}
	panic("Challenges: unknown rule")
}
