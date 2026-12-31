// Command numbers prints every number of C13, Chapter 5, from fixed seeds. It runs for about a minute.
package main

import (
	"fmt"
	"math"
	"math/rand/v2"
	"slices"

	"github.com/tamnd/math3-handbook/examples/C13/qmc"
)

func rng(a, b uint64) *rand.Rand { return rand.New(rand.NewPCG(a, b)) }

func main() {
	opening()
	vdc()
	halton12()
	hlawkaZaremba()
	projections()
	roth()
	nets()
	lattices()
	cbc()
	shifts()
	stock()
	exercises()
}

// 5.1: the errors on h_d.
func opening() {
	fmt.Println("== 5.1 h_d = prod e^{x_j}/(e-1)")
	for _, d := range []int{2, 5, 10} {
		s2 := qmc.ExpSigma2(d)
		for _, m := range []int{10, 20} {
			n := 1 << m
			k := int(math.Round(math.Pow(float64(n), 1/float64(d))))
			grid := math.NaN()
			if int(math.Round(math.Pow(float64(k), float64(d)))) == n {
				grid = qmc.MidpointExpError(k, d)
			}
			h := qmc.Rule(qmc.ExpProduct, qmc.Halton(n, qmc.Primes(d))) - 1
			fmt.Printf("d=%d sigma=%.4f n=2^%d MCrmse=%.2e grid k=%d err=%.2e halton err=%.2e\n",
				d, math.Sqrt(s2), m, math.Sqrt(s2/float64(n)), k, grid, h)
		}
	}
}

// 5.4: the first 8 van der Corput points.
func vdc() {
	fmt.Println("== 5.4 van der Corput base 2")
	for i := range uint64(8) {
		a, b := qmc.RadicalInverseFrac(i, 2)
		fmt.Printf("phi(%d)=%d/%d ", i, a, b)
	}
	fmt.Println()
	x := qmc.VanDerCorput(64, 2)
	for n := 1; n <= 16; n++ {
		ds := qmc.StarDiscrepancy1D(x[:n])
		fmt.Printf("n=%d D*=%.6f nD*=%.4f digitsum=%d bound nD*<=%.4f\n", n, ds, float64(n)*ds,
			qmc.DigitSum(uint64(n), 2), float64(n)*qmc.VdCBound(n, 2))
	}
	worst := 0.0
	xs := qmc.VanDerCorput(1<<16, 2)
	for _, n := range []int{100, 1000, 10000, 65536} {
		ds := qmc.StarDiscrepancy1D(xs[:n])
		fmt.Printf("n=%d nD*=%.4f bound=%.4f log2n=%.3f\n", n, float64(n)*ds, float64(n)*qmc.VdCBound(n, 2), math.Log2(float64(n)))
	}
	_ = worst
	c := 2 + 1/math.Log(2)
	fmt.Printf("constant b + (b-1)/log b for b=2: %.4f, b=3: %.4f\n", c, 3+2/math.Log(3))
}

// 5.4: Halton points in bases 2 and 3, n = 12.
func halton12() {
	fmt.Println("== 5.4 Halton n=12 bases 2,3")
	for i := range uint64(12) {
		a, b := qmc.RadicalInverseFrac(i, 2)
		c, d := qmc.RadicalInverseFrac(i, 3)
		fmt.Printf("(%d/%d,%d/%d) ", a, b, c, d)
	}
	fmt.Println()
	pts := qmc.Halton(12, []uint64{2, 3})
	fmt.Printf("D*=%.6f nD*=%.4f D2=%.6f bound D*<=%.4f (nD*<=%.4f)\n", qmc.StarDiscrepancy(pts),
		12*qmc.StarDiscrepancy(pts), qmc.L2Discrepancy(pts), qmc.HaltonBound(12, []uint64{2, 3}),
		12*qmc.HaltonBound(12, []uint64{2, 3}))
	// The local discrepancy at a = (0.6, 0.5) for the figure.
	cnt := 0
	for _, p := range pts {
		if p[0] < 0.6 && p[1] < 0.5 {
			cnt++
		}
	}
	fmt.Printf("box [0,0.6)x[0,0.5): count=%d delta=%.4f\n", cnt, float64(cnt)/12-0.3)
	for _, n := range []int{100, 1000} {
		p := qmc.Halton(n, []uint64{2, 3})
		fmt.Printf("Halton(2,3) n=%d nD*=%.4f bound n D*<=%.2f\n", n, float64(n)*qmc.StarDiscrepancy(p),
			float64(n)*qmc.HaltonBound(n, []uint64{2, 3}))
	}
}

// 5.3: the identity of Hlawka and Zaremba for f = x1 x2.
func hlawkaZaremba() {
	fmt.Println("== 5.3 Hlawka-Zaremba for x1 x2")
	pts := [][]float64{{0, 0}, {0.5, 1.0 / 3}, {0.25, 2.0 / 3}, {0.75, 1.0 / 9}}
	n := float64(len(pts))
	q := qmc.Rule(func(x []float64) float64 { return x[0] * x[1] }, pts)
	i1, i2, i12 := -0.5, -0.5, -0.25
	for _, p := range pts {
		i1 += (1 - p[0]) / n
		i2 += (1 - p[1]) / n
		i12 += (1 - p[0]) * (1 - p[1]) / n
	}
	fmt.Printf("Q=%.6f err=%.6f (=-7/48 %.6f) I1=%.6f I2=%.6f I12=%.6f -I1-I2+I12=%.6f D*=%.6f VHK=3 bound=%.6f\n",
		q, q-0.25, -7.0/48, i1, i2, i12, -i1-i2+i12, qmc.StarDiscrepancy(pts), 3*qmc.StarDiscrepancy(pts))
}

// 5.4: projections of Halton points.
func projections() {
	fmt.Println("== 5.4 Halton projections n=256")
	ps := qmc.Primes(16)
	fmt.Println("primes", ps[14], ps[15])
	for _, b := range [][]uint64{{2, 3}, {ps[14], ps[15]}} {
		p := qmc.Halton(256, b)
		fmt.Printf("bases %v D*=%.4f D2=%.5f\n", b, qmc.StarDiscrepancy(p), qmc.L2Discrepancy(p))
	}
	r := rng(2026, 51)
	p := make([][]float64, 256)
	for i := range p {
		p[i] = []float64{r.Float64(), r.Float64()}
	}
	fmt.Printf("random seed (2026,51) D*=%.4f D2=%.5f\n", qmc.StarDiscrepancy(p), qmc.L2Discrepancy(p))
	g := make([][]float64, 0, 256)
	for i := range 16 {
		for j := range 16 {
			g = append(g, []float64{(float64(i) + 0.5) / 16, (float64(j) + 0.5) / 16})
		}
	}
	fmt.Printf("grid 16x16 D*=%.4f D2=%.5f\n", qmc.StarDiscrepancy(g), qmc.L2Discrepancy(g))
}

// 5.5: Roth's bound.
func roth() {
	fmt.Println("== 5.5 Roth")
	fmt.Printf("c=%.6f\n", qmc.RothC)
	fig := [][]float64{{0.1, 0.7}, {0.3, 0.2}, {0.55, 0.9}, {0.7, 0.45}, {0.9, 0.05}}
	m, E, b := qmc.RothBound(fig)
	fmt.Printf("figure n=5: m=%d E=%v bound=%.5f D2=%.5f\n", m, E, b, qmc.L2Discrepancy(fig))
	two := [][]float64{{0.25, 0.75}, {0.75, 0.25}}
	m, E, b = qmc.RothBound(two)
	fmt.Printf("n=2 {(1/4,3/4),(3/4,1/4)}: m=%d E=%v bound=%.5f general=%.5f D2=%.5f c sqrt(ln2)/2=%.5f\n",
		m, E, b, math.Pow(2, -4.5)*math.Sqrt(24)/16, qmc.L2Discrepancy(two), qmc.RothC*math.Sqrt(math.Ln2)/2)
	best, arg := 1.0, [4]int{}
	const G = 40
	for a := range G {
		for b := range G {
			for c := range G {
				for d := range G {
					p := [][]float64{{(float64(a) + .5) / G, (float64(b) + .5) / G}, {(float64(c) + .5) / G, (float64(d) + .5) / G}}
					if v := qmc.L2Discrepancy(p); v < best {
						best, arg = v, [4]int{a, b, c, d}
					}
				}
			}
		}
	}
	fmt.Printf("min D2 over two points on the grid (i+1/2)/40: %.5f at %v\n", best, arg)
	for _, n := range []int{16, 256, 4096} {
		p := qmc.Halton(n, []uint64{2, 3})
		m, _, b := qmc.RothBound(p)
		fmt.Printf("Halton n=%d m=%d proofbound=%.3e c sqrt(ln n)/n=%.3e D2=%.3e nD2=%.4f\n", n, m, b,
			qmc.RothC*math.Sqrt(math.Log(float64(n)))/float64(n), qmc.L2Discrepancy(p), float64(n)*qmc.L2Discrepancy(p))
	}
}

// 5.6: nets and Sobol' points.
func nets() {
	fmt.Println("== 5.6 nets")
	ham := make([][]uint32, 16)
	for i := range ham {
		a, _ := qmc.RadicalInverseFrac(uint64(i), 2)
		_ = a
		ham[i] = []uint32{uint32(qmc.RadicalInverse(uint64(i), 2) * (1 << 32)), uint32(i) << 28}
	}
	hf := qmc.ToFloat(ham)
	fmt.Printf("(0,4,2)-net t=%d D*=%.5f nD*=%.4f bound=%g\n", qmc.TValue(ham, 4), qmc.StarDiscrepancy(hf),
		16*qmc.StarDiscrepancy(hf), qmc.NetBound(2, 0, 4, 2))
	for i := range 16 {
		fmt.Printf("(%g,%g) ", hf[i][0]*16, hf[i][1]*16)
	}
	fmt.Println(" (times 16)")
	dirs := qmc.SobolDirections(8)
	for j := 1; j < 8; j++ {
		fmt.Printf("dim %d m:", j+1)
		for k := 1; k <= 8; k++ {
			fmt.Printf(" %d", qmc.SobolM(dirs, j, k))
		}
		fmt.Println()
	}
	sp := qmc.SobolInt(8, 3)
	for i, p := range qmc.ToFloat(sp) {
		fmt.Printf("sobol %d: %v\n", i, p)
	}
	for d := 2; d <= 5; d++ {
		for _, m := range []int{4, 6, 8, 10} {
			fmt.Printf("sobol d=%d m=%d t=%d  ", d, m, qmc.TValue(qmc.SobolInt(1<<m, d), m))
		}
		fmt.Println()
	}
	p := qmc.SobolInt(256, 2)
	fmt.Printf("sobol 2d n=256 D*=%.5f nD*=%.3f netbound(t=0,m=8,d=2)=%g\n", qmc.StarDiscrepancy(qmc.ToFloat(p)),
		256*qmc.StarDiscrepancy(qmc.ToFloat(p)), qmc.NetBound(2, 0, 8, 2))
}

// 5.7: lattices.
func lattices() {
	fmt.Println("== 5.7 lattices")
	for _, c := range []struct{ n, z int }{{55, 34}, {13, 8}, {55, 1}, {55, 21}} {
		rho, h := qmc.ZarembaIndex(c.n, [2]int{1, c.z})
		e2 := qmc.KorobovErr2(c.n, []int{1, c.z}, []float64{1, 1})
		q := qmc.Rule(qmc.KorobovTest, qmc.LatticePoints(c.n, []int{1, c.z})) - 1
		fmt.Printf("n=%d z=(1,%d) zaremba=%d h=%v e2=%.6f err(KorobovTest)=%.6f\n", c.n, c.z, rho, h, e2, q)
	}
	// Dual vectors of the Fibonacci lattice with small entries.
	fmt.Print("dual of (55; 1,34) in [-15,15]^2:")
	for h2 := 0; h2 <= 15; h2++ {
		for h1 := -15; h1 <= 15; h1++ {
			if (h1 == 0 && h2 == 0) || (h2 == 0 && h1 < 0) {
				continue
			}
			if ((h1+34*h2)%55+55)%55 == 0 {
				fmt.Printf(" (%d,%d)", h1, h2)
			}
		}
	}
	fmt.Println()
	// The trigonometric polynomial of the exercise on (13; 1, 8).
	f := func(x []float64) float64 {
		return 1 + math.Cos(2*math.Pi*(5*x[0]+x[1])) + math.Sin(2*math.Pi*(x[0]+x[1]))
	}
	fmt.Printf("trig poly on (13;1,8): Q=%.6f\n", qmc.Rule(f, qmc.LatticePoints(13, []int{1, 8})))
	fmt.Println("points (13;1,8):", qmc.LatticePoints(13, []int{1, 8}))
}

func gam(d int) []float64 {
	g := make([]float64, d)
	for j := range g {
		g[j] = 1 / float64((j+1)*(j+1))
	}
	return g
}

// 5.7: CBC.
func cbc() {
	fmt.Println("== 5.7 CBC")
	z, e2 := qmc.CBC(31, 4, gam(4))
	b, l := qmc.BestCBCBound(31, gam(4))
	fmt.Printf("n=31 d=4 z=%v e2=%v bound=%.6f at lambda=%.3f bound(lambda=1)=%.6f\n", z, e2, b, l, qmc.CBCBound(31, gam(4), 1))
	// The full search over all z for n = 31, d = 4 with z_1 = 1.
	best := math.Inf(1)
	var bz []int
	for a := 1; a < 31; a++ {
		for c := 1; c < 31; c++ {
			for d := 1; d < 31; d++ {
				zz := []int{1, a, c, d}
				if v := qmc.KorobovErr2(31, zz, gam(4)); v < best {
					best, bz = v, zz
				}
			}
		}
	}
	fmt.Printf("n=31 best of all z with z1=1: %v e2=%.6f\n", bz, best)
	z, e2 = qmc.CBC(1021, 20, gam(20))
	b, l = qmc.BestCBCBound(1021, gam(20))
	fmt.Printf("n=1021 d=20 z=%v\n e2(d=20)=%.4e e=%.4e bound=%.4e (e %.4e) lambda=%.3f\n", z, e2[19], math.Sqrt(e2[19]), b, math.Sqrt(b), l)
	r := rng(2026, 20)
	worse := 0
	for range 100 {
		zz := []int{1}
		for range 19 {
			zz = append(zz, 1+r.IntN(1020))
		}
		if qmc.KorobovErr2(1021, zz, gam(20)) > e2[19] {
			worse++
		}
	}
	fmt.Printf("random z (seed 2026,20): %d of 100 worse than CBC\n", worse)
	for _, n := range []int{127, 251, 509, 1021, 2039, 4093, 8191, 16381} {
		z, e2 := qmc.CBC(n, 5, gam(5))
		fmt.Printf("cbc5 n=%d z=%v e2=%.4e\n", n, z, e2[4])
	}
}

// 5.8: ten random shifts.
func shifts() {
	fmt.Println("== 5.8 random shifts")
	z, _ := qmc.CBC(1021, 5, gam(5))
	est := qmc.ShiftedLattice(qmc.ExpProduct, 1021, z, 10, rng(2026, 5))
	m, se := qmc.MeanSE(est)
	fmt.Printf("z=%v estimates=%.6f\n mean=%.7f se=%.2e interval=[%.7f, %.7f] err=%.2e\n", z, est, m, se, m-1.96*se, m+1.96*se, m-1)
	r := rng(2026, 6)
	s, ss := 0.0, 0.0
	N := 10 * 1021
	x := make([]float64, 5)
	for range N {
		for j := range x {
			x[j] = r.Float64()
		}
		v := qmc.ExpProduct(x)
		s += v
		ss += v * v
	}
	mean := s / float64(N)
	sd := math.Sqrt((ss - float64(N)*mean*mean) / float64(N-1))
	fmt.Printf("MC N=%d seed (2026,6): mean=%.6f se=%.2e err=%.2e sigma=%.4f\n", N, mean, sd/math.Sqrt(float64(N)), mean-1, math.Sqrt(qmc.ExpSigma2(5)))
	fmt.Printf("ratio of se: %.1f\n", sd/math.Sqrt(float64(N))/se)
}

// 5.9: the stock integrand.
func stock() {
	fmt.Println("== 5.9 stock g_d")
	for _, d := range []int{5, 10, 100} {
		total := 1.0
		first := 0.0
		e := make([]float64, d+1)
		e[0] = 1
		for j := 1; j <= d; j++ {
			v := 1 / (12 * float64(j*j))
			total *= 1 + v
			first += v
			for k := j; k >= 1; k-- {
				e[k] += e[k-1] * v
			}
		}
		total--
		acc, s := 0.0, 0
		for k := 1; k <= d; k++ {
			acc += e[k]
			if acc >= 0.99*total {
				s = k
				break
			}
		}
		fmt.Printf("d=%d var=%.6f first-order share=%.6f order<=2 share=%.6f eff dim(99%%)=%d\n", d, total, first/total, (e[1]+e[2])/total, s)
	}
	for _, d := range []int{5, 10, 20} {
		for _, n := range []int{1021} {
			z, _ := qmc.CBC(n, d, func() []float64 {
				g := make([]float64, d)
				for j := range g {
					g[j] = 1 / float64(j+1)
				}
				return g
			}())
			est := qmc.ShiftedLattice(qmc.Stock, n, z, 10, rng(2026, 9))
			m, se := qmc.MeanSE(est)
			h := qmc.Rule(qmc.Stock, qmc.Halton(n, qmc.Primes(d))) - 1
			total := 1.0
			for j := 1; j <= d; j++ {
				total *= 1 + 1/(12*float64(j*j))
			}
			fmt.Printf("g_%d n=%d lattice(gamma=1/j) mean=%.6f se=%.2e halton err=%.2e MC se=%.2e\n", d, n, m, se, h,
				math.Sqrt((total-1)/float64(n)))
		}
	}
}

func exercises() {
	fmt.Println("== exercises")
	a, b := qmc.RadicalInverseFrac(13, 2)
	c, d := qmc.RadicalInverseFrac(13, 3)
	fmt.Printf("phi2(13)=%d/%d phi3(13)=%d/%d\n", a, b, c, d)
	x := qmc.VanDerCorput(16, 2)
	q := 0.0
	for _, v := range x {
		q += math.Exp(v) / 16
	}
	fmt.Printf("Koksma e^x n=16: D*=%.6f Q=%.6f err=%.6f bound=%.6f\n", qmc.StarDiscrepancy1D(x), q, q-(math.E-1), (math.E-1)*qmc.StarDiscrepancy1D(x))
	s := slices.Clone(x)
	slices.Sort(s)
	fmt.Println("sorted vdC 16:", s[:4], "...")
	one := [][]float64{{0.5}}
	fmt.Printf("one point 1/2: D2=%.6f sqrt(1/12)=%.6f\n", qmc.L2Discrepancy(one), math.Sqrt(1.0/12))
}
