package limits

import (
	"math"
	"math/big"
	"testing"
)

func TestEnvelopes(t *testing.T) {
	slide, spread, spike := Envelopes(4)
	if slide.Cmp(big.NewRat(4, 1)) != 0 {
		t.Errorf("slide = %v, want 4", slide)
	}
	if spread.Cmp(big.NewRat(25, 12)) != 0 {
		t.Errorf("spread = %v, want H_4 = 25/12", spread)
	}
	if spike.Cmp(big.NewRat(77, 60)) != 0 {
		t.Errorf("spike = %v, want H_5 - 1 = 77/60", spike)
	}
}

func TestEnvelopesGrow(t *testing.T) {
	// The envelopes have infinite integrals: the cut-off integrals pass any bound.
	_, spread, spike := Envelopes(1000)
	if f, _ := spread.Float64(); f < 7 {
		t.Errorf("H_1000 = %v, want more than 7", f)
	}
	if f, _ := spike.Float64(); f < 6 {
		t.Errorf("H_1001 - 1 = %v, want more than 6", f)
	}
}

const sophomore = 1.2912859970626636 // sum of n^-n, to 16 digits

func TestSophomoreSeries(t *testing.T) {
	for n := 1; n <= 12; n++ {
		sum, tail, _ := Sophomore(n, 1)
		if sum > sophomore || sophomore-sum > tail*(1+1e-9) {
			t.Errorf("N = %d: sum %v and tail bound %v do not bracket %v", n, sum, tail, sophomore)
		}
	}
}

func TestSophomoreQuadrature(t *testing.T) {
	prev := math.Inf(1)
	for _, m := range []int{10, 100, 1000} {
		_, _, quad := Sophomore(1, m)
		err := math.Abs(quad - sophomore)
		if err >= prev/10 {
			t.Errorf("M = %d: error %v did not shrink tenfold from %v", m, err, prev)
		}
		prev = err
	}
	if prev > 1e-6 {
		t.Errorf("M = 1000: error %v, want below 1e-6", prev)
	}
}
