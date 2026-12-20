package martingale

import (
	"math"
	"math/rand/v2"
	"testing"
)

func newRNG(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 2026)) }

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Fatalf("%s: got %.8g, want %.8g within %g", what, got, want, tol)
	}
}

// Section 10.1: every strategy has the mean gain 0, but they differ in the
// chance to end ahead.
func TestStrategies(t *testing.T) {
	const runs = 400_000
	m, ahead, _ := Play(newRNG(1), Flat(100), runs)
	near(t, "flat mean", m, 0, 0.05)
	near(t, "flat ahead", ahead, (1-0.0795892)/2, 0.003)
	m, ahead, _ = Play(newRNG(1), StopAhead(100), runs)
	near(t, "stop mean", m, 0, 0.05)
	near(t, "stop ahead", ahead, 1-0.0795892, 0.003)
	m, ahead, worst := Play(newRNG(1), Doubling(10), runs)
	near(t, "doubling mean", m, 0, 0.2)
	near(t, "doubling ahead", ahead, 1-1.0/1024, 0.0003)
	if worst != -1023 {
		t.Fatalf("doubling worst %d", worst)
	}
}

// Section 10.5: the formulas against the linear equations of P1, and
// against a simulation.
func TestRuin(t *testing.T) {
	for _, p := range []float64{0.5, 0.49, 0.45, 0.6} {
		r, k := RuinLinear(20, p)
		for i := 0; i <= 20; i++ {
			near(t, "ruin", RuinProb(i, 20, p), r[i], 1e-9)
			near(t, "duration", MeanDuration(i, 20, p), k[i], 1e-7)
		}
	}
	near(t, "fair", MeanDuration(3, 10, 0.5), 21, 0)
	ruin, dur := SimulateRuin(newRNG(2), 10, 20, 0.45, 200_000)
	near(t, "sim ruin", ruin, RuinProb(10, 20, 0.45), 0.005)
	near(t, "sim duration", dur, MeanDuration(10, 20, 0.45), 0.5)
}

// Section 10.5: the casino formula, against 2^k for words with no
// self-overlap and against a simulation.
func TestWaiting(t *testing.T) {
	if WaitingTime("ABRACADABRA", 26) != 3670344487444778 {
		t.Fatalf("ABRACADABRA %d", WaitingTime("ABRACADABRA", 26))
	}
	for w, want := range map[string]uint64{"HT": 4, "HH": 6, "HHT": 8, "HTH": 10, "HHH": 14, "HHTT": 16, "HTHT": 20} {
		if got := WaitingTime(w, 2); got != want {
			t.Fatalf("%s: %d, want %d", w, got, want)
		}
	}
	rng := newRNG(3)
	for _, w := range []string{"HT", "HTH", "HHH"} {
		near(t, w, SimulateWaiting(rng, w, "HT", 200_000), float64(WaitingTime(w, 2)), 0.15)
	}
}

// Section 10.6: Wald's second identity and the bounds for the exit time.
func TestExit(t *testing.T) {
	tau, s, s2 := ExitTime(newRNG(4), 3, 7, 100_000)
	near(t, "mean S_tau", s, 0, 0.05)
	near(t, "Wald 2", s2, tau/3, 0.02*s2)
	if tau < 63 || tau > 96 {
		t.Fatalf("exit time %g outside [63, 96]", tau)
	}
}

// Section 10.7: Doob's inequality holds, and E|S_100| has its exact value.
func TestDoob(t *testing.T) {
	near(t, "E|S_100|", AbsMeanWalk(100), 7.9589237, 1e-6)
	levels := []int{10, 15, 20, 25, 30}
	tail, meanAbs, meanMax2 := MaxAbsWalk(newRNG(5), 100, 200_000, levels)
	near(t, "mean |S_100|", meanAbs, AbsMeanWalk(100), 0.05)
	for j, l := range levels {
		if float64(l)*tail[j] > AbsMeanWalk(100) {
			t.Fatalf("Doob fails at %d", l)
		}
	}
	if meanMax2 > 400 {
		t.Fatalf("L^2 inequality fails: %g", meanMax2)
	}
}

// Section 10.8: the tails lie under the Azuma bounds.
func TestAzuma(t *testing.T) {
	z := EmptyBins(newRNG(6), 100, 100, 100_000)
	mean := 100 * math.Pow(0.99, 100)
	ss := []float64{2, 4, 6, 8, 10}
	for j, p := range TailFrom(z, mean, ss) {
		if p > Azuma(ss[j], 1, 100) {
			t.Fatalf("bins tail at %g", ss[j])
		}
	}
	m, v := Polya(newRNG(7), 1000, 100_000)
	near(t, "Polya mean", m, 0.5, 0.003)
	near(t, "Polya variance", v, 1.0/12, 0.002)
}

func TestPrint(t *testing.T) {
	const runs = 1_000_000
	for _, c := range []struct {
		name string
		s    Strategy
	}{{"flat 100", Flat(100)}, {"stop ahead or 100", StopAhead(100)}, {"doubling 10", Doubling(10)}} {
		m, ahead, worst := Play(newRNG(1), c.s, runs)
		t.Logf("seed 1 %s: mean %.4f ahead %.4f worst %d", c.name, m, ahead, worst)
	}
	for _, p := range []float64{0.5, 0.49, 0.45} {
		ruin, dur := SimulateRuin(newRNG(2), 10, 20, p, 200_000)
		t.Logf("seed 2 ruin i=10 N=20 p=%.2f: formula %.4f sim %.4f; duration %.2f sim %.2f",
			p, RuinProb(10, 20, p), ruin, MeanDuration(10, 20, p), dur)
	}
	t.Logf("ABRACADABRA %d overlaps %v", WaitingTime("ABRACADABRA", 26), Overlaps("ABRACADABRA"))
	rng := newRNG(3)
	for _, w := range []string{"HT", "HH", "HTH", "HHH", "HTHT"} {
		t.Logf("seed 3 %s: casino %d sim %.3f", w, WaitingTime(w, 2), SimulateWaiting(rng, w, "HT", 200_000))
	}
	tau, s, s2 := ExitTime(newRNG(4), 3, 7, 100_000)
	t.Logf("seed 4 exit (-3,7) uniform steps: E tau %.3f E S %.4f E S^2 %.3f E S^2/sigma^2 %.3f", tau, s, s2, 3*s2)
	levels := []int{10, 15, 20, 25, 30}
	tail, meanAbs, meanMax2 := MaxAbsWalk(newRNG(5), 100, 200_000, levels)
	t.Logf("seed 5 E|S_100| exact %.4f sim %.4f; E max S^2 %.3f", AbsMeanWalk(100), meanAbs, meanMax2)
	for j, l := range levels {
		t.Logf("  level %d: P(max|S|>=l) %.5f Doob %.4f Kolmogorov %.4f", l, tail[j], AbsMeanWalk(100)/float64(l), 100/float64(l*l))
	}
	z := EmptyBins(newRNG(6), 100, 100, 100_000)
	mean := 100 * math.Pow(0.99, 100)
	ss := []float64{2, 4, 6, 8, 10}
	sum, sq := 0.0, 0.0
	for _, x := range z {
		sum += float64(x)
		sq += float64(x * x)
	}
	n := float64(len(z))
	t.Logf("seed 6 empty bins: E %.4f sim mean %.4f sd %.4f", mean, sum/n, math.Sqrt(sq/n-(sum/n)*(sum/n)))
	for j, p := range TailFrom(z, mean, ss) {
		t.Logf("  s=%g: tail %.5f Azuma %.4f", ss[j], p, Azuma(ss[j], 1, 100))
	}
	m, v := Polya(newRNG(7), 1000, 100_000)
	t.Logf("seed 7 Polya n=1000: mean %.5f variance %.5f (1/12 = %.5f)", m, v, 1.0/12)
}
