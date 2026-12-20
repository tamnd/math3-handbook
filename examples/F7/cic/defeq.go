package cic

import (
	"github.com/tamnd/math3-handbook/examples/F7/dept"
)

// region cic-conv
// Conv decides a ≡ b by the steps of alg:cic-defeq, with lazy δ-reduction,
// and appends the names of the steps to steps.
func (k *Kernel) Conv(ctx []Binding, a, b Term, steps *[]string) bool {
	if dept.Alpha(a, b) {
		return true
	}
	a, b = k.whnfCore(a, steps), k.whnfCore(b, steps)
	for {
		if dept.Alpha(a, b) {
			return true
		}
		ca, da := k.def(a)
		cb, db := k.def(b)
		if da && db && ca.Name == cb.Name && k.args(ctx, a, b, steps) {
			return true
		}
		switch {
		case da && (!db || ca.Height >= cb.Height):
			a = k.whnfCore(k.unfold(a, ca, steps), steps)
			if db && ca.Height == cb.Height {
				b = k.whnfCore(k.unfold(b, cb, steps), steps)
			}
			continue
		case db:
			b = k.whnfCore(k.unfold(b, cb, steps), steps)
			continue
		}
		return k.parts(ctx, a, b, steps)
	}
}

// endregion

// def gives the definition at the head of t, if there is one.
func (k *Kernel) def(t Term) (*Const, bool) {
	h, _ := Spine(t)
	if hv, ok := h.(*dept.Var); ok {
		if c, ok := k.Env.Lookup(hv.Name); ok && c.Kind == Definition {
			return c, true
		}
	}
	return nil, false
}

func (k *Kernel) unfold(t Term, c *Const, steps *[]string) Term {
	note(steps, "δ "+c.Name)
	_, as := Spine(t)
	return app(c.Value, as...)
}

// args compares two applications with the same head argument by argument.
func (k *Kernel) args(ctx []Binding, a, b Term, steps *[]string) bool {
	_, xs := Spine(a)
	_, ys := Spine(b)
	if len(xs) != len(ys) {
		return false
	}
	var try []string
	for i := range xs {
		if !k.Conv(ctx, xs[i], ys[i], &try) {
			return false
		}
	}
	if steps != nil {
		*steps = append(*steps, try...)
	}
	return true
}

// parts compares two terms in weak head normal form.
func (k *Kernel) parts(ctx []Binding, a, b Term, steps *[]string) bool {
	switch a := a.(type) {
	case *dept.Sort:
		if b, ok := b.(*dept.Sort); ok {
			return Level(a) == Level(b)
		}
	case *dept.Pi:
		if b, ok := b.(*dept.Pi); ok {
			if !k.Conv(ctx, a.A, b.A, steps) {
				return false
			}
			x := fresh(a.X, func(s string) bool { return k.used(ctx)(s) || dept.Free(s, a.B) || dept.Free(s, b.B) })
			return k.Conv(append(ctx, Binding{x, a.A}), Subst(a.B, a.X, v(x)), Subst(b.B, b.X, v(x)), steps)
		}
	case *dept.Lam:
		if b, ok := b.(*dept.Lam); ok {
			if !k.Conv(ctx, a.A, b.A, steps) {
				return false
			}
			x := fresh(a.X, func(s string) bool { return k.used(ctx)(s) || dept.Free(s, a.Body) || dept.Free(s, b.Body) })
			return k.Conv(append(ctx, Binding{x, a.A}), Subst(a.Body, a.X, v(x)), Subst(b.Body, b.X, v(x)), steps)
		}
		return k.eta(ctx, a, b, steps)
	}
	if lb, ok := b.(*dept.Lam); ok {
		return k.eta(ctx, lb, a, steps)
	}
	ha, xs := Spine(a)
	hb, ys := Spine(b)
	va, ok1 := ha.(*dept.Var)
	vb, ok2 := hb.(*dept.Var)
	if !ok1 || !ok2 || va.Name != vb.Name || len(xs) != len(ys) {
		return false
	}
	for i := range xs {
		if !k.Conv(ctx, xs[i], ys[i], steps) {
			return false
		}
	}
	return true
}

// eta compares λ(x : A). body with a term f that is not a λ, as body ≡ f x.
func (k *Kernel) eta(ctx []Binding, l *dept.Lam, f Term, steps *[]string) bool {
	note(steps, "η")
	x := fresh(l.X, func(s string) bool { return k.used(ctx)(s) || dept.Free(s, l.Body) || dept.Free(s, f) })
	return k.Conv(append(ctx, Binding{x, l.A}), Subst(l.Body, l.X, v(x)), app(f, v(x)), steps)
}
