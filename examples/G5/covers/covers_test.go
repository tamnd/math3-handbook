package covers

import (
	"math/big"
	"testing"
)

// The numbers of subgroups of index 1 to 10 in F_2 (Hall 1949).
var hall = []int64{1, 3, 13, 71, 461, 3447, 29093, 273343, 2829325, 31998903}

func TestHallCounts(t *testing.T) {
	s := HallCounts(len(hall))
	for i, want := range hall {
		if s[i].Cmp(big.NewInt(want)) != 0 {
			t.Fatalf("s_%d = %v, want %d", i+1, s[i], want)
		}
	}
}

// TestHall checks t_n = (n - 1)! s_n for n <= 5, so that alg:covr-hall and
// the first step of alg:covr-transitive agree.
func TestHall(t *testing.T) {
	s := HallCounts(5)
	fact := int64(1)
	for n := 1; n <= 5; n++ {
		if n > 1 {
			fact *= int64(n - 1)
		}
		want := fact * s[n-1].Int64()
		if got := TransitivePairs(n); int64(got) != want {
			t.Fatalf("t_%d = %d, want (n - 1)! s_n = %d", n, got, want)
		}
	}
}

func TestCoverClasses(t *testing.T) {
	want := []int{1, 3, 7, 26, 97}
	for n := 1; n <= 5; n++ {
		if got := CoverClasses(n); got != want[n-1] {
			t.Fatalf("c_%d = %d, want %d", n, got, want[n-1])
		}
	}
}

func fold(t *testing.T, words ...string) *Graph {
	t.Helper()
	g, err := Fold(2, words...)
	if err != nil {
		t.Fatal(err)
	}
	return g
}

// The test of the plan: a^2 lies in <a^2, b> and ab does not.
func TestFoldPlan(t *testing.T) {
	g := fold(t, "aa", "b")
	if !g.Contains("aa") || g.Contains("ab") {
		t.Fatalf("membership in <a^2, b> is wrong")
	}
	if _, ok := g.Index(); ok {
		t.Fatalf("<a^2, b> should have infinite index")
	}
}

// ex:covr-folding: two folds, index 2, rank 3.
func TestFoldExample(t *testing.T) {
	g := fold(t, "aa", "b", "abA")
	if g.Folds != 2 || g.V != 2 {
		t.Fatalf("got %d folds and %d vertices, want 2 and 2", g.Folds, g.V)
	}
	if n, ok := g.Index(); !ok || n != 2 {
		t.Fatalf("index %d %v, want 2", n, ok)
	}
	if g.Rank() != 3 {
		t.Fatalf("rank %d, want 3", g.Rank())
	}
	if !g.Contains("aa") || g.Contains("ab") || !g.Contains("aAb") || !g.Contains("baab") {
		t.Fatalf("membership is wrong")
	}
}

// exr:covr-fold-compute.
func TestFoldExercise(t *testing.T) {
	cases := []struct {
		words []string
		index int // 0 for infinite index
		abab  bool
	}{
		{[]string{"aa", "bb", "ab"}, 2, true},
		{[]string{"abA", "b"}, 0, false},
		{[]string{"aaa", "b", "abA", "aabAA"}, 3, false},
	}
	for _, c := range cases {
		g := fold(t, c.words...)
		n, ok := g.Index()
		if (c.index == 0) == ok || (ok && n != c.index) {
			t.Fatalf("%v: index %d %v, want %d", c.words, n, ok, c.index)
		}
		if g.Contains("abab") != c.abab {
			t.Fatalf("%v: abab membership %v, want %v", c.words, !c.abab, c.abab)
		}
		for _, w := range c.words {
			if !g.Contains(w) {
				t.Fatalf("%v: the generator %s is not in the subgroup", c.words, w)
			}
		}
	}
}

// The chk:covr-graphs check: <ab, ba> is folded already, a^2 is not in it,
// and the index is infinite.
func TestFoldCheck(t *testing.T) {
	g := fold(t, "ab", "ba")
	if g.Folds != 0 || g.Contains("aa") {
		t.Fatalf("got %d folds, a^2 in H = %v", g.Folds, g.Contains("aa"))
	}
	if _, ok := g.Index(); ok {
		t.Fatalf("the index should be infinite")
	}
}

func TestBadLetter(t *testing.T) {
	if _, err := Fold(2, "ac"); err == nil {
		t.Fatalf("Fold accepted the letter c in F_2")
	}
}
