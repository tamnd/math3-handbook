package progressions

import (
	"flag"
	"math"
	"math/cmplx"
	"testing"

	"github.com/tamnd/math3-handbook/examples/T3/arith"
	"github.com/tamnd/math3-handbook/examples/T3/characters"
	"github.com/tamnd/math3-handbook/examples/T3/pnt"
)

// The solution of exr:anpr-races runs the test TestRaces with -args -upto 100000000.
var upto = flag.Int("upto", 1000000, "the end of the races of TestRaces")

const million = 1000000

func near(t *testing.T, name string, got, want, eps float64) {
	t.Helper()
	if math.Abs(got-want) > eps || math.IsNaN(got) {
		t.Errorf("%s = %.12g, want %.12g", name, got, want)
	}
}

// The table of Section 5.1: the primes by their last digit.
func TestLastDigits(t *testing.T) {
	for x, want := range map[int][4]int{100: {5, 7, 6, 5}, 1000: {40, 42, 46, 38}, 10000: {306, 310, 308, 303},
		100000: {2387, 2402, 2411, 2390}, million: {19617, 19665, 19621, 19593}} {
		c := ClassCount(x, 10)
		if got := [4]int{c[1], c[3], c[7], c[9]}; got != want {
			t.Errorf("x = %d: %v, want %v", x, got, want)
		}
	}
}

// The classes modulo 8 and 4 up to 10^6, and the sums over all classes against π(x).
func TestClassCount(t *testing.T) {
	c := ClassCount(million, 8)
	if got, want := [4]int{c[1], c[3], c[5], c[7]}, [4]int{19552, 19653, 19623, 19669}; got != want {
		t.Errorf("modulo 8: %v, want %v", got, want)
	}
	c = ClassCount(400, 8) // the figure on the first page
	if got, want := [4]int{c[1], c[3], c[5], c[7]}, [4]int{15, 20, 22, 20}; got != want {
		t.Errorf("modulo 8 up to 400: %v, want %v", got, want)
	}
	pi, _ := pnt.PrimeCount(100000)
	for _, q := range []int{1, 4, 7, 30, 97} {
		sum, c := 0, ClassCount(100000, q)
		for _, a := range Units(q) {
			sum += c[a%q]
		}
		if want := pi - len(characters.PrimeFactors(q)); sum != want {
			t.Errorf("the classes modulo %d have %d primes, want %d", q, sum, want)
		}
	}
	c = ClassCount(million, 12) // exr:anpr-three-square
	if got, want := [4]int{c[1], c[5], c[7], c[11]}, [4]int{19564, 19611, 19667, 19654}; got != want {
		t.Errorf("modulo 12: %v, want %v", got, want)
	}
	near(t, "li(10^6)/4", pnt.Li(million)/4, 19656.6, 0.05)
}

// The race modulo 4 of Section 5.7. The prime 2 is in no class of the race.
func TestRaceFour(t *testing.T) {
	r := RunRace(million, 4, []int{1, 3})
	want := []Lead{{3, 3}, {26861, 1}, {26879, 3}, {616841, 1}, {617039, 3}}
	for i, w := range want {
		if r.Changes[i] != w {
			t.Errorf("change %d is %v, want %v", i, r.Changes[i], w)
		}
	}
	if r.Primes[1] != 239 || r.Ties != 111 || r.Primes[3] != 78147 || len(r.Changes) != 49 {
		t.Errorf("leads %v, ties %d, changes %d", r.Primes, r.Ties, len(r.Changes))
	}
	if r.Count[1] != 39175 || r.Count[3] != 39322 {
		t.Errorf("counts %v", r.Count)
	}
}

// The first lead of the class 1 modulo 4, and the greatest least primes of the classes: Section 5.7.
func TestFirstPrimes(t *testing.T) {
	if c := ClassCount(26861, 4); c[1] != 1473 || c[3] != 1472 {
		t.Errorf("counts at the first lead: %v", c)
	}
	for q, want := range map[int]int{10: 19, 100: 487, 1000: 13921, 10000: 477461} {
		if got := LastFirstPrime(q, 500000); got != want {
			t.Errorf("P(%d) = %d, want %d", q, got, want)
		}
	}
	if c := ClassCount(101111, 10000); c[1111] != 1 { // exr:anpr-last-digits
		t.Errorf("%d primes up to 101111 end with 1111", c[1111])
	}
}

// The table of Section 5.7: the difference, and the difference with the prime powers counted by 1/k.
func TestBias(t *testing.T) {
	for _, w := range []struct {
		x, diff          int
		scale, corrected float64
	}{{1000, 7, 4.6, 1.9}, {10000, 10, 10.9, -2.6}, {100000, 25, 27.5, -8.4}, {million, 147, 72.4, 61.3}} {
		c, p := ClassCount(w.x, 4), PowerCount(w.x, 4)
		if c[3]-c[1] != w.diff {
			t.Errorf("x = %d: difference %d, want %d", w.x, c[3]-c[1], w.diff)
		}
		x := float64(w.x)
		near(t, "scale", math.Sqrt(x)/math.Log(x), w.scale, 0.05)
		near(t, "corrected", float64(w.diff)+p[3]-p[1], w.corrected, 0.05)
	}
	p := PowerCount(million, 4)
	near(t, "powers in class 1", p[1], 91.1, 0.05)
	near(t, "powers in class 3", p[3], 5.4, 0.05)
}

// The races of exr:anpr-races.
func TestRaces(t *testing.T) {
	for _, q := range []int{3, 4, 5, 8} {
		r := RunRace(*upto, q, Units(q))
		t.Logf("q = %d: counts %v, primes in the lead %v, ties %d, changes %d", q, r.Count, r.Primes, r.Ties, len(r.Changes))
		for i, c := range r.Changes {
			if q == 4 && c.Class == 1 && c.X > million {
				t.Logf("the class 1 leads from %d, and the class 3 again from %d", c.X, r.Changes[i+1].X)
			}
		}
		if q == 3 && len(r.Changes) != 1 || q == 8 && r.Primes[1] != 0 {
			t.Errorf("q = %d: %v", q, r.Primes)
		}
	}
	if *upto == million {
		r := RunRace(million, 5, Units(5))
		if r.Primes[2] != 34038 || r.Primes[3] != 42185 || len(r.Changes) != 440 {
			t.Errorf("modulo 5: %v, %d changes", r.Primes, len(r.Changes))
		}
	}
}

// The sums of log p/p and of 1/p in the classes modulo 4: Section 5.5.
func TestSums(t *testing.T) {
	for x, want := range map[int][2]float64{100: {-1.0138, -0.5685}, 1000: {-1.0860, -0.5589}, 10000: {-1.0991, -0.5670},
		100000: {-1.1083, -0.5669}, million: {-1.1120, -0.5665}} {
		s, h := LogSums(x, 4), math.Log(float64(x))/2
		near(t, "class 1", s[1]-h, want[0], 5e-5)
		near(t, "class 3", s[3]-h, want[1], 5e-5)
	}
	for _, q := range []int{3, 4, 5, 8, 12} {
		b, s, sum := MertensConstants(q), InverseSums(100000, q), 0.0
		main := math.Log(math.Log(100000)) / float64(characters.Phi(q))
		for _, a := range Units(q) {
			near(t, "B(q, a)", b[a], s[a]-main, 5e-4)
			sum += b[a]
		}
		for _, p := range characters.PrimeFactors(q) {
			sum += 1 / float64(p)
		}
		near(t, "the sum of B(q, a)", sum, arith.MertensConstant(100, 20, 100000), 1e-9)
	}
}

// The constants B(q, a) of Section 5.9.
func TestConstants(t *testing.T) {
	for q, want := range map[int][]float64{3: {1, -0.35689048, 2, 0.28505436}, 4: {1, -0.28674206, 3, 0.04823927},
		5: {1, -0.20883445, 2, 0.39609648, 3, 0.13865040, 4, -0.26441522},
		8: {1, -0.28641774, 3, 0.16232335, 5, -0.00032432, 7, -0.11408408}} {
		b := MertensConstants(q)
		for i := 0; i < len(want); i += 2 {
			near(t, "B(q, a)", b[int(want[i])], want[i+1], 5e-9)
		}
	}
}

// The four characters modulo 5 near s = 1: the tables of Sections 5.2 and 5.3.
func TestLogL(t *testing.T) {
	primes := arith.Primes(100000)
	chars := characters.All(5) // χ_0, χ with χ(2) = i, χ_5, and the conjugate of the second
	if chars[1].At(2) != 1i || !chars[2].Real() {
		t.Fatal("the order of the characters modulo 5")
	}
	for _, w := range []struct{ s, log0, sum0, log1, sum1, log2, sum2, product float64 }{
		{1.1, 2.173, 1.939, -0.103, 0.044, -0.765, -0.901, 3.32},
		{1.01, 4.392, 4.106, -0.117, 0.054, -0.835, -0.996, 27.77},
		{1.001, 6.686, 6.394, -0.118, 0.055, -0.842, -1.007, 272.44},
	} {
		product := complex(1, 0)
		for i, want := range [][2]float64{{w.log0, w.sum0}, {w.log1, w.sum1}, {w.log2, w.sum2}} {
			value := characters.L(complex(w.s, 0), chars[i])
			if i == 0 {
				z, _ := pnt.Zeta(w.s)
				value = complex(z*(1-math.Pow(5, -w.s)), 0)
			}
			product *= value
			log, rest := cmplx.Log(value), HigherPowers(w.s, chars[i], primes)
			near(t, "log L", real(log), want[0], 6e-4)
			near(t, "sum over p", real(log-rest), want[1], 6e-4)
			if cmplx.Abs(rest) > 0.5 {
				t.Errorf("the higher powers give %v", rest)
			}
		}
		product *= cmplx.Conj(characters.L(complex(w.s, 0), chars[1]))
		near(t, "product", real(product), w.product, 5e-2)
	}
	// the direct sum over the primes, as a check of the choice of the logarithm
	var direct complex128
	EachPrime(million, func(p int) { direct += chars[1].At(p) / complex(math.Pow(float64(p), 1.1), 0) })
	near(t, "direct", cmplx.Abs(direct+HigherPowers(1.1, chars[1], primes)-cmplx.Log(characters.L(1.1, chars[1]))), 0, 1e-3)
}

// The values L(1, χ) modulo 5 and the sums over χ(p)/p.
func TestValues(t *testing.T) {
	v := Values(5)
	near(t, "Re L(1, χ)", real(v[0]), 0.864806, 1e-6)
	near(t, "Im L(1, χ)", imag(v[0]), 0.204153, 1e-6)
	near(t, "L(1, χ_5)", real(v[1]), 0.430409, 1e-6)
	near(t, "limit of (s-1)P(s)", 0.8*(real(v[0])*real(v[0])+imag(v[0])*imag(v[0]))*real(v[1]), 0.2719, 5e-5)
	seven := map[[2]int]bool{}
	for _, z := range Values(7) {
		seven[[2]int{int(math.Round(real(z) * 1e4)), int(math.Round(math.Abs(imag(z)) * 1e4))}] = true
	}
	if !seven[[2]int{8042, 3987}] || !seven[[2]int{5377, 1053}] || !seven[[2]int{11874, 0}] {
		t.Errorf("L(1, χ) modulo 7: %v", seven)
	}
	b := MertensConstants(4)
	near(t, "sum of χ(p)/p", real(PrimeSum(characters.Quadratic(-4), 100, 20)), b[1]-b[3], 1e-12)
	near(t, "sum of χ(p)/p", b[1]-b[3], -0.334981, 1e-6)
	least, at := 9.0, 0
	for D := -3000; D <= 3000; D++ {
		if D != 1 && characters.Fundamental(D) {
			if v := RealValue(D); v < least {
				least, at = v, D
			}
			if RealValue(D) < LowerBound(max(D, -D)) {
				t.Errorf("L(1, χ_D) is below the bound at D = %d", D)
			}
		}
	}
	if near(t, "least value", least, 0.246069, 1e-6); at != -163 {
		t.Errorf("the least value is at %d", at)
	}
	for _, D := range []int{-3, -4, 5, 8, -163} {
		near(t, "L(1, χ_D)", RealValue(D), real(characters.L(1, characters.Quadratic(D))), 1e-12)
	}
	near(t, "bound at 163", LowerBound(163), 0.000130, 5e-7)
}

// The numbers r(n) and the sum with e^{-n/x}: Section 5.4.
func TestSmoothSum(t *testing.T) {
	for i, D := range []int{-4, -163} {
		c := characters.Quadratic(D)
		L := RealValue(D)
		for _, w := range [][3]float64{{10, 7.604, 2.398}, {100, 78.290, 24.107}, {1000, 785.148, 245.568}} {
			s := SmoothSum(w[0], c)
			near(t, "smooth sum", s, w[1+i], 6e-4)
			q := float64(c.Modulus)
			if math.Abs(s-w[0]*L) > math.Sqrt(q)*math.Log(q) || s < math.Sqrt(w[0])/(2*math.E) {
				t.Errorf("D = %d, x = %v: %v", D, w[0], s)
			}
		}
		near(t, "difference", SmoothSum(1000, c)-1000*L, []float64{-0.25, -0.5}[i], 1e-3)
	}
	for _, q := range []int{4, 12, 15, 24, 163} { // also characters that are not primitive
		for _, c := range characters.All(q)[1:] {
			if !c.Real() {
				continue
			}
			r := Convolution(2000, c)
			for n := 1; n <= 2000; n++ {
				if m := int(math.Round(math.Sqrt(float64(n)))); r[n] < 0 || m*m == n && r[n] < 1 {
					t.Errorf("q = %d: r(%d) = %d", q, n, r[n])
				}
			}
		}
	}
	r := Convolution(60, characters.Quadratic(-4))
	for n, want := range map[int]int{3: 0, 5: 2, 9: 1, 25: 3, 45: 2, 50: 3} {
		if r[n] != want {
			t.Errorf("r(%d) = %d, want %d", n, r[n], want)
		}
	}
}

// The classes modulo 60 with given symbols for -1, 3 and 5: Section 5.8.
func TestSymbols(t *testing.T) {
	classes := map[[3]int][]int{}
	for _, a := range Units(60) {
		s := [3]int{characters.ChiD(-4, a), characters.ChiD(12, a), characters.ChiD(5, a)}
		classes[s] = append(classes[s], a)
	}
	if len(classes) != 8 {
		t.Errorf("%d sets of symbols", len(classes))
	}
	for s, list := range classes {
		if len(list) != 2 {
			t.Errorf("%v: classes %v", s, list)
		}
	}
	if c := classes[[3]int{-1, -1, -1}]; c[0] != 7 || c[1] != 43 {
		t.Errorf("the classes with three symbols -1 are %v", c)
	}
	EachPrime(10000, func(p int) {
		if p > 5 {
			for i, n := range []int{-1, 3, 5} {
				if want := characters.Jacobi(n+p, p); characters.ChiD([]int{-4, 12, 5}[i], p) != want {
					t.Errorf("the symbol of %d at %d", n, p)
				}
			}
		}
	})
	// the primes for which 10 is a square
	yes, all := 0, 0
	EachPrime(million, func(p int) {
		if p != 2 && p != 5 {
			all++
			if characters.Jacobi(10, p) == 1 {
				yes++
			}
		}
	})
	if yes != 39223 || all != 78496 {
		t.Errorf("10 is a square for %d of %d primes", yes, all)
	}
}
