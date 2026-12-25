package hilbert

import (
	"slices"
	"testing"
)

var cases = []struct {
	name      string
	r         int
	gens      []Monomial
	want      func(n int) int
	numerator []int
}{
	{"cone", 3, []Monomial{{0, 2, 0}}, func(n int) int { return 2*n + 1 }, []int{1, 0, -1}},
	{"twisted cubic", 4, []Monomial{{0, 2, 0, 0}, {0, 1, 1, 0}, {0, 0, 2, 0}},
		func(n int) int { return 3*n + 1 }, []int{1, 0, -3, 2}},
	{"line with a fat point", 2, []Monomial{{2, 0}, {1, 1}}, func(n int) int {
		if n == 1 {
			return 2
		}
		return 1
	}, []int{1, 0, -2, 1}},
	{"plane", 2, nil, func(n int) int { return n + 1 }, []int{1}},
	{"unit ideal", 2, []Monomial{{0, 0}}, func(int) int { return 0 }, nil},
}

// expand returns the first n coefficients of N(t)/(1-t)^r.
func expand(num []int, r, n int) []int {
	c := make([]int, n)
	copy(c, num)
	for ; r > 0; r-- {
		for i := 1; i < n; i++ {
			c[i] += c[i-1]
		}
	}
	return c
}

func trim(p []int) []int {
	for len(p) > 0 && p[len(p)-1] == 0 {
		p = p[:len(p)-1]
	}
	return p
}

func TestFunctionAndSeries(t *testing.T) {
	for _, c := range cases {
		num := trim(Numerator(c.gens))
		if !slices.Equal(num, c.numerator) {
			t.Errorf("%s: numerator %v, want %v", c.name, num, c.numerator)
		}
		series := expand(num, c.r, 12)
		for n := range 12 {
			if got := Function(c.r, c.gens, n); got != c.want(n) || series[n] != got {
				t.Errorf("%s: degree %d gives %d, series %d, want %d", c.name, n, got, series[n], c.want(n))
			}
		}
	}
}

func TestSamuel(t *testing.T) {
	node := Curve{{0, 2}: 1, {2, 0}: -1, {3, 0}: -1}
	cusp := Curve{{0, 2}: 1, {3, 0}: -1}
	for _, f := range []Curve{node, cusp} {
		if Samuel(f, 0) != 0 {
			t.Error("the length at n = 0 is not 0")
		}
		for n := 1; n < 12; n++ {
			if got := Samuel(f, n); got != 2*n-1 {
				t.Errorf("n = %d gives %d, want %d", n, got, 2*n-1)
			}
		}
	}
	triple := Curve{{3, 0}: 1, {0, 3}: 1, {5, 0}: 2}
	for n := 2; n < 12; n++ {
		if got := Samuel(triple, n); got != 3*n-3 {
			t.Errorf("order 3, n = %d gives %d, want %d", n, got, 3*n-3)
		}
	}
}

// rank returns the rank of a matrix over the field with p elements.
func rank(rows [][]int, p int) int {
	r := 0
	for c := 0; len(rows) > 0 && c < len(rows[0]); c++ {
		i := r
		for i < len(rows) && rows[i][c]%p == 0 {
			i++
		}
		if i == len(rows) {
			continue
		}
		rows[r], rows[i] = rows[i], rows[r]
		inv := 1
		for inv*rows[r][c]%p != 1 {
			inv++
		}
		for i := r + 1; i < len(rows); i++ {
			q := rows[i][c] * inv % p
			for j := range rows[i] {
				rows[i][j] = ((rows[i][j]-q*rows[r][j])%p + p) % p
			}
		}
		r++
	}
	return r
}

// monomials returns the monomials of degree n in r variables.
func monomials(r, n int) []Monomial {
	if r == 1 {
		return []Monomial{{n}}
	}
	var out []Monomial
	for a := 0; a <= n; a++ {
		for _, m := range monomials(r-1, n-a) {
			out = append(out, append(Monomial{a}, m...))
		}
	}
	return out
}

// TestTwistedCubic counts by linear algebra: the forms of degree n in the
// ideal of the minors are spanned by the minors times monomials of degree n-2.
func TestTwistedCubic(t *testing.T) {
	const p = 101
	minors := [][2]Monomial{
		{{1, 0, 1, 0}, {0, 2, 0, 0}}, // xz - y^2
		{{1, 0, 0, 1}, {0, 1, 1, 0}}, // xw - yz
		{{0, 1, 0, 1}, {0, 0, 2, 0}}, // yw - z^2
	}
	for n := range 7 {
		forms := monomials(4, n)
		at := func(m Monomial) int {
			return slices.IndexFunc(forms, func(f Monomial) bool { return slices.Equal(f, m) })
		}
		var rows [][]int
		if n >= 2 {
			for _, m := range monomials(4, n-2) {
				for _, g := range minors {
					row := make([]int, len(forms))
					for side, c := range []int{1, p - 1} {
						prod := make(Monomial, 4)
						for i := range prod {
							prod[i] = m[i] + g[side][i]
						}
						row[at(prod)] += c
					}
					rows = append(rows, row)
				}
			}
		}
		if got := len(forms) - rank(rows, p); got != 3*n+1 {
			t.Errorf("degree %d gives %d, want %d", n, got, 3*n+1)
		}
	}
}
