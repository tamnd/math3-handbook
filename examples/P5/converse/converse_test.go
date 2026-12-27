package converse

import (
	"math"
	"math/rand/v2"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.IsNaN(got) || math.Abs(got-want) > tol {
		t.Errorf("%s = %v, want %v within %v", name, got, want, tol)
	}
}

func TestFano(t *testing.T) {
	near(t, "entropy with equality", Entropy([]float64{0.7, 0.1, 0.1, 0.1}), Phi(4, 0.3), 1e-12)
	near(t, "phi(0.3)", Phi(4, 0.3), 1.357, 5e-4)
	near(t, "phi(0.1)", Phi(4, 0.1), 0.627, 5e-4)
	near(t, "phi(0.75)", Phi(4, 0.75), 2, 1e-12)
	near(t, "least error for 1.5 bits", LeastError(4, 1.5), 0.3545, 5e-5)
	near(t, "ten letters", Phi(10, 0.1), 0.786, 5e-4)
	near(t, "ten letters, small distance", Phi(10, 0.001), 0.0146, 5e-5)
}

// Random laws lie between the two curves of the picture. The seed is (8, 4).
func TestRegion(t *testing.T) {
	r := rand.New(rand.NewPCG(8, 4))
	for range 1000 {
		p, sum, top := make([]float64, 4), 0.0, 0.0
		for i := range p {
			p[i] = r.ExpFloat64()
			sum += p[i]
		}
		for i := range p {
			p[i] /= sum
			top = max(top, p[i])
		}
		u := Entropy(p)
		if u > Phi(4, 1-top)+1e-12 || u < -math.Log2(top)-1e-12 {
			t.Fatalf("the law %v is outside of the region", p)
		}
	}
}

func TestSmallCodes(t *testing.T) {
	near(t, "three copies", BestError(3, []uint32{0, 7}, 0.1), 0.028, 1e-12)
	near(t, "five copies", BestError(5, []uint32{0, 31}, 0.1), 0.00856, 1e-12)
	// The message (a, b, c) with the checks a+b and a+c.
	var words []uint32
	for m := range uint32(8) {
		a, b, c := m>>2, m>>1&1, m&1
		words = append(words, m<<2|(a^b)<<1|a^c)
	}
	near(t, "two checks", BestError(5, words, 0.1), 1-0.78732, 1e-12)
	near(t, "its bound", WeakBound(5, 0.6, 1-H(0.1)), -0.218, 5e-4)
	// All words: no protection.
	all := make([]uint32, 1<<5)
	for i := range all {
		all[i] = uint32(i)
	}
	near(t, "no protection", BestError(5, all, 0.1), 1-math.Pow(0.9, 5), 1e-12)
}

func TestConverse(t *testing.T) {
	c := 1 - H(0.1)
	near(t, "weak, 0.6", WeakBound(1000, 0.6, c), 0.1133, 5e-5)
	near(t, "weak, 0.75", WeakBound(1000, 0.75, c), 0.2907, 5e-5)
	near(t, "bits, 0.6", LeastError(2, 1-c/0.6), 0.0154, 5e-5)
	near(t, "bits, 0.75", LeastError(2, 1-c/0.75), 0.0513, 5e-5)
	v := 0.09 * math.Pow(math.Log2(9), 2)
	near(t, "variance", v, 0.904, 5e-4)
	for _, a := range []struct {
		n       int
		r, want float64
	}{
		{1000, 0.6, 0.24259}, {10000, 0.6, 0.019850}, {100000, 0.6, 0.0019118},
		{100, 0.75, 0.34267}, {1000, 0.75, 0.021346}, {10000, 0.75, 0.0019206}, {100000, 0.75, 0.00018903},
	} {
		b, _ := StrongBound(a.n, a.r, c, v)
		near(t, "strong", b, a.want, 1e-4*a.want)
	}
	if b, _ := StrongBound(100, 0.6, c, v); b <= 1 {
		t.Errorf("the bound for n = 100 and the rate 0.6 is %v", b)
	}
	_, d := StrongBound(1000, 0.6, c, v)
	near(t, "best delta", d, 0.0625, 5e-5)
}

// The numbers of the exercise on random codes. The seed is (8, 10).
func TestRandomCodes(t *testing.T) {
	c := 1 - H(0.1)
	for _, a := range []struct {
		m            int
		error, bound float64
	}{
		{32, 0.256, -0.262}, {64, 0.358, -0.052}, {256, 0.581, 0.211},
	} {
		near(t, "mean error", RandomError(10, a.m, 200, 0.1, 8, 10), a.error, 5e-4)
		near(t, "bound", WeakBound(10, math.Log2(float64(a.m))/10, c), a.bound, 5e-4)
	}
}
