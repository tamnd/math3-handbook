// Package tori computes with maximal tori of compact groups. It finds the
// planes and the angles of a rotation, the eigenvalues of a unitary matrix and
// its place in the simplex T/W, and a maximal torus of a compact Lie algebra
// with its roots and its Weyl group. It holds the listings of G12 Lie Groups,
// Chapter 8 (Maximal tori and the Weyl group), Section 8.9.
//
// The text prints the parts of a file between a line
// "// region <name>" and the next line "// endregion".
package tori

import (
	"errors"
	"math"
	"math/cmplx"
	"sort"

	"github.com/tamnd/math3-handbook/examples/A1/jacobi"
	"github.com/tamnd/math3-handbook/examples/A2/cmat"
	"github.com/tamnd/math3-handbook/examples/A2/normal"
	"github.com/tamnd/math3-handbook/examples/G12/haar"
)

var (
	// ErrNotRotation reports a matrix that is not in SO(m).
	ErrNotRotation = errors.New("tori: the matrix is not a rotation")
	// ErrNotDiagonal reports that the eigenvectors were not found.
	ErrNotDiagonal = errors.New("tori: the basis does not diagonalize the matrix")
)

// lineSine is the bound below which a plane is treated as two lines. This
// makes an error of at most lineSine. A plane with a larger sine has an error
// of the order 1e-15/sine, because y is scaled by 1/sine.
const lineSine = 1e-7

type plane struct {
	x, y  []float64
	angle float64
}

// TorusForm returns P in SO(m) and angles with P^T Q P = R(angles), for a
// rotation Q of size m = 2n or 2n+1. The angles are in decreasing order in
// [0, pi]. For m = 2n the last one can be negative, with an absolute value
// that is at most the one before.
func TorusForm(q [][]float64) (p [][]float64, angles []float64, err error) {
	m := len(q)
	if haar.Defect(q) > 1e-9 || haar.Determinant(q) < 0 {
		return nil, nil, ErrNotRotation
	}
	s := make(jacobi.Matrix, m) // s = (Q + Q^T)/2
	for i := range s {
		s[i] = make([]float64, m)
		for j := range s[i] {
			s[i][j] = (q[i][j] + q[j][i]) / 2
		}
	}
	_, v, _ := jacobi.Eigen(s, 1e-15)
	var planes []plane
	var plus, minus [][]float64 // lines with Qx = x and with Qx = -x
	// region planes
	var used [][]float64
	for len(used) < m {
		x := largest(v, used) // of the eigenvectors, minus the part in used
		qx := apply(q, x)
		c := dot(x, qx)
		y := reduce(qx, append(used, x)) // y = sin(angle) times a unit vector
		if sin := length(y); sin > lineSine {
			y = normalize(reduce(normalize(y), append(used, x)))
			planes = append(planes, plane{x, y, math.Atan2(sin, c)})
			used = append(used, x, y)
			continue
		}
		if c > 0 {
			plus = append(plus, x)
		} else {
			minus = append(minus, x)
		}
		used = append(used, x)
	}
	// endregion
	for ; len(minus) > 1; minus = minus[2:] {
		planes = append(planes, plane{minus[0], minus[1], math.Pi})
	}
	for ; len(plus) > 1; plus = plus[2:] {
		planes = append(planes, plane{plus[0], plus[1], 0})
	}
	sort.SliceStable(planes, func(i, j int) bool { return planes[i].angle > planes[j].angle })
	p = make([][]float64, m)
	for i := range p {
		for _, e := range planes {
			p[i] = append(p[i], e.x[i], e.y[i])
		}
		if m%2 == 1 {
			p[i] = append(p[i], plus[0][i])
		}
	}
	for _, e := range planes {
		angles = append(angles, e.angle)
	}
	if haar.Determinant(p) < 0 { // the last column changes its sign
		for i := range p {
			p[i][m-1] = -p[i][m-1]
		}
		if m%2 == 0 {
			angles[len(angles)-1] *= -1
		}
	}
	return p, angles, nil
}

// Rotation returns P R(angles) P^T.
func Rotation(p [][]float64, angles []float64) [][]float64 {
	m := len(p)
	q := make([][]float64, m)
	for i := range q {
		q[i] = make([]float64, m)
		for j := range q[i] {
			for k, t := range angles {
				c, s := math.Cos(t), math.Sin(t)
				xi, yi, xj, yj := p[i][2*k], p[i][2*k+1], p[j][2*k], p[j][2*k+1]
				q[i][j] += c*(xi*xj+yi*yj) + s*(yi*xj-xi*yj)
			}
			if m%2 == 1 {
				q[i][j] += p[i][m-1] * p[j][m-1]
			}
		}
	}
	return q
}

// largest projects the columns of v away from the vectors in used and returns
// the longest of the results, with length 1.
func largest(v [][]float64, used [][]float64) []float64 {
	var best []float64
	for j := range v {
		x := make([]float64, len(v))
		for i := range x {
			x[i] = v[i][j]
		}
		if x = reduce(x, used); best == nil || length(x) > length(best) {
			best = x
		}
	}
	return normalize(reduce(normalize(best), used))
}

// reduce returns x minus its projection to the span of the orthonormal
// vectors in used.
func reduce(x []float64, used [][]float64) []float64 {
	z := append([]float64(nil), x...)
	for _, u := range used {
		c := dot(u, z)
		for i := range z {
			z[i] -= c * u[i]
		}
	}
	return z
}

func apply(a [][]float64, x []float64) []float64 {
	y := make([]float64, len(a))
	for i := range a {
		y[i] = dot(a[i], x)
	}
	return y
}

func dot(x, y []float64) float64 {
	var s float64
	for i := range x {
		s += x[i] * y[i]
	}
	return s
}

func length(x []float64) float64 { return math.Sqrt(dot(x, x)) }

// normalize returns x divided by its length.
func normalize(x []float64) []float64 {
	y := append([]float64(nil), x...)
	scale(y, 1/length(x))
	return y
}

func scale(x []float64, c float64) {
	for i := range x {
		x[i] *= c
	}
}

// UnitaryForm returns a unitary matrix V and angles with
// V^* U V = diag(e^{i angles}), for a unitary matrix U.
func UnitaryForm(u cmat.Matrix) (cmat.Matrix, []float64, error) {
	values, v, err := normal.Diagonalize(u, 1e-14)
	if err != nil {
		return nil, nil, err
	}
	angles := make([]float64, len(values))
	for k, z := range values {
		angles[k] = cmplx.Phase(z)
	}
	uv, _ := cmat.Mul(u, v)
	for i := range uv {
		for k, z := range values {
			if cmplx.Abs(uv[i][k]-z*v[i][k]) > 1e-10 {
				return nil, nil, ErrNotDiagonal
			}
		}
	}
	return v, angles, nil
}

// Alcove returns the angles of the class of diag(e^{i angles}) in SU(n) that
// satisfy t_1 >= ... >= t_n >= t_1 - 2 pi and have the sum 0.
//
// region alcove
func Alcove(angles []float64) []float64 {
	t, sum := make([]float64, len(angles)), 0.0
	for i, a := range angles {
		t[i] = a - 2*math.Pi*math.Floor(a/(2*math.Pi)) // now 0 <= t[i] < 2 pi
		sum += t[i]
	}
	sort.Sort(sort.Reverse(sort.Float64Slice(t)))
	k := int(math.Round(sum / (2 * math.Pi))) // det = 1, so the sum is 2 pi k
	low := append([]float64(nil), t[k:]...)
	for _, a := range t[:k] {
		low = append(low, a-2*math.Pi)
	}
	return low
}

// endregion
