package average

import (
	"flag"
	"math"
	"testing"
	"time"

	"github.com/tamnd/math3-handbook/examples/T3/characters"
)

// The default run takes about ten seconds on one free core. With -args -long it also computes the four parts for
// Q = 1000. With -args -level x -upto Q the test TestLevel prints the rows for another x.
var (
	long  = flag.Bool("long", false, "compute the four parts of Vaughan's identity for Q = 1000")
	level = flag.Int("level", 0, "TestLevel prints the table for this x")
	upto  = flag.Int("upto", 3162, "the largest modulus of TestLevel")
)

func near(t *testing.T, name string, got, want, eps float64) {
	t.Helper()
	if !(math.Abs(got-want) <= eps) {
		t.Errorf("%s = %.9g, want %.9g within %g", name, got, want, eps)
	}
}

func same(t *testing.T, name string, got, want int) {
	t.Helper()
	if got != want {
		t.Errorf("%s = %d, want %d", name, got, want)
	}
}

// factor returns the primes that divide n, and true if n is squarefree.
func factor(n int) (primes []int, free bool) {
	free = true
	for d := 2; d*d <= n; d++ {
		if n%d == 0 {
			primes = append(primes, d)
			n /= d
			for ; n%d == 0; n /= d {
				free = false
			}
		}
	}
	if n > 1 {
		primes = append(primes, n)
	}
	return primes, free
}

func TestSmall(t *testing.T) {
	rows := Errors(Primes(100), 6)
	total := 0.0
	for q, want := range []float64{0, 4.08, 5.08, 3.54, 3.54, 2.27, 3.54} {
		near(t, "largest error for x = 100", rows[q].Largest, want, 0.006)
		if q <= 5 {
			total += rows[q].Largest
		}
	}
	near(t, "sum of the five errors", total, 18.51, 0.005)
	near(t, "squares for q = 5", rows[5].Squares, 10.45, 0.01)
}

func TestErrors(t *testing.T) {
	Q := []int{10, 32, 100, 316, 1000}
	for _, c := range []struct {
		x                 int
		sum, squares, psi []float64
		reach             []int // for the shares 0.05, 0.1 and 0.2
	}{
		{10000, []float64{116.7, 266.5, 653.9, 1667.0, 4016.6}, []float64{.1483, .1208, .1545, .2373, .3544},
			[]float64{.0165, .0485, .1128, .2012, .3104}, []int{4, 10, 28}},
		{100000, []float64{264.8, 631.3, 1575.8, 4165.0, 10341.9}, []float64{.0947, .0813, .1108, .1806, .2704},
			[]float64{.0105, .0337, .0836, .1602, .2472}, []int{22, 54, 125}},
		{1000000, []float64{875.5, 2009.5, 4612.3, 11237.1, 27509.8}, []float64{.1347, .0989, .1060, .1546, .2242},
			[]float64{.0197, .0363, .0744, .1361, .2078}, []int{79, 198, 482}},
	} {
		primes := Primes(c.x)
		rows, psi := Errors(primes, 1000), Errors(PrimePowers(c.x), 1000)
		n := float64(len(primes.N))
		for q := 1; q <= 1000; q++ {
			list, _ := factor(q)
			near(t, "sum of the errors", rows[q].Total, n-primes.Main-float64(len(list)), 1e-6)
		}
		for i := range Q {
			sum, squares := Sums(rows, Q[i])
			near(t, "sum of the largest errors", sum, c.sum[i], 0.06)
			near(t, "squares", squares/float64(Q[i])/n, c.squares[i], 6e-5)
			_, squares = Sums(psi, Q[i])
			near(t, "squares for ψ", squares/float64(Q[i])/float64(c.x)/math.Log(float64(c.x)), c.psi[i], 6e-5)
		}
		for i, share := range []float64{0.05, 0.1, 0.2} {
			got, ok := Reach(rows, share*n)
			if !ok {
				t.Error("the rows end before the limit")
			}
			same(t, "reach", got, c.reach[i])
		}
		if c.x < 1000000 {
			continue
		}
		same(t, "π(10^6)", len(primes.N), 78498)
		// the figure of the opening: the marks √x/φ(q) lie below all the dots with q > 90
		last := 0
		for q := 1; q <= 300; q++ {
			if rows[q].Largest*float64(characters.Phi(q)) < 1000 {
				last = q
			}
		}
		same(t, "last modulus with a dot below its mark", last, 90)
	}
}

func TestChange(t *testing.T) {
	for q, want := range map[int]float64{12: 26.3531, 30: 39.2286, 210: 52.8500} {
		largest, bound := Change(1000000, q)
		near(t, "largest change", largest, want, 6e-5)
		near(t, "bound of the lemma", bound, want, 6e-5)
	}
	near(t, "19 log 2 + 12 log 3", 19*math.Log(2)+12*math.Log(3), 26.3531, 6e-5)
	s := PrimePowers(1000000)
	want := map[int][2]float64{1: {999560.244, 999586.597}, 3: {715.697, 715.004}, 4: {-835.822, -835.822}, 12: {386.774, 386.774}}
	for _, c := range characters.All(12) {
		star := c.Inducing()
		var a, b complex128
		for i, n := range s.N {
			a += complex(s.Weight[i], 0) * c.At(int(n))
			b += complex(s.Weight[i], 0) * star.At(int(n))
		}
		conductor := 1
		for _, r := range []int{3, 4, 12} {
			if five, seven := real(c.At(5)), real(c.At(7)); (r == 3 && five < 0 && seven > 0) || (r == 4 && five > 0 && seven < 0) ||
				(r == 12 && five < 0 && seven < 0) {
				conductor = r
			}
		}
		near(t, "ψ(10^6, χ)", real(a), want[conductor][0], 6e-4)
		near(t, "ψ(10^6, χ*)", real(b), want[conductor][1], 6e-4)
	}
}

func TestParts(t *testing.T) {
	check := func(Q, U int, want [5]float64, weights float64) {
		got := Parts(1000000, Q, U, U)
		for i := range got {
			near(t, "part of Vaughan's identity", got[i], want[i], 0.51)
		}
		near(t, "sum of the weights", Count(Q), weights, 0.006)
	}
	check(10, 100, [5]float64{117, 849, 1452, 9914, 10078}, 23.08)
	check(30, 100, [5]float64{1715, 12794, 31551, 177022, 170347}, 217.24)
	check(100, 100, [5]float64{28810, 251798, 690145, 2750469, 2752864}, 2389.24)
	near(t, "sum of the weights for Q = 1000", Count(1000), 239744.60, 0.006)
	if *long {
		start := time.Now()
		check(1000, 10, [5]float64{628757, 31590015, 11065309, 430670814, 430173017}, 239744.60)
		t.Log("Q = 1000 took", time.Since(start))
	}
}

func TestShifted(t *testing.T) {
	for x, want := range map[int]int{20: 31, 10000: 19069, 100000: 191593, 1000000: 1926814} {
		same(t, "sum of τ(p-1)", ShiftedDivisors(x), want)
	}
	near(t, "ζ(2)ζ(3)/ζ(6)", Constant(), 1.9435964369, 1e-9)
	near(t, "sum of 1/φ up to 10", Gap(0, 10), 4.583, 6e-4)
	near(t, "sum of 1/φ up to 100", Gap(0, 100), 8.908, 6e-4)
	near(t, "sum of 1/φ up to 1000", Gap(0, 1000), 13.367, 6e-4)
	// the exercises on p - 1
	primes := Primes(1000000)
	free, omega, phi := 0, 0, 0.0
	for _, p := range primes.N {
		list, squarefree := factor(int(p) - 1)
		if squarefree {
			free++
		}
		omega += len(list)
		f := 1.0
		for _, l := range list {
			f *= 1 - 1/float64(l)
		}
		phi += f
	}
	same(t, "p - 1 squarefree", free, 29397)
	near(t, "mean of ω(p-1)", float64(omega)/78498, 3.518, 6e-4)
	near(t, "sum of φ(p-1)/(p-1)", phi, 29360.9, 0.06)
	artin := 1.0
	for _, p := range primes.N {
		artin *= 1 - 1/(float64(p)*float64(p-1))
	}
	near(t, "main term", artin*primes.Main, 29402.8, 0.06)
}

func TestRepresentations(t *testing.T) {
	same(t, "R(10)", Representations(10), 10)
	for n, want := range map[int][2]float64{1000000: {0.604, 0.494}, 999983: {1.958, 1.944}} {
		near(t, "R(n)/n", float64(Representations(n))/float64(n), want[0], 6e-4)
		c := Constant()
		list, _ := factor(n)
		for _, p := range list {
			d := float64(p)
			c *= (1 - 1/d) / (1 + 1/(d*(d-1)))
		}
		near(t, "C(n)", c, want[1], 6e-4)
	}
}

// TestPowers checks the cost of the change from ψ to θ in one class.
func TestPowers(t *testing.T) {
	s, total, by := PrimePowers(1000000), 0.0, [8]float64{}
	for i, n := range s.N {
		if v := s.Weight[i]; math.Abs(v-math.Log(float64(n))) > 1e-9 {
			total += v
			by[n%8] += v
		}
	}
	near(t, "ψ - θ", total, 1102.4, 0.06)
	near(t, "ψ - θ in the class 1 modulo 8", by[1], 1010.3, 0.06)
	near(t, "ψ - θ in the class 3 modulo 8", by[3], 29.7, 0.06)
}

func TestLevel(t *testing.T) {
	if *level == 0 {
		t.Skip("no -level")
	}
	start, primes := time.Now(), Primes(*level)
	rows, n := Errors(primes, *upto), float64(len(primes.N))
	for _, Q := range []int{10, 100, 316, 1000, 3162} {
		if Q < len(rows) {
			sum, squares := Sums(rows, Q)
			t.Logf("Q = %d: sum %.1f, share %.2f percent, squares %.4f", Q, sum, 100*sum/n, squares/float64(Q)/n)
		}
	}
	for _, share := range []float64{0.05, 0.1, 0.2} {
		Q, ok := Reach(rows, share*n)
		t.Logf("share %.2f: Q = %d, level %.3f, %v", share, Q, math.Log(float64(Q))/math.Log(float64(*level)), ok)
	}
	t.Log("time", time.Since(start))
}
