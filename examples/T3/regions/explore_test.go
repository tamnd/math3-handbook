package regions

import (
	"math"
	"math/cmplx"
	"testing"
	"time"

	"github.com/tamnd/math3-handbook/examples/T3/arith"
	"github.com/tamnd/math3-handbook/examples/T3/characters"
	"github.com/tamnd/math3-handbook/examples/T3/zeta"
)

func TestExplore(t *testing.T) {
	for _, r := range [][2]complex128{{0.51 + 1i, 1 + 50i}, {0.4 + 1i, 1 + 50i}, {0.9 + 1i, 1 + 50i}, {0.51 + 1i, 1 + 20i}} {
		st := time.Now()
		z, p, ok := Certificate(r[0], r[1])
		t.Log("cert", r, z, p, ok, time.Since(st))
	}
	for _, T := range []float64{13, 14, 20, 50, 100, 1000, 1e5} {
		t.Logf("T=%g size %.4f 2.4T^{7/16} %.4f", T, EulerMaclaurinSize(T), 2.4*math.Pow(T, 7.0/16))
	}
	for _, T := range []float64{14, 20, 50, 100, 1000, 1e5, 1e10, 1e100} {
		M := func(u float64) float64 { return math.Log(17*2.4) + 7.0/16*math.Log(u+0.5) }
		w := 4*M(T) + M(2*T)
		t.Logf("T=%g M1 %.4f M2 %.4f sum %.4f ratio %.4f", T, M(T), M(2*T), w, w/math.Log(T+2))
	}
	g, u := Gain(3, 4)
	g2, u2 := Gain(5, 8)
	t.Log(g, u, g2, u2, 288/g, 32*13*0.0, g/5, g2/13)
	t.Log("zeta(17/16)", real(zeta.Zeta(17.0/16)))
	for _, T := range []float64{1e3, 1e6, 1e12, 236.524} {
		t.Logf("width %g: %.6f ours %.8f", T, Width(Kadiri, T), 1/(4100*math.Log(T+2)))
	}
	zs := zeta.Zeros(1, 240, 0.05)
	t.Log(len(zs), zs[99])
	c163 := characters.Quadratic(-163)
	for s := 0.0; s <= 1.0001; s += 0.05 {
		t.Logf("L(%.2f,-163) = %.6f  L(.,-67) = %.6f", s, real(characters.L(complex(s, 0), c163)), real(characters.L(complex(s, 0), characters.Quadratic(-67))))
	}
	t.Log(characters.Zeros(c163, 0, 5, 0.01), characters.Zeros(characters.Quadratic(-67), 0, 5, 0.01))
	prod := characters.Quadratic(67 * 163)
	for _, s := range []float64{1.5, 1.2, 1.1, 1.05, 1.02, 1.01} {
		a, b, c, d := ZetaLogDerivative(s), LogDerivative(s, characters.Quadratic(-67)), LogDerivative(s, c163), LogDerivative(s, prod)
		t.Logf("s=%.2f zeta %.4f (1/d %.1f) -67 %.4f -163 %.4f prod %.4f sum %.4f", s, a, 1/(s-1), b, c, d, a+b+c+d)
	}
	t.Log("L(1)", characters.L(1, characters.Quadratic(-67)), characters.L(1, c163), characters.L(1, prod))
	for _, X := range []int{100, 1000, 10000, 100000, 1000000} {
		var n [3]int
		for _, p := range arith.Primes(X) {
			n[characters.ChiD(-163, p)+1]++
		}
		t.Log("primes", X, n)
	}
	st := time.Now()
	for _, X := range []int{200, 1000, 2000} {
		n, first, most, md, total := 0, 0, 0, 0, 0
		low, ld := 9.0, 0
		var bad []int
		for D := -X; D <= X; D++ {
			if !characters.Fundamental(D) {
				continue
			}
			n++
			v, l, ok := NoRealZero(D)
			if v == 0 {
				first++
			}
			total += v
			if v > most {
				most, md = v, D
			}
			if l < low {
				low, ld = l, D
			}
			if !ok {
				bad = append(bad, D)
			}
		}
		t.Log("X", X, "n", n, "first", first, "most", most, md, "total", total, "low", low, ld, "bad", bad, time.Since(st))
	}
	for _, x := range []float64{1e10, 1e20, 1e50, 1e100, 1e1000} {
		_ = x
	}
	for _, l := range []float64{10, 20, 50, 100, 1000, 10000} {
		L := l * math.Ln10
		t.Logf("x=10^%g: exp(-sqrt(cL)) %.4g, exp(-c sqrtL) %.4g", l, math.Exp(-math.Sqrt(Kadiri*L)), math.Exp(-Kadiri*math.Sqrt(L)))
	}
	_ = cmplx.Abs
}
