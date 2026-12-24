package hermite

import (
	"fmt"
	"math"
	"math/big"
	"strings"
	"testing"
)

const prec = 400

func fl(x int64) *big.Float { return new(big.Float).SetPrec(prec).SetInt64(x) }

// exp1 returns e, and zeta2 returns pi^2/6 with Machin's formula for pi.
func exp1() *big.Float {
	sum, term := fl(1), fl(1)
	for k := int64(1); k < 120; k++ {
		term.Quo(term, fl(k))
		sum.Add(sum, term)
	}
	return sum
}

func pi() *big.Float {
	arctan := func(n int64) *big.Float {
		sum, pow := fl(0), new(big.Float).Quo(fl(1), fl(n))
		for k := int64(0); k < 300; k++ {
			t := new(big.Float).Quo(pow, fl(2*k+1))
			if k%2 == 1 {
				t.Neg(t)
			}
			sum.Add(sum, t)
			pow.Quo(pow, fl(n*n))
		}
		return sum
	}
	x := new(big.Float).Mul(fl(16), arctan(5))
	return x.Sub(x, new(big.Float).Mul(fl(4), arctan(239)))
}

func zeta2() *big.Float {
	x := pi()
	x.Mul(x, x)
	return x.Quo(x, fl(6))
}

// form returns q x - p.
func form(q *big.Int, x *big.Float, p *big.Int) float64 {
	y := new(big.Float).SetPrec(prec).SetInt(q)
	y.Mul(y, x)
	v, _ := y.Sub(y, new(big.Float).SetPrec(prec).SetInt(p)).Float64()
	return v
}

func want(t *testing.T, name string, got any, text string) {
	t.Helper()
	if s := fmt.Sprint(got); s != text {
		t.Errorf("%s: %s, want %s", name, s, text)
	}
}

// cut writes x with n decimals without rounding, as the text does before dots.
func cut(x float64, n int) string {
	s := fmt.Sprintf("%.15f", x)
	return s[:strings.Index(s, ".")+1+n]
}

func TestFractions(t *testing.T) {
	e := exp1()
	want(t, "m=1 s=1", Fractions(1, 1), "[0 1]")
	want(t, "m=1 s=2", Fractions(1, 2), "[3 8]")
	want(t, "m=1 s=3", Fractions(1, 3), "[32 87]")
	want(t, "m=2 s=3", Fractions(2, 3), "[6272 17049 46344]")
	want(t, "m=2 s=5", Fractions(2, 5), "[1214222672 3300599425 8971959440]")
	e2 := new(big.Float).Mul(e, e)
	f, g, h, k := Fractions(1, 2), Fractions(1, 3), Fractions(2, 3), Fractions(2, 5)
	want(t, "3e-8", cut(form(f[0], e, f[1]), 4), "0.1548")
	want(t, "32e-87", cut(form(g[0], e, g[1]), 4), "-0.0149")
	want(t, "6272e", cut(form(h[0], e, h[1]), 4), "0.0636")
	want(t, "6272e^2", cut(form(h[0], e2, h[2]), 4), "0.1598")
	want(t, "s=5, e", fmt.Sprintf("%.5f", math.Abs(form(k[0], e, k[1]))), "0.00059")
	want(t, "s=5, e^2", fmt.Sprintf("%.4f", math.Abs(form(k[0], e2, k[2]))), "0.0015")
	for m := int64(1); m <= 4; m++ {
		for s := int64(1); s <= 8; s++ {
			v, S := Fractions(m, s), big.NewInt(s)
			c := new(big.Int).MulRange(1, m)
			if m%2 == 1 {
				c.Neg(c)
			}
			c.Exp(c, S, nil)
			if c.Sub(c, v[0]).Mod(c, S).Sign() != 0 {
				t.Errorf("m=%d s=%d: Q modulo s", m, s)
			}
			for _, p := range v[1:] {
				if new(big.Int).Mod(p, S).Sign() != 0 {
					t.Errorf("m=%d s=%d: s does not divide P", m, s)
				}
			}
		}
	}
	if x := math.Abs(71*math.E - 193); x >= 0.002 {
		t.Error("71e - 193 =", x)
	}
}

func TestPrimes(t *testing.T) {
	want(t, "value", cut(math.E*math.E-2*math.E-2, 4), "-0.0475")
	want(t, "factor", cut(2*math.E+2*math.E*math.E, 2), "20.21")
	a := []int64{-2, -2, 1}
	want(t, "p=23", fmt.Sprintf("%.1f", Bound(a, 23)), "5.3")
	want(t, "p=29", fmt.Sprintf("%.4f", Bound(a, 29)), "0.0051")
	for p, c := range map[string][]int64{
		"29 ": a, "29": {1, -3, 1}, "11": {-8, 3}, "23": {-19, 7},
	} {
		want(t, fmt.Sprint(c), LeastPrime(c), strings.TrimSpace(p))
	}
	// Exercise on degree 2: |f| <= 2 M^(p-1) on [0, 2], M = 2/(3 sqrt 3).
	M, top := 2/(3*math.Sqrt(3)), 0.0
	for i := range 200001 {
		x := float64(i) / 1e5
		top = math.Max(top, math.Abs(x*(x-1)*(x-2)))
	}
	if math.Abs(top-M) > 1e-8 {
		t.Error("maximum", top)
	}
	c := 10 * (math.E + 2*math.E*math.E)
	want(t, "sum", fmt.Sprintf("%.1f", c), "175.0")
	want(t, "p=5", fmt.Sprintf("%.3f", c*2*math.Pow(M, 4)/24), "0.320")
	want(t, "p=7", fmt.Sprintf("%.4f", c*2*math.Pow(M, 6)/720), "0.0016")
}

func TestRootTen(t *testing.T) {
	// f = x^2 (x^2 + 10)^3 for p = 3, and F = f + f' + ...
	c := []int64{0, 0, 1000, 0, 300, 0, 30, 0, 1}
	F := make([]int64, len(c))
	for len(c) > 0 {
		for i, a := range c {
			F[i] += a
		}
		for i := 1; i < len(c); i++ {
			c[i-1] = int64(i) * c[i]
		}
		c = c[:len(c)-1]
	}
	// F(r) + F(-r) for r^2 = -10 uses only the even powers.
	sum, pow := 2*F[0], int64(2)
	for i := 0; i < len(F); i += 2 {
		sum += pow * F[i]
		pow *= -10
	}
	want(t, "integer", -sum/2, "1360")
	if 1360%3 != 1 || ((-2*1000)%3+3)%3 != 1 {
		t.Error("congruence")
	}
	want(t, "2+2cos", fmt.Sprintf("%.6f", 2+2*math.Cos(math.Sqrt(10))), "0.000428") // 0.00042... in the text
}

func TestBeukers(t *testing.T) {
	z := zeta2()
	fracs := []string{"0/1", "5/3", "125/76", "8705/5292", "10975/6672"}
	dist := []string{"", "%.3f 0.022", "%.5f 0.00020", "%.7f 0.0000017", "%.9f 0.000000014"}
	bs := []string{"1", "3", "19", "147", "1251"}
	psi := Psi(200)
	delta := math.Pow((math.Sqrt(5)-1)/2, 5)
	first := 0
	for n := int64(0); n <= 24; n++ {
		a, b := Beukers(n)
		sum := new(big.Int)
		alt := new(big.Int)
		for k := int64(0); k <= n; k++ {
			x, y := new(big.Int).Binomial(n, k), new(big.Int).Binomial(n+k, k)
			sum.Add(sum, new(big.Int).Mul(new(big.Int).Mul(x, x), y))
			v := new(big.Int).Mul(x, new(big.Int).Mul(y, y))
			if (n+k)%2 == 1 {
				v.Neg(v)
			}
			alt.Add(alt, v)
		}
		if sum.Cmp(b) != 0 || alt.Cmp(b) != 0 {
			t.Errorf("n=%d: b = %v, sums %v, %v", n, b, sum, alt)
		}
		d := LCM(n)
		if v := new(big.Rat).Mul(a, new(big.Rat).SetInt(new(big.Int).Mul(d, d))); !v.IsInt() {
			t.Errorf("n=%d: d_n^2 a_n = %v", n, v)
		}
		// I_n = (den b zeta - num)/den
		q := new(big.Int).Mul(a.Denom(), b)
		den, _ := new(big.Float).SetInt(a.Denom()).Float64()
		I := form(q, z, a.Num()) / den
		if (I > 0) != (n%2 == 0) || math.Abs(I) > math.Pow(delta, float64(n))*math.Pi*math.Pi/6*(1+1e-12) {
			t.Errorf("I_%d = %g", n, I)
		}
		if B, _ := new(big.Float).SetInt(b).Float64(); B > math.Phi*math.Pow(delta, -float64(n)) {
			t.Errorf("b_%d too large", n)
		}
		if up := 2*psi[n] + float64(n)*math.Log(delta) + math.Log(math.Pi*math.Pi/6); first == 0 && n > 0 && up < -math.Log(1000) {
			first = int(n)
		}
		if n <= 4 {
			want(t, "b", b, bs[n])
			want(t, "a/b", new(big.Rat).Quo(a, new(big.Rat).SetInt(b)), fracs[n])
		}
		if 1 <= n && n <= 4 {
			B, _ := new(big.Float).SetInt(b).Float64()
			f := strings.Fields(dist[n])
			want(t, "distance", fmt.Sprintf(f[0], math.Abs(I)/B), f[1])
		}
	}
	want(t, "first n for q = 1000", first, "10")
	want(t, "delta", cut(delta, 4), "0.0901")
	lam := -math.Log(delta)
	want(t, "log 1/delta", cut(lam, 4), "2.4060")
	const D = 2.2112
	want(t, "exponent", cut(1+(lam+D)/(lam-D), 3), "24.695")
	if x := 1 + (lam+2)/(lam-2); x > 11.86 || x < 11.85 {
		t.Error("exponent with the prime number theorem", x)
	}
	l2 := math.Log(3 + 2*math.Sqrt2)
	if x := 1 + (l2+1.1056)/(l2-1.1056); x > 5.37 || x < 5.36 {
		t.Error("exponent of log 2", x)
	}
}

func TestChebyshev(t *testing.T) {
	A := math.Log(2)/2 + math.Log(3)/3 + math.Log(5)/5 - math.Log(30)/30
	want(t, "A0", cut(A, 5), "0.92129")
	want(t, "6A0/5", cut(1.2*A, 5), "1.10555")
	psi := Psi(20000)
	best := 1
	for n := 1; n <= 20000; n++ {
		if psi[n]/float64(n) > psi[best]/float64(best) {
			best = n
		}
		if n <= 150 {
			d, _ := new(big.Float).SetInt(LCM(int64(n))).Float64()
			if math.Abs(math.Log(d)-psi[n]) > 1e-9 {
				t.Errorf("psi(%d) = %g", n, psi[n])
			}
		}
	}
	want(t, "largest quotient", best, "113")
	want(t, "its value", cut(psi[113]/113, 4), "1.0388")
	plus, minus, sum := "", "", 0
	for j := 1; j <= 30; j++ {
		s := 1
		for _, p := range []int{2, 3, 5} {
			if j%p == 0 {
				s--
			}
		}
		if j == 30 {
			s++
		}
		switch s {
		case 1:
			plus += fmt.Sprint(" ", j)
		case -1:
			minus += fmt.Sprint(" ", j)
		}
		if sum += s; sum != 0 && sum != 1 {
			t.Error("partial sum", j, sum)
		}
	}
	want(t, "plus", plus, " 1 7 11 13 17 19 23 29")
	want(t, "minus", minus, " 6 10 12 15 18 20 24 30")
	for n := int64(1); n <= 20; n++ {
		f := func(k int64) *big.Int { return new(big.Int).MulRange(1, k*n) }
		num := new(big.Int).Mul(f(30), f(1))
		den := new(big.Int).Mul(f(15), new(big.Int).Mul(f(10), f(6)))
		if num.Rem(num, den).Sign() != 0 {
			t.Error("Chebyshev's quotient for n =", n)
		}
	}
}

func TestCovers(t *testing.T) {
	for _, c := range []struct {
		n, last int
		length  string
	}{{3, 8, "0.792"}, {4, 8, "0.338"}, {3, 30, "0.821"}, {4, 30, "0.344"}, {6, 30, "0.070"}} {
		want(t, fmt.Sprint(c.n, c.last), fmt.Sprintf("%.3f", CoverLength(c.n, c.last)), c.length)
	}
}

func TestDecimals(t *testing.T) {
	fact := func(n int) int { return int(new(big.Int).MulRange(1, int64(n)).Int64()) }
	L, u, v := "0.", "0.", "0."
	for i := 1; i <= 30; i++ {
		d := "0"
		for k := 1; k <= 5; k++ {
			if i == fact(k) {
				d = "1"
			}
		}
		L += d
		a, b := "0", "0"
		for k := 1; k <= 3; k++ {
			if fact(2*k-1) <= i && i < fact(2*k) {
				a = "3"
			}
			if fact(2*k) <= i && i < fact(2*k+1) {
				b = "3"
			}
		}
		u, v = u+a, v+b
		if (a == "3") == (b == "3") {
			t.Error("place", i)
		}
	}
	for _, c := range [][2]string{
		{L, "0.110001000000000000000001000"},
		{u, "0.30000333333333333333333000"},
		{v, "0.03333000000000000000000333"},
	} {
		if !strings.HasPrefix(c[0], c[1]) {
			t.Errorf("%s, want %s", c[0], c[1])
		}
	}
}
