// Package helly computes with finite sets of points in exact rational
// arithmetic, as in G26 Chapter 1 (Carathéodory, Radon, Helly, centre
// points and Tverberg).
//
// AffineRelation finds numbers c_1, ..., c_k, not all 0, with
// c_1 + ... + c_k = 0 and c_1 x_1 + ... + c_k x_k = 0. Radon splits the
// points by the sign of c_i. Caratheodory removes points from a convex
// combination until the points that are left are affinely independent.
//
// In the plane, Depth counts the least number of points in a closed
// half-plane that contains a given point. Centerpoint tests the points
// and all intersection points of lines through two of the points.
// Tverberg tests each partition into r parts against the same
// candidates. All numbers are of type *big.Rat, so no rounding occurs.
package helly

import "math/big"

// Vec is a point of R^n with rational coordinates.
type Vec []*big.Rat

// V returns the point with the given integer coordinates.
func V(xs ...int64) Vec {
	v := make(Vec, len(xs))
	for i, x := range xs {
		v[i] = big.NewRat(x, 1)
	}
	return v
}

// Equal reports whether p and q are the same point.
func Equal(p, q Vec) bool {
	for i := range p {
		if p[i].Cmp(q[i]) != 0 {
			return false
		}
	}
	return true
}

// Kernel returns a nonzero vector c with a c = 0, or nil when the columns
// of the matrix a are linearly independent. It uses Gauss-Jordan
// elimination on a copy of a.
func Kernel(a [][]*big.Rat) []*big.Rat {
	m, k := len(a), len(a[0])
	b := make([][]*big.Rat, m)
	for i := range a {
		b[i] = make([]*big.Rat, k)
		for j := range a[i] {
			b[i][j] = new(big.Rat).Set(a[i][j])
		}
	}
	var pivots []int
	isPivot := make([]bool, k)
	row := 0
	for col := 0; col < k && row < m; col++ {
		p := -1
		for i := row; i < m; i++ {
			if b[i][col].Sign() != 0 {
				p = i
				break
			}
		}
		if p < 0 {
			continue
		}
		b[row], b[p] = b[p], b[row]
		inv := new(big.Rat).Inv(b[row][col])
		for j := col; j < k; j++ {
			b[row][j].Mul(b[row][j], inv)
		}
		for i := 0; i < m; i++ {
			if i == row || b[i][col].Sign() == 0 {
				continue
			}
			f := new(big.Rat).Set(b[i][col])
			for j := col; j < k; j++ {
				b[i][j].Sub(b[i][j], new(big.Rat).Mul(f, b[row][j]))
			}
		}
		pivots = append(pivots, col)
		isPivot[col] = true
		row++
	}
	free := -1
	for j := 0; j < k; j++ {
		if !isPivot[j] {
			free = j
			break
		}
	}
	if free < 0 {
		return nil
	}
	c := make([]*big.Rat, k)
	for j := range c {
		c[j] = new(big.Rat)
	}
	c[free].SetInt64(1)
	for r, col := range pivots {
		c[col].Neg(b[r][free])
	}
	return c
}

// region relation
// AffineRelation returns c with sum c_i = 0 and sum c_i pts[i] = 0, not
// all c_i zero, or nil when the points are affinely independent. The
// matrix has one row for each coordinate and a last row of ones.
func AffineRelation(pts []Vec) []*big.Rat {
	n, k := len(pts[0]), len(pts)
	a := make([][]*big.Rat, n+1)
	for r := range a {
		a[r] = make([]*big.Rat, k)
		for j := range pts {
			if r < n {
				a[r][j] = pts[j][r]
			} else {
				a[r][j] = big.NewRat(1, 1)
			}
		}
	}
	return Kernel(a)
}

// endregion

// region radon
// Radon returns a partition of the indices of pts into pos and rest and a
// point p in the hulls of both parts. The indices i with c_i > 0 form
// pos, and p = sum_{c_i>0} c_i pts[i] / sum_{c_i>0} c_i. It returns
// ok = false when the points are affinely independent.
func Radon(pts []Vec) (pos, rest []int, p Vec, ok bool) {
	c := AffineRelation(pts)
	if c == nil {
		return nil, nil, nil, false
	}
	s := new(big.Rat)
	p = make(Vec, len(pts[0]))
	for j := range p {
		p[j] = new(big.Rat)
	}
	for i, ci := range c {
		if ci.Sign() <= 0 {
			rest = append(rest, i)
			continue
		}
		pos = append(pos, i)
		s.Add(s, ci)
		for j := range p {
			p[j].Add(p[j], new(big.Rat).Mul(ci, pts[i][j]))
		}
	}
	for j := range p {
		p[j].Quo(p[j], s)
	}
	return pos, rest, p, true
}

// endregion

// region caratheodory
// Caratheodory takes weights w_i > 0 with sum 1 and returns indices and
// new positive weights with the same point sum w_i pts[i], such that the
// points that are left are affinely independent. Each step subtracts
// t c from w, where c is an affine relation and t = min w_i / c_i over
// c_i > 0; at least one weight becomes 0 and its point is dropped.
func Caratheodory(pts []Vec, w []*big.Rat) ([]int, []*big.Rat) {
	idx := make([]int, len(pts))
	wt := make([]*big.Rat, len(pts))
	for i := range pts {
		idx[i] = i
		wt[i] = new(big.Rat).Set(w[i])
	}
	for {
		sub := make([]Vec, len(idx))
		for i, j := range idx {
			sub[i] = pts[j]
		}
		c := AffineRelation(sub)
		if c == nil {
			return idx, wt
		}
		var t *big.Rat
		for i, ci := range c {
			if ci.Sign() > 0 {
				q := new(big.Rat).Quo(wt[i], ci)
				if t == nil || q.Cmp(t) < 0 {
					t = q
				}
			}
		}
		var idx2 []int
		var wt2 []*big.Rat
		for i := range idx {
			wi := new(big.Rat).Sub(wt[i], new(big.Rat).Mul(t, c[i]))
			if wi.Sign() > 0 {
				idx2 = append(idx2, idx[i])
				wt2 = append(wt2, wi)
			}
		}
		idx, wt = idx2, wt2
	}
}

// endregion

// cross returns the cross product of a - o and b - o in the plane.
func cross(o, a, b Vec) *big.Rat {
	x := new(big.Rat).Mul(new(big.Rat).Sub(a[0], o[0]), new(big.Rat).Sub(b[1], o[1]))
	y := new(big.Rat).Mul(new(big.Rat).Sub(a[1], o[1]), new(big.Rat).Sub(b[0], o[0]))
	return x.Sub(x, y)
}

// dot returns the inner product of a - o and b - o in the plane.
func dot(o, a, b Vec) *big.Rat {
	x := new(big.Rat).Mul(new(big.Rat).Sub(a[0], o[0]), new(big.Rat).Sub(b[0], o[0]))
	y := new(big.Rat).Mul(new(big.Rat).Sub(a[1], o[1]), new(big.Rat).Sub(b[1], o[1]))
	return x.Add(x, y)
}

// region depth
// Depth returns the least number of points of pts in a closed half-plane
// that contains q. It is enough to turn a line about q: the count
// changes only where the line meets a point, so the lines through q and
// one point, turned a little to either side, give all the values.
func Depth(q Vec, pts []Vec) int {
	same := 0
	for _, x := range pts {
		if Equal(x, q) {
			same++
		}
	}
	best := len(pts)
	for _, p := range pts {
		if Equal(p, q) {
			continue
		}
		var left, right, onPos, onNeg int
		for _, x := range pts {
			if Equal(x, q) {
				continue
			}
			switch cross(q, p, x).Sign() {
			case 1:
				left++
			case -1:
				right++
			default:
				if dot(q, p, x).Sign() > 0 {
					onPos++
				} else {
					onNeg++
				}
			}
		}
		for _, v := range []int{left + onPos, left + onNeg, right + onPos, right + onNeg} {
			best = min(best, same+v)
		}
	}
	return best
}

// endregion

// meet returns the common point of the lines ab and cd, or nil when they
// are parallel.
func meet(a, b, c, d Vec) Vec {
	r0, r1 := new(big.Rat).Sub(b[0], a[0]), new(big.Rat).Sub(b[1], a[1])
	s0, s1 := new(big.Rat).Sub(d[0], c[0]), new(big.Rat).Sub(d[1], c[1])
	det := new(big.Rat).Sub(new(big.Rat).Mul(r0, s1), new(big.Rat).Mul(r1, s0))
	if det.Sign() == 0 {
		return nil
	}
	u0, u1 := new(big.Rat).Sub(c[0], a[0]), new(big.Rat).Sub(c[1], a[1])
	t := new(big.Rat).Sub(new(big.Rat).Mul(u0, s1), new(big.Rat).Mul(u1, s0))
	t.Quo(t, det)
	return Vec{
		new(big.Rat).Add(a[0], new(big.Rat).Mul(t, r0)),
		new(big.Rat).Add(a[1], new(big.Rat).Mul(t, r1)),
	}
}

// Candidates returns the points of pts and then each new intersection
// point of two lines through two points of pts.
func Candidates(pts []Vec) []Vec {
	out := append([]Vec(nil), pts...)
	type line struct{ a, b Vec }
	var ls []line
	for i := range pts {
		for j := i + 1; j < len(pts); j++ {
			if !Equal(pts[i], pts[j]) {
				ls = append(ls, line{pts[i], pts[j]})
			}
		}
	}
	for i := range ls {
		for j := i + 1; j < len(ls); j++ {
			x := meet(ls[i].a, ls[i].b, ls[j].a, ls[j].b)
			if x == nil {
				continue
			}
			seen := false
			for _, y := range out {
				if Equal(x, y) {
					seen = true
					break
				}
			}
			if !seen {
				out = append(out, x)
			}
		}
	}
	return out
}

// region centerpoint
// Centerpoint returns a candidate of largest depth and its depth. The
// set of points of depth at least k is an intersection of closed
// half-planes whose edges pass through two of the points, so when it is
// not empty one of its corners is a candidate.
func Centerpoint(pts []Vec) (Vec, int) {
	var best Vec
	d := -1
	for _, q := range Candidates(pts) {
		if e := Depth(q, pts); e > d {
			best, d = q, e
		}
	}
	return best, d
}

// endregion

// InHull reports whether q lies in the convex hull of s in the plane. By
// Carathéodory's theorem it is enough to test the points of s, the
// segments between two of them and the triangles with three of them.
func InHull(q Vec, s []Vec) bool {
	for _, a := range s {
		if Equal(a, q) {
			return true
		}
	}
	for i := range s {
		for j := i + 1; j < len(s); j++ {
			if cross(s[i], s[j], q).Sign() == 0 && dot(q, s[i], s[j]).Sign() <= 0 {
				return true
			}
		}
	}
	for i := range s {
		for j := i + 1; j < len(s); j++ {
			for k := j + 1; k < len(s); k++ {
				if cross(s[i], s[j], s[k]).Sign() == 0 {
					continue
				}
				a := cross(s[i], s[j], q).Sign()
				b := cross(s[j], s[k], q).Sign()
				c := cross(s[k], s[i], q).Sign()
				if (a >= 0 && b >= 0 && c >= 0) || (a <= 0 && b <= 0 && c <= 0) {
					return true
				}
			}
		}
	}
	return false
}

// region tverberg
// Tverberg searches the partitions of pts into r nonempty parts and
// returns the first one whose hulls have a common point, with that point.
// Labels run as a counter in base r, the last point fastest; a labelling
// is used only when the labels first appear in the order 0, 1, ..., r-1.
// The hulls meet in a convex polygon whose corners are candidates.
func Tverberg(pts []Vec, r int) ([][]int, Vec, bool) {
	n := len(pts)
	cand := Candidates(pts)
	lab := make([]int, n)
	for {
		if parts := canonical(lab, r); parts != nil {
			for _, q := range cand {
				all := true
				for _, part := range parts {
					s := make([]Vec, len(part))
					for i, j := range part {
						s[i] = pts[j]
					}
					if !InHull(q, s) {
						all = false
						break
					}
				}
				if all {
					return parts, q, true
				}
			}
		}
		i := n - 1
		for i >= 0 && lab[i] == r-1 {
			lab[i] = 0
			i--
		}
		if i < 0 {
			return nil, nil, false
		}
		lab[i]++
	}
}

// endregion

// canonical returns the parts of the labelling lab, or nil when a label
// is missing or the labels do not first appear in increasing order.
func canonical(lab []int, r int) [][]int {
	next := 0
	parts := make([][]int, r)
	for i, l := range lab {
		if l > next {
			return nil
		}
		if l == next {
			next++
		}
		parts[l] = append(parts[l], i)
	}
	if next != r {
		return nil
	}
	return parts
}
