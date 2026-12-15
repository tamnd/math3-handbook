package subsetsum

import (
	"math/rand"
	"testing"
)

// randomTwoDigit returns ten different numbers from 10 to 99.
func randomTwoDigit(r *rand.Rand) []int {
	p := r.Perm(90)[:10]
	out := make([]int, 10)
	for i, x := range p {
		out[i] = x + 10
	}
	return out
}

// TestIMO1972 runs the search on random sets of ten two-digit numbers. It always finds two disjoint nonempty
// subsets with the same sum, after at most 937 subsets, since the sums lie between 10 and 945.
func TestIMO1972(t *testing.T) {
	r := rand.New(rand.NewSource(1972))
	most := 0
	for trial := 0; trial < 5000; trial++ {
		nums := randomTwoDigit(r)
		a, b, looked, ok := EqualSums(nums)
		if !ok {
			t.Fatalf("%v: no equal sums", nums)
		}
		if a == 0 || b == 0 || a&b != 0 || Sum(nums, a) != Sum(nums, b) {
			t.Fatalf("%v: bad pair %v %v", nums, Members(nums, a), Members(nums, b))
		}
		if looked > 937 {
			t.Fatalf("%v: looked at %d subsets", nums, looked)
		}
		most = max(most, looked)
	}
	if most != 144 { // the text quotes this number
		t.Fatalf("the most subsets looked at in 5000 trials: %d, the text says 144", most)
	}
}

// TestDistinct checks a set of eight two-digit numbers whose 255 nonempty subsets have different sums, so the
// count of the pigeonhole argument cannot be lowered to eight numbers.
func TestDistinct(t *testing.T) {
	nums := []int{99, 98, 97, 95, 92, 86, 75, 55}
	if _, _, looked, ok := EqualSums(nums); ok || looked != 255 {
		t.Fatalf("expected all 255 sums to differ, got ok=%v after %d", ok, looked)
	}
}

// TestText checks the example of the text: the set of the opening figure.
func TestText(t *testing.T) {
	nums := []int{12, 23, 31, 38, 45, 57, 64, 71, 86, 99}
	a, b, looked, ok := EqualSums(nums)
	if !ok || a != 1|1<<4 || b != 1<<5 || looked != 32 {
		t.Fatalf("got %v and %v after %d subsets", Members(nums, a), Members(nums, b), looked)
	}
	// 12 + 45 = 57: the subset {12, 45} is mask 17, and {57} is mask 32.
}
