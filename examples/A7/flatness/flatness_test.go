package flatness

import (
	"math/big"
	"math/rand"
	"slices"
	"strings"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A4/smith"
)

func TestFlatExamples(t *testing.T) {
	Z := smith.Int{}
	if v := Flat(Z, smith.Ints([][]int64{{2, 0}, {0, 0}})); v.Flat || v.Rank != 1 || v.Torsion.Int64() != 2 {
		t.Errorf("Z/2 + Z: %+v", v)
	}
	if v := Flat(Z, smith.Ints([][]int64{{1}, {2}})); !v.Flat || v.Rank != 1 {
		t.Errorf("Z^2/(1, 2): %+v", v)
	}
	if v := Flat(Z, smith.Ints([][]int64{{2, 1}, {0, 3}})); v.Flat || v.Torsion.Int64() != 6 {
		t.Errorf("Z/6: %+v", v)
	}
	Q := smith.QX{}
	if v := Flat(Q, [][]smith.Poly{{smith.P(0, 1)}}); v.Flat || v.Rank != 0 || !Q.Equal(v.Torsion, smith.P(0, 1)) {
		t.Errorf("Q[t]/(t): %+v", v)
	}
	// The relation (t, 1 + t) has entries that generate the unit ideal.
	if v := Flat(Q, [][]smith.Poly{{smith.P(0, 1)}, {smith.P(1, 1)}}); !v.Flat || v.Rank != 1 {
		t.Errorf("Q[t]^2/(t, 1 + t): %+v", v)
	}
}

// det is the determinant of the rows r and the columns c of a.
func det(a [][]int64, r, c []int) int64 {
	if len(r) == 0 {
		return 1
	}
	var d int64
	sign := int64(1)
	for i := range c {
		rest := slices.Delete(slices.Clone(c), i, i+1)
		d += sign * a[r[0]][c[i]] * det(a, r[1:], rest)
		sign = -sign
	}
	return d
}

func subsets(n, s int) [][]int {
	var out [][]int
	for z := range 1 << n {
		var x []int
		for i := range n {
			if z>>i&1 == 1 {
				x = append(x, i)
			}
		}
		if len(x) == s {
			out = append(out, x)
		}
	}
	return out
}

// fitting returns the generator of the j-th Fitting ideal, for 0 <= j <= n.
func fitting(a [][]int64, j int) int64 {
	n, m := len(a), len(a[0])
	g := new(big.Int)
	for _, r := range subsets(n, n-j) {
		for _, c := range subsets(m, n-j) {
			g.GCD(nil, nil, g, new(big.Int).Abs(big.NewInt(det(a, r, c))))
		}
	}
	return g.Int64()
}

// The module is flat of rank r exactly when Fitt_r = Z and Fitt_(r-1) = 0.
func TestFlatAgainstFittingIdeals(t *testing.T) {
	rng := rand.New(rand.NewSource(12))
	flat := 0
	for range 3000 {
		n, m := 1+rng.Intn(3), 1+rng.Intn(3)
		a := make([][]int64, n)
		for i := range a {
			a[i] = make([]int64, m)
			for j := range a[i] {
				a[i][j] = int64(rng.Intn(7) - 3)
			}
		}
		r := 0
		for fitting(a, r) == 0 {
			r++
		}
		want := fitting(a, r) == 1
		if v := Flat(smith.Int{}, smith.Ints(a)); v.Flat != want || v.Rank != r {
			t.Fatalf("%v: got %+v, want flat %v of rank %d", a, v, want, r)
		}
		if want {
			flat++
		}
	}
	if flat < 100 || flat > 2900 {
		t.Errorf("only one kind of module was tested: %d of 3000 are flat", flat)
	}
}

func rats(c ...int64) []*big.Rat {
	var out []*big.Rat
	for _, x := range c {
		out = append(out, big.NewRat(x, 1))
	}
	return out
}

func TestFibres(t *testing.T) {
	blowUp := [][]int64{{1, 0}, {1, 1}}
	family := [][]int64{{1, 1}}
	squares := [][]int64{{2, 0}, {0, 2}}
	for _, c := range []struct {
		name string
		m    int
		e    [][]int64
		c    []*big.Rat
		eqs  []string
		dim  int
	}{
		{"blow-up", 2, blowUp, rats(0, 0), []string{"x1 = 0", "x1 x2 = 0"}, 1},
		{"blow-up", 2, blowUp, rats(1, 0), []string{"x1 = 1", "x1 x2 = 0"}, 0},
		{"blow-up", 2, blowUp, rats(1, 2), []string{"x1 = 1", "x1 x2 = 2"}, 0},
		{"blow-up", 2, blowUp, rats(0, 1), []string{"x1 = 0", "x1 x2 = 1"}, -1},
		{"xy = t", 2, family, rats(0), []string{"x1 x2 = 0"}, 1},
		{"xy = t", 2, family, rats(5), []string{"x1 x2 = 5"}, 1},
		{"squares", 2, squares, rats(0, 0), []string{"x1^2 = 0", "x2^2 = 0"}, 0},
		{"squares", 2, squares, rats(1, 0), []string{"x1^2 = 1", "x2^2 = 0"}, 0},
		{"squares", 2, squares, rats(1, 2), []string{"x1^2 = 1", "x2^2 = 2"}, 0},
		{"cusp", 1, [][]int64{{2}, {3}}, rats(4, 8), []string{"x1^2 = 4", "x1^3 = 8"}, 0},
		{"cusp", 1, [][]int64{{2}, {3}}, rats(4, 9), []string{"x1^2 = 4", "x1^3 = 9"}, -1},
		{"constant", 1, [][]int64{{0}}, rats(1), []string{"1 = 1"}, 1},
		{"constant", 1, [][]int64{{0}}, rats(2), []string{"1 = 2"}, -1},
	} {
		f := FibreOf(c.m, c.e, c.c)
		if !slices.Equal(f.Equations, c.eqs) || f.Dim != c.dim {
			t.Errorf("%s over %v: got %+v, want %v of dimension %d", c.name, c.c, f, c.eqs, c.dim)
		}
	}
}

// For values 0 and 1 and exponents at most 2, a fibre of dimension d in two
// variables has at least 36^d and at most 16 * 36^d points over F_37. So the
// number of points gives the dimension.
func TestFibresByCounting(t *testing.T) {
	const p = 37
	pow := func(x, n int64) int64 {
		r := int64(1)
		for range n {
			r = r * x % p
		}
		return r
	}
	for i := range 81 {
		e := [][]int64{{int64(i % 3), int64(i / 3 % 3)}, {int64(i / 9 % 3), int64(i / 27)}}
		for c := range int64(4) {
			count := 0
			for x := range int64(p) {
				for y := range int64(p) {
					if pow(x, e[0][0])*pow(y, e[0][1])%p == c&1 && pow(x, e[1][0])*pow(y, e[1][1])%p == c>>1 {
						count++
					}
				}
			}
			want := -1
			for q := 1; count >= q; q *= p - 1 {
				want++
			}
			if f := FibreOf(2, e, rats(c&1, c>>1)); f.Dim != want {
				t.Errorf("%v over %d, %d: dimension %d, but %d points over F_37", e, c&1, c>>1, f.Dim, count)
			}
		}
	}
}

// The relation between x^n and x is (1, -n). It is tested up to n = 1000 and
// refused above, unless the second value is 1. The three monomials of huge have
// the relation (1, -2^40, 2^80 - 1), and 2^80 - 1 is too large for an int64.
func TestLargePowers(t *testing.T) {
	two := new(big.Rat).SetInt(new(big.Int).Lsh(big.NewInt(1), maxPower)) // 2^1000
	ones := rats(1, 1, 1)
	huge := [][]int64{{1 << 40, 1}, {1, 1 << 40}, {0, 1}}
	for _, c := range []struct {
		name string
		m    int
		e    [][]int64
		c    []*big.Rat
		dim  int
	}{
		{"at the bound", 1, [][]int64{{maxPower}, {1}}, []*big.Rat{two, big.NewRat(2, 1)}, 0},
		{"at the bound", 1, [][]int64{{maxPower}, {1}}, rats(3, 2), -1},
		{"above it, over 1", 1, [][]int64{{maxPower + 1}, {1}}, rats(1, 1), 0},
		{"huge, over 1", 2, huge, ones, 0},
	} {
		if f := FibreOf(c.m, c.e, c.c); f.Dim != c.dim {
			t.Errorf("%s: got dimension %d, want %d", c.name, f.Dim, c.dim)
		}
	}
	refuses := func(name string, m int, e [][]int64, c []*big.Rat) {
		defer func() {
			if msg, ok := recover().(string); !ok || !strings.Contains(msg, "too large") {
				t.Errorf("%s: want a panic with a clear message, got %q", name, msg)
			}
		}()
		FibreOf(m, e, c)
	}
	refuses("above the bound", 1, [][]int64{{maxPower + 1}, {1}}, rats(1, 2))
	refuses("beyond int64", 2, huge, rats(1, 1, 2))
}
