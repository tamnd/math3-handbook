package filter

import (
	"math/bits"
	"testing"
)

func TestCounts(t *testing.T) {
	for n := 0; n <= MaxN; n++ {
		fs := Filters(n)
		if len(fs) != 1<<n-1 {
			t.Errorf("n = %d: %d filters, want %d", n, len(fs), 1<<n-1)
		}
		us := Ultrafilters(n)
		if len(us) != n {
			t.Errorf("n = %d: %d ultrafilters, want %d", n, len(us), n)
		}
		for _, f := range fs {
			if Principal(n, Kernel(n, f)) != f {
				t.Errorf("n = %d: filter %b is not principal", n, f)
			}
		}
		for _, u := range us {
			if k := Kernel(n, u); bits.OnesCount(k) != 1 {
				t.Errorf("n = %d: ultrafilter %b has kernel %b", n, u, k)
			}
		}
	}
}

func TestExamples(t *testing.T) {
	// On {0, 1, 2}: the principal filter of {0, 1} has 2 members and is
	// not an ultrafilter; that of {2} has 4 members and is one.
	f := Principal(3, 0b011)
	if !IsFilter(3, f) || IsUltra(3, f) || Size(f) != 2 {
		t.Errorf("principal filter of {0, 1}: %b", f)
	}
	u := Principal(3, 0b100)
	if !IsUltra(3, u) || Size(u) != 4 {
		t.Errorf("principal filter of {2}: %b", u)
	}
	// The nonempty subsets of {0, 1} are not closed under intersection.
	var ne Family
	for a := uint(1); a < 4; a++ {
		ne |= 1 << a
	}
	if IsFilter(2, ne) {
		t.Errorf("the nonempty subsets of {0, 1} form no filter")
	}
	// {S} alone is the least filter, the principal filter of S.
	if !IsFilter(3, 1<<7) || Principal(3, 7) != 1<<7 {
		t.Errorf("{S} is a filter")
	}
}
