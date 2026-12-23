package minmax

import (
	"math"
	"testing"

	"github.com/tamnd/math3-handbook/examples/N12/perturbation"
)

const quarticGround = 1.0603620904841829

func TestRitzSmall(t *testing.T) {
	val, vec := Ritz([][]float64{{2, 1}, {1, 2}})
	if math.Abs(val[0]-1) > 1e-14 || math.Abs(val[1]-3) > 1e-14 {
		t.Fatalf("Ritz values %v, want 1 and 3", val)
	}
	if math.Abs(math.Abs(vec[0][0])-math.Sqrt(0.5)) > 1e-14 || math.Abs(vec[0][0]+vec[1][0]) > 1e-14 {
		t.Fatalf("first Ritz vector %v %v", vec[0][0], vec[1][0])
	}
}

func TestUpperDecreases(t *testing.T) {
	prev := math.Inf(1)
	for n := 1; n <= 30; n++ {
		upper, _, err := Quartic(n)
		if err != nil {
			t.Fatal(err)
		}
		if upper > prev+1e-12 {
			t.Fatalf("n = %d: upper bound %v above %v", n, upper, prev)
		}
		if upper < quarticGround-1e-12 {
			t.Fatalf("n = %d: upper bound %v below the eigenvalue", n, upper)
		}
		prev = upper
	}
}

func TestQuarticBracket(t *testing.T) {
	upper, lower, err := Quartic(40)
	if err != nil {
		t.Fatal(err)
	}
	if lower > quarticGround || upper < quarticGround {
		t.Fatalf("bounds %v and %v do not bracket %v", lower, upper, quarticGround)
	}
	if upper-lower > 1e-6 {
		t.Fatalf("bounds %v and %v differ by more than 1e-6", lower, upper)
	}
}

func TestTempleOscillator(t *testing.T) {
	// The unit vector (sqrt 3 g_0 + g_2)/2 for -d^2/dx^2 + x^2, with nu = 5
	// on the even functions: e = 2, |Ax|^2 = 7, and the bound is exactly 1.
	a, err := perturbation.Matrix(7, 1, 0)
	if err != nil {
		t.Fatal(err)
	}
	c := []float64{math.Sqrt(3) / 2, 0, 0.5}
	lower, e, err := Temple(a, c, 5)
	if err != nil {
		t.Fatal(err)
	}
	if math.Abs(e-2) > 1e-14 || math.Abs(lower-1) > 1e-14 {
		t.Fatalf("e = %v, lower = %v, want 2 and 1", e, lower)
	}
	if _, _, err := Temple(a, c, 2); err != ErrGap {
		t.Fatalf("nu = e: got %v, want ErrGap", err)
	}
}
