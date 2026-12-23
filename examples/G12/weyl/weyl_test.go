package weyl

import (
	"fmt"
	"sort"
	"testing"
)

func equal(t *testing.T, name string, got, want any) {
	t.Helper()
	if a, b := fmt.Sprint(got), fmt.Sprint(want); a != b {
		t.Errorf("%s: got %s, want %s", name, a, b)
	}
}

func total(m map[Weight]int) int {
	s := 0
	for _, k := range m {
		s += k
	}
	return s
}

var groups = []struct {
	name        string
	g           Group
	order, half int // |W| and the number of the positive roots
}{
	{"SU(2)", SU(2), 2, 1}, {"SU(3)", SU(3), 6, 3}, {"SU(4)", SU(4), 24, 6}, {"SU(5)", SU(5), 120, 10},
	{"Sp(1)", Sp(1), 2, 1}, {"Sp(2)", Sp(2), 8, 4}, {"Sp(3)", Sp(3), 48, 9}, {"Sp(4)", Sp(4), 384, 16},
	{"SO(3)", SO(3), 2, 1}, {"SO(4)", SO(4), 4, 2}, {"SO(5)", SO(5), 8, 4}, {"SO(6)", SO(6), 24, 6},
	{"SO(7)", SO(7), 48, 9}, {"SO(8)", SO(8), 192, 12}, {"SO(9)", SO(9), 384, 16}, {"G2", G2(), 12, 6},
}

// small returns the dominant weights with coordinates of sum at most s.
func small(g Group, s int) []Weight {
	var list []Weight
	var search func(i, s int, w Weight)
	search = func(i, s int, w Weight) {
		if i == g.rank() {
			list = append(list, w)
			return
		}
		for ; s >= 0; s-- {
			search(i+1, s, w)
			w[i]++
		}
	}
	search(0, s, Weight{})
	return list
}

// The multiplicities are positive, W keeps them, the highest weight occurs
// once, and their sum is the dimension.
func TestCharacters(t *testing.T) {
	for _, c := range groups {
		equal(t, c.name+" order of W", len(c.g.Orbit(c.g.rho())), c.order)
		equal(t, c.name+" positive roots", len(c.g.PositiveRoots()), c.half)
		s := []int{8, 5, 2, 1}[c.g.rank()-1]
		for _, lambda := range small(c.g, s) {
			ch := c.g.Character(lambda)
			equal(t, c.name+" dimension", total(ch), c.g.Dimension(lambda))
			equal(t, c.name+" highest weight", ch[lambda], 1)
			for w, m := range ch {
				if m <= 0 {
					t.Errorf("%s: multiplicity %d", c.name, m)
				}
				for i, alpha := range c.g.Cartan {
					if ch[add(w, -w[i], alpha)] != m {
						t.Errorf("%s: W does not keep the multiplicity of %v", c.name, w)
					}
				}
			}
		}
	}
}

func dimensions(g Group, s, count int) []int {
	var d []int
	for _, w := range small(g, s) {
		if g.Allowed == nil || g.Allowed(w) {
			d = append(d, g.Dimension(w))
		}
	}
	sort.Ints(d)
	return d[:count]
}

func TestDimensions(t *testing.T) {
	equal(t, "SU(3)", dimensions(SU(3), 6, 13), []int{1, 3, 3, 6, 6, 8, 10, 10, 15, 15, 15, 15, 21})
	equal(t, "Sp(2)", dimensions(Sp(2), 6, 7), []int{1, 4, 5, 10, 14, 16, 20})
	equal(t, "G2", dimensions(G2(), 5, 7), []int{1, 7, 14, 27, 64, 77, 77})
	equal(t, "SO(3)", dimensions(SO(3), 6, 4), []int{1, 3, 5, 7})
	equal(t, "G2 weights", []int{G2().Dimension(Weight{1, 0}), G2().Dimension(Weight{0, 1}), G2().Dimension(Weight{2, 0}), G2().Dimension(Weight{1, 1})}, []int{7, 14, 27, 64})
	equal(t, "77", []int{G2().Dimension(Weight{3, 0}), G2().Dimension(Weight{0, 2})}, []int{77, 77})
	for a := 0; a < 12; a++ {
		for b := 0; b < 12; b++ {
			w := Weight{a, b}
			equal(t, "formula for SU(3)", SU(3).Dimension(w), (a+1)*(b+1)*(a+b+2)/2)
			// l1 = a + b and l2 = b for Sp(2)
			equal(t, "formula for Sp(2)", Sp(2).Dimension(w), (a+1)*(a+2*b+3)*(a+b+2)*(b+1)/6)
		}
	}
	for _, c := range []struct{ a, b, d int }{{3, 0, 10}, {2, 1, 15}, {4, 0, 15}, {5, 0, 21}, {3, 1, 24}, {2, 2, 27}} {
		equal(t, "table", SU(3).Dimension(Weight{c.a, c.b}), c.d)
	}
	equal(t, "count 100", SU(3).Count(100), 50)
	equal(t, "count 1000", SU(3).Count(1000), 292)
}

// The figure of the weights of SU(3): how often each multiplicity occurs.
func TestMultiplicities(t *testing.T) {
	for _, c := range []struct {
		w    Weight
		want map[int]int
	}{{Weight{1, 1}, map[int]int{1: 6, 2: 1}}, {Weight{3, 0}, map[int]int{1: 10}}, {Weight{2, 2}, map[int]int{1: 12, 2: 6, 3: 1}}} {
		got := map[int]int{}
		for _, m := range SU(3).Character(c.w) {
			got[m]++
		}
		equal(t, "multiplicities", got, c.want)
	}
	// the exercise on the weight 0
	for _, w := range small(SU(3), 9) {
		want := 0
		if a, b := w[0], w[1]; (a-b)%3 == 0 {
			want = min(a, b) + 1
		}
		equal(t, "weight 0", SU(3).Character(w)[Weight{}], want)
	}
}

func TestTensor(t *testing.T) {
	su3 := SU(3)
	eight, three := Weight{1, 1}, Weight{1, 0}
	equal(t, "8 x 8", su3.Tensor(eight, eight), map[Weight]int{{2, 2}: 1, {3, 0}: 1, {0, 3}: 1, {1, 1}: 2, {0, 0}: 1})
	equal(t, "3 x 3", su3.Tensor(three, three), map[Weight]int{{2, 0}: 1, {0, 1}: 1})
	cube := map[Weight]int{}
	for w, m := range su3.Tensor(three, three) {
		for v, k := range su3.Tensor(three, w) {
			cube[v] += m * k
		}
	}
	equal(t, "3 x 3 x 3", cube, map[Weight]int{{3, 0}: 1, {1, 1}: 2, {0, 0}: 1})
	g2 := G2()
	equal(t, "7 x 7", g2.Tensor(Weight{1, 0}, Weight{1, 0}), map[Weight]int{{0, 0}: 1, {1, 0}: 1, {0, 1}: 1, {2, 0}: 1})
	equal(t, "Sp(2): 4 x 4", Sp(2).Tensor(Weight{1, 0}, Weight{1, 0}), map[Weight]int{{0, 0}: 1, {0, 1}: 1, {2, 0}: 1})
	equal(t, "Sp(2): 4 x 5", Sp(2).Tensor(Weight{1, 0}, Weight{0, 1}), map[Weight]int{{1, 0}: 1, {1, 1}: 1})
	equal(t, "SU(4): 6 x 6", SU(4).Tensor(Weight{0, 1, 0}, Weight{0, 1, 0}), map[Weight]int{{0, 0, 0}: 1, {1, 0, 1}: 1, {0, 2, 0}: 1})
	for _, c := range groups {
		if c.g.rank() > 3 {
			continue
		}
		s := []int{4, 2, 1}[c.g.rank()-1]
		for _, a := range small(c.g, s) {
			for _, b := range small(c.g, s) {
				parts := c.g.Tensor(a, b)
				equal(t, c.name+" symmetry", parts, c.g.Tensor(b, a))
				equal(t, c.name+" top", parts[add(a, 1, b)], 1)
				// the product of the characters, split by taking off
				product := map[Weight]int{}
				for x, m := range c.g.Character(a) {
					for y, k := range c.g.Character(b) {
						product[add(x, 1, y)] += m * k
					}
				}
				equal(t, c.name+" split", c.g.Split(product), parts)
			}
		}
	}
}

func partitions(size, n, largest int) [][]int {
	if n == 0 {
		if size == 0 {
			return [][]int{{}}
		}
		return nil
	}
	var list [][]int
	for a := min(size, largest); a >= 0; a-- {
		for _, rest := range partitions(size-a, n-1, a) {
			list = append(list, append([]int{a}, rest...))
		}
	}
	return list
}

// The patterns give the multiplicities of the quotient of alternating sums.
func TestPatterns(t *testing.T) {
	seen := 0
	for n := 2; n <= 4; n++ {
		for size := 0; size <= 6; size++ {
			for _, top := range partitions(size, n, size) {
				seen++
				var lambda Weight
				for i := 0; i < n-1; i++ {
					lambda[i] = top[i] - top[i+1]
				}
				got := map[Weight]int{}
				Patterns(top, func(rows [][]int) {
					w := PatternWeight(rows)
					var mu Weight
					for i := 0; i < n-1; i++ {
						mu[i] = w[i] - w[i+1]
					}
					got[mu]++
				})
				equal(t, fmt.Sprint(top), got, SU(n).Character(lambda))
			}
		}
	}
	equal(t, "partitions", seen, 16+23+27) // at most 2, 3 and 4 parts
	rows := map[string]int{}
	Patterns([]int{2, 1, 0}, func(p [][]int) { rows[key(p[1])]++ })
	equal(t, "(2, 1, 0)", rows, map[string]int{"2 1": 2, "2 0": 3, "1 1": 1, "1 0": 2})
	count := 0
	Patterns([]int{4, 2, 1, 0}, func([][]int) { count++ })
	equal(t, "(4, 2, 1, 0)", count, SU(4).Dimension(Weight{2, 1, 1}))
	equal(t, "(4, 2, 1, 0)", count, 140)
}

// The table of the means, and the count of permutations with no increasing
// subsequence of length n + 1.
func TestMoments(t *testing.T) {
	want := [][]int{{1, 1, 1, 1, 1, 1}, {1, 2, 5, 14, 42, 132}, {1, 2, 6, 23, 103, 513}, {1, 2, 6, 24, 119, 694}}
	for n := 1; n <= 4; n++ {
		for k := 1; k <= 6; k++ {
			equal(t, "moment", Moment(n, k), want[n-1][k-1])
			equal(t, "permutations", permutations(k, n), want[n-1][k-1])
		}
	}
	equal(t, "power", Power(3, 4), map[string]int{"4 0 0": 1, "3 1 0": 3, "2 2 0": 2, "2 1 1": 3})
	equal(t, "power", Power(3, 5), map[string]int{"5 0 0": 1, "4 1 0": 4, "3 2 0": 5, "3 1 1": 6, "2 2 1": 5})
	factorial := 1
	for k := 1; k <= 8; k++ {
		factorial *= k
		equal(t, "k!", Moment(k, k), factorial)
		equal(t, "k! again", Moment(k+1, k), factorial)
		if k > 1 {
			equal(t, "k! - 1", Moment(k-1, k), factorial-1)
		}
	}
}

func permutations(k, n int) int {
	count := 0
	p := make([]int, 0, k)
	used := make([]bool, k)
	var place func()
	place = func() {
		if len(p) == k {
			longest := 0
			length := make([]int, k)
			for i := range p {
				length[i] = 1
				for j := 0; j < i; j++ {
					if p[j] < p[i] {
						length[i] = max(length[i], length[j]+1)
					}
				}
				longest = max(longest, length[i])
			}
			if longest <= n {
				count++
			}
			return
		}
		for x := range used {
			if !used[x] {
				used[x] = true
				p = append(p, x)
				place()
				p = p[:len(p)-1]
				used[x] = false
			}
		}
	}
	place()
	return count
}
