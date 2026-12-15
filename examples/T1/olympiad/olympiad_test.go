package olympiad

import (
	"math/big"
	"slices"
	"testing"
)

func gcd(a, b int64) int64 {
	for b != 0 {
		a, b = b, a%b
	}
	return max(a, -a)
}

func TestLTE(t *testing.T) {
	count := 0
	for _, p := range []int64{3, 5, 7, 11} {
		for a := int64(-20); a <= 20; a++ {
			for b := int64(-20); b <= 20; b++ {
				if a == b || (a-b)%p != 0 || a*b%p == 0 {
					continue
				}
				for n := 1; n <= 30; n++ {
					if l, r := LTE(a, b, n, p); l != r {
						t.Fatalf("LTE(%d, %d, %d, %d) = %d, %d", a, b, n, p, l, r)
					}
					count++
				}
			}
		}
	}
	// v_3(2^n - (-1)^n) = 1 + v_3(n), the data of the figure.
	for n, want := range map[int]int{1: 1, 3: 2, 6: 2, 9: 3, 18: 3, 27: 4} {
		if l, _ := LTE(2, -1, n, 3); l != want {
			t.Errorf("v_3(2^%d - (-1)^%d) = %d, want %d", n, n, l, want)
		}
	}
	t.Logf("%d cases of the odd lemma", count)
}

func TestLTETwo(t *testing.T) {
	for a := int64(-15); a <= 15; a += 2 {
		for b := int64(-15); b <= 15; b += 2 {
			if a == b || a == -b {
				continue
			}
			for n := 2; n <= 20; n += 2 {
				if l, r := LTETwo(a, b, n); l != r {
					t.Fatalf("LTETwo(%d, %d, %d) = %d, %d", a, b, n, l, r)
				}
			}
		}
	}
	// The odd form fails for p = 2: v_2(3^2 - 1) = 3, not v_2(2) + v_2(2) = 2.
	if V(big.NewInt(8), 2) != 3 {
		t.Error("v_2(8) != 3")
	}
}

func TestMarkov(t *testing.T) {
	ts := Markov(1000)
	var nums []int64
	for _, u := range ts {
		x, y, z := u[0], u[1], u[2]
		if x*x+y*y+z*z != 3*x*y*z {
			t.Fatalf("%v is not a Markov triple", u)
		}
		nums = append(nums, x, y, z)
	}
	slices.Sort(nums)
	nums = slices.Compact(nums)
	want := []int64{1, 2, 5, 13, 29, 34, 89, 169, 194, 233, 433, 610, 985}
	if !slices.Equal(nums, want) {
		t.Errorf("Markov numbers up to 1000: %v", nums)
	}
	if len(ts) != 13 {
		t.Errorf("%d triples up to 1000, want 13", len(ts))
	}
	// Brute force below 200: every solution is in the tree.
	n := 0
	for z := int64(1); z <= 200; z++ {
		for y := int64(1); y <= z; y++ {
			for x := int64(1); x <= y; x++ {
				if x*x+y*y+z*z == 3*x*y*z {
					n++
				}
			}
		}
	}
	if m := len(Markov(200)); n != m {
		t.Errorf("brute force finds %d triples, the tree %d", n, m)
	}
}

func isPow2(x int64) bool { return x&(x-1) == 0 }

func TestZsigmondy(t *testing.T) {
	var exceptions [][3]int64
	for a := int64(2); a <= 10; a++ {
		for b := int64(1); b < a; b++ {
			if gcd(a, b) != 1 {
				continue
			}
			for n := 2; ; n++ {
				if diff(a, b, n).BitLen() > 62 {
					break
				}
				ps := Primitive(a, b, n)
				for _, p := range ps {
					if p%uint64(n) != 1 {
						t.Errorf("primitive prime %d of %d^%d - %d^%d is not 1 mod n", p, a, n, b, n)
					}
				}
				if len(ps) == 0 {
					exceptions = append(exceptions, [3]int64{a, b, int64(n)})
					if !(n == 6 && a == 2 && b == 1) && !(n == 2 && isPow2(a+b)) {
						t.Errorf("unexpected exception %d^%d - %d^%d", a, n, b, n)
					}
				} else if n == 2 && isPow2(a+b) {
					t.Errorf("%d^2 - %d^2 should have no primitive prime", a, b)
				}
			}
		}
	}
	t.Logf("exceptions: %v", exceptions)
	// The figure: 2^n - 1 for n <= 24, and n = 6 empty.
	want := map[int][]uint64{1: nil, 6: nil, 11: {23, 89}, 12: {13}, 18: {19}, 20: {41}, 24: {241}}
	for n, w := range want {
		if n == 1 {
			continue
		}
		if got := Primitive(2, 1, n); !slices.Equal(got, w) {
			t.Errorf("Primitive(2, 1, %d) = %v, want %v", n, got, w)
		}
	}
	for n := 2; n <= 62; n++ {
		if ps := Primitive(2, 1, n); (len(ps) == 0) != (n == 6) {
			t.Errorf("2^%d - 1: %v", n, ps)
		}
	}
}
