// Package covers computes with the covering spaces of a bouquet of circles
// (G5 Chapter 4). HallCounts gives the numbers of subgroups of index n in the
// free group of rank 2 by Hall's recursion (alg:covr-hall). TransitivePairs
// and CoverClasses count the transitive pairs of permutations of n points,
// and their classes under conjugation, which are the connected n-sheeted
// covering spaces of the figure eight (alg:covr-transitive). Fold builds the
// folded graph of Stallings of a finitely generated subgroup of a free group
// (alg:covr-fold), and the graph decides whether a word lies in the subgroup
// and whether the index is finite (prop:covr-folding).
//
// A word is a string: a lower case letter is a generator, and the upper case
// letter is its inverse, so "abaB" is a b a b^-1.
package covers

import (
	"fmt"
	"math/big"
)

// HallCounts returns s_1, ..., s_N, the numbers of subgroups of index 1 to N
// in the free group of rank 2, by eq:covr-hall:
// s_n = n * n! - sum over j < n of (n - j)! * s_j.
func HallCounts(N int) []*big.Int {
	fact := make([]*big.Int, N+1)
	fact[0] = big.NewInt(1)
	for n := 1; n <= N; n++ {
		fact[n] = new(big.Int).Mul(fact[n-1], big.NewInt(int64(n)))
	}
	s := make([]*big.Int, N+1)
	for n := 1; n <= N; n++ {
		v := new(big.Int).Mul(big.NewInt(int64(n)), fact[n])
		for j := 1; j < n; j++ {
			v.Sub(v, new(big.Int).Mul(fact[n-j], s[j]))
		}
		s[n] = v
	}
	return s[1:]
}

// perms returns all permutations of {0, ..., n-1}, in lexicographic order.
func perms(n int) [][]int {
	var out [][]int
	p := make([]int, n)
	used := make([]bool, n)
	var rec func(i int)
	rec = func(i int) {
		if i == n {
			out = append(out, append([]int(nil), p...))
			return
		}
		for v := 0; v < n; v++ {
			if !used[v] {
				used[v] = true
				p[i] = v
				rec(i + 1)
				used[v] = false
			}
		}
	}
	rec(0)
	return out
}

// transitive reports whether the orbit of the point 0 under s and t holds
// all n points.
func transitive(s, t []int) bool {
	n := len(s)
	seen := make([]bool, n)
	seen[0] = true
	stack := []int{0}
	count := 1
	for len(stack) > 0 {
		x := stack[len(stack)-1]
		stack = stack[:len(stack)-1]
		for _, y := range []int{s[x], t[x]} {
			if !seen[y] {
				seen[y] = true
				count++
				stack = append(stack, y)
			}
		}
	}
	return count == n
}

// TransitivePairs returns t_n, the number of pairs of permutations of n
// points that generate a transitive group (step 1 of alg:covr-transitive).
func TransitivePairs(n int) int {
	ps := perms(n)
	count := 0
	for _, s := range ps {
		for _, t := range ps {
			if transitive(s, t) {
				count++
			}
		}
	}
	return count
}

// conj returns the permutation r^-1 s r, which sends r(x) to r(s(x)).
func conj(s, r []int) []int {
	out := make([]int, len(s))
	for x := range s {
		out[r[x]] = r[s[x]]
	}
	return out
}

// less compares two pairs of permutations in lexicographic order.
func less(s1, t1, s2, t2 []int) bool {
	for i := range s1 {
		if s1[i] != s2[i] {
			return s1[i] < s2[i]
		}
	}
	for i := range t1 {
		if t1[i] != t2[i] {
			return t1[i] < t2[i]
		}
	}
	return false
}

// CoverClasses returns c_n, the number of transitive pairs of permutations
// of n points up to conjugation, which is the number of connected n-sheeted
// covering spaces of the figure eight up to isomorphism (cor:covr-permutations).
// It keeps a pair when no conjugate of it is less (step 2 of
// alg:covr-transitive).
func CoverClasses(n int) int {
	ps := perms(n)
	count := 0
	for _, s := range ps {
		for _, t := range ps {
			if !transitive(s, t) {
				continue
			}
			least := true
			for _, r := range ps {
				if less(conj(s, r), conj(t, r), s, t) {
					least = false
					break
				}
			}
			if least {
				count++
			}
		}
	}
	return count
}

// edge is an arrow of a labelled graph, from From to To, with a lower case
// letter as its label.
type edge struct {
	From, To int
	Label    byte
}

// Graph is a folded labelled graph with the base vertex 0. Out[x][v] is the
// end of the arrow labelled x that starts at v, and In[x][v] is the start of
// the arrow labelled x that ends at v.
type Graph struct {
	K     int // the rank of the free group, with the letters a, b, ...
	V     int // the number of vertices
	E     int // the number of arrows
	Folds int // the number of folds that alg:covr-fold made
	Out   map[byte]map[int]int
	In    map[byte]map[int]int
}

// lower returns the generator of a letter and whether the letter is an
// inverse.
func lower(r byte) (byte, bool) {
	if r >= 'A' && r <= 'Z' {
		return r - 'A' + 'a', true
	}
	return r, false
}

// Fold runs alg:covr-fold on the words, in the free group with the k
// letters a, b, ...: it builds the petal graph and glues arrows with the
// same label and the same start or the same end until none are left.
func Fold(k int, words ...string) (*Graph, error) {
	var edges []edge
	nv := 1
	for _, w := range words {
		for i := 0; i < len(w); i++ {
			x, _ := lower(w[i])
			if x < 'a' || int(x-'a') >= k {
				return nil, fmt.Errorf("covers: %q is not a letter of F_%d", w[i], k)
			}
		}
		if len(w) == 0 {
			continue
		}
		prev := 0
		for i := 0; i < len(w); i++ {
			next := 0
			if i < len(w)-1 {
				next = nv
				nv++
			}
			x, inv := lower(w[i])
			if inv {
				edges = append(edges, edge{next, prev, x})
			} else {
				edges = append(edges, edge{prev, next, x})
			}
			prev = next
		}
	}
	parent := make([]int, nv)
	for i := range parent {
		parent[i] = i
	}
	var find func(int) int
	find = func(v int) int {
		for parent[v] != v {
			parent[v] = parent[parent[v]]
			v = parent[v]
		}
		return v
	}
	folds := 0
	for changed := true; changed; {
		changed = false
	scan:
		for i := 0; i < len(edges); i++ {
			for j := i + 1; j < len(edges); j++ {
				a, b := edges[i], edges[j]
				if a.Label != b.Label {
					continue
				}
				af, at, bf, bt := find(a.From), find(a.To), find(b.From), find(b.To)
				switch {
				case af == bf:
					parent[bt] = at
				case at == bt:
					parent[bf] = af
				default:
					continue
				}
				edges = append(edges[:j], edges[j+1:]...)
				folds++
				changed = true
				break scan
			}
		}
	}
	// Number the vertices, with the base vertex first.
	num := map[int]int{find(0): 0}
	for v := 0; v < nv; v++ {
		r := find(v)
		if _, ok := num[r]; !ok {
			num[r] = len(num)
		}
	}
	g := &Graph{K: k, V: len(num), E: len(edges), Folds: folds,
		Out: map[byte]map[int]int{}, In: map[byte]map[int]int{}}
	for i := 0; i < k; i++ {
		x := byte('a' + i)
		g.Out[x] = map[int]int{}
		g.In[x] = map[int]int{}
	}
	for _, e := range edges {
		u, v := num[find(e.From)], num[find(e.To)]
		g.Out[e.Label][u] = v
		g.In[e.Label][v] = u
	}
	return g, nil
}

// reduce cancels the adjacent pairs x x^-1 and x^-1 x of a word.
func reduce(w string) string {
	var st []byte
	for i := 0; i < len(w); i++ {
		c := w[i]
		if n := len(st); n > 0 && st[n-1] != c && (st[n-1]^c) == 0x20 {
			st = st[:n-1]
		} else {
			st = append(st, c)
		}
	}
	return string(st)
}

// Contains reports whether the word lies in the subgroup, by part 1 of
// prop:covr-folding: its reduced form must read a closed walk from the base
// vertex.
func (g *Graph) Contains(w string) bool {
	v := 0
	r := reduce(w)
	for i := 0; i < len(r); i++ {
		x, inv := lower(r[i])
		m := g.Out[x]
		if inv {
			m = g.In[x]
		}
		next, ok := m[v]
		if !ok {
			return false
		}
		v = next
	}
	return v == 0
}

// Index returns the index of the subgroup and true when it is finite, by
// part 2 of prop:covr-folding, and 0 and false when it is infinite.
func (g *Graph) Index() (int, bool) {
	for x, m := range g.Out {
		if len(m) != g.V || len(g.In[x]) != g.V {
			return 0, false
		}
	}
	return g.V, true
}

// Rank returns E - V + 1, the rank of the free group pi_1 of the folded
// graph, which is the rank of the subgroup (cor:svk-graph-rank).
func (g *Graph) Rank() int { return g.E - g.V + 1 }
