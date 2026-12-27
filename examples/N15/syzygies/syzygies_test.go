package syzygies

import (
	"math/big"
	"slices"
	"testing"
)

// term is a coefficient and the exponents of z, w and a third variable.
type term struct {
	c       int64
	i, j, k int
}

func poly(terms ...term) Vec {
	v := Vec{}
	for _, t := range terms {
		v[Key{0, [3]int{t.i, t.j, t.k}}] = big.NewRat(t.c, 1)
	}
	return v
}

func mono(i, j, k int) Vec { return poly(term{1, i, j, k}) }

func check(t *testing.T, name string, got, want []int) {
	t.Helper()
	if !slices.Equal(got, want) {
		t.Errorf("%s: got %v, want %v", name, got, want)
	}
}

// The numbers in the text: 6 products of rank 4, and two relations.
func TestThreeMonomials(t *testing.T) {
	g := []Vec{mono(2, 0, 0), mono(1, 1, 0), mono(0, 2, 0)}
	deg := []int{2, 2, 2}
	linear, count := Kernel(2, g, deg, 3)
	check(t, "products and rank", []int{count, count - len(linear)}, []int{6, 4})
	rel, rdeg := Syzygies(2, g, deg, 6)
	check(t, "degrees of the relations", rdeg, []int{3, 3})
	for _, r := range rel {
		sum := Vec{}
		for k, c := range r {
			sum.add(c, g[k.Row].Times(k.Exp))
		}
		if len(sum) != 0 {
			t.Errorf("%v is not a relation", r)
		}
	}
	check(t, "ranks", Ranks(2, g, deg, 6), []int{1, 3, 2})
}

func TestKoszul(t *testing.T) {
	check(t, "z, w", Ranks(2, []Vec{mono(1, 0, 0), mono(0, 1, 0)}, []int{1, 1}, 6), []int{1, 2, 1})
	three := []Vec{mono(1, 0, 0), mono(0, 1, 0), mono(0, 0, 1)}
	check(t, "three coordinates", Ranks(3, three, []int{1, 1, 1}, 6), []int{1, 3, 3, 1})
}

// The powers of the maximal ideal of two variables.
func TestMaximalPowers(t *testing.T) {
	for m := 1; m <= 5; m++ {
		var g []Vec
		var deg []int
		for i := 0; i <= m; i++ {
			g, deg = append(g, mono(m-i, i, 0)), append(deg, m)
		}
		check(t, "ranks", Ranks(2, g, deg, m+3), []int{1, m + 1, m})
	}
}

func TestDimension(t *testing.T) {
	z, z2, w, w2 := mono(1, 0, 0), mono(2, 0, 0), mono(0, 1, 0), mono(0, 2, 0)
	for _, c := range []struct {
		name string
		n    int
		g    []Vec
		want int
	}{
		{"(z^2, w^2) at 0", 2, []Vec{z2, w2}, 4},
		{"(z^2 - w, w^2 - z) at 0", 2, []Vec{poly(term{1, 2, 0, 0}, term{-1, 0, 1, 0}), poly(term{1, 0, 2, 0}, term{-1, 1, 0, 0})}, 1},
		// at (1, 1), with z = 1 + u and w = 1 + v
		{"(z^2 - w, w^2 - z) at (1, 1)", 2, []Vec{poly(term{1, 2, 0, 0}, term{2, 1, 0, 0}, term{-1, 0, 1, 0}),
			poly(term{1, 0, 2, 0}, term{2, 0, 1, 0}, term{-1, 1, 0, 0})}, 1},
		// at (1/2, 1/2), over (-1/4, -1/4)
		{"(z^2 - w, w^2 - z) at (1/2, 1/2)", 2, []Vec{poly(term{1, 2, 0, 0}, term{1, 1, 0, 0}, term{-1, 0, 1, 0}),
			poly(term{1, 0, 2, 0}, term{1, 0, 1, 0}, term{-1, 1, 0, 0})}, 2},
		{"(z^2 - w^3, zw) at 0", 2, []Vec{poly(term{1, 2, 0, 0}, term{-1, 0, 3, 0}), mono(1, 1, 0)}, 5},
		{"(z^2, zw, w^2) at 0", 2, []Vec{z2, mono(1, 1, 0), w2}, 3},
		{"the cusp over z = 0", 2, []Vec{poly(term{1, 0, 2, 0}, term{-1, 3, 0, 0}), z}, 2},
		// the curve (t^2, t^3, t^5) in the plane z1 = 0: the ideal F, and all functions that are 0 on the curve
		{"F at 0", 2, []Vec{z2, w2}, 4},
		{"the full ideal at 0", 2, []Vec{z2, w}, 2},
		{"a line has no finite number", 2, []Vec{z2, mono(1, 1, 0)}, -1},
	} {
		if got, N := Dimension(c.n, c.g, 9); got != c.want {
			t.Errorf("%s: got %d with N = %d, want %d", c.name, got, N, c.want)
		}
	}
}
