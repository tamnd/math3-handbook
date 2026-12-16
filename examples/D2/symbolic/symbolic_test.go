package symbolic

import (
	"math/big"
	"slices"
	"sort"
	"strings"
	"testing"
)

func ints(a []*big.Int) []int64 {
	out := make([]int64, len(a))
	for i, x := range a {
		out[i] = x.Int64()
	}
	return out
}

func check(t *testing.T, name string, got []*big.Int, want []int64) {
	t.Helper()
	g := ints(got)[:len(want)]
	if !slices.Equal(g, want) {
		t.Errorf("%s = %v, want %v", name, g, want)
	}
}

func TestSeqCompositions(t *testing.T) {
	c := Seq(Positive(20))
	for n := 1; n < 20; n++ {
		if c[n].Int64() != 1<<(n-1) {
			t.Fatalf("compositions of %d: %v", n, c[n])
		}
	}
	// parts 1 and 2: Fibonacci
	b := make([]*big.Int, 12)
	for i := range b {
		b[i] = new(big.Int)
	}
	b[1].SetInt64(1)
	b[2].SetInt64(1)
	check(t, "parts 1 and 2", Seq(b), []int64{1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144})
}

func TestPartitions(t *testing.T) {
	check(t, "p(n)", MSet(Positive(16)), []int64{1, 1, 2, 3, 5, 7, 11, 15, 22, 30, 42, 56, 77, 101, 135, 176})
	check(t, "q(n)", PSet(Positive(16)), []int64{1, 1, 1, 2, 2, 3, 4, 5, 6, 8, 10, 12, 15, 18, 22, 27})
}

// necklaces counts the binary words of length n up to rotation by search.
func necklaces(n int) int64 {
	seen := map[int]bool{}
	var count int64
	for w := 0; w < 1<<n; w++ {
		if seen[w] {
			continue
		}
		count++
		v := w
		for range n {
			seen[v] = true
			v = (v>>1 | (v&1)<<(n-1))
		}
	}
	return count
}

func TestCycNecklaces(t *testing.T) {
	b := make([]*big.Int, 16)
	for i := range b {
		b[i] = new(big.Int)
	}
	b[1].SetInt64(2)
	c := Cyc(b)
	for n := 1; n < 16; n++ {
		if c[n].Int64() != necklaces(n) {
			t.Errorf("necklaces of length %d: %v, want %d", n, c[n], necklaces(n))
		}
	}
	check(t, "necklaces", c, []int64{0, 2, 3, 4, 6, 8, 14, 20, 36, 60, 108})
}

// paths counts the paths of n steps from height 0 to height 0 that stay at
// height >= 0, with the steps in steps (as height changes, each of length
// len) by search; a step of length 2 uses two units of n.
func paths(n int, steps [][2]int) int64 {
	var rec func(left, h int) int64
	rec = func(left, h int) int64 {
		if left == 0 {
			if h == 0 {
				return 1
			}
			return 0
		}
		var s int64
		for _, st := range steps {
			if st[1] <= left && h+st[0] >= 0 {
				s += rec(left-st[1], h+st[0])
			}
		}
		return s
	}
	return rec(n, 0)
}

func TestMotzkinSchroeder(t *testing.T) {
	m := Motzkin(16)
	check(t, "Motzkin", m, []int64{1, 1, 2, 4, 9, 21, 51, 127, 323, 835, 2188, 5798})
	for n := range 13 {
		if want := paths(n, [][2]int{{1, 1}, {-1, 1}, {0, 1}}); m[n].Int64() != want {
			t.Errorf("Motzkin paths of length %d: %v, want %d", n, m[n], want)
		}
	}
	r := Schroeder(12)
	check(t, "Schröder", r, []int64{1, 2, 6, 22, 90, 394, 1806, 8558, 41586, 206098})
	for n := range 9 {
		// U and D of length 1, the flat step F of length 2; size n is length 2n
		if want := paths(2*n, [][2]int{{1, 1}, {-1, 1}, {0, 2}}); r[n].Int64() != want {
			t.Errorf("Schröder paths of size %d: %v, want %d", n, r[n], want)
		}
	}
	little := []int64{1, 1, 3, 11, 45, 197, 903, 4279, 20793, 103049}
	for n := 1; n < len(little); n++ {
		if r[n].Int64() != 2*little[n] {
			t.Errorf("r_%d = %v is not twice %d", n, r[n], little[n])
		}
	}
}

// dyckPeaks returns the numbers of Dyck paths of semilength n by peaks.
func dyckPeaks(n int) []int64 {
	out := make([]int64, n+1)
	var rec func(u, d int, last byte, peaks int)
	rec = func(u, d int, last byte, peaks int) {
		if u == n && d == n {
			out[peaks]++
			return
		}
		if u < n {
			rec(u+1, d, 'U', peaks)
		}
		if d < u {
			p := peaks
			if last == 'U' {
				p++
			}
			rec(u, d+1, 'D', p)
		}
	}
	rec(0, 0, 0, 0)
	return out
}

func TestNarayana(t *testing.T) {
	for n := 1; n <= 10; n++ {
		want := dyckPeaks(n)
		for k := 1; k <= n; k++ {
			if Narayana(n, k).Int64() != want[k] {
				t.Errorf("N(%d, %d) = %v, want %d", n, k, Narayana(n, k), want[k])
			}
		}
	}
}

// canonRooted lists the canonical strings of the rooted trees with n
// vertices: a tree is "(" followed by the sorted strings of its subtrees and
// ")".
func canonRooted(n int, memo map[int][]string) []string {
	if v, ok := memo[n]; ok {
		return v
	}
	set := map[string]bool{}
	// a forest of n-1 vertices as a multiset of trees, built in sorted order
	var rec func(left int, minTree string, kids []string)
	rec = func(left int, minTree string, kids []string) {
		if left == 0 {
			set["("+strings.Join(kids, "")+")"] = true
			return
		}
		for size := 1; size <= left; size++ {
			for _, s := range canonRooted(size, memo) {
				if s >= minTree {
					rec(left-size, s, append(append([]string{}, kids...), s))
				}
			}
		}
	}
	rec(n-1, "", nil)
	out := make([]string, 0, len(set))
	for s := range set {
		out = append(out, s)
	}
	sort.Strings(out)
	memo[n] = out
	return out
}

// parse turns a canonical string into an adjacency list.
func parse(s string) [][]int {
	var adj [][]int
	var stack []int
	for _, ch := range s {
		if ch == '(' {
			v := len(adj)
			adj = append(adj, nil)
			if len(stack) > 0 {
				p := stack[len(stack)-1]
				adj[p] = append(adj[p], v)
				adj[v] = append(adj[v], p)
			}
			stack = append(stack, v)
		} else {
			stack = stack[:len(stack)-1]
		}
	}
	return adj
}

func encode(adj [][]int, v, parent int) string {
	var kids []string
	for _, w := range adj[v] {
		if w != parent {
			kids = append(kids, encode(adj, w, v))
		}
	}
	sort.Strings(kids)
	return "(" + strings.Join(kids, "") + ")"
}

func TestTrees(t *testing.T) {
	h := RootedTrees(31)
	check(t, "rooted trees", h, []int64{0, 1, 1, 2, 4, 9, 20, 48, 115, 286, 719, 1842, 4766})
	if h[30].String() != "354426847597" {
		t.Errorf("h_30 = %v", h[30])
	}
	f := FreeTrees(31)
	check(t, "free trees", f, []int64{1, 1, 1, 1, 2, 3, 6, 11, 23, 47, 106, 235, 551})
	if f[30].String() != "14830871802" {
		t.Errorf("f_30 = %v", f[30])
	}
	memo := map[int][]string{}
	for n := 1; n <= 11; n++ {
		rooted := canonRooted(n, memo)
		if int64(len(rooted)) != h[n].Int64() {
			t.Errorf("rooted trees with %d vertices: search %d, formula %v", n, len(rooted), h[n])
		}
		free := map[string]bool{}
		for _, s := range rooted {
			adj := parse(s)
			best := ""
			for v := range adj {
				if e := encode(adj, v, -1); best == "" || e < best {
					best = e
				}
			}
			free[best] = true
		}
		if int64(len(free)) != f[n].Int64() {
			t.Errorf("free trees with %d vertices: search %d, Otter %v", n, len(free), f[n])
		}
	}
}
