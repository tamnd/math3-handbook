package secondmoment

import (
	"math"
	"math/rand/v2"
	"slices"
	"testing"
)

// bruteClique returns the clique number of g by trying every set of vertices; it is for small graphs only.
func bruteClique(g *Graph) int {
	best := 0
	for mask := 1; mask < 1<<g.N; mask++ {
		var vs []int
		for v := 0; v < g.N; v++ {
			if mask>>v&1 == 1 {
				vs = append(vs, v)
			}
		}
		if len(vs) <= best {
			continue
		}
		ok := true
		for i := 0; i < len(vs) && ok; i++ {
			for j := i + 1; j < len(vs); j++ {
				if !g.HasEdge(vs[i], vs[j]) {
					ok = false
					break
				}
			}
		}
		if ok {
			best = len(vs)
		}
	}
	return best
}

// bruteK4 counts the copies of K_4 in g by trying every 4-set.
func bruteK4(g *Graph) int {
	c := 0
	for a := 0; a < g.N; a++ {
		for b := a + 1; b < g.N; b++ {
			for d := b + 1; d < g.N; d++ {
				for e := d + 1; e < g.N; e++ {
					if g.HasEdge(a, b) && g.HasEdge(a, d) && g.HasEdge(a, e) && g.HasEdge(b, d) && g.HasEdge(b, e) &&
						g.HasEdge(d, e) {
						c++
					}
				}
			}
		}
	}
	return c
}

func TestCountK4(t *testing.T) {
	full := NewGraph(9)
	for u := 0; u < 9; u++ {
		for v := u + 1; v < 9; v++ {
			full.AddEdge(u, v)
		}
	}
	if c := CountK4(full); c != 126 {
		t.Fatalf("K_9 has C(9, 4) = 126 copies of K_4, the program counts %d", c)
	}
	rng := rand.New(rand.NewPCG(3, 3))
	for i := 0; i < 20; i++ {
		g := Random(14+i, 0.5, rng)
		if a, b := CountK4(g), bruteK4(g); a != b {
			t.Fatalf("graph %d: CountK4 gives %d, the count of all 4-sets gives %d", i, a, b)
		}
	}
	// Above 64 vertices the sets of bits have two words. The mean number of copies of K_4 in G(100, 0.3) is
	// C(100, 4) 0.3^6 = 2858.57; the mean of 200 samples is within 5% of it.
	sum := 0
	for i := 0; i < 200; i++ {
		sum += CountK4(Random(100, 0.3, rng))
	}
	want := float64(3921225) * math.Pow(0.3, 6)
	if got := float64(sum) / 200; math.Abs(got-want) > 0.05*want {
		t.Fatalf("mean count %.1f, expected near %.1f", got, want)
	}
}

func TestPaleyClique(t *testing.T) {
	if w := CliqueNumber(Paley(13)); w != 3 {
		t.Fatalf("the Paley graph on 13 vertices has clique number 3, the program gives %d", w)
	}
	if w := CliqueNumber(Paley(17)); w != 3 {
		t.Fatalf("the Paley graph on 17 vertices has clique number 3, the program gives %d", w)
	}
}

func TestCliqueNumber(t *testing.T) {
	rng := rand.New(rand.NewPCG(5, 5))
	for i := 0; i < 30; i++ {
		g := Random(8+i%10, 0.2+0.6*rng.Float64(), rng)
		if a, b := CliqueNumber(g), bruteClique(g); a != b {
			t.Fatalf("graph %d: branch and bound gives %d, the search of all sets gives %d", i, a, b)
		}
	}
	// A clique planted on the vertices 30 to 44 of G(120, 1/2). The mean number of cliques of 16 vertices is
	// below 0.004, and almost all of it comes from an outside vertex joined to all 15 planted vertices
	// (105 * 2^-15 < 0.0033). The seed is fixed, so the test is deterministic, and for this seed the clique
	// number is 15.
	g := Random(120, 0.5, rng)
	for u := 30; u < 45; u++ {
		for v := u + 1; v < 45; v++ {
			g.AddEdge(u, v)
		}
	}
	if w := CliqueNumber(g); w != 15 {
		t.Fatalf("planted clique of 15 vertices, the program gives %d", w)
	}
}

func TestMinLargest(t *testing.T) {
	want := []int{1, 2, 4, 7, 13, 24, 44}
	for k := 1; k <= 7; k++ {
		n, set := MinLargest(k)
		if n != want[k-1] {
			t.Fatalf("k = %d: least largest element %d, expected %d", k, n, want[k-1])
		}
		if len(set) != k || slices.Max(set) != n || !DistinctSums(set) {
			t.Fatalf("k = %d: the set %v does not have k elements with distinct sums and largest element %d",
				k, set, n)
		}
	}
	if DistinctSums([]int{1, 2, 3}) || !DistinctSums([]int{3, 5, 6, 7}) {
		t.Fatal("DistinctSums is wrong on {1, 2, 3} or {3, 5, 6, 7}")
	}
}

func TestPrimeFactors(t *testing.T) {
	big, small := PrimeFactors(1000)
	cases := map[int][2]int{1: {0, 0}, 2: {1, 1}, 12: {3, 2}, 720: {7, 3}, 997: {1, 1}, 1000: {6, 2}}
	for n, w := range cases {
		if big[n] != w[0] || small[n] != w[1] {
			t.Fatalf("n = %d: counts %d and %d, expected %d and %d", n, big[n], small[n], w[0], w[1])
		}
	}
	const N = 1000000
	big, small = PrimeFactors(N)
	sb, ss := 0, 0
	for n := 1; n <= N; n++ {
		sb += big[n]
		ss += small[n]
	}
	// The mean of Omega(n) is ln ln N plus a constant near 1.03, up to O(1/ln N).
	mean := float64(sb) / N
	if want := math.Log(math.Log(N)) + 1.03; math.Abs(mean-want) > 0.1 {
		t.Fatalf("mean of Omega(n) for n <= 10^6 is %.4f, expected within 0.1 of %.4f", mean, want)
	}
	if ms := float64(ss) / N; ms >= mean || ms < math.Log(math.Log(N)) {
		t.Fatalf("mean number of distinct prime factors %.4f is not between ln ln N and %.4f", ms, mean)
	}
}
