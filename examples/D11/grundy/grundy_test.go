package grundy

import (
	"math/rand"
	"testing"
)

// TestNimHeap checks that a single heap of Nim with n stones has the Grundy value n.
func TestNimHeap(t *testing.T) {
	g := Values(50, func(x int) [][]int {
		var opts [][]int
		for y := 0; y < x; y++ {
			opts = append(opts, []int{y})
		}
		return opts
	})
	for n, v := range g {
		if v != n {
			t.Fatalf("heap %d has value %d", n, v)
		}
	}
}

// wins decides Nim by a search of the game tree: true when the player to move wins.
func wins(h [3]int, memo map[[3]int]bool) bool {
	if w, ok := memo[h]; ok {
		return w
	}
	w := false
	for i := 0; i < 3 && !w; i++ {
		for k := 0; k < h[i] && !w; k++ {
			g := h
			g[i] = k
			w = !wins(g, memo)
		}
	}
	memo[h] = w
	return w
}

// TestBouton checks Bouton's theorem on three heaps of at most 12 stones, and checks that NimMove leaves a
// position with nim-sum 0.
func TestBouton(t *testing.T) {
	memo := map[[3]int]bool{}
	for a := 0; a <= 12; a++ {
		for b := 0; b <= 12; b++ {
			for c := 0; c <= 12; c++ {
				h := [3]int{a, b, c}
				if wins(h, memo) != (NimSum(h[:]) != 0) {
					t.Fatalf("%v: search and nim-sum disagree", h)
				}
				i, size, ok := NimMove(h[:])
				if ok != (NimSum(h[:]) != 0) {
					t.Fatalf("%v: NimMove reports %v", h, ok)
				}
				if ok {
					if size >= h[i] {
						t.Fatalf("%v: the move does not take stones", h)
					}
					h[i] = size
					if NimSum(h[:]) != 0 {
						t.Fatalf("%v: the move leaves nim-sum %d", h, NimSum(h[:]))
					}
				}
			}
		}
	}
}

// TestSubtraction checks the values of the subtraction game with the set {1, 3, 4}: they repeat 0, 1, 0, 1, 2, 3, 2
// with period 7.
func TestSubtraction(t *testing.T) {
	g := Values(200, Subtraction([]int{1, 3, 4}))
	cycle := []int{0, 1, 0, 1, 2, 3, 2}
	for n, v := range g {
		if v != cycle[n%7] {
			t.Fatalf("position %d has value %d", n, v)
		}
	}
}

// TestPrimeGame checks the first P-positions of the game of Putnam 2006, A2, where a move takes p - 1 stones for
// a prime p.
func TestPrimeGame(t *testing.T) {
	var s []int
	for p := 2; p < 300; p++ {
		prime := true
		for d := 2; d*d <= p; d++ {
			if p%d == 0 {
				prime = false
			}
		}
		if prime {
			s = append(s, p-1)
		}
	}
	g := Values(230, Subtraction(s))
	var ps []int
	for n, v := range g {
		if v == 0 {
			ps = append(ps, n)
		}
	}
	want := []int{0, 3, 8, 11, 32, 35, 56, 59, 64, 67, 118, 121, 208, 211, 216, 219}
	if len(ps) != len(want) {
		t.Fatalf("P-positions %v", ps)
	}
	for i := range want {
		if ps[i] != want[i] {
			t.Fatalf("P-positions %v", ps)
		}
	}
}

// TestKayles checks the first values of Kayles, the period 12 from row 71 to row 2000, and that row 70 is the last
// exception.
func TestKayles(t *testing.T) {
	g := Values(2013, Kayles)
	first := []int{0, 1, 2, 3, 1, 4, 3, 2, 1, 4, 2, 6, 4, 1, 2, 7, 1, 4, 3, 2, 1, 4, 6, 7}
	for n, v := range first {
		if g[n] != v {
			t.Fatalf("row %d has value %d", n, g[n])
		}
	}
	for n := 71; n+12 < len(g); n++ {
		if g[n] != g[n+12] {
			t.Fatalf("rows %d and %d differ", n, n+12)
		}
	}
	if g[70] == g[82] {
		t.Fatalf("row 70 is not an exception")
	}
}

// TestSum checks the Sprague-Grundy theorem on random games: the player to move wins a sum of two games exactly
// when the Grundy values of the two parts differ.
func TestSum(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	for trial := 0; trial < 200; trial++ {
		n := 1 + r.Intn(12)
		moves := make([][]int, n)
		for x := 1; x < n; x++ {
			for y := 0; y < x; y++ {
				if r.Intn(3) == 0 {
					moves[x] = append(moves[x], y)
				}
			}
		}
		g := Values(n, func(x int) [][]int {
			var opts [][]int
			for _, y := range moves[x] {
				opts = append(opts, []int{y})
			}
			return opts
		})
		memo := map[[2]int]bool{}
		var win func(a, b int) bool
		win = func(a, b int) bool {
			if w, ok := memo[[2]int{a, b}]; ok {
				return w
			}
			w := false
			for _, y := range moves[a] {
				w = w || !win(y, b)
			}
			for _, y := range moves[b] {
				w = w || !win(a, y)
			}
			memo[[2]int{a, b}] = w
			return w
		}
		for a := 0; a < n; a++ {
			for b := 0; b < n; b++ {
				if win(a, b) != (g[a] != g[b]) {
					t.Fatalf("trial %d: positions %d and %d", trial, a, b)
				}
			}
		}
	}
}

// TestWythoff checks that the P-positions of Wythoff's game with both heaps below 200 are the pairs
// (floor(k phi), floor(k phi) + k) and their mirror images.
func TestWythoff(t *testing.T) {
	const m = 200
	var p [m][m]bool // p[a][b]: the position (a, b) is a P-position
	for a := 0; a < m; a++ {
		for b := 0; b < m; b++ {
			win := false
			for i := 0; i < a && !win; i++ {
				win = p[i][b]
			}
			for j := 0; j < b && !win; j++ {
				win = p[a][j]
			}
			for d := 1; d <= a && d <= b && !win; d++ {
				win = p[a-d][b-d]
			}
			p[a][b] = !win
		}
	}
	want := map[[2]int]bool{}
	for k := 0; k < m; k++ {
		// floor(k phi) = floor((k + sqrt(5 k^2)) / 2), with an integer square root
		r := 0
		for (r+1)*(r+1) <= 5*k*k {
			r++
		}
		a := (k + r) / 2
		want[[2]int{a, a + k}] = true
		want[[2]int{a + k, a}] = true
	}
	for a := 0; a < m; a++ {
		for b := 0; b < m; b++ {
			if p[a][b] != want[[2]int{a, b}] {
				t.Fatalf("position (%d, %d)", a, b)
			}
		}
	}
}

// TestPegs checks the answer to Putnam 2020, B2 for n up to 12: the first player wins the game of k pegs in n
// holes exactly when n or k is odd. A position is the set of the occupied holes, as a bit mask.
func TestPegs(t *testing.T) {
	for n := 2; n <= 12; n++ {
		memo := map[int]bool{}
		var win func(s int) bool
		win = func(s int) bool {
			if w, ok := memo[s]; ok {
				return w
			}
			w := false
			for p := 0; p < n && !w; p++ {
				if s>>p&1 == 0 {
					continue
				}
				for q := p + 1; q < n && !w; q++ {
					if s>>q&1 == 0 {
						w = !win(s&^(1<<p) | 1<<q)
					}
				}
			}
			memo[s] = w
			return w
		}
		for k := 1; k < n; k++ {
			if win(1<<k-1) != (n%2 == 1 || k%2 == 1) {
				t.Fatalf("n = %d, k = %d", n, k)
			}
		}
	}
}
