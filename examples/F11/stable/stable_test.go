package stable

import (
	"slices"
	"testing"
)

// Exercise exr:freu-stable-table: the ends 2n - 2 of the ranges for 1 <= n <= 7.
func TestRanges(t *testing.T) {
	var got []int
	for n := 1; n <= 7; n++ {
		got = append(got, RangeEnd(n))
	}
	t.Logf("ends of the ranges for n = 1, ..., 7: %v", got)
	if want := []int{0, 2, 4, 6, 8, 10, 12}; !slices.Equal(got, want) {
		t.Errorf("ends of the ranges: %v, want %v", got, want)
	}
}

// Exercise exr:freu-stable-table: 2 + 4 + 6 + 7 = 19 places in the range where the table has both groups, and the
// groups agree at each of them.
func TestStablePlaces(t *testing.T) {
	places, agree := StablePlaces()
	t.Logf("%d places in the stable range: %v", len(places), places)
	if len(places) != 19 || !agree {
		t.Errorf("stable places: %d, agree %v; want 19, true", len(places), agree)
	}
}

// Section sec:freu-opening and the stems 0 to 2 of sec:freu-known: the change places along each stem, and the
// groups of the stems 0, 1 and 2 at n = s + 2.
func TestChanges(t *testing.T) {
	want := map[int][]int{0: nil, 1: {1, 2}, 2: {1}, 3: {1, 2, 3, 4}, 4: {1, 2, 3}, 5: {1}, 6: {1}}
	for s := 0; s <= 6; s++ {
		got := Changes(s)
		t.Logf("stem %d changes at n = %v", s, got)
		if !slices.Equal(got, want[s]) {
			t.Errorf("stem %d: changes at %v, want %v", s, got, want[s])
		}
		for _, n := range got {
			if n+s <= RangeEnd(n) {
				t.Errorf("stem %d changes at n = %d inside the stable range", s, n)
			}
		}
	}
	for s, g := range []string{"Z", "Z/2", "Z/2"} {
		if h, _ := Group(s+2, 2*s+2); h != g {
			t.Errorf("stable stem %d: %q, want %q", s, h, g)
		}
	}
}

// The diagonal holds Z, and the groups below it are 0, as part 2 of thm:freu-spheres and exr:freu-below prove for
// types.
func TestDiagonal(t *testing.T) {
	for n := 1; n <= MaxN; n++ {
		for k := 1; k <= MaxK; k++ {
			g, _ := Group(n, k)
			if k == n && g != "Z" || k < n && g != "0" {
				t.Errorf("pi_%d(S^%d) = %q", k, n, g)
			}
		}
	}
}
