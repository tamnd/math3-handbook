package dio

import (
	"reflect"
	"testing"
)

func gcd(a, b int64) int64 {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}

// TestTriplesOnce compares the tree with the formula (m^2 - n^2, 2mn,
// m^2 + n^2) for coprime m > n > 0 of opposite parity.
func TestTriplesOnce(t *testing.T) {
	const max = 10000
	got := Triples(max)
	seen := map[Triple]bool{}
	for _, tr := range got {
		if tr.A*tr.A+tr.B*tr.B != tr.C*tr.C || gcd(tr.A, tr.B) != 1 || tr.A%2 == 0 {
			t.Fatalf("bad triple %v", tr)
		}
		if seen[tr] {
			t.Fatalf("triple %v twice", tr)
		}
		seen[tr] = true
	}
	want := 0
	for m := int64(2); m*m < max; m++ {
		for n := int64(1); n < m; n++ {
			if (m-n)%2 == 1 && gcd(m, n) == 1 && m*m+n*n <= max {
				want++
				if !seen[Triple{m*m - n*n, 2 * m * n, m*m + n*n}] {
					t.Fatalf("missing (%d, %d)", m, n)
				}
			}
		}
	}
	if len(got) != want {
		t.Fatalf("got %d triples, want %d", len(got), want)
	}
	if got[0] != (Triple{3, 4, 5}) || got[1] != (Triple{5, 12, 13}) || got[2] != (Triple{15, 8, 17}) {
		t.Fatalf("first triples %v", got[:3])
	}
}

func TestMordell(t *testing.T) {
	if got := Search(-2, 10000); !reflect.DeepEqual(got, []Point{{3, -5}, {3, 5}}) {
		t.Fatalf("k=-2: %v", got)
	}
	if got := Search(7, 10000); len(got) != 0 {
		t.Fatalf("k=7: %v", got)
	}
	if got := Search(-1, 10000); !reflect.DeepEqual(got, []Point{{1, 0}}) {
		t.Fatalf("k=-1: %v", got)
	}
	if got := Search(-4, 10000); !reflect.DeepEqual(got, []Point{{2, -2}, {2, 2}, {5, -11}, {5, 11}}) {
		t.Fatalf("k=-4: %v", got)
	}
}

// TestFilter checks the filtered search against a plain one.
func TestFilter(t *testing.T) {
	for k := int64(-50); k <= 50; k++ {
		var plain []Point
		for x := int64(-1000); x <= 1000; x++ {
			n := x*x*x + k
			if n < 0 {
				continue
			}
			if y := isqrt(n); y*y == n {
				if y > 0 {
					plain = append(plain, Point{x, -y})
				}
				plain = append(plain, Point{x, y})
			}
		}
		if got := Search(k, 1000); !reflect.DeepEqual(got, plain) {
			t.Fatalf("k=%d: %v, want %v", k, got, plain)
		}
	}
}
