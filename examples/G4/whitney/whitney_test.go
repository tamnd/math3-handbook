package whitney

import (
	"math"
	"math/rand"
	"testing"
)

// TestPartition checks alg:pou-partition: the sum is 1 on a fine grid and each function vanishes outside its arc.
func TestPartition(t *testing.T) {
	a := ThreeArcs()
	if a.R1 <= math.Pi/3 || a.R2 >= a.W {
		t.Fatalf("bad radii %v", a)
	}
	maxErr, ok := a.Check(100000)
	if maxErr > 1e-14 {
		t.Fatalf("sum of the partition differs from 1 by %g", maxErr)
	}
	if !ok {
		t.Fatal("a function of the partition is not 0 outside its arc")
	}
	t.Logf("largest error of the sum on 100000 angles: %.2e", maxErr)
}

// TestStep checks h(t) + h(1 - t) = 1 and the values of the step outside [0, 1].
func TestStep(t *testing.T) {
	for i := -20; i <= 40; i++ {
		x := float64(i) / 20
		if math.Abs(Step(x)+Step(1-x)-1) > 1e-15 {
			t.Fatalf("h(%g) + h(%g) != 1", x, 1-x)
		}
	}
	if Step(-0.5) != 0 || Step(1.5) != 1 || Step(0.5) != 0.5 {
		t.Fatal("wrong values of the step")
	}
}

// TestDegreeFolded checks alg:pou-degree on the folded map: odd counts and signed count 1 at random values.
func TestDegreeFolded(t *testing.T) {
	rng := rand.New(rand.NewSource(4))
	seen := map[int]bool{}
	for k := 0; k < 500; k++ {
		y := rng.Float64() * 2 * math.Pi
		c, s := Count(Folded, y, 20000)
		if c%2 != 1 || s != 1 {
			t.Fatalf("value %g: %d preimages, signed %d", y, c, s)
		}
		seen[c] = true
	}
	if !seen[1] || !seen[3] {
		t.Fatalf("expected values with 1 and with 3 preimages, saw %v", seen)
	}
	t.Logf("preimage counts seen: %v", seen)
}

// TestDegreePower checks that z -> z^k has |k| preimages with signed count k.
func TestDegreePower(t *testing.T) {
	for _, k := range []int{-3, -1, 1, 2, 5} {
		c, s := Count(Power(k), 0.7, 20000)
		if c != abs(k) || s != k {
			t.Fatalf("z^%d: %d preimages, signed %d", k, c, s)
		}
	}
}

// TestTangentDirections checks that the near-tangent directions of the trefoil shrink with the tolerance.
func TestTangentDirections(t *testing.T) {
	f1 := NearTangentFraction(120, 2000, 0.1)
	f2 := NearTangentFraction(120, 2000, 0.05)
	f3 := NearTangentFraction(120, 2000, 0.025)
	// The directions near a tangent line form a band about two curves of S^2, of area about linear in tol.
	if !(f1 > f2 && f2 > f3) || f3 > 0.15 || f1/f3 < 3 {
		t.Fatalf("fractions %g %g %g do not shrink like tol", f1, f2, f3)
	}
	t.Logf("near-tangent fractions for tol 0.1, 0.05, 0.025: %.4f %.4f %.4f", f1, f2, f3)
}

// TestCrossings checks that projections of the trefoil along random directions have at least 3 crossings.
func TestCrossings(t *testing.T) {
	rng := rand.New(rand.NewSource(5))
	hist := map[int]int{}
	for k := 0; k < 200; k++ {
		a := [3]float64{rng.NormFloat64(), rng.NormFloat64(), rng.NormFloat64()}
		a = scale(a, 1/math.Sqrt(dot(a, a)))
		c := Crossings(a, 600)
		if c < 3 {
			t.Fatalf("direction %v: only %d crossings", a, c)
		}
		hist[c]++
	}
	t.Logf("crossing counts over 200 directions: %v", hist)
}

func abs(k int) int {
	if k < 0 {
		return -k
	}
	return k
}
