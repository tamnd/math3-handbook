package correlation

import (
	"math"
	"math/bits"
	"math/rand/v2"
	"testing"
)

// randomP returns n probabilities; about a tenth of them are 0 and a tenth are 1, to test the ends of [0, 1].
func randomP(n int, rng *rand.Rand) []float64 {
	p := make([]float64, n)
	for i := range p {
		switch u := rng.Float64(); {
		case u < 0.1:
			p[i] = 0
		case u < 0.2:
			p[i] = 1
		default:
			p[i] = rng.Float64()
		}
	}
	return p
}

// family returns the family of the sets listed as bitmasks, on n points.
func family(n int, sets ...int) []bool {
	a := make([]bool, 1<<n)
	for _, s := range sets {
		a[s] = true
	}
	return a
}

func count(a []bool) int {
	c := 0
	for _, in := range a {
		if in {
			c++
		}
	}
	return c
}

func mustPanic(t *testing.T, name string, f func()) {
	t.Helper()
	defer func() {
		if recover() == nil {
			t.Errorf("%s did not panic", name)
		}
	}()
	f()
}

func TestProductWeights(t *testing.T) {
	if w := ProductWeights(nil); len(w) != 1 || w[0] != 1 {
		t.Fatalf("ProductWeights(nil) = %v, want [1]", w)
	}
	w := ProductWeights([]float64{0.3, 0, 1})
	// only the sets that hold the point 2 and not the point 1 have weight; {0, 2} is 5 and {2} is 4
	want := []float64{0, 0, 0, 0, 0.7, 0.3, 0, 0}
	for s := range w {
		if math.Abs(w[s]-want[s]) > 1e-15 {
			t.Fatalf("weight of %b is %v, want %v", s, w[s], want[s])
		}
	}
	rng := rand.New(rand.NewPCG(1, 2))
	for trial := 0; trial < 100; trial++ {
		w := ProductWeights(randomP(1+rng.IntN(10), rng))
		var total float64
		for _, x := range w {
			if x < 0 {
				t.Fatalf("a negative weight %v", x)
			}
			total += x
		}
		if math.Abs(total-1) > 1e-12 {
			t.Fatalf("the weights sum to %v, not 1", total)
		}
	}
	mustPanic(t, "ProductWeights(-0.1)", func() { ProductWeights([]float64{-0.1}) })
	mustPanic(t, "ProductWeights(NaN)", func() { ProductWeights([]float64{math.NaN()}) })
	mustPanic(t, "ProductWeights(MaxN+1)", func() { ProductWeights(make([]float64, MaxN+1)) })
}

func TestRandomUpset(t *testing.T) {
	rng := rand.New(rand.NewPCG(3, 4))
	if a := RandomUpset(0, 0, 0.5, rng); len(a) != 1 || a[0] {
		t.Fatalf("RandomUpset(0, 0) = %v, want [false]", a)
	}
	if a := RandomUpset(4, -2, 0.5, rng); count(a) != 0 {
		t.Fatalf("RandomUpset with k < 0 has %d sets, want 0", count(a))
	}
	for trial := 0; trial < 200; trial++ {
		a := RandomUpset(1+rng.IntN(8), rng.IntN(6), rng.Float64(), rng)
		if !IsUpset(a) {
			t.Fatal("RandomUpset gave a family that is not an up-set")
		}
	}
	// with q = 0 each random set is empty, so the up-set holds all 8 sets; with q = 1 it holds only {0, 1, 2}
	if a := RandomUpset(3, 2, 0, rng); count(a) != 8 {
		t.Fatalf("RandomUpset with q = 0 has %d sets, want 8", count(a))
	}
	if a := RandomUpset(3, 2, 1, rng); count(a) != 1 || !a[7] {
		t.Fatalf("RandomUpset with q = 1 is %v, want the one set {0, 1, 2}", a)
	}
	mustPanic(t, "RandomUpset(q = NaN)", func() { RandomUpset(2, 1, math.NaN(), rng) })
	mustPanic(t, "RandomUpset(-1)", func() { RandomUpset(-1, 1, 0.5, rng) })
	mustPanic(t, "RandomUpset(MaxN+1)", func() { RandomUpset(MaxN+1, 1, 0.5, rng) })
}

// TestHarris checks thm:corr-harris on 1000 random pairs of up-sets under random product measures: the gap is at
// least 0. It checks the counting form 2^n |A & B| >= |A| |B| on the same pairs, and that an up-set and a down-set
// (the complement of an up-set) have a gap of at most 0 (prop:corr-decreasing).
func TestHarris(t *testing.T) {
	rng := rand.New(rand.NewPCG(5, 6))
	for trial := 0; trial < 1000; trial++ {
		n := 1 + rng.IntN(8)
		a, b := RandomUpset(n, rng.IntN(5), 0.5, rng), RandomUpset(n, rng.IntN(5), 0.5, rng)
		w := ProductWeights(randomP(n, rng))
		fa, fb := Indicator(a), Indicator(b)
		if g := Gap(w, fa, fb); g < -1e-12 {
			t.Fatalf("trial %d: an up-set pair has gap %v < 0", trial, g)
		}
		both := make([]bool, len(a))
		notB := make([]float64, len(b))
		for s := range a {
			both[s] = a[s] && b[s]
			notB[s] = 1 - fb[s]
		}
		if (1<<n)*count(both) < count(a)*count(b) {
			t.Fatalf("trial %d: 2^n |A & B| = %d < |A| |B| = %d", trial, (1<<n)*count(both), count(a)*count(b))
		}
		if g := Gap(w, fa, notB); g > 1e-12 {
			t.Fatalf("trial %d: an up-set and a down-set have gap %v > 0", trial, g)
		}
	}
}

// TestFour checks thm:corr-four-functions on 1000 random cases that meet the hypothesis, with random families.
func TestFour(t *testing.T) {
	rng := rand.New(rand.NewPCG(7, 8))
	for trial := 0; trial < 1000; trial++ {
		n := 1 + rng.IntN(5)
		al, be, ga, de := RandomFour(n, rng)
		a, b := make([]bool, 1<<n), make([]bool, 1<<n)
		for s := range a {
			a[s], b[s] = rng.IntN(2) == 0, rng.IntN(2) == 0
		}
		hyp, lhs, rhs := CheckFour(al, be, ga, de, a, b, 1e-12)
		if !hyp {
			t.Fatalf("trial %d: RandomFour broke the hypothesis", trial)
		}
		if lhs > rhs*(1+1e-12) {
			t.Fatalf("trial %d: alpha(A) beta(B) = %v > %v", trial, lhs, rhs)
		}
	}
	// data that break the hypothesis are seen as such
	one := []float64{1, 1}
	if hyp, _, _ := CheckFour([]float64{1, 2}, one, one, one, family(1, 1), family(1, 1), 0); hyp {
		t.Fatal("CheckFour missed a pair that breaks the hypothesis")
	}
}

// TestDaykin checks the families of fig:corr-daykin: A = {1, 12, 13} and B = {2, 12, 23} on the points 1, 2, 3
// (bits 0, 1, 2), with |A v B| = 2, |A ^ B| = 5 and 9 <= 10.
func TestDaykin(t *testing.T) {
	a := family(3, 0b001, 0b011, 0b101)
	b := family(3, 0b010, 0b011, 0b110)
	j, m := count(Join(a, b)), count(Meet(a, b))
	if j != 2 || m != 5 {
		t.Fatalf("|A v B| = %d and |A ^ B| = %d, want 2 and 5", j, m)
	}
	if count(a)*count(b) > j*m {
		t.Fatal("Daykin's inequality fails")
	}
}

// TestFKG checks thm:corr-fkg: random Ising measures are log-supermodular, and two random up-sets have gap >= 0.
func TestFKG(t *testing.T) {
	rng := rand.New(rand.NewPCG(9, 10))
	for trial := 0; trial < 1000; trial++ {
		n := 1 + rng.IntN(6)
		mu := RandomIsing(n, rng)
		if !IsLogSupermodular(mu, 1e-9) {
			t.Fatalf("trial %d: an Ising measure is not log-supermodular", trial)
		}
		a, b := RandomUpset(n, rng.IntN(5), 0.5, rng), RandomUpset(n, rng.IntN(5), 0.5, rng)
		if g := Gap(mu, Indicator(a), Indicator(b)); g < -1e-12 {
			t.Fatalf("trial %d: gap %v < 0 under a log-supermodular measure", trial, g)
		}
	}
}

// TestCounterexample checks the measure of the section on random graphs: the uniform measure on the three sets of
// size 2 in {1, 2, 3}. It is not log-supermodular, and the events "1 in S" and "2 in S" have gap -1/9.
func TestCounterexample(t *testing.T) {
	mu := make([]float64, 8)
	mu[0b011], mu[0b101], mu[0b110] = 1.0/3, 1.0/3, 1.0/3
	if IsLogSupermodular(mu, 0) {
		t.Fatal("the counterexample counts as log-supermodular")
	}
	has1, has2 := make([]float64, 8), make([]float64, 8)
	for s := range mu {
		has1[s], has2[s] = float64(s&1), float64(s>>1&1)
	}
	if g := Gap(mu, has1, has2); math.Abs(g+1.0/9) > 1e-15 {
		t.Fatalf("gap %v, want -1/9", g)
	}
}

// TestBox checks the example of the section on disjoint occurrence, and the inequality of van den Berg and Kesten
// mu(A box B) <= mu(A) mu(B) on 300 random pairs of up-sets.
func TestBox(t *testing.T) {
	a := make([]bool, 16)
	for s := range a {
		a[s] = bits.OnesCount(uint(s)) >= 2 // the sets of size at least 2
	}
	box := BoxUp(a, a)
	if count(box) != 1 || !box[15] {
		t.Fatalf("A box A = %v, want the one set {1, 2, 3, 4}", box)
	}
	rng := rand.New(rand.NewPCG(11, 12))
	for trial := 0; trial < 300; trial++ {
		n := 1 + rng.IntN(7)
		a, b := RandomUpset(n, rng.IntN(5), 0.5, rng), RandomUpset(n, rng.IntN(5), 0.5, rng)
		w := ProductWeights(randomP(n, rng))
		lhs := sumOn(w, BoxUp(a, b))
		if rhs := sumOn(w, a) * sumOn(w, b); lhs > rhs+1e-12 {
			t.Fatalf("trial %d: mu(A box B) = %v > mu(A) mu(B) = %v", trial, lhs, rhs)
		}
	}
}

func TestEdges(t *testing.T) {
	mustPanic(t, "Gap with uneven lengths", func() { Gap([]float64{1}, []float64{1, 2}, []float64{1}) })
	mustPanic(t, "IsIncreasing of length 3", func() { IsIncreasing(make([]float64, 3)) })
	mustPanic(t, "IsIncreasing of length 0", func() { IsIncreasing(nil) })
	mustPanic(t, "Join of uneven families", func() { Join(make([]bool, 2), make([]bool, 4)) })
	mustPanic(t, "BoxUp of uneven families", func() { BoxUp(make([]bool, 2), make([]bool, 4)) })
	mustPanic(t, "RandomFour(-1)", func() { RandomFour(-1, nil) })
	mustPanic(t, "RandomIsing(-1)", func() { RandomIsing(-1, nil) })
	// the empty family and the family of all sets are up-sets, and their gap is 0
	w := ProductWeights([]float64{0.5, 0.5})
	if g := Gap(w, Indicator(make([]bool, 4)), Indicator(family(2, 0, 1, 2, 3))); g != 0 {
		t.Fatalf("gap of the empty family and the full family is %v, want 0", g)
	}
	if !IsUpset(make([]bool, 4)) || !IsUpset(family(2, 0, 1, 2, 3)) {
		t.Fatal("the empty family or the full family is not seen as an up-set")
	}
	if IsUpset(family(2, 0)) {
		t.Fatal("the family {empty set} is seen as an up-set")
	}
}

// randomIncreasing returns a random increasing function on n points: a sum of three indicators of random up-sets
// with random weights in [0, 1).
func randomIncreasing(n int, rng *rand.Rand) []float64 {
	f := make([]float64, 1<<n)
	for j := 0; j < 3; j++ {
		c, up := rng.Float64(), RandomUpset(n, 1+rng.IntN(4), rng.Float64(), rng)
		for s, in := range up {
			if in {
				f[s] += c
			}
		}
	}
	return f
}

// TestComputeScan is the computation of exr:corr-compute. For each n from 2 to 12 it draws 100 pairs of random
// increasing functions and a random product measure, and checks that each function is increasing and that each gap
// E[fg] - E[f]E[g] is at least -1e-12. Then for each n from 1 to 6 it draws 100 random Ising measures mu, which
// are log-supermodular, and two random families A and B, and checks that the four functions theorem with
// alpha = beta = gamma = delta = mu holds: mu(A) mu(B) <= mu(A v B) mu(A ^ B).
func TestComputeScan(t *testing.T) {
	rng := rand.New(rand.NewPCG(13, 14))
	for n := 2; n <= 12; n++ {
		least, most, zero := math.Inf(1), math.Inf(-1), 0
		for trial := 0; trial < 100; trial++ {
			f, g := randomIncreasing(n, rng), randomIncreasing(n, rng)
			if !IsIncreasing(f) || !IsIncreasing(g) {
				t.Fatalf("n = %d: a random function is not increasing", n)
			}
			gap := Gap(ProductWeights(randomP(n, rng)), f, g)
			least, most = math.Min(least, gap), math.Max(most, gap)
			if math.Abs(gap) <= 1e-12 {
				zero++
			}
		}
		if least < -1e-12 {
			t.Fatalf("n = %d: a gap %v < 0", n, least)
		}
		t.Logf("n = %2d: least gap %.3g, largest gap %.4f, %d gaps within 1e-12 of 0", n, least, most, zero)
	}
	for n := 1; n <= 6; n++ {
		for trial := 0; trial < 100; trial++ {
			mu := RandomIsing(n, rng)
			a, b := make([]bool, 1<<n), make([]bool, 1<<n)
			for s := range a {
				a[s], b[s] = rng.IntN(2) == 0, rng.IntN(2) == 0
			}
			hyp, lhs, rhs := CheckFour(mu, mu, mu, mu, a, b, 1e-9)
			if !hyp || lhs > rhs*(1+1e-12) {
				t.Fatalf("n = %d: hypothesis %v, mu(A) mu(B) = %v, mu(A v B) mu(A ^ B) = %v", n, hyp, lhs, rhs)
			}
		}
	}
}
