package tangent

import (
	"reflect"
	"testing"
)

// fermat returns the sum of the d-th powers of n+1 variables.
func fermat(n, d int) Form {
	var f Form
	for i := range n + 1 {
		e := make([]int, n+1)
		e[i] = d
		f = append(f, Term{1, e})
	}
	return f
}

func TestFermatCubic(t *testing.T) {
	for p, want := range map[int]int{2: 0, 3: 13, 5: 0, 7: 0} {
		if got := len(Singular(fermat(3, 3), 3, p)); got != want {
			t.Errorf("p = %d: %d singular points, want %d", p, got, want)
		}
	}
}

func TestSingularLocus(t *testing.T) {
	cone := Form{{1, []int{1, 0, 1, 0}}, {-1, []int{0, 2, 0, 0}}}     // xz - y^2 in 3-space
	umbrella := Form{{1, []int{2, 0, 0, 1}}, {-1, []int{0, 2, 1, 0}}} // x^2 w - y^2 z
	conic := Form{{1, []int{2, 0, 0}}, {1, []int{0, 1, 1}}}           // x^2 + yz
	for _, p := range []int{2, 3, 5, 7} {
		if got, want := Singular(cone, 3, p), [][]int{{0, 0, 0, 1}}; !reflect.DeepEqual(got, want) {
			t.Errorf("cone, p = %d: %v", p, got)
		}
		got := Singular(umbrella, 3, p)
		if len(got) != p+1 {
			t.Errorf("umbrella, p = %d: %d points", p, len(got))
		}
		for _, a := range got {
			if a[0] != 0 || a[1] != 0 {
				t.Errorf("umbrella, p = %d: %v", p, a)
			}
		}
		if got := Singular(conic, 2, p); len(got) != 0 {
			t.Errorf("conic, p = %d: %v", p, got)
		}
	}
}

func TestDual(t *testing.T) {
	a := [3][3]int{{2, 1, 0}, {1, 1, 1}, {0, 1, 1}}
	for _, p := range []int{3, 5, 7, 11} {
		b := Dual(a, p)
		det := 0
		for j := range 3 {
			det += a[0][j] * b[j][0]
		}
		det = mod(det, p)
		if det == 0 {
			t.Fatalf("p = %d: the matrix is singular", p)
		}
		bb := Dual(b, p)
		for i := range 3 {
			for j := range 3 {
				if bb[i][j] != det*a[i][j]%p {
					t.Fatalf("p = %d: adj adj a = %v", p, bb)
				}
			}
		}
		// The tangent line A v of each point v of the conic lies on the dual conic.
		for _, v := range Points(2, p) {
			var w [3]int
			on, dual := 0, 0
			for i := range 3 {
				for j := range 3 {
					on += a[i][j] * v[i] * v[j]
					w[i] += a[i][j] * v[j]
				}
			}
			for i := range 3 {
				for j := range 3 {
					dual += b[i][j] * w[i] * w[j]
				}
			}
			if (on%p == 0) != (dual%p == 0) {
				t.Errorf("p = %d: point %v", p, v)
			}
		}
	}
}

func TestDualDiagonal(t *testing.T) {
	// The dual of x^2 + 4 y^2 - z^2 is u^2 + v^2/4 - w^2, up to the factor -4.
	got := Dual([3][3]int{{1, 0, 0}, {0, 4, 0}, {0, 0, -1}}, 101)
	if want := [3][3]int{{97, 0, 0}, {0, 100, 0}, {0, 0, 4}}; got != want {
		t.Errorf("got %v", got)
	}
}

func TestField(t *testing.T) {
	for _, f := range []*Field{NewField(2, []int{1, 1}), NewField(2, []int{1, 1, 0}), NewField(3, []int{1, 0}), NewField(3, []int{1, 2, 0})} {
		for a := 1; a < f.Q; a++ {
			seen := map[int]bool{}
			for b := 1; b < f.Q; b++ {
				seen[f.Mul[a][b]] = true
			}
			if len(seen) != f.Q-1 || seen[0] {
				t.Errorf("q = %d: %d has no inverse", f.Q, a)
			}
		}
	}
}

func TestCubics(t *testing.T) {
	smooth, singular := Cubics(2, NewField(2, []int{0}), NewField(2, []int{1, 1}), NewField(2, []int{1, 1, 0}))
	if smooth != 336 || singular != 687 {
		t.Errorf("q = 2: %d smooth, %d singular", smooth, singular)
	}
	smooth, singular = Cubics(3, NewField(3, []int{0}), NewField(3, []int{1, 0}), NewField(3, []int{1, 2, 0}))
	if smooth != 16848 || singular != 12676 {
		t.Errorf("q = 3: %d smooth, %d singular", smooth, singular)
	}
}
