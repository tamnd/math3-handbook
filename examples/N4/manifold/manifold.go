// Package manifold computes the stable and unstable manifolds of a saddle of
// a planar system x' = f(x, y), y' = g(x, y) (N4 Chapter 9,
// alg:lzn-unstable-manifold). It linearizes the field at the saddle, starts a
// short distance from the saddle along an eigenvector, and integrates the
// system forward in time for the unstable manifold and backward in time for
// the stable manifold.
package manifold

import (
	"errors"
	"math"

	"github.com/tamnd/math3-handbook/examples/N4/rk"
)

// Field is a planar vector field.
type Field func(x, y float64) (float64, float64)

// Matrix is a 2 by 2 matrix, stored by rows.
type Matrix [2][2]float64

// ErrNotSaddle reports that the Jacobian matrix has no eigenvalues of
// opposite signs.
var ErrNotSaddle = errors.New("manifold: the equilibrium is not a saddle")

// Jacobian approximates the Jacobian matrix of f at (x, y) by central
// differences with the step h.
func Jacobian(f Field, x, y, h float64) Matrix {
	f1, g1 := f(x+h, y)
	f2, g2 := f(x-h, y)
	f3, g3 := f(x, y+h)
	f4, g4 := f(x, y-h)
	return Matrix{
		{(f1 - f2) / (2 * h), (f3 - f4) / (2 * h)},
		{(g1 - g2) / (2 * h), (g3 - g4) / (2 * h)},
	}
}

// Saddle returns the eigenvalues ls < 0 < lu of a with unit eigenvectors vs
// and vu. It fails unless det(a) < 0.
func Saddle(a Matrix) (ls, lu float64, vs, vu [2]float64, err error) {
	tr := a[0][0] + a[1][1]
	det := a[0][0]*a[1][1] - a[0][1]*a[1][0]
	if det >= 0 {
		return 0, 0, vs, vu, ErrNotSaddle
	}
	r := math.Sqrt(tr*tr - 4*det)
	ls, lu = (tr-r)/2, (tr+r)/2
	return ls, lu, eigvec(a, ls), eigvec(a, lu), nil
}

// eigvec returns a unit vector v with a v = l v. It uses the row of a - l I
// with the larger entries, which is not zero since l is a simple eigenvalue.
func eigvec(a Matrix, l float64) [2]float64 {
	var v [2]float64
	if math.Hypot(a[0][0]-l, a[0][1]) >= math.Hypot(a[1][0], a[1][1]-l) {
		v = [2]float64{a[0][1], l - a[0][0]}
	} else {
		v = [2]float64{l - a[1][1], a[1][0]}
	}
	n := math.Hypot(v[0], v[1])
	return [2]float64{v[0] / n, v[1] / n}
}

// Branch starts at p + eps v and integrates the field with n steps of the
// classical Runge-Kutta method of size h, backward in time when backward is
// true. It stops early when the point leaves the disk of radius r about p.
// The points are returned in order, the first one being p + eps v.
func Branch(f Field, p, v [2]float64, eps, h float64, n int, backward bool, r float64) [][2]float64 {
	// region unstable-manifold
	s := 1.0
	if backward {
		s = -1
	}
	field := func(_ float64, z []float64) []float64 {
		u, w := f(z[0], z[1])
		return []float64{s * u, s * w}
	}
	z := []float64{p[0] + eps*v[0], p[1] + eps*v[1]}
	pts := [][2]float64{{z[0], z[1]}}
	for i := 0; i < n; i++ {
		z = rk.RK4(field, 0, z, h)
		pts = append(pts, [2]float64{z[0], z[1]})
		if math.Hypot(z[0]-p[0], z[1]-p[1]) > r {
			break
		}
	}
	return pts
	// endregion
}

// Manifolds returns the two branches of the unstable manifold and the two
// branches of the stable manifold of the saddle p, in this order.
func Manifolds(f Field, p [2]float64, eps, h float64, n int, r float64) ([4][][2]float64, error) {
	var out [4][][2]float64
	a := Jacobian(f, p[0], p[1], 1e-6)
	_, _, vs, vu, err := Saddle(a)
	if err != nil {
		return out, err
	}
	neg := func(v [2]float64) [2]float64 { return [2]float64{-v[0], -v[1]} }
	out[0] = Branch(f, p, vu, eps, h, n, false, r)
	out[1] = Branch(f, p, neg(vu), eps, h, n, false, r)
	out[2] = Branch(f, p, vs, eps, h, n, true, r)
	out[3] = Branch(f, p, neg(vs), eps, h, n, true, r)
	return out, nil
}
