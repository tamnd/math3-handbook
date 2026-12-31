package dimred

import (
	"math"
	"math/big"
	"testing"
)

func r(a, b int64) *big.Rat { return big.NewRat(a, b) }

func add(x ...*big.Rat) *big.Rat {
	s := new(big.Rat)
	for _, y := range x {
		s.Add(s, y)
	}
	return s
}

func mul(x ...*big.Rat) *big.Rat {
	s := r(1, 1)
	for _, y := range x {
		s.Mul(s, y)
	}
	return s
}

func neg(x *big.Rat) *big.Rat { return new(big.Rat).Neg(x) }

// achGap returns the gap -eps^2/4 + eps^3/6 - [s(1 - eps) + u - u^2/2 + c3 u^3/3] of exr:dimr-achlioptas-lower, for
// s = t, eps = 2s/(1 - 2s) and u = -s + 3s^2/2; c3 is 1 with the cubic term and 0 without it.
func achGap(s *big.Rat, c3 int64) *big.Rat {
	one := r(1, 1)
	den := add(one, mul(r(-2, 1), s))
	eps := new(big.Rat).Quo(mul(r(2, 1), s), den)
	u := add(neg(s), mul(r(3, 2), s, s))
	T := add(mul(r(-1, 4), eps, eps), mul(r(1, 6), eps, eps, eps))
	E := add(mul(s, add(one, neg(eps))), u, mul(r(-1, 2), u, u), mul(r(c3, 3), u, u, u))
	return add(T, neg(E))
}

// achG is G(s) = s^3 (1/6 + 21/8 s - 3/2 s^2 - 235/24 s^3 + 147/4 s^4 - 63/2 s^5 + 9 s^6).
func achG(s *big.Rat) *big.Rat {
	c := []*big.Rat{r(1, 6), r(21, 8), r(-3, 2), r(-235, 24), r(147, 4), r(-63, 2), r(9, 1)}
	v, p := new(big.Rat), r(1, 1)
	for _, x := range c {
		v.Add(v, mul(x, p))
		p = mul(p, s)
	}
	return mul(v, s, s, s)
}

func binom(n, k int64) int64 { return new(big.Int).Binomial(n, k).Int64() }

// The numbers of the solutions that dimred_test.go does not pin.
func TestSolutions(t *testing.T) {
	// exr:dimr-one-dim: P(1/2 <= Z^2 <= 3/2) = 2(Phi(sqrt(3/2)) - Phi(sqrt(1/2)))
	near(t, "P(|Z^2 - 1| <= 1/2)", math.Erf(math.Sqrt(0.75))-math.Erf(math.Sqrt(0.25)), 0.258829, 5e-7)

	// exr:dimr-jaccard: A = {1..7}, B = {5..9}
	a, b := []int{1, 2, 3, 4, 5, 6, 7}, []int{5, 6, 7, 8, 9}
	j := Jaccard(a, b)
	want(t, "J", j, r(1, 3))
	want(t, "J^3", mul(j, j, j), r(1, 27))

	// exr:dimr-bit-three: words at distance 3 in dimension 16, one bit and four bits
	p := r(13, 16)
	want(t, "(13/16)^4", mul(p, p, p, p), r(28561, 65536))
	near(t, "(13/16)^4", 28561.0/65536, 0.435806, 5e-7)

	// exr:dimr-lower-vs-upper: g(eps) = ln((1 + eps)e^{-eps}) - ln((1 - eps)e^{eps}) >= 0 on a grid
	for i := 1; i < 1000; i++ {
		e := float64(i) / 1000
		if g := math.Log1p(e) - math.Log1p(-e) - 2*e; g < 0 {
			t.Errorf("g(%g) = %g < 0", e, g)
		}
	}

	// exr:dimr-angle-estimate: B ~ Bin(64, 1/3), P(|B/64 - 1/3| >= 1/12) exactly, and the bound of Chebyshev
	tail := new(big.Rat)
	for k := int64(0); k <= 64; k++ {
		d := new(big.Rat).Sub(r(k, 64), r(1, 3))
		if d.Abs(d).Cmp(r(1, 12)) >= 0 {
			pk := new(big.Rat).SetFrac(new(big.Int).Mul(new(big.Int).Binomial(64, k), new(big.Int).Lsh(big.NewInt(1), uint(64-k))), new(big.Int).Exp(big.NewInt(3), big.NewInt(64), nil))
			tail.Add(tail, pk)
		}
	}
	f, _ := tail.Float64()
	near(t, "P(|B/64 - 1/3| >= 1/12)", f, 0.1850, 5e-5)
	vr := mul(r(1, 3), r(2, 3), r(1, 64))
	want(t, "Chebyshev", new(big.Rat).Quo(vr, mul(r(1, 12), r(1, 12))), r(1, 2))

	// exr:dimr-minhash-rho: s1 = 0.8, s2 = 0.4, n = 10^6
	rho := math.Log(1/0.8) / math.Log(1/0.4)
	rel(t, "rho", rho, 0.243529)
	kf := math.Log(1e6) / math.Log(1/0.4)
	rel(t, "log_{5/2} 10^6", kf, 15.0776)
	lf := math.Pow(1e6, rho) / 0.8
	rel(t, "n^rho/s1", lf, 36.1481)
	wantInt(t, "k", int(math.Ceil(kf)), 16)
	wantInt(t, "L", int(math.Ceil(lf)), 37)

	// exr:dimr-compute: the smallest and the largest change of squared distances for k = 332, 1595, 5921
	sets := points()
	for _, c := range []struct {
		k      int
		lo, hi float64
		eps    float64
	}{{332, -0.3326, 0.3874, 0.5}, {1595, -0.1577, 0.1789, 0.2}, {5921, -0.0773, 0.0852, 0.1}} {
		lo, hi := 0.0, 0.0
		for _, x := range AllChanges(sets, gaussian(sets, c.k)) {
			lo, hi = math.Min(lo, x), math.Max(hi, x)
		}
		near(t, "smallest", lo, c.lo, 5e-5)
		near(t, "largest", hi, c.hi, 5e-5)
		if math.Max(-lo, hi) >= c.eps {
			t.Errorf("k = %d: change %g, %g not below %g", c.k, lo, hi, c.eps)
		}
	}

	// exr:dimr-fourth-moment: E Q^4 = 3 - 2 sum x_j^4 for x = (1, 1, 1, 1)/2, over the 16 sign patterns
	s4 := new(big.Rat)
	for m := 0; m < 16; m++ {
		q := new(big.Rat)
		for i := 0; i < 4; i++ {
			if m>>i&1 == 1 {
				q.Add(q, r(1, 2))
			} else {
				q.Sub(q, r(1, 2))
			}
		}
		s4.Add(s4, mul(q, q, q, q))
	}
	want(t, "E Q^4", s4.Quo(s4, r(16, 1)), r(5, 2))

	// exr:dimr-tables: p1^{-k}(1 + n p2^k) >= n^rho for every k, at p1 = 7/8, p2 = 3/4, n = 1000
	rho16 := math.Log(8.0/7) / math.Log(4.0/3)
	for k := 0; k <= 200; k++ {
		if c := math.Pow(8.0/7, float64(k)) * (1 + 1000*math.Pow(0.75, float64(k))); c < math.Pow(1000, rho16) {
			t.Errorf("k = %d: %g below n^rho", k, c)
		}
	}

	// exr:dimr-simplex-lower: eps = 1/10, delta = 2/9, n = 10^6
	delta := new(big.Rat).Quo(r(2, 10), r(9, 10))
	want(t, "delta", delta, r(2, 9))
	n := r(1000000, 1)
	bound := new(big.Rat).Quo(n, add(r(1, 1), mul(r(999999, 1), delta, delta)))
	bf, _ := bound.Float64()
	near(t, "rank bound", bf, 20.2496, 5e-5)
	want(t, "delta^4", mul(delta, delta, delta, delta), r(16, 6561))
	if mul(delta, delta, delta, delta).Cmp(r(1, 1000)) <= 0 {
		t.Error("delta^4 <= 1/1000")
	}
	want(t, "delta^5", mul(delta, delta, delta, delta, delta), r(32, 59049))
	if mul(delta, delta, delta, delta, delta).Cmp(r(1, 1000)) > 0 {
		t.Error("delta^5 > 1/1000")
	}
	near(t, "t", math.Log(1e6)/(2*math.Log(4.5)), 4.5927, 5e-5)
	wantInt(t, "C(37, 5)", int(binom(37, 5)), 435897)
	wantInt(t, "C(38, 5)", int(binom(38, 5)), 501942)
	near(t, "81/(4e)", 81/(4*math.E), 7.4496, 5e-5)
	near(t, "25/(4e)", 25/(4*math.E), 2.2992, 5e-5)

	// exr:dimr-sparse: d = 10^4, k = 100, m = 100
	want(t, "(m - 1)/(d - 1)", r(99, 9999), r(1, 101))

	// exr:dimr-achlioptas-lower: gap (1 - 2s)^3 = G(s) at 20 points, G(s)/s^3 >= 1/6 on (0, 1/4), and the step fails
	// without the cubic term
	for i := int64(1); i <= 20; i++ {
		s := r(i, 97)
		den := add(r(1, 1), mul(r(-2, 1), s))
		want(t, "gap (1 - 2s)^3", mul(achGap(s, 1), den, den, den), achG(s))
	}
	if add(r(3, 8), r(235, 384), r(63, 512)).Cmp(r(21, 8)) >= 0 {
		t.Error("3/8 + 235/384 + 63/512 >= 21/8")
	}
	for i := int64(1); i < 1000; i++ {
		s := r(i, 4000)
		if new(big.Rat).Quo(achG(s), mul(s, s, s)).Cmp(r(1, 6)) < 0 {
			t.Errorf("G(s)/s^3 < 1/6 at s = %v", s)
		}
	}
	if achGap(r(1, 1000), 0).Sign() >= 0 {
		t.Error("the step holds without the cubic term at s = 1/1000")
	}
}

// Numbers of the text: the proof of thm:dimr-lsh, the amplification, the answer to chk:dimr-known and the
// intervals of two runs.
func TestTextNumbers(t *testing.T) {
	fail := math.Exp(-1) + 0.25
	near(t, "1/e + 1/4", fail, 0.6179, 5e-5)
	if fail >= 0.62 {
		t.Error("1/e + 1/4 >= 0.62")
	}
	if math.Pow(0.62, 10) >= 0.01 {
		t.Error("0.62^10 >= 0.01")
	}
	near(t, "0.62^10", math.Pow(0.62, 10), 0.0084, 5e-5)
	near(t, "10^1.5", math.Pow(10, 1.5), 31.6, 5e-2)
	// 95% intervals of the runs of Sections 7.6 and 7.7: 1.96 sqrt(p(1 - p)/runs)
	near(t, "SimHash half-width", 1.96*math.Sqrt(0.3340*(1-0.3340)/100000), 0.0029, 5e-5)
	pl := 865.0 / 880
	near(t, "LSH share", pl, 0.983, 5e-4)
	near(t, "LSH half-width", 1.96*math.Sqrt(pl*(1-pl)/880), 0.00855, 5e-5)
}
