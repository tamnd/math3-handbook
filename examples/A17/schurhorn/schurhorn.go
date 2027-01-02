// Package schurhorn builds real symmetric matrices with a given diagonal and
// given eigenvalues, and checks the theorems of Chapter 4.
//
// A17, Chapter 4: The Schur-Horn theorem and Lidskii's theorem. Rotation is
// the plane rotation R_jk(theta) of Section 4.3, and Angle finds the angle of
// the lemma on one rotation. Horn follows the T-transforms of part 1 of the
// lemma on transfers of Chapter 3 with one rotation each, so it uses at most
// n - 1 rotations. Pinch and PinchAverage compute the pinching of Section 4.4
// in two ways. Eigvals computes the eigenvalues of a real symmetric matrix by
// the method of Jacobi, the largest first, and Majorized compares two lists.
// The tests check the examples of the chapter and the theorems of Schur,
// Horn and Lidskii on random matrices. Each region "// region <name>" ends at
// the next line "// endregion".
package schurhorn

import (
	"errors"
	"math"
	"math/cmplx"
	"sort"
)

// region matrices

// Matrix is a dense real matrix, stored by rows.
type Matrix [][]float64

// New returns the zero matrix with m rows and n columns.
func New(m, n int) Matrix {
	a := make(Matrix, m)
	for i := range a {
		a[i] = make([]float64, n)
	}
	return a
}

// Diag returns the diagonal matrix with the entries d.
func Diag(d []float64) Matrix {
	a := New(len(d), len(d))
	for i, x := range d {
		a[i][i] = x
	}
	return a
}

// Clone returns a copy of a.
func (a Matrix) Clone() Matrix {
	b := make(Matrix, len(a))
	for i := range a {
		b[i] = append([]float64(nil), a[i]...)
	}
	return b
}

// T returns the transpose of a.
func (a Matrix) T() Matrix {
	b := New(len(a[0]), len(a))
	for i := range a {
		for j := range a[i] {
			b[j][i] = a[i][j]
		}
	}
	return b
}

// Mul returns the product ab.
func Mul(a, b Matrix) Matrix {
	c := New(len(a), len(b[0]))
	for i := range a {
		for l := range b {
			if a[i][l] == 0 {
				continue
			}
			for j := range b[l] {
				c[i][j] += a[i][l] * b[l][j]
			}
		}
	}
	return c
}

// Diagonal returns the diagonal entries of a square matrix.
func (a Matrix) Diagonal() []float64 {
	d := make([]float64, len(a))
	for i := range a {
		d[i] = a[i][i]
	}
	return d
}

// endregion

// region eigenvalues

// Eigvals returns the eigenvalues of the real symmetric matrix a, the largest
// first. It uses the cyclic method of Jacobi.
func Eigvals(a Matrix) []float64 {
	w := a.Clone()
	n := len(w)
	for sweep := 0; sweep < 100; sweep++ {
		off := 0.0
		for p := 0; p < n; p++ {
			for q := p + 1; q < n; q++ {
				off += w[p][q] * w[p][q]
			}
		}
		if off < 1e-30 {
			break
		}
		for p := 0; p < n; p++ {
			for q := p + 1; q < n; q++ {
				if w[p][q] == 0 {
					continue
				}
				// Choose c, s with the entry (p, q) of the rotated matrix 0.
				tau := (w[q][q] - w[p][p]) / (2 * w[p][q])
				t := math.Copysign(1, tau) / (math.Abs(tau) + math.Sqrt(1+tau*tau))
				c := 1 / math.Sqrt(1+t*t)
				s := t * c
				for i := 0; i < n; i++ {
					x, y := w[i][p], w[i][q]
					w[i][p], w[i][q] = c*x-s*y, s*x+c*y
				}
				for i := 0; i < n; i++ {
					x, y := w[p][i], w[q][i]
					w[p][i], w[q][i] = c*x-s*y, s*x+c*y
				}
			}
		}
	}
	return Down(w.Diagonal())
}

// Down returns a copy of x in decreasing order.
func Down(x []float64) []float64 {
	y := append([]float64(nil), x...)
	sort.Sort(sort.Reverse(sort.Float64Slice(y)))
	return y
}

// Majorized reports whether x is majorized by y, up to the tolerance tol:
// the sums of the k largest entries of x are at most those of y, and the
// totals agree.
func Majorized(x, y []float64, tol float64) bool {
	if len(x) != len(y) {
		return false
	}
	xs, ys := Down(x), Down(y)
	sx, sy := 0.0, 0.0
	for i := range xs {
		sx += xs[i]
		sy += ys[i]
		if sx > sy+tol {
			return false
		}
	}
	return math.Abs(sx-sy) <= tol
}

// endregion

// region rotation

// Rotation returns the n by n rotation R_jk(theta) of Section 4.3: it agrees
// with I except for r_jj = r_kk = cos theta, r_jk = -sin theta and
// r_kj = sin theta.
func Rotation(n, j, k int, theta float64) Matrix {
	r := Diag(make([]float64, n))
	for i := range r {
		r[i][i] = 1
	}
	c, s := math.Cos(theta), math.Sin(theta)
	r[j][j], r[k][k] = c, c
	r[j][k], r[k][j] = -s, s
	return r
}

// Conjugate returns R A R^T.
func Conjugate(r, a Matrix) Matrix {
	return Mul(Mul(r, a), r.T())
}

// ErrNotBetween says that the target lies outside the interval of the two
// diagonal entries.
var ErrNotBetween = errors.New("schurhorn: t is not between a_jj and a_kk")

// Angle returns theta in [0, pi/2] such that R_jk(theta) A R_jk(theta)^T has
// the entry t at the place (j, j). The function g of the lemma is
// a_jj cos^2 - 2 a_jk sin cos + a_kk sin^2. If a_jk = 0, Angle solves
// g(theta) = t in closed form; otherwise it bisects, as in the proof by the
// intermediate value theorem.
func Angle(a Matrix, j, k int, t float64) (float64, error) {
	p, q, b := a[j][j], a[k][k], a[j][k]
	lo, hi := math.Min(p, q), math.Max(p, q)
	if t < lo-1e-12 || t > hi+1e-12 {
		return 0, ErrNotBetween
	}
	if p == q {
		return 0, nil
	}
	if b == 0 {
		c2 := math.Min(1, math.Max(0, (t-q)/(p-q)))
		return math.Acos(math.Sqrt(c2)), nil
	}
	g := func(th float64) float64 {
		c, s := math.Cos(th), math.Sin(th)
		return p*c*c - 2*b*s*c + q*s*s - t
	}
	x, y := 0.0, math.Pi/2
	gx := g(x)
	for i := 0; i < 200 && y-x > 1e-15; i++ {
		m := (x + y) / 2
		if gm := g(m); (gm > 0) == (gx > 0) {
			x, gx = m, gm
		} else {
			y = m
		}
	}
	return (x + y) / 2, nil
}

// endregion

// region horn

// ErrNotMajorized says that d is not majorized by lambda.
var ErrNotMajorized = errors.New("schurhorn: d is not majorized by lambda")

// Step is one rotation of the method: R_JK(Theta).
type Step struct {
	J, K  int
	Theta float64
}

// Horn returns a real symmetric matrix with the diagonal d and the
// eigenvalues lambda, and the rotations that it used. It follows the proof of
// Horn's theorem: start with diag(lambda) in decreasing order, carry out the
// T-transforms of part 1 of the lemma on transfers with one rotation each,
// and put the diagonal in the order of d at the end. The result is
// P R_r ... R_1 diag(lambda) (P R_r ... R_1)^T with r <= n - 1.
func Horn(d, lambda []float64) (Matrix, []Step, error) {
	const tol = 1e-9
	if !Majorized(d, lambda, tol) {
		return nil, nil, ErrNotMajorized
	}
	n := len(d)
	x, y := Down(d), Down(lambda)
	a := Diag(y)
	var steps []Step
	for {
		// j is the largest place with y_j > x_j.
		j := -1
		for i := range y {
			if y[i] > x[i]+tol {
				j = i
			}
		}
		if j < 0 {
			break
		}
		// k is the first place after j with y_k < x_k.
		k := j + 1
		for k < n && y[k] >= x[k]-tol {
			k++
		}
		if k == n {
			break
		}
		delta := math.Min(y[j]-x[j], x[k]-y[k])
		target := a[j][j] - delta
		th, err := Angle(a, j, k, target)
		if err != nil {
			return nil, nil, err
		}
		a = Conjugate(Rotation(n, j, k, th), a)
		steps = append(steps, Step{j, k, th})
		y[j] -= delta
		y[k] += delta
	}
	// Put the diagonal in the order of d: d_i = x_pi(i).
	pi := make([]int, n)
	used := make([]bool, n)
	for i := range d {
		best := -1
		for l := range x {
			if !used[l] && (best < 0 || math.Abs(x[l]-d[i]) < math.Abs(x[best]-d[i])) {
				best = l
			}
		}
		used[best] = true
		pi[i] = best
	}
	b := New(n, n)
	for i := range b {
		for l := range b[i] {
			b[i][l] = a[pi[i]][pi[l]]
		}
	}
	return b, steps, nil
}

// endregion

// region pinching

// CMatrix is a dense complex matrix, stored by rows.
type CMatrix [][]complex128

// Pinch returns the pinching of a for the blocks of the given sizes: the
// diagonal blocks of a, and 0 elsewhere.
func Pinch(a CMatrix, sizes []int) CMatrix {
	block := blocks(sizes)
	c := make(CMatrix, len(a))
	for i := range a {
		c[i] = make([]complex128, len(a))
		for l := range a {
			if block[i] == block[l] {
				c[i][l] = a[i][l]
			}
		}
	}
	return c
}

// PinchAverage returns the average of the k matrices W^m a W^{-m}, m = 0, ...,
// k - 1, where k is the number of blocks and W is the diagonal matrix with
// the entry omega^(p-1) on the block p, omega = exp(2 pi i/k). By the
// proposition of Section 4.4 this is the pinching of a.
func PinchAverage(a CMatrix, sizes []int) CMatrix {
	block := blocks(sizes)
	k := len(sizes)
	omega := cmplx.Exp(complex(0, 2*math.Pi/float64(k)))
	c := make(CMatrix, len(a))
	for i := range a {
		c[i] = make([]complex128, len(a))
		for l := range a {
			for m := 0; m < k; m++ {
				w := cmplx.Pow(omega, complex(float64(m*(block[i]-block[l])), 0))
				c[i][l] += w * a[i][l]
			}
			c[i][l] /= complex(float64(k), 0)
		}
	}
	return c
}

func blocks(sizes []int) []int {
	var b []int
	for p, s := range sizes {
		for i := 0; i < s; i++ {
			b = append(b, p)
		}
	}
	return b
}

// Realify returns the real symmetric 2n by 2n matrix (X, -Y; Y, X) of the
// Hermitian matrix a = X + iY. Each eigenvalue of a appears twice in it.
func Realify(a CMatrix) Matrix {
	n := len(a)
	r := New(2*n, 2*n)
	for i := range a {
		for l := range a {
			x, y := real(a[i][l]), imag(a[i][l])
			r[i][l], r[i+n][l+n] = x, x
			r[i][l+n], r[i+n][l] = -y, y
		}
	}
	return r
}

// HermEigvals returns the eigenvalues of the Hermitian matrix a, the largest
// first.
func HermEigvals(a CMatrix) []float64 {
	e := Eigvals(Realify(a))
	out := make([]float64, len(a))
	for i := range out {
		out[i] = e[2*i]
	}
	return out
}

// endregion
