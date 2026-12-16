package blueprint

import (
	"os"
	"strings"
	"testing"
)

func load(t *testing.T, name string) *Graph {
	t.Helper()
	f, err := os.Open("testdata/" + name)
	if err != nil {
		t.Fatal(err)
	}
	defer f.Close()
	g, err := Parse(f)
	if err != nil {
		t.Fatal(err)
	}
	return g
}

// checkOrder tests that each node comes after the nodes it uses.
func checkOrder(t *testing.T, g *Graph, order []string) {
	t.Helper()
	pos := map[string]int{}
	for i, v := range order {
		pos[v] = i
	}
	if len(pos) != len(g.Nodes) {
		t.Fatalf("the order has %d nodes, the graph %d", len(pos), len(g.Nodes))
	}
	for _, v := range g.Nodes {
		for _, u := range g.Uses[v] {
			if pos[u] >= pos[v] {
				t.Errorf("%s comes before %s, which it uses", v, u)
			}
		}
	}
}

func maxHeight(g *Graph) int {
	m := 0
	for _, h := range Heights(g) {
		m = max(m, h)
	}
	return m
}

func TestFTA(t *testing.T) {
	g := load(t, "fta.txt")
	order, err := Order(g)
	if err != nil {
		t.Fatal(err)
	}
	checkOrder(t, g, order)
	if got := strings.Join(Ready(g, map[string]bool{}), " "); got != "def:divides thm:well-ordering" {
		t.Errorf("first frontier %q", got)
	}
	done := map[string]bool{"def:divides": true, "thm:well-ordering": true, "def:gcd": true}
	if got := strings.Join(Ready(g, done), " "); got != "prop:divides-rules thm:division-algorithm def:coprime def:prime" {
		t.Errorf("frontier %q", got)
	}
	if h := maxHeight(g); h != 7 {
		t.Errorf("longest chain %d, want 7", h)
	}
	for k, want := range map[int]int{1: 13, 2: 8, 3: 7, 100: 7} {
		if days := Simulate(g, k); len(days) != want {
			t.Errorf("%d workers: %d days, want %d", k, len(days), want)
		}
	}
}

func TestPFR(t *testing.T) {
	g := load(t, "pfr.txt")
	order, err := Order(g)
	if err != nil {
		t.Fatal(err)
	}
	checkOrder(t, g, order)
	arcs := 0
	for _, v := range g.Nodes {
		arcs += len(g.Uses[v])
	}
	if len(g.Nodes) != 94 || arcs != 191 || maxHeight(g) != 17 {
		t.Errorf("%d nodes, %d arcs, longest chain %d", len(g.Nodes), arcs, maxHeight(g))
	}
	for k, want := range map[int]int{1: 94, 2: 47, 4: 24, 8: 17} {
		if days := Simulate(g, k); len(days) != want {
			t.Errorf("%d workers: %d days, want %d", k, len(days), want)
		}
	}
}

// region rounds
func TestFrontierAllAtOnce(t *testing.T) {
	g := load(t, "pfr.txt")
	done := map[string]bool{}
	var sizes []int
	for len(done) < len(g.Nodes) {
		front := Ready(g, done)
		sizes = append(sizes, len(front))
		for _, v := range front {
			done[v] = true
		}
	}
	want := []int{13, 14, 9, 11, 8, 4, 5, 9, 5, 5, 3, 2, 1, 1, 1, 1, 2}
	if len(sizes) != len(want) {
		t.Fatalf("sizes %v", sizes)
	}
	for i := range want {
		if sizes[i] != want[i] {
			t.Fatalf("sizes %v, want %v", sizes, want)
		}
	}
}

// endregion

func TestCycle(t *testing.T) {
	g, err := Parse(strings.NewReader("a: b\nb: c\nc: a\nd:\ne: d\n"))
	if err != nil {
		t.Fatal(err)
	}
	_, err = Order(g)
	if err == nil || err.Error() != "the graph has a cycle among a b c" {
		t.Errorf("got %v", err)
	}
}

func TestParseErrors(t *testing.T) {
	for _, in := range []string{"a: b\n", "a:\na:\n", "a b\n"} {
		if _, err := Parse(strings.NewReader(in)); err == nil {
			t.Errorf("no error for %q", in)
		}
	}
}
