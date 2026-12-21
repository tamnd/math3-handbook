package kernel

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/C5/cluster"
)

// RFF holds D random frequencies w_j and phases b_j for the Gaussian kernel of width s.
type RFF struct {
	W [][]float64
	B []float64
}

// NewRFF draws, for j = 1, ..., D, a frequency w_j in R^p with independent normal coordinates of standard
// deviation 1/s and then a phase b_j uniform in [0, 2 pi).
func NewRFF(seed uint64, D, p int, s float64) RFF {
	r := cluster.NewRng(seed)
	f := RFF{W: make([][]float64, D), B: make([]float64, D)}
	for j := 0; j < D; j++ {
		f.W[j] = make([]float64, p)
		for q := range f.W[j] {
			f.W[j][q] = r.Normal() / s
		}
		f.B[j] = 2 * math.Pi * r.Float()
	}
	return f
}

// Features returns z(x) = sqrt(2/D) (cos(w_j . x + b_j)) for each row x of X.
func (f RFF) Features(X [][]float64) [][]float64 {
	D := len(f.B)
	c := math.Sqrt(2 / float64(D))
	Z := make([][]float64, len(X))
	// region krn-rff
	for i, x := range X {
		Z[i] = make([]float64, D)
		for j, w := range f.W {
			Z[i][j] = c * math.Cos(Linear(w, x)+f.B[j])
		}
	}
	// endregion
	return Z
}
