package squares

import "testing"

func sieve(n int) []bool {
	composite := make([]bool, n)
	composite[0], composite[1] = true, true
	for i := 2; i*i < n; i++ {
		if !composite[i] {
			for j := i * i; j < n; j += i {
				composite[j] = true
			}
		}
	}
	return composite
}

func TestTwoSquares(t *testing.T) {
	composite := sieve(1000000)
	count := 0
	for p := 2; p < len(composite); p++ {
		if composite[p] {
			continue
		}
		x, y, ok := TwoSquares(uint64(p))
		if ok != (p == 2 || p%4 == 1) {
			t.Fatalf("TwoSquares(%d) = %d, %d, %v", p, x, y, ok)
		}
		if !ok {
			continue
		}
		u, v, ok2 := TwoSquaresEuclid(uint64(p))
		if !ok2 || u != x || v != y {
			t.Fatalf("p = %d: Gaussian gcd %d, %d but Euclid %d, %d", p, x, y, u, v)
		}
		count++
	}
	if count != 39176 {
		t.Fatalf("%d primes 2 or 1 mod 4 below 10^6", count)
	}
	if x, y, _ := TwoSquares(13); x != 3 || y != 2 {
		t.Fatalf("13 = %d^2 + %d^2", x, y)
	}
}

func TestGCD(t *testing.T) {
	g := GCD(Gauss{27, 23}, Gauss{8, 1})
	if g.Norm() != 1 {
		t.Fatalf("gcd(27 + 23i, 8 + i) = %v", g)
	}
	if k := Quo(Gauss{27, 23}, Gauss{8, 1}); k != (Gauss{4, 2}) {
		t.Fatalf("quotient %v", k)
	}
	if g := GCD(Gauss{5, 12}, Gauss{3, 4}); g.Norm() != 1 {
		t.Fatalf("gcd(5 + 12i, 3 + 4i) = %v", g)
	}
	if g := GCD(Gauss{65, 0}, Gauss{8, 1}); g.Norm() != 65 {
		t.Fatalf("gcd(65, 8 + i) = %v", g)
	}
}

func TestR2(t *testing.T) {
	zeros := 0
	for n := uint64(1); n <= 10000; n++ {
		if R2(n) != R2Formula(n) {
			t.Fatalf("r2(%d) = %d, formula %d", n, R2(n), R2Formula(n))
		}
		if n <= 100 && R2(n) == 0 {
			zeros++
		}
	}
	if zeros != 57 {
		t.Fatalf("%d zeros of r2 up to 100", zeros)
	}
	for n, want := range map[uint64]uint64{5: 8, 25: 12, 65: 16, 325: 24, 1105: 32} {
		if R2(n) != want {
			t.Fatalf("r2(%d) = %d, want %d", n, R2(n), want)
		}
	}
}

func TestFourSquares(t *testing.T) {
	var need [5]int
	for n := uint64(0); n <= 10000; n++ {
		f := FourSquares(n)
		if f[0]*f[0]+f[1]*f[1]+f[2]*f[2]+f[3]*f[3] != n {
			t.Fatalf("FourSquares(%d) = %v", n, f)
		}
		k := Least(n)
		m := n
		for m > 0 && m%4 == 0 {
			m /= 4
		}
		if (k == 4) != (n > 0 && m%8 == 7) {
			t.Fatalf("n = %d needs %d squares", n, k)
		}
		if n >= 1 && n <= 100 {
			need[k]++
		}
	}
	if need != [5]int{0, 10, 33, 42, 15} {
		t.Fatalf("counts %v", need)
	}
}

func TestCount(t *testing.T) {
	// The n <= 10^6 that are sums of two squares, by marking x^2 + y^2.
	const N = 1000000
	sum := make([]bool, N+1)
	for x := 0; x*x <= N; x++ {
		for y := 0; y <= x && x*x+y*y <= N; y++ {
			sum[x*x+y*y] = true
		}
	}
	count := 0
	for n := 1; n <= N; n++ {
		if sum[n] {
			count++
		}
	}
	if count != 216341 {
		t.Fatalf("%d sums of two squares up to 10^6", count)
	}
}
