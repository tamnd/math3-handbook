package channel

import (
	"math"
	"math/big"
	"math/bits"
	"testing"
)

func TestDistWeight(t *testing.T) {
	x, y := []int{1, 0, 1, 1, 0}, []int{0, 0, 1, 0, 1}
	if d := Dist(x, y); d != 3 {
		t.Fatalf("Dist = %d, want 3", d)
	}
	diff := make([]int, len(x))
	for i := range x {
		diff[i] = (x[i] - y[i] + 2) % 2
	}
	if w := Weight(diff); w != Dist(x, y) {
		t.Fatalf("wt(x - y) = %d, want d(x, y) = %d", w, Dist(x, y))
	}
}

func TestBallVolume(t *testing.T) {
	cases := []struct {
		q, n, r int
		want    int64
	}{
		{2, 7, 1, 8}, {2, 23, 3, 2048}, {3, 4, 1, 9}, {2, 6, 1, 7}, {2, 5, 5, 32}, {4, 3, 3, 64}, {2, 4, -1, 0},
	}
	for _, c := range cases {
		if got := BallVolume(c.q, c.n, c.r); got.Int64() != c.want {
			t.Fatalf("V_%d(%d, %d) = %v, want %d", c.q, c.n, c.r, got, c.want)
		}
	}
	// 2^12 balls of radius 3 fill F_2^23 exactly: 2^12 * 2048 = 2^23.
	if v := BallVolume(2, 23, 3); v.Lsh(v, 12).BitLen() != 24 {
		t.Fatalf("2^12 V_2(23, 3) is not 2^23")
	}
}

func TestBallEntropyBounds(t *testing.T) {
	for _, q := range []int{2, 3, 4} {
		for n := 1; n <= 60; n++ {
			for r := 0; float64(r) <= (1-1/float64(q))*float64(n); r++ {
				v, _ := new(big.Float).SetInt(BallVolume(q, n, r)).Float64()
				up := math.Pow(float64(q), Entropy(q, float64(r)/float64(n))*float64(n))
				if v > up*(1+1e-9) || v < up/float64(n+1)*(1-1e-9) {
					t.Fatalf("q=%d n=%d r=%d: V=%g not in [%g, %g]", q, n, r, v, up/float64(n+1), up)
				}
			}
		}
	}
}

func TestHamming74(t *testing.T) {
	code := Hamming74()
	if d := MinDistance(code); d != 3 {
		t.Fatalf("d = %d, want 3", d)
	}
	want := []int{1, 0, 0, 7, 7, 0, 0, 1}
	for i, a := range WeightDistribution(code, 7) {
		if a != want[i] {
			t.Fatalf("A_%d = %d, want %d", i, a, want[i])
		}
	}
	// A1's run: 1011 gives 0110011.
	if got := HammingEncode([4]int{1, 0, 1, 1}); Dist(got, []int{0, 1, 1, 0, 0, 1, 1}) != 0 {
		t.Fatalf("encode 1011 = %v", got)
	}
	// Nearest codeword decoding corrects every single error, uniquely.
	for m, c := range code {
		for k := range 7 {
			y := append([]int(nil), c...)
			y[k] ^= 1
			if i, u := Nearest(code, y); i != m || !u {
				t.Fatalf("codeword %d, error at %d: decoded %d (unique %v)", m, k, i, u)
			}
		}
	}
}

func TestErasures(t *testing.T) {
	// d = 3, so two erasures are always corrected.
	code := Hamming74()
	for m, c := range code {
		for a := range 7 {
			for b := a + 1; b < 7; b++ {
				y := append([]int(nil), c...)
				y[a], y[b] = Erased, Erased
				if i, u := NearestErasures(code, y); i != m || !u {
					t.Fatalf("codeword %d, erasures %d %d: decoded %d", m, a, b, i)
				}
			}
		}
	}
}

func TestNoCodeSixSixteen(t *testing.T) {
	best := MaxCode(6, 3)
	if len(best) != 8 {
		t.Fatalf("A(6, 3) = %d, want 8", len(best))
	}
	for i := range best {
		for j := i + 1; j < len(best); j++ {
			if bits.OnesCount32(best[i]^best[j]) < 3 {
				t.Fatalf("words %b and %b are too close", best[i], best[j])
			}
		}
	}
	// A_2(n, 3) = 2, 2, 4, 8, 16 for n = 3, ..., 7.
	for n, want := range map[int]int{3: 2, 4: 2, 5: 4, 6: 8, 7: 16} {
		if got := len(MaxCode(n, 3)); got != want {
			t.Fatalf("A(%d, 3) = %d, want %d", n, got, want)
		}
	}
}

func TestFormulas(t *testing.T) {
	if f := FailRepetition(3, 0.1); math.Abs(f-0.028) > 1e-12 {
		t.Fatalf("repetition 3 at 0.1: %g", f)
	}
	if f := FailHamming(3, 0.01); math.Abs(f-0.002031) > 5e-7 {
		t.Fatalf("Hamming at 0.01: %g", f)
	}
	if h := Entropy(2, 0.5); math.Abs(h-1) > 1e-12 {
		t.Fatalf("h(1/2) = %g", h)
	}
	if h := Entropy(3, 2.0/3); math.Abs(h-1) > 1e-12 {
		t.Fatalf("h_3(2/3) = %g", h)
	}
}

func TestSimulate(t *testing.T) {
	const words, p = 100000, 0.05
	for _, s := range []Scheme{Repeat3, Hamming} {
		got := Simulate(s, words, p, 1)
		f := FailWord(s, p)
		mean, sd := words*f, math.Sqrt(words*f*(1-f))
		t.Logf("scheme %d: %d failures, formula %.1f, sd %.1f", s, got, mean, sd)
		if math.Abs(float64(got)-mean) > 3*sd {
			t.Fatalf("scheme %d: %d failures, formula %.1f +- 3 * %.1f", s, got, mean, sd)
		}
	}
}

func TestChannelsSeed(t *testing.T) {
	x := make([]int, 100000)
	rng := NewRand(7)
	y := BSC(x, 0.1, rng)
	if w := Weight(y); math.Abs(float64(w)-10000) > 3*math.Sqrt(9000) {
		t.Fatalf("BSC flipped %d bits of 100000 at p = 0.1", w)
	}
	z := BEC(x, 0.2, NewRand(7))
	e := 0
	for _, v := range z {
		if v == Erased {
			e++
		}
	}
	if math.Abs(float64(e)-20000) > 3*math.Sqrt(16000) {
		t.Fatalf("BEC erased %d bits of 100000 at p = 0.2", e)
	}
}
