package counting

import (
	"fmt"
	"math"
	"math/big"
	"math/rand/v2"
	"sort"
	"testing"
)

// TestNumbersMatchingCounts checks the counts of Section 10.1 and of the
// exercises: the matchings of K_4 by size, of K_{2,2}, K_{3,3}, C_4 and C_6,
// and the formula sum_k C(n,k)^2 k! for K_{n,n}.
func TestNumbersMatchingCounts(t *testing.T) {
	if got := fmt.Sprint(MatchingsBySize(Complete(4))); got != "[1 6 3]" {
		t.Fatalf("K_4 by size: %s", got)
	}
	want := map[string]int64{"K22": 7, "K33": 34, "C4": 7, "C6": 18}
	got := map[string]int64{
		"K22": CountMatchings(CompleteBipartite(2, 2)).Int64(),
		"K33": CountMatchings(CompleteBipartite(3, 3)).Int64(),
		"C4":  CountMatchings(Cycle(4)).Int64(),
		"C6":  CountMatchings(Cycle(6)).Int64(),
	}
	for k, w := range want {
		if got[k] != w {
			t.Fatalf("%s: got %d, want %d", k, got[k], w)
		}
	}
	for n := 1; n <= 6; n++ {
		sum := new(big.Int)
		for k := 0; k <= n; k++ {
			b := new(big.Int).Binomial(int64(n), int64(k))
			term := new(big.Int).Mul(b, b)
			term.Mul(term, new(big.Int).MulRange(1, int64(k)))
			sum.Add(sum, term)
		}
		if c := CountMatchings(CompleteBipartite(n, n)); c.Cmp(sum) != 0 {
			t.Fatalf("K_{%d,%d}: %v against %v", n, n, c, sum)
		}
	}
}

// TestNumbersFibonacci checks that the path with n vertices has F_{n+1}
// matchings for n = 2, ..., 30, with F_1 = F_2 = 1, and that the ratios of
// the path with 8 vertices are those of Section 10.1.
func TestNumbersFibonacci(t *testing.T) {
	a, b := int64(1), int64(1)
	for n := 2; n <= 30; n++ {
		a, b = b, a+b
		if c := CountMatchings(Path(n)).Int64(); c != b {
			t.Fatalf("P_%d: got %d, want %d", n, c, b)
		}
	}
	if got := fmt.Sprint(MatchingRatios(Path(8))); got != "[1/2 2/3 3/5 5/8 8/13 13/21 21/34]" {
		t.Fatalf("ratios of P_8: %s", got)
	}
}

// TestNumbersGrid checks the 10012 matchings of the 4 x 4 grid by both
// methods, and the number of matchings of the 10 x 10 grid quoted in Section
// 10.1.
func TestNumbersGrid(t *testing.T) {
	if a, b := CountMatchings(Grid(4, 4)).Int64(), GridMatchings(4, 4).Int64(); a != 10012 || b != 10012 {
		t.Fatalf("4 x 4 grid: %d and %d", a, b)
	}
	for r := 1; r <= 5; r++ {
		for c := 1; c <= 5; c++ {
			if CountMatchings(Grid(r, c)).Cmp(GridMatchings(r, c)) != 0 {
				t.Fatalf("grid %d x %d: the two methods differ", r, c)
			}
		}
	}
	if got := GridMatchings(10, 10).String(); got != "2172138783673094193937750015" {
		t.Fatalf("10 x 10 grid: %s", got)
	}
	// The matchings of K_n satisfy a(n) = a(n-1) + (n-1) a(n-2), by the
	// partner of the vertex n.
	a, b := big.NewInt(1), big.NewInt(1)
	for n := 2; n <= 100; n++ {
		c := new(big.Int).Mul(big.NewInt(int64(n-1)), a)
		a, b = b, c.Add(c, b)
	}
	if CountMatchings(Complete(10)).Int64() != 9496 {
		t.Fatalf("K_10: %v", CountMatchings(Complete(10)))
	}
	got := fmt.Sprintf("%d %.4s", len(b.String()), b.String())
	t.Log(got)
	if got != "83 2405" {
		t.Fatalf("K_100: %s", got)
	}
}

// TestNumbersPathVariance checks the exact relative variance of the product
// estimator on P_8 with s = 448 and the bound of thm:cntg-product-estimator,
// (1 + 1/s)^7 - 1, against eps^2/8 for eps = 1/2.
func TestNumbersPathVariance(t *testing.T) {
	rho := MatchingRatios(Path(8))
	v, _ := RelVar(rho, 448).Float64()
	bound := math.Pow(1+1.0/448, 7) - 1
	t.Logf("relative variance %.5f, bound %.5f, eps^2/8 = %.5f", v, bound, 1.0/32)
	if math.Abs(v-0.01037) > 5e-6 || math.Abs(bound-0.01573) > 5e-6 || bound > 1.0/32 {
		t.Fatalf("variance %v, bound %v", v, bound)
	}
}

// TestNumbersPathSimulation runs the product estimator on P_8 with s = 448
// exact samples for each ratio, 10000 times with the generator
// rand.NewPCG(2026, 10), as in Section 10.3.
func TestNumbersPathSimulation(t *testing.T) {
	rng := rand.New(rand.NewPCG(2026, 10))
	runs := 10000
	sum, sq, in50, in10 := 0.0, 0.0, 0, 0
	for r := 0; r < runs; r++ {
		f, _ := ProductMatchings(Path(8), 448, rng)
		sum += f
		sq += f * f
		if math.Abs(f-34) <= 17 {
			in50++
		}
		if math.Abs(f-34) <= 3.4 {
			in10++
		}
	}
	m := sum / float64(runs)
	sd := math.Sqrt((sq - float64(runs)*m*m) / float64(runs-1))
	got := fmt.Sprintf("%.2f %.2f %.2f %d %d", m, 1.96*sd/math.Sqrt(float64(runs)), sd, in50, in10)
	t.Log(got)
	if got != "34.35 0.07 3.53 9999 6709" {
		t.Fatalf("simulation: %s", got)
	}
}

// TestNumbersKarpLubyExample checks the formula of Section 10.5: the sizes 4,
// 4, 4, the count 9, the numbers of trials and runs for eps = 1/4 and delta =
// 1/20, and five runs and a median with rand.NewPCG(2026, 50).
func TestNumbersKarpLubyExample(t *testing.T) {
	f := DNF{N: 4, Clauses: []Clause{{Pos: 0b0011}, {Pos: 0b0100, Neg: 0b0010}, {Pos: 0b1100}}}
	sz, tot := f.Sizes()
	if fmt.Sprint(sz, tot, f.Count()) != "[4 4 4] 12 9" {
		t.Fatalf("sizes %v %d count %d", sz, tot, f.Count())
	}
	n, r := KLTrials(3, 0.25, 0.05)
	if n != 192 || r != 25 {
		t.Fatalf("trials %d runs %d", n, r)
	}
	rng := rand.New(rand.NewPCG(2026, 50))
	z := []float64{}
	for i := 0; i < 5; i++ {
		z = append(z, KarpLuby(f, n, rng))
	}
	got := fmt.Sprint(z, KarpLubyMedian(f, 0.25, 0.05, rng))
	t.Log(got)
	if got != "[8.6875 9.25 8.375 8.5625 9.8125] 9.125" {
		t.Fatalf("runs: %s", got)
	}
	f2 := DNF{N: 3, Clauses: []Clause{{Pos: 0b011}, {Pos: 0b110}}}
	if f2.Count() != 3 {
		t.Fatalf("two clauses: %d", f2.Count())
	}
}

// TestNumbersKarpLubyRandom compares the median estimator of
// thm:cntg-karp-luby, with eps = 1/4 and delta = 1/20, with the exact count
// for 1000 random formulas with 4 to 12 variables and 1 to 8 clauses of 1 to
// 4 literals, drawn with rand.NewPCG(2026, 51).
func TestNumbersKarpLubyRandom(t *testing.T) {
	rng := rand.New(rand.NewPCG(2026, 51))
	bad := 0
	worst := 0.0
	for k := 0; k < 1000; k++ {
		f := RandomDNF(4+rng.IntN(9), 1+rng.IntN(8), 4, rng)
		exact := float64(f.Count())
		est := KarpLubyMedian(f, 0.25, 0.05, rng)
		e := math.Abs(est-exact) / exact
		worst = math.Max(worst, e)
		if e > 0.25 {
			bad++
		}
	}
	got := fmt.Sprintf("%d %.4f", bad, worst)
	t.Logf("outside 25%%: %d of 1000, largest relative error %.4f", bad, worst)
	if got != "0 0.0500" {
		t.Fatalf("random formulas: %s", got)
	}
}

// matchingKey codes a matching of a graph with at most 8 vertices as a
// number.
func matchingKey(m Matching) uint64 {
	var k uint64
	for _, e := range m {
		a, b := e[0], e[1]
		if a > b {
			a, b = b, a
		}
		k |= 1 << uint(8*a+b)
	}
	return k
}

// chiSquareUniform returns the chi-squared statistic of the counts against
// the uniform law on cells cells.
func chiSquareUniform(counts map[uint64]int, cells, total int) float64 {
	e := float64(total) / float64(cells)
	x := float64(cells-len(counts)) * e
	for _, c := range counts {
		x += (float64(c) - e) * (float64(c) - e) / e
	}
	return x
}

// TestNumbersJVVSampler runs the sampler of Section 10.6 on the 18 matchings
// of C_6, with the depth bound d = 6, eta = 1/(2d+2) = 1/14, a counter whose
// answers are within the factor e^eta of the truth, and at most R = 27 trials
// for each sample. It draws 18000 samples with rand.NewPCG(2026, 61) and
// compares the counts with the uniform law.
func TestNumbersJVVSampler(t *testing.T) {
	c := NewCounter(Cycle(6))
	eta := 1.0 / 14
	rng := rand.New(rand.NewPCG(2026, 61))
	est := NoisyCounter(c, eta, rng)
	counts := map[uint64]int{}
	fails, trials := 0, 0
	for i := 0; i < 18000; i++ {
		m, used, ok := JVVSample(c, est, eta, 6, 27, rng)
		trials += used
		if !ok {
			fails++
			continue
		}
		counts[matchingKey(m)]++
	}
	x := chiSquareUniform(counts, 18, 18000-fails)
	acc := float64(18000-fails) / float64(trials)
	half := 1.96 * math.Sqrt(acc*(1-acc)/float64(trials))
	got := fmt.Sprintf("%d %d %.2f %.4f %d %.4f", len(counts), fails, x, acc, trials, half)
	t.Log(got)
	if got != "18 0 13.31 0.3938 45704 0.0045" || x > 40.79 {
		t.Fatalf("sampler: %s", got)
	}
}

// TestNumbersGridEstimate runs the product estimator on the 4 x 4 grid with
// eps = 1/2 and s = 64*24/eps^2 = 6144, as in exr:cntg-grid, 20 times with
// rand.NewPCG(2026, 70).
func TestNumbersGridEstimate(t *testing.T) {
	rng := rand.New(rand.NewPCG(2026, 70))
	var z []float64
	for r := 0; r < 20; r++ {
		f, _ := ProductMatchings(Grid(4, 4), 6144, rng)
		z = append(z, f)
	}
	in := 0
	for _, f := range z {
		if math.Abs(f-10012) <= 0.25*10012 {
			in++
		}
	}
	sort.Float64s(z)
	got := fmt.Sprintf("%d %.0f %.0f %.0f", in, z[0], (z[9]+z[10])/2, z[19])
	t.Log(got)
	if got != "20 9440 9894 11169" {
		t.Fatalf("grid: %s", got)
	}
}

// TestNumbersColourings checks the colouring counts of Section 10.7 and runs
// the estimator of thm:cntg-colourings for the 5-colourings of C_6 with eps =
// 1/2: tolerance 1/72, s = 27648, T = 110 steps of Glauber dynamics, 10 runs
// with rand.NewPCG(2026, 80).
func TestNumbersColourings(t *testing.T) {
	got := fmt.Sprint(CountColourings(Cycle(5), 3), CountColourings(Cycle(6), 3), CountColourings(Path(5), 3),
		CountColourings(Path(6), 3), CountColourings(Cycle(6), 5), ColouringRatios(Cycle(5), 3))
	if got != "30 66 48 96 4100 [2/3 2/3 2/3 2/3 5/8]" {
		t.Fatalf("counts: %s", got)
	}
	tol, s := JVVSamples(6, 0.5)
	if tol != 1.0/72 || s != 27648 || MixingBound(6, 2, 5, tol) != 110 {
		t.Fatalf("tol %v s %d T %d", tol, s, MixingBound(6, 2, 5, tol))
	}
	rng := rand.New(rand.NewPCG(2026, 80))
	worst, sum, sq := 0.0, 0.0, 0.0
	for r := 0; r < 10; r++ {
		f := ProductColourings(Cycle(6), 5, s, tol, true, rng)
		sum += f
		sq += f * f
		worst = math.Max(worst, math.Abs(f-4100)/4100)
	}
	sd := math.Sqrt((sq - sum*sum/10) / 9)
	got = fmt.Sprintf("%.1f %.4f %.1f", sum/10, worst, 1.96*sd/math.Sqrt(10))
	t.Log(got)
	if got != "4096.7 0.0115 16.3" {
		t.Fatalf("colourings: %s", got)
	}
}

// countIndependent counts the independent sets of g by trying all subsets of
// the vertices.
func countIndependent(g *Graph) int {
	n := 0
	for s := 0; s < 1<<g.N; s++ {
		ok := true
		for _, e := range g.Edges {
			if s>>e[0]&1 == 1 && s>>e[1]&1 == 1 {
				ok = false
				break
			}
		}
		if ok {
			n++
		}
	}
	return n
}

// TestNumbersExercises checks the values that the exercises, their solutions
// and the checks use.
func TestNumbersExercises(t *testing.T) {
	// exr:cntg-p4-ratio.
	rho := MatchingRatios(Path(4))
	v := RelVar(rho, 10)
	b := new(big.Rat).SetFrac64(1331-1000, 1000)
	got := fmt.Sprint(rho, " ", v, " ", b)
	if got != "[1/2 2/3 3/5] 29/125 331/1000" {
		t.Fatalf("P4: %s", got)
	}
	// exr:cntg-independent-sets: P_3 edge by edge, and C_4.
	p3 := Path(3)
	got = fmt.Sprint(countIndependent(p3.Prefix(0)), countIndependent(p3.Prefix(1)), countIndependent(p3), countIndependent(Cycle(4)))
	if got != "8 6 5 7" {
		t.Fatalf("independent sets: %s", got)
	}
	// exr:cntg-colouring-sharp and chk:cntg-colourings.
	got = fmt.Sprint(ColouringRatios(Complete(3), 3), CountColourings(p3.Prefix(0), 3), CountColourings(p3.Prefix(1), 3), CountColourings(p3, 3))
	if got != "[2/3 2/3 1/2] 27 18 12" {
		t.Fatalf("colourings: %s", got)
	}
	// exr:cntg-exact-sampler: P_3 with eta = 1/8, the count 2 e^{-eta} for
	// the edge 23, and beta = 1/f.
	eta := 1.0 / 8
	z := 2*math.Exp(-eta) + 1
	small, large := math.Exp(-eta)/z, 1/z
	q1, q2 := small, math.Min(large, 1.0/3)
	a := 2*q1 + q2
	tv := q2/a - 1.0/3
	got = fmt.Sprintf("%.6f %.6f %.5f %.5f %.5f", small, large, q1/a, q2/a, tv)
	t.Log(got)
	if got != "0.319168 0.361664 0.32847 0.34305 0.00972" || math.Exp(-2*3*eta)/3 > small {
		t.Fatalf("sampler on P3: %s", got)
	}
	// exr:cntg-two-clauses: x1 x2 or x2 x3 on three variables.
	d := DNF{N: 3, Clauses: []Clause{{Pos: 0b011}, {Pos: 0b110}}}
	sz, tot := d.Sizes()
	got = fmt.Sprint(sz, tot, d.Count(), big.NewRat(d.Count(), int64(tot)), math.Ceil(4*2/0.25))
	if got != "[2 2] 4 3 3/4 32" {
		t.Fatalf("two clauses: %s", got)
	}
}
