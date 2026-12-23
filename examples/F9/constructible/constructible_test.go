package constructible

import (
	"math/bits"
	"reflect"
	"testing"

	"github.com/tamnd/math3-handbook/examples/F3/hfset"
)

var v3 = FromCodes(hfset.StageCodes(3)) // the elements 0, 1, {1}, 2 with the codes 0, 1, 2, 3

// The sizes of L_0 to L_5 in Section 2.3.
func TestStageSizes(t *testing.T) {
	if got, want := StageSizes(5), []int{0, 1, 2, 4, 16, 65536}; !reflect.DeepEqual(got, want) {
		t.Errorf("sizes %v, want %v", got, want)
	}
	for n := 0; n <= 4; n++ { // the same numbers as for V_n
		if got, want := StageSizes(n)[n], len(hfset.StageCodes(n)); got != want {
			t.Errorf("L_%d has %d elements, V_%d has %d", n, got, n, want)
		}
	}
}

// The numbers of transitive sets with 0 to 6 elements in Section 2.9, and proposition prop:cstr-def-finite for each
// of them: all subsets are definable without parameters, with two variables.
func TestFullSets(t *testing.T) {
	want := []int{1, 1, 1, 2, 9, 88, 1802}
	for n, w := range want {
		sets := FullSets(n)
		if len(sets) != w {
			t.Errorf("%d transitive sets with %d elements, want %d", len(sets), n, w)
		}
		for _, s := range sets {
			if got := len(s.Def(2)); got != 1<<n {
				t.Fatalf("%v has %d definable subsets, want %d", s, got, 1<<n)
			}
		}
	}
}

// The set {0, {1}} is not transitive, and only two of its four subsets are definable without parameters.
func TestNotTransitive(t *testing.T) {
	s := FromCodes([]uint64{0, 2})
	if got, want := s.Def(2), []uint64{0, 3}; !reflect.DeepEqual(got, want) {
		t.Errorf("definable subsets %v, want %v", got, want)
	}
	if got := s.Census(); got != [4]int{2, 0, 0, 2} {
		t.Errorf("census %v", got)
	}
}

// For a finite structure the definable subsets are the unions of orbits. With as many variables as elements the
// refinement finds them: all subsets are definable exactly when the structure is rigid.
func TestRigid(t *testing.T) {
	for m := uint64(0); m < 1<<16; m++ {
		if n := bits.OnesCount64(m); n <= 3 {
			s := FromCodes(hfset.Members(m))
			if got := len(s.Def(3)) == 1<<n; got != s.Rigid() {
				t.Fatalf("code %d: all definable %v, rigid %v", m, got, s.Rigid())
			}
		}
	}
}

// The table of Section 2.9: the subsets A of V_4 with n elements, by the question if each subset of A is definable
// without parameters.
func TestSubsetsOfV4(t *testing.T) {
	var all, trans, good [7]int
	for m := uint64(0); m < 1<<16; m++ {
		n := bits.OnesCount64(m)
		if n > 6 {
			continue
		}
		all[n]++
		if hfset.Transitive(m) {
			trans[n]++
		}
		if FromCodes(hfset.Members(m)).Rigid() {
			good[n]++
		}
	}
	if want := [7]int{1, 16, 120, 560, 1820, 4368, 8008}; all != want {
		t.Errorf("subsets %v, want %v", all, want)
	}
	if want := [7]int{1, 1, 1, 2, 9, 24, 74}; trans != want {
		t.Errorf("transitive %v, want %v", trans, want)
	}
	if want := [7]int{1, 16, 32, 192, 286, 678, 981}; good != want {
		t.Errorf("all subsets definable %v, want %v", good, want)
	}
}

// The numbers of quantifiers of Sections 2.1 and 2.9.
func TestCensus(t *testing.T) {
	for _, c := range []struct {
		codes []uint64
		want  [4]int
	}{
		{[]uint64{0}, [4]int{2, 0, 0, 0}},
		{[]uint64{0, 1}, [4]int{2, 2, 0, 0}},
		{[]uint64{0, 1, 2}, [4]int{2, 6, 0, 0}},
		{[]uint64{0, 1, 3}, [4]int{2, 4, 2, 0}},
		{hfset.StageCodes(3), [4]int{2, 6, 8, 0}},
		{[]uint64{0, 1, 3, 11}, [4]int{2, 4, 10, 0}}, // the ordinal 4
		{[]uint64{0, 1, 2, 4}, [4]int{2, 4, 10, 0}},  // 0, {0}, {{0}}, {{{0}}}
	} {
		if got := FromCodes(c.codes).Census(); got != c.want {
			t.Errorf("codes %v: census %v, want %v", c.codes, got, c.want)
		}
	}
}

// Two quantifiers are enough for each subset of each of the 13 nonempty transitive sets with at most four elements.
func TestTwoQuantifiers(t *testing.T) {
	sets := 0
	for n := 1; n <= 4; n++ {
		for _, s := range FullSets(n) {
			sets++
			if c := s.Census(); c[3] != 0 {
				t.Errorf("%v: %d subsets need more than two quantifiers", s, c[3])
			}
		}
	}
	if sets != 13 {
		t.Errorf("%d sets, want 13", sets)
	}
}

// Each formula of fig:cstr-opening defines its subset of V_3 and has the least number of quantifiers.
func TestShortFormulas(t *testing.T) {
	least := v3.Quantifiers()
	fs := ShortFormulas()
	if len(fs) != 16 {
		t.Fatalf("%d formulas", len(fs))
	}
	for x, f := range fs {
		if got := v3.Defines(f); got != x {
			t.Errorf("the formula for %d defines %d", x, got)
		}
		if got := Count(f); got != least[x] {
			t.Errorf("the formula for %d has %d quantifiers, the least number is %d", x, got, least[x])
		}
	}
}

// Element x of a finite transitive set is the only one with the formula δ_x of prop:cstr-def-finite.
func TestDelta(t *testing.T) {
	for _, s := range FullSets(4) {
		for a := 0; a < s.Size(); a++ {
			if got := s.Defines(Delta(s, a, 0)); got != 1<<a {
				t.Errorf("%v: δ_%d defines %d", s, a, got)
			}
		}
	}
}
