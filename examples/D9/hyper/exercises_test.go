package hyper

import (
	"math"
	"math/big"
	"math/rand/v2"
	"testing"
)

// The numbers of the exercises and of the answers to the checks of D9 Chapter 6.
func TestExercises(t *testing.T) {
	r := rand.New(rand.NewPCG(6, 17))

	// exr:hypc-one-bit: E(a+bx)^4 <= 2 (E(a+bx)^2)^2, equality at a^2 = b^2.
	for i := 0; i < 1000; i++ {
		a, b := r.NormFloat64(), r.NormFloat64()
		e4 := (math.Pow(a+b, 4) + math.Pow(a-b, 4)) / 2
		near(t, "E(a+bx)^4", e4, a*a*a*a+6*a*a*b*b+b*b*b*b, 1e-9*(1+e4))
		atMost(t, "one bit", e4, 2*math.Pow(a*a+b*b, 2))
		near(t, "gap", 2*math.Pow(a*a+b*b, 2)-e4, math.Pow(a*a-b*b, 2), 1e-9*(1+e4))
	}

	// exr:hypc-largest-rho.
	near(t, "rho* (2,6)", StarRho(2, 6), 0.4472, 5e-5)
	near(t, "rho* (4/3,4)", StarRho(4.0/3, 4), 1.0/3, 1e-12)
	near(t, "q for rho 1/2", 1+1/(0.5*0.5), 5, 1e-12)

	// exr:hypc-point-noise: 2^n 1_{a} on n bits, the condition rho^4 + 6 rho^2 <= 3.
	rho2 := 2*math.Sqrt(3) - 3
	near(t, "rho^2", rho2, 0.464102, 5e-7)
	near(t, "rho", math.Sqrt(rho2), 0.681250, 5e-7)
	near(t, "root", rho2*rho2+6*rho2, 3, 1e-12)
	for n := 1; n <= 6; n++ {
		v := make([]float64, 1<<n)
		v[5%len(v)] = math.Pow(2, float64(n))
		for _, rho := range []float64{0.5, 0.68, 0.6812, 0.6813, 0.7} {
			tv := Noise(v, rho)

			for x := range tv {
				dd := popcount(x ^ (5 % len(v)))
				near(t, "T_rho f", tv[x], math.Pow(1+rho, float64(n-dd))*math.Pow(1-rho, float64(dd)), 1e-9)
			}

			near(t, "E (T f)^4", math.Pow(Norm(tv, 4), 4), math.Pow(1+6*rho*rho+math.Pow(rho, 4), float64(n)), 1e-6)
			ok := Norm(tv, 4) <= Norm(v, 2)*(1+1e-12)
			if ok != (rho*rho*rho*rho+6*rho*rho <= 3) {
				t.Errorf("point noise n=%d rho=%v: %v", n, rho, ok)
			}
		}
	}

	// exr:hypc-real-fkn: (x1+x2)/sqrt2 has W^1 = 1 and the values sqrt2, 0, 0, -sqrt2.
	{
		v := []float64{math.Sqrt2, 0, 0, -math.Sqrt2}
		c := Coeffs(v)
		near(t, "W^1", c[1]*c[1]+c[2]*c[2], 1, 1e-12)
		for _, y := range v {
			if math.Abs(math.Abs(y)-1) < 0.1 {
				t.Errorf("value %v near 1", y)
			}
		}
	}

	// exr:hypc-sixth: E S^6 = 15n^3 - 30n^2 + 16n, checked by brute force for n <= 12.
	for n := 1; n <= 12; n++ {
		s := make([]int64, 1<<n)
		for x := range s {
			for i := 0; i < n; i++ {
				s[x] += sign(x, i)
			}
		}
		nn := int64(n)
		want(t, "E S^6", Moment(s, 6), big.NewRat(15*nn*nn*nn-30*nn*nn+16*nn, 1))
		want(t, "count", big.NewRat(nn+15*nn*(nn-1)+90*nn*(nn-1)*(nn-2)/6, 1), big.NewRat(15*nn*nn*nn-30*nn*nn+16*nn, 1))
		// exr:hypc-q-moments: E (S^2 - n)^4 = 60n^4 - 312n^3 + 524n^2 - 272n, and E S^8.
		q := make([]int64, len(s))
		for x := range s {
			q[x] = s[x]*s[x] - nn
		}
		want(t, "E (S^2-n)^4", Moment(q, 4), big.NewRat(60*nn*nn*nn*nn-312*nn*nn*nn+524*nn*nn-272*nn, 1))
		want(t, "E S^8", Moment(s, 8), big.NewRat(105*nn*nn*nn*nn-420*nn*nn*nn+588*nn*nn-272*nn, 1))
		if n >= 2 {
			e := new(big.Rat).Quo(Moment(q, 4), big.NewRat(4*nn*nn*(nn-1)*(nn-1), 1))
			want(t, "E Q_n^4 from S", e, QFourth(nn))
		}
	}
	want(t, "E S^6 n=2", big.NewRat(15*8-30*4+16*2, 1), rat(32, 1))
	qs := []*big.Rat{rat(7, 3), rat(14, 3), rat(32, 5), rat(23, 3), rat(181, 21), rat(131, 14), rat(179, 18), rat(469, 45),
		rat(119, 11), rat(368, 33)}
	for i, w := range qs {
		want(t, "E Q_n^4 list", QFourth(int64(i+3)), w)
	}
	want(t, "E Q_3^4 parts", rat(336, 144), rat(7, 3))
	want(t, "E Z^8 - 4E Z^6 + 6 E Z^4 - 4 E Z^2 + 1", rat(105-60+18-4+1, 1), rat(60, 1))

	// exr:hypc-nonzero: Pr[f != 0] >= 9^{-k} on random sparse polynomials, and the product prod (1+x_i).
	for i := 0; i < 300; i++ {
		n, k := 2+r.IntN(5), r.IntN(4)
		v := randomPoly(r, n, k)
		for j := range v {
			if r.IntN(2) == 0 {
				v[j] = 0
			}
		}
		v = Values(truncate(Coeffs(v), k))
		nz, all := 0, 0.0
		for _, y := range v {
			if math.Abs(y) > 1e-9 {
				nz++
			}
			all += y * y
		}
		if all > 1e-9 {
			atMost(t, "9^-k", math.Pow(9, -float64(k)), float64(nz)/float64(len(v)))
		}
	}

	// exr:hypc-triangles: E f^2 = C(m,3) and degree 3, by brute force for m = 3, 4, 5 (up to 10 edges).
	for m := 3; m <= 5; m++ {
		edge := map[[2]int]int{}
		for i := 0; i < m; i++ {
			for j := i + 1; j < m; j++ {
				edge[[2]int{i, j}] = len(edge)
			}
		}
		e := len(edge)
		v := make([]int64, 1<<e)
		for x := range v {
			for i := 0; i < m; i++ {
				for j := i + 1; j < m; j++ {
					for k := j + 1; k < m; k++ {
						v[x] += sign(x, edge[[2]int{i, j}]) * sign(x, edge[[2]int{j, k}]) * sign(x, edge[[2]int{i, k}])
					}
				}
			}
		}
		c := int64(m * (m - 1) * (m - 2) / 6)
		want(t, "E f^2", Moment(v, 2), big.NewRat(c, 1))
		if d := Degree(floats(v), 1e-9); d != 3 {
			t.Errorf("degree %d", d)
		}
	}
	near(t, "(2e)^{3/2}", math.Pow(2*math.E, 1.5), 12.7, 0.05)
	ex := 3 / (2 * math.E) * math.Pow(100, 2.0/3)
	near(t, "exponent", ex, 11.889, 5e-4)
	near(t, "tail t=100", math.Exp(-ex)*1e6, 6.87, 5e-3)

	// exr:hypc-duality: rho* of (2,3) and of (3/2,2).
	near(t, "(2,3)", StarRho(2, 3), 1/math.Sqrt2, 1e-12)
	near(t, "(3/2,2)", StarRho(1.5, 2), 1/math.Sqrt2, 1e-12)
	for i := 0; i < 200; i++ {
		g := randomFunc(r, 4)
		atMost(t, "||T g||_2 <= ||g||_{3/2}", Norm(Noise(g, 1/math.Sqrt2), 2), Norm(g, 1.5))
	}

	// exr:hypc-leave-set.
	near(t, "2^{-20/3}", math.Pow(2, -20.0/3), 0.00984, 5e-6)
	near(t, "rho = 19/21", math.Pow(2, -20*(1-19.0/21)/(1+19.0/21)), 0.5, 1e-12)
	near(t, "19/21", 19.0/21, 0.905, 5e-4)
	near(t, "flip", (1-19.0/21)/2, 1.0/21, 1e-15)

	// exr:hypc-unbounded: c = ||1 + 0.14 x||_4 / ||1 + 0.2 x||_2.
	{
		near(t, "E(1+0.14x)^4", 1+6*0.14*0.14+math.Pow(0.14, 4), 1.11798416, 1e-12)
		a, b := OneBitNorm(1, 0.14, 4), OneBitNorm(1, 0.2, 2)
		near(t, "||1+0.14x||_4", a, 1.028274, 5e-7)
		near(t, "sqrt 1.04", b, 1.019804, 5e-7)
		c := a / b
		near(t, "c", c, 1.008306, 5e-7)
		near(t, "c^100", math.Pow(c, 100), 2.287, 5e-4)
		near(t, "c^1000", math.Pow(c, 1000), 3911, 1)
		near(t, "product n=10", ProductNorm(0.14, 4, 10)/ProductNorm(0.2, 2, 10), math.Pow(c, 10), 1e-9)
	}

	// exr:hypc-three-k: ||f||_2 <= 3^k ||f||_1 on random polynomials, and prod_{i<=k}(1+x_i).
	for i := 0; i < 300; i++ {
		n, k := 2+r.IntN(5), r.IntN(4)
		v := randomPoly(r, n, k)
		atMost(t, "3^k", Norm(v, 2), math.Pow(3, float64(k))*Norm(v, 1))
		atMost(t, "e^k", Norm(v, 2), math.Pow(math.E, float64(k))*Norm(v, 1))
	}
	for k := 1; k <= 6; k++ {
		v := make([]float64, 1<<k)
		v[0] = math.Pow(2, float64(k))
		near(t, "||prod||_1", Norm(v, 1), 1, 1e-12)
		near(t, "||prod||_2", Norm(v, 2), math.Pow(2, float64(k)/2), 1e-9)
	}

	// exr:hypc-reverse, step 1: C(r,2j) = -r(1-r)B_j(r)/(2j)! < 0 for 0 < r < 1.
	for _, rr := range []*big.Rat{rat(1, 3), rat(1, 2), rat(9, 10)} {
		for j := 1; j <= 6; j++ {
			b := rat(1, 1)
			for i := 2; i <= 2*j-1; i++ {
				b.Mul(b, new(big.Rat).Sub(rat(int64(i), 1), rr))
			}
			f := rat(1, 1)
			for i := 2; i <= 2*j; i++ {
				f.Mul(f, rat(int64(i), 1))
			}
			w := new(big.Rat).Mul(rr, new(big.Rat).Sub(rat(1, 1), rr))
			w.Mul(w, b).Quo(w, f).Neg(w)
			want(t, "C(r,2j)", GenBinom(rr, 2*j), w)
			if w.Sign() >= 0 {
				t.Errorf("C(r,2j) >= 0")
			}
		}
	}
	// Step 2: the termwise inequality and the reverse two-point inequality on a grid.
	for _, p := range []float64{0.3, 0.5, 0.8, 0.95} {
		for _, q := range []float64{0.05, 0.2, 0.29, 0.6} {
			if q >= p {
				continue
			}
			rho := math.Sqrt((1 - p) / (1 - q))
			for j := 2; j <= 8; j++ {
				bq, bp := 1.0, 1.0
				for i := 2; i <= 2*j-1; i++ {
					bq *= float64(i) - q
					bp *= float64(i) - p
				}
				atMost(t, "rho^{2j-2} B_j(q) <= B_j(p)", math.Pow(rho, float64(2*j-2))*bq, bp)
			}
			for e := -0.99; e < 1; e += 0.03 {
				atMost(t, "reverse two-point", OneBitNorm(1, e, p), OneBitNorm(1, rho*e, q))
			}
		}
	}
	for _, i := range []float64{2, 3, 5} {
		for x := 0.0; x < 0.99; x += 0.01 {
			h := func(r float64) float64 { return (i - r) / math.Sqrt(1-r) }
			if h(x+0.005) <= h(x) {
				t.Errorf("h not increasing at %v", x)
			}
		}
	}

	// chk:hypc-opening.
	want(t, "x1+x2 ratio", FourthRatio([]int64{2, 0, 0, -2}), rat(2, 1))
	// chk:hypc-bonami: 3 * 39^2 - 2 * 723.
	want(t, "E l^4", rat(3*39*39-2*(81+1+16+625), 1), rat(3117, 1))
	{
		l := make([]int64, 16)
		a := []int64{3, -1, 2, 5}
		for x := range l {
			for i := range a {
				l[x] += a[i] * sign(x, i)
			}
		}
		want(t, "E l^4 brute", Moment(l, 4), rat(3117, 1))
	}
	near(t, "6/sqrt8", 6/math.Sqrt(8), 2.12, 5e-3)
	// chk:hypc-two-four.
	near(t, "b bound", math.Sqrt(0.16/0.8704), 0.4287, 5e-5)
	near(t, "diff coeffs", 6*0.36-2, 0.16, 1e-12)
	near(t, "diff coeffs 4", 1-math.Pow(0.6, 4), 0.8704, 1e-12)
	// chk:hypc-two-point.
	near(t, "||1 + x/sqrt3||_4", OneBitNorm(1, 1/math.Sqrt(3), 4), math.Pow(28.0/9, 0.25), 1e-12)
	near(t, "(28/9)^{1/4}", math.Pow(28.0/9, 0.25), 1.328, 5e-4)
	near(t, "rho* (3/2,3)", StarRho(1.5, 3), 0.5, 1e-12)
	// chk:hypc-consequences.
	want(t, "5^{3k}", rat(15625, 1), new(big.Rat).SetInt(new(big.Int).Exp(big.NewInt(5), big.NewInt(6), nil)))
	near(t, "4^{-4/3}", math.Pow(4, -4.0/3), 0.1575, 5e-5)
	near(t, "9/64", SubcubeStab(2, 0.5), 9.0/64, 1e-12)
	// chk:hypc-fkn: 14 / 10.
	near(t, "14 eps", 14*0.1, 1.4, 1e-12)
	// chk:hypc-biased.
	m3, m4 := BiasedBit(0.1)
	near(t, "E X^3 p=0.1", m3, 0.8/0.3, 1e-12)
	near(t, "E X^4 p=0.1", m4, 0.73/0.09, 1e-12)
	near(t, "E X^4 p=0.1 dec", m4, 8.111, 5e-4)
	near(t, "rho lambda=0.01", math.Pow(0.01, 0.25)/2, 0.1581, 5e-5)
	near(t, "16/lambda", 16/0.01, 1600, 1e-9)
}

// truncate keeps the coefficients of the sets of size at most k.
func truncate(c []float64, k int) []float64 {
	for s := range c {
		if popcount(s) > k {
			c[s] = 0
		}
	}
	return c
}
