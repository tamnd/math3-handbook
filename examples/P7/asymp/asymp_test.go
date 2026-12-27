package asymp

import (
	"math"
	"math/rand/v2"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s: got %.6f, want %.6f", name, got, want)
	}
}

func choose(n, k int) float64 {
	a, _ := math.Lgamma(float64(n + 1))
	b, _ := math.Lgamma(float64(k + 1))
	c, _ := math.Lgamma(float64(n - k + 1))
	return math.Exp(a - b - c)
}

func simpson(f func(float64) float64, a, b float64, n int) float64 {
	h, s := (b-a)/float64(n), f(a)+f(b)
	for i := 1; i < n; i++ {
		s += f(a+float64(i)*h) * float64(2+2*(i%2))
	}
	return s * h / 3
}

func TestTable(t *testing.T) {
	x := Table{{12, 8}, {5, 15}}
	near(t, "Pearson", x.Pearson(), 5.0128, 5e-5)
	near(t, "likelihood", x.Likelihood(), 5.1345, 5e-5)
	near(t, "Wald odds", x.WaldOdds(), 4.7626, 5e-5)
	near(t, "Wald difference", x.WaldDifference(), 5.7310, 5e-5)
	near(t, "p Pearson", Tail1(x.Pearson()), 0.0252, 5e-5)
	near(t, "p likelihood", Tail1(x.Likelihood()), 0.0235, 5e-5)
	near(t, "p Wald odds", Tail1(x.WaldOdds()), 0.0291, 5e-5)
	near(t, "p Wald difference", Tail1(x.WaldDifference()), 0.0167, 5e-5)
	f := 0.0
	for k := 12; k <= 17; k++ {
		f += 2 * choose(20, k) * choose(20, 17-k) / choose(40, 17)
	}
	near(t, "Fisher", f, 0.0536, 5e-5)
	near(t, "second table", Table{{10, 10}, {5, 15}}.Likelihood(), 2.706, 5e-4)
	b, se := math.Log(12.0*15/(8*5)), math.Sqrt(1/12.0+1/8.0+1/5.0+1/15.0)
	near(t, "log odds ratio", b, 1.504, 5e-4)
	near(t, "log odds lower", b-1.959964*se, 0.153, 5e-4)
	near(t, "log odds upper", b+1.959964*se, 2.855, 5e-4)
	near(t, "odds lower", math.Exp(b-1.959964*se), 1.17, 5e-3)
	near(t, "odds upper", math.Exp(b+1.959964*se), 17.4, 5e-2)
}

func TestConstants(t *testing.T) {
	near(t, "5 percent on the boundary", math.Pow(Quantile(0.95), 2), 2.706, 5e-4)
	near(t, "size with 3.841", Tail1(3.8415)/2, 0.025, 5e-5)
	q := Quantile(0.75)
	near(t, "quartile", q, 0.6745, 5e-5)
	near(t, "density", Density(q), 0.3178, 5e-5)
	v := 0.25 / math.Pow(Density(q)*2*q, 2)
	near(t, "quartile range", v, 1.360, 5e-4)
	near(t, "efficiency", 0.5/v, 0.368, 5e-4)
	near(t, "coverage", 2*Phi(1.959964/math.Sqrt(3))-1, 0.742, 5e-4)
	near(t, "two variances", 2*Phi(-1.959964*math.Sqrt(0.4)), 0.215, 5e-4)
	near(t, "quarter plane", Tail1(4.231)/2+math.Exp(-4.231/2)/4, 0.05, 2e-5)
	near(t, "p of 3.1", Tail1(3.1), 0.078, 5e-4)
	near(t, "bootstrap of a square", 2*Phi(-Quantile(0.75)/2), 0.736, 5e-4)
	tail3 := Tail1(0.324) + 2*math.Sqrt(0.324)*Density(math.Sqrt(0.324))
	near(t, "three degrees of freedom", tail3, 0.955, 5e-4)
	near(t, "digamma", Digamma(1), -0.5772156649, 1e-9)
	near(t, "trigamma", Trigamma(1), math.Pi*math.Pi/6, 1e-9)
}

func TestGammaShape(t *testing.T) {
	a, lr, w, s := GammaShape(50, 0.40)
	near(t, "shape", a, 1.393, 5e-4)
	near(t, "likelihood ratio", lr, 3.07, 5e-3)
	near(t, "Wald", w, 2.43, 5e-3)
	near(t, "score", s, 2.43, 5e-3)
	near(t, "p likelihood ratio", Tail1(lr), 0.080, 5e-4)
	near(t, "p Wald", Tail1(w), 0.119, 5e-4)
	near(t, "p score", Tail1(s), 0.119, 5e-4)
}

// TestHorseKicks computes the estimate of a Poisson mean from the four cells
// 0, 1, 2 and 3 or more, and Pearson's statistic there.
func TestHorseKicks(t *testing.T) {
	c := []float64{109, 65, 22, 4}
	cells := func(m float64) []float64 {
		e := math.Exp(-m)
		return []float64{e, m * e, m * m / 2 * e, 1 - e*(1+m+m*m/2)}
	}
	l := func(m float64) float64 {
		s := 0.0
		for j, p := range cells(m) {
			s += c[j] * math.Log(p)
		}
		return s
	}
	lo, hi := 0.3, 1.0
	for range 200 {
		a, b := lo+(hi-lo)/3, hi-(hi-lo)/3
		if l(a) < l(b) {
			lo = a
		} else {
			hi = b
		}
	}
	x2 := func(m float64) float64 {
		s := 0.0
		for j, p := range cells(m) {
			s += (c[j] - 200*p) * (c[j] - 200*p) / (200 * p)
		}
		return s
	}
	near(t, "estimate from the cells", lo, 0.6083, 5e-5)
	near(t, "X2 with the estimate from the cells", x2(lo), 0.324, 5e-4)
	near(t, "p with two degrees of freedom", math.Exp(-x2(lo)/2), 0.850, 5e-4)
	near(t, "X2 with the mean", x2(0.61), 0.324, 5e-4)
	near(t, "p with the mean, two degrees of freedom", math.Exp(-x2(0.61)/2), 0.851, 5e-4)
	x := x2(0.61)
	near(t, "p with the mean, three degrees of freedom", Tail1(x)+2*math.Sqrt(x)*Density(math.Sqrt(x)), 0.956, 5e-4)
}

// TestBatches computes the chance that the estimate of the variance between six
// batches of five is 0, if the true variance is 0.
func TestBatches(t *testing.T) {
	a, b := 2.5, 12.0
	la, _ := math.Lgamma(a)
	lb, _ := math.Lgamma(b)
	lab, _ := math.Lgamma(a + b)
	z := 1.2 * 5 / (1.2*5 + 24)
	// the law of 5F/(5F + 24) is beta(5/2, 12); substitute x = u*u
	p := simpson(func(u float64) float64 {
		return 2 * math.Pow(u, 2*a-1) * math.Pow(1-u*u, b-1)
	}, 0, math.Sqrt(z), 2000) * math.Exp(lab-la-lb)
	near(t, "P(F(5,24) <= 1.2)", p, 0.661, 5e-4)
}

// TestSigns computes the size of the F test for two groups of ten with the
// errors +1 and -1 with equal chances.
func TestSigns(t *testing.T) {
	size := func(m int, crit float64) float64 {
		s, M := 0.0, float64(m)
		for a := 0; a <= m; a++ {
			for b := 0; b <= m; b++ {
				x, y := 2*float64(a)/M-1, 2*float64(b)/M-1
				ssw := M*(1-x*x) + M*(1-y*y)
				num := M / 2 * (x - y) * (x - y)
				if num > 0 && num*(2*M-2) > crit*ssw {
					s += choose(m, a) * choose(m, b) * math.Pow(0.5, 2*M)
				}
			}
		}
		return s
	}
	near(t, "ten in a group", size(10, 3.8415), 0.052, 5e-4)
	near(t, "fifty in a group", size(50, 3.8415), 0.057, 5e-4)
	near(t, "ten in a group, F law", size(10, 4.4139), 0.042, 5e-4)
}

func TestExponential(t *testing.T) {
	s, term := 0.0, math.Exp(-10)
	for j := 0; j < 10; j++ {
		s += term
		term *= 10 / float64(j+1)
	}
	near(t, "P(mean of ten <= 1)", 1-s, 0.54207, 5e-6)
	near(t, "Edgeworth", 0.5+2*Density(0)/(6*math.Sqrt(10)), 0.54205, 5e-6)
}

func pairs(n int, r float64, rng *rand.Rand) [][]float64 {
	x, y := make([]float64, n), make([]float64, n)
	for i := range n {
		x[i], y[i] = rng.NormFloat64(), rng.NormFloat64()
	}
	std := func(v []float64) {
		m, s := 0.0, 0.0
		for _, a := range v {
			m += a / float64(n)
		}
		for _, a := range v {
			s += (a - m) * (a - m) / float64(n)
		}
		for i := range v {
			v[i] = (v[i] - m) / math.Sqrt(s)
		}
	}
	std(x)
	c := 0.0
	std(y)
	for i := range n {
		c += x[i] * y[i] / float64(n)
	}
	for i := range n {
		y[i] -= c * x[i]
	}
	std(y)
	rows := make([][]float64, n)
	for i := range n {
		rows[i] = Moments(x[i], r*x[i]+math.Sqrt(1-r*r)*y[i])
	}
	return rows
}

func TestCorrelation(t *testing.T) {
	near(t, "Fisher's value", math.Atanh(0.6), 0.6931, 5e-5)
	a, b := FisherInterval(0.6, 50, 0.05)
	near(t, "Fisher lower", a, 0.386, 5e-4)
	near(t, "Fisher upper", b, 0.753, 5e-4)
	q := func(rho float64) float64 { return CorrelationLR(0.6, rho, 50) }
	a, b = Ends(q, 0.6, -1+1e-12, 1-1e-12, 3.8415)
	near(t, "likelihood ratio lower", a, 0.392, 5e-4)
	near(t, "likelihood ratio upper", b, 0.750, 5e-4)
	near(t, "normal se", (1-0.36)/math.Sqrt(50), 0.0905, 5e-5)

	rows := pairs(50, 0.6, rand.New(rand.NewPCG(6, 11)))
	est, se := Delta(rows, Correlation)
	near(t, "r", est, 0.6, 1e-12)
	near(t, "delta se", se, 0.0900, 5e-5)
	near(t, "delta lower", est-1.959964*se, 0.424, 5e-4)
	near(t, "delta upper", est+1.959964*se, 0.776, 5e-4)
	a, b = BootstrapT(rows, Correlation, 0.05, 4000, rand.New(rand.NewPCG(1, 2)))
	near(t, "bootstrap-t lower", a, 0.367, 5e-4)
	near(t, "bootstrap-t upper", b, 0.782, 5e-4)
	// the influence function gives the same standard error
	s := 0.0
	for _, m := range rows {
		x, y := m[0], m[1]
		u := x*y - 0.3*(x*x+y*y)
		s += u * u
	}
	near(t, "influence", math.Sqrt(s)/50, se, 1e-8)
}

// TestPoissonSizes computes the exact sizes of the three tests with the level
// 0.05 for a Poisson mean 0.2.
func TestPoissonSizes(t *testing.T) {
	want := map[int][3]float64{
		20:  {0.040, 0.094, 0.069},
		50:  {0.056, 0.074, 0.037},
		100: {0.043, 0.052, 0.056},
		200: {0.049, 0.057, 0.047},
	}
	for _, n := range []int{20, 50, 100, 200} {
		mu := 0.2 * float64(n)
		p, size := math.Exp(-mu), [3]float64{}
		for s := 0; s < 400; s++ {
			lr, w, sc := PoissonTests(s, n, 0.2)
			for i, q := range []float64{lr, w, sc} {
				if q > 3.8415 {
					size[i] += p
				}
			}
			p *= mu / float64(s+1)
		}
		for i := range size {
			near(t, "size", size[i], want[n][i], 5e-4)
		}
	}
	lr, w, s := PoissonTests(50, 40, 1)
	near(t, "likelihood ratio", lr, 2.314, 5e-4)
	near(t, "Wald", w, 2, 1e-12)
	near(t, "score", s, 2.5, 1e-12)
	se := math.Sqrt(1.25 / 40)
	near(t, "Wald lower", 1.25-1.959964*se, 0.904, 5e-4)
	near(t, "Wald upper", 1.25+1.959964*se, 1.596, 5e-4)
	near(t, "Wald lower, logarithm", 1.25*math.Exp(-1.959964*se/1.25), 0.947, 5e-4)
	near(t, "Wald upper, logarithm", 1.25*math.Exp(1.959964*se/1.25), 1.649, 5e-4)
}
