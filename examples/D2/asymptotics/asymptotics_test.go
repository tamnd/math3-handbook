package asymptotics

import (
	"math"
	"math/big"
	"os"
	"testing"

	"github.com/tamnd/math3-handbook/examples/D2/partitions"
	"github.com/tamnd/math3-handbook/examples/D2/symbolic"
)

func within(t *testing.T, name string, n int, ratio, tol float64) {
	t.Helper()
	if math.Abs(ratio-1) > tol {
		t.Errorf("%s at n = %d: ratio %.6f, want within %g of 1", name, n, ratio, tol)
	}
}

func TestSmallValues(t *testing.T) {
	cases := []struct {
		name string
		got  []*big.Int
		want []int64
	}{
		{"Catalan", Catalan(8), []int64{1, 1, 2, 5, 14, 42, 132, 429}},
		{"Fubini", Fubini(8), []int64{1, 1, 3, 13, 75, 541, 4683, 47293}},
		{"Bell", Bell(11), []int64{1, 1, 2, 5, 15, 52, 203, 877, 4140, 21147, 115975}},
		{"Involutions", Involutions(11), []int64{1, 1, 2, 4, 10, 26, 76, 232, 764, 2620, 9496}},
	}
	for _, c := range cases {
		for i, w := range c.want {
			if c.got[i].Int64() != w {
				t.Errorf("%s(%d) = %v, want %d", c.name, i, c.got[i], w)
			}
		}
	}
}

func TestLogBig(t *testing.T) {
	x := new(big.Int).Exp(big.NewInt(10), big.NewInt(300), nil)
	if math.Abs(LogBig(x)-300*math.Ln10) > 1e-9 {
		t.Errorf("LogBig(10^300) = %v", LogBig(x))
	}
}

func TestForms(t *testing.T) {
	c := Catalan(201)
	within(t, "Catalan", 200, Ratio(c[200], LogCatalan(200)), 0.01)
	m := symbolic.Motzkin(201)
	within(t, "Motzkin", 200, Ratio(m[200], LogMotzkin(200)), 0.02)
	s := symbolic.Schroeder(201)
	within(t, "Schroeder", 200, Ratio(s[200], LogSchroeder(200)), 0.01)
	h := symbolic.RootedTrees(101)
	within(t, "rooted trees", 100, Ratio(h[100], LogRootedTrees(100)), 0.01)
	p := partitions.Numbers(1000)
	within(t, "Hardy-Ramanujan", 1000, Ratio(p[1000], LogHardyRamanujan(1000)), 0.02)
	f := Fubini(21)
	for n := 10; n <= 20; n++ {
		within(t, "Fubini", n, Ratio(f[n], LogFubini(n)), 1e-9)
	}
}

func TestStirling(t *testing.T) {
	fact := big.NewInt(1)
	for n := 1; n <= 150; n++ {
		fact.Mul(fact, big.NewInt(int64(n)))
		within(t, "Stirling", n, Ratio(fact, LogStirling(n)), 1/(10*float64(n)))
		// The saddle point estimate for e^z is Stirling's formula for 1/n!.
		r, est := SaddleLog(n, Exp, 0)
		if math.Abs(r-float64(n)) > 1e-9*float64(n) || math.Abs(est+LogStirling(n)) > 1e-9 {
			t.Errorf("saddle estimate for 1/%d! is %v at r = %v", n, -est, r)
		}
	}
}

func TestSaddle(t *testing.T) {
	b := Bell(101)
	inv := Involutions(101)
	for n := 2; n <= 100; n++ {
		r, _ := SaddleLog(n, BellEGF, 0)
		if math.Abs(r*math.Exp(r)-float64(n)) > 1e-9*float64(n) {
			t.Errorf("Bell saddle point at n = %d: r e^r = %v", n, r*math.Exp(r))
		}
		// The saddle point bound is an upper bound.
		if LogFactorial(n)+BoundLog(n, BellEGF, 0) < LogBig(b[n]) {
			t.Errorf("Bell bound fails at n = %d", n)
		}
		if LogFactorial(n)+BoundLog(n, InvolutionEGF, 0) < LogBig(inv[n]) {
			t.Errorf("involution bound fails at n = %d", n)
		}
	}
	_, eb := SaddleLog(100, BellEGF, 0)
	within(t, "Bell saddle", 100, math.Exp(LogFactorial(100)+eb-LogBig(b[100])), 0.01)
	_, ei := SaddleLog(100, InvolutionEGF, 0)
	within(t, "involution saddle", 100, math.Exp(LogFactorial(100)+ei-LogBig(inv[100])), 0.01)
	// Far beyond the range of float64 for A(r) and r^n.
	r, e := SaddleLog(100000, BellEGF, 0)
	if math.IsInf(e, 0) || math.IsNaN(e) || math.Abs(r*math.Exp(r)-1e5) > 1e-6 {
		t.Errorf("Bell saddle at n = 100000: r = %v, estimate %v", r, e)
	}
}

func TestPartitionBounds(t *testing.T) {
	p := partitions.Numbers(2000)
	for n := 1; n <= 2000; n++ {
		lp := LogBig(p[n])
		x := float64(n)
		if lp > math.Pi*math.Sqrt(2*x/3) {
			t.Errorf("upper bound fails at n = %d", n)
		}
		if lp < 2*math.Sqrt(x)-2*math.Log(x)-6 {
			t.Errorf("lower bound fails at n = %d", n)
		}
	}
}

func TestCompare(t *testing.T) {
	if testing.Verbose() {
		Compare(os.Stdout, "Catalan", Catalan(1001), LogCatalan, []int{10, 100, 1000})
	}
}
