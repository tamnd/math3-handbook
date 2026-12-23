package largesieve

import (
	"math"
	"math/cmplx"
	"math/rand"
	"testing"

	"github.com/tamnd/math3-handbook/examples/T3/arith"
	"github.com/tamnd/math3-handbook/examples/T3/characters"
	"github.com/tamnd/math3-handbook/examples/T3/zeta"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.10g, want %.10g", name, got, want)
	}
}

func signs(n int, seed int64) []float64 {
	g := rand.New(rand.NewSource(seed))
	a := make([]float64, n)
	for i := range a {
		a[i] = float64(2*g.Intn(2) - 1)
	}
	return a
}

// The table of Section 10.1: five sequences with 100 terms at the 32 fractions.
func TestOpening(t *testing.T) {
	b := arith.SieveBlock(1, 100, arith.Primes(20))
	one, squares, primes := make([]float64, 100), make([]float64, 100), make([]float64, 100)
	for i := range one {
		one[i] = 1
		if b.Mu[i] == -1 && b.Omega[i] == 1 {
			primes[i] = 1
		}
	}
	for n := 1; n <= 10; n++ {
		squares[n*n-1] = 1
	}
	points := Farey(10)
	if len(points) != 32 || len(Farey(20)) != 128 {
		t.Error("the number of fractions is wrong")
	}
	near(t, "gap", 1/Gap(points), 90, 1e-9)
	near(t, "all n", Ratio(one, points), 100.40, 0.005)
	near(t, "squares", Ratio(squares, points), 62.00, 0.005)
	near(t, "primes", Ratio(primes, points), 78.32, 0.005)
	near(t, "Lambda", Ratio(b.Lambda, points), 82.68, 0.005)
	near(t, "signs", Ratio(signs(100, 1), points), 33.92, 0.005)
}

// The table of Section 10.9.
func TestBestConstant(t *testing.T) {
	for _, c := range []struct {
		Q, N int
		want float64
	}{
		{2, 4, 4}, {3, 9, 12}, {10, 50, 81.394}, {10, 100, 137.046}, {10, 200, 228.537}, {20, 200, 352.585},
	} {
		points := Farey(c.Q)
		below, above := BestConstant(points, c.N)
		near(t, "power method", below, c.want, 6e-4)
		near(t, "trace", above, c.want, 6e-4)
		if above > float64(c.N)+1/Gap(points)-1+1e-3 {
			t.Errorf("Q = %d, N = %d: %f is above the bound of the theorem", c.Q, c.N, above)
		}
	}
}

// The table of the exercise on random points: 50 draws of R points, sums with 20 terms.
func TestRandomPoints(t *testing.T) {
	for _, c := range []struct {
		R             int
		random, equal float64
	}{{10, 46.25, 20}, {20, 67.29, 20}, {40, 102.51, 40}} {
		g := rand.New(rand.NewSource(7))
		mean := 0.0
		points := make([]float64, c.R)
		for range 50 {
			for i := range points {
				points[i] = g.Float64()
			}
			mean += Power(Kernel(points, 20), 1000) / 50
		}
		near(t, "random", mean, c.random, 0.006)
		for i := range points {
			points[i] = float64(i) / float64(c.R)
		}
		near(t, "equal", Power(Kernel(points, 20), 100), c.equal, 1e-6)
	}
}

// The bound of the sieve is above the true number for 100 random sets of classes.
func TestSieveBound(t *testing.T) {
	g := rand.New(rand.NewSource(3))
	for range 100 {
		N, Q := 50+g.Intn(500), 5+g.Intn(20)
		missing, allowed := map[int]int{}, map[int][]bool{}
		for _, p := range arith.Primes(Q) {
			ok := make([]bool, p)
			ok[g.Intn(p)] = true
			for i := range ok {
				if !ok[i] && g.Intn(3) > 0 {
					ok[i] = true
				}
				if !ok[i] {
					missing[p]++
				}
			}
			allowed[p] = ok
		}
		bound, _ := SieveBound(N, Q, func(p int) int { return missing[p] })
		if n := Survivors(g.Intn(1000), N, allowed); float64(n) > bound+1e-9 {
			t.Errorf("N = %d, Q = %d: %d numbers are left, the bound is %f", N, Q, n, bound)
		}
	}
	// the hand example of Section 10.4 and its figure
	allowed := map[int][]bool{3: {false, true, true}, 5: {false, true, true, true, true}, 7: {false, true, true, true, true, true, true}}
	if n := Survivors(0, 105, allowed); n != 48 {
		t.Errorf("%d numbers up to 105 are prime to 105, want 48", n)
	}
}

// The tables of Section 10.4: primes in short intervals and twin primes.
func TestPrimesAndTwins(t *testing.T) {
	for _, c := range []struct {
		y           int
		bound, main float64
		best, most  int
	}{
		{100, 41.85, 43.43, 6, 15}, {1000, 295.77, 289.53, 15, 92},
		{10000, 2281.48, 2171.47, 35, 753}, {100000, 18474.46, 17371.78, 87, 7252},
	} {
		bound, best := SieveBound(c.y, 200, One)
		near(t, "sieve bound", bound, c.bound, 0.006)
		near(t, "2y/log y", 2*float64(c.y)/math.Log(float64(c.y)), c.main, 0.006)
		if m := MostPrimes(1000000, 1100000, c.y); best != c.best || m != c.most {
			t.Errorf("y = %d: Q = %d, %d primes", c.y, best, m)
		}
	}
	for _, c := range []struct {
		x, count     int
		bound, guess float64
	}{{10000, 205, 790.5, 155.6}, {100000, 1224, 5662.2, 996.1}, {1000000, 8169, 41868.0, 6917.5}} {
		bound, q := SieveBound(c.x, 1500, Twins)
		near(t, "twin bound", bound+float64(len(arith.Primes(q))), c.bound, 0.06)
		l := math.Log(float64(c.x))
		near(t, "twin guess", 2*0.6601618158*float64(c.x)/l/l, c.guess, 0.06)
		if n := TwinCount(c.x); n != c.count {
			t.Errorf("%d twin primes up to %d", n, c.x)
		}
	}
}

// The squares miss half of the classes.
func TestHalf(t *testing.T) {
	for _, c := range []struct {
		N    int
		want float64
	}{{100, 51.1}, {10000, 627.6}, {1000000, 6511.3}} {
		bound, _ := SieveBound(c.N, 1100, Half)
		near(t, "half", bound, c.want, 0.06)
	}
	near(t, "L(Q)/Q", SieveSums(5000, Half)[5000]/5000, 0.307, 5e-4)
	c := 0.5
	for _, p := range arith.Primes(100000)[1:] {
		x := float64(p)
		c *= (1 - 1/x) * (1 + (x-1)/(x*(x+1)))
	}
	near(t, "the constant c", c, 0.3071, 5e-5)
}

// The table of Section 10.7: the least nonresidues of the odd primes below 10^5.
func TestLeastNonresidue(t *testing.T) {
	primes := arith.Primes(100000)[1:]
	number, sum := map[int]int{}, 0
	for _, p := range primes {
		n := LeastNonresidue(p)
		number[n]++
		sum += n
	}
	near(t, "mean", float64(sum)/float64(len(primes)), 3.6004, 5e-5)
	for n, want := range map[int]int{2: 4808, 3: 2408, 5: 1202, 7: 602, 11: 306, 13: 152, 17: 65, 19: 32, 23: 9, 29: 6, 31: 1} {
		if number[n] != want {
			t.Errorf("n_p = %d for %d primes, want %d", n, number[n], want)
		}
	}
	if len(primes) != 9591 || LeastNonresidue(31391) != 31 {
		t.Error("the largest value is wrong")
	}
	series, power := 0.0, 1.0
	for _, p := range arith.Primes(500) {
		power /= 2
		series += float64(p) * power
	}
	near(t, "series", series, 3.6746, 5e-5)
	for _, c := range []struct{ y, want int }{{10, 7575}, {31, 581272}, {100, 8800084}} {
		if n := Smooth(10000000000, arith.Primes(c.y)); n != c.want {
			t.Errorf("%d smooth numbers for y = %d, want %d", n, c.y, c.want)
		}
	}
}

// The integral of |zeta(1/2 + it)|^2 over [0, T], against T log T and against the formula with a second term.
func TestMeanSquare(t *testing.T) {
	start, n := 0.0, 200 // the integral over [0, 1] by Simpson's rule
	for i := 0; i <= n; i++ {
		w := float64(2 + 2*(i%2))
		if i == 0 || i == n {
			w = 1
		}
		a := cmplx.Abs(zeta.Zeta(complex(0.5, float64(i)/float64(n))))
		start += w * a * a / float64(3*n)
	}
	near(t, "integral over [0, 1]", start, 1.2429, 0.0001)
	for _, c := range []struct{ T, want float64 }{{100, 295.6}, {500, 2276.4}, {1000, 5212.5}} {
		near(t, "integral", start+zeta.MeanSquare(0.5, c.T, 0.1)*(c.T-1), c.want, 0.1)
	}
	second := func(T float64) float64 { return T * (math.Log(T/(2*math.Pi)) + 2*0.5772156649 - 1) }
	near(t, "second term, 100", second(100), 292.2, 0.1)
	near(t, "second term, 500", second(500), 2265.6, 0.1)
	near(t, "second term, 1000", second(1000), 5224.3, 0.1)
}

// The sums of Sections 10.5 and 10.8 stay below their bounds.
func TestCharacters(t *testing.T) {
	a := signs(100, 1)
	near(t, "characters", CharacterSums(a, 10)/Energy(a), 20.148, 1e-3)
	all, largest := Bilinear(a[:30], a[30:80], 10)
	near(t, "all products", all, 392.93, 0.01)
	near(t, "with the maximum", largest, 610.16, 0.01)
	near(t, "the right side", math.Sqrt(130*150*30*50), 5408.33, 0.01)
	if characters.Phi(10) != 4 {
		t.Error("phi")
	}
}
