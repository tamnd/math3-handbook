package chern

import (
	"maps"
	"testing"
)

// TestSym has the classes of Section 13.2 and of the exercise on quintic threefolds.
func TestSym(t *testing.T) {
	for _, c := range []struct {
		d, k int
		want Poly
	}{
		{1, 2, Poly{{0, 1}: 1}},
		{2, 1, Poly{{1, 0}: 3}},
		{2, 3, Poly{{1, 1}: 4}},
		{3, 4, Poly{{2, 1}: 18, {0, 2}: 9}},
		{5, 6, Poly{{4, 1}: 600, {2, 2}: 1450, {0, 3}: 225}},
	} {
		if got := Sym(c.d).Part(c.k); !maps.Equal(got, c.want) {
			t.Errorf("c_%d of Sym^%d is %v, want %v", c.k, c.d, got, c.want)
		}
	}
}

// TestLines counts lines on hypersurfaces of degree 2n-3 in P^n. The number for n = 5 is the known one of Schubert's calculus.
func TestLines(t *testing.T) {
	for i, want := range []int64{1, 27, 2875, 698005} {
		n := i + 2
		if got := Lines(n+1, Sym(2*n-3).Part(2*n-2)); got != want {
			t.Errorf("P^%d: %d lines, want %d", n, got, want)
		}
	}
	// lines on a quadric: the degree of c_1 c_3(Sym^2)
	if got := Lines(4, Sym(2).Part(3).Mul(Poly{{1, 0}: 1})); got != 4 {
		t.Errorf("quadric: %d, want 4", got)
	}
	for i, want := range []int64{1, 1, 2, 5, 14, 42} {
		if got := Lines(i+2, Poly{{2 * i, 0}: 1}); got != want {
			t.Errorf("degree of Gr(2, %d) is %d, want %d", i+2, got, want)
		}
	}
}

// TestProducts checks the number of zeros n+1 and the class of the diagonal.
func TestProducts(t *testing.T) {
	for n := range 6 {
		if got := Tangent(n, 0).Degree(); got != int64(n+1) {
			t.Errorf("P^%d: %d zeros", n, got)
		}
		for i := range n + 1 {
			c := NewClass(n, n)
			c[i][n-i] = 1
			if got := c.Mul(Diagonal(n)).Degree(); got != 1 {
				t.Errorf("P^%d: g^%d h^%d on the diagonal is %d", n, i, n-i, got)
			}
		}
		if got := Tangent(n, n).Mul(Diagonal(n)); got.Degree() != Binomial(2*n+2, n) {
			t.Errorf("P^%d: c_n of T + T is %d", n, got.Degree())
		}
	}
	if got := Tangent(1, 1); got[1][0] != 2 || got[0][1] != 2 || got[1][1] != 4 {
		t.Errorf("P^1 x P^1: %v", got)
	}
}

// TestHypersurfaces has the numbers of Section 13.5.
func TestHypersurfaces(t *testing.T) {
	for i, want := range [][3]int64{{9, 3, 1}, {8, 4, 1}, {3, 9, 1}, {0, 24, 2}, {5, 55, 5}, {24, 108, 11}, {63, 189, 21}} {
		d := i + 1
		k2, c2, chi := Surface(d)
		if [3]int64{k2, c2, chi} != want || k2+c2 != 12*chi || chi != 1+Binomial(d-1, 3) {
			t.Errorf("degree %d: %d, %d, %d, want %v", d, k2, c2, chi, want)
		}
	}
	if a := Hypersurface(3, 5); a[1] != 0 || a[2] != 10 || a[3] != -40 || 5*a[3] != -200 {
		t.Errorf("quintic threefold: %v", a)
	}
	for n := 1; n <= 6; n++ {
		for d := 1; d <= 7; d++ {
			p := int64(1)
			for range n + 2 {
				p *= int64(1 - d)
			}
			if got, want := int64(d)*Hypersurface(n, d)[n], (p-1)/int64(d)+int64(n+2); got != want {
				t.Errorf("dimension %d, degree %d: %d, want %d", n, d, got, want)
			}
		}
	}
}

// TestPlanes has the length and the number of the example with two planes and a third.
func TestPlanes(t *testing.T) {
	if length, number := Planes(); length != 3 || number != 2 {
		t.Errorf("length %d and number %d, want 3 and 2", length, number)
	}
}
