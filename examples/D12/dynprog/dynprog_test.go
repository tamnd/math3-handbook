package dynprog

import (
	"math"
	"math/rand"
	"testing"
)

func TestFib(t *testing.T) {
	calls := 0
	if got := FibNaive(20, &calls); got != 6765 {
		t.Fatalf("FibNaive(20) = %d", got)
	}
	if calls != 2*10946-1 { // 2F(n+1) - 1 calls
		t.Fatalf("calls = %d", calls)
	}
	for n := 0; n <= 90; n++ {
		if FibMemo(n) != FibTable(n) {
			t.Fatalf("n = %d", n)
		}
	}
	if FibTable(90) != 2880067194370816120 {
		t.Fatal("F(90)")
	}
}

// TestWeightedIntervals compares the table with all subsets for n <= 12.
func TestWeightedIntervals(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	for trial := 0; trial < 300; trial++ {
		n := 1 + r.Intn(12)
		jobs := make([]Job, n)
		for i := range jobs {
			s := r.Intn(15)
			jobs[i] = Job{s, s + 1 + r.Intn(6), 1 + r.Intn(9)}
		}
		best := 0
		for mask := 0; mask < 1<<n; mask++ {
			ok, v := true, 0
			for a := 0; a < n && ok; a++ {
				if mask>>a&1 == 0 {
					continue
				}
				v += jobs[a].V
				for b := a + 1; b < n; b++ {
					if mask>>b&1 == 1 && jobs[a].S < jobs[b].F && jobs[b].S < jobs[a].F {
						ok = false
						break
					}
				}
			}
			if ok {
				best = max(best, v)
			}
		}
		got, set := WeightedIntervals(jobs)
		if got != best {
			t.Fatalf("got %d, want %d for %v", got, best, jobs)
		}
		v := 0
		for k, a := range set {
			v += jobs[a].V
			if k > 0 && jobs[set[k-1]].F > jobs[a].S {
				t.Fatalf("overlap in %v", set)
			}
		}
		if v != got {
			t.Fatalf("the set has value %d, the table %d", v, got)
		}
	}
}

func isSubseq(s, x string) bool {
	i := 0
	for j := 0; j < len(x) && i < len(s); j++ {
		if s[i] == x[j] {
			i++
		}
	}
	return i == len(s)
}

func randWord(r *rand.Rand, n int, letters string) string {
	b := make([]byte, n)
	for i := range b {
		b[i] = letters[r.Intn(len(letters))]
	}
	return string(b)
}

// TestLCS compares the table with all subsequences of x.
func TestLCS(t *testing.T) {
	r := rand.New(rand.NewSource(2))
	for trial := 0; trial < 300; trial++ {
		x, y := randWord(r, r.Intn(10), "abc"), randWord(r, r.Intn(10), "abc")
		best := 0
		for mask := 0; mask < 1<<len(x); mask++ {
			var s []byte
			for i := range len(x) {
				if mask>>i&1 == 1 {
					s = append(s, x[i])
				}
			}
			if isSubseq(string(s), y) {
				best = max(best, len(s))
			}
		}
		got := LCS(x, y)
		if len(got) != best || !isSubseq(got, x) || !isSubseq(got, y) {
			t.Fatalf("LCS(%q, %q) = %q, want length %d", x, y, got, best)
		}
	}
	if got := LCS("ABCBDAB", "BDCABA"); len(got) != 4 {
		t.Fatalf("got %q", got)
	}
}

// editBFS finds the edit distance by breadth-first search over all words, for short words.
func editBFS(x, y, letters string) int {
	dist := map[string]int{x: 0}
	queue := []string{x}
	for len(queue) > 0 {
		w := queue[0]
		queue = queue[1:]
		if w == y {
			return dist[w]
		}
		var next []string
		for i := 0; i <= len(w); i++ {
			for _, c := range letters {
				next = append(next, w[:i]+string(c)+w[i:]) // insert
				if i < len(w) {
					next = append(next, w[:i]+string(c)+w[i+1:]) // substitute
				}
			}
			if i < len(w) {
				next = append(next, w[:i]+w[i+1:]) // delete
			}
		}
		for _, u := range next {
			if _, ok := dist[u]; !ok && len(u) <= 6 {
				dist[u] = dist[w] + 1
				queue = append(queue, u)
			}
		}
	}
	return -1
}

func TestEditDistance(t *testing.T) {
	r := rand.New(rand.NewSource(3))
	for trial := 0; trial < 200; trial++ {
		x, y := randWord(r, r.Intn(6), "ab"), randWord(r, r.Intn(6), "ab")
		want := editBFS(x, y, "ab")
		if got := EditDistance(x, y); got != want {
			t.Fatalf("EditDistance(%q, %q) = %d, want %d", x, y, got, want)
		}
		if got := EditDistanceTwoRows(x, y); got != want {
			t.Fatalf("two rows: %d, want %d", got, want)
		}
	}
	if EditDistance("kitten", "sitting") != 3 || EditDistance("sunday", "saturday") != 3 {
		t.Fatal("known distances")
	}
}

func TestLIS(t *testing.T) {
	r := rand.New(rand.NewSource(4))
	for trial := 0; trial < 300; trial++ {
		n := r.Intn(12)
		a := make([]int, n)
		for i := range a {
			a[i] = r.Intn(10)
		}
		best := 0
		for mask := 0; mask < 1<<n; mask++ {
			last, k, ok := math.MinInt, 0, true
			for i := range n {
				if mask>>i&1 == 1 {
					if a[i] <= last {
						ok = false
						break
					}
					last, k = a[i], k+1
				}
			}
			if ok {
				best = max(best, k)
			}
		}
		if got := LIS(a); got != best {
			t.Fatalf("LIS(%v) = %d, want %d", a, got, best)
		}
	}
}

// TestKnapsack compares the table with all subsets for n <= 12.
func TestKnapsack(t *testing.T) {
	r := rand.New(rand.NewSource(5))
	for trial := 0; trial < 300; trial++ {
		n := r.Intn(12)
		items := make([]Item, n)
		sum := 0
		for i := range items {
			items[i] = Item{1 + r.Intn(10), r.Intn(20)}
			sum += items[i].W
		}
		c := r.Intn(sum + 2)
		best := 0
		reach := map[int]bool{}
		for mask := 0; mask < 1<<n; mask++ {
			w, v := 0, 0
			for i := range n {
				if mask>>i&1 == 1 {
					w, v = w+items[i].W, v+items[i].V
				}
			}
			reach[w] = true
			if w <= c {
				best = max(best, v)
			}
		}
		got, set := Knapsack(items, c)
		w, v := 0, 0
		for _, i := range set {
			w, v = w+items[i].W, v+items[i].V
		}
		if got != best || v != got || w > c {
			t.Fatalf("got %d (set %v, weight %d, value %d), want %d", got, set, w, v, best)
		}
		ws := make([]int, n)
		for i := range ws {
			ws[i] = items[i].W
		}
		if SubsetSum(ws, c) != reach[c] {
			t.Fatalf("SubsetSum(%v, %d)", ws, c)
		}
	}
}

func TestMatrixChain(t *testing.T) {
	cost, order := MatrixChain([]int{30, 35, 15, 5, 10, 20, 25})
	if cost != 15125 || order != "((A1(A2A3))((A4A5)A6))" {
		t.Fatalf("got %d %s", cost, order)
	}
	// against all orders, by the recursion over the split
	r := rand.New(rand.NewSource(6))
	for trial := 0; trial < 100; trial++ {
		d := make([]int, 2+r.Intn(7))
		for i := range d {
			d[i] = 1 + r.Intn(20)
		}
		var all func(i, j int) int
		all = func(i, j int) int {
			if i == j {
				return 0
			}
			b := math.MaxInt
			for k := i; k < j; k++ {
				b = min(b, all(i, k)+all(k+1, j)+d[i-1]*d[k]*d[j])
			}
			return b
		}
		if got, _ := MatrixChain(d); got != all(1, len(d)-1) {
			t.Fatalf("d = %v", d)
		}
	}
}

func TestOptimalBST(t *testing.T) {
	r := rand.New(rand.NewSource(7))
	for trial := 0; trial < 100; trial++ {
		n := 1 + r.Intn(7)
		p := make([]float64, n+1)
		for i := 1; i <= n; i++ {
			p[i] = float64(r.Intn(10))
		}
		// all trees, by the recursion over the root
		var all func(i, j, depth int) float64
		all = func(i, j, depth int) float64 {
			if i > j {
				return 0
			}
			b := math.Inf(1)
			for root := i; root <= j; root++ {
				b = min(b, p[root]*float64(depth)+all(i, root-1, depth+1)+all(root+1, j, depth+1))
			}
			return b
		}
		if got, want := OptimalBST(p), all(1, n, 1); math.Abs(got-want) > 1e-9 {
			t.Fatalf("p = %v: got %v, want %v", p, got, want)
		}
	}
}

func TestTreeIndependent(t *testing.T) {
	r := rand.New(rand.NewSource(8))
	for trial := 0; trial < 200; trial++ {
		n := 1 + r.Intn(14)
		adj := make([][]int, n)
		for v := 1; v < n; v++ {
			u := r.Intn(v)
			adj[u] = append(adj[u], v)
			adj[v] = append(adj[v], u)
		}
		best := 0
		for mask := 0; mask < 1<<n; mask++ {
			ok := true
			for v := 0; v < n && ok; v++ {
				for _, u := range adj[v] {
					if mask>>v&1 == 1 && mask>>u&1 == 1 {
						ok = false
					}
				}
			}
			if ok {
				k := 0
				for v := range n {
					k += mask >> v & 1
				}
				best = max(best, k)
			}
		}
		if got := TreeIndependent(adj); got != best {
			t.Fatalf("got %d, want %d", got, best)
		}
	}
}

// TestHeldKarp compares the table with all permutations for n <= 8.
func TestHeldKarp(t *testing.T) {
	r := rand.New(rand.NewSource(9))
	for trial := 0; trial < 40; trial++ {
		n := 1 + r.Intn(8)
		d := make([][]int, n)
		for i := range d {
			d[i] = make([]int, n)
			for j := range d[i] {
				if i != j {
					d[i][j] = 1 + r.Intn(50)
				}
			}
		}
		perm := make([]int, n-1)
		for i := range perm {
			perm[i] = i + 1
		}
		best := math.MaxInt
		var rec func(k int)
		rec = func(k int) {
			if k == len(perm) {
				l, prev := 0, 0
				for _, c := range perm {
					l, prev = l+d[prev][c], c
				}
				best = min(best, l+d[prev][0])
				return
			}
			for i := k; i < len(perm); i++ {
				perm[k], perm[i] = perm[i], perm[k]
				rec(k + 1)
				perm[k], perm[i] = perm[i], perm[k]
			}
		}
		rec(0)
		if got := HeldKarp(d); got != best {
			t.Fatalf("n = %d: got %d, want %d", n, got, best)
		}
	}
}
