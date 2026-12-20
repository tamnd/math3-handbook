package cic

import (
	"github.com/tamnd/math3-handbook/examples/F7/dept"
)

// whnf puts t in weak head normal form with β, δ and ι, and appends the
// name of each step to steps when steps is not nil.
func (k *Kernel) whnf(t Term, steps *[]string) Term { return k.reduce(t, true, steps) }

// whnfCore is whnf without δ at the head. The major premise of a recursor
// is still put in weak head normal form with δ.
func (k *Kernel) whnfCore(t Term, steps *[]string) Term { return k.reduce(t, false, steps) }

func note(steps *[]string, s string) {
	if steps != nil {
		*steps = append(*steps, s)
	}
}

// region cic-reduce
func (k *Kernel) reduce(t Term, delta bool, steps *[]string) Term {
	for {
		h, as := Spine(t)
		switch h := h.(type) {
		case *dept.Lam:
			if len(as) == 0 {
				return t
			}
			note(steps, "β")
			t = app(Subst(h.Body, h.X, as[0]), as[1:]...)
			continue
		case *dept.Var:
			c, ok := k.Env.Lookup(h.Name)
			if !ok {
				return t
			}
			if c.Kind == Definition && delta {
				note(steps, "δ "+c.Name)
				t = app(c.Value, as...)
				continue
			}
			if c.Kind == Recursor {
				if r, ok := k.iota(c, as, steps); ok {
					t = r
					continue
				}
			}
		}
		return t
	}
}

// endregion

// iota fires the ι-rule of the recursor c on the arguments as, when the
// major premise reduces to a constructor applied to all its arguments.
func (k *Kernel) iota(c *Const, as []Term, steps *[]string) (Term, bool) {
	ind := c.Ind
	nc := len(ind.Ctors)
	major := ind.Params + 1 + nc + ind.Indices
	if len(as) <= major {
		return nil, false
	}
	var sub []string
	m := k.whnf(as[major], &sub)
	h, cargs := Spine(m)
	hv, ok := h.(*dept.Var)
	if !ok {
		return nil, false
	}
	cc, ok := k.Env.Lookup(hv.Name)
	if !ok || cc.Kind != Constructor || cc.Ind != ind {
		return nil, false
	}
	ty := ind.Types[cc.Index]
	ps, rest := binders(ty, ind.Params)
	params := as[:ind.Params]
	for i, p := range ps {
		rest = Subst(rest, p.X, params[i])
	}
	args, _ := piAll(rest)
	if len(cargs) != ind.Params+len(args) {
		return nil, false
	}
	vals := cargs[ind.Params:]
	r := app(as[ind.Params+1+cc.Index], vals...)
	for i, a := range args {
		ai := a.A
		for j := 0; j < i; j++ {
			ai = Subst(ai, args[j].X, vals[j])
		}
		if !dept.Free(ind.Name, ai) {
			continue
		}
		ys, res := piAll(ai)
		_, ri := Spine(res)
		rec := app(&dept.Var{Name: c.Name}, as[:ind.Params+1+nc]...)
		ih := app(rec, append(append([]Term{}, ri[ind.Params:]...), app(vals[i], vars(ys)...))...)
		for j := len(ys) - 1; j >= 0; j-- {
			ih = &dept.Lam{X: ys[j].X, A: ys[j].A, Body: ih}
		}
		r = app(r, ih)
	}
	if steps != nil {
		*steps = append(*steps, sub...)
	}
	note(steps, "ι "+ind.Name+".rec")
	return app(r, as[major+1:]...), true
}

// Whnf puts t in weak head normal form and gives the names of the steps.
func (k *Kernel) Whnf(t Term, steps *[]string) Term { return k.whnf(t, steps) }
