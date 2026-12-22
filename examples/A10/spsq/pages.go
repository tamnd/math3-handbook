package spsq

import "slices"

// Filtered is a finite complex over the field with P elements, with an adapted
// basis v_0, ..., v_{m-1}. The layers do not increase along the basis. The row
// D[i] has the coefficients of the differential of v_i.
type Filtered struct {
	P             int
	Layer, Degree []int
	D             [][]int
}

// Pair says that the differential joins the basis elements number From and To
// after a change of the basis.
type Pair struct{ From, To int }

// Pairs returns the pairs of basis elements that the differentials remove.
func (c Filtered) Pairs() []Pair {
	var pairs []Pair
	stored := make([][]int, len(c.D))
	// region reduce
	for i, w := range c.D {
		w = slices.Clone(w)
		t := last(w)
		for t >= 0 && stored[t] != nil {
			subtract(w, stored[t], w[t], c.P)
			t = last(w)
		}
		if t >= 0 {
			stored[t] = normalize(w, c.P)
			pairs = append(pairs, Pair{i, t})
		}
	}
	// endregion
	return pairs
}

// Place is a place (p, q) of a page.
type Place struct{ P, Q int }

// Page returns the dimensions of page r at the places where it is not 0.
func (c Filtered) Page(r int) map[Place]int {
	gone := make([]bool, len(c.D))
	for _, x := range c.Pairs() {
		if c.Layer[x.To]-c.Layer[x.From] < r {
			gone[x.From], gone[x.To] = true, true
		}
	}
	page := map[Place]int{}
	for i, p := range c.Layer {
		if !gone[i] {
			page[Place{p, c.Degree[i] - p}]++
		}
	}
	return page
}

// last returns the largest index of a nonzero entry, or -1.
func last(w []int) int {
	t := len(w) - 1
	for t >= 0 && w[t] == 0 {
		t--
	}
	return t
}

// subtract replaces w by w - a*v.
func subtract(w, v []int, a, p int) {
	for i := range w {
		w[i] = ((w[i]-a*v[i])%p + p) % p
	}
}

// normalize divides w by its last entry.
func normalize(w []int, p int) []int {
	a := w[last(w)]
	inv := 1
	for a*inv%p != 1 {
		inv++
	}
	for i := range w {
		w[i] = w[i] * inv % p
	}
	return w
}
