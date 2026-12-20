package baire

import (
	"math"
	"math/big"
	"testing"
)

func TestLebesgueOne(t *testing.T) {
	want := 1.0/3 + 2*math.Sqrt(3)/math.Pi // about 1.4360
	if got := Lebesgue(1, 64); math.Abs(got-want) > 1e-8 {
		t.Errorf("L_1 = %v, want %v", got, want)
	}
}

func TestLebesgueGrowth(t *testing.T) {
	c := 4 / (math.Pi * math.Pi)
	prev := 1.0
	for _, n := range []int{1, 2, 5, 10, 100, 500, 1000} {
		l := Lebesgue(n, 64)
		if l <= prev || l < c*math.Log(float64(n+1)) {
			t.Errorf("L_%d = %v: not above L of the last n or the bound", n, l)
		}
		prev = l
	}
	// L_n - c log n settles near a constant
	d1 := Lebesgue(500, 64) - c*math.Log(500)
	d2 := Lebesgue(1000, 64) - c*math.Log(1000)
	if math.Abs(d1-d2) > 1e-3 {
		t.Errorf("L_n - c log n: %v at 500, %v at 1000", d1, d2)
	}
}

func TestWeightsNine(t *testing.T) {
	w := Weights(8)
	want := []int64{989, 5888, -928, 10496, -4540, 10496, -928, 5888, 989}
	for j, c := range want {
		if w[j].Cmp(big.NewRat(c, 28350)) != 0 {
			t.Errorf("w_%d = %v, want %d/28350", j, w[j], c)
		}
	}
	if AbsSum(w).Cmp(big.NewRat(41142, 28350)) != 0 {
		t.Errorf("sum |w_j| = %v, want 41142/28350", AbsSum(w))
	}
}

func TestWeightsExact(t *testing.T) {
	for n := 1; n <= 12; n++ {
		w := Weights(n)
		// the rule is exact for x^k, k = 0, ..., n
		for k := 0; k <= n; k++ {
			s := new(big.Rat)
			for j, c := range w {
				x := new(big.Rat).SetFrac64(int64(j), int64(n))
				p := big.NewRat(1, 1)
				for range k {
					p.Mul(p, x)
				}
				s.Add(s, new(big.Rat).Mul(c, p))
			}
			if s.Cmp(big.NewRat(1, int64(k+1))) != 0 {
				t.Errorf("n = %d: the rule gives %v for x^%d", n, s, k)
			}
		}
		neg := false
		for _, c := range w {
			neg = neg || c.Sign() < 0
		}
		if neg != (n == 8 || n >= 10) {
			t.Errorf("n = %d: negative weight %v", n, neg)
		}
	}
}

func TestNewton(t *testing.T) {
	m := 1000
	its := Newton(func(x float64) float64 { return x / 2 }, m, 6)
	exact := func(x float64) float64 { return math.Tanh(x/math.Sqrt2) / math.Sqrt2 }
	errs := make([]float64, len(its))
	for k, u := range its {
		for i, v := range u {
			errs[k] = math.Max(errs[k], math.Abs(v-exact(float64(i)/float64(m))))
		}
	}
	if math.Abs(errs[1]-(0.5-exact(1))) > 1e-12 {
		t.Errorf("error of u_1 = %v, want %v", errs[1], 0.5-exact(1))
	}
	for k := 2; k <= 3; k++ {
		if errs[k] > errs[k-1]*errs[k-1] {
			t.Errorf("error %v of u_%d not below the square of %v", errs[k], k, errs[k-1])
		}
	}
	if errs[6] > 1e-6 {
		t.Errorf("error of u_6 = %v", errs[6])
	}
	t.Logf("errors: %v", errs)
}
