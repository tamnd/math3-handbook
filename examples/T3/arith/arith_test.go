package arith

import (
	"math"
	"testing"
)

func TestPrimes(t *testing.T) {
	if got := len(Primes(1_000_000)); got != 78498 {
		t.Errorf("%d primes up to 10^6, want 78498", got)
	}
	if len(Primes(1)) != 0 || len(Primes(2)) != 1 {
		t.Error("wrong list for 1 or 2")
	}
}

// The block sieve agrees with the definitions, for blocks of different sizes.
func TestSieveBlock(t *testing.T) {
	const n = 3000
	for _, size := range []int{1, 7, 100, n} {
		next := 1
		Blocks(n, size, func(b *Block) {
			if b.Lo != next {
				t.Fatalf("size %d: a block starts at %d, want %d", size, b.Lo, next)
			}
			for m := b.Lo; m <= b.Hi; m++ {
				tau, omega, mu, lambda := direct(m)
				i := m - b.Lo
				if b.Tau[i] != tau || b.Omega[i] != omega || b.Mu[i] != mu || math.Abs(b.Lambda[i]-lambda) > 1e-14 {
					t.Fatalf("size %d, n = %d: got %d %d %d %g", size, m, b.Tau[i], b.Omega[i], b.Mu[i], b.Lambda[i])
				}
			}
			next = b.Hi + 1
		})
		if next != n+1 {
			t.Errorf("size %d: the blocks end at %d", size, next-1)
		}
	}
}

// direct computes the four functions by trial division.
func direct(n int) (tau, omega, mu int, lambda float64) {
	for d := 1; d <= n; d++ {
		if n%d == 0 {
			tau++
		}
	}
	mu = 1
	m, last := n, 0
	for p := 2; m > 1; p++ {
		e := 0
		for m%p == 0 {
			m, e = m/p, e+1
		}
		if e > 0 {
			omega, last, mu = omega+1, p, -mu
		}
		if e > 1 {
			mu = 0
		}
	}
	if omega == 1 {
		lambda = math.Log(float64(last))
	}
	return
}

// The numbers up to 10^6 that the text quotes.
func TestMillion(t *testing.T) {
	const n = 1_000_000
	squarefree, primes, tau := 0, 0, 0
	Blocks(n, 1<<14, func(b *Block) {
		for i, mu := range b.Mu {
			squarefree += mu * mu
			tau += b.Tau[i]
			if b.Tau[i] == 2 {
				primes++
			}
		}
	})
	if squarefree != 607926 || Squarefree(n) != squarefree {
		t.Errorf("squarefree numbers: %d and %d", squarefree, Squarefree(n))
	}
	if primes != 78498 {
		t.Errorf("primes: %d", primes)
	}
	if got := Mertens(n); got != 212 {
		t.Errorf("M(10^6) = %d", got)
	}
	if got := DivisorSum(n); got != tau {
		t.Errorf("the sum of tau: %d by the hyperbola method, %d by blocks", got, tau)
	}
	main := n*math.Log(n) + (2*EulerGamma(100000)-1)*n
	if r := float64(tau) - main; math.Abs(r-92.11) > 0.005 {
		t.Errorf("the error in the divisor problem is %.4f", r)
	}
	if got := CirclePoints(n); got != 3141549 {
		t.Errorf("points in the circle of radius 1000: %d", got)
	}
}

// The hyperbola method gives the same sum for each cut, for mu * 1 and for
// mu * tau.
func TestConvolutionSum(t *testing.T) {
	const n = 500
	b := SieveBlock(1, n, Primes(isqrt(n)))
	mu := func(m int) int { return b.Mu[m-1] }
	tau := func(m int) int { return b.Tau[m-1] }
	one := func(int) int { return 1 }
	id := func(m int) int { return m }
	for y := 1; y <= n; y++ {
		if got := ConvolutionSum(n, y, mu, one, Mertens, id); got != 1 {
			t.Fatalf("cut %d: the sum of mu * 1 is %d, want 1", y, got)
		}
		if got := ConvolutionSum(n, y, mu, tau, Mertens, DivisorSum); got != n {
			t.Fatalf("cut %d: the sum of mu * tau is %d, want %d", y, got, n)
		}
	}
}

// CirclePoints agrees with a count over the square.
func TestCirclePoints(t *testing.T) {
	for n := 0; n <= 60; n++ {
		want := 0
		for a := -8; a <= 8; a++ {
			for b := -8; b <= 8; b++ {
				if a*a+b*b <= n {
					want++
				}
			}
		}
		if got := CirclePoints(n); got != want {
			t.Errorf("n = %d: got %d, want %d", n, got, want)
		}
	}
}

func TestMertensConstant(t *testing.T) {
	if g := EulerGamma(100000); math.Abs(g-0.57721566490153286) > 1e-11 {
		t.Errorf("gamma = %.15f", g)
	}
	if z := ZetaRest(2, 100000, nil); math.Abs(z-math.Pi*math.Pi/6) > 1e-13 {
		t.Errorf("zeta(2) = %.15f", z)
	}
	const want = 0.2614972128
	for _, y := range []int{1, 10, 100} {
		kmax := map[int]int{1: 40, 10: 15, 100: 8}[y]
		if b := MertensConstant(y, kmax, 100000); math.Abs(b-want) > 1e-10 {
			t.Errorf("y = %d: B = %.13f", y, b)
		}
	}
}

// The number of ideals of norm at most n in the integers of Q(i) and of
// Q(sqrt(-5)): the coefficient of the zeta function is the sum of a character
// chi over the divisors.
func TestIdealCounts(t *testing.T) {
	const n = 1_000_000
	one := func(int) int { return 1 }
	id := func(m int) int { return m }
	count := func(values []int) int {
		q := len(values)
		chi := func(m int) int { return values[m%q] }
		sums := func(m int) int { // the sum over a full period is 0
			s := 0
			for r := 1; r <= m%q; r++ {
				s += values[r]
			}
			return s
		}
		return ConvolutionSum(n, isqrt(n), one, chi, id, sums)
	}
	if got := count([]int{0, 1, 0, -1}); got != (CirclePoints(n)-1)/4 {
		t.Errorf("Q(i): %d ideals", got)
	}
	chi20 := make([]int, 20)
	for _, r := range []int{1, 3, 7, 9} {
		chi20[r], chi20[20-r] = 1, -1
	}
	if got := count(chi20); got != 1404984 {
		t.Errorf("Q(sqrt(-5)): %d ideals", got)
	}
}

// The numbers in the solutions of the exercises: the error in the circle
// problem for all n up to 10^6, two sums over omega(n), and the remainders in
// Dirichlet's paper.
func TestExercises(t *testing.T) {
	const n = 1_000_000
	r2 := make([]int, n+1)
	for a := 0; a*a <= n; a++ {
		for b := 0; a*a+b*b <= n; b++ {
			w := 4
			if a == 0 {
				w /= 2
			}
			if b == 0 {
				w /= 2
			}
			r2[a*a+b*b] += w
		}
	}
	points, squares := r2[0], 0.0
	var best2, best4 float64 // the records of |E| x^(-1/2) and |E| x^(-1/4)
	var at2, at4 int
	for m := 1; m <= n; m++ {
		points += r2[m]
		x := float64(m)
		e := math.Abs(float64(points) - math.Pi*x)
		squares += e * e
		if v := e / math.Sqrt(x); v > best2 {
			best2, at2 = v, m
		}
		if v := e / math.Pow(x, 0.25); v > best4 {
			best4, at4 = v, m
		}
	}
	if at2 != 5 || math.Abs(best2-2.367) > 5e-4 || at4 != 574560 || math.Abs(best4-7.282) > 5e-4 {
		t.Errorf("records of the circle problem: %.4f at %d, %.4f at %d", best2, at2, best4, at4)
	}
	if m := math.Sqrt(squares/n) / math.Pow(n, 0.25); math.Abs(m-1.302) > 5e-4 {
		t.Errorf("mean error of the circle problem: %.4f", m)
	}

	two, omega, far := 0, 0, 0 // far counts the exceptions in the theorem of Turán
	l := math.Log(math.Log(n))
	Blocks(n, 1<<14, func(b *Block) {
		for _, w := range b.Omega {
			two += 1 << w
			omega += w
			if math.Abs(float64(w)-l) > math.Pow(l, 0.75) {
				far++
			}
		}
	})
	if two != 9185685 || math.Abs(float64(omega)/n-2.8537) > 5e-5 || math.Abs(float64(far)/n-0.045) > 5e-4 {
		t.Errorf("sums over omega: %d, %d, %d", two, omega, far)
	}

	small := 0
	for d := 1; d <= n; d++ {
		if 2*(n%d) < d {
			small++
		}
	}
	if small != 613772 || n-small != DivisorSum(2*n)-n-2*DivisorSum(n) {
		t.Errorf("%d divisors with a small remainder", small)
	}
}
