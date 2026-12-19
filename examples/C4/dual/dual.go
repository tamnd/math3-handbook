// Package dual has the programs of Chapter 4 of C4: the dual function of a convex quadratic program and projected
// gradient ascent on it, the support vector machine solved through its dual by pairwise coordinate ascent, and
// the distribution of maximum entropy with given means found by Newton's method on its dual.
package dual

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/C1/linsys"
	"github.com/tamnd/math3-handbook/examples/C4/kkt"
)

// DualValue returns the dual function q(λ) of "minimize ½ xᵀQx + cᵀx subject to Ax ≤ b", the minimizer x(λ) of
// the Lagrange function, and the gradient Ax(λ) − b of q at λ. The factor f is a factorization of p.Q, which must
// be positive definite. The equations of p are not used.
func DualValue(p kkt.QP, f *linsys.LU, lam []float64) (q float64, x, grad []float64) {
	// region dual-value
	r := make([]float64, len(p.C)) // r = −(c + Aᵀλ)
	for k := range r {
		r[k] = -p.C[k]
	}
	for i, a := range p.A {
		addScaled(r, -lam[i], a)
	}
	x = f.Solve(r) // step 1: Qx = −(c + Aᵀλ)
	q = 0.5*dot(x, matVec(p.Q, x)) + dot(p.C, x)
	grad = make([]float64, len(p.A))
	for i, a := range p.A {
		grad[i] = dot(a, x) - p.B[i] // g_i(x(λ)), the partial derivative of q in λ_i
		q += lam[i] * grad[i]
	}
	// endregion
	return q, x, grad
}

// DualAscent climbs the dual function of p by the steps λ ← max(λ + s(Ax(λ) − b), 0), starting from λ = 0, and
// returns the last λ, the point x(λ) and the value q(λ).
func DualAscent(p kkt.QP, s float64, steps int) (lam, x []float64, q float64, err error) {
	f, err := linsys.Factor(p.Q, true)
	if err != nil {
		return nil, nil, 0, err
	}
	lam = make([]float64, len(p.A))
	var grad []float64
	for k := 0; k < steps; k++ {
		_, _, grad = DualValue(p, f, lam)
		for i := range lam {
			lam[i] = math.Max(lam[i]+s*grad[i], 0)
		}
	}
	q, x, _ = DualValue(p, f, lam)
	return lam, x, q, nil
}

// SVM solves the dual of the support vector machine for the points a with the labels y = ±1,
//
//	maximize Σ λ_k − ½ ‖Σ λ_k y_k a_k‖²  subject to  0 ≤ λ_k ≤ C,  Σ λ_k y_k = 0,
//
// by exact maximization over pairs (λ_i, λ_j). C = +∞ gives the hard margin. The sweeps over all pairs stop when
// no step is larger than tol. It returns the multipliers, the normal w = Σ λ_k y_k a_k and the intercept β, the
// mean of y_k − ⟨w, a_k⟩ over the k with tol < λ_k < C − tol. If there is no such k, the KKT conditions only
// bound β, and it returns the midpoint of the bounds.
func SVM(a [][]float64, y []float64, C, tol float64, sweeps int) (lam, w []float64, beta float64) {
	n := len(a)
	lam = make([]float64, n)
	w = make([]float64, len(a[0]))
	d := make([]float64, len(w))
	for s := 0; s < sweeps; s++ {
		moved := 0.0
		for i := 0; i < n; i++ {
			for j := 0; j < n; j++ {
				if i == j {
					continue
				}
				// region svm-pair
				for k := range d {
					d[k] = a[i][k] - a[j][k]
				}
				eta := dot(d, d) // the curvature of the dual along the pair
				if eta == 0 {
					continue
				}
				gi, gj := 1-y[i]*dot(w, a[i]), 1-y[j]*dot(w, a[j]) // partial derivatives of the dual
				t := (y[i]*gi - y[j]*gj) / eta
				lo1, hi1 := box(lam[i], y[i], C)  // keep λ_i + y_i t in [0, C]
				lo2, hi2 := box(lam[j], -y[j], C) // keep λ_j − y_j t in [0, C]
				t = math.Min(math.Max(t, math.Max(lo1, lo2)), math.Min(hi1, hi2))
				lam[i] += y[i] * t
				lam[j] -= y[j] * t
				addScaled(w, t, d) // w = Σ λ_k y_k a_k moves by t (a_i − a_j)
				// endregion
				moved = math.Max(moved, math.Abs(t))
			}
		}
		if moved <= tol {
			break
		}
	}
	free := 0
	for k := range a {
		if lam[k] > tol && lam[k] < C-tol {
			beta += y[k] - dot(w, a[k])
			free++
		}
	}
	if free > 0 {
		return lam, w, beta / float64(free)
	}
	lo, hi := math.Inf(-1), math.Inf(1)
	for k := range a {
		s := y[k] - dot(w, a[k]) // the β that puts a_k on the edge of the strip
		if (lam[k] <= tol) == (y[k] > 0) {
			lo = math.Max(lo, s)
		} else {
			hi = math.Min(hi, s)
		}
	}
	switch {
	case math.IsInf(lo, -1):
		return lam, w, hi
	case math.IsInf(hi, 1):
		return lam, w, lo
	}
	return lam, w, (lo + hi) / 2
}

// box returns the interval of the t with l + s t in [0, C], for s = ±1.
func box(l, s, C float64) (lo, hi float64) {
	if s > 0 {
		return -l, C - l
	}
	return l - C, l
}

// MaxEntropy returns the distribution p of largest entropy on the outcomes 1, ..., N with the given means
// Σ p_k f_k = m, where f_k is the feature vector of outcome k. It runs Newton's method with backtracking on the
// dual function φ(θ) = log Z(θ) − ⟨θ, m⟩, where Z(θ) = Σ exp⟨θ, f_k⟩, and returns θ, p and the number of Newton
// steps. The features must not lie in a hyperplane, and m must be interior to their convex hull.
func MaxEntropy(f [][]float64, m []float64, tol float64) (theta, p []float64, steps int, err error) {
	theta = make([]float64, len(m))
	for steps = 0; steps < 100; steps++ {
		// region max-entropy
		phi, g, H := entropyDual(f, m, theta) // φ(θ), its gradient E_θ f − m and its Hessian Cov_θ f
		if math.Sqrt(dot(g, g)) <= tol {
			break
		}
		lu, err := linsys.Factor(H, true)
		if err != nil {
			return nil, nil, steps, err
		}
		dir := lu.Solve(g) // the Newton step is −H⁻¹g
		t := 1.0
		for {
			next := append([]float64(nil), theta...)
			addScaled(next, -t, dir)
			if v, _, _ := entropyDual(f, m, next); v <= phi-0.25*t*dot(g, dir) || t < 1e-12 {
				theta = next
				break
			}
			t /= 2
		}
		// endregion
	}
	p = gibbs(f, theta)
	return theta, p, steps, nil
}

// gibbs returns the distribution p_k = exp⟨θ, f_k⟩ / Z(θ), computed with the largest exponent taken out.
func gibbs(f [][]float64, theta []float64) []float64 {
	p := make([]float64, len(f))
	top := math.Inf(-1)
	for k := range f {
		p[k] = dot(theta, f[k])
		top = math.Max(top, p[k])
	}
	z := 0.0
	for k := range p {
		p[k] = math.Exp(p[k] - top)
		z += p[k]
	}
	for k := range p {
		p[k] /= z
	}
	return p
}

// entropyDual returns φ(θ) = log Z(θ) − ⟨θ, m⟩, its gradient and its Hessian.
func entropyDual(f [][]float64, m, theta []float64) (phi float64, g []float64, H [][]float64) {
	top := math.Inf(-1)
	for k := range f {
		top = math.Max(top, dot(theta, f[k]))
	}
	z := 0.0
	for k := range f {
		z += math.Exp(dot(theta, f[k]) - top)
	}
	phi = top + math.Log(z) - dot(theta, m)
	p := gibbs(f, theta)
	d := len(m)
	mean := make([]float64, d)
	for k := range f {
		addScaled(mean, p[k], f[k])
	}
	g = make([]float64, d)
	H = make([][]float64, d)
	for r := 0; r < d; r++ {
		g[r] = mean[r] - m[r]
		H[r] = make([]float64, d)
		for k := range f {
			for c := 0; c < d; c++ {
				H[r][c] += p[k] * (f[k][r] - mean[r]) * (f[k][c] - mean[c])
			}
		}
	}
	return phi, g, H
}

// Entropy returns H(p) = −Σ p_k log p_k, with 0 log 0 = 0.
func Entropy(p []float64) float64 {
	h := 0.0
	for _, v := range p {
		if v > 0 {
			h -= v * math.Log(v)
		}
	}
	return h
}

func addScaled(y []float64, a float64, x []float64) {
	for i := range y {
		y[i] += a * x[i]
	}
}

func dot(a, b []float64) float64 {
	s := 0.0
	for i := range a {
		s += a[i] * b[i]
	}
	return s
}

func matVec(A [][]float64, x []float64) []float64 {
	y := make([]float64, len(A))
	for i := range A {
		y[i] = dot(A[i], x)
	}
	return y
}
