package postquantum

import (
	"math"
	"math/rand/v2"
	"testing"
)

// TestAbortsExact checks thm:pqcs-aborts by counting: for every shift v with
// |v| <= beta, each answer in {-(gamma-beta), ..., gamma-beta} comes from
// exactly one nonce, so the accepted law is uniform and does not depend on v.
func TestAbortsExact(t *testing.T) {
	for _, p := range []AbortParams{{8, 2}, {20, 5}, {3, 0}} {
		for v := -p.Beta; v <= p.Beta; v++ {
			counts, acc := p.Counts(v)
			if acc != 2*(p.Gamma-p.Beta)+1 || len(counts) != acc {
				t.Fatalf("%v, v = %d: %d accepted, %d answers", p, v, acc, len(counts))
			}
			for z, n := range counts {
				if n != 1 || !p.Accepts(z) {
					t.Fatalf("%v, v = %d: answer %d has count %d", p, v, z, n)
				}
			}
		}
	}
}

// TestAbortsLeak checks the example of the section: without the check, the
// answer 10 comes only from the key 2, and the means of the answers are the
// shifts 2 and -1.
func TestAbortsLeak(t *testing.T) {
	g := 8
	sum := map[int]int{}
	for _, v := range []int{2, -1} {
		for y := -g; y <= g; y++ {
			sum[v] += y + v
			if y+v == 10 && v != 2 {
				t.Fatalf("answer 10 from v = %d", v)
			}
		}
	}
	if sum[2] != 2*(2*g+1) || sum[-1] != -(2*g+1) {
		t.Fatalf("sums %v", sum)
	}
}

// TestAbortsSample runs the sampler with a fixed seed. The mean number of
// tries must be near 17/13 and every answer must pass the check.
func TestAbortsSample(t *testing.T) {
	p := AbortParams{8, 2}
	rng := rand.New(rand.NewPCG(11, 6))
	const runs = 100000
	total := 0
	for i := 0; i < runs; i++ {
		v := []int{2, -1}[i%2]
		z, tries := p.Answer(v, rng)
		if !p.Accepts(z) {
			t.Fatalf("answer %d fails the check", z)
		}
		total += tries
	}
	mean := float64(total) / runs
	if math.Abs(mean-17.0/13.0) > 0.01 {
		t.Fatalf("mean tries %.4f, want about %.4f", mean, 17.0/13.0)
	}
}
