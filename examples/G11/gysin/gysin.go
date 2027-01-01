// Package gysin computes the cohomology groups of sphere bundles from the
// Gysin sequence, and the winding numbers of plane fields on circles, as in
// Chapter 3 of G11.
//
// A base B has free cohomology groups H^i(B) = Z^(r_i). An oriented bundle E
// of rank K over B is given by the matrices of the maps x -> x e(E) from
// H^i(B) to H^(i+K)(B), in fixed bases. All matrices have integer entries.
package gysin

import (
	"fmt"
	"math"
	"slices"
	"strings"
)

// Group is the abelian group Z^Rank + Z/t_1 + ... + Z/t_m, with
// 1 < t_1 | t_2 | ... | t_m.
type Group struct {
	Rank    int
	Torsion []int
}

// String writes the group as "0", "Z^2", "Z/4" or "Z^2 + Z/2 + Z/4".
func (g Group) String() string {
	var parts []string
	switch {
	case g.Rank == 1:
		parts = append(parts, "Z")
	case g.Rank > 1:
		parts = append(parts, fmt.Sprintf("Z^%d", g.Rank))
	}
	for _, t := range g.Torsion {
		parts = append(parts, fmt.Sprintf("Z/%d", t))
	}
	if len(parts) == 0 {
		return "0"
	}
	return strings.Join(parts, " + ")
}

func abs(x int) int {
	if x < 0 {
		return -x
	}
	return x
}

// region smith
// Smith returns the nonzero diagonal entries d_1 | d_2 | ... | d_r of the
// Smith normal form of the integer matrix a. Only invertible integer
// operations on the rows and the columns are used, so r is the rank of a,
// and the cokernel of a: Z^n -> Z^m is Z^(m-r) + Z/d_1 + ... + Z/d_r.
func Smith(a [][]int) []int {
	m := len(a)
	if m == 0 {
		return nil
	}
	n := len(a[0])
	b := make([][]int, m)
	for i := range a {
		b[i] = slices.Clone(a[i])
	}
	var d []int
	for t := 0; t < m && t < n; t++ {
		for {
			// Move an entry of least absolute value to the place (t, t).
			pi, pj := -1, -1
			for i := t; i < m; i++ {
				for j := t; j < n; j++ {
					x := abs(b[i][j])
					if x != 0 && (pi < 0 || x < abs(b[pi][pj])) {
						pi, pj = i, j
					}
				}
			}
			if pi < 0 {
				return d // the rest of the matrix is zero
			}
			b[t], b[pi] = b[pi], b[t]
			for i := range b {
				b[i][t], b[i][pj] = b[i][pj], b[i][t]
			}
			p := b[t][t]
			// Divide with remainder in column t and in row t.
			clean := true
			for i := t + 1; i < m; i++ {
				q := b[i][t] / p
				for j := t; j < n; j++ {
					b[i][j] -= q * b[t][j]
				}
				clean = clean && b[i][t] == 0
			}
			for j := t + 1; j < n; j++ {
				q := b[t][j] / p
				for i := t; i < m; i++ {
					b[i][j] -= q * b[i][t]
				}
				clean = clean && b[t][j] == 0
			}
			if !clean {
				continue // a smaller remainder is left
			}
			// The pivot must divide the rest. If not, add a bad row to row t.
			bad := -1
			for i := t + 1; i < m && bad < 0; i++ {
				for j := t + 1; j < n; j++ {
					if b[i][j]%p != 0 {
						bad = i
						break
					}
				}
			}
			if bad < 0 {
				break
			}
			for j := t; j < n; j++ {
				b[t][j] += b[bad][j]
			}
		}
		d = append(d, abs(b[t][t]))
	}
	return d
}

// endregion

// Coker returns the cokernel of a: Z^n -> Z^m, where a has m rows.
func Coker(a [][]int, m int) Group {
	d := Smith(a)
	g := Group{Rank: m - len(d)}
	for _, x := range d {
		if x > 1 {
			g.Torsion = append(g.Torsion, x)
		}
	}
	return g
}

// KerRank returns the rank of the kernel of a: Z^n -> Z^m. The kernel is a
// subgroup of Z^n, so it is free of this rank.
func KerRank(a [][]int, n int) int {
	return n - len(Smith(a))
}

// region sphere
// Bundle is an oriented bundle E of rank K over a base B with free
// cohomology. Ranks[i] is the rank of H^i(B), and Cup[i] is the matrix of
// x -> x e(E) from H^i(B) to H^(i+K)(B), with Ranks[i+K] rows and Ranks[i]
// columns. A missing matrix is zero.
type Bundle struct {
	Ranks []int
	K     int
	Cup   map[int][][]int
}

func (b Bundle) rank(i int) int {
	if i < 0 || i >= len(b.Ranks) {
		return 0
	}
	return b.Ranks[i]
}

func (b Bundle) matrix(i int) [][]int {
	if a, ok := b.Cup[i]; ok {
		return a
	}
	a := make([][]int, b.rank(i+b.K))
	for r := range a {
		a[r] = make([]int, b.rank(i))
	}
	return a
}

// SphereBundle returns H^i(S(E)) for i = 0, ..., dim B + K - 1, by the
// Gysin sequence: H^i(S(E)) = coker(e on H^(i-K)) + ker(e on H^(i-K+1)).
func (b Bundle) SphereBundle() []Group {
	out := make([]Group, len(b.Ranks)+b.K-1)
	for i := range out {
		g := Coker(b.matrix(i-b.K), b.rank(i))
		if j := i - b.K + 1; b.rank(j) > 0 {
			g.Rank += KerRank(b.matrix(j), b.rank(j))
		}
		out[i] = g
	}
	return out
}

// endregion

// CP2 returns the bundle of rank 2 over CP^2 with the Euler class k h, in
// the bases 1, h, h^2.
func CP2(k int) Bundle {
	return Bundle{Ranks: []int{1, 0, 1, 0, 1}, K: 2, Cup: map[int][][]int{0: {{k}}, 2: {{k}}}}
}

// Surface returns the bundle of rank 2 over the closed oriented surface of
// genus g with the Euler number m, in bases of H^0, H^1 and H^2 with the
// generator of H^2 equal to 1 on the fundamental class.
func Surface(g, m int) Bundle {
	return Bundle{Ranks: []int{1, 2 * g, 1}, K: 2, Cup: map[int][][]int{0: {{m}}}}
}

// Field is a continuous plane field, given by its two components.
type Field func(x, y float64) (float64, float64)

// region winding
// Winding returns the degree of v/|v| on the circle of radius r about
// (x0, y0), run once in the positive sense. It adds the changes of the angle
// of v over n steps, so v must have no zero on the circle, and each change
// must be less than pi.
func Winding(v Field, x0, y0, r float64, n int) int {
	px, py := v(x0+r, y0)
	total := 0.0
	for i := 1; i <= n; i++ {
		t := 2 * math.Pi * float64(i) / float64(n)
		qx, qy := v(x0+r*math.Cos(t), y0+r*math.Sin(t))
		total += math.Atan2(px*qy-py*qx, px*qx+py*qy)
		px, py = qx, qy
	}
	return int(math.Round(total / (2 * math.Pi)))
}

// endregion
