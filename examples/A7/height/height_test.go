package height

import (
	"reflect"
	"testing"
)

// The numbers of A7, Chapter 7.

func TestTwoComponents(t *testing.T) {
	gens := [][]int{{1, 1, 0}, {1, 0, 1}} // (xy, xz) in k[x, y, z], Section 7.2
	if got, want := MinimalPrimes(3, gens), [][]int{{0}, {1, 2}}; !reflect.DeepEqual(got, want) {
		t.Errorf("the minimal primes of (xy, xz) are %v, want (x) and (y, z)", got)
	}
	if h := Height(3, gens); h != 1 {
		t.Errorf("ht(xy, xz) = %d, want 1", h)
	}
}

func TestThreeAxes(t *testing.T) {
	gens := [][]int{{1, 1, 0}, {0, 1, 1}, {1, 0, 1}} // (xy, yz, xz), the three coordinate axes
	if got, want := MinimalPrimes(3, gens), [][]int{{0, 1}, {0, 2}, {1, 2}}; !reflect.DeepEqual(got, want) {
		t.Errorf("the minimal primes of (xy, yz, xz) are %v, want (x, y), (x, z) and (y, z)", got)
	}
	if h := Height(3, gens); h != 2 {
		t.Errorf("ht(xy, yz, xz) = %d, want 2", h)
	}
}

func TestPrincipal(t *testing.T) {
	gens := [][]int{{2, 1, 0, 3}} // one monomial x^2 y w^3: the primes (x), (y), (w), each of height 1
	if got, want := MinimalPrimes(4, gens), [][]int{{0}, {1}, {3}}; !reflect.DeepEqual(got, want) {
		t.Errorf("the minimal primes of (x^2 y w^3) are %v", got)
	}
}

func TestTwistedCubic(t *testing.T) {
	names := []string{"x", "y", "z", "w"}
	x, y, z, w := []int64{1, 0, 0, 0}, []int64{0, 1, 0, 0}, []int64{0, 0, 1, 0}, []int64{0, 0, 0, 1}
	ms := Minors([][]int64{x, y, z}, [][]int64{y, z, w}) // Section 7.1
	var got []string
	for _, m := range ms {
		got = append(got, m.Format(names))
	}
	if want := []string{"xz - y^2", "xw - yz", "yw - z^2"}; !reflect.DeepEqual(got, want) {
		t.Errorf("the minors are %v, want %v", got, want)
	}
}

func TestQuartic(t *testing.T) {
	names := []string{"x", "y", "z", "w", "v"}
	e := func(i int) []int64 { f := make([]int64, 5); f[i] = 1; return f }
	ms := Minors([][]int64{e(0), e(1), e(2), e(3)}, [][]int64{e(1), e(2), e(3), e(4)}) // exr:kpit-compute
	var got []string
	for _, m := range ms {
		got = append(got, m.Format(names))
	}
	want := []string{"xz - y^2", "xw - yz", "xv - yw", "yw - z^2", "yv - zw", "zv - w^2"}
	if !reflect.DeepEqual(got, want) {
		t.Errorf("the minors are %v, want %v", got, want)
	}
}
