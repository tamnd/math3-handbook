// Package rank computes the rank of the differential of a smooth map by singular values, finds the critical points
// of a function on a grid, and computes the Hopf map of S^3 onto S^2, for G4, Chapter 3.
package rank

import (
	"math"
	"math/cmplx"
	"sort"

	"github.com/tamnd/math3-handbook/examples/G4/tangent"
)

// region singular

// SingularValues returns the singular values of the m x n matrix a, largest first: the square roots of the
// eigenvalues of the n x n matrix a^T a, found by the cyclic Jacobi method.
func SingularValues(a [][]float64) []float64 {
	m, n := len(a), len(a[0])
	s := make([][]float64, n)
	for i := range s {
		s[i] = make([]float64, n)
		for j := 0; j < n; j++ {
			for k := 0; k < m; k++ {
				s[i][j] += a[k][i] * a[k][j]
			}
		}
	}
	for sweep := 0; sweep < 100; sweep++ {
		off := 0.0
		for p := 0; p < n; p++ {
			for q := p + 1; q < n; q++ {
				off += s[p][q] * s[p][q]
			}
		}
		if off < 1e-30 {
			break
		}
		for p := 0; p < n; p++ {
			for q := p + 1; q < n; q++ {
				if s[p][q] == 0 {
					continue
				}
				// the rotation in the (p, q) plane that makes s[p][q] zero
				theta := (s[q][q] - s[p][p]) / (2 * s[p][q])
				t := math.Copysign(1, theta) / (math.Abs(theta) + math.Sqrt(theta*theta+1))
				c := 1 / math.Sqrt(t*t+1)
				sn := t * c
				for k := 0; k < n; k++ {
					skp, skq := s[k][p], s[k][q]
					s[k][p], s[k][q] = c*skp-sn*skq, sn*skp+c*skq
				}
				for k := 0; k < n; k++ {
					spk, sqk := s[p][k], s[q][k]
					s[p][k], s[q][k] = c*spk-sn*sqk, sn*spk+c*sqk
				}
			}
		}
	}
	out := make([]float64, n)
	for i := range out {
		out[i] = math.Sqrt(math.Max(s[i][i], 0))
	}
	sort.Sort(sort.Reverse(sort.Float64Slice(out)))
	return out
}

// endregion

// region rank

// Rank returns the numerical rank of a: the number of its singular values above tol times the larger of 1 and the
// largest singular value.
func Rank(a [][]float64, tol float64) int {
	sv := SingularValues(a)
	r := 0
	for _, s := range sv {
		if s > tol*math.Max(sv[0], 1) {
			r++
		}
	}
	return r
}

// RankAt returns the numerical rank of the Jacobian matrix of f at x, by central differences with the step h.
func RankAt(f tangent.Map, x []float64, h, tol float64) int {
	return Rank(tangent.Jacobian(f, x, h), tol)
}

// endregion

// region critical

// Critical returns the critical points of a function f on the rectangle [u0, u1) x [v0, v1), which the program
// treats as a torus of angles. It scans an n x n grid for the points where the length of the gradient is smaller
// than at its eight neighbours, and refines each by Newton's method on the gradient.
func Critical(f func(x []float64) float64, u0, u1, v0, v1 float64, n int) [][]float64 {
	h := 1e-4
	grad := func(x []float64) []float64 {
		return []float64{
			tangent.Derivation(f, x, []float64{1, 0}, h),
			tangent.Derivation(f, x, []float64{0, 1}, h),
		}
	}
	du, dv := (u1-u0)/float64(n), (v1-v0)/float64(n)
	g := make([][]float64, n)
	for i := range g {
		g[i] = make([]float64, n)
		for j := range g[i] {
			d := grad([]float64{u0 + float64(i)*du, v0 + float64(j)*dv})
			g[i][j] = math.Hypot(d[0], d[1])
		}
	}
	var out [][]float64
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			low := true
			for a := -1; a <= 1 && low; a++ {
				for b := -1; b <= 1; b++ {
					if (a != 0 || b != 0) && g[(i+a+n)%n][(j+b+n)%n] < g[i][j] {
						low = false
						break
					}
				}
			}
			if !low {
				continue
			}
			x := []float64{u0 + float64(i)*du, v0 + float64(j)*dv}
			for it := 0; it < 50; it++ {
				d := grad(x)
				hess := tangent.Jacobian(grad, x, 1e-3)
				det := hess[0][0]*hess[1][1] - hess[0][1]*hess[1][0]
				if det == 0 {
					break
				}
				s0 := (hess[1][1]*d[0] - hess[0][1]*d[1]) / det
				s1 := (hess[0][0]*d[1] - hess[1][0]*d[0]) / det
				x[0], x[1] = x[0]-s0, x[1]-s1
				if math.Hypot(s0, s1) < 1e-13 {
					break
				}
			}
			d := grad(x)
			if math.Hypot(d[0], d[1]) < 1e-8 {
				out = append(out, x)
			}
		}
	}
	return out
}

// TorusHeight is the height z of the upright torus with the radii 2 and 1 at the angles (u, v): the point is
// ((2 + cos v) cos u, sin v, (2 + cos v) sin u).
func TorusHeight(x []float64) float64 { return (2 + math.Cos(x[1])) * math.Sin(x[0]) }

// endregion

// region hopf

// Hopf returns the Hopf map of the point (z1, z2) of S^3 in C^2: the point (2 z1 conj(z2), |z1|^2 - |z2|^2) of
// S^2 in C x R = R^3.
func Hopf(z1, z2 complex128) [3]float64 {
	w := 2 * z1 * cmplx.Conj(z2)
	a, b := cmplx.Abs(z1), cmplx.Abs(z2)
	return [3]float64{real(w), imag(w), a*a - b*b}
}

// HopfReal is the Hopf map as a map from R^4 to R^3, with z1 = x0 + i x1 and z2 = x2 + i x3. Its formula makes
// sense on all of R^4, so tangent.Jacobian can differentiate it.
func HopfReal(x []float64) []float64 {
	p := Hopf(complex(x[0], x[1]), complex(x[2], x[3]))
	return p[:]
}

// Fibre returns the point e^{it} (z1, z2) of the fibre of the Hopf map through (z1, z2).
func Fibre(z1, z2 complex128, t float64) (complex128, complex128) {
	e := cmplx.Exp(complex(0, t))
	return e * z1, e * z2
}

// TangentBasis returns an orthonormal basis of the tangent space of S^3 at (z1, z2), as vectors of R^4: the
// direction i z of the fibre, then w = (-conj(z2), conj(z1)) and i w, which span the complex line orthogonal to z.
func TangentBasis(z1, z2 complex128) [3][]float64 {
	vec := func(a, b complex128) []float64 { return []float64{real(a), imag(a), real(b), imag(b)} }
	w1, w2 := -cmplx.Conj(z2), cmplx.Conj(z1)
	return [3][]float64{vec(1i*z1, 1i*z2), vec(w1, w2), vec(1i*w1, 1i*w2)}
}

// HopfDifferential returns the 3 x 3 matrix of dH at (z1, z2) in the basis TangentBasis of the tangent space of
// S^3 and the standard basis of R^3.
func HopfDifferential(z1, z2 complex128) [][]float64 {
	x := []float64{real(z1), imag(z1), real(z2), imag(z2)}
	basis := TangentBasis(z1, z2)
	out := make([][]float64, 3)
	for i := range out {
		out[i] = make([]float64, 3)
	}
	for j, v := range basis {
		col := tangent.Pushforward(HopfReal, x, v, 1e-6)
		for i := 0; i < 3; i++ {
			out[i][j] = col[i]
		}
	}
	return out
}

// endregion
