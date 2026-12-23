package exponential

import (
	"math"
	"math/cmplx"
	"testing"

	"github.com/tamnd/math3-handbook/examples/T3/characters"
	"github.com/tamnd/math3-handbook/examples/T3/zeta"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.10g, want %.10g", name, got, want)
	}
}

// The table of Section 9.1, and the sums of n^2/3.
func TestThreePhases(t *testing.T) {
	g := Golden()
	for _, c := range []struct {
		N                      int
		linear, square, primes float64
	}{
		{1000, 0.1143, 32.8334, 64.3946},
		{10000, 0.9400, 45.9662, 167.2491},
		{100000, 1.0192, 62.1913, 882.3605},
	} {
		near(t, "linear", cmplx.Abs(Linear(c.N, g)), c.linear, 1e-4)
		near(t, "square", cmplx.Abs(Quadratic(c.N, g)), c.square, 1e-4)
		near(t, "primes", cmplx.Abs(PrimeSum(c.N, g)), c.primes, 1e-3)
	}
	near(t, "thirds", cmplx.Abs(Quadratic(10000, Ratio(1, 3)))/1e4, 0.5774, 1e-4)
	if Powers(500, 2, g) != Quadratic(500, g) {
		t.Error("Powers and Quadratic differ")
	}
}

// The table of Section 9.7: the sum over the primes up to 10^6.
func TestPrimeSum(t *testing.T) {
	for _, c := range []struct {
		a    Angle
		want float64
	}{
		{Golden(), 0.0028}, {Root(2), 0.0008}, {Ratio(1, 3), 0.4992},
		{Ratio(1, 4), 0.0018}, {Ratio(1, 5), 0.2501}, {Ratio(1, 7), 0.1666},
	} {
		near(t, "prime sum", cmplx.Abs(PrimeSum(1000000, c.a))/1e6, c.want, 1e-4)
	}
}

func TestConvergents(t *testing.T) {
	ps, qs := Convergents(Root(2), 1000)
	want := []uint64{1, 2, 5, 12, 29, 70, 169, 408, 985}
	if len(qs) != len(want) {
		t.Fatalf("denominators %v", qs)
	}
	for i, q := range want {
		if qs[i] != q {
			t.Errorf("q_%d = %d, want %d", i, qs[i], q)
		}
		if d := math.Abs(Root(2).Turns() - float64(ps[i])/float64(q)); i > 1 && d > 1/float64(q*q) {
			t.Errorf("convergent %d is too far", i)
		}
	}
	if ps, qs := Convergents(Ratio(1, 4), 1000); len(qs) != 2 || ps[1] != 1 || qs[1] != 4 {
		t.Errorf("convergents of 1/4: %v %v", ps, qs)
	}
}

// Both parts of the lemma on sums of minima.
func TestMinima(t *testing.T) {
	a := Golden()
	for _, q := range []int{1, 2, 5, 13, 89, 610} {
		for _, M := range []int{1, 10, 500, 3000} {
			for _, X := range []float64{1, 40, 1000} {
				l := math.Log(8 * float64(q))
				if s := MinimaSum(M, X, a, Ratio(3, 7)); s > (float64(M)/float64(q)+1)*(3*X+float64(q)*l) {
					t.Errorf("q=%d M=%d X=%g: %g", q, M, X, s)
				}
			}
			s, N := 0.0, 5000.0
			for m := 1; m <= M; m++ {
				s += math.Min(N/float64(m), 1/(2*(Angle(m)*a).Norm()))
			}
			if b := 6 * (N/float64(q) + float64(M+q)) * math.Log(8*float64(q*M)); s > b {
				t.Errorf("q=%d M=%d: %g > %g", q, M, s, b)
			}
		}
	}
}

// The derivative tests on blocks of n^(-it), and the bound for dyadic blocks.
func TestDerivativeTests(t *testing.T) {
	for _, T := range []float64{1e3, 1e5} {
		for N := 2; float64(N) <= T && N < 5000; N *= 2 {
			n := float64(N)
			s := cmplx.Abs(PowerBlock(N, 2*N, T))
			if b := SecondBound(n, T/(8*math.Pi*n*n), 4); s > b {
				t.Errorf("second test, t=%g N=%d: %g > %g", T, N, s, b)
			}
			if b := ThirdBound(n, T/(8*math.Pi*n*n*n), 8); s > b {
				t.Errorf("third test, t=%g N=%d: %g > %g", T, N, s, b)
			}
			if b := 52 * n * math.Pow(n, -math.Pow(2, -math.Log(T)/math.Log(n)-2)); s > b {
				t.Errorf("block, t=%g N=%d: %g > %g", T, N, s, b)
			}
		}
	}
}

func TestZetaHalf(t *testing.T) {
	near(t, "zeta(1/2 + 10^5 i)", cmplx.Abs(zeta.Zeta(complex(0.5, 1e5))), 5.8796, 1e-4)
}

// The table of Section 9.5.
func TestLattice(t *testing.T) {
	for _, c := range []struct {
		x               int
		divisor, circle float64
	}{
		{10000, 20.283, 1.073}, {1000000, 92.112, -43.654},
		{100000000, 360.624, -212.359}, {10000000000, 622.565, -1078.898},
	} {
		near(t, "divisor error", DivisorError(c.x), c.divisor, 1e-3)
		near(t, "circle error", CircleError(c.x), c.circle, 1e-3)
	}
}

// The two polynomials of the sawtooth lemma lie below and above b(x), and
// their coefficients have the bounds of the lemma.
func TestSawtooth(t *testing.T) {
	for _, c := range [][2]int{{1, 1}, {5, 5}, {10, 20}, {7, 100}, {30, 4}} {
		K, D := float64(c[0]), float64(c[1])
		below, above := SawtoothBounds(c[0], c[1])
		for i := range 5000 {
			x := float64(i) / 5000
			if b := Sawtooth(x); TrigValue(below, x) > b || TrigValue(above, x) < b {
				t.Errorf("K=%g D=%g x=%g", K, D, x)
			}
		}
		near(t, "constant", real(above[0]), 1/(2*K)+K/(math.Pi*math.Pi*D), 1e-12)
		for k := 1; k < len(above); k++ {
			x := float64(k)
			m := math.Min(1/(2*math.Pi*x), K/(2*math.Pi*math.Pi*x*x)) + 1e-12
			if cmplx.Abs(below[k]) > m || cmplx.Abs(above[k]) > m {
				t.Errorf("K=%g D=%g: coefficient %d is too large", K, D, k)
			}
		}
	}
}

// The sums of the examples in Sections 9.2 and 9.4.
func TestExamples(t *testing.T) {
	near(t, "t = 1000", cmplx.Abs(PowerBlock(999, 2000, 1000)), 3.0106, 1e-3)
	near(t, "t = 10^6", cmplx.Abs(PowerBlock(10000, 20000, 1e6)), 54.0464, 1e-3)
	near(t, "second test", SecondBound(1e4, 1e6/(8*math.Pi*1e8), 4), 2694, 1)
	// The bound for the squares with an explicit constant.
	for _, q := range []float64{1, 2, 5, 34, 610} {
		n := 1000.0
		if s := cmplx.Abs(Quadratic(1000, Golden())); s*s > 12*(n*n/q+n+q)*math.Log(8*q) {
			t.Errorf("q=%g: %g", q, s)
		}
	}
}

// The parts of both identities add up, for three choices of the lengths.
func TestVaughan(t *testing.T) {
	const N = 10000
	lambda, mu := tables(N)
	for _, c := range [][2]int{{1, 1}, {21, 21}, {40, 7}} {
		U, V := c[0], c[1]
		parts := VaughanSplit(N, U, V)
		small, one, two := MobiusSplit(N, U, V)
		for n := 1; n <= N; n++ {
			if s := parts[0][n] + parts[1][n] + parts[2][n] + parts[3][n]; math.Abs(s-lambda[n]) > 1e-9 {
				t.Fatalf("U=%d V=%d: Lambda(%d) = %g, sum %g", U, V, n, lambda[n], s)
			}
			if small[n]+one[n]+two[n] != mu[n] {
				t.Fatalf("U=%d V=%d: mu(%d)", U, V, n)
			}
		}
	}
	p := VaughanSplit(100, 3, 4)
	near(t, "type I at 12", p[1][12], -math.Ln2, 1e-9)
	near(t, "second type I at 12", p[2][12], math.Ln2, 1e-9)
	near(t, "type II at 25", p[3][25], -math.Log(5), 1e-9)
	near(t, "type I at 30", p[1][30], -math.Log(5), 1e-9)
}

// The table of Section 9.9.
func TestSplitSums(t *testing.T) {
	for _, c := range []struct {
		U, V int
		want [4]float64
	}{
		{30, 30, [4]float64{3.6, 89.3, 552.8, 3302.3}},
		{100, 100, [4]float64{13.2, 554.2, 1991.5, 1120.9}},
		{251, 251, [4]float64{36.8, 771.9, 1447.7, 1616.5}},
		{1000, 1000, [4]float64{63.3, 3778.9, 4120.4, 0}},
	} {
		s := SplitSums(1000000, c.U, c.V, Golden())
		for i, w := range c.want {
			near(t, "part", cmplx.Abs(s[i]), w, 0.06)
		}
		near(t, "total", cmplx.Abs(s[0]+s[1]+s[2]+s[3]), 2855.5, 0.06)
	}
}

func TestKloosterman(t *testing.T) {
	near(t, "S(1,1;7)", Kloosterman(1, 1, 7), 2.0489, 1e-4)
	for p := 3; p <= 500; p++ {
		if len(characters.PrimeFactors(p)) != 1 || characters.Phi(p) != p-1 {
			continue
		}
		fourth := 0.0
		for b := 1; b < p; b++ {
			s := Kloosterman(1, b, p)
			if math.Abs(s) > 2*math.Sqrt(float64(p)) {
				t.Errorf("S(1,%d;%d) = %g", b, p, s)
			}
			fourth += s * s * s * s
		}
		if want := float64(2*p*p*p - 3*p*p - 3*p - 1); math.Abs(fourth-want) > 1e-6*want {
			t.Errorf("fourth moment at %d: %g, want %g", p, fourth, want)
		}
	}
	near(t, "S(1,5;7)", Kloosterman(1, 5, 7), 4.4940, 1e-4)
	near(t, "S(1,1;9)", real(CompleteSum(1, 1, 9)), 2*3*math.Cos(4*math.Pi/9), 1e-9)
}

// The discrepancy of the points p*a for p <= 10^6.
func TestDiscrepancy(t *testing.T) {
	near(t, "golden", Discrepancy(PrimePoints(1000000, Golden())), 0.0040, 1e-4)
	near(t, "root 2", Discrepancy(PrimePoints(1000000, Root(2))), 0.0025, 1e-4)
	near(t, "root 3", Discrepancy(PrimePoints(1000000, Root(3))), 0.0030, 1e-4)
}
