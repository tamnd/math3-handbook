package crt

import "testing"

func gcd(a, b int64) int64 {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}

func TestExample(t *testing.T) {
	if x, ok := Solve(2, 3, 3, 5); !ok || x != 8 {
		t.Fatalf("Solve(2, 3, 3, 5) = %d, %v", x, ok)
	}
	if _, ok := Solve(1, 4, 2, 6); ok {
		t.Fatal("4 and 6 are not coprime")
	}
}

func TestAll(t *testing.T) {
	for m := int64(1); m <= 15; m++ {
		for n := int64(1); n <= 15; n++ {
			for a := int64(-3); a < m+3; a++ {
				for b := int64(-3); b < n+3; b++ {
					x, ok := Solve(a, m, b, n)
					if ok != (gcd(m, n) == 1) {
						t.Fatalf("ok for %d, %d", m, n)
					}
					if !ok {
						continue
					}
					if x < 0 || x >= m*n || mod(x-a, m) != 0 || mod(x-b, n) != 0 {
						t.Fatalf("Solve(%d, %d, %d, %d) = %d", a, m, b, n, x)
					}
				}
			}
		}
	}
}
