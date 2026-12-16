package projective

// This file goes with G2, Chapter 9, Section 9.7. It adds projective maps,
// the cross ratio and a check of Pascal's theorem over F_p.

// A Mat is a 3 by 3 matrix over F_p. It acts on points by v -> M v.
type Mat [3][3]int

// Apply returns M v modulo P.
func (pl Plane) Apply(m Mat, v Vec) Vec {
	var w Vec
	for i := 0; i < 3; i++ {
		w[i] = pl.mod(m[i][0]*v[0] + m[i][1]*v[1] + m[i][2]*v[2])
	}
	return w
}

// Mul returns the product M N modulo P.
func (pl Plane) Mul(m, n Mat) Mat {
	var r Mat
	for i := 0; i < 3; i++ {
		for j := 0; j < 3; j++ {
			s := 0
			for k := 0; k < 3; k++ {
				s += m[i][k] * n[k][j]
			}
			r[i][j] = pl.mod(s)
		}
	}
	return r
}

// Det returns the determinant of M modulo P, the triple product of its rows.
func (pl Plane) Det(m Mat) int {
	return pl.Dot(Vec(m[0]), pl.Cross(Vec(m[1]), Vec(m[2])))
}

// Adj returns the adjugate of M, with M Adj(M) = det(M) I. Its columns are
// the cross products of pairs of rows of M.
func (pl Plane) Adj(m Mat) Mat {
	var r Mat
	for j := 0; j < 3; j++ {
		c := pl.Cross(Vec(m[(j+1)%3]), Vec(m[(j+2)%3]))
		for i := 0; i < 3; i++ {
			r[i][j] = c[i]
		}
	}
	return r
}

// region four-points
// FromFrame returns a matrix that maps the standard frame [1:0:0], [0:1:0],
// [0:0:1], [1:1:1] to the points q[0], q[1], q[2], q[3]. It returns false
// when three of the four points are collinear.
func (pl Plane) FromFrame(q [4]Vec) (Mat, bool) {
	// Write q[3] = (a q[0] + b q[1] + c q[2]) / d by Cramer's rule.
	d := pl.Det(Mat{q[0], q[1], q[2]})
	a := pl.Det(Mat{q[3], q[1], q[2]})
	b := pl.Det(Mat{q[0], q[3], q[2]})
	c := pl.Det(Mat{q[0], q[1], q[3]})
	if d == 0 || a == 0 || b == 0 || c == 0 {
		return Mat{}, false
	}
	// The columns are a q[0], b q[1] and c q[2].
	var m Mat
	for i := 0; i < 3; i++ {
		m[i] = [3]int{pl.mod(a * q[0][i]), pl.mod(b * q[1][i]), pl.mod(c * q[2][i])}
	}
	return m, true
}

// FourPoints returns the matrix of the projective map that sends p[i] to
// q[i] for i = 0, 1, 2, 3. It returns false unless both lists are frames.
func (pl Plane) FourPoints(p, q [4]Vec) (Mat, bool) {
	a, okA := pl.FromFrame(p)
	b, okB := pl.FromFrame(q)
	if !okA || !okB {
		return Mat{}, false
	}
	return pl.Mul(b, pl.Adj(a)), true
}

// endregion four-points

// region cross-ratio
// CrossRatio returns (A, B; C, D) for four points on one line, with A, B, C
// distinct and D different from A. For points x, y of the line, the cross
// product x × y is |x y| n for one fixed vector n, so the coordinate k of the
// cross product with n[k] != 0 gives the determinants up to one factor.
func (pl Plane) CrossRatio(a, b, c, d Vec) int {
	n := pl.Cross(a, b)
	k := 0
	for n[k] == 0 {
		k++
	}
	det := func(x, y Vec) int { return pl.Cross(x, y)[k] }
	num := det(c, a) * det(d, b)
	den := det(c, b) * det(d, a)
	return pl.mod(pl.mod(num) * pl.inv(den))
}

// endregion cross-ratio

// Conic returns the P + 1 points [s^2 : st : t^2] of the conic xz = y^2.
func (pl Plane) Conic() []Vec {
	pts := []Vec{{0, 0, 1}}
	for t := 0; t < pl.P; t++ {
		pts = append(pts, Vec{1, t, pl.mod(t * t)})
	}
	return pts
}

// region pascal
// Pascal checks Pascal's theorem for the hexagon a[0], ..., a[5]. The side
// i joins a[i] and a[i+1]. It returns true when the three points where
// opposite sides meet are collinear.
func (pl Plane) Pascal(a [6]Vec) bool {
	side := func(i int) Vec { return pl.Cross(a[i], a[(i+1)%6]) }
	x := pl.Cross(side(0), side(3))
	y := pl.Cross(side(1), side(4))
	z := pl.Cross(side(2), side(5))
	return pl.Collinear(x, y, z)
}

// endregion pascal
