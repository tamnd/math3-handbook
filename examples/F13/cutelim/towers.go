package cutelim

import "fmt"

// The sequents of Section sec:focl-lower-bound. The language has 0, S and a relation R; R(y, x, z) is meant to say
// z = y + 2^x.

var zero = F("0")

func succ(t Term) Term { return F("S", t) }

func rel(y, x, z Term) *Formula { return P("R", y, x, z) }

// NotHyp1 is the negation of ∀y R(y, 0, Sy). NotHyp2 is the negation of the second axiom, which says that two steps
// of length 2^x make one step of length 2^(x+1).
var NotHyp1 = Not(Forall("y", rel(V("y"), zero, succ(V("y")))))

// NotHyp2 is the negation of the second axiom.
var NotHyp2 = func() *Formula {
	y, x, z, w := V("y"), V("x"), V("z"), V("w")
	return Exists("y", Exists("x", Exists("z", Exists("w",
		Conj(rel(y, x, z), Conj(rel(z, x, w), Not(rel(y, succ(x), w))))))))
}()

// Claim is the formula C_k: there are z_k, ..., z_0 with R(0, 0, z_k), R(0, z_k, z_(k-1)), ..., R(0, z_1, z_0).
func Claim(k int) *Formula {
	z := func(i int) Term {
		if i > k {
			return zero
		}
		return V(fmt.Sprintf("z%d", i))
	}
	f := rel(zero, z(1), z(0))
	for i := 1; i <= k; i++ {
		f = Conj(rel(zero, z(i+1), z(i)), f)
	}
	for i := 0; i <= k; i++ {
		f = Exists(z(i).Name, f)
	}
	return f
}

// Jump is the formula A_i(x). A_0(x) says that a step of length 2^x is possible from each point, and A_(i+1)(x) says
// that it is possible inside the set A_i.
func Jump(i int, x Term) *Formula {
	ny, nz := fmt.Sprintf("y'%d", i), fmt.Sprintf("z'%d", i) // names that no other level uses
	y, z := V(ny), V(nz)
	if i == 0 {
		return Forall(ny, Exists(nz, rel(y, x, z)))
	}
	return Forall(ny, Disj(Not(Jump(i-1, y)), Exists(nz, Conj(Jump(i-1, z), rel(y, x, z)))))
}

// use2 closes a sequent with ¬R(y,x,z), ¬R(z,x,w) and R(y,Sx,w) by the second axiom, in 6 steps.
func use2(s Sequent, y, x, z, w Term) *Derivation {
	fs := []*Formula{NotHyp2}
	for _, t := range []Term{y, x, z, w} {
		fs = append(fs, fs[len(fs)-1].Inst(t))
	}
	m := fs[4]
	d := AndOf(s.Plus(m), m, AxOf(s.Plus(m.A)), AndOf(s.Plus(m, m.B), m.B, AxOf(s.Plus(m.B.A)), AxOf(s.Plus(m.B.B))))
	for i, t := range []Term{w, z, x, y} {
		f := fs[3-i]
		d = ExOf(s.Plus(f), f, t, d)
	}
	return d
}

// Progress derives ¬Hyp2, ¬A_i(a), A_i(Sa) for a variable a.
func Progress(i int, a Term) *Derivation {
	b, c, d := V("b"), V("c"), V("d")
	na, goal := Not(Jump(i, a)), Jump(i, succ(a))
	s := Seq(NotHyp2, na, goal)
	if i == 0 {
		from := na.Inst(b)
		g := goal.Inst(b)
		r := use2(Seq(NotHyp2, Not(rel(b, a, c)), Not(rel(c, a, d)), rel(b, succ(a), d)), b, a, c, d)
		s2 := Seq(NotHyp2, na, g, Not(rel(b, a, c)))
		r = ExOf(s2.Plus(Not(rel(c, a, d))), g, d, r)
		r = ExOf(s2, na, c, AllOf(s2.Plus(na.Inst(c)), na.Inst(c), "d", r))
		s1 := Seq(NotHyp2, na, g)
		r = ExOf(s1, na, b, AllOf(s1.Plus(from), from, "c", r))
		return AllOf(s, goal, "b", r)
	}
	// The set A_(i-1) at a point t, and the target at the point b.
	in := func(t Term) *Formula { return Jump(i-1, t) }
	body := goal.Inst(b)
	target := body.B
	ctx := Seq(NotHyp2, na, target, Not(in(b)))
	// step uses ¬A_i(a) at the point p of the set and gives the next point q.
	step := func(ctx Sequent, p, q Term, up *Derivation) *Derivation {
		f := na.Inst(p)
		g := f.B.Inst(q)
		r := Or2Of(ctx.Plus(f.B, g), g, up)
		return ExOf(ctx, na, p, AndOf(ctx.Plus(f), f, Identity(in(p)), AllOf(ctx.Plus(f, f.B), f.B, q.Name, r)))
	}
	c1 := ctx.Plus(Not(in(c)), Not(rel(b, a, c)))
	c2 := c1.Plus(Not(in(d)), Not(rel(c, a, d)))
	t := target.Inst(d)
	r := ExOf(c2, target, d, AndOf(c2.Plus(t), t, Identity(in(d)), use2(c2.Plus(t, t.B), b, a, c, d)))
	r = step(ctx, b, c, step(c1, c, d, r))
	return AllOf(s, goal, "b", Or2Of(s.Plus(body), body, r))
}

// Zero derives ¬Hyp1, ¬Hyp2, A_i(0) without cuts.
func Zero(i int) *Derivation {
	b := V("e") // Progress uses the names b, c and d
	goal := Jump(i, zero)
	s := Seq(NotHyp1, NotHyp2, goal)
	f := goal.Inst(b)
	one := ExOf(s.Plus(rel(b, zero, succ(b))), NotHyp1, b, AxOf(Seq(NotHyp1.Inst(b), rel(b, zero, succ(b)))))
	if i == 0 {
		return AllOf(s, goal, "e", ExOf(s.Plus(f), f, succ(b), one))
	}
	in := func(t Term) *Formula { return Jump(i-1, t) }
	t := f.B.Inst(succ(b))
	s1 := s.Plus(f, Not(in(b)), f.B)
	r := ExOf(s1, f.B, succ(b), AndOf(s1.Plus(t), t, Progress(i-1, b), one))
	return AllOf(s, goal, "e", Or2Of(s.Plus(f), f, r))
}

// region short

// Short derives ¬Hyp1, ¬Hyp2, C_k with one cut. The cut formula is A_k(0), and the height is at most 8k + 11.
func Short(k int) *Derivation {
	claim := Claim(k)
	s := Seq(NotHyp1, NotHyp2, claim)
	z := func(i int) Term { return V(fmt.Sprintf("a%d", i)) }
	// down derives s, ctx, ¬A_i(x). It opens ¬A_i(x) at the point 0, and gives the next number z(i).
	var down func(i int, x Term, ctx Sequent) *Derivation
	down = func(i int, x Term, ctx Sequent) *Derivation {
		na := Not(Jump(i, x))
		f := na.Inst(zero)
		next := ctx.Plus(Not(rel(zero, x, z(i))))
		if i == 0 {
			r := finish(s.Plus(next...), claim, k, z)
			return ExOf(ctx.Plus(na), na, zero, AllOf(ctx.Plus(na, f), f, z(0).Name, r))
		}
		g := f.B.Inst(z(i))
		r := Or2Of(ctx.Plus(na, f, f.B, g), g, down(i-1, z(i), next))
		r = AllOf(ctx.Plus(na, f, f.B), f.B, z(i).Name, r)
		return ExOf(ctx.Plus(na), na, zero, AndOf(ctx.Plus(na, f), f, Zero(i-1), r))
	}
	return CutOf(s, Jump(k, zero), Zero(k), down(k, zero, s))
}

// endregion

// finish derives s, which has the negations of the literals of C_k at the numbers z(k), ..., z(0).
func finish(s Sequent, claim *Formula, k int, z func(int) Term) *Derivation {
	fs := []*Formula{claim}
	for i := k; i >= 0; i-- {
		fs = append(fs, fs[len(fs)-1].Inst(z(i)))
	}
	var conj func(f *Formula) *Derivation
	conj = func(f *Formula) *Derivation {
		if f.Op == Lit {
			return AxOf(s.Plus(f))
		}
		return AndOf(s.Plus(f), f, conj(f.A), conj(f.B))
	}
	d := conj(fs[k+1])
	for i := k; i >= 0; i-- {
		d = ExOf(s.Plus(fs[i]), fs[i], z(k-i), d)
	}
	return d
}
