package toddcoxeter

import (
	"strings"
	"testing"
)

func words(s string) []Word {
	var out []Word
	for _, f := range strings.Fields(s) {
		out = append(out, Parse(f))
	}
	return out
}

func TestReduce(t *testing.T) {
	cases := map[string]string{
		"abAaBBba": "aa",
		"aA":       "",
		"abBcCA":   "",
		"abcCBd":   "ad",
		"AbaBab":   "AbaBab",
	}
	for in, want := range cases {
		if got := Reduce(Parse(in)).String(); got != want {
			t.Errorf("Reduce(%s) = %s, want %s", in, got, want)
		}
	}
}

// valid checks that each relator closes at each row and that each
// subgroup generator closes at row 0.
func valid(t *testing.T, table [][]int, rels, subs []Word) {
	t.Helper()
	for i := range table {
		for _, r := range rels {
			if Trace(table, i, r) != i {
				t.Fatalf("relator %s does not close at row %d", r, i)
			}
		}
	}
	for _, w := range subs {
		if Trace(table, 0, w) != 0 {
			t.Fatalf("subgroup generator %s does not close", w)
		}
	}
}

func TestOrders(t *testing.T) {
	cases := []struct {
		rels string
		want int
	}{
		{"aaa bb abab", 6},
		{"aa bb ababab", 6},
		{"aaaa bb abab", 8},
		{"aaaaa bb abab", 10},
		{"aaaaaaa bb abab", 14},
		{"aa bbb ababab", 12},
		{"aa bbb abababab", 24},
		{"aa bbb ababababab", 60},
		{"aaaa aaBB baBa", 8},
		{"aaa bbb abAB", 9},
		{"abABB baBAA", 1},
	}
	for _, c := range cases {
		rels := words(c.rels)
		table, err := Enumerate(2, rels, nil, 10000)
		if err != nil {
			t.Fatal(err)
		}
		if len(table) != c.want {
			t.Errorf("<a, b | %s> has order %d, want %d", c.rels, len(table), c.want)
		}
		valid(t, table, rels, nil)
	}
}

func TestA4Table(t *testing.T) {
	rels := words("aa bbb ababab")
	subs := words("a")
	table, err := Enumerate(2, rels, subs, 100)
	if err != nil {
		t.Fatal(err)
	}
	valid(t, table, rels, subs)
	// Columns a, A, b, B; rows numbered from 0.
	want := [][]int{
		{0, 0, 1, 2},
		{3, 3, 2, 0},
		{4, 4, 0, 1},
		{1, 1, 4, 5},
		{2, 2, 5, 3},
		{5, 5, 3, 4},
	}
	for i := range want {
		for x := range want[i] {
			if table[i][x] != want[i][x] {
				t.Fatalf("row %d is %v, want %v", i, table[i], want[i])
			}
		}
	}
}

func TestIndex(t *testing.T) {
	cases := []struct {
		rels, subs string
		want       int
	}{
		{"aa bb ababab", "a", 3},
		{"aaa bb abab", "b", 3},
		{"aa bbb abababab", "b", 8},
		{"aa bbb ababababab", "b", 20},
	}
	for _, c := range cases {
		table, err := Enumerate(2, words(c.rels), words(c.subs), 1000)
		if err != nil {
			t.Fatal(err)
		}
		if len(table) != c.want {
			t.Errorf("index %d, want %d", len(table), c.want)
		}
	}
}

func TestTooManyRows(t *testing.T) {
	// The free abelian group of rank 2 is infinite.
	if _, err := Order(2, words("abAB"), 500); err != ErrTooManyRows {
		t.Errorf("err = %v, want ErrTooManyRows", err)
	}
}
