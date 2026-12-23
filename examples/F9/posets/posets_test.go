package posets

import (
	"fmt"
	"reflect"
	"sort"
	"testing"
)

// three is the poset with the conditions 0 = 1, 1 = a and 2 = b, where a and b are incompatible.
func three() Poset {
	return New(3, func(q, p int) bool { return q == p || p == 0 })
}

// tree is the binary tree of height 2 upside down. Node 1 is the root, and node n has the children 2n and 2n+1.
// Condition c is the node c+1.
func tree() Poset {
	return New(7, func(q, p int) bool {
		for q, p = q+1, p+1; q > p; q /= 2 {
		}
		return q == p
	})
}

// TestTable checks the table of Section 4.9 and the numbers 9, 35, 8, 16 and 154 of the chapter.
func TestTable(t *testing.T) {
	rows := []struct {
		name                              string
		P                                 Poset
		size, all, maximal, regular, atom int
	}{
		{"1, a, b", three(), 3, 5, 2, 4, 2},
		{"Fn(1, 3)", FnPoset(1, 3), 4, 9, 2, 8, 3},
		{"tree of height 2", tree(), 7, 26, 5, 16, 4},
		{"Fn(2, 2)", FnPoset(2, 2), 9, 35, 8, 16, 4},
		{"Fn(3, 2)", FnPoset(3, 2), 27, 2089, 154, 256, 8},
	}
	for _, r := range rows {
		all, maximal := r.P.CountAntichains()
		ro := r.P.RegularOpen()
		got := []int{r.P.Len(), all, len(maximal), len(ro), len(Atoms(ro))}
		want := []int{r.size, r.all, r.maximal, r.regular, r.atom}
		if !reflect.DeepEqual(got, want) {
			t.Errorf("%s: got %v, want %v", r.name, got, want)
		}
	}
}

// TestMaximal checks the maximal antichains of Fn(2, 2) and the sizes for Fn(3, 2).
func TestMaximal(t *testing.T) {
	want := map[string]bool{"[]": true, "[0 1]": true, "[.0 .1]": true, "[0 10 11]": true, "[00 01 1]": true,
		"[.0 01 11]": true, "[.1 00 10]": true, "[00 01 10 11]": true}
	P := FnPoset(2, 2)
	n := 0
	P.Antichains(func(a uint64, maximal bool) {
		if !maximal {
			return
		}
		n++
		var s []string
		for p := 0; p < P.Len(); p++ {
			if a>>p&1 == 1 {
				s = append(s, Decode(p, 2).String())
			}
		}
		sort.Strings(s)
		if !want[fmt.Sprint(s)] {
			t.Errorf("maximal antichain %v is not in the list", s)
		}
	})
	if n != len(want) {
		t.Errorf("%d maximal antichains, want %d", n, len(want))
	}
	_, sizes := FnPoset(3, 2).CountAntichains()
	count := map[int]int{}
	for _, s := range sizes {
		count[s]++
	}
	if w := (map[int]int{1: 1, 2: 3, 3: 12, 4: 33, 5: 50, 6: 42, 7: 12, 8: 1}); !reflect.DeepEqual(count, w) {
		t.Errorf("sizes for Fn(3, 2): %v", count)
	}
}

// TestRun checks the run for the five demands of Section 4.3.
func TestRun(t *testing.T) {
	run := Generic(nil, FiveDemands)
	var got []string
	for i, p := range run {
		got = append(got, p.String())
		if i > 0 && (!p.Extends(run[i-1]) || !FiveDemands[i-1].Has(p)) {
			t.Errorf("step %d: %v", i, p)
		}
	}
	want := []string{"", "...0", "...0.1", "1100.1", "1100.1", "110001"}
	if !reflect.DeepEqual(got, want) {
		t.Errorf("run %q, want %q", got, want)
	}
}

// TestRegular compares the list of the regular open sets with the definition: the open sets U with not not U = U.
func TestRegular(t *testing.T) {
	for name, P := range map[string]Poset{"three": three(), "Fn(2, 2)": FnPoset(2, 2), "tree": tree(),
		"chain": New(3, func(q, p int) bool { return q >= p })} {
		not := func(u uint64) uint64 {
			var m uint64
			for q := range P.Down {
				if P.Down[q]&u == 0 {
					m |= 1 << q
				}
			}
			return m
		}
		var want []uint64
		for u := uint64(0); u <= P.All(); u++ {
			open := true
			for p := range P.Down {
				if u>>p&1 == 1 && P.Down[p]&^u != 0 {
					open = false
				}
			}
			if open && not(not(u)) == u {
				want = append(want, u)
			}
		}
		if got := P.RegularOpen(); !reflect.DeepEqual(got, want) {
			t.Errorf("%s: got %v, want %v", name, got, want)
		}
		for p := range P.Down {
			if got, want := P.E(p), not(not(P.Down[p])); got != want {
				t.Errorf("%s: e(%d) = %b, want %b", name, p, got, want)
			}
		}
	}
}

// TestGenericFilters checks that a finite poset has one generic filter for each atom of its completion.
func TestGenericFilters(t *testing.T) {
	for name, r := range map[string]struct {
		P    Poset
		want int
	}{"three": {three(), 2}, "Fn(1, 3)": {FnPoset(1, 3), 3}, "tree": {tree(), 4}, "Fn(2, 2)": {FnPoset(2, 2), 4}} {
		if got := len(r.P.GenericFilters()); got != r.want {
			t.Errorf("%s: %d generic filters, want %d", name, got, r.want)
		}
	}
	filters := 0
	P := FnPoset(2, 2)
	for g := uint64(0); g <= P.All(); g++ {
		if P.Filter(g) {
			filters++
		}
	}
	if filters != 9 {
		t.Errorf("%d filters on Fn(2, 2), want 9", filters)
	}
}
