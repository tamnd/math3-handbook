package localtime

import (
	"math"
	"testing"
)

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.6f, want %.6f within %.6f", what, got, want, tol)
	}
}

// The seeds of the worked examples of Chapter 9 and of its figures.
const (
	pathSeed    = 2110 // ex:ltim-one-path and the figures occupation, tanaka, density, surface and levy
	computeSeed = 91   // exr:ltim-compute
	probSeed    = 92   // ex:ltim-levy-probability
	mapSeed     = 93   // the random input of the map of Skorokhod
	raySeed     = 96   // the means of the theorem of Ray and Knight in Section 9.8 and fig:ltim-ray-knight
)

// The figure programs in figs/P6 also use the seed 94 (fig:ltim-skorokhod, 2^12 steps), the seed 102
// (fig:ltim-tanaka-sde, 2^14 steps) and the seed 97 (the single profile of fig:ltim-ray-knight, n = 100).

// steps is the number of steps of the paths on [0, 1].
const steps = 1 << 16

var widths = []float64{0.1, 0.03, 0.01}

func TestConstants(t *testing.T) {
	m := math.Sqrt(2 / math.Pi)
	t.Logf("E L^0_1 = sqrt(2/pi) = %.4f", m)
	t.Logf("P(|B_1| > 1) = %.4f", 2*(1-Phi(1)))
	t.Logf("E L^a_1 at a = 0.5: %.4f, at a = 1: %.4f, at a = 2: %.4f",
		ExpectedLocalTime(0.5, 1), ExpectedLocalTime(1, 1), ExpectedLocalTime(2, 1))
	for _, e := range widths {
		t.Logf("mean of the estimate for eps = %.2f: %.4f", e, EstimateMean(e, 1))
	}
	near(t, "E L^0_1", ExpectedLocalTime(0, 1), m, 1e-12)
	near(t, "E L^0_4", ExpectedLocalTime(0, 4), 2*m, 1e-12)
	near(t, "the estimate mean for a small band", EstimateMean(1e-4, 1), m, 1e-4)
	near(t, "P(|B_1| > 1)", 2*(1-Phi(1)), 0.3173, 5e-5)
}

func TestOnePath(t *testing.T) {
	x := NewSource(pathSeed).Path(steps, 1)
	h := 1 / float64(steps)
	l := TanakaLocalTime(x, 0)
	lo, hi := 0.0, 0.0
	for k, v := range x {
		lo, hi = math.Min(lo, v), math.Max(hi, v)
		if k > 0 && l[k] < l[k-1]-1e-15 {
			t.Fatalf("Tanaka's sum decreases at step %d", k)
		}
	}
	t.Logf("B_1 = %.4f, min %.4f, max %.4f, Tanaka's sum L^0_1 = %.4f", x[steps], lo, hi, l[steps])
	for _, e := range widths {
		t.Logf("eps = %.2f: estimate %.4f", e, Occupation(x, h, 0, e))
	}
	near(t, "the estimate for eps = 0.01 against Tanaka's sum", Occupation(x, h, 0, 0.01), l[steps], 0.15)
	// The occupation formula with g = 1: the integral over the levels of
	// the local time is the time 1.
	da := 0.01
	total := 0.0
	for a := math.Floor(lo/da) * da; a < hi+da; a += da {
		total += TanakaLocalTime(x, a)[steps] * da
	}
	t.Logf("sum over the levels of L^a_1 da: %.4f", total)
	near(t, "integral of the local times", total, 1, 0.02)
}

func TestEstimates(t *testing.T) {
	const paths = 1000
	rows := Estimates(NewSource(computeSeed), paths, steps, widths)
	for j := 0; j <= len(widths); j++ {
		col := make([]float64, paths)
		for i, r := range rows {
			col[i] = r[j]
		}
		m, se := MeanSE(col)
		if j < len(widths) {
			want := EstimateMean(widths[j], 1)
			t.Logf("eps = %.2f: mean %.4f, se %.4f, exact mean %.4f", widths[j], m, se, want)
			near(t, "mean of the estimate", m, want, 3*se)
		} else {
			t.Logf("Tanaka's sum: mean %.4f, se %.4f", m, se)
		}
		if j >= 2 {
			near(t, "mean against sqrt(2/pi)", m, math.Sqrt(2/math.Pi), 3*se)
		}
	}
}

func TestLevyProbability(t *testing.T) {
	const paths, n = 20000, 1024
	s := NewSource(probSeed)
	var over, maxOver int
	for i := 0; i < paths; i++ {
		x := s.Path(n, 1)
		if TanakaLocalTime(x, 0)[n] > 1 {
			over++
		}
		_, m := Levy(x)
		if m[n] > 1 {
			maxOver++
		}
	}
	p, q := float64(over)/paths, float64(maxOver)/paths
	se := math.Sqrt(p * (1 - p) / paths)
	t.Logf("P(L^0_1 > 1): %.4f, P(S_1 > 1): %.4f, se %.4f, exact 0.3173", p, q, se)
	near(t, "P(L^0_1 > 1)", p, 2*(1-Phi(1)), 4*se)
}

func TestTanakaEquation(t *testing.T) {
	x := NewSource(pathSeed).Path(2000, 1)
	l := TanakaLocalTime(x, 0)
	b := 0.0
	for k := 0; k < 2000; k++ {
		b += Sgn(x[k]) * (x[k+1] - x[k])
		near(t, "B = |X| - L^0(X)", b, math.Abs(x[k+1])-l[k+1], 1e-12)
	}
}

func TestSkorokhodMap(t *testing.T) {
	s := NewSource(mapSeed)
	const trials, n = 500, 400
	for i := 0; i < trials; i++ {
		y := make([]float64, n)
		y2 := make([]float64, n)
		y[0] = s.Uniform()
		y2[0] = y[0] + 0.1*s.Uniform()
		for k := 1; k < n; k++ {
			z1, z2 := s.Normals()
			y[k] = y[k-1] + 0.1*z1
			y2[k] = y[k] + 0.05*z2
		}
		z, l := Skorokhod(y)
		zz, ll := Skorokhod(y2)
		var dy, dl, dz float64
		for k := range y {
			if z[k] < 0 {
				t.Fatalf("z < 0 at %d", k)
			}
			if k > 0 && l[k] < l[k-1] {
				t.Fatalf("l decreases at %d", k)
			}
			if k > 0 && l[k] > l[k-1] && z[k] != 0 {
				t.Fatalf("l grows at %d where z = %g", k, z[k])
			}
			dy = math.Max(dy, math.Abs(y[k]-y2[k]))
			dl = math.Max(dl, math.Abs(l[k]-ll[k]))
			dz = math.Max(dz, math.Abs(z[k]-zz[k]))
		}
		if l[0] != 0 || dl > dy+1e-12 || dz > 2*dy+1e-12 {
			t.Fatalf("trial %d: l_0 = %g, sup |dl| = %g, sup |dz| = %g, sup |dy| = %g", i, l[0], dl, dz, dy)
		}
	}
}

func TestRayKnight(t *testing.T) {
	const walks, n = 20000, 50
	s := NewSource(raySeed)
	levels := []int{0, 10, 25, 40}
	cols := make([][]float64, len(levels))
	for i := 0; i < walks; i++ {
		v := RayKnight(s, n)
		for j, k := range levels {
			cols[j] = append(cols[j], v[k])
		}
	}
	for j, k := range levels {
		a := float64(k) / n
		m, se := MeanSE(cols[j])
		t.Logf("a = %.2f: mean %.4f, se %.4f, 2(1 - a) = %.4f", a, m, se, 2*(1-a))
		near(t, "mean of the local time at T_1", m, 2*(1-a), 3*se)
	}
	m, _ := MeanSE(cols[0])
	var v2 float64
	for _, x := range cols[0] {
		v2 += (x - m) * (x - m)
	}
	t.Logf("variance of L^0_{T_1}: %.4f, against 4 for the exponential law with mean 2", v2/walks)
}
