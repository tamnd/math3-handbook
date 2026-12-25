package space

import (
	"math"
	"math/bits"
	"math/rand"
	"testing"
)

// TestMaze checks the numbers of Section 3.1: 20 levels with three numbers of 20 bits.
func TestMaze(t *testing.T) {
	rooms := 1000000
	digits := bits.Len(uint(rooms - 1))
	if digits != 20 || 1<<digits != 1048576 || digits*3*digits != 1200 {
		t.Fatal("the memory of Section 3.1 is wrong")
	}
	if e := 20 * math.Log10(2e6); e < 126 || e > 127 { // at most (2 * 10^6)^20 questions at the lowest level
		t.Fatal(e)
	}
}

// TestReach checks the path with eight vertices of Section 3.4 and random graphs.
func TestReach(t *testing.T) {
	var edges [][2]int
	for v := 1; v < 8; v++ {
		edges = append(edges, [2]int{v - 1, v})
	}
	g := NewGraph(8, edges...)
	var m Meter
	if !g.Reach(0, 7, 3, &m) {
		t.Fatal("no path")
	}
	if m.MaxBits != 27 || m.Calls != 443 {
		t.Fatal(m)
	}
	m = Meter{}
	if g.Reach(7, 0, 3, &m) {
		t.Fatal("a path back")
	}
	rng := rand.New(rand.NewSource(1))
	for range 200 {
		n := 2 + rng.Intn(7)
		h := random(rng, n)
		dist := h.distances(0)
		for v := range h {
			if h.Reach(0, v, 3, &Meter{}) != (dist[v] <= 8) {
				t.Fatal(h, v)
			}
		}
	}
}

func random(rng *rand.Rand, n int) Graph {
	h := NewGraph(n)
	for u := range h {
		for v := range h {
			h[u][v] = u != v && rng.Intn(4) == 0
		}
	}
	return h
}

// distances gives the distance of each vertex from s, by a search with marks. No path gives the number 1000.
func (g Graph) distances(s int) []int {
	dist := make([]int, len(g))
	for v := range dist {
		dist[v] = 1000
	}
	dist[s] = 0
	queue := []int{s}
	for len(queue) > 0 {
		u := queue[0]
		queue = queue[1:]
		for v := range g {
			if g[u][v] && dist[v] == 1000 {
				dist[v] = dist[u] + 1
				queue = append(queue, v)
			}
		}
	}
	return dist
}

// path gives a shortest path from s to u with at most i edges, or nil.
func (g Graph) path(s, u, i int) []int {
	dist := g.distances(s)
	if dist[u] > i {
		return nil
	}
	p := []int{u}
	for u != s {
		for w := range g {
			if g[w][u] && dist[w] == dist[u]-1 {
				u = w
				break
			}
		}
		p = append([]int{u}, p...)
	}
	return p
}

// layers is the graph of Section 3.5 with the vertices 1 to 6, here 0 to 5.
var layers = NewGraph(6, [2]int{0, 1}, [2]int{0, 2}, [2]int{1, 3}, [2]int{2, 3}, [2]int{3, 4}, [2]int{4, 1},
	[2]int{5, 4})

func TestCount(t *testing.T) {
	r, want := 1, []int{3, 4, 5, 5}
	right := func(u, i int) []int { return layers.path(0, u, i) }
	for i, w := range want {
		next, ok := layers.Next(0, i, r, right)
		if !ok || next != w {
			t.Fatal(i, next, ok)
		}
		r = next
	}
	// Wrong guesses: the method gives the right number or gives up, and both cases occur.
	rng := rand.New(rand.NewSource(2))
	good, up := 0, 0
	for range 2000 {
		h := random(rng, 5)
		dist := h.distances(0)
		number := func(i int) (c int) {
			for _, d := range dist {
				if d <= i {
					c++
				}
			}
			return
		}
		guess := func(u, i int) []int {
			switch rng.Intn(40) {
			case 0:
				return nil
			case 1:
				return []int{0, u}
			}
			return h.path(0, u, i)
		}
		for i := range 4 {
			next, ok := h.Next(0, i, number(i), guess)
			if !ok {
				up++
			} else if good++; next != number(i+1) {
				t.Fatal("a wrong number")
			}
		}
	}
	if good < 100 || up < 100 {
		t.Fatal(good, up)
	}
}

func full(rng *rand.Rand, h int) *Tree {
	if h == 0 {
		return &Tree{Bit: rng.Intn(2)}
	}
	t := &Tree{Left: full(rng, h-1), Right: full(rng, h-1)}
	for x := range 2 {
		for y := range 2 {
			t.Table[x][y] = rng.Intn(2)
		}
	}
	return t
}

// TestRegisters checks the numbers of calls 1, 17, 273, 4369, 69905 and the content of the registers.
func TestRegisters(t *testing.T) {
	rng := rand.New(rand.NewSource(3))
	for h, calls := range []int{1, 17, 273, 4369, 69905} {
		if calls != (1<<(4*h+4)-1)/15 {
			t.Fatal("the formula for the number of calls is wrong")
		}
		for range 20 {
			tree := full(rng, h)
			start := [3]int{rng.Intn(5), rng.Intn(5), rng.Intn(5)}
			m := Registers{P: 5, R: start}
			m.Add(tree, 1, 0, 1, 2)
			if m.Calls != calls || m.R[0] != start[0] || m.R[1] != start[1] ||
				m.R[2] != (start[2]+tree.Value())%5 {
				t.Fatal(h, m, start)
			}
		}
	}
	// For p = 3 the degree 2 is not less than p-1, and the method is wrong for some tree.
	wrong := false
	for range 100 {
		tree := full(rng, 1)
		m := Registers{P: 3, R: [3]int{1, 1, 0}}
		m.Add(tree, 1, 0, 1, 2)
		wrong = wrong || m.R[2] != tree.Value()
	}
	if !wrong {
		t.Fatal("p = 3 works")
	}
}

// TestPrimes checks the example after the lemma on primes, and the lemma for many m.
func TestPrimes(t *testing.T) {
	if Primes(2000) != 303 {
		t.Fatal(Primes(2000))
	}
	if b := 1000 / math.Log2(2000); b < 91.1 || b > 91.3 {
		t.Fatal(b)
	}
	for m := 1; m <= 1500; m++ {
		if float64(Primes(2*m)) < float64(m)/math.Log2(float64(2*m)) {
			t.Fatal(m)
		}
	}
}

// TestSquareRoot checks the numbers of Section 3.9 for T = 10^12.
func TestSquareRoot(t *testing.T) {
	T := 1e12
	b := math.Sqrt(T * math.Log2(T))
	if math.Abs(b/6.3e6-1) > 0.005 || math.Abs(T/b/1.6e5-1) > 0.02 {
		t.Fatal(b, T/b)
	}
}
