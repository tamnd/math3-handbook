package lebesgue

import (
	"math/rand/v2"
	"reflect"
	"testing"
)

// The cover of Example 6.4: triple points (1/3, 1/2) and (2/3, 1/2), order 2, groups 1, 2, 1, 0.
func TestFourSets(t *testing.T) {
	c := FourSets()
	if !c.Valid() {
		t.Fatal("the four rectangles should meet the face condition")
	}
	if got, want := c.TriplePoints(), [][2]int{{2, 3}, {4, 3}}; !reflect.DeepEqual(got, want) {
		t.Errorf("triple points %v, want %v", got, want)
	}
	if got := c.Order(); got != 2 {
		t.Errorf("order %d, want 2", got)
	}
	if got, want := c.Groups(), []int{1, 2, 1, 0}; !reflect.DeepEqual(got, want) {
		t.Errorf("groups %v, want %v", got, want)
	}
	if got, want := c.Members(4, 3), []int{0, 1, 3}; !reflect.DeepEqual(got, want) {
		t.Errorf("members at (2/3, 1/2): %v, want %v", got, want)
	}
}

// The point t = (6/11, 2/11, 3/11) goes to (2/3, 1/2), which lies in a member of each group.
func TestFourSetsPoint(t *testing.T) {
	c := FourSets()
	in := c.groupsAt(6-2, 6-3, 6, c.Groups())
	if !in[0] || !in[1] || !in[2] {
		t.Errorf("groups at psi(6/11, 2/11, 3/11): %v, want all three", in)
	}
}

// With 12 parts on each side, exactly one small triangle has all three labels (the figure of Section 6.4).
func TestFourSetsLabelling(t *testing.T) {
	c := FourSets()
	if got := len(c.FullyLabelled(12)); got != 1 {
		t.Errorf("%d fully labelled triangles, want 1", got)
	}
}

// A cover whose only colour meets all faces is not valid.
func TestInvalid(t *testing.T) {
	if New(3, 1).Valid() {
		t.Error("one colour on the whole square should fail the face condition")
	}
}

// On 1000 random valid covers, a triple point exists (Lebesgue's covering theorem), each vertex of the subdivision
// gets a label (the KKM condition), and the number of fully labelled triangles is odd (Sperner's lemma).
func TestRandomCovers(t *testing.T) {
	r := rand.New(rand.NewPCG(2027, 6))
	minTriple, minFull, maxFull := -1, -1, 0
	for trial := 0; trial < 1000; trial++ {
		n, k := 2+r.IntN(9), 4+r.IntN(5)
		c := RandomCover(n, k, r)
		if !c.Valid() {
			t.Fatalf("trial %d: RandomCover gave an invalid cover", trial)
		}
		tp := len(c.TriplePoints())
		if tp == 0 || c.Order() < 2 {
			t.Fatalf("trial %d: no triple point", trial)
		}
		m := 24
		for a := 0; a <= m; a++ {
			for b := 0; a+b <= m; b++ {
				if c.Label(a, b, m) < 0 {
					t.Fatalf("trial %d: vertex (%d, %d) has no label", trial, a, b)
				}
			}
		}
		full := len(c.FullyLabelled(m))
		if full%2 != 1 {
			t.Fatalf("trial %d: %d fully labelled triangles, not odd", trial, full)
		}
		if minTriple < 0 || tp < minTriple {
			minTriple = tp
		}
		if minFull < 0 || full < minFull {
			minFull = full
		}
		maxFull = max(maxFull, full)
	}
	t.Logf("least number of triple points %d; fully labelled triangles from %d to %d", minTriple, minFull, maxFull)
}
