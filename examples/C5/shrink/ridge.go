package shrink

import (
	"github.com/tamnd/math3-handbook/examples/C3/mat"
	"github.com/tamnd/math3-handbook/examples/C3/svd"
)

// Ridge holds the thin SVD X = U D V^T of a design and the vector U^T y.
type Ridge struct {
	D  []float64
	V  *mat.Dense
	Uy []float64
}

// NewRidge computes the SVD of the design of q (step 1 of the algorithm alg:rgl-ridge).
func NewRidge(q *Problem) (*Ridge, error) {
	X := mat.New(q.N, q.P)
	for j, c := range q.Cols {
		for i, v := range c {
			X.Set(i, j, v)
		}
	}
	U, d, V, _, err := svd.SVD(X)
	if err != nil {
		return nil, err
	}
	return &Ridge{D: d, V: V, Uy: U.MulTVec(q.Y)}, nil
}

// Coef returns the ridge coefficients sum_j d_j / (d_j^2 + lam) (u_j^T y) v_j, which minimize
// ||y - X b||^2 + lam ||b||^2.
func (r *Ridge) Coef(lam float64) []float64 {
	// region ridge
	b := make([]float64, r.V.Rows)
	for j, d := range r.D {
		w := d / (d*d + lam) * r.Uy[j] // the shrink factor d^2/(d^2+lam) times the LS coordinate u_j^T y / d
		for i := range b {
			b[i] += w * r.V.At(i, j)
		}
	}
	// endregion
	return b
}

// Shrink returns the factors d_j^2 / (d_j^2 + lam).
func (r *Ridge) Shrink(lam float64) []float64 {
	f := make([]float64, len(r.D))
	for j, d := range r.D {
		f[j] = d * d / (d*d + lam)
	}
	return f
}

// DF returns the effective degrees of freedom tr S_lam = sum_j d_j^2 / (d_j^2 + lam).
func (r *Ridge) DF(lam float64) float64 {
	s := 0.0
	for _, f := range r.Shrink(lam) {
		s += f
	}
	return s
}
