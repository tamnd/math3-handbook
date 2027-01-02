package bayesian

import (
	"fmt"
	"math"
	"math/big"
	"math/rand"
	"sort"
	"strings"
	"testing"

	"github.com/tamnd/math3-handbook/examples/C21/lemke"
)

func mat(rows ...[]int64) [][]*big.Rat {
	out := make([][]*big.Rat, len(rows))
	for i, r := range rows {
		out[i] = make([]*big.Rat, len(r)/2)
		for j := range out[i] {
			out[i][j] = big.NewRat(r[2*j], r[2*j+1])
		}
	}
	return out
}

// The game of ex:bayg-two-types: its ex ante form is the 2 x 4 game of the text, and support enumeration finds
// three equilibria, which give the three Bayes-Nash equilibria of the example.
func TestTwoTypes(t *testing.T) {
	u1 := mat([]int64{2, 1, 0, 1}, []int64{0, 1, 1, 1})
	u2x := mat([]int64{1, 1, 0, 1}, []int64{0, 1, 2, 1})
	u2y := mat([]int64{0, 1, 2, 1}, []int64{1, 1, 0, 1})
	half := R(1, 2)
	g := ExAnte([]*big.Rat{half, half}, [][][]*big.Rat{u1, u1}, [][][]*big.Rat{u2x, u2y})
	wantA := mat([]int64{2, 1, 1, 1, 1, 1, 0, 1}, []int64{0, 1, 1, 2, 1, 2, 1, 1})
	wantB := mat([]int64{1, 2, 3, 2, 0, 1, 1, 1}, []int64{1, 2, 0, 1, 3, 2, 1, 1})
	for i := range wantA {
		for j := range wantA[i] {
			if g.A[i][j].Cmp(wantA[i][j]) != 0 || g.B[i][j].Cmp(wantB[i][j]) != 0 {
				t.Fatalf("entry (%d, %d): got %v, %v", i, j, g.A[i][j], g.B[i][j])
			}
		}
	}
	eqs, _ := lemke.SupportEnumeration(g)
	if len(eqs) != 3 {
		t.Fatalf("found %d equilibria", len(eqs))
	}
	// each equilibrium as "P(T); P(x plays L), P(y plays L)"
	var got []string
	for _, e := range eqs {
		if !lemke.IsEquilibrium(g, e) {
			t.Fatalf("not an equilibrium: %v", e.Key())
		}
		b := Behavior(e.Y, 2, 2)
		got = append(got, fmt.Sprintf("%s; %s, %s", e.X[0].RatString(), b[0][0].RatString(), b[1][0].RatString()))
	}
	sort.Strings(got)
	want := []string{"1/3; 0, 2/3", "1; 1, 0", "2/3; 2/3, 0"}
	if strings.Join(got, " | ") != strings.Join(want, " | ") {
		t.Fatalf("equilibria %v, want %v", got, want)
	}
}

// Uniform values: both auctions give (n-1)/(n+1), and a bidder pays (n-1) v^n / n on average.
func TestUniformRevenue(t *testing.T) {
	for _, n := range []int{2, 3, 5} {
		want := R(int64(n-1), int64(n+1))
		if r := SecondPriceRevenue(v, n); r.Cmp(want) != 0 {
			t.Fatalf("n = %d: second-price revenue %v", n, r)
		}
		if r := FirstPriceRevenue(v, n); r.Cmp(want) != 0 {
			t.Fatalf("n = %d: first-price revenue %v", n, r)
		}
		pay := make(Poly, n+1)
		for k := range pay {
			pay[k] = new(big.Rat)
		}
		pay[n] = R(int64(n-1), int64(n))
		if !Pay(v, n).Equal(pay) {
			t.Fatalf("n = %d: payment %v", n, Pay(v, n))
		}
	}
}

// The simulation of 10^5 auctions for each n, with a fixed seed, agrees with the exact revenues within four
// standard errors.
func TestSimulation(t *testing.T) {
	rng := rand.New(rand.NewSource(6))
	for _, n := range []int{2, 3, 5} {
		s, ss, f, sf := Simulate(rng, n, 100000)
		exact := float64(n-1) / float64(n+1)
		if math.Abs(s-exact) > 4*ss || math.Abs(f-exact) > 4*sf {
			t.Fatalf("n = %d: %.5f ± %.5f and %.5f ± %.5f, exact %.5f", n, s, ss, f, sf, exact)
		}
		t.Logf("n = %d: second price %.5f ± %.5f, first price %.5f ± %.5f, exact %.5f", n, s, ss, f, sf, exact)
	}
}

// ex:bayg-first-price-nonuniform: F(v) = (v + v^2)/2 and two bidders. The bid is v(3 + 4v) / (6(1 + v)), and both
// auctions give 17/40.
func TestNonuniform(t *testing.T) {
	F := P(0, 1, 1, 2, 1, 2)
	if r := FirstPriceRevenue(F, 2); r.Cmp(R(17, 40)) != 0 {
		t.Fatalf("first-price revenue %v", r)
	}
	if r := SecondPriceRevenue(F, 2); r.Cmp(R(17, 40)) != 0 {
		t.Fatalf("second-price revenue %v", r)
	}
	// beta G = v^2 (3 + 4v) / 12 with G = F
	if !Pay(F, 2).Equal(P(0, 1, 0, 1, 1, 4, 1, 3)) {
		t.Fatalf("beta G = %v", Pay(F, 2))
	}
	for _, x := range []*big.Rat{R(1, 2), R(1, 1)} {
		G := F.At(x)
		beta := new(big.Rat).Quo(Pay(F, 2).At(x), G)
		num := new(big.Rat).Mul(x, new(big.Rat).Add(R(3, 1), new(big.Rat).Mul(R(4, 1), x)))
		den := new(big.Rat).Mul(R(6, 1), new(big.Rat).Add(R(1, 1), x))
		if beta.Cmp(new(big.Rat).Quo(num, den)) != 0 {
			t.Fatalf("beta(%v) = %v", x, beta)
		}
	}
	if b := new(big.Rat).Quo(Pay(F, 2).At(R(1, 2)), F.At(R(1, 2))); b.Cmp(R(5, 18)) != 0 {
		t.Fatalf("beta(1/2) = %v", b)
	}
	if b := new(big.Rat).Quo(Pay(F, 2).At(R(1, 1)), F.At(R(1, 1))); b.Cmp(R(7, 12)) != 0 {
		t.Fatalf("beta(1) = %v", b)
	}
}

var sigmas = []float64{1, 0.5, 0.1, 0.05, 0.01}

// The counts of sec:bayg-global-games and of the solution of exr:bayg-global-compute.
func TestGlobalCounts(t *testing.T) {
	counts := []int{14, 20, 66, 123, 571}
	slopes := []float64{0.2200, 0.3607, 0.7383, 0.8494, 0.9658}
	estimates := []float64{13.2, 19.6, 66.0, 122.8, 575.0}
	for i, s := range sigmas {
		up, down := Orbit(1, s, 1e-9), Orbit(0, s, 1e-9)
		if len(up)-1 != counts[i] || len(down)-1 != counts[i] {
			t.Fatalf("sigma = %v: %d and %d steps", s, len(up)-1, len(down)-1)
		}
		if math.Abs(Slope(s)-slopes[i]) > 5e-5 || math.Abs(Estimate(s, 1e-9)-estimates[i]) > 0.05 {
			t.Fatalf("sigma = %v: slope %.4f, estimate %.1f", s, Slope(s), Estimate(s, 1e-9))
		}
		for m := range up {
			if math.Abs(up[m]+down[m]-1) > 1e-10 {
				t.Fatalf("sigma = %v: the sequences are not mirror images at %d", s, m)
			}
		}
	}
	up := Orbit(1, 0.1, 1e-9)
	for m, want := range []float64{1, 0.852129, 0.754658, 0.686095, 0.636662, 0.60061} {
		if math.Abs(up[m]-want) > 5e-7 {
			t.Fatalf("term %d is %.6f", m, up[m])
		}
	}
	for _, k := range []float64{0, 0.3, 0.5, 0.9, 1} {
		if math.Abs(Gain(Best(k, 0.1), k, 0.1)) > 1e-12 {
			t.Fatalf("b(%v) is no zero", k)
		}
	}
}

// The dialogue of ex:bayg-dialogue: 1/3, 1/2, 1/3, 1/3, 1/3.
func TestDialogueExample(t *testing.T) {
	m := Model{Weight: []int64{1, 1, 1, 1, 1, 1, 1, 1, 1},
		Cell: [2][]int{{0, 0, 0, 1, 1, 1, 2, 2, 2}, {0, 0, 0, 0, 1, 1, 2, 2, 3}}}
	E := []bool{false, false, true, true, false, false, false, false, false}
	var got []string
	for _, q := range Dialogue(m, E, 0) {
		got = append(got, q.RatString())
	}
	if strings.Join(got, " ") != "1/3 1/2 1/3 1/3 1/3" {
		t.Fatalf("announcements %v", got)
	}
}

// exr:bayg-dialogue: on random models with a common prior every dialogue ends with equal posteriors.
func TestDialogueRandom(t *testing.T) {
	rng := rand.New(rand.NewSource(1982))
	for run := 0; run < 100; run++ {
		n := 6 + rng.Intn(10)
		m := Model{Weight: make([]int64, n), Cell: [2][]int{make([]int, n), make([]int, n)}}
		E := make([]bool, n)
		for w := 0; w < n; w++ {
			m.Weight[w] = 1 + rng.Int63n(5)
			m.Cell[0][w], m.Cell[1][w] = rng.Intn(4), rng.Intn(4)
			E[w] = rng.Intn(2) == 0
		}
		said := Dialogue(m, E, rng.Intn(n))
		k := len(said)
		if said[k-1].Cmp(said[k-2]) != 0 {
			t.Fatalf("run %d: the dialogue ends with %v and %v", run, said[k-2], said[k-1])
		}
	}
}

// The counts of exr:bayg-global-compute.
func Example() {
	for _, s := range sigmas {
		fmt.Printf("sigma = %-4v  steps = %3d  slope = %.4f  estimate = %.1f\n",
			s, len(Orbit(1, s, 1e-9))-1, Slope(s), Estimate(s, 1e-9))
	}
	// Output:
	// sigma = 1     steps =  14  slope = 0.2200  estimate = 13.2
	// sigma = 0.5   steps =  20  slope = 0.3607  estimate = 19.6
	// sigma = 0.1   steps =  66  slope = 0.7383  estimate = 66.0
	// sigma = 0.05  steps = 123  slope = 0.8494  estimate = 122.8
	// sigma = 0.01  steps = 571  slope = 0.9658  estimate = 575.0
}
