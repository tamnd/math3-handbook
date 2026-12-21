package shrink

import "math"

// CD runs cyclic coordinate descent for the lasso at lam from the start b, which it changes in place (the
// algorithm alg:rgl-lasso-cd). It stops after the first sweep in which no coefficient moves by more than tol, or
// after maxSweeps sweeps, and returns the number of sweeps. If trace is not nil, it is called after each sweep.
func (q *Problem) CD(b []float64, lam, tol float64, maxSweeps int, trace func([]float64)) int {
	n := float64(q.N)
	r := q.Residual(b)
	for s := 1; s <= maxSweeps; s++ {
		move := 0.0
		for j, x := range q.Cols {
			// region lasso-cd
			old := b[j]
			z := dot(x, r)/n + q.Sq[j]*old // x_j^T r_j / n, with r_j the residual without the term of b_j
			b[j] = Soft(z, lam) / q.Sq[j]  // the minimum of the objective along the coordinate j
			if d := b[j] - old; d != 0 {
				for i := range r {
					r[i] -= x[i] * d // keep r = y - X b
				}
			}
			// endregion
			move = math.Max(move, math.Abs(b[j]-old))
		}
		if trace != nil {
			trace(b)
		}
		if move <= tol {
			return s
		}
	}
	return maxSweeps
}

// Path solves the lasso at each weight of grid, in order, by coordinate descent started at the solution for the
// weight before (warm starts), the first start being 0. It returns the solutions and the total number of sweeps.
func (q *Problem) Path(grid []float64, tol float64) ([][]float64, int) {
	b := make([]float64, q.P)
	out := make([][]float64, len(grid))
	total := 0
	for k, lam := range grid {
		total += q.CD(b, lam, tol, 100000, nil)
		out[k] = append([]float64(nil), b...)
	}
	return out, total
}

// Ista runs steps of the proximal gradient method of C4 with the step 1/L from b, which it changes in place, and
// calls trace after each step.
func (q *Problem) Ista(b []float64, lam, L float64, steps int, trace func([]float64)) {
	for range steps {
		c := q.Corr(q.Residual(b))
		for j := range b {
			b[j] = Soft(b[j]+c[j]/L, lam/L)
		}
		if trace != nil {
			trace(b)
		}
	}
}
