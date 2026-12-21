package tstr

import (
	"fmt"
	"strings"

	"github.com/tamnd/math3-handbook/examples/F7/cic"
	"github.com/tamnd/math3-handbook/examples/F7/dept"
)

// Choice adds to e the inductive proposition Nonempty and an axiom choice
// that has the shape of Classical.choice in Lean.
func Choice(e *cic.Env) error {
	if _, err := e.AddInductive("inductive Nonempty (α : Type) : Prop | intro : (a : α) → Nonempty α"); err != nil {
		return err
	}
	return e.AddAxiom("choice", "Π(α : Type). Nonempty α → α")
}

// Result is the outcome of Canonical: the number of Nat.succ that the loop
// counted, and either the end at Nat.zero or the term on which it is stuck,
// with the constant that blocks it.
type Result struct {
	N       int
	Done    bool
	Stuck   cic.Term
	Blocked string
	Trace   []string
}

func (r Result) String() string {
	var b strings.Builder
	for _, l := range r.Trace {
		b.WriteString(l + "\n")
	}
	if r.Done {
		fmt.Fprintf(&b, "numeral %d", r.N)
	} else {
		fmt.Fprintf(&b, "stuck after %d succ: %s blocks the reduction", r.N, r.Blocked)
	}
	return b.String()
}

func head(t cic.Term) (string, []cic.Term) {
	h, as := cic.Spine(t)
	if v, ok := h.(*dept.Var); ok {
		return v.Name, as
	}
	return "", as
}

// region tstr-canonical
// Canonical evaluates a closed term of type Nat in the kernel k: it puts
// the term in weak head normal form, counts a Nat.succ and goes on with its
// argument, and ends at Nat.zero or at a head that is neither.
func Canonical(k *cic.Kernel, t cic.Term) Result {
	var r Result
	for round := 1; ; round++ {
		var steps []string
		w := k.Whnf(t, &steps)
		name, as := head(w)
		if len(steps) == 0 {
			steps = []string{"no step"}
		}
		shape := cic.Show(w)
		switch {
		case name == "Nat.zero" && len(as) == 0:
			r.Trace = append(r.Trace, fmt.Sprintf("%d  %s  ⇒  Nat.zero", round, strings.Join(steps, ", ")))
			r.Done = true
			return r
		case name == "Nat.succ" && len(as) == 1:
			r.Trace = append(r.Trace, fmt.Sprintf("%d  %s  ⇒  Nat.succ ·", round, strings.Join(steps, ", ")))
			r.N++
			t = as[0]
		default:
			r.Trace = append(r.Trace, fmt.Sprintf("%d  %s  ⇒  %s", round, strings.Join(steps, ", "), shape))
			r.Stuck, r.Blocked = w, blocker(k, w)
			return r
		}
	}
}

// endregion

// blocker follows the major premise of a stuck recursor to the constant at
// the head of the term that does not reduce.
func blocker(k *cic.Kernel, t cic.Term) string {
	name, as := head(t)
	if strings.Contains(name, ".rec") && len(as) > 0 {
		return blocker(k, k.Whnf(as[len(as)-1], nil))
	}
	return name
}

// Run parses src, checks that it has type Nat in e, and evaluates it.
func Run(e *cic.Env, src string) (Result, error) {
	k := cic.NewKernel(e)
	if err := k.Run(src, "Nat"); err != nil {
		return Result{}, err
	}
	return Canonical(cic.NewKernel(e), cic.P(src)), nil
}
