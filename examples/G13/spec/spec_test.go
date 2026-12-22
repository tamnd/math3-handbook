package spec

import (
	"errors"
	"slices"
	"testing"
)

// On Spec Z/12 the fractions 1/2 on D(2) and 1/3 on D(3) glue to 11, and the overlap is empty, so N = 2.
func TestGlueZ12(t *testing.T) {
	b, N, err := Glue(Int{}, 12, []int{1, 1}, []int{2, 3})
	if b != 11 || N != 2 || err != nil {
		t.Errorf("got %d, N = %d, %v", b, N, err)
	}
}

func fiveIntegers(b int) (a, f []int) {
	for _, p := range []int{2, 3, 5, 7, 11} {
		f = append(f, 2310/p)
		a = append(a, b*2310/p)
	}
	return a, f
}

// Five fractions on Spec Z, with denominators of which any four have a common factor.
func TestGlueFiveIntegers(t *testing.T) {
	a, f := fiveIntegers(17)
	if b, N, err := Glue(Int{}, 0, a, f); b != 17 || N != 0 || err != nil {
		t.Errorf("got %d, N = %d, %v", b, N, err)
	}
	if _, _, err := Glue(Int{}, 0, a[:4], f[:4]); !errors.Is(err, ErrCover) {
		t.Errorf("four sets do not cover: %v", err)
	}
	a[0]++
	if _, _, err := Glue(Int{}, 0, a, f); !errors.Is(err, ErrAgree) {
		t.Errorf("fractions that differ: %v", err)
	}
}

// Five fractions on Spec Z/27720. The sets D(f_i) are single points, and the answer solves five congruences.
func TestGlueFivePoints(t *testing.T) {
	m := 8 * 9 * 5 * 7 * 11
	var a, f []int
	for i, q := range []int{8, 9, 5, 7, 11} {
		f = append(f, m/q)
		a = append(a, (i+1)*(m/q))
	}
	b, N, err := Glue(Int{}, m, a, f)
	if err != nil || N != 0 {
		t.Fatalf("N = %d, %v", N, err)
	}
	for i, q := range []int{8, 9, 5, 7, 11} {
		if (b-i-1)%q != 0 {
			t.Errorf("%d is not %d modulo %d", b, i+1, q)
		}
	}
	if b != 22313 {
		t.Errorf("b = %d", b)
	}
}

// lagrange gives the five products of the x - j with j != i in F_7[x], for i and j from 0 to 4.
func lagrange() [][]int {
	R := Poly{7}
	var f [][]int
	for i := range 5 {
		g := R.Const(1)
		for j := range 5 {
			if j != i {
				g = R.Mul(g, R.Reduce([]int{-j, 1}))
			}
		}
		f = append(f, g)
	}
	return f
}

// Five fractions on the affine line over F_7, and modulo the product of the x - i, where gluing is interpolation.
func TestGlueFivePolynomials(t *testing.T) {
	R := Poly{7}
	f := lagrange()
	want := []int{3, 0, 1, 5} // 5x^3 + x^2 + 3
	var a, values [][]int
	for i, g := range f {
		a = append(a, R.Mul(want, g))
		v := ((5*i+1)*i*i + 3) % 7
		values = append(values, R.Mul(R.Const(v), g))
	}
	if b, N, err := Glue(R, nil, a, f); !slices.Equal(b, want) || N != 0 || err != nil {
		t.Errorf("got %v, N = %d, %v", b, N, err)
	}
	m := R.Mul(f[0], R.Reduce([]int{0, 1}))
	if b, N, err := Glue(R, m, values, f); !slices.Equal(b, want) || N != 0 || err != nil {
		t.Errorf("interpolation: got %v, N = %d, %v", b, N, err)
	}
}

// For all n < 32 and all pairs of denominators that cover Spec Z/n, each pair a_1/f_1, a_2/f_2 that comes from one
// element of Z/n glues to this element.
func TestGlueAll(t *testing.T) {
	for n := 1; n < 32; n++ {
		for f1 := range n {
			for f2 := range n {
				d, _, _ := Gcd(Int{}, f1, f2)
				if d, _, _ = Gcd(Int{}, d, n); d != 1 {
					continue
				}
				for b := range n {
					got, _, err := Glue(Int{}, n, []int{b * f1 % n, b * f2 % n}, []int{f1, f2})
					if err != nil || got != b {
						t.Fatalf("n = %d, f = %d, %d, b = %d: got %d, %v", n, f1, f2, b, got, err)
					}
				}
			}
		}
	}
	if b, N, err := Glue(Int{}, 0, []int{3, 5}, []int{1, 0}); b != 3 || N != 1 || err != nil { // D(0) is empty
		t.Errorf("an empty set in the cover: %d, N = %d, %v", b, N, err)
	}
	if b, _, err := Glue(Int{}, 1, nil, nil); b != 0 || err != nil {
		t.Errorf("the zero ring: %d, %v", b, err)
	}
}

type kind struct{ points, deg, mult int }

func kindOf(ps []Point) kind {
	if len(ps) == 0 {
		return kind{}
	}
	return kind{len(ps), ps[0].Deg, ps[0].Mult}
}

func prime(n int) bool {
	for d := 2; d*d <= n; d++ {
		if n%d == 0 {
			return false
		}
	}
	return n > 1
}

// The curve x^2 + 1 = 0: two points for p = 1 mod 4, one point of degree 2 for p = 3 mod 4, one double point for 2.
func TestGaussian(t *testing.T) {
	for p := range 100 {
		if !prime(p) {
			continue
		}
		want := kind{2, 1, 1}
		if p == 2 {
			want = kind{1, 1, 2}
		} else if p%4 == 3 {
			want = kind{1, 2, 1}
		}
		ps, ok := Fibre([][]int{{1, 0, 1}}, p)
		if got := kindOf(ps); !ok || got != want {
			t.Errorf("p = %d: %v, want %v", p, got, want)
		}
		sum := 0
		for _, x := range ps {
			sum += x.Deg * x.Mult
		}
		if sum != 2 {
			t.Errorf("p = %d: the degrees add up to %d", p, sum)
		}
	}
}

// The curve 2x - 1 = 0 has one point over each odd prime and none over 2.
func TestHalf(t *testing.T) {
	for p := range 100 {
		if !prime(p) {
			continue
		}
		ps, ok := Fibre([][]int{{-1, 2}}, p)
		if !ok || (p == 2) != (len(ps) == 0) || p > 2 && kindOf(ps) != (kind{1, 1, 1}) {
			t.Errorf("p = %d: %v", p, ps)
		}
	}
}

// The curves x^2 + 1 = 0 and 2x - 1 = 0 meet in the point (5, x - 3) only, and x^2 + 1 = 0 meets x = 7 over 2 and 5.
func TestMeet(t *testing.T) {
	for _, c := range []struct {
		g    []int
		want map[int][]int
	}{{[]int{-1, 2}, map[int][]int{5: {2, 1}}}, {[]int{-7, 1}, map[int][]int{2: {1, 1}, 5: {3, 1}}}} {
		for p := range 200 {
			if !prime(p) {
				continue
			}
			ps, ok := Fibre([][]int{{1, 0, 1}, c.g}, p)
			g, meets := c.want[p]
			if !ok || meets != (len(ps) == 1) || meets && !slices.Equal(ps[0].G, g) {
				t.Errorf("g = %v, p = %d: %v", c.g, p, ps)
			}
		}
	}
	if _, ok := Fibre([][]int{{10, 0, 5}}, 5); ok {
		t.Error("5 divides all coefficients")
	}
}
