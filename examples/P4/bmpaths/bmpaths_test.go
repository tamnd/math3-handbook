package bmpaths

import (
	"math"
	"math/rand/v2"
	"testing"
)

func rng(seed uint64) *rand.Rand { return rand.New(rand.NewPCG(seed, 2026)) }

func near(t *testing.T, what string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.6g, want %.6g within %g", what, got, want, tol)
	}
}

// The table of Section 11.1.
func TestOpeningTable(t *testing.T) {
	top := LargestIncrements(Path(rng(1), 20))
	for j := 4; j <= 20; j += 4 {
		h := math.Ldexp(1, -j)
		t.Logf("j=%2d largest=%.6f over sqrt(h)=%.4f over Levy=%.4f", j, top[j], top[j]/math.Sqrt(h), top[j]/Levy(h))
	}
}

// The ratio at h = 2^-16 lies between 0.8 and 1.2 on 100 paths.
func TestModulusRatio(t *testing.T) {
	h := math.Ldexp(1, -16)
	low, high, sum := math.Inf(1), 0.0, 0.0
	for seed := range uint64(100) {
		r := Largest(Path(rng(seed+1), 20), 16) / Levy(h)
		low, high, sum = min(low, r), max(high, r), sum+r
	}
	t.Logf("ratio at 2^-16 over 100 paths: %.4f to %.4f, mean %.4f", low, high, sum/100)
	if low < 0.8 || high > 1.2 {
		t.Errorf("ratios from %.4f to %.4f leave [0.8, 1.2]", low, high)
	}
}

func TestPeaks(t *testing.T) {
	const d, n = 1.0 / 16, 1 << 21
	for seed := range uint64(3) {
		x := LogPath(rng(seed+1), n, d)
		square := 0.0
		for _, v := range x {
			square += v * v
		}
		near(t, "mean square of B(t)/sqrt(t)", square/(n+1), 1, 0.02)
		p := Peaks(x, d)
		t.Logf("seed %d, %d octaves: %.3f", seed+1, len(p), p)
	}
}

// The mean number of sign changes is the sum of arctan(1/sqrt(k))/pi.
func TestSignChanges(t *testing.T) {
	const paths, n = 4000, 12
	mean := make([]float64, n+1)
	r := rng(5)
	for range paths {
		for j, c := range SignChanges(Path(r, n)) {
			mean[j] += float64(c) / paths
		}
	}
	for j := 4; j <= n; j += 4 {
		want := 0.0
		for k := 1; k < 1<<j; k++ {
			want += math.Atan(1/math.Sqrt(float64(k))) / math.Pi
		}
		t.Logf("j=%d mean=%.3f exact=%.3f 2 sqrt(N)/pi=%.3f", j, mean[j], want, 2/math.Pi*math.Sqrt(float64(int(1)<<j)))
		near(t, "relative mean count", mean[j]/want, 1, 0.05)
	}
	c := SignChanges(Path(rng(4), 20))
	last := 1.0
	for j := 4; j <= 20; j += 4 {
		f := math.Ldexp(float64(c[j]), -j)
		t.Logf("seed 4, j=%2d count=%5d fraction=%.6f", j, c[j], f)
		if f > last {
			t.Errorf("fraction %.6f at level %d is larger than before", f, j)
		}
		last = f
	}
	if last > 0.01 {
		t.Errorf("fraction at level 20 is %.4f", last)
	}
}

// Points of increase: one on average, in ever fewer walks.
func TestPointsOfIncrease(t *testing.T) {
	const paths = 10000
	r := rng(6)
	last := 1.0
	for n := 4; n <= 12; n += 4 {
		walks, points := 0, 0
		for i := range paths {
			b := Path(r, n)
			got := PointsOfIncrease(b)
			if i < 100 && n <= 8 {
				slow := 0
				for k := range b {
					good := true
					for i, x := range b {
						good = good && !(i < k && x > b[k]) && !(i > k && x < b[k])
					}
					if good {
						if slow >= len(got) || got[slow] != k {
							t.Fatalf("n=%d: time %d is missing in %v", n, k, got)
						}
						slow++
					}
				}
				if slow != len(got) {
					t.Fatalf("n=%d: %d times, want %d", n, len(got), slow)
				}
			}
			points += len(got)
			if len(got) > 0 {
				walks++
			}
		}
		share, mean := float64(walks)/paths, float64(points)/paths
		t.Logf("2^%d steps: share %.4f, mean %.4f, mean of the walks with one %.3f", n, share, mean, mean/share)
		near(t, "mean number of points", mean, 1, 0.05)
		if share > last-0.03 {
			t.Errorf("share %.4f does not fall below %.4f", share, last)
		}
		last = share
	}
}

// The sums of absolute increments grow like sqrt(2/pi) 2^(j/2).
func TestVariations(t *testing.T) {
	v := Variations(Path(rng(1), 20))
	for j := 4; j <= 20; j += 4 {
		t.Logf("j=%2d V=%.3f normalized=%.4f", j, v[j], v[j]*math.Pow(2, -float64(j)/2))
	}
	for j := 12; j <= 20; j++ {
		near(t, "normalized variation", v[j]*math.Pow(2, -float64(j)/2), math.Sqrt(2/math.Pi), 0.03)
	}
}

func TestSmallPath(t *testing.T) {
	b := []float64{0, 1, -1, 2, 3}
	for j, want := range []float64{3, 4, 3} {
		near(t, "largest increment", LargestIncrements(b)[j], want, 0)
	}
	for j, want := range []int{0, 1, 2} {
		if got := SignChanges(b)[j]; got != want {
			t.Errorf("sign changes at level %d = %d, want %d", j, got, want)
		}
	}
	for j, want := range []float64{3, 5, 7} {
		near(t, "variation", Variations(b)[j], want, 0)
	}
}
