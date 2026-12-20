package cic

import (
	"fmt"
	"strings"

	"github.com/tamnd/math3-handbook/examples/F7/dept"
)

// Binding is an entry x : A of a typing context.
type Binding struct {
	X string
	A Term
}

// Kernel derives judgements Γ ⊢ t : A in an environment. With Trace on, it
// logs each judgement it derives and each conversion it decides.
type Kernel struct {
	Env   *Env
	Trace bool
	Log   []string
	depth int
}

func (e *Env) kernel() *Kernel { return &Kernel{Env: e} }

// NewKernel gives a kernel for the environment e that logs its work.
func NewKernel(e *Env) *Kernel { return &Kernel{Env: e, Trace: true} }

func (k *Kernel) logf(format string, a ...any) {
	if k.Trace {
		k.Log = append(k.Log, strings.Repeat("  ", k.depth)+fmt.Sprintf(format, a...))
	}
}

func lookup(ctx []Binding, x string) (Term, bool) {
	for i := len(ctx) - 1; i >= 0; i-- {
		if ctx[i].X == x {
			return ctx[i].A, true
		}
	}
	return nil, false
}

// used tells whether x is a name of the context or of the environment.
func (k *Kernel) used(ctx []Binding) func(string) bool {
	return func(x string) bool {
		_, ok := lookup(ctx, x)
		return ok || k.Env.has(x)
	}
}

// Infer gives a type of t in the context ctx, or the first rule that fails.
func (k *Kernel) Infer(ctx []Binding, t Term) (Term, error) {
	switch t := t.(type) {
	case *dept.Sort:
		return Sort(Level(t) + 1), nil
	case *dept.Var:
		if a, ok := lookup(ctx, t.Name); ok {
			return a, nil
		}
		if c, ok := k.Env.Lookup(t.Name); ok {
			k.logf("%s : %s", t.Name, Show(c.Type))
			return c.Type, nil
		}
		return nil, fmt.Errorf("unknown name %s", t.Name)
	case *dept.Pi:
		u, err := k.sortOf(ctx, t.A)
		if err != nil {
			return nil, err
		}
		x, b := k.rename(ctx, t.X, t.B)
		w, err := k.sortOf(append(ctx, Binding{x, t.A}), b)
		if err != nil {
			return nil, err
		}
		return Sort(IMax(u, w)), nil
	case *dept.Lam:
		if _, err := k.sortOf(ctx, t.A); err != nil {
			return nil, err
		}
		x, body := k.rename(ctx, t.X, t.Body)
		k.depth++
		b, err := k.Infer(append(ctx, Binding{x, t.A}), body)
		k.depth--
		if err != nil {
			return nil, err
		}
		a := &dept.Pi{X: x, A: t.A, B: b}
		k.logf("%s : %s", Show(&dept.Lam{X: x, A: t.A, Body: body}), Show(a))
		return a, nil
	// region cic-infer-app
	case *dept.App:
		k.depth++
		f, err := k.Infer(ctx, t.F)
		if err != nil {
			k.depth--
			return nil, err
		}
		pi, ok := k.whnf(f, nil).(*dept.Pi)
		if !ok {
			k.depth--
			return nil, fmt.Errorf("%s has the type %s, not a Π-type", Show(t.F), Show(f))
		}
		a, err := k.Infer(ctx, t.Arg)
		if err == nil {
			err = k.convLog(ctx, a, pi.A)
		}
		k.depth--
		if err != nil {
			return nil, fmt.Errorf("in %s: %v", Show(t), err)
		}
		b := Subst(pi.B, pi.X, t.Arg)
		k.logf("%s : %s", Show(t), Show(b))
		return b, nil
		// endregion
	}
	return nil, fmt.Errorf("cic: unknown term %T", t)
}

// Check tests ⊢ t : a by inferring a type of t and converting it to a.
func (k *Kernel) Check(ctx []Binding, t, a Term) error {
	b, err := k.Infer(ctx, t)
	if err != nil {
		return err
	}
	return k.convLog(ctx, b, a)
}

// sortOf infers the type of a and gives its level, if it is a sort.
func (k *Kernel) sortOf(ctx []Binding, a Term) (int, error) {
	saved := k.Trace
	k.Trace = false
	s, err := k.Infer(ctx, a)
	k.Trace = saved
	if err != nil {
		return 0, err
	}
	so, ok := k.whnf(s, nil).(*dept.Sort)
	if !ok {
		return 0, fmt.Errorf("%s is not a type: its type is %s", Show(a), Show(s))
	}
	return Level(so), nil
}

// rename gives the binder x a name that no entry of the context has.
func (k *Kernel) rename(ctx []Binding, x string, b Term) (string, Term) {
	if _, ok := lookup(ctx, x); !ok && !k.Env.has(x) {
		return x, b
	}
	y := fresh(x, func(s string) bool { return k.used(ctx)(s) || dept.Free(s, b) })
	return y, Subst(b, x, v(y))
}

// convLog decides a ≡ b and logs the steps.
func (k *Kernel) convLog(ctx []Binding, a, b Term) error {
	if dept.Alpha(a, b) {
		return nil
	}
	var steps []string
	if !k.Conv(ctx, a, b, &steps) {
		return fmt.Errorf("%s ≢ %s", Show(a), Show(b))
	}
	k.logf("%s ≡ %s by %s", Show(a), Show(b), strings.Join(steps, ", "))
	return nil
}

// Run checks the term t against the type a in the empty context.
func (k *Kernel) Run(t, a string) error {
	tt, err := Parse(t)
	if err != nil {
		return err
	}
	ta, err := Parse(a)
	if err != nil {
		return err
	}
	if _, err := k.sortOf(nil, ta); err != nil {
		return err
	}
	if err := k.Check(nil, tt, ta); err != nil {
		return err
	}
	k.logf("⊢ %s : %s", Show(tt), Show(ta))
	return nil
}
