package pathfollowing

import (
	"math"
)

// MatMul returns the product A B.
func MatMul(a, b Mat) Mat {
	n, m, p := len(a), len(b), len(b[0])
	c := make(Mat, n)
	for i := range c {
		c[i] = make([]float64, p)
		for k := 0; k < m; k++ {
			for j := 0; j < p; j++ {
				c[i][j] += a[i][k] * b[k][j]
			}
		}
	}
	return c
}

// Trace returns the sum of the diagonal entries.
func Trace(a Mat) float64 {
	s := 0.0
	for i := range a {
		s += a[i][i]
	}
	return s
}

// Frob returns the Frobenius norm.
func Frob(a Mat) float64 {
	s := 0.0
	for _, r := range a {
		s += Dot(r, r)
	}
	return math.Sqrt(s)
}

// Inner returns <A, B> = tr(A B) for symmetric A and B.
func Inner(a, b Mat) float64 {
	s := 0.0
	for i := range a {
		s += Dot(a[i], b[i])
	}
	return s
}

// Eigen returns the eigenvalues w and an orthogonal matrix Q of eigenvectors (as columns) of a symmetric
// matrix, by the cyclic method of Jacobi.
func Eigen(a Mat) (Vec, Mat) {
	n := len(a)
	b := Zeros(n)
	q := Zeros(n)
	for i := range b {
		copy(b[i], a[i])
		q[i][i] = 1
	}
	for range 100 {
		off := 0.0
		for i := 0; i < n; i++ {
			for j := i + 1; j < n; j++ {
				off += b[i][j] * b[i][j]
			}
		}
		if off < 1e-30 {
			break
		}
		for p := 0; p < n; p++ {
			for r := p + 1; r < n; r++ {
				if b[p][r] == 0 {
					continue
				}
				theta := (b[r][r] - b[p][p]) / (2 * b[p][r])
				t := math.Copysign(1, theta) / (math.Abs(theta) + math.Sqrt(theta*theta+1))
				c := 1 / math.Sqrt(t*t+1)
				s := t * c
				for k := 0; k < n; k++ { // columns p and r
					bkp, bkr := b[k][p], b[k][r]
					b[k][p], b[k][r] = c*bkp-s*bkr, s*bkp+c*bkr
				}
				for k := 0; k < n; k++ { // rows p and r
					bpk, brk := b[p][k], b[r][k]
					b[p][k], b[r][k] = c*bpk-s*brk, s*bpk+c*brk
				}
				for k := 0; k < n; k++ {
					qkp, qkr := q[k][p], q[k][r]
					q[k][p], q[k][r] = c*qkp-s*qkr, s*qkp+c*qkr
				}
			}
		}
	}
	w := make(Vec, n)
	for i := range w {
		w[i] = b[i][i]
	}
	return w, q
}

// Apply returns Q diag(f(w)) Q^T for the eigen decomposition of the symmetric matrix a.
func Apply(a Mat, f func(float64) float64) Mat {
	w, q := Eigen(a)
	n := len(a)
	c := Zeros(n)
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			for k := 0; k < n; k++ {
				c[i][j] += q[i][k] * f(w[k]) * q[j][k]
			}
		}
	}
	return c
}

// Sqrt returns the positive square root of a positive semidefinite matrix.
func Sqrt(a Mat) Mat { return Apply(a, math.Sqrt) }

// ScalingPoint returns W = X^{1/2} (X^{1/2} S X^{1/2})^{-1/2} X^{1/2}, the positive definite matrix with
// W S W = X.
func ScalingPoint(x, s Mat) Mat {
	// region scaling-point
	r := Sqrt(x)
	m := Apply(MatMul(MatMul(r, s), r), func(v float64) float64 { return 1 / math.Sqrt(v) })
	return MatMul(MatMul(r, m), r)
	// endregion
}

// Elliptope is the semidefinite program min <C, X> subject to X_ii = 1 and X positive semidefinite, with the dual
// max sum_i y_i subject to S = C - Diag(y) positive semidefinite.
type Elliptope struct{ C Mat }

// PD is a primal-dual point of an elliptope program.
type PD struct {
	X, S Mat
	Y    Vec
}

// Mu returns <X, S>/n.
func (p PD) Mu() float64 { return Inner(p.X, p.S) / float64(len(p.X)) }

// Proximity returns |X^{1/2} S X^{1/2} - mu I|_F / mu.
func (p PD) Proximity() float64 {
	r := Sqrt(p.X)
	m := MatMul(MatMul(r, p.S), r)
	mu := p.Mu()
	for i := range m {
		m[i][i] -= mu
	}
	return Frob(m) / mu
}

// Start returns X = I and S = C - Diag(y) = mu I + (the part of C off the diagonal), with
// mu = 4 |C - diag C|_F, so that the proximity is at most 1/4.
func (e Elliptope) Start() PD {
	n := len(e.C)
	off := 0.0
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			if i != j {
				off += e.C[i][j] * e.C[i][j]
			}
		}
	}
	mu := 4 * math.Sqrt(off)
	x, s, y := Zeros(n), Zeros(n), make(Vec, n)
	for i := 0; i < n; i++ {
		x[i][i] = 1
		y[i] = e.C[i][i] - mu
		for j := 0; j < n; j++ {
			s[i][j] = e.C[i][j]
		}
		s[i][i] = mu
	}
	return PD{X: x, S: s, Y: y}
}

// NTStep makes one full step along the Nesterov-Todd direction toward the point of the path with sigma mu. It
// solves Delta X + W Delta S W = sigma mu S^{-1} - X, diag Delta X = 0, Delta S = -Diag(Delta y).
func (e Elliptope) NTStep(p PD, sigma float64) (PD, error) {
	n := len(p.X)
	// region nt-step
	w := ScalingPoint(p.X, p.S)
	sinv := Apply(p.S, func(v float64) float64 { return 1 / v })
	mu := p.Mu()
	r := Zeros(n) // R = sigma mu S^{-1} - X
	for i := range r {
		for j := range r {
			r[i][j] = sigma*mu*sinv[i][j] - p.X[i][j]
		}
	}
	h, rhs := Zeros(n), make(Vec, n) // (W o W) dy = -diag R
	for i := range h {
		rhs[i] = -r[i][i]
		for j := range h {
			h[i][j] = w[i][j] * w[i][j]
		}
	}
	dy, err := Solve(h, rhs)
	if err != nil {
		return PD{}, err
	}
	// endregion
	x, s, y := Zeros(n), Zeros(n), Axpy(p.Y, 1, dy)
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			x[i][j] = p.X[i][j] + r[i][j]
			s[i][j] = e.C[i][j]
		}
		s[i][i] -= y[i]
	}
	// Delta X = R + W Diag(dy) W
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			v := 0.0
			for k := 0; k < n; k++ {
				v += w[i][k] * dy[k] * w[k][j]
			}
			x[i][j] += v
		}
	}
	return PD{X: x, S: s, Y: y}, nil
}

// ShortStepSDP makes k Nesterov-Todd steps with sigma = 1 - 1/(4 sqrt n), as in thm:pfol-nesterov-todd.
func (e Elliptope) ShortStepSDP(p PD, k int) ([]PD, error) {
	sigma := 1 - 0.25/math.Sqrt(float64(len(p.X)))
	out := []PD{p}
	for range k {
		q, err := e.NTStep(p, sigma)
		if err != nil {
			return nil, err
		}
		p = q
		out = append(out, p)
	}
	return out, nil
}

// LPStep makes one full primal-dual step for min <c, x> subject to A x = b, x >= 0, with the dual slack
// s = c - A^T y. With w_i = sqrt(x_i / s_i) it solves Delta x + w^2 Delta s = sigma mu / s - x, A Delta x = 0,
// Delta s = -A^T Delta y: the Nesterov-Todd direction for the cone of nonnegative vectors.
func LPStep(a Mat, x, y, s Vec, sigma float64) (Vec, Vec, Vec, error) {
	n, m := len(x), len(a)
	mu := Dot(x, s) / float64(n)
	r := make(Vec, n)
	for i := range r {
		r[i] = sigma*mu/s[i] - x[i]
	}
	h, rhs := Zeros(m), make(Vec, m) // (A D A^T) dy = -A r with D = diag(x/s)
	for i := 0; i < m; i++ {
		rhs[i] = -Dot(a[i], r)
		for j := 0; j < m; j++ {
			for k := 0; k < n; k++ {
				h[i][j] += a[i][k] * a[j][k] * x[k] / s[k]
			}
		}
	}
	dy, err := Solve(h, rhs)
	if err != nil {
		return nil, nil, nil, err
	}
	x2, y2, s2 := make(Vec, n), Axpy(y, 1, dy), make(Vec, n)
	for k := 0; k < n; k++ {
		ds := 0.0
		for i := 0; i < m; i++ {
			ds -= a[i][k] * dy[i]
		}
		x2[k] = x[k] + r[k] - x[k]/s[k]*ds
		s2[k] = s[k] + ds
	}
	return x2, y2, s2, nil
}
