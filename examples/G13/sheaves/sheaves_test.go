package sheaves

import (
	"math/rand/v2"
	"reflect"
	"slices"
	"testing"
)

// brute counts the families in the product of the stalks over w that fit together, by a list of all families.
func brute(s *Sheaf, w []int) int {
	at, n := s.offsets(w)
	v, count := make([]int, n), 0
	for {
		ok := true
		for _, x := range w {
			for _, y := range s.Opens[x] {
				if y == x {
					continue
				}
				for i, r := range s.Res[[2]int{x, y}] {
					sum := -v[at[y]+i]
					for j, a := range r {
						sum += a * v[at[x]+j]
					}
					ok = ok && mod(sum, s.P) == 0
				}
			}
		}
		if ok {
			count++
		}
		i := 0
		for i < n && v[i] == s.P-1 {
			v[i] = 0
			i++
		}
		if i == n {
			return count
		}
		v[i]++
	}
}

func power(p, d int) int {
	n := 1
	for range d {
		n *= p
	}
	return n
}

// components counts the components of the open set w: two points are joined when one is in the open set of the other.
func components(opens [][]int, w []int) int {
	label := map[int]int{}
	for _, x := range w {
		label[x] = x
	}
	for range w {
		for _, x := range w {
			for _, y := range opens[x] {
				m := min(label[x], label[y])
				label[x], label[y] = m, m
			}
		}
	}
	seen := map[int]bool{}
	for _, l := range label {
		seen[l] = true
	}
	return len(seen)
}

// The space of the tests: a random partial order in which U_x consists of x and some larger numbers.
func randomSpace(n int, r *rand.Rand) [][]int {
	opens := make([][]int, n)
	for x := n - 1; x >= 0; x-- {
		in := map[int]bool{x: true}
		for y := x + 1; y < n; y++ {
			if r.IntN(3) == 0 {
				for _, z := range opens[y] {
					in[z] = true
				}
			}
		}
		for y := range n {
			if in[y] {
				opens[x] = append(opens[x], y)
			}
		}
	}
	return opens
}

func TestConstant(t *testing.T) {
	r := rand.New(rand.NewPCG(1, 2))
	for range 60 {
		opens := randomSpace(1+r.IntN(6), r)
		for _, p := range []int{2, 3, 5} {
			s := Constant(opens, p)
			if err := s.Check(); err != nil {
				t.Fatal(err)
			}
			for _, w := range s.OpenSets() {
				if got, want := len(s.Sections(w)), components(opens, w); got != want {
					t.Fatalf("opens %v, w %v: dimension %d, components %d", opens, w, got, want)
				}
			}
		}
	}
}

func TestCircle(t *testing.T) {
	for _, p := range []int{2, 3, 5, 7} {
		one, twist := Arcs([]int{1, 1}, p), Arcs([]int{1, -1}, p)
		all := []int{0, 1, 2, 3}
		if len(one.OpenSets()) != 7 {
			t.Fatal("the circle with four points has 7 open sets")
		}
		want := 0
		if p == 2 {
			want = 1
		}
		if len(one.Sections(all)) != 1 || len(twist.Sections(all)) != want {
			t.Errorf("p = %d: dimensions %d and %d", p, len(one.Sections(all)), len(twist.Sections(all)))
		}
		for _, s := range []*Sheaf{one, twist} {
			if err := s.Check(); err != nil {
				t.Fatal(err)
			}
			for _, w := range s.OpenSets() {
				if got := power(p, len(s.Sections(w))); got != brute(s, w) {
					t.Errorf("p = %d, w = %v: %d sections, by the list %d", p, w, got, brute(s, w))
				}
			}
		}
	}
}

func TestTable(t *testing.T) {
	want := map[int][2][]int{2: {{0, 1, 1, 2, 1, 1, 1}, {0, 1, 1, 2, 1, 1, 1}}, 3: {{0, 1, 1, 2, 1, 1, 1}, {0, 1, 1, 2, 1, 1, 0}}}
	for p, rows := range want {
		for i, sign := range []int{1, -1} {
			s := Arcs([]int{1, sign}, p)
			var got []int
			for _, w := range [][]int{{}, {2}, {3}, {2, 3}, {0, 2, 3}, {1, 2, 3}, {0, 1, 2, 3}} {
				got = append(got, len(s.Sections(w)))
			}
			if !reflect.DeepEqual(got, rows[i]) {
				t.Errorf("p = %d, sign %d: %v", p, sign, got)
			}
		}
	}
}

// The five points of the exercise: the factors to e are 1, 2 and 2 over F_5.
func TestFive(t *testing.T) {
	for _, q := range [][]int{{1, 2, 2}, {1, 1, 1}, {1, 2, 3}, {4, 4, 1}} {
		s := Arcs(q, 5)
		if err := s.Check(); err != nil {
			t.Fatal(err)
		}
		opens := s.OpenSets()
		if len(opens) != 11 {
			t.Fatalf("%d open sets", len(opens))
		}
		for _, w := range opens {
			var factors []int
			for _, x := range w {
				if x < 3 && !slices.Contains(factors, q[x]) {
					factors = append(factors, q[x])
				}
			}
			want := len(w)
			if len(w) > 0 && w[0] < 3 {
				want = 0
				if len(factors) == 1 {
					want = 1
				}
			}
			if got := len(s.Sections(w)); got != want || power(5, got) != brute(s, w) {
				t.Errorf("q = %v, w = %v: dimension %d, want %d", q, w, got, want)
			}
		}
	}
}

// Larger stalks: the space {s, eta} with a matrix, and a chain of three points.
func TestMatrices(t *testing.T) {
	a := [][]int{{1, 2, 0}, {0, 1, 1}}
	b := [][]int{{1, 1}}
	s := &Sheaf{P: 3, Opens: [][]int{{0, 1, 2}, {1, 2}, {2}}, Dim: []int{3, 2, 1},
		Res: map[[2]int][][]int{{0, 1}: a, {1, 2}: b, {0, 2}: {{1, 0, 1}}}}
	if err := s.Check(); err != nil {
		t.Fatal(err)
	}
	for _, w := range s.OpenSets() {
		if len(w) > 0 && len(s.Sections(w)) != s.Dim[w[0]] {
			t.Errorf("w = %v: the sections are the stalk at the first point", w)
		}
		if power(3, len(s.Sections(w))) != brute(s, w) {
			t.Errorf("w = %v: the list gives another number", w)
		}
	}
	s.Res[[2]int{0, 2}] = [][]int{{1, 1, 1}}
	if s.Check() == nil {
		t.Error("the restrictions do not compose, and Check does not see it")
	}
}

func TestSupport(t *testing.T) {
	s := Arcs([]int{1, 1}, 5)
	if got := s.Support([]int{2, 3}, []int{1, 0}); !reflect.DeepEqual(got, []int{2}) {
		t.Errorf("support %v", got)
	}
	// a section on the chain that is 0 at the last point only
	c := &Sheaf{P: 2, Opens: [][]int{{0, 1}, {1}}, Dim: []int{2, 1}, Res: map[[2]int][][]int{{0, 1}: {{1, 0}}}}
	for _, v := range c.Sections([]int{0, 1}) {
		got, want := c.Support([]int{0, 1}, v), []int{0, 1}
		if v[2] == 0 {
			want = []int{0}
		}
		if !reflect.DeepEqual(got, want) {
			t.Errorf("section %v: support %v", v, got)
		}
		// the support is closed: outside it lies the whole smallest open set of each point
		for x := range 2 {
			for _, y := range c.Opens[x] {
				if !slices.Contains(got, x) && slices.Contains(got, y) {
					t.Errorf("the support %v is not closed", got)
				}
			}
		}
	}
}
