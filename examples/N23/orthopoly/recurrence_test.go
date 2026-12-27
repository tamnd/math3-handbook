package orthopoly

import (
	"math"
	"math/big"
	"slices"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol) {
		t.Errorf("%s = %.16g, want %.16g", name, got, want)
	}
}

func apply(x, w []float64, f func(float64) float64) float64 {
	sum := 0.0
	for k := range x {
		sum += w[k] * f(x[k])
	}
	return sum
}

func gauss(t *testing.T, r Recurrence, n int) (x, w []float64) {
	t.Helper()
	x, w, err := r.Gauss(n)
	if err != nil {
		t.Fatal(err)
	}
	return x, w
}

func TestThreeNodes(t *testing.T) {
	r := Jacobi(3, 0, 0)
	near(t, "a_1", r.A[0], 0.5773502691896258, 1e-15)
	near(t, "a_2", r.A[1], 0.5163977794943222, 1e-15)
	x, w := gauss(t, r, 3)
	for k := range x {
		if math.Abs(x[k]) < 0.1 {
			near(t, "middle node", x[k], 0, 1e-14)
			near(t, "middle weight", w[k], 8.0/9, 1e-14)
		} else {
			near(t, "outer node", math.Abs(x[k]), math.Sqrt(0.6), 1e-14)
			near(t, "outer weight", w[k], 5.0/9, 1e-14)
		}
	}
	near(t, "rule for exp", apply(x, w, math.Exp), 2.3503369286800, 1e-13)
}

func TestFiveNodes(t *testing.T) {
	x, w := gauss(t, Jacobi(5, 0, 0), 5)
	diff := math.E - 1/math.E - apply(x, w, math.Exp)
	near(t, "error for exp", diff, 8.247769e-10, 1e-14)
	k5 := 5.5 * math.Pow(3628800.0/(32*14400), 2) // kappa_5^2
	near(t, "bound", math.E/(3628800*k5), 2.196178e-9, 1e-14)
}

// The weights are values of the Christoffel function, and the rule is exact
// up to the degree 2n-1.
func TestFamilies(t *testing.T) {
	gamma := math.Gamma
	for _, c := range []struct {
		name   string
		r      Recurrence
		moment func(j int) float64
	}{
		{"Legendre", Jacobi(12, 0, 0), func(j int) float64 { return (1 + math.Pow(-1, float64(j))) / float64(j+1) }},
		{"Chebyshev", Jacobi(12, -0.5, -0.5), func(j int) float64 {
			if j%2 == 1 {
				return 0
			}
			return gamma(float64(j+1)/2) * math.Sqrt(math.Pi) / gamma(float64(j)/2+1)
		}},
		{"Laguerre", Laguerre(12, 0.5), func(j int) float64 { return gamma(float64(j) + 1.5) }},
		{"Hermite", Hermite(12), func(j int) float64 {
			if j%2 == 1 {
				return 0
			}
			return gamma(float64(j+1) / 2)
		}},
	} {
		n := 10
		x, w := gauss(t, c.r, n)
		for k := range x {
			near(t, c.name+" weight", w[k]/c.r.Christoffel(n, x[k]), 1, 1e-8)
			near(t, c.name+" node", c.r.Values(n, x[k])[n]*math.Sqrt(w[k]), 0, 1e-11)
		}
		for j := range 2 * n {
			want := c.moment(j)
			got := apply(x, w, func(x float64) float64 { return math.Pow(x, float64(j)) })
			near(t, c.name+" moment", got, want, 1e-12*(1+gamma(float64(j)+1.5)))
		}
	}
}

func TestLegendreValues(t *testing.T) {
	for _, c := range []struct {
		n             int
		value, approx float64
	}{
		{10, -0.188229, -0.191717},
		{50, -0.031059, -0.031382},
		{200, -0.0156505, -0.0156912},
	} {
		near(t, "P_n(1/2)", Legendre(c.n, 0.5), c.value, 5e-7)
		near(t, "leading term", LegendreAsymptotic(c.n, math.Pi/3), c.approx, 5e-7)
	}
	near(t, "Mehler-Heine", Legendre(50, math.Cos(2.0/50)), 0.212379037449157, 1e-13)
	near(t, "n+1/2", Legendre(50, math.Cos(2/50.5)), 0.223901197472133, 1e-13)
	near(t, "J_0(2)", math.J0(2), 0.223890779141236, 1e-13)
}

// The gap measure dx on [-2,-1] and [1,2], and the moments as fractions.
func TestFromMoments(t *testing.T) {
	var s []*big.Rat
	for j := range 12 {
		m := new(big.Rat)
		if j%2 == 0 {
			m.SetFrac64(2*(1<<(j+1)-1), int64(j+1))
		}
		s = append(s, m)
	}
	b, a2 := FromMoments(s)
	if a2[0].Cmp(big.NewRat(7, 3)) != 0 || a2[1].Cmp(big.NewRat(34, 105)) != 0 {
		t.Errorf("a_1^2 = %v, a_2^2 = %v", a2[0], a2[1])
	}
	r := Recurrence{Mass: 2}
	for k := range b {
		if b[k].Sign() != 0 {
			t.Errorf("b_%d = %v", k, b[k])
		}
		r.B = append(r.B, 0)
		if k < len(a2) {
			f, _ := a2[k].Float64()
			r.A = append(r.A, math.Sqrt(f))
		}
	}
	x, _ := gauss(t, r, 5)
	slices.Sort(x)
	for k, want := range []float64{-1.8488584110242, -1.3105806669134, 0, 1.3105806669134, 1.8488584110242} {
		near(t, "zero of p_5", x[k], want, 1e-12)
	}
}

// The weight exp(-x^4): exercise exr:opol-freud.
func TestFreud(t *testing.T) {
	s := make([]*big.Rat, 10)
	for j := range s {
		switch {
		case j%2 == 1:
			s[j] = new(big.Rat)
		case j < 4:
			s[j] = new(big.Rat).SetFloat64(math.Gamma(float64(j+1)/4) / 2)
		default:
			s[j] = new(big.Rat).Mul(s[j-4], big.NewRat(int64(j-3), 4))
		}
	}
	_, a2 := FromMoments(s)
	r := Recurrence{Mass: math.Gamma(0.25) / 2, B: make([]float64, 5)}
	c := []float64{0}
	for _, q := range a2 {
		f, _ := q.Float64()
		c = append(c, f)
		r.A = append(r.A, math.Sqrt(f))
	}
	for n := 1; n < 4; n++ {
		near(t, "n", 4*c[n]*(c[n-1]+c[n]+c[n+1]), float64(n), 1e-10)
	}
	x, w := gauss(t, r, 5)
	for k := range x {
		switch y := math.Abs(x[k]); {
		case y < 0.1:
			near(t, "weight", w[k], 0.70354156402745, 1e-9)
		case y < 1:
			near(t, "node", y, 0.65524817492254, 1e-10)
			near(t, "weight", w[k], 0.48387058963257, 1e-9)
		default:
			near(t, "node", y, 1.1804579584781, 1e-10)
			near(t, "weight", w[k], 0.070761105409187, 1e-9)
		}
	}
}

// Degree 30 on [0, 1]: the eigenvalues are right, and the coefficients
// rounded to float64 belong to a polynomial with only 16 real zeros.
func TestDegree30(t *testing.T) {
	x, _ := gauss(t, Jacobi(30, 0, 0), 30)
	slices.Sort(x)
	near(t, "largest zero", (1+x[29])/2, 0.998446742037, 1e-12)
	near(t, "smallest zero", (1+x[0])/2, 0.00155325796268, 1e-12)
	near(t, "P_30 at its zero", Legendre(30, x[29]), 0, 1e-12)

	exact, rounded := []*big.Rat{}, []*big.Rat{}
	for _, c := range ShiftedLegendre(30) {
		q := new(big.Rat).SetInt(c)
		f, _ := q.Float64()
		exact = append(exact, q)
		rounded = append(rounded, new(big.Rat).SetFloat64(f))
	}
	lo, hi := big.NewRat(-1000, 1), big.NewRat(1000, 1)
	if n := RootsBetween(exact, lo, hi); n != 30 {
		t.Errorf("exact coefficients: %d real zeros", n)
	}
	if n := RootsBetween(rounded, lo, hi); n != 16 {
		t.Errorf("rounded coefficients: %d real zeros, want 16", n)
	}
}
