package logarithms

import (
	"fmt"
	"math"
	"math/big"
	"reflect"
	"strings"
	"testing"
)

// has checks that both ends of an interval begin with the printed digits.
func has(t *testing.T, x Iv, text string) {
	t.Helper()
	den := new(big.Float).SetInt(one)
	for _, e := range []*big.Int{x.Lo, x.Hi} {
		f := new(big.Float).SetPrec(400).SetInt(e)
		if s := f.Quo(f, den).Text('f', 40); !strings.HasPrefix(s, text) {
			t.Errorf("want %s, got %s", text, s)
		}
	}
}

func TestInterval(t *testing.T) {
	has(t, Int(2).Log(), "0.693147180559945309417232121458176568")
	has(t, Int(10).Log(), "2.302585092994045684017991454684364207")
	has(t, Frac(2, 3).Log(), "-0.405465108108164")
	has(t, Int(2).Sqrt(), "1.414213562373095048801688724209698078")
	has(t, Golden().Log(), "0.4812118250596")
	has(t, Dist(Frac(-17, 10)), "0.3")
	if d := Dist(Iv{Frac(-1, 4).Lo, Frac(1, 8).Hi}); d.Lo.Sign() != 0 || !Frac(1, 5).Less(Iv{d.Hi, d.Hi}) {
		t.Error("the distance of an interval around 0")
	}
}

func TestPowers(t *testing.T) {
	for _, c := range []struct {
		a, b int64
		form string
		prod string
	}{
		{3, 2, "-0.11778", "0.2355"},
		{8, 5, "0.05211", "0.26"},
		{19, 12, "-0.01355", "0.16"},
		{84, 53, "-0.002088", "0.110"},
		{485, 306, "0.001022", "0.312"},
		{1054, 665, "-0.00004365", "0.0290"},
	} {
		f := Form(c.a, c.b)
		has(t, f, c.form)
		if s := fmt.Sprintf("%.9f", math.Abs(f.Float())*float64(c.b)); !strings.HasPrefix(s, c.prod) {
			t.Errorf("b|form| for %d: %s", c.b, s)
		}
	}
	for _, c := range []struct {
		a, b int64
		text string
	}{{19, 12, "0.98654"}, {84, 53, "0.99791"}, {1054, 665, "0.999956"}} {
		x := new(big.Rat).SetFrac(new(big.Int).Lsh(big.NewInt(1), uint(c.a)),
			new(big.Int).Exp(big.NewInt(3), big.NewInt(c.b), nil))
		if !strings.HasPrefix(x.FloatString(12), c.text) {
			t.Errorf("quotient %s", x.FloatString(12))
		}
	}
	// Three logarithms and the number 1.
	cbrt := math.Cbrt(5)
	if s := fmt.Sprintf("%.9f", math.Sqrt2*math.Ln2+math.Sqrt(3)*math.Log(3)+cbrt*math.Log(5)); !strings.HasPrefix(s, "5.63521") {
		t.Error(s)
	}
	if s := fmt.Sprintf("%.6f", math.Ln2/3+math.Pi*math.Sqrt(3)/9); s != "0.835649" {
		t.Error(s)
	}
}

// TestSmallValues checks that in the range b <= 1000 the line b^-2 is below the
// best form for b >= 3 and above it for b = 2.
func TestSmallValues(t *testing.T) {
	r := math.Log(3) / math.Ln2
	for b := 1; b <= 1000; b++ {
		x := r * float64(b)
		v := math.Abs(x-math.Round(x)) * math.Ln2
		if (v > 1/float64(b*b)) != (b >= 3) {
			t.Errorf("b = %d: %g", b, v)
		}
	}
}

func TestHeights(t *testing.T) {
	inf, fin := Places(2, 3)
	if inf != 0 || len(fin) != 1 || math.Abs(fin[3]-math.Log(3)) > 1e-15 {
		t.Error("2/3")
	}
	inf, fin = Places(3, 2)
	if math.Abs(inf-math.Log(1.5)) > 1e-15 || math.Abs(inf+fin[2]-math.Log(3)) > 1e-15 {
		t.Error("3/2")
	}
	inf, fin = Places(3, 5)
	if inf != 0 || math.Abs(fin[5]-math.Log(5)) > 1e-15 {
		t.Error("3/5")
	}
	for _, c := range []struct {
		p    []int64
		text string
	}{
		{[]int64{1, 1, 0, -1, -1, -1, -1, -1, 0, 1, 1}, "1.17628"},
		{[]int64{-1, -1, 0, 1}, "1.3247"},
		{[]int64{-1, -1, 1}, "1.618"},
		{[]int64{1, -4, 1}, "3.732"},
		{[]int64{-2, 0, 1}, "2.0"},
		{[]int64{1, -3, 2}, "2.0"},
		{[]int64{2, -6, 3}, "4.73205"},
		{[]int64{7, -16, 8}, "10.82842"},
	} {
		lo, hi, err := Mahler(c.p)
		if err != nil || hi-lo > 1e-9 || math.Abs(hi+lo-2*parse(c.text)) > 2.1*math.Pow(10, -float64(len(c.text)-strings.Index(c.text, ".")-1)) {
			t.Errorf("%v: %v %v %v", c.p, lo, hi, err)
		}
	}
	lo, _, _ := Mahler([]int64{-1, -1, 1})
	if s := fmt.Sprintf("%.9f", math.Log(lo)/2); !strings.HasPrefix(s, "0.24060") {
		t.Error(s)
	}
	// Lehmer's polynomial: one root outside, one inside, eight on the circle.
	z, r, _ := Roots([]int64{1, 1, 0, -1, -1, -1, -1, -1, 0, 1, 1})
	out, in := 0, 0
	for i := range z {
		a := math.Hypot(real(z[i]), imag(z[i]))
		if a-r[i] > 1 {
			out++
		} else if a+r[i] < 1 {
			in++
		}
	}
	if out != 1 || in != 1 {
		t.Errorf("roots outside %d, inside %d", out, in)
	}
}

func parse(s string) float64 {
	r, _ := new(big.Rat).SetString(s)
	f, _ := r.Float64()
	return f
}

func TestNorthcott(t *testing.T) {
	if r, q := SmallHeight(0.7); r != 7 || q != 350 {
		t.Errorf("height 0.7: %d + %d", r, q)
	}
	n := 0
	for q := int64(1); q <= 10; q++ {
		for p := int64(-10); p <= 10; p++ {
			if gcd(max(p, -p), q) == 1 {
				n++
			}
		}
	}
	if n != 127 {
		t.Errorf("degree 1, height log 10: %d", n)
	}
}

// TestConstants checks the example on the three theorems of Section 6.6.
func TestConstants(t *testing.T) {
	l2, l3 := Int(2).Log(), Int(3).Log()
	// 18 * 3! * 2^3 * 32^4 * log 4 * h'(2) h'(3), with h'(2) = 1.
	bw := Int(18 * 6 * 8 * 32 * 32 * 32 * 32).Mul(l2.Add(l2)).Mul(l3)
	has(t, bw, "1379")
	has(t, Matveev(1, l2, l3), "5861")
	has(t, Frac(2434, 100).Mul(l3), "26.74")
	has(t, TwoLogs(1054, 665), "11792.")
	if f := Form(1054, 665); math.Abs(math.Log(-f.Float())+10.04) > 0.005 {
		t.Error("log of the form")
	}
	// The bound (1/2) 3^(-b) is worse than the bound for two logarithms from b = 10734 on.
	for _, b := range []int64{10733, 10734} {
		a := int64(math.Round(float64(b) * math.Log(3) / math.Ln2))
		if two := TwoLogs(a, b).Less(l2.Add(l3.Times(big.NewInt(b)))); two != (b == 10734) {
			t.Errorf("b = %d", b)
		}
	}
}

func words(x []*big.Int) string { return strings.Trim(fmt.Sprint(x), "[]") }

func TestRepdigits(t *testing.T) {
	r := Repdigits()
	has(t, r.Constant, "12396")
	if len(new(big.Int).Rsh(r.Constant.Hi, Prec).String()) != 14 {
		t.Error("size of the constant")
	}
	if r.Q.String() != "9146274886090674" || r.Second != 82 {
		t.Errorf("q = %s, n <= %d", r.Q, r.Second)
	}
	for c := 1; c <= 9; c++ {
		if !Frac(12, 100).Less(r.Eps[c]) || !r.Eps[c].Less(Frac(485, 1000)) {
			t.Errorf("eps for %d: %f", c, r.Eps[c].Float())
		}
		t.Logf("c = %d, eps = %.4f", c, r.Eps[c].Float())
	}
	has(t, r.Eps[7], "0.120")
	if words(r.Found) != "55" {
		t.Error(r.Found)
	}
	tau := Golden().Log().Div(Int(10).Log())
	has(t, tau, "0.208987")
	if s := words(Quotients(tau)[:14]); s != "0 4 1 3 1 1 1 6 4 2 1 10 1 4" {
		t.Error(s)
	}
}

func TestTwoDigits(t *testing.T) {
	r := TwoDigits()
	has(t, r.Constant, "23164")
	t.Log(r.Constant.Float(), r.First, r.Second)
	if words(r.Found) != "13 21 34 89" {
		t.Error(r.Found)
	}
	if r.Second != 99 {
		t.Errorf("n <= %d", r.Second)
	}
}

func TestDavenport(t *testing.T) {
	for _, s := range []int64{1, -1} {
		r := Davenport(s)
		has(t, r.Constant, "3996")
		t.Logf("%.5g %s %.5f %.5f %v", r.Constant.Float(), r.Q, r.Eps[0].Float(), r.Eps[1].Float(), r.Bounds)
		want := map[int64][2]int64{1: {14, 1}, -1: {15, 2}}[s]
		if r.Bounds != want || r.Q[0].String() != "94729525691142289" {
			t.Error("the bounds")
		}
	}
	if x := CommonX(15); !reflect.DeepEqual(x, []int64{1, 11}) {
		t.Error(x)
	}
}

// TestLemma checks the lemma for small numbers by direct search.
func TestLemma(t *testing.T) {
	tau, a, b := Golden().Log().Div(Int(10).Log()), Int(2), Golden().Log()
	nu := Int(9).Div(Int(4).Mul(Int(5).Sqrt())).Log().Div(Int(10).Log())
	m := big.NewInt(100)
	q := Denominator(tau, big.NewInt(600))
	n0, eps, ok := Reduce(tau, nu, m, q, a, b)
	t.Log(q, n0, eps.Float(), ok)
	for n := n0 + 1; n <= 100; n++ {
		d := Dist(tau.Times(big.NewInt(n)).Add(nu))
		if !(d.Float() > 2*math.Exp(-float64(n)*b.Float())) {
			t.Errorf("n = %d", n)
		}
	}
	if _, _, ok := Reduce(tau, tau.Times(big.NewInt(3)).Add(Int(1)), m, q, a, b); ok {
		t.Error("the shift 1 + 3 tau must fail")
	}
}

func TestNearPowers(t *testing.T) {
	p := NearPowers(13)
	last := Pair{}
	for _, x := range p {
		if x.A > last.A {
			last = x
		}
	}
	if len(p) != 36 || last != (Pair{8, 5}) {
		t.Errorf("%d solutions, the largest %v", len(p), last)
	}
	x := Int(3).Log().Div(Int(2).Log())
	if q := Denominator(x, big.NewInt(665)); q.String() != "15601" {
		t.Error(q)
	}
	if s := words(Quotients(x)[:13]); s != "1 1 1 2 2 3 1 5 2 23 2 2 1" {
		t.Error(s)
	}
}
