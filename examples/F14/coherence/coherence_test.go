package coherence

import (
	"slices"
	"strings"
	"testing"
)

func letters(n int) []string { return strings.Split("abcdefghij"[:n], "") }

// parse reads a word such as (ab)c, with one character for each letter.
func parse(s string) *Word {
	var out []*Word
	for i := 0; i < len(s); i++ {
		if s[i] != '(' {
			out = append(out, Letter(s[i:i+1]))
			continue
		}
		depth, j := 1, i+1
		for ; depth > 0; j++ {
			switch s[j] {
			case '(':
				depth++
			case ')':
				depth--
			}
		}
		out = append(out, parse(s[i+1:j-1]))
		i = j - 1
	}
	if len(out) == 1 {
		return out[0]
	}
	if len(out) != 2 {
		panic("parse: " + s)
	}
	return Prod(out[0], out[1])
}

func words(s string) []*Word {
	var out []*Word
	for _, w := range strings.Fields(s) {
		out = append(out, parse(w))
	}
	return out
}

const (
	short = "(((ab)c)d)e ((ab)c)(de) (ab)(c(de)) a(b(c(de)))"
	long  = "(((ab)c)d)e ((a(bc))d)e (a((bc)d))e (a(b(cd)))e a((b(cd))e) a(b((cd)e)) a(b(c(de)))"
)

func TestWords(t *testing.T) {
	for _, c := range []struct{ word, plain, normal string }{
		{"((Ia)(bI))c", "abc", "a(bc)"},
		{"(II)(a(ba))", "aba", "a(ba)"},
		{"II", "", "I"},
		{"((aI)b)(I(cb))", "abcb", "a(b(cb))"},
		{"(a(II))a", "aa", "aa"},
		{"I(I(II))", "", "I"},
	} {
		w := parse(c.word)
		if w.String() != c.word {
			t.Errorf("parse(%s) = %s", c.word, w)
		}
		if p := strings.Join(w.Plain(), ""); p != c.plain {
			t.Errorf("plain word of %s: %s", c.word, p)
		}
		if n := Normal(w.Plain()).String(); n != c.normal {
			t.Errorf("normal form of %s: %s", c.word, n)
		}
	}
}

// TestGraph checks the table of exr:mlch-count, the degrees of the points and
// prop:mlch-routes.
func TestGraph(t *testing.T) {
	want := map[int][3]int{3: {2, 1, 1}, 4: {5, 5, 2}, 5: {14, 21, 9}, 6: {42, 84, 98}, 7: {132, 330, 2981}}
	for n, c := range want {
		w := LeftBrackets(letters(n))
		g := Graph(w)
		edges, sinks, degree := 0, 0, map[string]int{}
		for v, next := range g {
			edges += len(next)
			degree[v] += len(next)
			for _, u := range next {
				degree[u]++
			}
			if len(next) == 0 {
				sinks++
				if v != Normal(letters(n)).String() {
					t.Errorf("no step from %s", v)
				}
			}
		}
		for v, d := range degree {
			if d != n-2 {
				t.Errorf("%s has %d edges", v, d)
			}
		}
		r := Count(g, w.String(), map[string]Routes{})
		if len(g) != c[0] || edges != c[1] || sinks != 1 || r.Count != c[2] {
			t.Errorf("n = %d: %d points, %d edges, %d ends, %d routes", n, len(g), edges, sinks, r.Count)
		}
		if r.Short != n-2 || r.Long != (n-1)*(n-2)/2 {
			t.Errorf("n = %d: routes from %d to %d steps", n, r.Short, r.Long)
		}
	}
}

// TestMeasure checks that a step lowers the measure by the size of its first
// block, and that the depth of the last letter grows by at most 1.
func TestMeasure(t *testing.T) {
	for v := range Graph(LeftBrackets(letters(7))) {
		w := parse(v)
		for _, u := range Steps(w) {
			x, _, _ := block(w, u)
			if Measure(w)-Measure(u) != Leaves(x) {
				t.Errorf("%s → %s", w, u)
			}
			if d := depth(u) - depth(w); d < 0 || d > 1 {
				t.Errorf("%s → %s: depth %d", w, u, d)
			}
		}
	}
}

func depth(w *Word) int {
	if w.Left == nil {
		return 0
	}
	return 1 + depth(w.Right)
}

// TestFaces counts the faces of the graph for five factors: each pair of
// steps from one point starts a face with four or with five edges.
func TestFaces(t *testing.T) {
	g := Graph(LeftBrackets(letters(5)))
	squares, pentagons := 0, 0
	for _, next := range g {
		for i := range next {
			for j := range i {
				a, b := g[next[i]], g[next[j]]
				common := slices.ContainsFunc(a, func(u string) bool { return slices.Contains(b, u) })
				two := func(x, y []string) bool {
					return slices.ContainsFunc(x, func(u string) bool {
						return slices.ContainsFunc(g[u], func(v string) bool { return slices.Contains(y, v) })
					})
				}
				switch {
				case common:
					squares++
				case two(a, b) || two(b, a):
					pentagons++
				default:
					t.Errorf("no face at %s, %s", next[i], next[j])
				}
			}
		}
	}
	if squares != 3 || pentagons != 6 {
		t.Errorf("%d squares, %d pentagons", squares, pentagons)
	}
}

// TestSigns checks that the two routes of sec:mlch-opening have the same sign in Vect(Z/2, omega), for all degrees.
func TestSigns(t *testing.T) {
	s, l := words(short), words(long)
	if len(s) != 4 || len(l) != 7 {
		t.Fatal("the routes have 3 and 6 steps")
	}
	for m := range 32 {
		odd := ""
		for i, c := range letters(5) {
			if m>>i&1 == 1 {
				odd += c
			}
		}
		if Sign(s, odd) != Sign(l, odd) {
			t.Errorf("odd letters %q: %d and %d", odd, Sign(s, odd), Sign(l, odd))
		}
	}
	signs := func(r []*Word) (out []int) {
		for i := 1; i < len(r); i++ {
			out = append(out, Sign(r[i-1:i+1], "abcde"))
		}
		return out
	}
	if a, b := signs(s), signs(l); !slices.Equal(a, []int{-1, 1, -1}) || !slices.Equal(b, []int{-1, 1, -1, -1, 1, -1}) {
		t.Errorf("signs %v and %v", a, b)
	}
}

// TestIsbell checks the numbers of ex:mlch-isbell-numbers.
func TestIsbell(t *testing.T) {
	number := func(m, n int) int { return 1<<m*(2*n+1) - 1 }
	pair := func(k int) (m, n int) {
		for k++; k%2 == 0; k /= 2 {
			m++
		}
		return m, k / 2
	}
	for k := range 1000 {
		if number(pair(k)) != k {
			t.Fatalf("pair(%d)", k)
		}
	}
	times := func(f, g func(int) int) func(int) int {
		return func(k int) int { m, n := pair(k); return number(f(m), g(n)) }
	}
	f := func(n int) int { return n + 1 }
	g := func(n int) int { return 2 * n }
	one := func(n int) int { return n }
	got := []int{times(f, g)(2), times(f, g)(5), times(f, times(g, one))(2), times(times(f, g), one)(2)}
	if !slices.Equal(got, []int{9, 19, 13, 5}) {
		t.Errorf("got %v", got)
	}
}
