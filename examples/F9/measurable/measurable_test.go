package measurable

import (
	"maps"
	"slices"
	"testing"
)

// oneColor says if all k-element subsets of the list h have the same color.
func oneColor(k int, h []int, f Coloring) bool {
	color, same := free, true
	var walk func(x, rest []int)
	walk = func(x, rest []int) {
		if len(x) == k {
			c := f(x)
			same = same && (color == free || color == c)
			color = c
			return
		}
		for i, a := range rest {
			walk(append(slices.Clone(x), a), rest[i+1:])
		}
	}
	walk(nil, h)
	return same
}

// TestHomogeneous checks for many colorings that the result has one color and at least the proven size.
func TestHomogeneous(t *testing.T) {
	for seed := uint64(1); seed <= 60; seed++ {
		for k := 1; k <= 3; k++ {
			for r := 1; r <= 4; r++ {
				for _, n := range []int{0, 1, 2, 3, 7, 25, 60} {
					f := Random(seed, r)
					h := Homogeneous(k, r, Points(n), f)
					if !oneColor(k, h, f) || !slices.IsSorted(h) {
						t.Fatalf("k=%d r=%d n=%d seed=%d: %v is not homogeneous", k, r, n, seed, h)
					}
					if len(h) < Bound(k, r, n) {
						t.Fatalf("k=%d r=%d n=%d seed=%d: size %d is below %d", k, r, n, seed, len(h), Bound(k, r, n))
					}
				}
			}
		}
	}
}

// TestSmall checks the bound for all colorings with two colors of the pairs of at most 6 points and of the triples of
// 5 points.
func TestSmall(t *testing.T) {
	check := func(k, n int, sets [][]int) {
		for code := 0; code < 1<<len(sets); code++ {
			f := func(x []int) int {
				i := slices.IndexFunc(sets, func(s []int) bool { return slices.Equal(s, x) })
				return code >> i & 1
			}
			h := Homogeneous(k, 2, Points(n), f)
			if !oneColor(k, h, f) || len(h) < Bound(k, 2, n) {
				t.Fatalf("k=%d n=%d code=%d: %v", k, n, code, h)
			}
		}
	}
	for n := 2; n <= 6; n++ {
		check(2, n, subsets(2, Points(n)))
	}
	check(3, 5, subsets(3, Points(5)))
}

func subsets(k int, p []int) [][]int {
	if k == 0 {
		return [][]int{{}}
	}
	var all [][]int
	for i, a := range p {
		for _, x := range subsets(k-1, p[i+1:]) {
			all = append(all, append([]int{a}, x...))
		}
	}
	return all
}

// TestPrimes checks the example of Section 10.9 with the colors "the sum is prime" and "the sum is not prime".
func TestPrimes(t *testing.T) {
	f := func(x []int) int {
		s := x[0] + x[1]
		if s < 2 {
			return 0
		}
		for d := 2; d*d <= s; d++ {
			if s%d == 0 {
				return 0
			}
		}
		return 1
	}
	if h := Homogeneous(2, 2, Points(10), f); !slices.Equal(h, []int{0, 1, 9}) {
		t.Errorf("found %v", h)
	}
	if h := Largest(2, Points(10), f); !slices.Equal(h, []int{1, 3, 5, 7, 9}) {
		t.Errorf("largest %v", h)
	}
}

// TestLog checks the closed form of the bound for pairs and two colors.
func TestLog(t *testing.T) {
	for m, log := 1, 0; m < 5000; m++ {
		if m >= 2<<log {
			log++
		}
		if s := Steps(2, 2, m); s != log+1 {
			t.Fatalf("m = %d: %d steps, want %d", m, s, log+1)
		}
	}
}

// TestTable checks the table of Section 10.9: random colorings with two colors, for the seeds 1 to 20.
func TestTable(t *testing.T) {
	type row struct{ bound, low, high, sum int }
	want := map[int][2]row{
		10:    {{3, 3, 5, 76}, {3, 3, 4, 74}},
		100:   {{4, 5, 8, 119}, {3, 3, 5, 87}},
		1000:  {{6, 6, 10, 163}, {3, 4, 5, 83}},
		10000: {{8, 8, 12, 197}, {3, 4, 5, 86}},
	}
	for n, w := range want {
		for i, k := range []int{2, 3} {
			got := row{Bound(k, 2, n), n, 0, 0}
			for seed := uint64(1); seed <= 20; seed++ {
				s := len(Homogeneous(k, 2, Points(n), Random(seed, 2)))
				got.low, got.high, got.sum = min(got.low, s), max(got.high, s), got.sum+s
			}
			if got != w[i] {
				t.Errorf("n=%d, k=%d: %v, want %v", n, k, got, w[i])
			}
		}
	}
}

// TestSixty checks the exercise with 20 random colorings of the pairs of 60 points.
func TestSixty(t *testing.T) {
	found := map[int]int{}
	largest := map[int]int{}
	for seed := uint64(1); seed <= 20; seed++ {
		f := Random(seed, 2)
		found[len(Homogeneous(2, 2, Points(60), f))]++
		largest[len(Largest(2, Points(60), f))]++
	}
	if !maps.Equal(found, map[int]int{4: 2, 5: 7, 6: 11}) || !maps.Equal(largest, map[int]int{8: 18, 9: 2}) {
		t.Errorf("found %v, largest %v", found, largest)
	}
	if b := Bound(2, 2, 60); b != 4 {
		t.Errorf("bound %d", b)
	}
}

// TestFour checks from how many points on the bounds prove a homogeneous set with s points.
func TestFour(t *testing.T) {
	for _, w := range []struct{ k, s, m int }{{2, 3, 8}, {2, 4, 32}, {2, 5, 128}, {3, 4, 32769}} {
		if Bound(w.k, 2, w.m) != w.s || Bound(w.k, 2, w.m-1) >= w.s {
			t.Errorf("k=%d: size %d does not start at m=%d", w.k, w.s, w.m)
		}
	}
}
