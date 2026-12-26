package strings

import (
	"math/rand/v2"
	"slices"
	"strconv"
	"testing"
)

func word(s string) []string {
	var w []string
	for _, c := range s {
		w = append(w, string(c))
	}
	return w
}

func box(name, source, target string) *Box { return &Box{name, word(source), word(target)} }

func binomial(n, k int) int {
	if k < 0 || k > n {
		return 0
	}
	b := 1
	for i := 1; i <= k; i++ {
		b = b * (n - k + i) / i
	}
	return b
}

// column is a diagram of n boxes a → a, one below the other.
func column(name string, n int) Diagram {
	d := Diagram{Source: word("a")}
	for i := range n {
		d.Layers = append(d.Layers, Layer{0, box(name+strconv.Itoa(i), "a", "a")})
	}
	return d
}

func fits(t *testing.T, ds []Diagram) {
	first, ok := ds[0].Words()
	if !ok {
		t.Fatalf("%s does not fit", ds[0])
	}
	for _, d := range ds {
		w, ok := d.Words()
		if !ok || !slices.Equal(w[len(w)-1], first[len(first)-1]) {
			t.Errorf("%s does not fit", d)
		}
	}
}

func TestCounts(t *testing.T) {
	four := column("f", 1)
	for _, n := range []string{"g", "h", "k"} {
		four = Tensor(four, column(n, 1))
	}
	cap2 := Diagram{word("a"), []Layer{{0, box("f", "a", "")}, {0, box("g", "", "b")}}}
	three := Diagram{word("abc"), []Layer{{0, box("f", "ab", "c")}, {1, box("g", "c", "ba")}, {2, box("k", "a", "")}}}
	scalars := Diagram{nil, []Layer{{0, box("s", "", "")}, {0, box("t", "", "")}, {0, box("u", "", "")}}}
	for _, c := range []struct {
		name string
		d    Diagram
		want int
	}{
		{"four boxes side by side", four, 24},
		{"columns with 2 and 3 boxes", Tensor(column("f", 2), column("g", 3)), 10},
		{"a to I and I to b", cap2, 3},
		{"the example with three boxes", three, 3},
		{"three scalars", scalars, 6},
	} {
		class := Class(c.d)
		fits(t, class)
		if len(class) != c.want {
			t.Errorf("%s: %d diagrams %v", c.name, len(class), class)
		}
		if c.d.SVG() == "" {
			t.Errorf("%s: no picture", c.name)
		}
	}
	for m := range 5 {
		for n := range 5 {
			if k := len(Class(Tensor(column("f", m), column("g", n)))); k != binomial(m+n, m) {
				t.Errorf("columns %d, %d: %d", m, n, k)
			}
		}
	}
}

// all lists the diagrams with k layers from the source, with the given boxes.
func all(source []string, boxes []*Box, k int) []Diagram {
	out := []Diagram{{Source: source}}
	for range k {
		var next []Diagram
		for _, d := range out {
			w, _ := d.Words()
			for _, b := range boxes {
				for at := range len(w[len(w)-1]) + 1 {
					e := Diagram{source, append(slices.Clone(d.Layers), Layer{at, b})}
					if _, ok := e.Words(); ok {
						next = append(next, e)
					}
				}
			}
		}
		out = next
	}
	return out
}

// classes counts the classes of the diagrams under the moves and the extra steps.
func classes(ds []Diagram, extra func(Diagram) []Diagram) int {
	next := map[string][]string{}
	for _, d := range ds {
		for _, e := range append(Moves(d), extra(d)...) {
			next[d.String()] = append(next[d.String()], e.String())
			next[e.String()] = append(next[e.String()], d.String())
		}
	}
	seen, count := map[string]bool{}, 0
	for _, d := range ds {
		if seen[d.String()] {
			continue
		}
		count++
		stack := []string{d.String()}
		for len(stack) > 0 {
			s := stack[len(stack)-1]
			stack = stack[:len(stack)-1]
			if !seen[s] {
				seen[s] = true
				stack = append(stack, next[s]...)
			}
		}
	}
	return count
}

func power(n int) []string { return slices.Repeat([]string{"a"}, n) }

// TestUnitBox checks exr:strd-subsets, and TestTrees checks exr:strd-trees.
func TestUnitBox(t *testing.T) {
	i := []*Box{box("i", "", "a")}
	none := func(Diagram) []Diagram { return nil }
	for m := range 4 {
		for n := m; n < m+5; n++ {
			ds := all(power(m), i, n-m)
			if c := classes(ds, none); c != binomial(n, m) {
				t.Errorf("%d to %d: %d classes", m, n, c)
			}
		}
	}
}

func TestTrees(t *testing.T) {
	b := []*Box{box("m", "aa", "a")}
	assoc := func(d Diagram) (out []Diagram) {
		for i := 1; i < len(d.Layers); i++ {
			if d.Layers[i-1].At == d.Layers[i].At {
				ls := slices.Clone(d.Layers)
				ls[i-1].At++
				out = append(out, Diagram{d.Source, ls})
			}
		}
		return out
	}
	for m := 1; m < 7; m++ {
		for n := 1; n <= m; n++ {
			if c := classes(all(power(m), b, m-n), assoc); c != binomial(m-1, n-1) {
				t.Errorf("%d to %d: %d classes", m, n, c)
			}
		}
	}
}

// TestRandom checks the numbers in the solution of exr:strd-random.
func TestRandom(t *testing.T) {
	f, m, c := box("f", "a", "a"), box("m", "aa", "a"), box("c", "a", "aa")
	i, e := box("i", "", "a"), box("e", "a", "")
	for _, run := range []struct {
		layers int
		boxes  []*Box
		want   []int // the smallest, the median and the largest class
	}{
		{8, []*Box{f, m, c}, []int{1, 77, 888}},
		{6, []*Box{f, m, i, e}, []int{6, 211, 5670}},
	} {
		r := rand.New(rand.NewPCG(3, 14))
		var sizes []int
		for range 100 {
			d := Diagram{Source: power(3)}
			for len(d.Layers) < run.layers {
				w, _ := d.Words()
				next := Layer{r.IntN(len(w[len(w)-1]) + 1), run.boxes[r.IntN(len(run.boxes))]}
				longer := Diagram{d.Source, append(slices.Clone(d.Layers), next)}
				if _, ok := longer.Words(); ok {
					d = longer
				}
			}
			sizes = append(sizes, len(Class(d)))
		}
		slices.Sort(sizes)
		if got := []int{sizes[0], sizes[50], sizes[99]}; !slices.Equal(got, run.want) {
			t.Errorf("%d layers: %v", run.layers, got)
		}
	}
}
