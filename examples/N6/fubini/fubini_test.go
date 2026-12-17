package fubini

import (
	"math"
	"math/big"
	"testing"
)

func TestStaircase(t *testing.T) {
	// The row sums are 1, 0, 0, ... and the column sums are all 0, so the
	// two iterated sums are 1 and 0 (prop:fub-double-series).
	for _, M := range []int{1, 5, 50} {
		r, c := IteratedSums(Staircase, M, M+1)
		if r.Cmp(big.NewRat(1, 1)) != 0 || c.Sign() != 0 {
			t.Errorf("M = %d: by rows %s, by columns %s", M, r, c)
		}
	}
	// The sum over the square of the first M rows and columns is 1.
	for _, M := range []int{3, 40} {
		r, c := IteratedSums(Staircase, M, M)
		if r.Cmp(big.NewRat(1, 1)) != 0 || c.Cmp(big.NewRat(1, 1)) != 0 {
			t.Errorf("square %d: %s and %s", M, r, c)
		}
	}
}

func TestNonnegative(t *testing.T) {
	// For a nonnegative array the two orders agree, as Tonelli's theorem
	// says. With a(m, n) = 2^-m 3^-n both finite sums are
	// (1 - 2^-M)(1 - 3^-M)/2.
	a := func(m, n int) *big.Rat {
		d := new(big.Int).Lsh(big.NewInt(1), uint(m))
		d.Mul(d, new(big.Int).Exp(big.NewInt(3), big.NewInt(int64(n)), nil))
		return new(big.Rat).SetFrac(big.NewInt(1), d)
	}
	M := 12
	r, c := IteratedSums(a, M, M)
	want := new(big.Rat).Mul(
		new(big.Rat).Sub(big.NewRat(1, 1), big.NewRat(1, 1<<M)),
		new(big.Rat).Sub(big.NewRat(1, 1), big.NewRat(1, 531441)))
	want.Mul(want, big.NewRat(1, 2))
	if r.Cmp(c) != 0 || r.Cmp(want) != 0 {
		t.Errorf("by rows %s, by columns %s, want %s", r, c, want)
	}
}

func TestSplitUsesEachDigitOnce(t *testing.T) {
	k, b := 5, 20
	n := (1 << (k - 1)) * (2*b - 1)
	seen := make([]int, n+1)
	for i := 0; i < k; i++ {
		for j := 0; j < b; j++ {
			seen[(1<<i)*(2*j+1)]++
		}
	}
	for r, s := range seen {
		if s > 1 {
			t.Fatalf("digit %d used %d times", r, s)
		}
	}
	// With all digits 1 every U_i is 1 - 2^-b.
	ones := make([]uint8, n)
	for i := range ones {
		ones[i] = 1
	}
	for i, u := range Split(ones, k, b) {
		if math.Abs(u-(1-math.Ldexp(1, -b))) > 1e-15 {
			t.Errorf("U_%d = %g", i, u)
		}
	}
}

func TestIndependentUniforms(t *testing.T) {
	// Over many digit streams the means of U_0, ..., U_3 are near 1/2, the
	// second moments near 1/3, and the correlations near 0.
	k, b, runs := 4, 30, 20000
	n := (1 << (k - 1)) * (2*b - 1)
	sum := make([]float64, k)
	sq := make([]float64, k)
	cross := make([][]float64, k)
	for i := range cross {
		cross[i] = make([]float64, k)
	}
	for s := 0; s < runs; s++ {
		u := Split(Digits(n, uint64(s)+1), k, b)
		for i := 0; i < k; i++ {
			sum[i] += u[i]
			sq[i] += u[i] * u[i]
			for j := 0; j < k; j++ {
				cross[i][j] += u[i] * u[j]
			}
		}
	}
	N := float64(runs)
	for i := 0; i < k; i++ {
		mean := sum[i] / N
		if math.Abs(mean-0.5) > 0.01 || math.Abs(sq[i]/N-1.0/3) > 0.01 {
			t.Errorf("U_%d: mean %g, second moment %g", i, mean, sq[i]/N)
		}
		for j := 0; j < i; j++ {
			cov := cross[i][j]/N - (sum[i]/N)*(sum[j]/N)
			corr := cov / (1.0 / 12)
			if math.Abs(corr) > 0.03 {
				t.Errorf("corr(U_%d, U_%d) = %g", i, j, corr)
			}
		}
	}
}

func TestStrongLawOfDigits(t *testing.T) {
	// The running mean of the digits of one uniform number tends to 1/2.
	d := Digits(1<<20, 7)
	x := make([]float64, len(d))
	for i, v := range d {
		x[i] = float64(v)
	}
	m := RunningMeans(x)
	if got := m[len(m)-1]; math.Abs(got-0.5) > 0.005 {
		t.Errorf("mean of 2^20 digits %g", got)
	}
}
