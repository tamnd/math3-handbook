package unionfind

import (
	"math"
	"math/bits"
	"math/rand"
	"testing"
)

// naive keeps a label for each element and relabels a whole set at each union.
type naive []int

func (l naive) union(x, y int) {
	a, b := l[x], l[y]
	for z := range l {
		if l[z] == b {
			l[z] = a
		}
	}
}

func TestAgreesWithNaiveLabels(t *testing.T) {
	rnd := rand.New(rand.NewSource(1))
	for _, mode := range []Mode{Compress, Halving, Plain} {
		for trial := 0; trial < 50; trial++ {
			n := 1 + rnd.Intn(200)
			f, l, lab := New(n, mode), NewLists(n), make(naive, n)
			for x := range lab {
				lab[x] = x
			}
			for op := 0; op < 3*n; op++ {
				x, y := rnd.Intn(n), rnd.Intn(n)
				if rnd.Intn(2) == 0 {
					want := lab[x] != lab[y]
					if f.Union(x, y) != want || l.Union(x, y) != want {
						t.Fatalf("mode %d: union(%d, %d) disagrees", mode, x, y)
					}
					lab.union(x, y)
				} else if f.Same(x, y) != (lab[x] == lab[y]) || (l.Find(x) == l.Find(y)) != (lab[x] == lab[y]) {
					t.Fatalf("mode %d: find(%d), find(%d) disagree", mode, x, y)
				}
			}
		}
	}
}

// The rank properties: rank grows along each path, and every rank is at most log2 n.
func TestRanks(t *testing.T) {
	rnd := rand.New(rand.NewSource(2))
	for _, mode := range []Mode{Compress, Halving, Plain} {
		n := 1 << 12
		f := New(n, mode)
		for op := 0; op < 4*n; op++ {
			f.Union(rnd.Intn(n), rnd.Intn(n))
		}
		count := make([]int, 64)
		for x := 0; x < n; x++ {
			if p := f.Parent(x); p != x && f.Rank(p) <= f.Rank(x) {
				t.Fatalf("rank does not grow from %d to %d", x, p)
			}
			if f.Rank(x) > bits.Len(uint(n))-1 {
				t.Fatalf("rank %d above log2 n", f.Rank(x))
			}
			count[f.Rank(x)]++
		}
		for r, c := range count {
			if c > n>>r {
				t.Fatalf("%d nodes of rank %d", c, r)
			}
		}
	}
}

// A sequence of m operations sets fewer than 4m + 3n parent pointers.
func TestPointerChanges(t *testing.T) {
	rnd := rand.New(rand.NewSource(3))
	for _, n := range []int{10, 1000, 100000} {
		for _, mode := range []Mode{Compress, Halving} {
			f := New(n, mode)
			m := 5 * n
			for op := 0; op < m; op++ {
				if rnd.Intn(3) == 0 {
					f.Union(rnd.Intn(n), rnd.Intn(n))
				} else {
					f.Find(rnd.Intn(n))
				}
			}
			if f.Changes >= 4*m+3*n {
				t.Fatalf("n = %d: %d changes", n, f.Changes)
			}
		}
	}
}

// The proof of the bound O(m alpha(n)) step by step: the potential is at least 0, a find of a path of s nodes
// has the amortized cost s + change of potential at most alpha(n) + 2, and a link raises the potential by at
// most alpha(n).
func TestPotentialProof(t *testing.T) {
	rnd := rand.New(rand.NewSource(4))
	for _, n := range []int{300, 2500} {
		a := Alpha(n)
		f := New(n, Compress)
		phi := f.Potential(a)
		if phi != 0 {
			t.Fatal("the start potential is not 0")
		}
		for op := 0; op < 2*n; op++ {
			x, y := rnd.Intn(n), rnd.Intn(n)
			s := f.Steps
			r := f.Find(x)
			after := f.Potential(a)
			if after < 0 || f.Steps-s+after-phi > a+2 {
				t.Fatalf("n = %d: find costs %d, potential %d to %d", n, f.Steps-s, phi, after)
			}
			phi = after
			q := f.Find(y)
			phi = f.Potential(a)
			if r != q && rnd.Intn(2) == 0 { // a link of the two roots
				f.Union(r, q)
				after = f.Potential(a)
				if after-phi > a {
					t.Fatalf("n = %d: a link raises the potential from %d to %d", n, phi, after)
				}
				phi = after
			}
		}
	}
}

// ackSlow applies the definition of A_k(j) with no shortcut.
func ackSlow(k, j int) int {
	if k == 0 {
		return j + 1
	}
	x := j
	for i := 0; i <= j; i++ {
		x = ackSlow(k-1, x)
	}
	return x
}

func TestAckermann(t *testing.T) {
	const big = math.MaxInt64 / 4
	for k := 0; k <= 2; k++ {
		for j := 0; j < 8; j++ {
			if Ack(k, j, big) != ackSlow(k, j) {
				t.Fatalf("A_%d(%d) = %d, want %d", k, j, Ack(k, j, big), ackSlow(k, j))
			}
		}
	}
	for j := 0; j < 20; j++ {
		if Ack(1, j, big) != 2*j+1 || Ack(2, j, big) != (1<<(j+1))*(j+1)-1 {
			t.Fatalf("A_1 or A_2 is wrong at %d", j)
		}
	}
	if Ack(3, 1, big) != 2047 || Ack(4, 1, big) != big {
		t.Fatal("A_3(1) or A_4(1) is wrong")
	}
	want := map[int]int{1: 0, 2: 0, 3: 1, 4: 2, 7: 2, 8: 3, 2047: 3, 2048: 4, 1 << 40: 4}
	for n, a := range want {
		if Alpha(n) != a {
			t.Fatalf("alpha(%d) = %d, want %d", n, Alpha(n), a)
		}
	}
	for n, s := range map[int]int{1: 0, 2: 1, 3: 2, 4: 2, 5: 3, 16: 3, 17: 4, 65536: 4, 65537: 5} {
		if LogStar(n) != s {
			t.Fatalf("log* %d = %d, want %d", n, LogStar(n), s)
		}
	}
}

func TestListsRelabel(t *testing.T) {
	rnd := rand.New(rand.NewSource(5))
	n := 1 << 12
	l := NewLists(n)
	for op := 0; op < 8*n; op++ {
		l.Union(rnd.Intn(n), rnd.Intn(n))
	}
	if l.Relabels > n*12 {
		t.Fatalf("%d relabels", l.Relabels)
	}
}

func TestKruskal(t *testing.T) {
	rnd := rand.New(rand.NewSource(6))
	for trial := 0; trial < 100; trial++ {
		n := 2 + rnd.Intn(5)
		var edges []Edge
		for u := 0; u < n; u++ {
			for v := u + 1; v < n; v++ {
				if rnd.Intn(3) > 0 {
					edges = append(edges, Edge{u, v, float64(rnd.Intn(20))})
				}
			}
		}
		_, got := Kruskal(n, edges)
		if want := bruteForest(n, edges); got != want {
			t.Fatalf("Kruskal gives %v, the best forest weighs %v", got, want)
		}
	}
}

// bruteForest returns the least weight of a spanning forest with the most edges, over all edge subsets.
func bruteForest(n int, edges []Edge) float64 {
	bestK, best := -1, 0.0
	for mask := 0; mask < 1<<len(edges); mask++ {
		l := make(naive, n)
		for x := range l {
			l[x] = x
		}
		k, w, ok := 0, 0.0, true
		for i, e := range edges {
			if mask>>i&1 == 1 {
				if l[e.U] == l[e.V] {
					ok = false
					break
				}
				l.union(e.U, e.V)
				k++
				w += e.W
			}
		}
		if ok && (k > bestK || k == bestK && w < best) {
			bestK, best = k, w
		}
	}
	return best
}

func TestOfflineLCA(t *testing.T) {
	rnd := rand.New(rand.NewSource(7))
	for trial := 0; trial < 100; trial++ {
		n := 1 + rnd.Intn(60)
		parent := make([]int, n)
		children := make([][]int, n)
		for v := 1; v < n; v++ {
			parent[v] = rnd.Intn(v)
			children[parent[v]] = append(children[parent[v]], v)
		}
		depth := make([]int, n)
		for v := 1; v < n; v++ {
			depth[v] = depth[parent[v]] + 1
		}
		var qs [][2]int
		for i := 0; i < 2*n; i++ {
			qs = append(qs, [2]int{rnd.Intn(n), rnd.Intn(n)})
		}
		got := OfflineLCA(children, 0, qs)
		for i, q := range qs {
			u, v := q[0], q[1]
			for u != v {
				if depth[u] >= depth[v] {
					u = parent[u]
				} else {
					v = parent[v]
				}
			}
			if got[i] != u {
				t.Fatalf("lca%v = %d, want %d", q, got[i], u)
			}
		}
	}
}

func TestPercolation(t *testing.T) {
	open := []bool{
		true, true, false,
		false, true, false,
		true, false, true,
	}
	label, count := Clusters(open, 3)
	if count != 3 || label[0] != label[4] || label[6] == label[8] || label[2] != -1 {
		t.Fatalf("clusters %v, count %d", label, count)
	}
	rnd := rand.New(rand.NewSource(8))
	sum := 0.0
	for run := 0; run < 200; run++ {
		sum += Threshold(64, rnd)
	}
	if mean := sum / 200; mean < 0.55 || mean > 0.63 {
		t.Fatalf("mean threshold %v", mean)
	}
}
