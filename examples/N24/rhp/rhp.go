// Package rhp solves Riemann-Hilbert problems on the unit circle and on the
// segment [-1, 1]. It has the programs of N24, Chapter 8.
//
// A function on the circle is given by its values at the points
// exp(2 pi i j/n). The number n is a power of 2. Its Fourier coefficients c_k
// with -n/2 <= k < n/2 are stored in a slice of length n, and c_k has the place
// k mod n.
package rhp

import (
	"math"
	"math/cmplx"
)

// Func is a function of a complex variable.
type Func func(z complex128) complex128

// Winding returns the winding number around 0 of the closed curve g(s),
// 0 <= s <= 2 pi. It adds the changes of the argument over n steps. Each
// change must be smaller than pi.
func Winding(g func(s float64) complex128, n int) int {
	// region winding
	sum, last := 0.0, g(0)
	for j := 1; j <= n; j++ {
		next := g(2 * math.Pi * float64(j) / float64(n))
		sum += cmplx.Phase(next / last)
		last = next
	}
	return int(math.Round(sum / (2 * math.Pi)))
	// endregion
}

// Point returns exp(2 pi i j/n).
func Point(j, n int) complex128 {
	return cmplx.Exp(complex(0, 2*math.Pi*float64(j)/float64(n)))
}

// Sample returns the values of f at the n points of the circle.
func Sample(f Func, n int) []complex128 {
	v := make([]complex128, n)
	for j := range v {
		v[j] = f(Point(j, n))
	}
	return v
}

// Fourier returns the Fourier coefficients of the values v by the fast Fourier
// transform.
func Fourier(v []complex128) []complex128 {
	n := len(v)
	c := transform(v)
	for k := range c {
		c[k] /= complex(float64(n), 0)
	}
	return c
}

func transform(v []complex128) []complex128 {
	n := len(v)
	if n == 1 {
		return []complex128{v[0]}
	}
	if n%2 != 0 {
		panic("rhp: the number of points is not a power of 2")
	}
	even, odd := make([]complex128, n/2), make([]complex128, n/2)
	for j := range even {
		even[j], odd[j] = v[2*j], v[2*j+1]
	}
	a, b := transform(even), transform(odd)
	c := make([]complex128, n)
	for k := range a {
		w := b[k] * Point(-k, n)
		c[k], c[k+n/2] = a[k]+w, a[k]-w
	}
	return c
}

// Plus returns the sum of c_k z^k over 0 <= k < n/2. For |z| < 1 this is the
// Cauchy integral, and for |z| = 1 its limit from the inside.
func Plus(c []complex128, z complex128) complex128 {
	var sum complex128
	for k := len(c)/2 - 1; k >= 0; k-- {
		sum = sum*z + c[k]
	}
	return sum
}

// Minus returns minus the sum of c_k z^k over -n/2 <= k < 0. For |z| > 1 this is
// the Cauchy integral, and for |z| = 1 its limit from the outside.
func Minus(c []complex128, z complex128) complex128 {
	var sum complex128
	for k := len(c) / 2; k >= 1; k-- {
		sum = (sum + c[len(c)-k]) / z
	}
	return -sum
}

// Canonical is the canonical solution X of a problem on the unit circle: the
// index and the Fourier coefficients of log(t^(-Kappa) G).
type Canonical struct {
	Kappa int
	C     []complex128
}

// NewCanonical computes the canonical solution of the coefficient G with n
// points.
func NewCanonical(G Func, n int) Canonical {
	// region canonical
	kappa := Winding(func(s float64) complex128 {
		return G(cmplx.Exp(complex(0, s)))
	}, n)
	h := make([]complex128, n)
	last := G(1)
	h[0] = cmplx.Log(last)
	for j := 1; j < n; j++ {
		t := Point(j, n)
		next := cmplx.Pow(t, complex(float64(-kappa), 0)) * G(t)
		h[j] = h[j-1] + cmplx.Log(next/last)
		last = next
	}
	return Canonical{kappa, Fourier(h)}
	// endregion
}

// Inside returns X(z) for |z| < 1, and the limit from the inside for |z| = 1.
func (x Canonical) Inside(z complex128) complex128 {
	return cmplx.Exp(Plus(x.C, z))
}

// Outside returns X(z) for |z| > 1, and the limit from the outside for |z| = 1.
func (x Canonical) Outside(z complex128) complex128 {
	return cmplx.Pow(z, complex(float64(-x.Kappa), 0)) * cmplx.Exp(Minus(x.C, z))
}

// Density returns the Fourier coefficients of g/X+, where X+ is the limit of
// the canonical solution from the inside.
func (x Canonical) Density(g Func) []complex128 {
	return Fourier(Sample(func(t complex128) complex128 {
		return g(t) / x.Inside(t)
	}, len(x.C)))
}

// Moments returns the integrals of g(t) t^m/X+(t) dt over the circle for
// 0 <= m < count.
func (x Canonical) Moments(g Func, count int) []complex128 {
	d := x.Density(g)
	out := make([]complex128, count)
	for m := range out {
		out[m] = 2i * math.Pi * d[len(d)-m-1]
	}
	return out
}

// Dominant returns a solution of a phi + b S phi = f at the n points of the
// circle, and the index. The polynomial with the coefficients p is the free
// part; its degree must be smaller than the index.
func Dominant(a, b, f Func, p []complex128, n int) ([]complex128, int) {
	// region dominant
	G := func(t complex128) complex128 { return (a(t) - b(t)) / (a(t) + b(t)) }
	x := NewCanonical(G, n)
	z := func(t complex128) complex128 { return (a(t) + b(t)) * x.Inside(t) }
	c := Fourier(Sample(func(t complex128) complex128 { return f(t) / z(t) }, n))
	phi := Sample(func(t complex128) complex128 {
		var q complex128
		for k := len(p) - 1; k >= 0; k-- {
			q = q*t + p[k]
		}
		s := Plus(c, t) + Minus(c, t) // S(f/Z)
		return (a(t)*f(t) - b(t)*z(t)*s + b(t)*z(t)*q) / (a(t)*a(t) - b(t)*b(t))
	}, n)
	return phi, x.Kappa
	// endregion
}

// Power returns ((z - 1)/(z + 1))^gamma, the branch off [-1, 1] that is 1 at
// infinity.
func Power(z, gamma complex128) complex128 {
	return cmplx.Exp(gamma * cmplx.Log((z-1)/(z+1)))
}

// Airfoil returns the solution at x of (1/pi) PV int phi(t)/(t - x) dt = f(x)
// on (-1, 1) in the class of functions that are bounded at -1 if left is true,
// and bounded at 1 if right is true. The free constant is 0 if there is one. If
// left and right are both true, the integral of f(t)/sqrt(1 - t^2) must be 0.
func Airfoil(f func(float64) float64, left, right bool, x float64, n int) float64 {
	// region airfoil
	q := math.Sqrt(1 - x*x)
	weight := func(t float64) float64 { return 1 } // r(t) sqrt(1 - t^2), r = 1/q
	own := 0.0                                     // PV int r(t)/(t - x) dt
	switch {
	case left && !right:
		q = math.Sqrt((1 + x) / (1 - x))
		weight, own = func(t float64) float64 { return 1 - t }, -math.Pi
	case right && !left:
		q = math.Sqrt((1 - x) / (1 + x))
		weight, own = func(t float64) float64 { return 1 + t }, math.Pi
	case !left && !right:
		q = 1 / math.Sqrt(1-x*x)
		weight, own = func(t float64) float64 { return 1 - t*t }, -math.Pi*x
	}
	sum := f(x) * own
	for j := 0; j < n; j++ {
		t := math.Cos(math.Pi * (float64(j) + 0.5) / float64(n))
		sum += math.Pi / float64(n) * weight(t) * (f(t) - f(x)) / (t - x)
	}
	return -q * sum / math.Pi
	// endregion
}

// Hilbert is a solution F(z) = z^Kappa exp(q(z)) K(z) of Re(conj(lambda) F) = c
// on the unit circle. Q and K hold the power series of q and K.
type Hilbert struct {
	Kappa int
	Q, K  []complex128
}

// NewHilbert computes a solution with n points. For a negative index the
// solution is holomorphic only if the first -Kappa coefficients of K are 0.
func NewHilbert(lambda, c Func, n int) Hilbert {
	x := NewCanonical(lambda, n)
	h := make([]complex128, n) // log(t^(-Kappa) lambda)
	for j := range h {
		t := Point(j, n)
		h[j] = Plus(x.C, t) - Minus(x.C, t)
	}
	omega := make([]complex128, n)
	for j := range h {
		omega[j] = complex(imag(h[j]), 0)
	}
	q := schwarz(omega)
	for k := range q {
		q[k] *= 1i
	}
	c1 := make([]complex128, n)
	for j := range c1 {
		t := Point(j, n)
		c1[j] = c(t) / complex(math.Exp(real(h[j])+real(Plus(q, t))), 0)
	}
	return Hilbert{x.Kappa, q, schwarz(c1)}
}

// schwarz returns the coefficients of the holomorphic function in the disc
// whose real part on the circle has the real values v, and whose value at 0 is
// real.
func schwarz(v []complex128) []complex128 {
	c := Fourier(v)
	for k := range c {
		if k >= len(c)/2 {
			c[k] = 0
		} else if k > 0 {
			c[k] *= 2
		}
	}
	return c
}

// At returns F(z) for 0 < |z| <= 1.
func (h Hilbert) At(z complex128) complex128 {
	return cmplx.Pow(z, complex(float64(h.Kappa), 0)) * cmplx.Exp(Plus(h.Q, z)) * Plus(h.K, z)
}

// Laurent is a matrix function on the circle: G(t) is the sum of G[j] t^j.
type Laurent map[int][][]complex128

// Count returns the dimension of the space of the solutions of Phi+ = G Phi-,
// where Phi is a column of size functions, for which Phi(z) z^(-m) is bounded
// at infinity and Phi- has only the powers t^k with k >= -depth.
func Count(G Laurent, size, m, depth int) int {
	// region count
	low := 0
	for j := range G {
		low = min(low, j)
	}
	cols := (m + depth + 1) * size // the unknown coefficients of Phi-
	var rows [][]complex128
	for n := -1; n >= low-depth; n-- { // the coefficients of t^n in G Phi- are 0
		for i := 0; i < size; i++ {
			row := make([]complex128, cols)
			for k := -depth; k <= m; k++ {
				if g, ok := G[n-k]; ok {
					copy(row[(k+depth)*size:], g[i])
				}
			}
			rows = append(rows, row)
		}
	}
	return cols - rank(rows, 1e-10)
	// endregion
}

func rank(m [][]complex128, tol float64) int {
	r := 0
	for c := 0; len(m) > 0 && c < len(m[0]) && r < len(m); c++ {
		best := r
		for i := r; i < len(m); i++ {
			if cmplx.Abs(m[i][c]) > cmplx.Abs(m[best][c]) {
				best = i
			}
		}
		if cmplx.Abs(m[best][c]) <= tol {
			continue
		}
		m[r], m[best] = m[best], m[r]
		for i := r + 1; i < len(m); i++ {
			f := m[i][c] / m[r][c]
			for k := c; k < len(m[i]); k++ {
				m[i][k] -= f * m[r][k]
			}
		}
		r++
	}
	return r
}

// MatrixFunc is a square matrix function on the circle.
type MatrixFunc func(t complex128) [][]complex128

// Neumann returns the partial sums of the series for the limit from the outside
// of the solution of Phi+ = (I + delta) Phi-, Phi(infinity) = I. The entry
// [m][i][k] holds the Fourier coefficients of the entry (i, k) of the sum of the
// first m+1 terms.
func Neumann(delta MatrixFunc, terms, n int) [][][][]complex128 {
	// region neumann
	size := len(delta(1))
	term, sum := constant(size, n), constant(size, n)
	var out [][][][]complex128
	for m := 0; ; m++ {
		out = append(out, coefficients(sum))
		if m == terms-1 {
			return out
		}
		next := zero(size, n)
		for j := 0; j < n; j++ {
			d := delta(Point(j, n))
			for i := range d {
				for k := range d {
					for l := range d {
						next[i][k][j] += d[i][l] * term[l][k][j]
					}
				}
			}
		}
		for i := range next {
			for k := range next[i] {
				c := Fourier(next[i][k])
				for j := range c { // the term is -P_-(delta * the last term)
					next[i][k][j] = Minus(c, Point(j, n))
					sum[i][k][j] += next[i][k][j]
				}
			}
		}
		term = next
	}
	// endregion
}

func zero(size, n int) [][][]complex128 {
	m := make([][][]complex128, size)
	for i := range m {
		m[i] = make([][]complex128, size)
		for k := range m[i] {
			m[i][k] = make([]complex128, n)
		}
	}
	return m
}

func constant(size, n int) [][][]complex128 {
	m := zero(size, n)
	for i := range m {
		for j := range m[i][i] {
			m[i][i][j] = 1
		}
	}
	return m
}

func coefficients(m [][][]complex128) [][][]complex128 {
	out := make([][][]complex128, len(m))
	for i := range m {
		for k := range m[i] {
			out[i] = append(out[i], Fourier(m[i][k]))
		}
	}
	return out
}
