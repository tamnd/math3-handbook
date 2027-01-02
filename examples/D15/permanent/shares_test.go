package permanent

import (
	"math"
	"math/rand/v2"
	"testing"
)

// TestAllOnes checks that the ideal weights of K_{n,n} with all
// activities 1 are n.
func TestAllOnes(t *testing.T) {
	for n := 1; n <= 6; n++ {
		for _, row := range IdealWeights(Fill(n, 1)) {
			for _, x := range row {
				if x != float64(n) {
					t.Errorf("n = %d: w* = %v", n, x)
				}
			}
		}
	}
}

// TestNearIdeal checks the extreme shares of cor:jsv-near-ideal.
func TestNearIdeal(t *testing.T) {
	rng := rand.New(rand.NewPCG(21, 22))
	for n := 2; n <= 3; n++ {
		lam := randomLam(rng, n, 0.1)
		hi := IdealWeights(lam)
		for i := range hi {
			for j := range hi[i] {
				hi[i][j] *= 2
			}
		}
		p := NewExact(lam, hi).Shares()[0]
		want := 1 / (1 + 2*float64(n*n))
		t.Logf("n = %d: all w = 2w*, share of M is %.6f, 1/(2n^2+1)"+
			" = %.6f", n, p, want)
		if math.Abs(p-want) > 1e-12 {
			t.Errorf("n = %d: share %v", n, p)
		}
		lo := Copy(hi)
		lo[0][0] /= 4
		q := NewExact(lam, lo).Shares()[1]
		want = 1 / (4*float64(n*n) - 1)
		t.Logf("n = %d: one class at w*/2, its share %.6f, 1/(4n^2-1)"+
			" = %.6f", n, q, want)
		if math.Abs(q-want) > 1e-12 {
			t.Errorf("n = %d: share %v", n, q)
		}
	}
}

// TestSmallPatterns prints the minors and ideal weights of two small
// examples of the text and the exercises.
func TestSmallPatterns(t *testing.T) {
	tri := [][]float64{{1, 1, 0}, {1, 1, 1}, {0, 1, 1}}
	if p := Ryser(tri); p != 3 {
		t.Errorf("per = %v", p)
	}
	for _, a := range [][][]float64{tri, JMinusI(3), JMinusI(4)} {
		n := len(a)
		t.Logf("per = %v", Ryser(a))
		for u := 0; u < n; u++ {
			m := make([]float64, n)
			for v := 0; v < n; v++ {
				m[v] = Ryser(Minor(a, u, v))
			}
			t.Logf("  row %d: minors %v", u, m)
		}
	}
}

// TestSlowSchedule counts the phases of the schedule with the factor
// 1 - 1/(2n) and compares them with the schedule of 12.6.
func TestSlowSchedule(t *testing.T) {
	for n := 1; n <= 10; n++ {
		f := 1 - 1/(2*float64(n))
		if math.Pow(f, float64(n)) < 0.5 {
			t.Errorf("n = %d: (1 - 1/2n)^n < 1/2", n)
		}
		if n == 1 {
			continue
		}
		lf := math.Log(Factorial(n))
		T := int(math.Ceil(lf / -math.Log(f)))
		if math.Pow(f, float64(T)) > 1/Factorial(n) ||
			math.Pow(f, float64(T-1)) <= 1/Factorial(n) {
			t.Errorf("n = %d: T = %d is not the least", n, T)
		}
		ln := int(math.Ceil(2 * float64(n) * lf))
		lg := int(math.Ceil(2 * float64(n) * lf / math.Ln2))
		t.Logf("n = %2d: (1-1/2n)^n = %.4f, T = %d, 2n ln n! -> %d,"+
			" 2n log2 n! -> %d", n, math.Pow(f, float64(n)), T, ln, lg)
	}
}

// hexagon returns the biadjacency matrix of H_1 of Section 11.8, with
// the rows u, x1, b1, x2 and the columns a1, y1, y2, v.
func hexagon() [][]float64 {
	return [][]float64{
		{1, 0, 0, 0},
		{1, 1, 0, 0},
		{0, 1, 1, 1},
		{1, 0, 1, 0},
	}
}

// withFloor sets the activities 0 of a to x.
func withFloor(a [][]float64, x float64) [][]float64 {
	b := Copy(a)
	for i := range b {
		for j := range b[i] {
			if b[i][j] == 0 {
				b[i][j] = x
			}
		}
	}
	return b
}

// TestSampledShares runs the chain with the ideal weights on K_{4,4}
// minus a perfect matching and on H_1, with the activity 1/24 on the
// non-edges, for 10 seeds.
func TestSampledShares(t *testing.T) {
	const steps, seeds = 1000000, 10
	names := []string{"K44-PM", "H1"}
	for k, a := range [][][]float64{JMinusI(4), hexagon()} {
		lam := withFloor(a, 1.0/24)
		w := IdealWeights(lam)
		worst, xs := 0.0, []float64{}
		for s := 0; s < seeds; s++ {
			rng := rand.New(rand.NewPCG(uint64(300+s), 12))
			c := NewChain(lam, w)
			cnt := make([]float64, 17)
			for i := 0; i < steps; i++ {
				c.Step(rng)
				cnt[c.Class()]++
			}
			for _, x := range cnt {
				worst = max(worst, math.Abs(x/steps-1.0/17))
			}
			xs = append(xs, cnt[0]/steps)
		}
		m, sd := 0.0, 0.0
		for _, x := range xs {
			m += x / seeds
		}
		for _, x := range xs {
			sd += (x - m) * (x - m) / (seeds - 1)
		}
		h := 2.262 * math.Sqrt(sd/seeds) // Student t, 9 degrees
		t.Logf("%s: share of M %.5f, 95%% interval [%.5f, %.5f],"+
			" 1/17 = %.5f, largest class error %.5f", names[k], m,
			m-h, m+h, 1.0/17, worst)
		if worst > 0.01 {
			t.Errorf("%s: share error %v", names[k], worst)
		}
	}
}

// TestHexagonGap compares the exact gap of the chain with ideal weights
// on H_1 with the bound of thm:jsv-congestion.
func TestHexagonGap(t *testing.T) {
	for _, x := range []float64{1.0 / 24, 1e-6} {
		lam := withFloor(hexagon(), x)
		e := NewExact(lam, IdealWeights(lam))
		sh := e.Shares()
		t.Logf("H_1, non-edges %.3g: share of M %.5f, gap %.5f", x,
			sh[0], e.Gap())
	}
	b := NewExact(Fill(4, 1), Fill(4, 4))
	t.Logf("K_44 at the start: gap %.5f, bound %.3g", b.Gap(),
		1/(8*64*33*107.0))
}
