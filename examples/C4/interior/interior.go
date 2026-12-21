// Package interior has the programs of Chapter 9 of C4: the quadratic penalty method and the method of
// multipliers for equality constraints, the barrier method with Newton centering steps, the short-step
// path-following method and Mehrotra's predictor-corrector method for linear programs in standard form, and the
// random test problems of the chapter.
//
// A linear program in standard form is: minimize ⟨c, x⟩ subject to Ax = b and x ≥ 0, with A an m × n matrix of
// rank m. Its dual is: maximize ⟨b, y⟩ subject to Aᵀy + s = c and s ≥ 0.
package interior

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/C4/convex"
	"github.com/tamnd/math3-handbook/examples/C4/newton"
)

// LP is the linear program min ⟨c, x⟩ subject to Ax = b, x ≥ 0.
type LP struct {
	A    [][]float64
	B, C []float64
}

// Diet is the diet problem of Chapter 5 in standard form, with the surplus variables x_3, x_4, x_5: its solution
// is x = (1, 2, 0, 0, 1) with the value 7, and the dual solution is y = (1, 1, 0).
func Diet() LP {
	return LP{
		A: [][]float64{{2, 1, -1, 0, 0}, {1, 1, 0, -1, 0}, {1, 3, 0, 0, -1}},
		B: []float64{4, 3, 6},
		C: []float64{3, 2, 0, 0, 0},
	}
}

// Affine returns the function x ↦ ⟨a, x⟩ − b.
func Affine(a []float64, b float64) newton.Problem {
	n := len(a)
	return newton.Problem{
		F:    func(x []float64) float64 { return convex.Dot(a, x) - b },
		Grad: func(x []float64) []float64 { return append([]float64(nil), a...) },
		Hess: func(x []float64) [][]float64 { return zeros(n, n) },
	}
}

// Linear returns the function x ↦ ⟨c, x⟩.
func Linear(c []float64) newton.Problem { return Affine(c, 0) }

// SquaredNorm returns the function x ↦ ‖x‖² on R^n.
func SquaredNorm(n int) newton.Problem {
	return newton.Problem{
		F: func(x []float64) float64 { return convex.Dot(x, x) },
		Grad: func(x []float64) []float64 {
			g := make([]float64, n)
			for i := range x {
				g[i] = 2 * x[i]
			}
			return g
		},
		Hess: func(x []float64) [][]float64 {
			H := zeros(n, n)
			for i := range H {
				H[i][i] = 2
			}
			return H
		},
	}
}

func zeros(m, n int) [][]float64 {
	A := make([][]float64, m)
	for i := range A {
		A[i] = make([]float64, n)
	}
	return A
}

func mulVec(A [][]float64, x []float64) []float64 {
	y := make([]float64, len(A))
	for i := range A {
		y[i] = convex.Dot(A[i], x)
	}
	return y
}

func mulTVec(A [][]float64, y []float64) []float64 {
	x := make([]float64, len(A[0]))
	for i := range A {
		for j := range A[i] {
			x[j] += A[i][j] * y[i]
		}
	}
	return x
}

// Gap returns ⟨c, x⟩ − ⟨b, y⟩. If Ax = b and Aᵀy + s = c then it is ⟨x, s⟩.
func (lp LP) Gap(x, y []float64) float64 { return convex.Dot(lp.C, x) - convex.Dot(lp.B, y) }

// Residuals returns b − Ax and c − Aᵀy − s.
func (lp LP) Residuals(x, y, s []float64) (rp, rd []float64) {
	rp = mulVec(lp.A, x)
	for i := range rp {
		rp[i] = lp.B[i] - rp[i]
	}
	rd = mulTVec(lp.A, y)
	for j := range rd {
		rd[j] = lp.C[j] - rd[j] - s[j]
	}
	return rp, rd
}

// Rand is the generator splitmix64; the figure programs of the chapter use the same generator in Python.
type Rand struct{ state uint64 }

// NewRand returns a generator with the given seed.
func NewRand(seed uint64) *Rand { return &Rand{seed} }

// Uint64 returns the next number of the sequence.
func (r *Rand) Uint64() uint64 {
	r.state += 0x9e3779b97f4a7c15
	z := r.state
	z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9
	z = (z ^ (z >> 27)) * 0x94d049bb133111eb
	return z ^ (z >> 31)
}

// Float returns a number in [0, 1) from the top 53 bits.
func (r *Rand) Float() float64 { return float64(r.Uint64()>>11) / (1 << 53) }

// Int returns an integer in [lo, hi].
func (r *Rand) Int(lo, hi int64) int64 { return lo + int64(r.Uint64()%uint64(hi-lo+1)) }

// RandomLP returns a linear program in standard form with integer data and both a strictly feasible primal point
// and a strictly feasible dual point, so that it has a solution: the entries of A are in [−5, 5], b = Ax₀ for x₀
// with entries in [1, 5], and c = Aᵀy₀ + s₀ for y₀ in [−3, 3] and s₀ in [1, 5].
func RandomLP(m, n int, r *Rand) (A [][]int64, b, c []int64) {
	A = make([][]int64, m)
	for i := range A {
		A[i] = make([]int64, n)
		for j := range A[i] {
			A[i][j] = r.Int(-5, 5)
		}
	}
	x0, y0 := make([]int64, n), make([]int64, m)
	for j := range x0 {
		x0[j] = r.Int(1, 5)
	}
	for i := range y0 {
		y0[i] = r.Int(-3, 3)
	}
	b, c = make([]int64, m), make([]int64, n)
	for i := range A {
		for j := range A[i] {
			b[i] += A[i][j] * x0[j]
			c[j] += A[i][j] * y0[i]
		}
	}
	for j := range c {
		c[j] += r.Int(1, 5)
	}
	return A, b, c
}

// Float converts integer data to a linear program.
func Float(A [][]int64, b, c []int64) LP {
	lp := LP{A: zeros(len(A), len(c)), B: make([]float64, len(b)), C: make([]float64, len(c))}
	for i := range A {
		for j := range A[i] {
			lp.A[i][j] = float64(A[i][j])
		}
		lp.B[i] = float64(b[i])
	}
	for j := range c {
		lp.C[j] = float64(c[j])
	}
	return lp
}

// RandomInequality returns the inequality form problem min ⟨c, x⟩ subject to Ax ≤ b with an m × n matrix A of
// entries uniform in [−1, 1]: b has entries in [1, 2], so x = 0 is strictly feasible, and c = −Aᵀλ for λ with
// entries in [0, 1], so the dual is feasible and the problem has a solution.
func RandomInequality(m, n int, r *Rand) (A [][]float64, b, c []float64) {
	A = zeros(m, n)
	b, c = make([]float64, m), make([]float64, n)
	for i := range A {
		for j := range A[i] {
			A[i][j] = 2*r.Float() - 1
		}
		b[i] = 1 + r.Float()
	}
	for i := range A {
		l := r.Float()
		for j := range A[i] {
			c[j] -= l * A[i][j]
		}
	}
	return A, b, c
}

func norm(x []float64) float64 { return math.Sqrt(convex.Dot(x, x)) }
