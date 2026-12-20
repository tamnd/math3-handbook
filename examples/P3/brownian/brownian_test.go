package brownian

import (
	"math"
	"math/rand/v2"
	"testing"
)

func newRNG(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 2026)) }

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.6f, want %.6f within %g", what, got, want, tol)
	}
}

// covariances returns the sample covariance matrix of the rows of x at the
// given indices.
func covariances(rows [][]float64, idx []int) [][]float64 {
	c := make([][]float64, len(idx))
	for i := range c {
		c[i] = make([]float64, len(idx))
	}
	for _, r := range rows {
		for i, a := range idx {
			for j, b := range idx {
				c[i][j] += r[a] * r[b]
			}
		}
	}
	for i := range c {
		for j := range c[i] {
			c[i][j] /= float64(len(rows))
		}
	}
	return c
}

func TestRescaledWalk(t *testing.T) {
	rng := newRNG(1)
	rows := make([][]float64, 100000)
	for i := range rows {
		rows[i] = RescaledWalk(rng, 100)
	}
	c := covariances(rows, []int{30, 70})
	t.Logf("walk n=100: var W(0.3) %.4f, var W(0.7) %.4f, cov %.4f", c[0][0], c[1][1], c[0][1])
	near(t, "cov W(0.3) W(0.7)", c[0][1], 0.3, 0.01)
	near(t, "var W(0.7)", c[1][1], 0.7, 0.015)
}

func TestLevyCovariance(t *testing.T) {
	rng := newRNG(2)
	rows := make([][]float64, 200000)
	for i := range rows {
		rows[i] = LevyPath(rng, 3)
	}
	idx := []int{1, 2, 3, 4, 5, 6, 7, 8}
	c := covariances(rows, idx)
	worst := 0.0
	for i, a := range idx {
		for j, b := range idx {
			want := float64(min(a, b)) / 8
			worst = max(worst, math.Abs(c[i][j]-want))
		}
	}
	t.Logf("Lévy level 3: largest error of the 64 covariances %.4f", worst)
	if worst > 0.012 {
		t.Errorf("Lévy covariances off by %.4f", worst)
	}
	b := LevyPath(newRNG(3), 10)
	if len(b) != 1025 || b[0] != 0 {
		t.Fatalf("LevyPath length %d start %g", len(b), b[0])
	}
}

func TestRefine(t *testing.T) {
	rng := newRNG(4)
	rows := make([][]float64, 200000)
	for i := range rows {
		rows[i] = Refine(rng, GridPath(rng, 4), 1)
	}
	c := covariances(rows, []int{1, 3, 5, 8})
	t.Logf("refined grid: cov(B(1/8),B(3/8)) %.4f, var B(5/8) %.4f, cov(B(3/8),B(1)) %.4f", c[0][1], c[2][2], c[1][3])
	near(t, "cov B(1/8) B(3/8)", c[0][1], 0.125, 0.006)
	near(t, "var B(5/8)", c[2][2], 0.625, 0.01)
	near(t, "cov B(3/8) B(1)", c[1][3], 0.375, 0.01)
}

func TestQuadVar(t *testing.T) {
	b := LevyPath(newRNG(5), 16)
	q := QuadVar(b)
	t.Logf("quadratic variation, seed 5, mesh 2^-j for j = 0..16: %.4f", q)
	near(t, "QV at mesh 2^-16", q[16], 1, 0.025)
	for _, j := range []int{4, 8, 12, 16} {
		step := 1 << (16 - j)
		var sub []float64
		for k := 0; k <= 1<<16; k += step {
			sub = append(sub, b[k])
		}
		t.Logf("variation at mesh 2^-%d: %.2f (sqrt(2/pi) 2^(j/2) = %.2f)", j, Variation(sub),
			math.Sqrt(2/math.Pi)*math.Pow(2, float64(j)/2))
	}
	// The mean and variance of the sum at mesh 1/n over many paths.
	rng := newRNG(6)
	var s1, s2 float64
	const reps = 20000
	for i := 0; i < reps; i++ {
		v := 0.0
		p := GridPath(rng, 64)
		for k := 1; k <= 64; k++ {
			d := p[k] - p[k-1]
			v += d * d
		}
		s1 += v
		s2 += v * v
	}
	m := s1 / reps
	vr := s2/reps - m*m
	t.Logf("QV at n=64 over %d paths: mean %.4f, variance %.5f (2/64 = %.5f)", reps, m, vr, 2.0/64)
	near(t, "mean QV", m, 1, 0.01)
	near(t, "var QV", vr, 2.0/64, 0.002)
}

func TestWalkMax(t *testing.T) {
	for n := 1; n <= 16; n++ {
		law, cnt := WalkMaxLaw(n), WalkMaxCount(n)
		tot := 0.0
		for a := 0; a <= n; a++ {
			tot += law[a]
			if d := math.Abs(law[a] - float64(cnt[a])/float64(int(1)<<n)); d > 1e-12 {
				t.Errorf("n=%d a=%d: law %.10f, count %d", n, a, law[a], cnt[a])
			}
		}
		near(t, "total", tot, 1, 1e-12)
	}
	t.Logf("n=10 counts: %v", WalkMaxCount(10))
	for _, n := range []int{100, 10000, 1000000} {
		law := WalkMaxLaw(n)
		a := int(math.Ceil(math.Sqrt(float64(n))))
		tail := 0.0
		for k := a; k <= n; k++ {
			tail += law[k]
		}
		t.Logf("P(M_n >= sqrt n) for n=%d: %.4f", n, tail)
	}
	law := WalkMaxLaw(1000000)
	tail := 0.0
	for k := 1000; k <= 1000000; k++ {
		tail += law[k]
	}
	near(t, "P(M_n >= sqrt n), n=10^6", tail, 2*(1-Phi(1)), 0.002)
}

func TestGridHit(t *testing.T) {
	exact := 2 * (1 - Phi(1))
	t.Logf("exact 2(1-Phi(1)) = %.4f", exact)
	prev := 0.0
	for _, n := range []int{10, 100, 1000} {
		p := GridHit(newRNG(7), n, 100000, 1)
		shift := 2 * (1 - Phi(1+0.5826/math.Sqrt(float64(n))))
		t.Logf("grid n=%d: %.4f, error %.4f, error*sqrt(n) %.3f, shifted level %.4f", n, p, exact-p,
			(exact-p)*math.Sqrt(float64(n)), shift)
		if p >= exact || p <= prev {
			t.Errorf("grid estimate %.4f for n=%d out of order", p, n)
		}
		near(t, "shifted level", p, shift, 0.006)
		prev = p
	}
}

func TestExit(t *testing.T) {
	left, mt := ExitLeft(newRNG(8), 1, 2, 1000, 20000)
	t.Logf("exit of (-1, 2): left %.4f (2/3), mean time %.4f (2)", left, mt)
	near(t, "P(exit at -1)", left, 2.0/3, 0.012)
	near(t, "mean exit time", mt, 2, 0.08)
}

func TestOpening(t *testing.T) {
	for _, n := range []int{10, 100, 1000} {
		rng := newRNG(9)
		const reps = 100000
		var cov float64
		below, hit := 0, 0
		for i := 0; i < reps; i++ {
			w := RescaledWalk(rng, n)
			cov += w[n/2] * w[n]
			if w[n] <= 1 {
				below++
			}
			for _, v := range w {
				if v >= 1 {
					hit++
					break
				}
			}
		}
		t.Logf("n=%d: cov(W(1/2),W(1)) %.4f, P(W(1)<=1) %.4f, P(max W>=1) %.4f", n, cov/reps,
			float64(below)/reps, float64(hit)/reps)
	}
	t.Logf("Phi(1) = %.4f", Phi(1))
}

func TestLevyHit(t *testing.T) {
	exact := 2 * (1 - Phi(1))
	for _, l := range []int{4, 6, 8, 10} {
		p := LevyHit(newRNG(10), l, 100000, 1)
		n := float64(int(1) << l)
		t.Logf("Lévy level %d (n=%g): %.4f, error %.4f, error*sqrt(n) %.3f", l, n, p, exact-p, (exact-p)*math.Sqrt(n))
		if p >= exact {
			t.Errorf("level %d estimate %.4f above %.4f", l, p, exact)
		}
	}
}
