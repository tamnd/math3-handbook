package pruefer

import (
	"fmt"
	"sort"
	"testing"
)

func isTree(n int, edges [][2]int) bool {
	if len(edges) != n-1 {
		return false
	}
	parent := make([]int, n)
	for v := range parent {
		parent[v] = v
	}
	var find func(int) int
	find = func(x int) int {
		if parent[x] != x {
			parent[x] = find(parent[x])
		}
		return parent[x]
	}
	for _, e := range edges {
		a, b := find(e[0]), find(e[1])
		if a == b {
			return false
		}
		parent[a] = b
	}
	return true
}

func key(edges [][2]int) string {
	s := make([]string, len(edges))
	for i, e := range edges {
		if e[0] > e[1] {
			e[0], e[1] = e[1], e[0]
		}
		s[i] = fmt.Sprint(e)
	}
	sort.Strings(s)
	return fmt.Sprint(s)
}

// TestBijection decodes every code for n <= 7, checks that the result is a tree with that code, and that the trees
// are different, so there are n^(n-2) labelled trees.
func TestBijection(t *testing.T) {
	for n := 2; n <= 7; n++ {
		seen := map[string]bool{}
		c := make([]int, n-2)
		for {
			edges := Decode(c)
			if !isTree(n, edges) {
				t.Fatalf("code %v gives %v", c, edges)
			}
			if got := Encode(n, edges); fmt.Sprint(got) != fmt.Sprint(c) {
				t.Fatalf("code %v, tree %v, code again %v", c, edges, got)
			}
			seen[key(edges)] = true
			i := 0
			for i < len(c) && c[i] == n-1 {
				c[i] = 0
				i++
			}
			if i == len(c) {
				break
			}
			c[i]++
		}
		want := 1
		for i := 0; i < n-2; i++ {
			want *= n
		}
		if len(seen) != want {
			t.Fatalf("n=%d: %d trees, want %d", n, len(seen), want)
		}
	}
}

// TestCountTrees counts the trees among all sets of n-1 edges of K_n for n <= 6.
func TestCountTrees(t *testing.T) {
	for n := 2; n <= 6; n++ {
		var all [][2]int
		for u := 0; u < n; u++ {
			for v := u + 1; v < n; v++ {
				all = append(all, [2]int{u, v})
			}
		}
		count := 0
		for mask := 0; mask < 1<<len(all); mask++ {
			var s [][2]int
			for i := range all {
				if mask>>i&1 == 1 {
					s = append(s, all[i])
				}
			}
			if isTree(n, s) {
				count++
				if key(Decode(Encode(n, s))) != key(s) {
					t.Fatalf("tree %v", s)
				}
			}
		}
		want := 1
		for i := 0; i < n-2; i++ {
			want *= n
		}
		if count != want {
			t.Fatalf("n=%d: %d, want %d", n, count, want)
		}
	}
}

func TestExample(t *testing.T) {
	// the tree of fig:pruefer, with the labels 1, ..., 8 moved down to 0, ..., 7
	edges := [][2]int{{0, 5}, {1, 3}, {2, 5}, {3, 5}, {3, 7}, {4, 7}, {6, 7}}
	c := Encode(8, edges)
	if fmt.Sprint(c) != "[5 3 5 7 3 7]" || key(Decode(c)) != key(edges) {
		t.Fatalf("code %v", c)
	}
}
