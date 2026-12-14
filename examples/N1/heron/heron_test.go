package heron

import (
	"math/big"
	"testing"
)

func TestHeronTwo(t *testing.T) {
	two := big.NewRat(2, 1)
	xs := Heron(two, two, 5)
	want := []string{"2/1", "3/2", "17/12", "577/408", "665857/470832"}
	for i, w := range want {
		if xs[i].String() != w {
			t.Errorf("x_%d = %s, want %s", i+1, xs[i].String(), w)
		}
	}
	for i := 1; i < len(xs); i++ {
		// x_{n+1}^2 - 2 = 1/q^2 for x_{n+1} = p/q: the defect is the square of 1 over the denominator.
		d := Defect(two, xs[i])
		q := new(big.Int).Set(xs[i].Denom())
		q.Mul(q, q)
		if d.Cmp(new(big.Rat).SetFrac(big.NewInt(1), q)) != 0 {
			t.Errorf("x_%d: x^2 - 2 = %s, want 1/%s", i+1, d.String(), q.String())
		}
		if xs[i].Cmp(xs[i-1]) >= 0 {
			t.Errorf("x_%d = %s does not decrease", i+1, xs[i].String())
		}
	}
}

func TestHeronFromBelow(t *testing.T) {
	// From x_1 = 1 < sqrt(2) the second term jumps above the root and the rest decrease.
	two := big.NewRat(2, 1)
	xs := Heron(two, big.NewRat(1, 1), 4)
	if xs[1].String() != "3/2" || xs[2].String() != "17/12" {
		t.Errorf("got %s, %s, want 3/2, 17/12", xs[1].String(), xs[2].String())
	}
	for i := 1; i < len(xs); i++ {
		if Defect(two, xs[i]).Sign() <= 0 {
			t.Errorf("x_%d is not above the root", i+1)
		}
	}
}

func TestHeronTen(t *testing.T) {
	ten := big.NewRat(10, 1)
	xs := Heron(ten, big.NewRat(3, 1), 3)
	want := []string{"3/1", "19/6", "721/228", "1039681/328776"}
	for i, w := range want {
		if xs[i].String() != w {
			t.Errorf("x_%d = %s, want %s", i+1, xs[i].String(), w)
		}
	}
}
