package arrangement

import (
	"testing"
)

func h(a []int64, b int64) Hyperplane {
	g, err := NewHyperplane(a, b)
	if err != nil {
		panic(err)
	}
	return g
}

func lines(eqs ...[3]int64) Arr {
	var hs []Hyperplane
	for _, e := range eqs {
		hs = append(hs, h([]int64{e[0], e[1]}, e[2]))
	}
	return New(2, hs)
}

func check(t *testing.T, name string, a Arr, want Poly) {
	t.Helper()
	if got := a.CharMobius(); !got.Equal(want) {
		t.Errorf("%s: χ = %v, want %v", name, got, want)
	}
}

// The three lines of Section 12.1 and Figure d13-har-cuts.
func TestThreeLines(t *testing.T) {
	general := lines([3]int64{1, 0, 0}, [3]int64{0, 1, 0}, [3]int64{1, 1, 1})
	concurrent := lines([3]int64{1, 0, 0}, [3]int64{0, 1, 0}, [3]int64{1, 1, 0})
	twoParallel := lines([3]int64{1, 0, 0}, [3]int64{1, 0, 1}, [3]int64{0, 1, 0})
	threeParallel := lines([3]int64{1, 0, 0}, [3]int64{1, 0, 1}, [3]int64{1, 0, 2})
	cases := []struct {
		name    string
		a       Arr
		want    Poly
		regions int64
		size    int
		central bool
	}{
		{"general", general, Poly{3, -3, 1}, 7, 7, false},
		{"concurrent", concurrent, Poly{2, -3, 1}, 6, 5, true},
		{"two parallel", twoParallel, Poly{2, -3, 1}, 6, 6, false},
		{"three parallel", threeParallel, Poly{0, -3, 1}, 4, 4, false},
	}
	for _, c := range cases {
		check(t, c.name, c.a, c.want)
		if r := c.a.Regions(); r != c.regions {
			t.Errorf("%s: %d regions, want %d", c.name, r, c.regions)
		}
		if s := len(c.a.Intersections().Dim); s != c.size {
			t.Errorf("%s: |L| = %d, want %d", c.name, s, c.size)
		}
		if c.a.Central() != c.central {
			t.Errorf("%s: central is wrong", c.name)
		}
	}
}

func TestFamilies(t *testing.T) {
	for n := 0; n <= 4; n++ {
		check(t, "coordinate", Coordinate(n), Roots(repeat(1, n)...))
	}
	for n := 1; n <= 5; n++ {
		rs := []int64{}
		for i := range n {
			rs = append(rs, int64(i))
		}
		check(t, "braid", Braid(n), Roots(rs...))
		if r := Braid(n).Rank(); r != n-1 {
			t.Errorf("braid %d has rank %d", n, r)
		}
	}
	for n := 1; n <= 4; n++ {
		check(t, "shi", Shi(n), Roots(append([]int64{0}, repeat(int64(n), n-1)...)...))
		cat := []int64{0}
		for k := n + 1; k <= 2*n-1; k++ {
			cat = append(cat, int64(k))
		}
		check(t, "catalan", Catalan(n), Roots(cat...))
		var b, z []int64
		for k := 1; k <= n; k++ {
			b = append(b, int64(2*k-1))
			z = append(z, int64(k))
		}
		check(t, "type B", TypeB(n), Roots(b...))
		check(t, "braid and zero", BraidZero(n), Roots(z...))
	}
	for m := 1; m <= 6; m++ {
		var eqs [][3]int64 // the lines y = k x + k^2 are in general position
		for k := int64(1); k <= int64(m); k++ {
			eqs = append(eqs, [3]int64{k, -1, -k * k})
		}
		check(t, "general lines", lines(eqs...), Poly{int64(m * (m - 1) / 2), int64(-m), 1})
		check(t, "parallel", Parallel(3, m), Poly{-int64(m), 1}.Shift(2))
	}
	square := lines([3]int64{1, 0, 0}, [3]int64{1, 0, 1}, [3]int64{0, 1, 0}, [3]int64{0, 1, 1})
	check(t, "square", square, Roots(2, 2))
	c4 := Graphical(4, [][2]int{{0, 1}, {1, 2}, {2, 3}, {3, 0}})
	check(t, "four-cycle", c4, Poly{0, 1}.Mul(Poly{-1, 1}).Mul(Poly{3, -3, 1}))
	check(t, "cone over Shi 3", Shi(3).Cone(), Roots(0, 1, 3, 3))
}

func repeat(v int64, k int) []int64 {
	out := make([]int64, k)
	for i := range out {
		out[i] = v
	}
	return out
}

// The counts of the Shi arrangement for n = 3 in Section 12.7 and the regions named for Chapter 13.
func TestCounts(t *testing.T) {
	for _, c := range []struct{ p, want int64 }{{5, 20}, {7, 112}, {11, 704}} {
		if got := Shi(3).Count(c.p); got != c.want {
			t.Errorf("Shi 3 over F_%d: %d points, want %d", c.p, got, c.want)
		}
	}
	for n := 1; n <= 4; n++ {
		for _, p := range []int64{2, 3, 5, 7, 11} {
			if int(p) <= n {
				continue
			}
			shi := p
			cat := p
			for range n - 1 {
				shi *= p - int64(n)
			}
			for k := n + 1; k <= 2*n-1; k++ {
				cat *= p - int64(k)
			}
			if got := Shi(n).Count(p); got != shi {
				t.Errorf("Shi %d over F_%d: %d, want %d", n, p, got, shi)
			}
			if got := Catalan(n).Count(p); got != cat {
				t.Errorf("Catalan %d over F_%d: %d, want %d", n, p, got, cat)
			}
		}
	}
	for _, c := range []struct {
		name string
		a    Arr
		want int64
	}{{"braid", Braid(3), 6}, {"Shi", Shi(3), 16}, {"Catalan", Catalan(3), 30}, {"Linial", Linial(3), 7}, {"semiorder", Semiorder(3), 19}, {"semiorder 4", Semiorder(4), 183}} {
		if got := c.a.Regions(); got != c.want {
			t.Errorf("%s: %d, want %d", c.name, got, c.want)
		}
	}
}

// A prime that is too small: x = 0, y = 0 and x + y = 2 over F_2.
func TestSmallPrime(t *testing.T) {
	a := lines([3]int64{1, 0, 0}, [3]int64{0, 1, 0}, [3]int64{1, 1, 2})
	chi := a.CharMobius()
	if got := a.Count(2); got != 0 || chi.Eval(2) != 1 {
		t.Errorf("count %d, χ(2) = %d", got, chi.Eval(2))
	}
	if n := a.GoodN(); n.Int64() != 2 {
		t.Errorf("N = %v, want 2", n)
	}
	for _, p := range []int64{3, 5, 7, 11, 13} {
		if a.Count(p) != chi.Eval(p) {
			t.Errorf("p = %d", p)
		}
	}
	pts := New(1, []Hyperplane{h([]int64{1}, 0), h([]int64{1}, 2)})
	if pts.Count(2) != 1 || pts.CharMobius().Eval(2) != 0 {
		t.Errorf("two points modulo 2")
	}
}
