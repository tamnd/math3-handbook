package shrink

import (
	"errors"
	"math"

	"github.com/tamnd/math3-handbook/examples/C3/mat"
)

// Knot is a knot of the lasso path: the weight, the coefficients there, and the event: a variable that enters or
// leaves the active set. Var is -1 at the last knot, lam = 0.
type Knot struct {
	Lam   float64
	B     []float64
	Var   int
	Enter bool
}

// Gram returns X^T X / n.
func (q *Problem) Gram() [][]float64 {
	G := make([][]float64, q.P)
	for j := range G {
		G[j] = make([]float64, q.P)
		for k := range G[j] {
			G[j][k] = dot(q.Cols[j], q.Cols[k]) / float64(q.N)
		}
	}
	return G
}

// Lars computes the knots of the lasso path by least angle regression with the lasso modification (the algorithm
// alg:rgl-lars), from lam_max down to 0. It assumes that the columns are in general position, so that each step has
// one event, and that X has full column rank, so that the path ends at the least squares fit.
func (q *Problem) Lars() ([]Knot, error) {
	G := q.Gram()
	g := q.Corr(q.Y)
	p := q.P
	b := make([]float64, p)
	first := 0
	for j := range g {
		if math.Abs(g[j]) > math.Abs(g[first]) {
			first = j
		}
	}
	lam := math.Abs(g[first])
	active := []int{first}
	knots := []Knot{{Lam: lam, B: append([]float64(nil), b...), Var: first, Enter: true}}
	for len(knots) < 10*p {
		c := make([]float64, p) // X^T (y - X b) / n
		for j := range p {
			c[j] = g[j] - dot(G[j], b)
		}
		k := len(active)
		A := mat.New(k, k)
		s := make([]float64, k)
		for a, i := range active {
			s[a] = math.Copysign(1, c[i])
			for e, j := range active {
				A.Set(a, e, G[i][j])
			}
		}
		lu, err := mat.Factor(A)
		if err != nil {
			return nil, err
		}
		d := lu.Solve(s) // b_A moves by gam d as lam falls by gam
		in := make([]bool, p)
		for _, i := range active {
			in[i] = true
		}
		best, event, enter := lam, -1, false
		for j := range p {
			if in[j] {
				continue
			}
			a := 0.0
			for e, i := range active {
				a += G[j][i] * d[e]
			}
			for _, gam := range []float64{(lam - c[j]) / (1 - a), (lam + c[j]) / (1 + a)} {
				if gam > 1e-15 && gam < best {
					best, event, enter = gam, j, true
				}
			}
		}
		for e, i := range active {
			if d[e] != 0 {
				if gam := -b[i] / d[e]; gam > 1e-15 && gam < best {
					best, event, enter = gam, i, false
				}
			}
		}
		for e, i := range active {
			b[i] += best * d[e]
		}
		lam -= best
		switch {
		case event < 0:
			lam = 0
		case enter:
			active = append(active, event)
		default:
			b[event] = 0
			for e, i := range active {
				if i == event {
					active = append(active[:e], active[e+1:]...)
					break
				}
			}
		}
		knots = append(knots, Knot{Lam: lam, B: append([]float64(nil), b...), Var: event, Enter: enter})
		if event < 0 {
			return knots, nil
		}
	}
	return nil, errors.New("shrink: too many knots")
}
