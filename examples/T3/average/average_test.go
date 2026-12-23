package average

import (
	"flag"
	"math"
	"testing"
	"time"

	"github.com/tamnd/math3-handbook/examples/T3/arith"
	"github.com/tamnd/math3-handbook/examples/T3/characters"
)

var (
	long  = flag.Bool("long", false, "compute the table for 10^7 and the four parts for Q = 1000")
	level = flag.Int("level", 0, "TestLevel computes the reach for this x")
	upto  = flag.Int("upto", 2000, "the largest modulus of TestLevel")
)

func TestExplore(t *testing.T) {
	for _, x := range []int{10000, 100000, 1000000} {
		start := time.Now()
		p, l := Primes(x), PrimePowers(x)
		rows, psi := Errors(p, 1000), Errors(l, 1000)
		n := float64(len(p.N))
		for _, Q := range []int{10, 32, 100, 316, 1000} {
			a, b := Sums(rows, Q)
			c, d := Sums(psi, Q)
			t.Logf("x=%d Q=%d sum %.1f percent %.2f squares %.4f; psi sum %.1f percent %.2f squares/Qxlogx %.4f", x, Q, a, 100*a/n, b/float64(Q)/n,
				c, 100*c/float64(x), d/float64(Q)/float64(x)/math.Log(float64(x)))
		}
		for _, s := range []float64{0.01, 0.02, 0.05, 0.1, 0.2} {
			Q, ok := Reach(rows, s*n)
			t.Logf("  share %.2f reach %d %v level %.4f", s, Q, ok, math.Log(float64(Q))/math.Log(float64(x)))
		}
		t.Log(ShiftedDivisors(x), float64(ShiftedDivisors(x))/float64(x), Constant(), time.Since(start))
	}
	t.Log(Gap(0, 1000), Gap(0, 100), Gap(0, 10))
	for _, q := range []int{12, 30, 210} {
		a, b := Change(1000000, q)
		t.Log(q, a, b)
	}
	for _, Q := range []int{10, 30, 100} {
		U := int(math.Cbrt(1e6) + 0.5)
		if Q > 100 {
			U = 10000 / Q
		}
		t.Log(Q, Parts(1000000, Q, U, U), Count(Q))
	}
}

func TestLevel(t *testing.T) {
	if *level == 0 {
		t.Skip()
	}
	start := time.Now()
	x := *level
	p := Primes(x)
	rows := Errors(p, *upto)
	n := float64(len(p.N))
	for _, Q := range []int{10, 100, 316, 1000, 3162} {
		if Q < len(rows) {
			a, b := Sums(rows, Q)
			t.Logf("x=%d Q=%d sum %.2f percent %.3f squares %.4f", x, Q, a, 100*a/n, b/float64(Q)/n)
		}
	}
	for _, s := range []float64{0.01, 0.02, 0.05, 0.1, 0.2} {
		Q, ok := Reach(rows, s*n)
		t.Logf("  share %.2f reach %d %v level %.4f", s, Q, ok, math.Log(float64(Q))/math.Log(float64(x)))
	}
	t.Log(time.Since(start))
	_ = arith.Primes
	_ = characters.Phi
}

func TestLong(t *testing.T) {
	if !*long {
		t.Skip()
	}
	start := time.Now()
	for _, U := range []int{10, 100} {
		t.Log(1000, U, Parts(1000000, 1000, U, U), Count(1000), time.Since(start))
	}
}
