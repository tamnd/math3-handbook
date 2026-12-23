package entropy

import (
	_ "embed"
	"math"
	"math/rand/v2"
	"strings"
	"testing"
)

// alice holds the first three chapters of Alice's Adventures in Wonderland
// by Lewis Carroll (1865), from the public domain text of Project Gutenberg.
// Only the letters, in lower case, and the spaces between words are left.
//
//go:embed alice.txt
var alice string

var (
	states = [][]float64{{0.9, 0.1}, {0.5, 0.5}}
	law    = []float64{5.0 / 6, 1.0 / 6}
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %v, want %v", name, got, want)
	}
}

func TestVectors(t *testing.T) {
	near(t, "H(1/2, 1/2)", H(0.5, 0.5), 0.6931, 1e-4)
	near(t, "H(1/3, 1/3, 1/3)", H(1.0/3, 1.0/3, 1.0/3), 1.0986, 1e-4)
	near(t, "H(0.9, 0.1)", H(0.9, 0.1), 0.3251, 1e-4)
	near(t, "H(0.9, 0.1) in bits", Bits(H(0.9, 0.1)), 0.4690, 1e-4)
	near(t, "H(5/6, 1/6) in bits", Bits(H(law...)), 0.6500, 1e-4)
	near(t, "dyadic", Bits(H(0.5, 0.25, 0.125, 0.125)), 1.75, 1e-12)
	near(t, "die", Bits(H(1.0/6, 1.0/6, 1.0/6, 1.0/6, 1.0/6, 1.0/6)), 2.5850, 1e-4)
	near(t, "join", Bits(H(5.0/16, 3.0/16, 3.0/16, 1.0/16, 4.0/16)), 2.1800, 1e-4)
}

// TestWords checks the opening example: the least number of words that carry
// 99 percent of the mass for the coin (0.9, 0.1).
func TestWords(t *testing.T) {
	w := WordsFor(0.1, 0.99, 1000)
	near(t, "words for 1000", w/1e160, 1.02, 0.005)
	near(t, "bits for 1000", math.Log2(w), 531.5, 0.05)
	near(t, "bits per symbol for 100", math.Log2(WordsFor(0.1, 0.99, 100))/100, 0.629, 5e-4)
	near(t, "2^1000", math.Pow(2, 1000)/1e301, 1.07, 0.005)
}

func TestMarkovRate(t *testing.T) {
	h := Rate(law, states)
	near(t, "rate", h, 0.3864, 1e-4)
	near(t, "rate in bits", Bits(h), 0.5575, 1e-4)
	near(t, "two symbols", Bits(WordEntropy(law, states, 2)), 1.2075, 1e-4)
	for n := 2; n <= 12; n++ {
		step := WordEntropy(law, states, n) - WordEntropy(law, states, n-1)
		near(t, "step", step, h, 1e-12)
	}
	excess := Bits(H(law...) - h)
	near(t, "excess", excess, 0.0925, 1e-4)
	if excess/93 > 0.001 || excess/92 <= 0.001 {
		t.Errorf("the mean is not first within 0.001 bits at n = 93: %v", excess)
	}
}

func TestMaps(t *testing.T) {
	near(t, "cat map", math.Log((3+math.Sqrt(5))/2), 0.9624, 1e-4)
	near(t, "rows (3, 1), (2, 1)", math.Log(2+math.Sqrt(3)), 1.3170, 1e-4)
	gauss := math.Pi * math.Pi / (6 * math.Ln2)
	near(t, "Gauss map", gauss, 2.3731, 1e-4)
	near(t, "Gauss map in bits", Bits(gauss), 3.4237, 1e-4)
	near(t, "Lochs", math.Ln10/gauss, 0.9703, 1e-4)
	near(t, "one decimal", Bits(math.Ln10), 3.3219, 1e-4)
	digit := 0.0
	const last = 4_000_000
	for k := last; k >= 1; k-- {
		digit += H(-math.Log2(1 - 1/float64((k+1)*(k+1))))
	}
	// The digits above K add about (2 log K + 2 + log log 2)/(K log 2).
	digit += (2*math.Log(last) + 2 + math.Log(math.Ln2)) / (last * math.Ln2)
	near(t, "one digit", Bits(digit), 3.4325, 1e-4)
	near(t, "past digits", Bits(digit-gauss), 0.0088, 1e-4)
}

func TestRotation(t *testing.T) {
	golden := (math.Sqrt(5) - 1) / 2
	for n := 1; n <= 60; n++ {
		if got := RotationWords(golden, n); got != n+1 {
			t.Errorf("%d words of length %d", got, n)
		}
	}
}

func TestParry(t *testing.T) {
	lambda, p, pi := Parry([][]int{{1, 1}, {1, 0}})
	near(t, "log lambda", math.Log(lambda), 0.4812, 1e-4)
	near(t, "entropy", Rate(pi, p), math.Log(lambda), 1e-12)
	near(t, "p00", p[0][0], 0.6180, 1e-4)
	near(t, "p01", p[0][1], 0.3820, 1e-4)
	near(t, "p10", p[1][0], 1, 1e-12)
	near(t, "pi0", pi[0], 0.7236, 1e-4)
	near(t, "pi1", pi[1], 0.2764, 1e-4)
	for _, a := range [][][]int{
		{{1, 1}, {1, 0}},
		{{0, 1, 0}, {0, 0, 1}, {1, 1, 0}},
		{{1, 1, 0}, {0, 1, 1}, {1, 1, 1}},
	} {
		lambda, p, pi := Parry(a)
		for j := range a {
			row, in := 0.0, 0.0
			for i := range a {
				row += p[j][i]
				in += pi[i] * p[i][j]
			}
			near(t, "row sum", row, 1, 1e-12)
			near(t, "stationary", in, pi[j], 1e-12)
		}
		near(t, "maximal entropy", Rate(pi, p), math.Log(lambda), 1e-12)
	}
	// The other Markov measures on the golden mean shift have less entropy.
	for k := 1; k < 100; k++ {
		q := float64(k) / 100
		if H(q, 1-q)/(2-q) >= math.Log((1+math.Sqrt(5))/2) {
			t.Errorf("p = %v has too much entropy", q)
		}
	}
}

func TestPhrases(t *testing.T) {
	// 0 | 01 | 011 | 010 | 0
	if c := Phrases([]byte{0, 0, 1, 0, 1, 1, 0, 1, 0, 0}); c != 5 {
		t.Errorf("%d phrases", c)
	}
	// 1 | 11 | 111 | 1111
	if c := Phrases(make([]byte, 10)); c != 4 {
		t.Errorf("%d phrases", c)
	}
}

// TestSequence checks the table of ex:kse-estimates.
func TestSequence(t *testing.T) {
	x := Markov(law, states, 1_000_000, rand.New(rand.NewPCG(8, 16)))
	mean := map[int]float64{}
	for _, row := range []struct {
		n               int
		blocks, d, back float64
	}{
		{4, 0.5799, 0.5567, 0.4569},
		{8, 0.5683, 0.5566, 0.4800},
		{12, 0.5642, 0.5552, 0.4933},
		{16, 0.5606, 0.5445, 0.4979},
		{24, 0.5419, 0.4611, 0.4671},
	} {
		h := Bits(BlockEntropy(x, row.n))
		near(t, "blocks", h/float64(row.n), row.blocks, 6e-5)
		near(t, "difference", h-Bits(BlockEntropy(x, row.n-1)), row.d, 6e-5)
		r, missing := ReturnRate(x, row.n, 100_000)
		near(t, "return times", Bits(r), row.back, 6e-5)
		mean[row.n] = Bits(r) * float64(row.n)
		if row.n == 24 {
			near(t, "starts without a return", float64(missing)/100_000, 0.12, 0.005)
		}
	}
	slope := (mean[16] - mean[8]) / 8
	near(t, "difference of the return times", slope, 0.5158, 6e-5)
	near(t, "difference against the rate", slope, Bits(Rate(law, states)), 0.05)
	n := 1000
	for _, want := range []float64{0.7459, 0.7328, 0.6851, 0.6556} {
		near(t, "phrases", Bits(LempelZiv(x[:n])), want, 6e-5)
		n *= 10
	}
}

// TestText checks the table in the solution of exr:kse-text.
func TestText(t *testing.T) {
	x := []byte(strings.Join(strings.Fields(alice), " "))
	if len(x) != 29718 {
		t.Fatalf("%d symbols", len(x))
	}
	starts := len(x) / 2
	for _, row := range []struct {
		n                     int
		blocks, d, back, lost float64
	}{
		{1, 4.0459, 4.0459, 3.5472, 0},
		{2, 3.6273, 3.2087, 3.2391, 0.002},
		{3, 3.2137, 2.3865, 2.8561, 0.026},
		{4, 2.8286, 1.6734, 2.4617, 0.113},
		{6, 2.2115, 0.7984, 1.8448, 0.415},
		{8, 1.7705, 0.3472, 1.4417, 0.681},
	} {
		h, before := Bits(BlockEntropy(x, row.n)), 0.0
		if row.n > 1 {
			before = Bits(BlockEntropy(x, row.n-1))
		}
		near(t, "blocks", h/float64(row.n), row.blocks, 6e-5)
		near(t, "difference", h-before, row.d, 6e-5)
		r, missing := ReturnRate(x, row.n, starts)
		near(t, "return times", Bits(r), row.back, 6e-5)
		near(t, "no return", float64(missing)/float64(starts), row.lost, 6e-4)
		if h > math.Log2(float64(len(x))) {
			t.Errorf("H_%d = %v is above the bound", row.n, h)
		}
	}
}
