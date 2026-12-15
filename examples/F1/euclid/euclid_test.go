package euclid

import "testing"

// The division algorithm keeps 0 <= r < |b|, also for negative a and b.
func TestDivMod(t *testing.T) {
	cases := [][4]int64{{23, 5, 4, 3}, {-7, 5, -2, 3}, {7, -5, -1, 2}, {-7, -5, 2, 3}, {20, 5, 4, 0}}
	for _, c := range cases {
		q, r := DivMod(c[0], c[1])
		if q != c[2] || r != c[3] {
			t.Fatalf("DivMod(%d, %d) = %d, %d, want %d, %d", c[0], c[1], q, r, c[2], c[3])
		}
	}
	for a := int64(-50); a <= 50; a++ {
		for b := int64(-9); b <= 9; b++ {
			if b == 0 {
				continue
			}
			q, r := DivMod(a, b)
			ab := b
			if ab < 0 {
				ab = -ab
			}
			if a != q*b+r || r < 0 || r >= ab {
				t.Fatalf("DivMod(%d, %d) = %d, %d", a, b, q, r)
			}
		}
	}
}

// The worked example of Section 8.4: gcd(252, 198) = 18 in 4 divisions,
// and 18 = 4*252 - 5*198 as in Section 8.5.
func TestWorkedExample(t *testing.T) {
	if g, s := GCD(252, 198); g != 18 || s != 4 {
		t.Fatalf("GCD(252, 198) = %d in %d steps", g, s)
	}
	if g, x, y := ExtendedGCD(252, 198); g != 18 || x != 4 || y != -5 {
		t.Fatalf("ExtendedGCD(252, 198) = %d, %d, %d", g, x, y)
	}
	if LCM(252, 198) != 2772 {
		t.Fatalf("LCM(252, 198) = %d", LCM(252, 198))
	}
}

// Bezout's identity holds, and gcd * lcm = a * b, for all small pairs.
func TestBezout(t *testing.T) {
	for a := int64(0); a <= 80; a++ {
		for b := int64(0); b <= 80; b++ {
			g, x, y := ExtendedGCD(a, b)
			h, _ := GCD(a, b)
			if g != h || a*x+b*y != g {
				t.Fatalf("ExtendedGCD(%d, %d) = %d, %d, %d", a, b, g, x, y)
			}
			if a > 0 && b > 0 && g*LCM(a, b) != a*b {
				t.Fatalf("gcd * lcm != ab for %d, %d", a, b)
			}
		}
	}
}

// Consecutive Fibonacci numbers are the slowest pairs (Lame): F_{n+2} and
// F_{n+1} take n divisions, and the first pair that needs n steps is that one.
func TestFibonacciWorstCase(t *testing.T) {
	fib := []int64{0, 1}
	for len(fib) < 40 {
		fib = append(fib, fib[len(fib)-1]+fib[len(fib)-2])
	}
	for n := 1; n < 35; n++ {
		if _, s := GCD(fib[n+2], fib[n+1]); s != n {
			t.Fatalf("GCD(F_%d, F_%d) took %d steps", n+2, n+1, s)
		}
	}
	best := MaxSteps(100)
	for n := 1; n <= 9; n++ {
		// first a with n steps is F_{n+2}
		a := fib[n+2]
		if best[a] < n || (a > 1 && best[a-1] >= n) {
			t.Fatalf("max steps jumps to %d not at F_%d = %d", n, n+2, a)
		}
	}
	if best[100] != 9 {
		t.Fatalf("max steps up to 100 = %d, want 9", best[100])
	}
}
