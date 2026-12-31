package arrangement

import (
	"math/big"
	"math/rand/v2"
	"testing"

	"github.com/tamnd/math3-handbook/examples/D13/flats"
	"github.com/tamnd/math3-handbook/examples/D13/matroid"
)

// random returns m random equations with small integer coefficients in Q^n. Some may coincide, so the
// arrangement can have fewer than m hyperplanes.
func random(r *rand.Rand, n, m, size int) Arr {
	var hs []Hyperplane
	for len(hs) < m {
		a := make([]int64, n)
		for i := range a {
			a[i] = int64(r.IntN(2*size+1) - size)
		}
		g, err := NewHyperplane(a, int64(r.IntN(2*size+1)-size))
		if err == nil {
			hs = append(hs, g)
		}
	}
	return New(n, hs)
}

var primes = []int64{2, 3, 5, 7, 11, 13}

// The three ways to χ agree, and so do the cone, the essential arrangement and the poset facts.
func TestRandom(t *testing.T) {
	r := rand.New(rand.NewPCG(12, 2026))
	for trial := range 400 {
		n := 1 + trial%4
		a := random(r, n, 1+r.IntN(7), 1+trial%3)
		chi := a.CharMobius()
		if w := a.CharWhitney(); !w.Equal(chi) {
			t.Fatalf("Whitney %v, Möbius %v for %v", w, chi, a.Key())
		}
		if d := a.CharRecursion(); !d.Equal(chi) {
			t.Fatalf("recursion %v, Möbius %v for %v", d, chi, a.Key())
		}
		if c := a.Cone().CharMobius(); !c.Equal(Poly{-1, 1}.Mul(chi)) {
			t.Fatalf("cone %v for %v", c, a.Key())
		}
		P := a.Intersections()
		top := -1
		for x := range P.Dim {
			all := true
			for y := range P.Dim {
				if !P.Leq(y, x) {
					all = false
				}
			}
			if all {
				top = x
			}
		}
		if (top >= 0) != a.Central() {
			t.Fatalf("a greatest element exists: %v, central: %v", top >= 0, a.Central())
		}
		for x := range P.Dim { // covers lower the dimension by 1
			for y := range P.Dim {
				if x == y || !P.Leq(x, y) {
					continue
				}
				cover := true
				for z := range P.Dim {
					if z != x && z != y && P.Leq(x, z) && P.Leq(z, y) {
						cover = false
					}
				}
				if cover && P.Dim[y] != P.Dim[x]-1 {
					t.Fatalf("a cover from dimension %d to %d", P.Dim[x], P.Dim[y])
				}
			}
		}
		rk := a.Rank()
		for range 3 {
			u := make([][]int64, n)
			for i := range u {
				u[i] = make([]int64, rk)
				for j := range u[i] {
					u[i][j] = int64(r.IntN(5) - 2)
				}
			}
			e, ok := a.Essential(u)
			if !ok {
				continue
			}
			if e.Rank() != rk || !chi.Equal(e.CharMobius().Shift(n-rk)) {
				t.Fatalf("essential arrangement of %v", a.Key())
			}
		}
		if n <= 3 && len(a.H) <= 6 {
			N := a.GoodN()
			for _, p := range primes {
				if new(big.Int).Mod(N, big.NewInt(p)).Sign() == 0 {
					continue
				}
				if got := a.Count(p); got != chi.Eval(p) {
					t.Fatalf("p = %d: count %d, χ(p) = %d for %v", p, got, chi.Eval(p), a.Key())
				}
			}
		}
	}
}

// A restriction is a set: two hyperplanes can give one hyperplane of H, and a parallel one gives nothing.
func TestRestrictionSet(t *testing.T) {
	a := New(3, []Hyperplane{h([]int64{0, 0, 1}, 0), h([]int64{1, 0, 1}, 0), h([]int64{1, 0, 2}, 0), h([]int64{0, 0, 1}, 1), h([]int64{0, 1, 0}, 0)})
	res := a.Restrict(0)
	if len(res.H) != 2 || res.N != 2 {
		t.Fatalf("restriction %v", res.Key())
	}
	if !a.CharMobius().Equal(a.Delete(0).CharMobius().Sub(res.CharMobius())) {
		t.Fatalf("deletion and restriction")
	}
}

// The arrangement of a graph and the chromatic polynomial.
func TestGraphs(t *testing.T) {
	r := rand.New(rand.NewPCG(3, 9))
	for range 150 {
		n := 1 + r.IntN(6)
		var edges [][2]int
		for i := range n {
			for j := i + 1; j < n; j++ {
				if r.IntN(2) == 0 {
					edges = append(edges, [2]int{i, j})
				}
			}
		}
		chi := Graphical(n, edges).CharMobius()
		for k := range 8 {
			if chi.Eval(int64(k)) != Chromatic(n, edges, k) {
				t.Fatalf("graph %v at %d", edges, k)
			}
		}
	}
}

// χ of a product is the product of the polynomials.
func TestProduct(t *testing.T) {
	r := rand.New(rand.NewPCG(5, 5))
	for range 60 {
		n, m := 1+r.IntN(2), 1+r.IntN(2)
		a, b := random(r, n, 1+r.IntN(4), 2), random(r, m, 1+r.IntN(4), 2)
		var hs []Hyperplane
		for _, g := range a.H {
			c := Hyperplane{B: g.B}
			c.A = append(append(c.A, g.A...), zeros(m)...)
			hs = append(hs, c)
		}
		for _, g := range b.H {
			c := Hyperplane{B: g.B}
			c.A = append(append(c.A, zeros(n)...), g.A...)
			hs = append(hs, c)
		}
		if !New(n+m, hs).CharMobius().Equal(a.CharMobius().Mul(b.CharMobius())) {
			t.Fatalf("product")
		}
	}
}

func zeros(k int) []*big.Rat {
	out := make([]*big.Rat, k)
	for i := range out {
		out[i] = new(big.Rat)
	}
	return out
}

// m hyperplanes in general position: χ is the sum of (-1)^k C(m, k) t^(n-k) for k ≤ n.
func TestGeneralPosition(t *testing.T) {
	r := rand.New(rand.NewPCG(8, 1))
	for found := 0; found < 40; {
		n, m := 1+r.IntN(3), 1+r.IntN(6)
		a := random(r, n, m, 9)
		if len(a.H) != m || !generic(a) {
			continue
		}
		found++
		want := make(Poly, n+1)
		c := int64(1)
		for k := 0; k <= n && k <= m; k++ {
			if k > 0 {
				c = c * int64(m-k+1) / int64(k)
			}
			if k%2 == 0 {
				want[n-k] = c
			} else {
				want[n-k] = -c
			}
		}
		if !a.CharMobius().Equal(want) {
			t.Fatalf("general position n=%d m=%d", n, m)
		}
	}
}

func generic(a Arr) bool {
	m := len(a.H)
	for mask := 1; mask < 1<<m; mask++ {
		var s []int
		for k := range m {
			if mask>>k&1 == 1 {
				s = append(s, k)
			}
		}
		ok, d := a.Meet(s)
		if len(s) <= a.N && (!ok || d != a.N-len(s)) {
			return false
		}
		if len(s) > a.N && ok {
			return false
		}
	}
	return true
}

// For all graphs with at most five vertices: L(M(G)) has a modular chain exactly when G is chordal. A modular
// coatom cuts the edges of a star whose leaves form a clique.
func TestChordal(t *testing.T) {
	for n := 1; n <= 5; n++ {
		var all [][2]int
		for i := range n {
			for j := i + 1; j < n; j++ {
				all = append(all, [2]int{i, j})
			}
		}
		for mask := 0; mask < 1<<len(all); mask++ {
			var edges [][2]int
			for k, e := range all {
				if mask>>k&1 == 1 {
					edges = append(edges, e)
				}
			}
			F := flats.Of(matroid.Graphic(n, edges))
			if (F.ModularChain() != nil) != chordal(n, edges) {
				t.Fatalf("graph %v", edges)
			}
			for x := range F.N {
				if F.Rank[x] != F.Rank[F.Top()]-1 || !F.Modular(x) {
					continue
				}
				var cut [][2]int
				for k, e := range edges {
					if !F.Sets[x].Has(k) {
						cut = append(cut, e)
					}
				}
				if !starClique(cut, edges) {
					t.Fatalf("graph %v, cut %v", edges, cut)
				}
			}
		}
	}
}

func adjacent(edges [][2]int, u, v int) bool {
	for _, e := range edges {
		if (e[0] == u && e[1] == v) || (e[0] == v && e[1] == u) {
			return true
		}
	}
	return false
}

// chordal removes simplicial vertices while it can.
func chordal(n int, edges [][2]int) bool {
	alive := make([]bool, n)
	for i := range alive {
		alive[i] = true
	}
	for left := n; left > 0; left-- {
		found := false
		for v := range n {
			if !alive[v] {
				continue
			}
			var nb []int
			for u := range n {
				if alive[u] && u != v && adjacent(edges, u, v) {
					nb = append(nb, u)
				}
			}
			ok := true
			for i := range nb {
				for j := i + 1; j < len(nb); j++ {
					if !adjacent(edges, nb[i], nb[j]) {
						ok = false
					}
				}
			}
			if ok {
				alive[v] = false
				found = true
				break
			}
		}
		if !found {
			return false
		}
	}
	return true
}

func starClique(cut [][2]int, edges [][2]int) bool {
	for _, v := range []int{cut[0][0], cut[0][1]} {
		var leaves []int
		star := true
		for _, e := range cut {
			switch v {
			case e[0]:
				leaves = append(leaves, e[1])
			case e[1]:
				leaves = append(leaves, e[0])
			default:
				star = false
			}
		}
		if !star {
			continue
		}
		for i := range leaves {
			for j := i + 1; j < len(leaves); j++ {
				if !adjacent(edges, leaves[i], leaves[j]) {
					return false
				}
			}
		}
		return true
	}
	return false
}
