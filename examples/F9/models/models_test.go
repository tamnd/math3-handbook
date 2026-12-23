package models

import (
	"fmt"
	"testing"

	"github.com/tamnd/math3-handbook/examples/F3/hfset"
)

const v4 = 65535 // the code of V_4, the set with the members 0, ..., 15

// TestOpening checks the numbers of Section 1.1: 16 sets, 136 pairs, 10 of them inside.
func TestOpening(t *testing.T) {
	if hfset.Stage(4).Uint64() != v4 || hfset.Size(v4) != 16 {
		t.Fatal("V_4 does not have 16 members")
	}
	if in, all := PairsInside(4); in != 10 || all != 136 {
		t.Fatalf("pairs in V_4: %d of %d", in, all)
	}
}

// TestTransitiveSubsets checks the counts 2, 3, 6 and 4131 for V_1 to V_4.
func TestTransitiveSubsets(t *testing.T) {
	for n, want := range []int{1, 2, 3, 6, 4131} {
		if got := len(TransitiveSubsets(n)); got != want {
			t.Errorf("V_%d has %d transitive subsets, want %d", n, got, want)
		}
	}
	if got := fmt.Sprint(TransitiveSubsets(3)); got != "[0 1 3 7 11 15]" {
		t.Errorf("transitive subsets of V_3: %s", got)
	}
}

// row writes the axioms of m as a string of 0 and 1.
func row(m uint64) string {
	s := ""
	for _, b := range Axioms(m) {
		if b {
			s += "1"
		} else {
			s += "0"
		}
	}
	return s
}

// TestTable checks the table of Section 1.9 and the column of V_4 in Section 1.3.
func TestTable(t *testing.T) {
	want := map[uint64]string{
		1:  "111010101", // {0}
		3:  "111010001", // 2 = {0, 1}
		7:  "111010000", // {0, 1, {1}}
		11: "110010001", // 3 = {0, 1, 2}
		15: "111010000", // V_3
		v4: "111010000", // V_4
	}
	for m, w := range want {
		if got := row(m); got != w {
			t.Errorf("model %d: got %s, want %s", m, got, w)
		}
	}
}

// TestFormulas checks the bounded formulas on all 16 members of V_4, in V_4 and in the least transitive set around
// each member: a bounded formula must have the same value in both.
func TestFormulas(t *testing.T) {
	want := map[string]string{"pair": "[2 4 10 12]", "natural": "[0 1 3 11]"}
	for name, f := range map[string]Formula{"pair": OrderedPair(), "natural": NaturalNumber()} {
		free := Z
		if name == "natural" {
			free = X
		}
		var got []uint64
		for c := uint64(0); c < 16; c++ {
			vals := [2]bool{}
			for i, m := range []uint64{v4, hfset.Closure(c) | 1<<c} {
				a, steps := make([]uint64, NumVars), 0
				a[free] = c
				vals[i] = Eval(m, f, a, &steps)
			}
			if vals[0] != vals[1] {
				t.Errorf("%s is not absolute at %d", name, c)
			}
			if vals[0] {
				got = append(got, c)
			}
		}
		if fmt.Sprint(got) != want[name] {
			t.Errorf("%s: %v, want %s", name, got, want[name])
		}
	}
}

// TestLookEqual checks the example of Section 1.2: M = {0, 1, {0, 2}} has the code 2^0 + 2^1 + 2^9, and
// extensionality is false in it. With 2 added it is true.
func TestLookEqual(t *testing.T) {
	m := uint64(1 | 1<<1 | 1<<9)
	if Holds(m, Extensionality()) || hfset.IsTransitive(m) {
		t.Error("extensionality should be false in {0, 1, {0, 2}}")
	}
	if m |= 1 << 3; !Holds(m, Extensionality()) || !hfset.IsTransitive(m) {
		t.Error("extensionality should be true in {0, 1, 2, {0, 2}}")
	}
}

// TestFiniteModels checks the proposition of Section 1.9 on the nonempty transitive subsets of V_4, the slow
// sentences on every eighth of them. It counts how often separation and union are true in the 4130 models.
func TestFiniteModels(t *testing.T) {
	separation, union := 0, 0
	for i, m := range TransitiveSubsets(4)[1:] {
		if Replacement(m) != (m == 1) {
			t.Fatalf("model %d: replacement is wrong", m)
		}
		if i%8 == 0 && (!Holds(m, Extensionality()) || !Holds(m, Foundation())) {
			t.Fatalf("model %d: extensionality or foundation is false", m)
		}
		if i%8 == 0 && (Holds(m, Pairing()) || Holds(m, PowerSet()) || Holds(m, Infinity())) {
			t.Fatalf("model %d: pairing, power set or infinity is true", m)
		}
		if Separation(m) {
			separation++
		}
		if Holds(m, Union()) {
			union++
		}
	}
	if separation != 91 || union != 4126 {
		t.Errorf("separation is true in %d models and union in %d", separation, union)
	}
}

// TestSmall checks the counts of the exercise on the models with at most 6 members.
func TestSmall(t *testing.T) {
	bySize := make([]int, 7)
	count := make([]int, len(AxiomNames))
	kinds := map[string]int{}
	n := 0
	for _, m := range TransitiveSubsets(4)[1:] {
		if hfset.Size(m) > 6 {
			continue
		}
		n++
		bySize[hfset.Size(m)]++
		kinds[row(m)]++
		for i, b := range Axioms(m) {
			if b {
				count[i]++
			}
		}
	}
	got := fmt.Sprint(n, bySize, count, kinds)
	if want := "111 [0 1 1 2 9 24 74] [111 111 15 0 107 0 1 0 6] map[110000000:2 110010000:90 110010001:4 " +
		"111000000:2 111010000:11 111010001:1 111010101:1]"; got != want {
		t.Errorf("got %s, want %s", got, want)
	}
}

// TestSteps counts the atomic formulas that two tests of "z is an ordered pair" look at, for all 16 members of V_4.
func TestSteps(t *testing.T) {
	bounded, unbounded := 0, 0
	for c := uint64(0); c < 16; c++ {
		a := make([]uint64, NumVars)
		a[Z] = c
		b := Eval(v4, OrderedPair(), a, &bounded)
		a[Z] = c
		if Eval(v4, OrderedPairUnbounded(), a, &unbounded) != b {
			t.Errorf("the two formulas differ at %d", c)
		}
	}
	if bounded != 1251 || unbounded != 8850 {
		t.Errorf("steps: %d and %d", bounded, unbounded)
	}
}
