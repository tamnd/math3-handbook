package newton

import (
	"math"
	"math/rand/v2"

	"github.com/tamnd/math3-handbook/examples/C4/gradient"
)

// Rosenbrock is f(x, y) = 100 (y − x²)² + (1 − x)², with the minimizer (1, 1) at the bottom of a curved valley.
func Rosenbrock() Problem {
	return Problem{
		F: func(x []float64) float64 {
			a, b := x[1]-x[0]*x[0], 1-x[0]
			return 100*a*a + b*b
		},
		Grad: func(x []float64) []float64 {
			a := x[1] - x[0]*x[0]
			return []float64{-400*x[0]*a - 2*(1-x[0]), 200 * a}
		},
		Hess: func(x []float64) [][]float64 {
			return [][]float64{{1200*x[0]*x[0] - 400*x[1] + 2, -400 * x[0]}, {-400 * x[0], 200}}
		},
	}
}

// XMinusLog is f(x) = x − log x on x > 0, with the minimizer 1. Newton's step is x ↦ 2x − x², so 1 − x squares.
func XMinusLog() Problem {
	return Problem{
		F:    func(x []float64) float64 { return x[0] - math.Log(x[0]) },
		Grad: func(x []float64) []float64 { return []float64{1 - 1/x[0]} },
		Hess: func(x []float64) [][]float64 { return [][]float64{{1 / (x[0] * x[0])}} },
	}
}

// LSE3 is f(x, y) = log(e^{x+y} + e^{−x} + e^{−y}), strictly convex with the minimizer 0 and f* = log 3. Its
// Hessian tends to 0 far from 0, so Newton's method needs a line search there.
func LSE3() Problem {
	parts := func(x []float64) (p [3]float64, s float64) {
		z := [3]float64{x[0] + x[1], -x[0], -x[1]}
		m := math.Max(z[0], math.Max(z[1], z[2]))
		for i := range z {
			p[i] = math.Exp(z[i] - m)
			s += p[i]
		}
		for i := range p {
			p[i] /= s
		}
		return p, m + math.Log(s)
	}
	A := [3][2]float64{{1, 1}, {-1, 0}, {0, -1}}
	return Problem{
		F: func(x []float64) float64 { _, f := parts(x); return f },
		Grad: func(x []float64) []float64 {
			p, _ := parts(x)
			g := make([]float64, 2)
			for i := range p {
				g[0] += p[i] * A[i][0]
				g[1] += p[i] * A[i][1]
			}
			return g
		},
		Hess: func(x []float64) [][]float64 {
			p, _ := parts(x)
			var m [2]float64
			for i := range p {
				m[0] += p[i] * A[i][0]
				m[1] += p[i] * A[i][1]
			}
			H := [][]float64{{0, 0}, {0, 0}}
			for i := range p {
				for a := 0; a < 2; a++ {
					for b := 0; b < 2; b++ {
						H[a][b] += p[i] * (A[i][a] - m[a]) * (A[i][b] - m[b])
					}
				}
			}
			return H
		},
	}
}

// Logistic is ridge regularized logistic regression with m samples and n features, drawn from the generator with
// the given seed. Each sample a_i has nnz entries with standard normal values, at places j = ⌊(n+1)^u⌋ − 1 for
// uniform u, so that the feature j appears with a frequency about proportional to 1/(j+1), the labels are
// b_i = sign(a_i^T w_0 + 0.1 ξ_i) for a standard normal w_0, and
// f(w) = (1/m) Σ log(1 + exp(−b_i a_i^T w)) + (lambda/2) ‖w‖².
// It has no Hessian: it is a problem for the quasi-Newton methods.
func Logistic(m, n, nnz int, lambda float64, seed uint64) gradient.Problem {
	rng := rand.New(rand.NewPCG(seed, 1))
	w0 := make([]float64, n)
	for j := range w0 {
		w0[j] = rng.NormFloat64()
	}
	idx := make([][]int, m)
	val := make([][]float64, m)
	b := make([]float64, m)
	for i := range idx {
		z := 0.0
		for k := 0; k < nnz; k++ {
			j := int(math.Pow(float64(n+1), rng.Float64())) - 1
			idx[i] = append(idx[i], j)
			val[i] = append(val[i], rng.NormFloat64())
			z += val[i][k] * w0[j]
		}
		b[i] = 1
		if z+0.1*rng.NormFloat64() < 0 {
			b[i] = -1
		}
	}
	margins := func(w []float64) []float64 { // −b_i a_i^T w
		z := make([]float64, m)
		for i := range idx {
			for k, j := range idx[i] {
				z[i] += val[i][k] * w[j]
			}
			z[i] *= -b[i]
		}
		return z
	}
	F := func(w []float64) float64 {
		s := 0.0
		for _, z := range margins(w) {
			s += softplus(z)
		}
		r := 0.0
		for _, v := range w {
			r += v * v
		}
		return s/float64(m) + lambda/2*r
	}
	Grad := func(w []float64) []float64 {
		g := make([]float64, n)
		for i, z := range margins(w) {
			c := -b[i] * sigmoid(z) / float64(m)
			for k, j := range idx[i] {
				g[j] += c * val[i][k]
			}
		}
		for j := range g {
			g[j] += lambda * w[j]
		}
		return g
	}
	return gradient.Problem{F: F, Grad: Grad}
}

func softplus(z float64) float64 {
	if z > 0 {
		return z + math.Log1p(math.Exp(-z))
	}
	return math.Log1p(math.Exp(z))
}

func sigmoid(z float64) float64 {
	if z >= 0 {
		return 1 / (1 + math.Exp(-z))
	}
	e := math.Exp(z)
	return e / (1 + e)
}

// CircleFit is the least squares problem of a circle with center (c1, c2) and radius R through the points:
// r_i = ‖p_i − c‖ − R, for x = (c1, c2, R).
func CircleFit(px, py []float64) LSProblem {
	return LSProblem{
		R: func(x []float64) []float64 {
			r := make([]float64, len(px))
			for i := range px {
				r[i] = math.Hypot(px[i]-x[0], py[i]-x[1]) - x[2]
			}
			return r
		},
		J: func(x []float64) [][]float64 {
			J := make([][]float64, len(px))
			for i := range px {
				d := math.Hypot(px[i]-x[0], py[i]-x[1])
				J[i] = []float64{-(px[i] - x[0]) / d, -(py[i] - x[1]) / d, -1}
			}
			return J
		},
	}
}

// ExpFit is the least squares problem of the model y = x1 e^{x2 t} for the data (t_i, y_i): r_i = x1 e^{x2 t_i} − y_i.
func ExpFit(t, y []float64) LSProblem {
	return LSProblem{
		R: func(x []float64) []float64 {
			r := make([]float64, len(t))
			for i := range t {
				r[i] = x[0]*math.Exp(x[1]*t[i]) - y[i]
			}
			return r
		},
		J: func(x []float64) [][]float64 {
			J := make([][]float64, len(t))
			for i := range t {
				e := math.Exp(x[1] * t[i])
				J[i] = []float64{e, x[0] * t[i] * e}
			}
			return J
		},
	}
}
