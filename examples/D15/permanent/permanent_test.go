package permanent

import (
	"math"
	"math/rand/v2"
	"testing"
)

func TestRyser(t *testing.T) {
	for n := 0; n <= 10; n++ {
		if got := Ryser(Fill(n, 1)); got != Factorial(n) {
			t.Errorf("per J_%d = %v", n, got)
		}
	}
	for n := 1; n <= 12; n++ {
		a := make([][]int64, n)
		for i := range a {
			a[i] = make([]int64, n)
			for j := range a[i] {
				if i != j {
					a[i][j] = 1
				}
			}
		}
		if got := RyserInt(a); got != Derangements(n) {
			t.Errorf("per(J-I) of order %d = %d", n, got)
		}
	}
	rng := rand.New(rand.NewPCG(1, 2))
	for k := 0; k < 100; k++ { // 100 random 0-1 matrices, n = 1, ..., 8
		a := Fill(1+k%8, 0)
		for i := range a {
			for j := range a[i] {
				a[i][j] = float64(rng.IntN(2))
			}
		}
		if x, y := Ryser(a), Brute(a); x != y {
			t.Errorf("Ryser %v, Brute %v", x, y)
		}
	}
	for k := 0; k < 20; k++ {
		a := Fill(6, 0)
		for i := range a {
			for j := range a[i] {
				a[i][j] = rng.Float64()*2 - 1
			}
		}
		x, y := Ryser(a), Brute(a)
		if math.Abs(x-y) > 1e-9 {
			t.Errorf("Ryser %v, Brute %v", x, y)
		}
	}
	if got := Ryser([][]float64{{1, 1}, {1, -1}}); got != 0 {
		t.Errorf("per of the signed matrix = %v", got)
	}
	if Derangements(3) != 2 || Derangements(12) != 176214841 {
		t.Errorf("derangements")
	}
}

// TestEgorychev checks per(B) >= n!/n^n = 2/9 on the doubly stochastic
// 3 by 3 matrices with entries in {0, 1/3, 2/3, 1}, with equality only
// at J/3.
func TestEgorychev(t *testing.T) {
	count, low := 0, math.Inf(1)
	var rec func(k int, a [][]float64)
	rec = func(k int, a [][]float64) {
		if k == 9 {
			for i := 0; i < 3; i++ {
				rs, cs := 0.0, 0.0
				for j := 0; j < 3; j++ {
					rs += a[i][j]
					cs += a[j][i]
				}
				if math.Abs(rs-1) > 1e-12 || math.Abs(cs-1) > 1e-12 {
					return
				}
			}
			count++
			p := Ryser(a)
			low = min(low, p)
			flat := true
			for i := range a {
				for j := range a[i] {
					flat = flat && a[i][j] == 1.0/3
				}
			}
			if p < 2.0/9-1e-12 || (!flat && p < 2.0/9+1e-12) {
				t.Errorf("per = %v for %v", p, a)
			}
			return
		}
		for x := 0; x <= 3; x++ {
			a[k/3][k%3] = float64(x) / 3
			rec(k+1, a)
		}
	}
	rec(0, Fill(3, 0))
	t.Logf("%d matrices, least permanent %.6f", count, low)
}

func randomLam(rng *rand.Rand, n int, lo float64) [][]float64 {
	a := Fill(n, 0)
	for i := range a {
		for j := range a[i] {
			a[i][j] = lo + (1-lo)*rng.Float64()
		}
	}
	return a
}

func TestIdealShares(t *testing.T) {
	rng := rand.New(rand.NewPCG(3, 4))
	for n := 1; n <= 4; n++ {
		lam := randomLam(rng, n, 0.05)
		e := NewExact(lam, IdealWeights(lam))
		if !e.Balanced(1e-9) {
			t.Errorf("n = %d: not reversible", n)
		}
		for k, s := range e.Shares() {
			if math.Abs(s*float64(n*n+1)-1) > 1e-9 {
				t.Errorf("n = %d: share %d is %v", n, k, s)
			}
		}
	}
}

func TestOnePhase(t *testing.T) {
	w := IdealWeights(JMinusI(3))
	for _, row := range w {
		for _, x := range row {
			if math.Abs(x-2) > 1e-12 {
				t.Errorf("w* = %v, want 2", x)
			}
		}
	}
	r := math.Pow(2, -1.0/6)
	lam := Fill(3, 1)
	for i := range lam {
		lam[i][i] = r
	}
	z := Ryser(lam)
	if math.Abs(z-(r*r*r+3*r+2)) > 1e-12 {
		t.Errorf("Z_1 = %v", z)
	}
	w1 := IdealWeights(lam)
	t.Logf("r = %.6f, Z_1 = %.6f, X_1 = %.6f", r, z, z/6)
	t.Logf("w*_1 diagonal %.5f, off %.5f", w1[0][0], w1[0][1])
	for _, row := range w1 {
		for _, x := range row {
			if x > 3*math.Sqrt2 || x < 3/math.Sqrt2 {
				t.Errorf("w*_1 = %v is not within sqrt 2 of 3", x)
			}
		}
	}
}

// near returns w* times factors in [1/c, c].
func near(rng *rand.Rand, lam [][]float64, c float64) [][]float64 {
	w := IdealWeights(lam)
	for i := range w {
		for j := range w[i] {
			w[i][j] *= math.Pow(c, 2*rng.Float64()-1)
		}
	}
	return w
}

func TestCongestion(t *testing.T) {
	rng := rand.New(rand.NewPCG(5, 6))
	for n := 2; n <= 5; n++ {
		worstA, worstB := 0.0, 0.0
		trials := 20
		if n == 5 {
			trials = 2
		}
		for k := 0; k < trials; k++ {
			lam := randomLam(rng, n, 0.01)
			w := near(rng, lam, 2)
			if k == 0 {
				w = IdealWeights(lam)
			}
			e := NewExact(lam, w)
			ra, rb, la, lb, ok := e.Congestion()
			if !ok {
				t.Fatalf("n = %d: a path step is not a move", n)
			}
			if 2*la > 3*n || lb > n {
				t.Errorf("n = %d: lengths %d %d", n, la, lb)
			}
			worstA = max(worstA, ra/float64(n*n))
			worstB = max(worstB, rb/float64(n*n))
		}
		t.Logf("n = %d: max rhoA/n^2 = %.3f, max rhoB/n^2 = %.3f",
			n, worstA, worstB)
		if worstA > 8 || worstB > 16 {
			t.Errorf("n = %d: congestion above the bound", n)
		}
	}
}

func TestSplitAndGap(t *testing.T) {
	rng := rand.New(rand.NewPCG(7, 8))
	for n := 2; n <= 4; n++ {
		lam := randomLam(rng, n, 0.01)
		e := NewExact(lam, near(rng, lam, 2))
		// the injection (x, F) -> (phi, H) keeps pi(x) pi(F)
		seen := map[[2]int]bool{}
		for i := range e.States {
			if e.Class(i) == 0 {
				continue
			}
			for j := range e.States {
				if e.Class(j) != 0 {
					continue
				}
				x, F := e.States[i], e.States[j]
				path := PathB(x, F)
				phi := path[len(path)-1]
				H := append([]int(nil), F...)
				for u := range x {
					if x[u] != phi[u] {
						H[u] = x[u]
					}
				}
				a, b := e.Index[key(phi)], e.Index[key(H)]
				if e.Class(a) != 0 || e.Class(b) != e.Class(i) {
					t.Fatalf("phi or H is in the wrong class")
				}
				if seen[[2]int{a, b}] {
					t.Fatalf("the map is not one to one")
				}
				seen[[2]int{a, b}] = true
				d := e.Pi[i]*e.Pi[j] - e.Pi[a]*e.Pi[b]
				if math.Abs(d) > 1e-12*e.Pi[i]*e.Pi[j] {
					t.Fatalf("weights differ")
				}
			}
		}
		worst := 0.0
		for k := 0; k < 200; k++ {
			f := make([]float64, len(e.States))
			for i := range f {
				f[i] = rng.NormFloat64()
			}
			v, b := e.Split(f)
			if v > b*(1+1e-12) {
				t.Errorf("n = %d: Var %v above %v", n, v, b)
			}
			worst = max(worst, v/b)
		}
		p := e.Shares()[0]
		n3 := float64(n * n * n)
		bound := 1 / (24*n3/(p*p) + 64*n3/p)
		gap := e.Gap()
		t.Logf("n = %d: %d states, p = %.4f, max Var/bound %.3f, "+
			"gap %.3e, proved %.3e", n, len(e.States), p, worst, gap, bound)
		if gap < bound {
			t.Errorf("n = %d: gap %v below %v", n, gap, bound)
		}
		if p < 1/(1+2*float64(n*n)) {
			t.Errorf("n = %d: p = %v", n, p)
		}
		for _, s := range e.Shares()[1:] {
			if s < 1/(4*float64(n*n)+2) {
				t.Errorf("n = %d: share %v", n, s)
			}
		}
	}
}

// TestChainLaw runs the chain and compares the class shares with the
// exact ones.
func TestChainLaw(t *testing.T) {
	rng := rand.New(rand.NewPCG(9, 10))
	lam := randomLam(rng, 3, 0.1)
	w := near(rng, lam, 2)
	sh := NewExact(lam, w).Shares()
	c := NewChain(lam, w)
	const steps = 2000000
	cnt := make([]float64, 10)
	for k := 0; k < steps; k++ {
		c.Step(rng)
		cnt[c.Class()]++
	}
	worst := 0.0
	for k := range cnt {
		worst = max(worst, math.Abs(cnt[k]/steps-sh[k]))
	}
	t.Logf("largest share error %.5f in %d steps", worst, steps)
	if worst > 0.005 {
		t.Errorf("shares differ by %v", worst)
	}
}

func randomZeroOne(rng *rand.Rand, n int, q float64) [][]float64 {
	for {
		a := Fill(n, 0)
		for i := range a {
			for j := range a[i] {
				if rng.Float64() < q {
					a[i][j] = 1
				}
			}
		}
		if HasPerfect(a) {
			return a
		}
	}
}

// relErrors estimates per(a) for each matrix and returns the relative
// errors against Ryser's formula.
func relErrors(mats [][][]float64, steps int, seed uint64) []float64 {
	var out []float64
	for k, a := range mats {
		got := Estimate(a, Params{Steps: steps, Seed: seed + uint64(k)})
		out = append(out, math.Abs(got/Ryser(a)-1))
	}
	return out
}

func TestEstimate(t *testing.T) {
	rng := rand.New(rand.NewPCG(11, 12))
	var mats [][][]float64
	for k := 0; k < 30; k++ { // n = 3, 4, 5, ten matrices each
		mats = append(mats, randomZeroOne(rng, 3+k%3, 0.6))
	}
	errs := relErrors(mats, 50000, 0)
	for k, e := range errs {
		t.Logf("n = %d, per = %v, relative error %.4f",
			len(mats[k]), Ryser(mats[k]), e)
		if e > 0.2 {
			t.Errorf("relative error %v", e)
		}
	}
	if Estimate([][]float64{{1, 1}, {0, 0}}, Params{Steps: 10}) != 0 {
		t.Errorf("no perfect matching, estimate not 0")
	}
}

func TestEstimateReal(t *testing.T) {
	rng := rand.New(rand.NewPCG(13, 14))
	var mats [][][]float64
	for k := 0; k < 6; k++ { // n = 3, 4, entries 0 or in [1/2, 2]
		a := randomZeroOne(rng, 3+k%2, 0.7)
		for i := range a {
			for j := range a[i] {
				a[i][j] *= 0.5 + 1.5*rng.Float64()
			}
		}
		mats = append(mats, a)
	}
	for k, e := range relErrors(mats, 100000, 100) {
		t.Logf("n = %d, per = %.4f, relative error %.4f",
			len(mats[k]), Ryser(mats[k]), e)
		if e > 0.2 {
			t.Errorf("relative error %v", e)
		}
	}
}

// TestEstimateSeeds runs the estimate on J - I of order 3, whose
// permanent is 2, with 20 seeds, and logs the mean and the 95% interval
// of Student with 19 degrees of freedom.
func TestEstimateSeeds(t *testing.T) {
	a := JMinusI(3)
	const runs = 20
	var xs []float64
	for s := 0; s < runs; s++ {
		prm := Params{Steps: 20000, Seed: 1000 + uint64(s)}
		xs = append(xs, Estimate(a, prm))
	}
	m, v := 0.0, 0.0
	for _, x := range xs {
		m += x / runs
	}
	for _, x := range xs {
		v += (x - m) * (x - m) / (runs - 1)
	}
	h := 2.093 * math.Sqrt(v/runs) // t quantile 0.975, 19 d.f.
	t.Logf("per(J-I) = 2: mean %.4f, 95%% interval [%.4f, %.4f]",
		m, m-h, m+h)
	if m-h > 2 || m+h < 2 {
		t.Errorf("the interval misses 2")
	}
}
