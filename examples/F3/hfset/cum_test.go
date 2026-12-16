package hfset_test

import (
	"math/bits"
	"testing"

	"github.com/tamnd/math3-handbook/examples/F3/hfset"
	"github.com/tamnd/math3-handbook/examples/F3/wf"
)

// tower[n] is |V_n|: tower[0] = 0 and tower[n+1] = 2^tower[n].
var tower = []uint64{0, 1, 2, 4, 16, 65536}

// TestStageSizes checks |V_n| for n <= 5, and that V_n consists of the codes below |V_n|.
func TestStageSizes(t *testing.T) {
	for n := 0; n <= 5; n++ {
		v := hfset.StageCodes(n)
		if uint64(len(v)) != tower[n] {
			t.Fatalf("|V_%d| = %d, want %d", n, len(v), tower[n])
		}
		for i, c := range v {
			if c != uint64(i) {
				t.Fatalf("V_%d: member %d has code %d", n, i, c)
			}
		}
	}
	if len(hfset.StageCodes(5)) != 65536 {
		t.Fatal("|V_5| is not 65536")
	}
	for n := 0; n <= 4; n++ {
		var code uint64
		for _, c := range hfset.StageCodes(n) {
			code |= 1 << c
		}
		if hfset.Stage(n).Uint64() != code {
			t.Fatalf("StageCodes(%d) and Stage(%d) disagree", n, n)
		}
	}
}

// TestStagesTransitive checks that each V_n is transitive and that V_n is a subset of V_(n+1).
func TestStagesTransitive(t *testing.T) {
	for n := 0; n <= 4; n++ {
		if !hfset.IsTransitive(hfset.Stage(n).Uint64()) {
			t.Fatalf("V_%d is not transitive", n)
		}
	}
	for n := 0; n < 4; n++ {
		if a, b := hfset.Stage(n).Uint64(), hfset.Stage(n+1).Uint64(); a&^b != 0 {
			t.Fatalf("V_%d is not a subset of V_%d", n, n+1)
		}
	}
}

// TestRank checks that rank(c) is at most the bit length of c, and that c is a subset of V_rank(c) and of no
// smaller stage, for all codes below 65536.
func TestRank(t *testing.T) {
	for c := uint64(0); c < 65536; c++ {
		r := hfset.Rank(c)
		if r > bits.Len64(c) {
			t.Fatalf("rank(%d) = %d is above the bit length %d", c, r, bits.Len64(c))
		}
		// x ⊆ V_n exactly when each member code is below tower[n].
		if uint64(bits.Len64(c)) > tower[r] {
			t.Fatalf("%d is not a subset of V_%d", c, r)
		}
		if r > 0 && uint64(bits.Len64(c)) <= tower[r-1] {
			t.Fatalf("%d is a subset of V_%d", c, r-1)
		}
	}
}

// TestClosure checks that the transitive closure is transitive, includes x, and is the union of x and the closures
// of the members of x, for all codes below 16384.
func TestClosure(t *testing.T) {
	for c := uint64(0); c < 16384; c++ {
		tc := hfset.Closure(c)
		if !hfset.IsTransitive(tc) || c&^tc != 0 {
			t.Fatalf("Closure(%d) = %d is not a transitive superset", c, tc)
		}
		want := c
		for _, y := range hfset.Members(c) {
			want |= hfset.Closure(y)
		}
		if tc != want {
			t.Fatalf("Closure(%d) = %d, want %d", c, tc, want)
		}
		if hfset.IsTransitive(c) && tc != c {
			t.Fatalf("%d is transitive but Closure gives %d", c, tc)
		}
	}
}

// TestRankAgreesWithWf checks Rank against wf.Rank of Chapter 4, on the membership relation of a transitive closure.
func TestRankAgreesWithWf(t *testing.T) {
	for c := uint64(0); c < 4096; c++ {
		r, ms := wf.MemberRel(hfset.Closure(c))
		ranks, err := wf.Rank(r)
		if err != nil {
			t.Fatal(err)
		}
		for i, m := range ms {
			if ranks[i] != hfset.Rank(m) {
				t.Fatalf("code %d: wf gives %d, Rank gives %d", m, ranks[i], hfset.Rank(m))
			}
		}
	}
}
