package hasse

import (
	"math/rand"
	"testing"

	"github.com/tamnd/math3-handbook/examples/T5/hilbert"
)

// search looks for a zero with whole coordinates of absolute value at most n.
// It splits the form into two halves and compares the values.
func search(a []int64, n int64) bool {
	k := len(a) / 2
	left := map[int64]bool{}
	var walk func(a []int64, s int64, zero bool, f func(int64, bool) bool) bool
	walk = func(a []int64, s int64, zero bool, f func(int64, bool) bool) bool {
		if len(a) == 0 {
			return f(s, zero)
		}
		for x := int64(0); x <= n; x++ {
			if walk(a[1:], s+a[0]*x*x, zero && x == 0, f) {
				return true
			}
		}
		return false
	}
	if walk(a[:k], 0, true, func(s int64, zero bool) bool {
		left[s] = true
		return s == 0 && !zero
	}) {
		return true
	}
	return walk(a[k:], 0, true, func(s int64, zero bool) bool {
		return !zero && left[-s]
	})
}

func TestTernary(t *testing.T) {
	yes := 0
	for a := int64(1); a <= 12; a++ {
		for b := a; b <= 12; b++ {
			for c := int64(1); c <= 12; c++ {
				q := []int64{a, b, -c}
				ok, _ := Decide(q)
				if ok != search(q, 24) {
					t.Fatalf("%v: decision %v is different from the search", q, ok)
				}
				if ok {
					yes++
				}
			}
		}
	}
	t.Logf("%d of %d forms have a zero", yes, 78*12)
}

func TestQuaternary(t *testing.T) {
	check := func(q []int64) {
		ok, _ := Decide(q)
		found := search(q, 8) || search(q, 16) || ok && search(q, 60)
		if ok != found {
			t.Fatalf("%v: decision %v is different from the search", q, ok)
		}
	}
	for a := int64(1); a <= 12; a++ {
		for b := a; b <= 12; b++ {
			for c := int64(1); c <= 12; c++ {
				for d := c; d <= 12; d++ {
					check([]int64{a, b, -c, -d})
				}
				for d := b; d <= 12; d++ {
					check([]int64{a, b, d, -c})
				}
			}
		}
	}
}

func TestDecide(t *testing.T) {
	for _, c := range []struct {
		a     []int64
		ok    bool
		place int64
	}{
		{[]int64{5, 7, -13}, true, 0},
		{[]int64{6, 5, -11}, true, 0},
		{[]int64{1, 1, 1, -7}, false, 2},
		{[]int64{1, 1, 1, -28}, false, 2},
		{[]int64{1, 1, -3, -3}, false, 2},
		{[]int64{1, 3, -5, -7}, true, 0},
		{[]int64{1, 1, 1, -7, -15}, true, 0},
		{[]int64{1, 1, 1, 1, 1}, false, hilbert.Inf},
		{[]int64{2, -8}, true, 0},
		{[]int64{2, -6}, false, 2},
		{[]int64{17, -1}, false, 17},
		{[]int64{1}, false, hilbert.Inf},
	} {
		if ok, place := Decide(c.a); ok != c.ok || place != c.place {
			t.Errorf("Decide(%v) = %v, %d", c.a, ok, place)
		}
	}
	if ok, _ := Decide([]int64{3, 5, -7}); ok {
		t.Error("3x^2 + 5y^2 = 7z^2 has no zero")
	}
}

func TestConic(t *testing.T) {
	for a := int64(-150); a <= 150; a++ {
		for b := int64(-150); b <= 150; b++ {
			if a == 0 || b == 0 {
				continue
			}
			if s, _ := squarefree(a); s != a {
				continue
			}
			if s, _ := squarefree(b); s != b {
				continue
			}
			want, _ := Decide([]int64{a, b, -1})
			x, y, z, ok := Conic(a, b)
			if ok != want {
				t.Fatalf("Conic(%d, %d): %v, but the decision is %v", a, b, ok, want)
			}
			if ok && (z*z != a*x*x+b*y*y || x == 0 && y == 0 && z == 0) {
				t.Fatalf("Conic(%d, %d) = %d, %d, %d is not a zero", a, b, x, y, z)
			}
		}
	}
	if x, y, z, _ := Conic(65, 91); x != 1 || y != 4 || z != 39 {
		t.Errorf("Conic(65, 91) = %d, %d, %d", x, y, z)
	}
	if x, y, z, _ := Conic(2, 7); x != 1 || y != 1 || z != 3 {
		t.Errorf("Conic(2, 7) = %d, %d, %d", x, y, z)
	}
}

func TestProductFormula(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	for i := 0; i < 10000; i++ {
		a, b := r.Int63n(200000)-100000, r.Int63n(200000)-100000
		if a == 0 || b == 0 {
			continue
		}
		s := hilbert.Symbol(a, b, hilbert.Inf)
		for _, p := range badPrimes([]int64{a, b}) {
			s *= hilbert.Symbol(a, b, p)
		}
		if s != 1 {
			t.Fatalf("the product for (%d, %d) is %d", a, b, s)
		}
	}
}

func TestThreeSquares(t *testing.T) {
	const top = 10000
	var seen [top + 1]bool
	for x := 0; x*x <= top; x++ {
		for y := x; x*x+y*y <= top; y++ {
			for z := y; x*x+y*y+z*z <= top; z++ {
				seen[x*x+y*y+z*z] = true
			}
		}
	}
	for n := 1; n <= top; n++ {
		ok, _ := Decide([]int64{1, 1, 1, int64(-n)})
		m := n
		for m%4 == 0 {
			m /= 4
		}
		if ok != seen[n] || ok != (m%8 != 7) {
			t.Fatalf("n = %d: decision %v, search %v", n, ok, seen[n])
		}
	}
}

// TestShare counts the conics of the compute exercise.
func TestShare(t *testing.T) {
	count := func(n int64) (yes, all int) {
		for a := int64(1); a <= n; a++ {
			for b := int64(1); b <= n; b++ {
				for c := int64(1); c <= n; c++ {
					all++
					if ok, _ := Decide([]int64{a, b, -c}); ok {
						yes++
					}
				}
			}
		}
		return yes, all
	}
	for _, c := range []struct {
		n    int64
		want int
	}{{10, 502}, {25, 5361}, {50, 33514}} {
		if yes, all := count(c.n); yes != c.want {
			t.Errorf("n = %d: %d of %d, want %d", c.n, yes, all, c.want)
		}
	}
}
