package regions

import (
	"math"
	"math/cmplx"
	"testing"

	"github.com/tamnd/math3-handbook/examples/T3/zeta"
)

func TestExplore(t *testing.T) {
	ld := func(s complex128) complex128 {
		const h = 1e-4
		return (zeta.Zeta(s+h) - zeta.Zeta(s-h)) / (2 * h * zeta.Zeta(s))
	}
	g := 14.134725141734693
	for _, x := range []float64{0.51, 0.6, 0.75, 1, 1.25} {
		s := complex(x, g)
		t.Logf("sigma %.2f  log der %.4f  1/(s-rho) %.4f diff %.4f", x, ld(s), 1/(x-0.5), ld(s)-complex(1/(x-0.5), 0))
	}
	for _, T := range []float64{10, 100, 1000} {
		a, b, ta, tb := 0.0, 0.0, 0.0, 0.0
		for u := 2.0; u <= T; u += 0.02 {
			s := complex(1, u)
			if v := cmplx.Abs(ld(s)); v > a {
				a, ta = v, u
			}
			if v := 1 / cmplx.Abs(zeta.Zeta(s)); v > b {
				b, tb = v, u
			}
		}
		t.Logf("T %g max|z'/z(1+it)| %.4f at %.2f  max 1/|z| %.4f at %.2f log(T+2) %.4f", T, a, ta, b, tb, math.Log(T+2))
	}
	L := 9000.0
	for i := 0; i < 100; i++ {
		L = math.Pow(57.54/5.69693, 3) * math.Log(L)
	}
	t.Log("cross", L)
	for _, l := range []float64{1e3, 1e6, 1e12, 1e100} {
		lt := math.Log(l)
		t.Log(l, 1/lt, math.Log(lt)/lt, math.Pow(lt, -2.0/3)*math.Pow(math.Log(lt), -1.0/3), 1/(4100*math.Log(l+2)))
	}
}
