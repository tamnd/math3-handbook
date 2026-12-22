package dynkin

import (
	"fmt"
	"math/big"
	"reflect"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A9/rootsys"
)

type kind struct {
	name string
	base []rootsys.Vec
	det  int64
	dim  int
	top  []int // the highest root
}

func fill(n, x int, change map[int]int) []int {
	v := make([]int, n)
	for i := range v {
		v[i] = x
	}
	for i, y := range change {
		v[i] = y
	}
	return v
}

// kinds returns the nine types with rank at most 8.
func kinds() []kind {
	k := []kind{
		{"E_6", rootsys.SimpleE(6), 3, 78, []int{1, 2, 2, 3, 2, 1}},
		{"E_7", rootsys.SimpleE(7), 2, 133, []int{2, 2, 3, 4, 3, 2, 1}},
		{"E_8", rootsys.SimpleE(8), 1, 248, []int{2, 3, 4, 6, 5, 4, 3, 2}},
		{"F_4", rootsys.SimpleF4(), 1, 52, []int{2, 3, 4, 2}},
		{"G_2", rootsys.SimpleG2(), 1, 14, []int{3, 2}},
	}
	for n := 1; n <= 8; n++ {
		k = append(k, kind{fmt.Sprint("A_", n), rootsys.SimpleA(n), int64(n + 1), n * (n + 2), fill(n, 1, nil)})
		if n >= 2 {
			k = append(k, kind{fmt.Sprint("B_", n), rootsys.SimpleB(n), 2, n * (2*n + 1), fill(n, 2, map[int]int{0: 1})})
		}
		if n >= 3 {
			k = append(k, kind{fmt.Sprint("C_", n), rootsys.SimpleC(n), 2, n * (2*n + 1), fill(n, 2, map[int]int{n - 1: 1})})
		}
		if n >= 4 {
			k = append(k, kind{fmt.Sprint("D_", n), rootsys.SimpleD(n), 4, n * (2*n - 1),
				fill(n, 2, map[int]int{0: 1, n - 2: 1, n - 1: 1})})
		}
	}
	return k
}

func TestTypes(t *testing.T) {
	for _, k := range kinds() {
		c := Cartan(k.base)
		if d := Det(c); d.Cmp(big.NewRat(k.det, 1)) != 0 {
			t.Errorf("det %s = %s, want %d", k.name, d.RatString(), k.det)
		}
		if got := Dim(c); got != k.dim {
			t.Errorf("dim %s = %d, want %d", k.name, got, k.dim)
		}
		roots := PositiveRoots(c)
		if got := len(rootsys.Closure(k.base)); got != 2*roots.Count() {
			t.Errorf("%s has %d roots by reflections and %d positive roots by strings", k.name, got, roots.Count())
		}
		if got := Highest(c); !reflect.DeepEqual(got, k.top) {
			t.Errorf("highest root of %s = %v, want %v", k.name, got, k.top)
		}
		if last := roots.Level[len(roots.Level)-1]; len(last) != 1 || !reflect.DeepEqual(last[0], k.top) {
			t.Errorf("last level of %s = %v", k.name, last)
		}
	}
}

func TestMatricesAndDiagrams(t *testing.T) {
	want := []struct {
		base  []rootsys.Vec
		c     Matrix
		edges []Edge
	}{
		{rootsys.SimpleB(2), Matrix{{2, -2}, {-1, 2}}, []Edge{{1, 2, 2}}},
		{rootsys.SimpleC(2), Matrix{{2, -1}, {-2, 2}}, []Edge{{2, 1, 2}}},
		{rootsys.SimpleG2(), Matrix{{2, -1}, {-3, 2}}, []Edge{{2, 1, 3}}},
		{rootsys.SimpleB(3), Matrix{{2, -1, 0}, {-1, 2, -2}, {0, -1, 2}}, []Edge{{1, 2, 1}, {2, 3, 2}}},
		{rootsys.SimpleC(3), Matrix{{2, -1, 0}, {-1, 2, -1}, {0, -2, 2}}, []Edge{{1, 2, 1}, {3, 2, 2}}},
		{rootsys.SimpleD(4), Matrix{{2, -1, 0, 0}, {-1, 2, -1, -1}, {0, -1, 2, 0}, {0, -1, 0, 2}},
			[]Edge{{1, 2, 1}, {2, 3, 1}, {2, 4, 1}}},
		{rootsys.SimpleF4(), Matrix{{2, -1, 0, 0}, {-1, 2, -2, 0}, {0, -1, 2, -1}, {0, 0, -1, 2}},
			[]Edge{{1, 2, 1}, {2, 3, 2}, {3, 4, 1}}},
	}
	for _, w := range want {
		c := Cartan(w.base)
		if !reflect.DeepEqual(c, w.c) {
			t.Errorf("Cartan matrix %v, want %v", c, w.c)
		}
		if got := Diagram(c); !reflect.DeepEqual(got, w.edges) {
			t.Errorf("diagram %v, want %v", got, w.edges)
		}
	}
	// The chain 1-3-4-5-6-7-8 with 2 joined to 4.
	e8 := []Edge{{1, 3, 1}, {2, 4, 1}, {3, 4, 1}, {4, 5, 1}, {5, 6, 1}, {6, 7, 1}, {7, 8, 1}}
	if got := Diagram(Cartan(rootsys.SimpleE(8))); !reflect.DeepEqual(got, e8) {
		t.Errorf("diagram of E_8: %v", got)
	}
}

func TestFiniteType(t *testing.T) {
	raw, classes := []int{1, 5, 15, 88}, []int{1, 3, 3, 5}
	for n := 1; n <= 4; n++ {
		seen := map[string]bool{}
		count := 0
		for _, c := range FiniteType(n) {
			if Connected(c) {
				count++
				seen[Canonical(c)] = true
			}
		}
		if count != raw[n-1] || len(seen) != classes[n-1] {
			t.Errorf("rank %d: %d matrices in %d classes, want %d in %d", n, count, len(seen), raw[n-1], classes[n-1])
		}
		for _, k := range kinds() {
			if len(k.base) == n && !seen[Canonical(Cartan(k.base))] {
				t.Errorf("%s was not found", k.name)
			}
		}
	}
}

// TestTrees checks det T(p, q, r) = pqr(1/p + 1/q + 1/r - 1).
func TestTrees(t *testing.T) {
	for p := 1; p <= 7; p++ {
		for q := 1; q <= p; q++ {
			for r := 1; r <= q; r++ {
				want := big.NewRat(int64(q*r+p*r+p*q-p*q*r), 1)
				if d := Det(Tree(p, q, r)); d.Cmp(want) != 0 {
					t.Errorf("det T(%d,%d,%d) = %s, want %s", p, q, r, d.RatString(), want.RatString())
				}
			}
		}
	}
}

func mul(a, b Matrix) Matrix {
	c := make(Matrix, len(a))
	for i := range a {
		c[i] = make([]int, len(b))
		for k := range b {
			for j := range b {
				c[i][j] += a[i][k] * b[k][j]
			}
		}
	}
	return c
}

func comb(a Matrix, s int, b Matrix, t int) Matrix {
	c := make(Matrix, len(a))
	for i := range a {
		for j := range a {
			c[i] = append(c[i], s*a[i][j]+t*b[i][j])
		}
	}
	return c
}

func bracket(a, b Matrix) Matrix { return comb(mul(a, b), 1, mul(b, a), -1) }

// units returns the sum of s E_ij over the triples (s, i, j), with i and j from 1 to n.
func units(n int, terms ...[3]int) Matrix {
	m := make(Matrix, n)
	for i := range m {
		m[i] = make([]int, n)
	}
	for _, t := range terms {
		m[t[1]-1][t[2]-1] = t[0]
	}
	return m
}

// TestSerre checks the Serre relations for sl_3 and sp_4 in matrices. For sp_4 the transposed matrix fails.
func TestSerre(t *testing.T) {
	sl3e := []Matrix{units(3, [3]int{1, 1, 2}), units(3, [3]int{1, 2, 3})}
	sl3f := []Matrix{units(3, [3]int{1, 2, 1}), units(3, [3]int{1, 3, 2})}
	// sp_4 with 1' = 3 and 2' = 4: the roots eps_1 - eps_2 and 2 eps_2.
	sp4e := []Matrix{units(4, [3]int{1, 1, 2}, [3]int{-1, 4, 3}), units(4, [3]int{1, 2, 4})}
	sp4f := []Matrix{units(4, [3]int{1, 2, 1}, [3]int{-1, 3, 4}), units(4, [3]int{1, 4, 2})}
	ok := func(e, f []Matrix, c Matrix) bool {
		n := len(e[0])
		zero := units(n)
		h := []Matrix{bracket(e[0], f[0]), bracket(e[1], f[1])}
		good := reflect.DeepEqual(bracket(h[0], h[1]), zero)
		for i := range e {
			for j := range e {
				good = good && reflect.DeepEqual(bracket(h[i], e[j]), comb(e[j], c[j][i], zero, 0)) &&
					reflect.DeepEqual(bracket(h[i], f[j]), comb(f[j], -c[j][i], zero, 0))
				if i == j {
					continue
				}
				x, y := e[j], f[j]
				for range 1 - c[j][i] {
					x, y = bracket(e[i], x), bracket(f[i], y)
				}
				good = good && reflect.DeepEqual(bracket(e[i], f[j]), zero) &&
					reflect.DeepEqual(x, zero) && reflect.DeepEqual(y, zero)
			}
		}
		return good
	}
	if !ok(sl3e, sl3f, Cartan(rootsys.SimpleA(2))) {
		t.Error("the Serre relations fail for sl_3")
	}
	if !ok(sp4e, sp4f, Cartan(rootsys.SimpleC(2))) {
		t.Error("the Serre relations fail for sp_4")
	}
	if ok(sp4e, sp4f, Cartan(rootsys.SimpleB(2))) {
		t.Error("the transposed matrix should fail for sp_4")
	}
}
