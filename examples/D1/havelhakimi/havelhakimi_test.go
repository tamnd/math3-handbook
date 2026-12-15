package havelhakimi

import (
	"fmt"
	"slices"
	"sort"
	"testing"
)

// sequences calls f on each list d_1 >= d_2 >= ... >= d_n with 0 <= d_i <= n - 1.
func sequences(n int, f func([]int)) {
	d := make([]int, n)
	var rec func(i, top int)
	rec = func(i, top int) {
		if i == n {
			f(d)
			return
		}
		for x := top; x >= 0; x-- {
			d[i] = x
			rec(i+1, x)
		}
	}
	rec(0, n-1)
}

// degreeSequences returns the sorted degree sequences of all graphs on n vertices, found by listing the graphs.
func degreeSequences(n int) map[string]bool {
	var pairs [][2]int
	for u := 0; u < n; u++ {
		for v := u + 1; v < n; v++ {
			pairs = append(pairs, [2]int{u, v})
		}
	}
	seen := map[string]bool{}
	for mask := 0; mask < 1<<len(pairs); mask++ {
		d := make([]int, n)
		for i, p := range pairs {
			if mask&(1<<i) != 0 {
				d[p[0]]++
				d[p[1]]++
			}
		}
		sort.Sort(sort.Reverse(sort.IntSlice(d)))
		seen[fmt.Sprint(d)] = true
	}
	return seen
}

func TestAgainstAllGraphs(t *testing.T) {
	for n := 1; n <= 6; n++ {
		real := degreeSequences(n)
		count := 0
		sequences(n, func(d []int) {
			hh := IsGraphic(d)
			if hh != real[fmt.Sprint(d)] {
				t.Fatalf("IsGraphic(%v) = %v, but the list of graphs says %v", d, hh, !hh)
			}
			if hh {
				count++
			}
		})
		if count != len(real) {
			t.Fatalf("n=%d: %d graphic sequences, the graphs give %d", n, count, len(real))
		}
	}
}

func TestThreeRules(t *testing.T) {
	for n := 1; n <= 9; n++ {
		count := 0
		sequences(n, func(d []int) {
			hh, eg := IsGraphic(d), ErdosGallai(d)
			g, ok := Realize(d)
			if hh != eg || hh != ok {
				t.Fatalf("%v: Havel-Hakimi %v, Erdős-Gallai %v, Realize %v", d, hh, eg, ok)
			}
			if ok {
				count++
				if !slices.Equal(g.Degrees(), d) {
					t.Fatalf("Realize(%v) has the degrees %v", d, g.Degrees())
				}
			}
		})
		t.Logf("n=%d: %d graphic sequences", n, count)
	}
}

func TestExamples(t *testing.T) {
	cases := []struct {
		d    []int
		want bool
	}{
		{[]int{3, 3, 3, 1}, false},
		{[]int{3, 3, 2, 2, 2}, true},
		{[]int{4, 4, 4, 1, 1}, false},
		{[]int{3, 3, 3, 3, 3, 3}, true},
		{[]int{5, 5, 4, 3, 2, 1}, false},
		{[]int{2, 2, 2, 2, 2, 2}, true},
		{[]int{1, 1, 1}, false},
		{[]int{}, true},
		{[]int{0, -1}, false},
	}
	for _, c := range cases {
		if IsGraphic(c.d) != c.want || ErdosGallai(c.d) != c.want {
			t.Fatalf("%v: want %v", c.d, c.want)
		}
	}
	// a sequence in any order: Realize keeps the names of the vertices
	g, ok := Realize([]int{1, 3, 2, 2, 2})
	if !ok || !slices.Equal(g.Degrees(), []int{1, 3, 2, 2, 2}) {
		t.Fatal("Realize lost the order of the vertices")
	}
}
