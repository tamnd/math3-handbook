package np

import (
	"math/rand"
	"testing"
)

// allGraphs calls f on every graph with n vertices.
func allGraphs(n int, f func(Graph)) {
	var pairs [][2]int
	for u := 0; u < n; u++ {
		for v := u + 1; v < n; v++ {
			pairs = append(pairs, [2]int{u, v})
		}
	}
	for mask := 0; mask < 1<<len(pairs); mask++ {
		var e [][2]int
		for i, p := range pairs {
			if mask>>i&1 == 1 {
				e = append(e, p)
			}
		}
		f(NewGraph(n, e))
	}
}

func TestReductions(t *testing.T) {
	for n := 0; n <= 6; n++ {
		allGraphs(n, func(g Graph) {
			for k := 0; k <= n; k++ {
				h, k2 := ReduceIndependentClique(g, k)
				if HasIndependentSet(g, k) != HasClique(h, k2) {
					t.Fatalf("independent set to clique fails on %v, k=%d", g, k)
				}
				// a vertex cover of size n-k is the complement of an independent set of size k
				if HasIndependentSet(g, k) != hasCover(g, n-k) {
					t.Fatalf("cover and independent set differ on %v", g)
				}
			}
			if n >= 2 && HasHamiltonianPath(g) != HasHamiltonianCycle(ReducePathCycle(g)) {
				t.Fatalf("path to cycle fails on %v", g)
			}
		})
	}
}

// hasCover reports by brute force whether some set of s vertices meets every edge.
func hasCover(g Graph, s int) bool {
	n := len(g)
	for mask := 0; mask < 1<<n; mask++ {
		size, ok := 0, true
		for v := 0; v < n; v++ {
			size += mask >> v & 1
		}
		for u := 0; u < n && ok; u++ {
			for v := u + 1; v < n; v++ {
				if g[u][v] && mask>>u&1 == 0 && mask>>v&1 == 0 {
					ok = false
					break
				}
			}
		}
		if ok && size <= s {
			return true
		}
	}
	return false
}

func TestVerifiers(t *testing.T) {
	g := NewGraph(5, [][2]int{{0, 1}, {1, 2}, {2, 3}, {3, 4}, {4, 0}, {0, 2}})
	if !VerifyClique(g, 3, []int{0, 1, 2}) || VerifyClique(g, 3, []int{0, 1, 3}) || VerifyClique(g, 3, []int{0, 0, 1}) {
		t.Fatal("clique verifier")
	}
	if !VerifyHamiltonian(g, []int{0, 1, 2, 3, 4}) || VerifyHamiltonian(g, []int{0, 2, 1, 3, 4}) || VerifyHamiltonian(g, []int{0, 1, 2, 3, 3}) {
		t.Fatal("Hamiltonian verifier")
	}
	a := []int{3, 34, 4, 12, 5, 2}
	if !VerifySubsetSum(a, 9, []int{2, 4}) || VerifySubsetSum(a, 9, []int{2, 2, 0}) || VerifySubsetSum(a, 9, []int{0, 1}) {
		t.Fatal("subset sum verifier")
	}
	// a changed certificate is rejected: random cliques of random graphs
	r := rand.New(rand.NewSource(1))
	for trial := 0; trial < 2000; trial++ {
		n := 2 + r.Intn(6)
		var e [][2]int
		for u := 0; u < n; u++ {
			for v := u + 1; v < n; v++ {
				if r.Intn(2) == 0 {
					e = append(e, [2]int{u, v})
				}
			}
		}
		g := NewGraph(n, e)
		c := r.Perm(n)[:1+r.Intn(n)]
		want := true
		for i := range c {
			for j := 0; j < i; j++ {
				want = want && g[c[i]][c[j]]
			}
		}
		if VerifyClique(g, len(c), c) != want {
			t.Fatalf("clique verifier wrong on %v %v", g, c)
		}
	}
}

func TestSearchClique(t *testing.T) {
	for n := 0; n <= 5; n++ {
		allGraphs(n, func(g Graph) {
			for k := 2; k <= n; k++ {
				calls := 0
				decide := func(h Graph, k int) bool { calls++; return HasClique(h, k) }
				c := SearchClique(g, k, decide)
				if HasClique(g, k) != (c != nil) || (c != nil && !VerifyClique(g, k, c)) {
					t.Fatalf("search fails on %v, k=%d: %v", g, k, c)
				}
				if calls > n+1 {
					t.Fatalf("%d calls for n=%d", calls, n)
				}
			}
		})
	}
}

func TestPalindromes(t *testing.T) {
	m := Palindromes()
	for n := 0; n <= 12; n++ {
		worst := 0
		for w := 0; w < 1<<n; w++ {
			b := make([]byte, n)
			for i := range b {
				b[i] = '0' + byte(w>>i&1)
			}
			s := string(b)
			want := true
			for i := 0; i < n/2; i++ {
				want = want && s[i] == s[n-1-i]
			}
			acc, halted, steps := m.Run(s, 1<<20)
			if !halted || acc != want {
				t.Fatalf("palindrome machine wrong on %q", s)
			}
			worst = max(worst, steps)
		}
		if worst > (n+1)*(n+2) {
			t.Fatalf("n=%d: %d steps", n, worst)
		}
	}
}

func TestAdder(t *testing.T) {
	m := Adder()
	for n := 1; n <= 7; n++ {
		for x := 0; x < 1<<n; x++ {
			for y := 0; y < 1<<n; y++ {
				in := make([]byte, n)
				for i := range in {
					in[i] = "abcd"[2*(x>>i&1)+(y>>i&1)]
				}
				out, steps := m.Tape(string(in), 1<<20)
				got := 0
				for i := len(out) - 1; i >= 0; i-- {
					got = 2*got + int(out[i]-'0')
				}
				if got != x+y || steps != n+1 {
					t.Fatalf("x=%d y=%d: tape %q, %d steps", x, y, out, steps)
				}
			}
		}
	}
}
