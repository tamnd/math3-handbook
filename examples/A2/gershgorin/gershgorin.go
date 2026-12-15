package gershgorin

// A2, Chapter 13: Matrix analysis. This file computes the Gershgorin
// discs of a square complex matrix (Section 13.4) and groups the discs
// that overlap. A group of k discs that meets no other disc holds
// exactly k eigenvalues, counted with multiplicity.

import (
	"errors"
	"math/cmplx"
	"sort"
)

// ErrShape reports a matrix that is not square.
var ErrShape = errors.New("gershgorin: the matrix is not square")

// Disc is the closed disc of the complex plane with the given centre
// and radius.
type Disc struct {
	Center complex128
	Radius float64
}

// Contains reports whether z lies in the closed disc d.
func (d Disc) Contains(z complex128) bool {
	return cmplx.Abs(z-d.Center) <= d.Radius
}

// Group is a set of discs whose union is connected. Rows lists the
// indices of the discs, and Count = len(Rows) is the number of
// eigenvalues in the union when the group meets no other disc.
type Group struct {
	Rows  []int
	Count int
}

// Discs returns the row discs of a: the disc number i has the centre
// a[i][i] and the radius sum_{j != i} |a[i][j]|.
func Discs(a [][]complex128) ([]Disc, error) {
	n := len(a)
	for _, row := range a {
		if len(row) != n {
			return nil, ErrShape
		}
	}
	// region discs
	discs := make([]Disc, n)
	for i := 0; i < n; i++ {
		r := 0.0
		for j := 0; j < n; j++ {
			if j != i {
				r += cmplx.Abs(a[i][j])
			}
		}
		discs[i] = Disc{Center: a[i][i], Radius: r}
	}
	// endregion
	return discs, nil
}

// ColumnDiscs returns the discs of the transpose of a. The eigenvalues
// of a lie in the union of these discs too.
func ColumnDiscs(a [][]complex128) ([]Disc, error) {
	n := len(a)
	t := make([][]complex128, n)
	for i := range t {
		if len(a[i]) != n {
			return nil, ErrShape
		}
		t[i] = make([]complex128, n)
	}
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			t[j][i] = a[i][j]
		}
	}
	return Discs(t)
}

// Groups splits the discs into the connected parts of their union. Two
// discs are in one part when a chain of discs, each meeting the next,
// joins them. The groups come in the order of their smallest index.
func Groups(discs []Disc) []Group {
	n := len(discs)
	// region groups
	parent := make([]int, n)
	for i := range parent {
		parent[i] = i
	}
	var find func(int) int
	find = func(i int) int {
		for parent[i] != i {
			parent[i] = parent[parent[i]]
			i = parent[i]
		}
		return i
	}
	for i := 0; i < n; i++ {
		for j := i + 1; j < n; j++ {
			d := cmplx.Abs(discs[i].Center - discs[j].Center)
			if d <= discs[i].Radius+discs[j].Radius {
				parent[find(i)] = find(j)
			}
		}
	}
	byRoot := map[int][]int{}
	for i := 0; i < n; i++ {
		r := find(i)
		byRoot[r] = append(byRoot[r], i)
	}
	// endregion
	out := make([]Group, 0, len(byRoot))
	for _, rows := range byRoot {
		sort.Ints(rows)
		out = append(out, Group{Rows: rows, Count: len(rows)})
	}
	sort.Slice(out, func(i, j int) bool { return out[i].Rows[0] < out[j].Rows[0] })
	return out
}

// InUnion reports whether z lies in at least one of the discs.
func InUnion(discs []Disc, z complex128) bool {
	for _, d := range discs {
		if d.Contains(z) {
			return true
		}
	}
	return false
}

// Scale returns D^{-1} a D for the diagonal matrix D = diag(d). The
// result has the same eigenvalues as a, and a good choice of d makes
// one disc small, as in the text.
func Scale(a [][]complex128, d []float64) ([][]complex128, error) {
	n := len(a)
	if len(d) != n {
		return nil, ErrShape
	}
	out := make([][]complex128, n)
	for i := 0; i < n; i++ {
		if len(a[i]) != n {
			return nil, ErrShape
		}
		out[i] = make([]complex128, n)
		for j := 0; j < n; j++ {
			out[i][j] = a[i][j] * complex(d[j]/d[i], 0)
		}
	}
	return out, nil
}
