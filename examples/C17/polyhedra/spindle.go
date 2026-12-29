package polyhedra

// region santos
// santosPlus and santosMinus hold the first four coordinates of the 48
// points of Table 1 of Santos (arXiv 1006.2814): the points 1+ to 24+ have
// x5 = +1, and the points 1- to 24- have x5 = -1.
var santosPlus = [24][4]int64{
	{18, 0, 0, 0}, {-18, 0, 0, 0}, {0, 18, 0, 0}, {0, -18, 0, 0},
	{0, 0, 45, 0}, {0, 0, -45, 0}, {0, 0, 0, 45}, {0, 0, 0, -45},
	{15, 15, 0, 0}, {-15, 15, 0, 0}, {15, -15, 0, 0}, {-15, -15, 0, 0},
	{0, 0, 30, 30}, {0, 0, -30, 30}, {0, 0, 30, -30}, {0, 0, -30, -30},
	{0, 10, 40, 0}, {0, -10, 40, 0}, {0, 10, -40, 0}, {0, -10, -40, 0},
	{10, 0, 0, 40}, {-10, 0, 0, 40}, {10, 0, 0, -40}, {-10, 0, 0, -40},
}

var santosMinus = [24][4]int64{
	{0, 0, 0, 18}, {0, 0, 0, -18}, {0, 0, 18, 0}, {0, 0, -18, 0},
	{45, 0, 0, 0}, {-45, 0, 0, 0}, {0, 45, 0, 0}, {0, -45, 0, 0},
	{0, 0, 15, 15}, {0, 0, 15, -15}, {0, 0, -15, 15}, {0, 0, -15, -15},
	{30, 30, 0, 0}, {-30, 30, 0, 0}, {30, -30, 0, 0}, {-30, -30, 0, 0},
	{40, 0, 10, 0}, {40, 0, -10, 0}, {-40, 0, 10, 0}, {-40, 0, -10, 0},
	{0, 40, 0, 10}, {0, 40, 0, -10}, {0, -40, 0, 10}, {0, -40, 0, -10},
}

// SantosSpindle returns the system <p_i, y> <= 1 for the 48 points p_i of
// the prismatoid of Santos. Its solution set is a 5-spindle with the apices
// e5 and -e5.
func SantosSpindle() System {
	var s System
	for _, p := range santosPlus {
		s.A = append(s.A, []int64{p[0], p[1], p[2], p[3], 1})
		s.B = append(s.B, 1)
	}
	for _, p := range santosMinus {
		s.A = append(s.A, []int64{p[0], p[1], p[2], p[3], -1})
		s.B = append(s.B, 1)
	}
	return s
}

// endregion

// IsSpindle reports whether each facet row contains exactly one of the
// vertices vs[u] and vs[w].
func IsSpindle(vs []Vertex, facets []int, u, w int) bool {
	has := func(v Vertex, i int) bool {
		for _, t := range v.Tight {
			if t == i {
				return true
			}
		}
		return false
	}
	for _, i := range facets {
		if has(vs[u], i) == has(vs[w], i) {
			return false
		}
	}
	return true
}

// Wedge returns the wedge {(x, t) : x in P, |t| <= b_f - <a_f, x>} over the
// facet row f.
func Wedge(s System, f int) System {
	var w System
	for i, a := range s.A {
		r := append(append([]int64(nil), a...), 0)
		if i == f {
			r[len(a)] = 1
		}
		w.A = append(w.A, r)
		w.B = append(w.B, s.B[i])
	}
	r := append(append([]int64(nil), s.A[f]...), -1)
	w.A = append(w.A, r)
	w.B = append(w.B, s.B[f])
	return w
}

// region dstep
// DStep makes one step of the strong d-step construction of Section 7.7. The
// apex u is the origin, so the rows through u are those with b_i = 0. Row g
// passes through u, and the other rows through u still have rank d. Row f
// passes through the other apex. The step first tilts row g to
// a_g - eps q, where q is the sum of the other rows through u. Then it forms
// the wedge over f and adds eta t to the tilted row. Here eps = ep/eq and
// eta = hp/hq.
func DStep(s System, g, f int, ep, eq, hp, hq int64) System {
	d := s.Dim()
	q := make([]int64, d)
	for i, a := range s.A {
		if s.B[i] == 0 && i != g {
			for j := range q {
				q[j] += a[j]
			}
		}
	}
	tilted := make([]int64, d)
	for j := range tilted {
		tilted[j] = sub(mul(eq, s.A[g][j]), mul(ep, q[j]))
	}
	w := Wedge(s, f)
	row := make([]int64, d+1)
	for j := 0; j < d; j++ {
		row[j] = mul(hq, tilted[j])
	}
	row[d] = mul(hp, eq)
	w.A[g] = row
	return w
}

// endregion
