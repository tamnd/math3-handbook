package trees

import (
	"errors"
	"math"
	"testing"

	"github.com/tamnd/math3-handbook/examples/F13/veblen"
)

func star(n int) Tree {
	t := Tree{}
	for range n {
		t = append(t, Tree{})
	}
	return t
}

func path(n int) Tree {
	t := Tree{}
	for range n - 1 {
		t = Tree{t}
	}
	return t
}

func upTo(t *testing.T, n int) []Tree {
	t.Helper()
	var out []Tree
	for m := 1; m <= n; m++ {
		list, err := All(m)
		if err != nil {
			t.Fatal(err)
		}
		for _, x := range list {
			if Nodes(x) != m {
				t.Fatalf("a tree with %d nodes in the list for %d", Nodes(x), m)
			}
		}
		out = append(out, list...)
	}
	return out
}

func phi(a, b veblen.Code) veblen.Code { return veblen.Phi(a, b) }

// TestAll has the numbers of rooted trees with 1 to 10 nodes.
func TestAll(t *testing.T) {
	for i, want := range []int{1, 1, 2, 4, 9, 20, 48, 115, 286, 719} {
		list, err := All(i + 1)
		if err != nil || len(list) != want {
			t.Errorf("%d nodes: %d trees, %v, want %d", i+1, len(list), err, want)
		}
	}
	for _, n := range []int{-1, 0, MaxNodes + 1} {
		if _, err := All(n); !errors.Is(err, ErrNodes) {
			t.Errorf("All(%d) gives the error %v", n, err)
		}
	}
}

// definition tells if s embeds in t by the definition of Section 6.8: it tries all injective maps of the nodes and
// compares the last common nodes.
func definition(s, t Tree) bool {
	parents := func(x Tree) []int {
		var list numbered
		list.add(x)
		up := make([]int, len(list))
		up[len(list)-1] = -1
		for p, cs := range list {
			for _, c := range cs {
				up[c] = p
			}
		}
		return up
	}
	meet := func(up []int, x, y int) int {
		for x != y { // a node has a smaller number than its parent
			if x < y {
				x = up[x]
			} else {
				y = up[y]
			}
		}
		return x
	}
	a, b := parents(s), parents(t)
	f := make([]int, len(a))
	used := make([]bool, len(b))
	var try func(x int) bool
	try = func(x int) bool {
		if x == len(a) {
			for y := range a {
				for z := range y {
					if f[meet(a, y, z)] != meet(b, f[y], f[z]) {
						return false
					}
				}
			}
			return true
		}
		for y := range b {
			if !used[y] {
				used[y], f[x] = true, y
				if try(x + 1) {
					return true
				}
				used[y] = false
			}
		}
		return false
	}
	return try(0)
}

// TestDefinition compares the algorithm with the definition for all pairs of trees with at most 6 nodes.
func TestDefinition(t *testing.T) {
	list := upTo(t, 6)
	for _, s := range list {
		for _, u := range list {
			if got, want := Embeds(s, u), definition(s, u); got != want {
				t.Errorf("Embeds(%v, %v) = %v", s, u, got)
			}
		}
	}
}

// TestMonotone checks step 3 of the proof on all trees with at most 7 nodes.
func TestMonotone(t *testing.T) {
	list := upTo(t, 7)
	pairs := 0
	for _, s := range list {
		for _, u := range list {
			if Embeds(s, u) {
				pairs++
				if veblen.Compare(Ordinal(s), Ordinal(u)) > 0 {
					t.Errorf("%v embeds in %v, but %v > %v", s, u, Ordinal(s), Ordinal(u))
				}
			}
		}
	}
	if len(list) != 85 || pairs != 941 {
		t.Errorf("%d trees and %d embeddings", len(list), pairs)
	}
}

// TestOnto checks step 4 of the proof for all codes up to size 4.
func TestOnto(t *testing.T) {
	count := 0
	for n := 0; n <= 4; n++ {
		codes, err := veblen.Codes(n)
		if err != nil {
			t.Fatal(err)
		}
		for _, c := range codes {
			count++
			if got := Ordinal(FromCode(c)); veblen.Compare(got, c) != 0 {
				t.Errorf("the tree of %v has the ordinal %v", c, got)
			}
		}
	}
	if count != 46 {
		t.Errorf("%d codes", count)
	}
}

// TestSmall has the table of the eight trees with at most 4 nodes in Section 11.8.
func TestSmall(t *testing.T) {
	list := []Tree{path(1), path(2), path(3), star(2), path(4), {star(2)}, {path(2), path(1)}, star(3)}
	rows := []string{
		"11111111", // A
		"01111111", // B
		"00101110", // C
		"00010111", // D
		"00001000", // E
		"00000100", // F
		"00000010", // G
		"00000001", // H
	}
	for i, s := range list {
		for j, u := range list {
			if got := Embeds(s, u); got != (rows[i][j] == '1') {
				t.Errorf("tree %d in tree %d: %v", i, j, got)
			}
		}
		want := veblen.Zero
		if i == 7 {
			want = veblen.One
		}
		if veblen.Compare(Ordinal(s), want) != 0 {
			t.Errorf("tree %d has the ordinal %v", i, Ordinal(s))
		}
	}
	if len(upTo(t, 4)) != 8 {
		t.Error("not eight trees")
	}
}

// TestFirst finds the least number of nodes of a tree for some ordinals.
func TestFirst(t *testing.T) {
	two := veblen.Add(veblen.One, veblen.One)
	for _, x := range []struct {
		c     veblen.Code
		nodes int
	}{{veblen.Zero, 1}, {veblen.One, 4}, {veblen.Omega, 7}, {veblen.Epsilon0, 8}, {two, 9}} {
		if got := Nodes(FromCode(x.c)); got != x.nodes {
			t.Errorf("the tree of %v has %d nodes", x.c, got)
		}
		for _, u := range upTo(t, x.nodes-1) {
			if veblen.Compare(Ordinal(u), x.c) == 0 {
				t.Errorf("%v has the ordinal %v", u, x.c)
			}
		}
	}
}

// TestSpecial has the exercise on the map without the special case: there it is not monotone.
func TestSpecial(t *testing.T) {
	two := veblen.Add(veblen.One, veblen.One)
	big := phi(two, veblen.Zero)
	x, y := FromCode(big), FromCode(veblen.One)
	s, u := Tree{x, y}, Tree{x, y, {}}
	if Nodes(s) != 18 || Nodes(u) != 19 || !Embeds(s, u) {
		t.Fatalf("%d and %d nodes, %v", Nodes(s), Nodes(u), Embeds(s, u))
	}
	if veblen.Compare(phi(veblen.One, big), big) != 0 {
		t.Error("the case is not special")
	}
	if want := veblen.Add(big, veblen.One); veblen.Compare(Ordinal(s), want) != 0 || veblen.Compare(Ordinal(u), want) != 0 {
		t.Errorf("%v and %v", Ordinal(s), Ordinal(u))
	}
}

// TestCode has the code of Section 11.3 and its tree.
func TestCode(t *testing.T) {
	two := veblen.Add(veblen.One, veblen.One)
	c := veblen.Add(phi(veblen.One, veblen.Add(phi(two, veblen.Zero), veblen.One)), veblen.Omega)
	u := FromCode(c)
	if veblen.Compare(Ordinal(u), c) != 0 {
		t.Errorf("%v", Ordinal(u))
	}
	if Nodes(u) != 32 {
		t.Errorf("%v has a tree with %d nodes", c, Nodes(u))
	}
}

// TestLongestBad has the longest bad sequences for k = 0, 1, 2.
func TestLongestBad(t *testing.T) {
	for k, want := range []int{1, 2, 5} {
		seq, err := LongestBad(k, 1000000)
		if err != nil || len(seq) != want {
			t.Errorf("k = %d: %d trees, %v", k, len(seq), err)
		}
		for j, u := range seq {
			if Nodes(u) > k+j+1 {
				t.Errorf("k = %d: tree %d has %d nodes", k, j+1, Nodes(u))
			}
			for _, s := range seq[:j] {
				if Embeds(s, u) {
					t.Errorf("k = %d: %v embeds in %v", k, s, u)
				}
			}
		}
		t.Log(k, seq)
	}
	if _, err := LongestBad(-1, 10); !errors.Is(err, ErrStart) {
		t.Errorf("k = -1: %v", err)
	}
	if _, err := LongestBad(2, 3); !errors.Is(err, ErrLimit) {
		t.Errorf("limit 3: %v", err)
	}
	if _, err := LongestBad(3, 20000); !errors.Is(err, ErrLimit) || errors.Is(err, ErrNodes) {
		t.Errorf("k = 3, limit 20000: %v", err)
	}
	if _, err := LongestBad(3, 1000000); !errors.Is(err, ErrNodes) || errors.Is(err, ErrLimit) {
		t.Errorf("k = 3, limit 1000000: %v", err)
	}
	for _, k := range []int{MaxNodes, math.MaxInt} {
		if _, err := LongestBad(k, 10); !errors.Is(err, ErrNodes) {
			t.Errorf("k = %d: %v", k, err)
		}
	}
}

// TestPairs has the pairs of trees of the exercises.
func TestPairs(t *testing.T) {
	cherry := star(2)
	for _, x := range []struct {
		s, u Tree
		want bool
	}{
		{Tree{cherry, Tree{}}, Tree{{cherry}, Tree{}}, true},
		{Tree{path(2), path(2)}, Tree{star(3), Tree{}}, false},
	} {
		if got := Embeds(x.s, x.u); got != x.want || definition(x.s, x.u) != got {
			t.Errorf("%v in %v: %v", x.s, x.u, got)
		}
	}
}

// TestOneNode checks that nil and the empty list are the same tree.
func TestOneNode(t *testing.T) {
	if Nodes(nil) != 1 || !Embeds(nil, Tree{}) || !Embeds(Tree{}, nil) || !Embeds(Tree{nil}, Tree{{}}) || Embeds(Tree{nil}, nil) {
		t.Error("nil is not the tree with one node")
	}
	if veblen.Compare(Ordinal(nil), veblen.Zero) != 0 {
		t.Error("nil has an ordinal")
	}
}
