// Package spectralmeasure computes spectral measures of the discrete Laplacian
// and Gauss rules by the Lanczos process. It goes with Chapter 3 of volume N12,
// Spectral Theory.
//
// The discrete Laplacian on l^2(Z) is (Delta u)(n) = u(n+1) + u(n-1) - 2u(n),
// and A = -Delta. The spectral measure of the unit vector delta_0 for A is the
// arcsine law on [0, 4], with the density 1/(pi sqrt(l (4 - l))) and the
// moments C(2k, k). The Lanczos process turns A and a unit vector x into a
// Jacobi matrix J_N, and the eigenvalues of J_N with the squares of the first
// components of its eigenvectors are the nodes and the weights of the Gauss
// rule with N nodes for the spectral measure of x.
package spectralmeasure

import (
	"errors"
	"math"
)

// Operator applies a self-adjoint operator: it sets y = A x.
type Operator func(x, y []float64)

// MinusLaplacian returns -Delta on the window {-l, ..., l} of Z, with the
// entries outside the window set to 0. Index j of a vector holds n = j - l.
// The window is exact for a vector supported in {-m, ..., m} as long as m < l.
func MinusLaplacian(l int) (Operator, int) {
	size := 2*l + 1
	return func(x, y []float64) {
		for j := 0; j < size; j++ {
			s := 2 * x[j]
			if j > 0 {
				s -= x[j-1]
			}
			if j < size-1 {
				s -= x[j+1]
			}
			y[j] = s
		}
	}, size
}

// Moments returns the moments m_j = <delta_0, A^j delta_0> for j = 0, ..., k
// of A = -Delta on l^2(Z), computed by integer powers of A on a window that
// holds the support {-j, ..., j} of A^j delta_0. The entries of A^j delta_0
// are at most 4^j in absolute value, so int64 is exact for k <= 30.
func Moments(k int) []int64 {
	l := k + 1
	u := make([]int64, 2*l+1)
	v := make([]int64, 2*l+1)
	u[l] = 1
	m := make([]int64, k+1)
	// region moments
	for j := 0; j <= k; j++ {
		m[j] = u[l] // <delta_0, A^j delta_0>
		for i := 1; i < 2*l; i++ {
			v[i] = 2*u[i] - u[i-1] - u[i+1] // (A u)(n) = 2u(n) - u(n-1) - u(n+1)
		}
		u, v = v, u
	}
	// endregion
	return m
}

// CentralBinomial returns C(2k, k), exact for k <= 30.
func CentralBinomial(k int) int64 {
	c := int64(1)
	for j := 1; j <= k; j++ {
		// C(2j, j) = C(2j-2, j-1) (2j)(2j-1) / j^2, and the division is exact
		c = c * int64(2*(2*j-1)) / int64(j)
	}
	return c
}

// ArcsineDensity is the density 1/(pi sqrt(l (4 - l))) of the spectral
// measure of delta_0 for -Delta on l^2(Z), for 0 < l < 4, and 0 elsewhere.
func ArcsineDensity(l float64) float64 {
	if l <= 0 || l >= 4 {
		return 0
	}
	return 1 / (math.Pi * math.Sqrt(l*(4-l)))
}

// ErrBreakdown says that the Krylov space of x has a dimension below the
// number of steps asked for: the spectral measure of x has fewer atoms.
var ErrBreakdown = errors.New("spectralmeasure: the Lanczos process broke down")

// Lanczos runs n steps of the Lanczos process for the operator a and the
// vector x, which it normalizes, on vectors of the given size. It returns the
// diagonal alpha_1, ..., alpha_n and the off-diagonal beta_1, ..., beta_{n-1}
// of the Jacobi matrix J_n. Each new vector is orthogonalized again against
// all the earlier ones, which keeps them orthonormal in floating point.
func Lanczos(a Operator, size int, x []float64, n int) (alpha, beta []float64, err error) {
	q := make([][]float64, 0, n)
	nx := norm(x)
	if nx == 0 {
		return nil, nil, ErrBreakdown
	}
	v := make([]float64, size)
	for i := range v {
		v[i] = x[i] / nx
	}
	w := make([]float64, size)
	// region lanczos
	for j := 0; j < n; j++ {
		q = append(q, append([]float64(nil), v...))
		a(v, w) // w = A q_j
		alpha = append(alpha, dot(v, w))
		// subtract from w its components along q_1, ..., q_j, twice (full Gram-Schmidt);
		// in exact arithmetic this leaves A q_j - alpha_j q_j - beta_{j-1} q_{j-1}
		for pass := 0; pass < 2; pass++ {
			for _, p := range q {
				c := dot(p, w)
				for i := range w {
					w[i] -= c * p[i]
				}
			}
		}
		if j == n-1 {
			break
		}
		b := norm(w)
		if b < 1e-13*math.Max(1, math.Abs(alpha[j])) {
			return alpha, beta, ErrBreakdown
		}
		beta = append(beta, b)
		for i := range v {
			v[i] = w[i] / b
		}
	}
	// endregion
	return alpha, beta, nil
}

// GaussRule returns the nodes and the weights of the Gauss rule of the Jacobi
// matrix with the diagonal alpha and the off-diagonal beta: the eigenvalues of
// J and the squares of the first components of its unit eigenvectors (Golub
// and Welsch). It uses the QL algorithm with implicit shifts and carries only
// the first row of the matrix of eigenvectors. The nodes are increasing.
func GaussRule(alpha, beta []float64) (nodes, weights []float64) {
	n := len(alpha)
	d := append([]float64(nil), alpha...)
	e := make([]float64, n)
	copy(e, beta)
	z := make([]float64, n) // the first row of the eigenvector matrix
	z[0] = 1
	for l := 0; l < n; l++ {
		for iter := 0; iter < 60; iter++ {
			m := l
			for ; m < n-1; m++ {
				dd := math.Abs(d[m]) + math.Abs(d[m+1])
				if math.Abs(e[m]) <= 0x1p-52*dd {
					break
				}
			}
			if m == l {
				break
			}
			g := (d[l+1] - d[l]) / (2 * e[l])
			r := math.Hypot(g, 1)
			g = d[m] - d[l] + e[l]/(g+math.Copysign(r, g))
			s, c, p := 1.0, 1.0, 0.0
			i := m - 1
			for ; i >= l; i-- {
				f := s * e[i]
				b := c * e[i]
				r = math.Hypot(f, g)
				e[i+1] = r
				if r == 0 {
					d[i+1] -= p
					e[m] = 0
					break
				}
				s, c = f/r, g/r
				g = d[i+1] - p
				r = (d[i]-g)*s + 2*c*b
				p = s * r
				d[i+1] = g + p
				g = c*r - b
				z[i+1], z[i] = s*z[i]+c*z[i+1], c*z[i]-s*z[i+1]
			}
			if r == 0 && i >= l {
				continue
			}
			d[l] -= p
			e[l] = g
			e[m] = 0
		}
	}
	// sort by node
	idx := make([]int, n)
	for i := range idx {
		idx[i] = i
	}
	for i := 1; i < n; i++ {
		for j := i; j > 0 && d[idx[j]] < d[idx[j-1]]; j-- {
			idx[j], idx[j-1] = idx[j-1], idx[j]
		}
	}
	nodes = make([]float64, n)
	weights = make([]float64, n)
	for k, i := range idx {
		nodes[k] = d[i]
		weights[k] = z[i] * z[i]
	}
	return nodes, weights
}

// CantorCoefficient returns |c(n)| for the Fourier coefficient
// c(n) = integral of e^{-2 pi i n t} d mu_c(t) of the Cantor measure, from the
// product |c(n)| = prod_{k >= 1} |cos(2 pi n / 3^k)|, cut when the factors
// differ from 1 by less than 1e-17.
func CantorCoefficient(n int) float64 {
	p := 1.0
	t := float64(n)
	for k := 1; k < 200; k++ {
		t /= 3
		f := math.Cos(2 * math.Pi * t)
		p *= math.Abs(f)
		if 1-math.Abs(f) < 1e-17 && t < 1e-9 {
			break
		}
	}
	return p
}

func dot(x, y []float64) float64 {
	s := 0.0
	for i := range x {
		s += x[i] * y[i]
	}
	return s
}

func norm(x []float64) float64 { return math.Sqrt(dot(x, x)) }
