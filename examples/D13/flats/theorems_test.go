package flats

import (
	"math/big"
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/D13/matroid"
)

// TestSubsets checks prop:glt-subsets: χ(M, t) is the sum of (-1)^|A| t^(r - r(A)) over all subsets A, also when M
// has a loop and both sides are 0.
func TestSubsets(t *testing.T) {
	for _, m := range matroids() {
		if !slices.Equal(CharPoly(m), SubsetSum(m)) {
			t.Fatalf("χ and the subset sum differ: %v %v", CharPoly(m), SubsetSum(m))
		}
	}
}

// graphs returns the multigraphs used to test prop:glt-chromatic: all simple graphs on at most 5 vertices, and some
// graphs with parallel edges, with loops and with several components.
func graphs() [][2]any {
	var out [][2]any
	for nv := 1; nv <= 5; nv++ {
		all := Complete(nv)
		for s := range 1 << len(all) {
			var e [][2]int
			for i, x := range all {
				if s>>uint(i)&1 == 1 {
					e = append(e, x)
				}
			}
			out = append(out, [2]any{nv, e})
		}
	}
	out = append(out,
		[2]any{3, [][2]int{{0, 1}, {0, 1}, {1, 2}}},
		[2]any{3, [][2]int{{0, 1}, {1, 1}}},
		[2]any{6, [][2]int{{0, 1}, {1, 2}, {0, 2}, {3, 4}, {4, 5}, {3, 5}, {3, 5}}},
		[2]any{4, [][2]int{{0, 1}, {1, 2}, {2, 3}, {3, 0}}})
	return out
}

// TestChromatic checks prop:glt-chromatic: P(G, t) = t^c χ(M(G), t).
func TestChromatic(t *testing.T) {
	for _, g := range graphs() {
		nv, e := g[0].(int), g[1].([][2]int)
		m := matroid.Graphic(nv, e)
		c := Components(nv, e, Set(1)<<uint(len(e))-1)
		chi := CharPoly(m)
		for k := range 6 {
			want := Colorings(nv, e, k)
			got := Eval(chi, int64(k))
			for range c {
				got *= int64(k)
			}
			if got != want {
				t.Fatalf("P(G, %d) = %d but t^c χ = %d for %v", k, want, got, e)
			}
		}
	}
	for n := 1; n <= 6; n++ { // K_n: χ = (t - 1)(t - 2)...(t - n + 1)
		var e []int64
		for i := 1; i < n; i++ {
			e = append(e, int64(i))
		}
		if !slices.Equal(CharPoly(matroid.Graphic(n, Complete(n))), Roots(e)) {
			t.Errorf("χ(M(K_%d))", n)
		}
	}
}

// TestBrokenCircuits checks thm:glt-broken-circuits for every order of the elements of the loopless matroids with
// at most five elements and for the natural order of the others, and the partner of the proof.
func TestBrokenCircuits(t *testing.T) {
	for i, m := range matroids() {
		if Loops(m) != 0 {
			continue
		}
		orders := [][]int{nil}
		if m.N <= 5 && i < 70 {
			orders = perms(m.N)
		}
		for _, p := range orders {
			mm := m
			if p != nil {
				mm, _ = matroid.New(m.N, func(s Set) bool {
					var u Set
					for j, pj := range p {
						if s.Has(j) {
							u |= 1 << uint(pj)
						}
					}
					return m.Indep[u]
				})
			}
			nbc := NBC(mm)
			chi := CharPoly(mm) // coefficient of t^(r - k) is w_k
			r := mm.Rank()
			for k := range nbc {
				var wk int64
				if k <= r {
					wk = chi[r-k]
				}
				sign := int64(1 - 2*(k%2))
				if nbc[k] != sign*wk {
					t.Fatalf("NBC sets of size %d: %d, w_k = %d", k, nbc[k], wk)
				}
			}
		}
		bc := BrokenCircuits(m)
		for a := range Set(1 << m.N) {
			b, e, ok := Partner(m, a)
			if ok != HasBroken(a, bc) {
				t.Fatal("the partner exists exactly for the sets with a broken circuit")
			}
			if !ok {
				if m.Rk[a] != a.Len() {
					t.Fatal("a set with no broken circuit is independent")
				}
				continue
			}
			c, e2, ok2 := Partner(m, b)
			if !ok2 || c != a || e2 != e || m.Closure(a) != m.Closure(b) {
				t.Fatal("the partner is not an involution with the same closure")
			}
		}
	}
}

// TestModular checks the lemmas of Section 9.6 and thm:glt-modular-factor on every element of every lattice.
func TestModular(t *testing.T) {
	for _, m := range matroids() {
		L := Of(m).Lat
		r := L.Rank[L.Top()]
		chi := L.CharPoly()
		if !L.Modular(0) || !L.Modular(L.Top()) {
			t.Fatal("0̂ and 1̂ are modular")
		}
		for _, a := range L.Atoms() {
			if !L.Modular(a) {
				t.Fatal("an atom is not modular")
			}
		}
		mod := make([]bool, L.N)
		for x := range L.N {
			mod[x] = L.Modular(x)
		}
		for x := range L.N {
			if !mod[x] {
				continue
			}
			for v := range L.N { // lem:glt-rank-add
				for y := range L.N {
					if L.Leq[v][x] && L.Meet[y][x] == 0 && L.Rank[L.Join[v][y]] != L.Rank[v]+L.Rank[y] {
						t.Fatal("rank of v ∨ y")
					}
				}
			}
			left, right := L.ModularFactors(x)
			if !slices.Equal(Mul(left, right), chi) {
				t.Fatal("Stanley's factorization fails")
			}
			I, el := L.Interval(0, x) // lem:glt-transitive
			for i := range I.N {
				if I.Modular(i) && !mod[el[i]] {
					t.Fatal("modular in [0, x] but not in L")
				}
			}
		}
		if c := L.ModularChain(); c != nil {
			var e []int64
			at := L.Atoms()
			for i := 1; i <= r; i++ {
				n := 0
				for _, a := range at {
					if L.Leq[a][c[i]] && !L.Leq[a][c[i-1]] {
						n++
					}
				}
				e = append(e, int64(n))
			}
			if !slices.Equal(Roots(e), chi) {
				t.Fatal("cor:glt-supersolvable fails")
			}
		}
		// Every line meets every hyperplane exactly when L is modular, and W_1 = W_{r-1} exactly when L is modular.
		allMod := !slices.Contains(mod, false)
		meet := true
		for x := range L.N {
			for y := range L.N {
				if L.Rank[x] == 2 && L.Rank[y] == r-1 && L.Meet[x][y] == 0 {
					meet = false
				}
			}
		}
		W, _ := L.Whitney()
		if r >= 2 && (meet != allMod || (W[1] == W[r-1]) != allMod) {
			t.Fatalf("modular %v, lines meet hyperplanes %v, W %v", allMod, meet, W)
		}
	}
}

// TestLevels checks lem:glt-permutation and thm:glt-levels, and the factorization of the matrix of the pairs with
// join 1̂ into ζ, the diagonal of μ(z, 1̂) and the transpose of ζ.
func TestLevels(t *testing.T) {
	for _, m := range matroids() {
		L := Of(m).Lat
		r := L.Rank[L.Top()]
		mu := L.Mu()
		for x := range L.N {
			if mu[x][L.Top()] == 0 {
				t.Fatal("μ(x, 1̂) = 0")
			}
			for y := range L.N {
				var s int64
				for z := range L.N {
					if L.Leq[x][z] && L.Leq[y][z] {
						s += mu[z][L.Top()]
					}
				}
				if (s == 1) != (L.Join[x][y] == L.Top()) || s < 0 || s > 1 {
					t.Fatal("the factorization of the matrix fails")
				}
			}
		}
		p := L.Permutation()
		if p == nil {
			t.Fatal("no permutation")
		}
		seen := make([]bool, L.N)
		for x, y := range p {
			if seen[y] || L.Join[x][y] != L.Top() || L.Rank[x]+L.Rank[y] < r {
				t.Fatal("not a permutation with x ∨ p(x) = 1̂")
			}
			seen[y] = true
		}
		W, _ := L.Whitney()
		for k := 0; k <= r; k++ {
			lo, hi := 0, 0
			for i := 0; i <= k; i++ {
				lo += W[i]
				hi += W[r-i]
			}
			if lo > hi {
				t.Fatalf("thm:glt-levels fails at k = %d: %v", k, W)
			}
		}
	}
}

// det returns the determinant of a square matrix of rationals by Gaussian elimination. It changes the matrix.
func det(a [][]*big.Rat) *big.Rat {
	d := big.NewRat(1, 1)
	n := len(a)
	for c := range n {
		p := -1
		for r := c; r < n; r++ {
			if a[r][c].Sign() != 0 {
				p = r
				break
			}
		}
		if p < 0 {
			return new(big.Rat)
		}
		if p != c {
			a[p], a[c] = a[c], a[p]
			d.Neg(d)
		}
		d.Mul(d, a[c][c])
		for r := c + 1; r < n; r++ {
			f := new(big.Rat).Quo(a[r][c], a[c][c])
			for k := c; k < n; k++ {
				a[r][k] = new(big.Rat).Sub(a[r][k], new(big.Rat).Mul(f, a[c][k]))
			}
		}
	}
	return d
}

// TestDeterminant checks that the matrix of the pairs with join 1̂ has the determinant ∏ μ(z, 1̂) on small
// lattices, as the factorization ζDζ^T shows.
func TestDeterminant(t *testing.T) {
	for _, m := range matroids()[:60] {
		L := Of(m).Lat
		mu := L.Mu()
		a := make([][]*big.Rat, L.N)
		want := big.NewRat(1, 1)
		for x := range L.N {
			a[x] = make([]*big.Rat, L.N)
			for y := range L.N {
				v := int64(0)
				if L.Join[x][y] == L.Top() {
					v = 1
				}
				a[x][y] = big.NewRat(v, 1)
			}
			want.Mul(want, big.NewRat(mu[x][L.Top()], 1))
		}
		if det(a).Cmp(want) != 0 {
			t.Fatal("the determinant is not the product of the μ(z, 1̂)")
		}
	}
}
