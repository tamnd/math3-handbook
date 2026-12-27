package posterior

import (
	"fmt"
	"math"
	"math/rand/v2"
	"testing"
)

func TestShow(t *testing.T) {
	for _, n := range []int{10, 100, 1000, 10000} {
		fmt.Printf("dist %d %.5f %.5f\n", n, CoinDistance(n, 3*n/10, 1, 1), CoinDistance(n, 3*n/10, 20, 5))
	}
	fmt.Printf("k0=5 %.4f k0=6 %.4f\n", 2*Phi(-math.Sqrt(5)/2), 2*Phi(-math.Sqrt(6)/2))
	for _, f := range []Interval{Credible(1, 1), Credible(20, 5), Wald} {
		lo, hi := f(100, 30)
		a, b := f(20, 3)
		c, d := f(10, 3)
		fmt.Printf("30/100 %.4f %.4f 3/20 %.4f %.4f 3/10 %.4f %.4f\n", lo, hi, a, b, c, d)
	}
	fmt.Printf("median 31,71 %.4f mean %.4f\n", BetaQuantile(0.5, 31, 71), 31.0/102)
	s := 0.0
	for k := 59; k <= 100; k++ {
		s += Binomial(100, k, 0.5)
	}
	fmt.Printf("p<=1/2 given 59: %.4f, pvalue %.4f normal %.4f\n", BetaCDF(0.5, 60, 42), s, Phi(-1.8))
	fmt.Printf("sandwich %.5f %.5f\n", 2*Phi(0.979982)-1, 2*Phi(1.959964*math.Sqrt(1.8/4.5))-1)
	for _, c := range [][2]int{{10, 3}, {100, 36}, {1000, 360}} {
		e, l, w := LogBayesFair(c[0], c[1])
		x, y := LogEvidence(c[0], c[1])
		fmt.Printf("%v lnB %.4f %.4f %.4f fair %.4f ratio %.4f evidence %.5g %.5g\n", c, e, l, w, 1/(1+math.Exp(e)), math.Exp(y-x), math.Exp(x), math.Exp(y))
	}
	s = 0
	for k := 0; k <= 36; k++ {
		s += 2 * Binomial(100, k, 0.5)
	}
	fmt.Printf("p two sided %.5f\n", s)
	fmt.Printf("uniform %.4f %.4f %.4f %.4f\n", math.Pow(0.9, 10), math.Exp(-10.0/9), 0.9*math.Pow(0.05, -0.1), 0.9-0.09*math.Log(0.05))
	for _, n := range []int{10, 100, 1000} {
		// Pareto posterior against the exponential law, by the largest gap of the two distribution functions
		N := float64(n)
		d := 0.0
		m := 400000
		h := 40.0 / float64(m)
		for i := range m {
			x := (float64(i) + 0.5) * h
			d += h * math.Abs(math.Pow(1+x/N, -N-1)-math.Exp(-x)) / 2
		}
		fmt.Printf("pareto %d %.5f\n", n, d)
	}
	for _, n := range []int{20, 100, 1000} {
		for _, p := range []float64{0.05, 0.1, 0.3, 0.5} {
			fmt.Printf("cov n=%d p=%.2f unif %.4f jeff %.4f strong %.4f wald %.4f\n", n, p, Coverage(Credible(1, 1), n, p), Coverage(Credible(0.5, 0.5), n, p), Coverage(Credible(20, 5), n, p), Coverage(Wald, n, p))
		}
	}
	for _, p := range []float64{0.005, 0.01, 0.02, 0.03, 0.05} {
		fmt.Printf("cov n=50 p=%.3f unif %.4f jeff %.4f b(2,2) %.4f b(1,19) %.4f wald %.4f\n", p, Coverage(Credible(1, 1), 50, p), Coverage(Credible(0.5, 0.5), 50, p), Coverage(Credible(2, 2), 50, p), Coverage(Credible(1, 19), 50, p), Coverage(Wald, 50, p))
	}
	// Metropolis
	f := TwoCoins(20, 12, 20, 5)
	var z, m0, m1, v00, v01, v11, pos float64
	for i := range 1200 {
		for j := range 1200 {
			a, b := -5+8*(float64(i)+0.5)/1200, -3+9*(float64(j)+0.5)/1200
			w := math.Exp(f([2]float64{a, b}) + 25)
			z += w
			m0 += w * a
			m1 += w * b
			v00 += w * a * a
			v01 += w * a * b
			v11 += w * b * b
			if b > 0 {
				pos += w
			}
		}
	}
	m0, m1 = m0/z, m1/z
	fmt.Printf("grid mean %.4f %.4f sd %.4f %.4f cor %.4f pos %.4f\n", m0, m1, math.Sqrt(v00/z-m0*m0), math.Sqrt(v11/z-m1*m1), (v01/z-m0*m1)/math.Sqrt((v00/z-m0*m0)*(v11/z-m1*m1)), pos/z)
	// information at the maximum: weights 20*.25*.75=3.75 and 20*.6*.4=4.8
	w2, w1 := 3.75, 4.8
	s00, s01, s11 := 1/w2, -1/w2, 1/w1+1/w2
	l0 := math.Sqrt(s00)
	l1 := s01 / l0
	l2 := math.Sqrt(s11 - l1*l1)
	mle := [2]float64{math.Log(5.0 / 15), math.Log(12.0/8) - math.Log(5.0/15)}
	fmt.Printf("mle %.4f %.4f sd %.4f %.4f normal pos %.4f\n", mle[0], mle[1], math.Sqrt(s00), math.Sqrt(s11), Phi(mle[1]/math.Sqrt(s11)))
	for _, c := range []float64{0.1, 0.5, 1, 1.7, 2.4, 5, 10} {
		pts, acc := Walk(f, mle, [3]float64{l0, l1, l2}, c, 1000, 100000, rand.New(rand.NewPCG(11, 9)))
		x, y := make([]float64, len(pts)), make([]float64, len(pts))
		for i, q := range pts {
			x[i] = q[1]
			if q[1] > 0 {
				y[i] = 1
			}
		}
		m, se := BatchMeans(x, 50)
		mp, sp := BatchMeans(y, 50)
		v := 0.0
		for _, q := range x {
			v += (q - m) * (q - m) / float64(len(x))
		}
		fmt.Printf("c %.1f acc %.3f mean %.4f se %.4f naive %.4f pos %.4f se %.4f naive %.4f\n", c, acc, m, se, math.Sqrt(v/float64(len(x))), mp, sp, math.Sqrt(mp*(1-mp)/float64(len(x))))
	}
	// exercises
	g := func(l float64) float64 { return 31*math.Log(l) - 11*l }
	fmt.Printf("poisson dist %.4f mean %.4f sd %.4f\n", Distance(g, 3, math.Sqrt(0.3), 0, 20, 200000), 32.0/11, math.Sqrt(32)/11)
	q := func(x float64) float64 { return -(x - 0.8) * (x - 0.8) / 0.4 }
	fmt.Printf("N(.8,.2) vs N(1,.25) %.4f\n", Distance(q, 1, 0.5, -10, 10, 200000))
	fmt.Printf("N(.8,.2) in (%.4f, %.4f) and (%.4f, %.4f)\n", 0.8-1.959964*math.Sqrt(0.2), 0.8+1.959964*math.Sqrt(0.2), 1-0.979982, 1+0.979982)
	for _, n := range []float64{10, 100, 1000, 10000, 1e6} {
		b := math.Sqrt(1+n) * math.Exp(-1.959964*1.959964*n/(2*(n+1)))
		fmt.Printf("lindley %g B01 %.4f chance %.4f\n", n, b, b/(1+b))
	}
	fmt.Printf("chi %.4f\n", 2*Phi(-math.Sqrt2))
}
