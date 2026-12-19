package seq

import (
	"fmt"
	"strings"

	"github.com/tamnd/math3-handbook/examples/F7/cuho"
)

// ParseSequent reads Γ ⇒ C, with the formulas of Γ separated by commas. A bar in Γ, as in A | B ⇒ C, splits it
// into Γ1 and Γ2 for Interpolate; split gives the length of Γ1, or -1 if there is no bar.
func ParseSequent(src string) (s Sequent, split int, err error) {
	parts := strings.Split(src, "⇒")
	if len(parts) != 2 {
		return s, -1, fmt.Errorf("%q: a sequent has one ⇒", src)
	}
	if s.C, err = cuho.ParseProp(parts[1]); err != nil {
		return s, -1, err
	}
	split = -1
	for i, half := range strings.Split(parts[0], "|") {
		if i == 1 {
			split = len(s.Gamma)
		} else if i > 1 {
			return s, -1, fmt.Errorf("%q: more than one bar", src)
		}
		for _, f := range strings.Split(half, ",") {
			if strings.TrimSpace(f) == "" {
				continue
			}
			a, err := cuho.ParseProp(f)
			if err != nil {
				return s, -1, err
			}
			s.Gamma = append(s.Gamma, a)
		}
	}
	return s, split, nil
}

// region cutel-growth
// Family gives a derivation with n cuts of the sequent Γ_n ⇒ q_n, where Γ_n has q_0 and, for i = 1, ..., n, the
// formulas a_i ∨ b_i, q_{i-1} → a_i → q_i and q_{i-1} → b_i → q_i. The cut on q_i follows a lemma Γ ⇒ q_i that
// splits on a_i ∨ b_i, and the rest of the derivation uses q_i once. The size is linear in n.
func Family(n int) *Deriv {
	q := func(i int) *P { return cuho.V(fmt.Sprintf("q%d", i)) }
	ab := func(i int) (*P, *P) { return cuho.V(fmt.Sprintf("a%d", i)), cuho.V(fmt.Sprintf("b%d", i)) }
	g := []*P{q(0)}
	for i := 1; i <= n; i++ {
		a, b := ab(i)
		g = append(g, cuho.Dj(a, b), cuho.Im(q(i-1), cuho.Im(a, q(i))), cuho.Im(q(i-1), cuho.Im(b, q(i))))
	}
	// lemma derives Γ ⇒ q_i: L∨ on a_i ∨ b_i, and in the branch of x, L→ on q_{i-1} → x → q_i and on x → q_i
	lemma := func(i int, g []*P) *Deriv {
		a, b := ab(i)
		branch := func(x *P) *Deriv {
			gx := with(without(g, cuho.Dj(a, b)), x)
			m := cuho.Im(q(i-1), cuho.Im(x, q(i)))
			g1 := with(without(gx, m), m.B)
			g2 := with(without(g1, m.B), q(i))
			inner := mk(g1, q(i), LImp, m.B, mk(g1, x, Ax, x), mk(g2, q(i), Ax, q(i)))
			return mk(gx, q(i), LImp, m, mk(gx, q(i-1), Ax, q(i-1)), inner)
		}
		return mk(g, q(i), LOr, cuho.Dj(a, b), branch(a), branch(b))
	}
	var rest func(i int, g []*P) *Deriv
	rest = func(i int, g []*P) *Deriv {
		if i > n {
			return mk(g, q(n), Ax, q(n))
		}
		return mk(g, q(n), Cut, q(i), lemma(i, g), rest(i+1, with(g, q(i))))
	}
	return rest(1, g)
}

// endregion
