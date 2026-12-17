// Package rot3 computes exactly with rotations of space whose entries lie in
// the field Q(sqrt 5). This field holds the entries of the rotation groups of
// the tetrahedron, the cube and the icosahedron. The package finds the axis
// and the angle of a rotation, builds a rotation from its axis and angle, and
// generates a finite group of rotations from a list of generators.
package rot3

import (
	"fmt"
	"math"
	"math/big"
	"sort"
	"strings"
)

// Num is the number A + B sqrt(5) with rational A and B.
type Num struct{ A, B *big.Rat }

// Q returns the rational number n/d as a Num.
func Q(n, d int64) Num { return Num{big.NewRat(n, d), new(big.Rat)} }

// Phi is the golden ratio (1 + sqrt 5)/2.
func Phi() Num { return Num{big.NewRat(1, 2), big.NewRat(1, 2)} }

func (x Num) Add(y Num) Num {
	return Num{new(big.Rat).Add(x.A, y.A), new(big.Rat).Add(x.B, y.B)}
}

func (x Num) Sub(y Num) Num {
	return Num{new(big.Rat).Sub(x.A, y.A), new(big.Rat).Sub(x.B, y.B)}
}

func (x Num) Neg() Num { return Q(0, 1).Sub(x) }

func (x Num) Mul(y Num) Num {
	a := new(big.Rat).Mul(x.A, y.A)
	b := new(big.Rat).Mul(x.B, y.B)
	a.Add(a, b.Mul(b, big.NewRat(5, 1)))
	c := new(big.Rat).Mul(x.A, y.B)
	c.Add(c, new(big.Rat).Mul(x.B, y.A))
	return Num{a, c}
}

// Inv returns 1/x for x != 0, using (A + B s)(A - B s) = A^2 - 5 B^2.
func (x Num) Inv() Num {
	n := x.Mul(Num{x.A, new(big.Rat).Neg(x.B)}).A
	t := new(big.Rat).Inv(n)
	return Num{new(big.Rat).Mul(x.A, t), new(big.Rat).Neg(new(big.Rat).Mul(x.B, t))}
}

func (x Num) Equal(y Num) bool { return x.A.Cmp(y.A) == 0 && x.B.Cmp(y.B) == 0 }
func (x Num) IsZero() bool     { return x.A.Sign() == 0 && x.B.Sign() == 0 }

// Float returns x as a float64.
func (x Num) Float() float64 {
	a, _ := x.A.Float64()
	b, _ := x.B.Float64()
	return a + b*math.Sqrt(5)
}

func (x Num) String() string {
	switch {
	case x.B.Sign() == 0:
		return x.A.RatString()
	case x.A.Sign() == 0:
		return x.B.RatString() + "s5"
	}
	return x.A.RatString() + "+" + x.B.RatString() + "s5"
}

// Vec is a vector of space.
type Vec [3]Num

// Mat is a 3 x 3 matrix.
type Mat [3][3]Num

// Identity returns the identity matrix.
func Identity() Mat {
	var m Mat
	for i := 0; i < 3; i++ {
		for j := 0; j < 3; j++ {
			m[i][j] = Q(0, 1)
		}
		m[i][i] = Q(1, 1)
	}
	return m
}

// Ints returns the matrix with the given integer rows.
func Ints(r [3][3]int64) Mat {
	var m Mat
	for i := 0; i < 3; i++ {
		for j := 0; j < 3; j++ {
			m[i][j] = Q(r[i][j], 1)
		}
	}
	return m
}

// Mul returns the product a b.
func (a Mat) Mul(b Mat) Mat {
	var c Mat
	for i := 0; i < 3; i++ {
		for j := 0; j < 3; j++ {
			s := Q(0, 1)
			for k := 0; k < 3; k++ {
				s = s.Add(a[i][k].Mul(b[k][j]))
			}
			c[i][j] = s
		}
	}
	return c
}

// Apply returns a x.
func (a Mat) Apply(x Vec) Vec {
	var y Vec
	for i := 0; i < 3; i++ {
		y[i] = a[i][0].Mul(x[0]).Add(a[i][1].Mul(x[1])).Add(a[i][2].Mul(x[2]))
	}
	return y
}

// T returns the transpose of a.
func (a Mat) T() Mat {
	var b Mat
	for i := 0; i < 3; i++ {
		for j := 0; j < 3; j++ {
			b[i][j] = a[j][i]
		}
	}
	return b
}

// Trace returns the trace of a.
func (a Mat) Trace() Num { return a[0][0].Add(a[1][1]).Add(a[2][2]) }

// Det returns the determinant of a.
func (a Mat) Det() Num {
	d := Q(0, 1)
	for j := 0; j < 3; j++ {
		p := a[0][j].Mul(a[1][(j+1)%3]).Mul(a[2][(j+2)%3])
		m := a[0][j].Mul(a[1][(j+2)%3]).Mul(a[2][(j+1)%3])
		d = d.Add(p).Sub(m)
	}
	return d
}

// Equal reports whether a = b.
func (a Mat) Equal(b Mat) bool { return a.Key() == b.Key() }

// Key returns a string that identifies a, for use as a map key.
func (a Mat) Key() string {
	var sb strings.Builder
	for i := 0; i < 3; i++ {
		for j := 0; j < 3; j++ {
			sb.WriteString(a[i][j].String())
			sb.WriteByte(' ')
		}
	}
	return sb.String()
}

// IsRotation reports whether a is in SO(3).
func (a Mat) IsRotation() bool {
	return a.T().Mul(a).Equal(Identity()) && a.Det().Equal(Q(1, 1))
}

// Cross returns the matrix K of x -> w x x.
func Cross(w Vec) Mat {
	z := Q(0, 1)
	return Mat{
		{z, w[2].Neg(), w[1]},
		{w[2], z, w[0].Neg()},
		{w[1].Neg(), w[0], z},
	}
}

func (a Mat) add(b Mat) Mat {
	var c Mat
	for i := 0; i < 3; i++ {
		for j := 0; j < 3; j++ {
			c[i][j] = a[i][j].Add(b[i][j])
		}
	}
	return c
}

func (a Mat) scale(t Num) Mat {
	var c Mat
	for i := 0; i < 3; i++ {
		for j := 0; j < 3; j++ {
			c[i][j] = t.Mul(a[i][j])
		}
	}
	return c
}

// region axisangle
// AxisAngle returns a vector w along the axis of the rotation a and the cosine
// c of its angle t, with 0 <= t <= pi. If 0 < t < pi then w = sin(t) u for the
// unit axis u. If t = pi then w is a nonzero column of a + I. If a = I then w
// is zero and c = 1.
func AxisAngle(a Mat) (w Vec, c Num) {
	c = a.Trace().Sub(Q(1, 1)).Mul(Q(1, 2))
	half := Q(1, 2)
	w = Vec{
		a[2][1].Sub(a[1][2]).Mul(half),
		a[0][2].Sub(a[2][0]).Mul(half),
		a[1][0].Sub(a[0][1]).Mul(half),
	}
	if !c.Equal(Q(-1, 1)) {
		return w, c
	}
	b := a.add(Identity())
	for j := 0; j < 3; j++ {
		col := Vec{b[0][j], b[1][j], b[2][j]}
		if !col[0].IsZero() || !col[1].IsZero() || !col[2].IsZero() {
			return col, c
		}
	}
	return w, c
}

// endregion axisangle

// region rodrigues
// Rotation returns the rotation with the axis vector w = sin(t) u and the
// cosine c = cos(t), for c != -1. It is Rodrigues's formula
// I + sin(t) K + (1 - cos(t)) K^2 with K = Cross(u), written as
// I + W + W^2/(1 + c) with W = Cross(w), since (1 - c)/sin(t)^2 = 1/(1 + c).
func Rotation(w Vec, c Num) Mat {
	W := Cross(w)
	return Identity().add(W).add(W.Mul(W).scale(c.Add(Q(1, 1)).Inv()))
}

// endregion rodrigues

// region closure
// Generate returns the group generated by the rotations gens, which must
// generate a finite group. It multiplies the known elements by the
// generators until no new element appears.
func Generate(gens []Mat) []Mat {
	group := []Mat{Identity()}
	seen := map[string]bool{Identity().Key(): true}
	for i := 0; i < len(group); i++ {
		for _, s := range gens {
			h := s.Mul(group[i])
			if !seen[h.Key()] {
				seen[h.Key()] = true
				group = append(group, h)
			}
		}
	}
	return group
}

// endregion closure

// Classes returns the conjugacy classes of the finite group g.
func Classes(g []Mat) [][]Mat {
	done := map[string]bool{}
	var out [][]Mat
	for _, x := range g {
		if done[x.Key()] {
			continue
		}
		var cl []Mat
		for _, y := range g {
			z := y.Mul(x).Mul(y.T())
			if !done[z.Key()] {
				done[z.Key()] = true
				cl = append(cl, z)
			}
		}
		out = append(out, cl)
	}
	return out
}

// ClassSummary returns the sizes of the classes of g with the trace of
// their elements, sorted by size.
func ClassSummary(g []Mat) []string {
	var s []string
	for _, cl := range Classes(g) {
		s = append(s, fmt.Sprintf("%d:%s", len(cl), cl[0].Trace()))
	}
	sort.Strings(s)
	return s
}

// Generators of the three groups of the Platonic solids. C is the cyclic
// permutation matrix, a rotation by 2 pi/3 about (1, 1, 1).
var (
	C    = Ints([3][3]int64{{0, 0, 1}, {1, 0, 0}, {0, 1, 0}})
	Half = Ints([3][3]int64{{1, 0, 0}, {0, -1, 0}, {0, 0, -1}})
	Quad = Ints([3][3]int64{{0, -1, 0}, {1, 0, 0}, {0, 0, 1}})
)

// Five returns the rotation by 2 pi/5 about the vertex (0, 1, phi) of the
// icosahedron. Here sin(2 pi/5) u = (0, 1, phi)/2 and cos(2 pi/5) = 1/(2 phi).
func Five() Mat {
	w := Vec{Q(0, 1), Q(1, 2), Phi().Mul(Q(1, 2))}
	return Rotation(w, Phi().Inv().Mul(Q(1, 2)))
}
