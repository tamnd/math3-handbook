package games

import (
	"math"
	"math/big"
	"math/rand"
	"strings"
	"testing"
)

const (
	subKey = "QWERTYUIOPASDFGHJKLZXCVBNM"
	vigKey = "PRIME"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.9g, want %.9g", name, got, want)
	}
}

func same(t *testing.T, name string, got, want any) {
	t.Helper()
	if got != want {
		t.Errorf("%s = %v, want %v", name, got, want)
	}
}

// law returns the law English with sum 1.
func law() []float64 {
	sum := 0.0
	for _, x := range English {
		sum += x
	}
	p := make([]float64, 26)
	for i, x := range English {
		p[i] = x / sum
	}
	return p
}

func TestLetterLaw(t *testing.T) {
	near(t, "English", LawCoincidence(law()), 0.0655, 5e-5)
	u := make([]float64, 26)
	for i := range u {
		u[i] = 1.0 / 26
	}
	near(t, "uniform", LawCoincidence(u), 0.0385, 5e-5)
}

func TestSubstitution(t *testing.T) {
	m := Letters(Text)
	c := Substitute(subKey, m)
	same(t, "letters", len(m), 541)
	near(t, "index of m", Coincidence(m), 0.0644, 5e-5)
	near(t, "index of c", Coincidence(c), Coincidence(m), 0)
	same(t, "start of c", c[:30], "QDTKEIQFZOFSOLWGFVKGZTZGIOLWKG")
	n := Counts(c)
	for _, x := range []struct {
		letter byte
		count  int
	}{{'T', 60}, {'Q', 54}, {'G', 45}, {'I', 44}, {'F', 40}, {'Z', 39}, {'L', 38}, {'K', 32}} {
		same(t, string(x.letter), n[x.letter-'A'], x.count)
	}
	triples := map[string]int{}
	for i := 0; i+3 <= len(c); i++ {
		triples[c[i:i+3]]++
	}
	same(t, "ZIT", triples["ZIT"], 12)
	for w, k := range triples {
		if w != "ZIT" && k > 7 {
			t.Errorf("the triple %s comes %d times", w, k)
		}
	}
	same(t, "THE", Substitute(subKey, "THE"), "ZIT")
}

func TestVigenere(t *testing.T) {
	c := Vigenere(vigKey, Letters(Text))
	near(t, "index", Coincidence(c), 0.0441, 5e-5)
	for d := 1; d <= 15; d++ {
		x := MeanCoincidence(c, d)
		if d%5 == 0 && x < 0.066 || d%5 != 0 && x > 0.048 {
			t.Errorf("period %d: index %.4f", d, x)
		}
	}
	near(t, "period 5", MeanCoincidence(c, 5), 0.0664, 5e-5)
	same(t, "period", Period(c, 15, 0.055), 5)
	same(t, "key", VigenereKey(c, 5), vigKey)
	same(t, "no period", Period(c, 4, 0.055), 0)
}

func TestShift(t *testing.T) {
	c := Vigenere("H", "MEETMEATTHEGATEATNOON")
	same(t, "c", c, "TLLATLHAAOLNHALHAUVVU")
	same(t, "key of the text", ShiftKey(Vigenere("H", Letters(Text))), byte('H'))
	n := Counts(c)
	for i, k := range n {
		if k > 5 {
			t.Errorf("the letter %c comes %d times", 'A'+i, k)
		}
	}
	same(t, "A", n[0], 5)
	same(t, "L", n['L'-'A'], 5)
	same(t, "with e to A", Vigenere("E", c)[:4], "XPPE")
}

func TestKeys(t *testing.T) {
	keys := new(big.Int).MulRange(1, 26)
	same(t, "26!", keys.String(), "403291461126605635584000000")
	k, _ := new(big.Float).SetInt(keys).Float64()
	near(t, "log2 26!", math.Log2(k), 88.38, 5e-3)
	year := 365.25 * 86400
	near(t, "years at 10^18", k/1e18/year, 12.8, 0.05)
	near(t, "years for 2^128", math.Exp2(128)/1e18/year/1e13, 1.08, 0.005)
	// Shannon's unicity distance, with 1.5 bits for each letter, and with the
	// entropy of single letters.
	near(t, "unicity", math.Log2(k)/(math.Log2(26)-1.5), 27.6, 0.05)
	h := 0.0
	for _, x := range law() {
		h -= x * math.Log2(x)
	}
	near(t, "entropy", h, 4.18, 5e-3)
	near(t, "unicity of letter counts", math.Log2(k)/(math.Log2(26)-h), 168.5, 0.06)
}

// The sorted letter counts of two messages of the game of one message.
func TestPatterns(t *testing.T) {
	sorted := func(s string) string {
		n := Counts(s)
		var b strings.Builder
		for k := len(s); k > 0; k-- {
			for _, x := range n {
				if x == k {
					b.WriteByte(byte('0' + k))
				}
			}
		}
		return b.String()
	}
	same(t, "first", sorted("ATTACKATDAWN"), "4311111")
	same(t, "second", sorted("RETREATSOUTH"), "32211111")
}

func TestPadTable(t *testing.T) {
	prior := []float64{0.4, 0.3, 0.2, 0.1}
	for _, key := range [][]float64{{0.25, 0.25, 0.25, 0.25}, {0.4, 0.2, 0.2, 0.2}} {
		column := make([]float64, 4)
		joint := make([]float64, 16)
		for m, p := range prior {
			for k, r := range key {
				c := (m + k) % 4
				joint[4*m+c] += p * r
				column[c] += p * r
			}
		}
		independent := true
		for m, p := range prior {
			for c := range column {
				if math.Abs(joint[4*m+c]-p*column[c]) > 1e-12 {
					independent = false
				}
			}
		}
		same(t, "independent", independent, key[0] == 0.25)
		if key[0] == 0.25 {
			near(t, "Pr[c = 0]", column[0], 0.25, 1e-12)
		} else {
			// The posterior law of m given c = 0 for the key law (0.4, 0.2, 0.2, 0.2).
			near(t, "Pr[c = 0]", column[0], 0.28, 1e-12)
			near(t, "Pr[m = 0 | c = 0]", joint[0]/column[0], 0.571429, 5e-7)
		}
	}
}

func TestBiasedPad(t *testing.T) {
	for _, x := range []struct {
		n    int
		want float64
	}{{1, 0.1}, {2, 0.11}, {3, 0.148}, {10, 0.256150}, {44, 0}, {45, 0}, {100, 0.685472}, {200, 0.845593}} {
		_, adv := Best(Ones(x.n, 0.6), Ones(x.n, 0.5))
		switch x.n {
		case 44:
			if adv > 0.5 {
				t.Errorf("44 bits: %.6f", adv)
			}
		case 45:
			if adv < 0.5 {
				t.Errorf("45 bits: %.6f", adv)
			}
		default:
			near(t, "distance", adv, x.want, 5e-7)
		}
		if adv > 0.1*float64(x.n)+1e-12 {
			t.Errorf("%d bits: %.6f is more than n times the distance of one bit", x.n, adv)
		}
	}
	// The best set for 100 bits: 56 ones or more.
	set, _ := Best(Ones(100, 0.6), Ones(100, 0.5))
	for j, in := range set {
		if in != (j >= 56) {
			t.Errorf("%d ones: %v", j, in)
		}
	}
	// The word itself tells no more than its number of ones.
	_, words := Best(Bits([]float64{0.6, 0.6, 0.6}), Bits([]float64{0.5, 0.5, 0.5}))
	near(t, "words of 3 bits", words, 0.148, 1e-12)
	// One bit of message under a biased key bit: the two worlds.
	_, one := Best([]float64{0.4, 0.6}, []float64{0.6, 0.4})
	near(t, "worlds", one, 0.2, 1e-12)
}

func TestHybrid(t *testing.T) {
	h := [][]float64{
		Bits([]float64{0.5, 0.5, 0.5}), Bits([]float64{0.6, 0.5, 0.5}),
		Bits([]float64{0.6, 0.6, 0.5}), Bits([]float64{0.6, 0.6, 0.6}),
	}
	set := make([]bool, 8) // two ones or more
	for x := range set {
		set[x] = x&1+x>>1&1+x>>2&1 >= 2
	}
	best, whole := Best(h[3], h[0])
	near(t, "whole", whole, 0.148, 1e-12)
	for x := range set {
		same(t, "best set", best[x], set[x])
	}
	for i, want := range []float64{0.5, 0.55, 0.6, 0.648} {
		got := 0.0
		for x, in := range set {
			if in {
				got += h[i][x]
			}
		}
		near(t, "Pr[D = 1]", got, want, 1e-12)
	}
	sum := 0.0
	for i, want := range []float64{0.05, 0.05, 0.048} {
		step := Advantage(set, h[i+1], h[i])
		near(t, "step", step, want, 1e-12)
		sum += step
	}
	near(t, "sum of the steps", sum, whole, 1e-12)
	// Each step has the distance 0.1, and D is not its best distinguisher.
	for i := 0; i < 3; i++ {
		_, d := Best(h[i+1], h[i])
		near(t, "distance of a step", d, 0.1, 1e-12)
	}
}

func TestMajority(t *testing.T) {
	same(t, "runs", Runs(0.1, 40), 1387)
	same(t, "runs for 0.01 and 128 bits", Runs(0.01, 128), 443615)
	same(t, "runs for 0.05 and 40 bits", Runs(0.05, 40), 5546)
	near(t, "3 runs", MajorityError(3, 6, 10), 0.352, 1e-12)
	near(t, "25 runs", MajorityError(25, 6, 10), 0.153768, 5e-7)
	near(t, "101 runs", MajorityError(101, 6, 10), 0.020897, 5e-7)
	near(t, "bound for 101", math.Exp(-2.02), 0.132655, 5e-7)
	near(t, "1387 runs", MajorityError(1387, 6, 10)*1e14, 2.616, 5e-4)
	near(t, "bound for 1387", math.Exp(-27.74)*1e13, 8.967, 5e-4)
	near(t, "2^-40", math.Exp2(-40)*1e13, 9.095, 5e-4)
	if MajorityError(1217, 6, 10) > math.Exp2(-40) || MajorityError(1215, 6, 10) <= math.Exp2(-40) {
		t.Error("the least odd number of runs is not 1217")
	}
	rng := rand.New(rand.NewSource(1))
	wrong := 0
	for i := 0; i < 2000; i++ {
		guess := func() int {
			if rng.Float64() < 0.6 {
				return 1
			}
			return 0
		}
		wrong += 1 - Majority(guess, 101)
	}
	near(t, "error with 101 runs", float64(wrong)/2000, 0.0209, 0.01)
}

func TestNegligible(t *testing.T) {
	first := func(from int, f func(n float64) bool) int {
		n := from
		for !f(float64(n)) {
			n++
		}
		return n
	}
	// 2^-n and 2^-sqrt(n) under n^-10: compare the logarithms to the base 2.
	same(t, "2^-n", first(2, func(n float64) bool { return n > 2 && n > 10*math.Log2(n) }), 59)
	same(t, "2^-sqrt n", first(2, func(n float64) bool { return n > 2 && math.Sqrt(n) > 10*math.Log2(n) }), 20520)
}

// TestSmallNumbers checks the numbers of the examples and exercises that need
// no function of the package.
func TestSmallNumbers(t *testing.T) {
	near(t, "no complete group", math.Pow(63.0/64, 1000)*1e7, 1.45, 0.005)
	q := math.Exp2(32)
	near(t, "repeats, 128 bits", math.Log2(q*(q-1))-129, -65, 1e-6)
	near(t, "repeats, 64 bits", q*(q-1)/math.Exp2(65), 0.5, 1e-6)
	near(t, "guess with 100 bits", 0.5+0.685472/2, 0.842736, 1e-9)
	near(t, "runs of a search", 40*math.Ln2/0.1, 277.3, 0.05)
	near(t, "runs of the vote", 40*math.Ln2/0.02, 1386.3, 0.05)
	near(t, "runs, first", 128*math.Ln2/(2*0.0001), 443614.2, 0.1)
	near(t, "runs, second", 40*math.Ln2/(2*0.0025), 5545.2, 0.05)
	near(t, "BANANA", Coincidence("BANANA"), 0.267, 0.0005)
	near(t, "Vigenere keys", math.Pow(26, 5), 11881376, 0)
	near(t, "loss 100", math.Log2(100)-60, -53.36, 0.005)
	near(t, "random step", 0.148/3, 0.0493, 0.00005)
	entropy := 0.0
	for _, p := range English {
		entropy -= p / 100 * math.Log2(p/100)
	}
	near(t, "entropy of one letter", entropy, 4.1758, 0.00005)
}
