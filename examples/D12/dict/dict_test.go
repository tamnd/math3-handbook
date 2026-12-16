package dict

import (
	"math"
	"math/rand"
	"slices"
	"testing"
)

// heapOK reports whether the heap order holds and the positions are right.
func heapOK(q *Heap) bool {
	for i, v := range q.h {
		if q.pos[v] != i {
			return false
		}
		if i > 0 && q.key[q.h[(i-1)/2]] > q.key[v] {
			return false
		}
	}
	return true
}

func TestHeap(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	const n = 2000
	q := NewHeap(n)
	ref := map[int]int{}
	for step := 0; step < 200000; step++ {
		v := r.Intn(n)
		switch op := r.Intn(3); {
		case op == 0 && !q.Contains(v):
			k := r.Intn(1 << 20)
			q.Insert(v, k)
			ref[v] = k
		case op == 1 && q.Contains(v):
			k := q.Key(v) - r.Intn(1000)
			q.DecreaseKey(v, k)
			ref[v] = k
		case op == 2:
			v, k, ok := q.ExtractMin()
			if ok != (len(ref) > 0) {
				t.Fatalf("step %d: ExtractMin ok=%v with %d items", step, ok, len(ref))
			}
			if ok {
				for _, k2 := range ref {
					if k2 < k {
						t.Fatalf("step %d: extracted key %d, but %d is smaller", step, k, k2)
					}
				}
				if ref[v] != k {
					t.Fatalf("step %d: item %d has key %d, not %d", step, v, ref[v], k)
				}
				delete(ref, v)
			}
		}
		if q.Len() != len(ref) || (step%97 == 0 || step < 5000) && !heapOK(q) {
			t.Fatalf("step %d: heap order broken", step)
		}
	}
}

func TestHeapLogBound(t *testing.T) {
	// Proposition: each operation makes at most 2 log2 n comparisons.
	r := rand.New(rand.NewSource(2))
	for _, n := range []int{1, 2, 3, 10, 1000, 65536} {
		q := NewHeap(n)
		bound := 2 * int(math.Ceil(math.Log2(float64(n)+1)))
		for v := 0; v < n; v++ {
			c := q.Comparisons
			q.Insert(v, r.Intn(1<<30))
			if q.Comparisons-c > bound {
				t.Fatalf("n=%d: insert made %d comparisons", n, q.Comparisons-c)
			}
		}
		for v := 0; v < n; v++ {
			c := q.Comparisons
			q.DecreaseKey(v, q.Key(v)-r.Intn(1<<20))
			if q.Comparisons-c > bound {
				t.Fatalf("n=%d: decrease-key made %d comparisons", n, q.Comparisons-c)
			}
		}
		if !heapOK(q) {
			t.Fatalf("n=%d: heap order broken", n)
		}
		for q.Len() > 0 {
			c := q.Comparisons
			q.ExtractMin()
			if q.Comparisons-c > bound {
				t.Fatalf("n=%d: extract-min made %d comparisons", n, q.Comparisons-c)
			}
		}
	}
}

func TestDijkstra(t *testing.T) {
	r := rand.New(rand.NewSource(3))
	for trial := 0; trial < 200; trial++ {
		n := 1 + r.Intn(60)
		g := make([][]Edge, n)
		w := make([][]int, n) // the smallest weight of an edge u -> v, or -1
		for u := range w {
			w[u] = make([]int, n)
			for v := range w[u] {
				w[u][v] = -1
			}
		}
		for e := r.Intn(4 * n); e > 0; e-- {
			u, v, x := r.Intn(n), r.Intn(n), r.Intn(20)
			g[u] = append(g[u], Edge{v, x})
			if w[u][v] < 0 || x < w[u][v] {
				w[u][v] = x
			}
		}
		// Bellman-Ford style reference: relax all edges n times.
		ref := make([]int, n)
		for v := range ref {
			ref[v] = Inf
		}
		ref[0] = 0
		for round := 0; round < n; round++ {
			for u := 0; u < n; u++ {
				for v := 0; v < n; v++ {
					if ref[u] < Inf && w[u][v] >= 0 && ref[u]+w[u][v] < ref[v] {
						ref[v] = ref[u] + w[u][v]
					}
				}
			}
		}
		if d := Dijkstra(g, 0); !slices.Equal(d, ref) {
			t.Fatalf("trial %d: %v, want %v", trial, d, ref)
		}
	}
}

func TestBST(t *testing.T) {
	r := rand.New(rand.NewSource(4))
	var b BST
	ref := map[int]bool{}
	for step := 0; step < 100000; step++ {
		k := r.Intn(500)
		switch r.Intn(3) {
		case 0:
			if b.Insert(k) == ref[k] {
				t.Fatalf("step %d: insert %d", step, k)
			}
			ref[k] = true
		case 1:
			if b.Delete(k) != ref[k] {
				t.Fatalf("step %d: delete %d", step, k)
			}
			delete(ref, k)
		case 2:
			if b.Search(k) != ref[k] {
				t.Fatalf("step %d: search %d", step, k)
			}
		}
		if step%50 == 0 {
			want := make([]int, 0, len(ref))
			for k := range ref {
				want = append(want, k)
			}
			slices.Sort(want)
			// Proposition: in-order traversal lists the keys in increasing order.
			if got := b.Keys(); !slices.Equal(got, want) && len(want) > 0 || b.Len() != len(ref) {
				t.Fatalf("step %d: keys %v, want %v", step, got, want)
			}
		}
	}
}

func TestRandomBSTDepth(t *testing.T) {
	// Proposition: the mean depth of a random search tree is 2(1 + 1/n)H_n - 4.
	r := rand.New(rand.NewSource(5))
	for _, n := range []int{10, 100, 1000} {
		H := 0.0
		for k := 1; k <= n; k++ {
			H += 1 / float64(k)
		}
		want := 2*(1+1/float64(n))*H - 4
		const trials = 2000
		sum := 0.0
		for trial := 0; trial < trials; trial++ {
			var b BST
			for _, k := range r.Perm(n) {
				b.Insert(k)
			}
			sum += float64(b.TotalDepth()) / float64(n)
		}
		if got := sum / trials; math.Abs(got-want) > 0.03*want {
			t.Fatalf("n=%d: mean depth %.3f, want %.3f", n, got, want)
		}
	}
}

func TestAVL(t *testing.T) {
	r := rand.New(rand.NewSource(6))
	fib := []int{0, 1}
	for len(fib) < 40 {
		fib = append(fib, fib[len(fib)-1]+fib[len(fib)-2])
	}
	for _, sorted := range []bool{true, false} {
		var a AVL
		ref := map[int]bool{}
		for step := 1; step <= 20000; step++ {
			k := step
			if !sorted {
				k = r.Intn(1 << 30)
			}
			rot := a.Rotations
			if a.Insert(k) == ref[k] {
				t.Fatalf("insert %d", k)
			}
			ref[k] = true
			// Insertion makes at most two single rotations.
			if a.Rotations-rot > 2 {
				t.Fatalf("insert %d: %d rotations", k, a.Rotations-rot)
			}
			n := a.Len()
			if step < 3000 || step%101 == 0 {
				if c := a.Check(); c != n {
					t.Fatalf("step %d: check %d, want %d", step, c, n)
				}
			}
			// Theorem: n >= F(h+3) - 1, so h < 1.4405 log2(n + 2) - 1.3277.
			h := a.Height()
			if n < fib[h+3]-1 || float64(h) >= 1.4405*math.Log2(float64(n)+2)-1.3277 {
				t.Fatalf("n=%d: height %v", n, h)
			}
		}
		for k := range ref {
			if !a.Search(k) || a.Search(-k-1) {
				t.Fatalf("search %d", k)
			}
		}
	}
}

func testTable(t *testing.T, name string, ins func(uint64, int), del func(uint64) bool,
	get func(uint64) (int, bool), size func() int) {
	r := rand.New(rand.NewSource(7))
	ref := map[uint64]int{}
	for step := 0; step < 300000; step++ {
		k := uint64(r.Intn(3000))
		if r.Intn(10) == 0 {
			k = uint64(r.Int63n(P))
		}
		switch r.Intn(3) {
		case 0:
			v := r.Int()
			ins(k, v)
			ref[k] = v
		case 1:
			_, in := ref[k]
			if del(k) != in {
				t.Fatalf("%s step %d: delete %d", name, step, k)
			}
			delete(ref, k)
		case 2:
			v, ok := get(k)
			if w, in := ref[k]; ok != in || ok && v != w {
				t.Fatalf("%s step %d: search %d", name, step, k)
			}
		}
		if size() != len(ref) {
			t.Fatalf("%s step %d: %d keys, want %d", name, step, size(), len(ref))
		}
	}
}

func TestChainTable(t *testing.T) {
	c := NewChainTable(1, rand.New(rand.NewSource(8)))
	testTable(t, "chain", c.Insert, c.Delete, c.Search, c.Len)
	if c.Len() > len(c.slots) {
		t.Fatalf("load factor %d/%d", c.Len(), len(c.slots))
	}
}

func TestProbeTable(t *testing.T) {
	p := NewProbeTable(2, rand.New(rand.NewSource(9)))
	testTable(t, "probe", p.Insert, p.Delete, p.Search, p.Len)
	if 2*p.used > len(p.keys) {
		t.Fatalf("used %d of %d", p.used, len(p.keys))
	}
}

func TestMulmod(t *testing.T) {
	r := rand.New(rand.NewSource(10))
	for i := 0; i < 100000; i++ {
		a, x := uint64(r.Int63n(P)), uint64(r.Int63n(P))
		if got := mulmod(a, x); got >= P || got != refMul(a, x) {
			t.Fatalf("mulmod(%d, %d) = %d", a, x, got)
		}
	}
}

// refMul computes a*x mod P by doubling and adding.
func refMul(a, x uint64) uint64 {
	var r uint64
	for x > 0 {
		if x&1 == 1 {
			r = (r + a) % P
		}
		a = (a + a) % P
		x >>= 1
	}
	return r
}

func TestUniversal(t *testing.T) {
	// Theorem: for x != y, a random member of the family maps them to the same slot
	// with probability at most 1/m. Check with the prime 13 and m = 4 exactly.
	const p, m = 13, 4
	for x := 0; x < p; x++ {
		for y := x + 1; y < p; y++ {
			same := 0
			for a := 1; a < p; a++ {
				for b := 0; b < p; b++ {
					if (a*x+b)%p%m == (a*y+b)%p%m {
						same++
					}
				}
			}
			if same*m > p*(p-1) {
				t.Fatalf("x=%d y=%d: %d of %d", x, y, same, p*(p-1))
			}
		}
	}
}
