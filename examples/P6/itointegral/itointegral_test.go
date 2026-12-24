package itointegral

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

// The seed of the path in the worked example of Section 2.1 and in
// fig:itoi-three-sums.
const pathSeed = 2026

func TestSumIdentities(t *testing.T) {
	b := NewSource(pathSeed).Path(2000, 1)
	for _, n := range []int{10, 100, 1000} {
		l, m, r, err := Sums(b, n)
		if err != nil {
			t.Fatal(err)
		}
		var q float64 // the sum of squared increments over the partition
		for k := 0; k < n; k++ {
			d := b[(k+1)*2000/n] - b[k*2000/n]
			q += d * d
		}
		bt := b[2000]
		near(t, "left", l, (bt*bt-q)/2, 1e-12)
		near(t, "right", r, (bt*bt+q)/2, 1e-12)
		near(t, "right - left", r-l, q, 1e-12)
		lim, mlim, rlim := Limits(bt, 1)
		t.Logf("n = %4d: left %.4f middle %.4f right %.4f (limits %.4f %.4f %.4f)",
			n, l, m, r, lim, mlim, rlim)
	}
	if _, _, _, err := Sums(b, 3); err != ErrGrid {
		t.Errorf("n = 3: err = %v, want ErrGrid", err)
	}
}

func TestMeanSquare(t *testing.T) {
	mean, se := MeanSquare(NewSource(7), 200, 20000)
	t.Logf("E(L_200)^2 = %.4f, standard error %.4f", mean, se)
	near(t, "mean square", mean, 0.5, 3*se)
}

func TestRiemannMSE(t *testing.T) {
	s := NewSource(11)
	const paths = 20000
	for _, n := range []int{10, 100} {
		var sum, sum2 float64
		for i := 0; i < paths; i++ {
			b := s.Path(2*n, 1)
			l, _, _, _ := Sums(b, n)
			lim, _, _ := Limits(b[2*n], 1)
			e := (l - lim) * (l - lim)
			sum += e
			sum2 += e * e
		}
		mean := sum / paths
		se := math.Sqrt((sum2/paths - mean*mean) / (paths - 1))
		near(t, "mean square error", mean, RiemannMSE(n, 1), 3*se)
	}
}

func TestOU(t *testing.T) {
	near(t, "mean at t = 1", OUMean(1, 1), 0.3679, 5e-5)
	near(t, "variance at t = 1", OUVar(1), 0.4323, 5e-5)
	s := NewSource(13)
	const paths = 20000
	var sum, sum2 float64
	for i := 0; i < paths; i++ {
		x := OUPath(s, 1, 1, 10)[10]
		sum += x
		sum2 += x * x
	}
	mean := sum / paths
	v := sum2/paths - mean*mean
	t.Logf("X_1 from 1: mean %.4f, variance %.4f", mean, v)
	near(t, "sample mean", mean, 0.3679, 3*math.Sqrt(0.4323/paths))
	// The sample variance of a normal sample has standard error
	// sigma^2 sqrt(2/(paths-1)).
	near(t, "sample variance", v, 0.4323, 3*0.4323*math.Sqrt(2.0/(paths-1)))
}

func TestWienerPair(t *testing.T) {
	s := NewSource(17)
	const paths = 20000
	var a2, b2, ab float64
	for i := 0; i < paths; i++ {
		a, b := WienerPair(s, 200)
		a2 += a * a
		b2 += b * b
		ab += a * b
	}
	// Var int s dB = Var int B ds = 1/3 and the covariance is
	// int_0^1 s(1-s) ds = 1/6.
	tol := 3 * math.Sqrt(2.0/paths) / 3
	near(t, "Var int s dB", a2/paths, 1.0/3, tol)
	near(t, "Var int B ds", b2/paths, 1.0/3, tol)
	near(t, "covariance", ab/paths, 1.0/6, tol)
}

// The numbers of exr:itoi-three-sums-mc: 1000 paths on 2000 steps.
func TestThreeSumsSpread(t *testing.T) {
	s := NewSource(19)
	ns := []int{10, 100, 1000}
	const paths = 1000
	var sum, sum2 [3][3]float64
	for i := 0; i < paths; i++ {
		b := s.Path(2000, 1)
		for j, n := range ns {
			l, m, r, _ := Sums(b, n)
			for k, v := range []float64{l, m, r} {
				sum[j][k] += v
				sum2[j][k] += v * v
			}
		}
	}
	for j, n := range ns {
		nf := float64(n)
		want := [3]float64{(nf - 1) / (2 * nf), (2*nf + 1) / (4 * nf), (nf + 3) / (2 * nf)}
		for k, mean0 := range []float64{0, 0.5, 1} {
			mean := sum[j][k] / paths
			sd := math.Sqrt((sum2[j][k]/paths - mean*mean) * paths / (paths - 1))
			t.Logf("n = %4d, sum %d: mean %.4f, sd %.4f (exact %.4f)", n, k, mean, sd, math.Sqrt(want[k]))
			near(t, "mean", mean, mean0, 4*math.Sqrt(want[k]/paths))
			near(t, "sd", sd, math.Sqrt(want[k]), 0.15*math.Sqrt(want[k]))
		}
	}
}
