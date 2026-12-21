package classify

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/C5/describe"
)

// Sigmoid returns the logistic function 1 / (1 + e^{-t}).
func Sigmoid(t float64) float64 {
	if t >= 0 {
		return 1 / (1 + math.Exp(-t))
	}
	e := math.Exp(t)
	return e / (1 + e)
}

// log1pexp returns log(1 + e^t) without overflow.
func log1pexp(t float64) float64 {
	if t > 0 {
		return t + math.Log1p(math.Exp(-t))
	}
	return math.Log1p(math.Exp(t))
}

// design prepends the column of ones to X.
func design(X [][]float64) [][]float64 {
	D := make([][]float64, len(X))
	for i, x := range X {
		D[i] = append([]float64{1}, x...)
	}
	return D
}

func dot(a, b []float64) float64 {
	s := 0.0
	for i := range a {
		s += a[i] * b[i]
	}
	return s
}

func norm(a []float64) float64 { return math.Sqrt(dot(a, a)) }

// LogLik returns the log-likelihood sum_i y_i eta_i - log(1 + e^{eta_i}) of the logistic model with intercept
// beta[0], minus (lambda/2) times the sum of the squares of beta[1:], and its gradient.
func LogLik(X [][]float64, y []int, beta []float64, lambda float64) (float64, []float64) {
	l := 0.0
	g := make([]float64, len(beta))
	for i, x := range X {
		eta := beta[0] + dot(beta[1:], x)
		l += float64(y[i])*eta - log1pexp(eta)
		r := float64(y[i]) - Sigmoid(eta)
		g[0] += r
		for j, v := range x {
			g[j+1] += r * v
		}
	}
	for j := 1; j < len(beta); j++ {
		l -= lambda * beta[j] * beta[j] / 2
		g[j] -= lambda * beta[j]
	}
	return l, g
}

// Fit is the result of IRLS or of gradient ascent: the coefficients, intercept first, and at each iterate the
// log-likelihood and the length of its gradient.
type Fit struct {
	Beta   []float64
	LogLik []float64
	Grad   []float64
	Steps  int
}

// IRLS maximizes the penalized log-likelihood by alg:clf-irls, from beta = 0, until the gradient is shorter than
// tol or after max steps. Each step solves the weighted least squares problem
// (X^T W X + lambda I') beta = X^T W z with w_i = p_i (1 - p_i) and z_i = eta_i + (y_i - p_i) / w_i, where I' is
// the identity with its first entry 0, so the intercept is not penalized.
func IRLS(X [][]float64, y []int, lambda, tol float64, max int) (Fit, error) {
	D := design(X)
	q := len(D[0])
	beta := make([]float64, q)
	var f Fit
	for step := 0; ; step++ {
		l, g := LogLik(X, y, beta, lambda)
		f.LogLik, f.Grad = append(f.LogLik, l), append(f.Grad, norm(g))
		if norm(g) < tol || step == max {
			f.Beta, f.Steps = beta, step
			return f, nil
		}
		// region clf-irls
		A := make([][]float64, q)
		for a := range A {
			A[a] = make([]float64, q)
			if a > 0 {
				A[a][a] = lambda
			}
		}
		b := make([]float64, q)
		for i, x := range D {
			eta := dot(beta, x)
			p := Sigmoid(eta)
			w := p * (1 - p)
			u := w*eta + float64(y[i]) - p // u_i = w_i z_i
			for a := 0; a < q; a++ {
				b[a] += x[a] * u
				for c := 0; c < q; c++ {
					A[a][c] += w * x[a] * x[c]
				}
			}
		}
		next, err := solve(A, b)
		// endregion
		if err != nil {
			f.Beta, f.Steps = beta, step
			return f, err
		}
		beta = next
	}
}

// Ascent runs steps of gradient ascent on the log-likelihood (lambda = 0) from beta = 0 with the step 4 / M, where
// M is the largest eigenvalue of X^T X for X with its column of ones. The Hessian is at most X^T X / 4, so the step
// never overshoots.
func Ascent(X [][]float64, y []int, steps int) Fit {
	D := design(X)
	q := len(D[0])
	G := make([][]float64, q)
	for a := range G {
		G[a] = make([]float64, q)
		for _, x := range D {
			for c := range G[a] {
				G[a][c] += x[a] * x[c]
			}
		}
	}
	t := 4 / describe.Eigenvalues(G)[0]
	beta := make([]float64, q)
	var f Fit
	for s := 0; ; s++ {
		l, g := LogLik(X, y, beta, 0)
		f.LogLik, f.Grad = append(f.LogLik, l), append(f.Grad, norm(g))
		if s == steps {
			break
		}
		for j := range beta {
			beta[j] += t * g[j]
		}
	}
	f.Beta, f.Steps = beta, steps
	return f
}

// Probabilities returns sigma(beta_0 + beta^T x) for each row x of X.
func Probabilities(X [][]float64, beta []float64) []float64 {
	out := make([]float64, len(X))
	for i, x := range X {
		out[i] = Sigmoid(beta[0] + dot(beta[1:], x))
	}
	return out
}

// Threshold assigns class 1 to the scores above c.
func Threshold(s []float64, c float64) []int {
	out := make([]int, len(s))
	for i, v := range s {
		if v > c {
			out[i] = 1
		}
	}
	return out
}
