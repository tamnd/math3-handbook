package linext

import (
	"math/big"
	"math/rand/v2"
	"slices"
	"testing"
)

// brute counts the linear extensions of p by trying all orders of the elements.
func brute(p *Poset) (count int, before [][]int) {
	before = make([][]int, p.N)
	for i := range before {
		before[i] = make([]int, p.N)
	}
	order := make([]int, p.N)
	for i := range order {
		order[i] = i
	}
	var rec func(k int)
	rec = func(k int) {
		if k == p.N {
			if p.IsExtension(order) {
				count++
				for i, x := range order {
					for _, y := range order[i+1:] {
						before[x][y]++
					}
				}
			}
			return
		}
		for i := k; i < p.N; i++ {
			order[k], order[i] = order[i], order[k]
			rec(k + 1)
			order[k], order[i] = order[i], order[k]
		}
	}
	rec(0)
	return count, before
}

// bruteOrder counts the order-preserving maps from p to the chain 1 < ... < m by trying all maps.
func bruteOrder(p *Poset, m int) int {
	f := make([]int, p.N)
	count := 0
	var rec func(k int)
	rec = func(k int) {
		if k == p.N {
			for x := range p.N {
				for y := range p.N {
					if p.Less(x, y) && f[x] > f[y] {
						return
					}
				}
			}
			count++
			return
		}
		for v := 1; v <= m; v++ {
			f[k] = v
			rec(k + 1)
		}
	}
	rec(0)
	return count
}

// key returns a canonical form of p: the least list of pairs over all relabellings.
func key(p *Poset) string {
	perm := make([]int, p.N)
	for i := range perm {
		perm[i] = i
	}
	best := ""
	var rec func(k int)
	rec = func(k int) {
		if k == p.N {
			b := make([]byte, 0, p.N*p.N)
			for x := range p.N {
				for y := range p.N {
					if p.Less(perm[x], perm[y]) {
						b = append(b, '1')
					} else {
						b = append(b, '0')
					}
				}
			}
			if best == "" || string(b) < best {
				best = string(b)
			}
			return
		}
		for i := k; i < p.N; i++ {
			perm[k], perm[i] = perm[i], perm[k]
			rec(k + 1)
			perm[k], perm[i] = perm[i], perm[k]
		}
	}
	rec(0)
	return best
}

// allPosets returns the posets with n elements, one for each class of isomorphic posets. Each poset has an
// extension, so it is isomorphic to a poset in which x < y implies x < y as numbers.
func allPosets(n int) []*Poset {
	var pairs [][2]int
	for x := range n {
		for y := x + 1; y < n; y++ {
			pairs = append(pairs, [2]int{x, y})
		}
	}
	seen := map[string]bool{}
	var out []*Poset
	for mask := 0; mask < 1<<len(pairs); mask++ {
		p, err := New(n, func(x, y int) bool {
			for i, e := range pairs {
				if e == [2]int{x, y} {
					return mask>>i&1 == 1
				}
			}
			return false
		})
		if err != nil {
			continue
		}
		if k := key(p); !seen[k] {
			seen[k] = true
			out = append(out, p)
		}
	}
	return out
}

func TestBoolean(t *testing.T) {
	for k, want := range []int64{1, 2, 48, 1680384} {
		if got := Boolean(k + 1).Count(); got.Cmp(big.NewInt(want)) != 0 {
			t.Fatalf("e(B_%d) = %v, want %d", k+1, got, want)
		}
	}
	if got := len(Boolean(3).DownSets()); got != 20 {
		t.Fatalf("B_3 has %d down-sets, want 20", got)
	}
}

func TestSmallPosets(t *testing.T) {
	counts := []int{1, 1, 2, 5, 16, 63}
	values := map[string]bool{}
	for n := range 6 {
		ps := allPosets(n)
		if len(ps) != counts[n] {
			t.Fatalf("%d posets with %d elements, want %d", len(ps), n, counts[n])
		}
		for _, p := range ps {
			e, before := brute(p)
			if p.Count().Cmp(big.NewInt(int64(e))) != 0 {
				t.Fatalf("Count = %v, brute force %d", p.Count(), e)
			}
			for x := range p.N {
				for y := range p.N {
					if p.Before(x, y).Cmp(big.NewInt(int64(before[x][y]))) != 0 {
						t.Fatalf("Before(%d, %d) = %v, brute force %d", x, y, p.Before(x, y), before[x][y])
					}
				}
			}
			for m := range 4 {
				if p.Order(m).Cmp(big.NewInt(int64(bruteOrder(p, m)))) != 0 {
					t.Fatalf("Order(%d) = %v, brute force %d", m, p.Order(m), bruteOrder(p, m))
				}
			}
			if !p.IsChain() {
				values[p.Delta().RatString()] = true
			}
			if lb := p.ForestFormula(); lb.Cmp(new(big.Rat).SetInt(p.Count())) > 0 {
				t.Fatalf("e(P) = %v is below n!/prod = %v", p.Count(), lb)
			}
		}
	}
	var got []string
	for v := range values {
		got = append(got, v)
	}
	slices.SortFunc(got, func(a, b string) int {
		ra, _ := new(big.Rat).SetString(a)
		rb, _ := new(big.Rat).SetString(b)
		return ra.Cmp(rb)
	})
	want := []string{"1/3", "4/11", "3/8", "2/5", "3/7", "4/9", "7/15", "1/2"}
	if !slices.Equal(got, want) {
		t.Fatalf("the values of delta for posets with at most 5 elements are %v, want %v", got, want)
	}
}

func TestSums(t *testing.T) {
	two := Chain(2)
	p := Union(two, Chain(1)) // 2 + 1
	if p.Count().Int64() != 3 || p.Delta().RatString() != "1/3" {
		t.Fatalf("2 + 1: e = %v, delta = %v", p.Count(), p.Delta())
	}
	for m := range 7 {
		if got, want := p.Order(m).Int64(), int64(m*m*(m+1)/2); got != want {
			t.Fatalf("Omega(2 + 1, %d) = %d, want %d", m, got, want)
		}
	}
	q := Union(two, two) // 2 + 2
	if q.Count().Int64() != 6 || q.Delta().RatString() != "1/2" {
		t.Fatalf("2 + 2: e = %v, delta = %v", q.Count(), q.Delta())
	}
	r := OrdinalSum(OrdinalSum(p, Chain(1)), p) // (2 + 1) ⊕ 1 ⊕ (2 + 1)
	if r.Count().Int64() != 9 || r.Delta().RatString() != "1/3" {
		t.Fatalf("ordinal sum: e = %v, delta = %v", r.Count(), r.Delta())
	}
	rng := rand.New(rand.NewPCG(2, 26))
	for range 100 {
		a, b := randomPoset(rng, 1+rng.IntN(4)), randomPoset(rng, 1+rng.IntN(4))
		ea, eb := a.Count().Int64(), b.Count().Int64()
		binom := new(big.Int).Binomial(int64(a.N+b.N), int64(a.N)).Int64()
		if got := Union(a, b).Count().Int64(); got != binom*ea*eb {
			t.Fatalf("e(P + Q) = %d, want %d", got, binom*ea*eb)
		}
		if got := OrdinalSum(a, b).Count().Int64(); got != ea*eb {
			t.Fatalf("e(P ⊕ Q) = %d, want %d", got, ea*eb)
		}
	}
}

// randomPoset returns a random poset with n elements whose order agrees with the order of the numbers.
func randomPoset(rng *rand.Rand, n int) *Poset {
	var pairs [][2]int
	for x := range n {
		for y := x + 1; y < n; y++ {
			if rng.IntN(3) == 0 {
				pairs = append(pairs, [2]int{x, y})
			}
		}
	}
	p, _ := FromPairs(n, pairs)
	return p
}

func TestGrid(t *testing.T) {
	// The product of chains with 2 and n elements: a_i is element i, b_i is element n + i.
	catalan := []int64{1, 2, 5, 14, 42, 132, 429, 1430}
	for n := 1; n <= len(catalan); n++ {
		var pairs [][2]int
		for i := range n {
			pairs = append(pairs, [2]int{i, n + i})
			if i+1 < n {
				pairs = append(pairs, [2]int{i, i + 1}, [2]int{n + i, n + i + 1})
			}
		}
		p, err := FromPairs(2*n, pairs)
		if err != nil {
			t.Fatal(err)
		}
		if got := p.Count().Int64(); got != catalan[n-1] {
			t.Fatalf("2 by %d grid: %d extensions, want %d", n, got, catalan[n-1])
		}
	}
}

func TestForests(t *testing.T) {
	for _, size := range []int{7, 15} {
		parent := make([]int, size)
		parent[0] = -1
		for x := 1; x < size; x++ {
			parent[x] = (x - 1) / 2
		}
		p, err := Forest(parent)
		if err != nil {
			t.Fatal(err)
		}
		want := map[int]int64{7: 80, 15: 21964800}[size]
		if p.Count().Int64() != want || p.ForestFormula().Cmp(big.NewRat(want, 1)) != 0 {
			t.Fatalf("binary tree with %d nodes: e = %v, formula %v, want %d", size, p.Count(), p.ForestFormula(), want)
		}
	}
	rng := rand.New(rand.NewPCG(1, 1))
	for range 300 {
		n := 1 + rng.IntN(12)
		parent := make([]int, n)
		for x := range n {
			parent[x] = -1
			if x > 0 && rng.IntN(5) > 0 {
				parent[x] = rng.IntN(x)
			}
		}
		p, err := Forest(parent)
		if err != nil {
			t.Fatal(err)
		}
		if p.ForestFormula().Cmp(new(big.Rat).SetInt(p.Count())) != 0 {
			t.Fatalf("forest %v: e = %v, formula %v", parent, p.Count(), p.ForestFormula())
		}
	}
}

func TestWidthTwo(t *testing.T) {
	// Chains a_1 < a_2 < a_3 (elements 0, 1, 2) and b_1 < b_2 < b_3 (3, 4, 5), with b_2 < a_2.
	p, err := FromPairs(6, [][2]int{{0, 1}, {1, 2}, {3, 4}, {4, 5}, {4, 1}})
	if err != nil {
		t.Fatal(err)
	}
	if p.Count().Int64() != 10 {
		t.Fatalf("e = %v, want 10", p.Count())
	}
	for j, want := range []string{"3/10", "3/5", "9/10"} { // p(a_1, b_j)
		if got := p.Share(0, 3+j).RatString(); got != want {
			t.Fatalf("p(a_1, b_%d) = %s, want %s", j+1, got, want)
		}
	}
	if got := p.Delta().RatString(); got != "2/5" {
		t.Fatalf("delta = %s, want 2/5", got)
	}
}

func TestBadInput(t *testing.T) {
	if _, err := FromPairs(2, [][2]int{{0, 1}, {1, 0}}); err == nil {
		t.Fatal("a cycle was accepted")
	}
	if _, err := New(2, func(x, y int) bool { return x == y }); err == nil {
		t.Fatal("a reflexive relation was accepted")
	}
}
