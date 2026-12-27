package fusion

import (
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/F14/hopf"
)

// The rows of each table are orthonormal, so they are the irreducible characters.
func TestTables(t *testing.T) {
	for name, tab := range map[string]Table{"S3": S3, "D4": D4, "Q8": Q8} {
		for i, chi := range tab.Chi {
			want := make([]int, len(tab.Chi))
			want[i] = 1
			if got := tab.Multiplicities(chi); !slices.Equal(got, want) {
				t.Errorf("%s: row %d has the products %v", name, i, got)
			}
		}
	}
}

// ex:rphf-fusion-s3: the products and the powers of V.
func TestFusionS3(t *testing.T) {
	if got := S3.Fusion(1, 2); !slices.Equal(got, []int{0, 0, 1}) {
		t.Errorf("sV = %v", got)
	}
	want := [][]int{{1, 0, 0}, {0, 0, 1}, {1, 1, 1}, {1, 1, 3}, {3, 3, 5}, {5, 5, 11}, {11, 11, 21}}
	for n, w := range want {
		if got := S3.Power(2, n); !slices.Equal(got, w) {
			t.Errorf("V^%d = %v, want %v", n, got, w)
		}
	}
	for n := 1; n < 30; n++ {
		sign := 1 - 2*(n%2)
		if got := S3.Power(2, n)[2]; got != (1<<n-sign)/3 {
			t.Errorf("the multiplicity of V in V^%d is %d", n, got)
		}
	}
}

// exr:rphf-fusion-d4: VV is the sum of the four lines, also for Q_8.
func TestFusionOrderEight(t *testing.T) {
	for _, tab := range []Table{D4, Q8} {
		if got := tab.Fusion(4, 4); !slices.Equal(got, []int{1, 1, 1, 1, 0}) {
			t.Errorf("VV = %v", got)
		}
		if got := tab.Fusion(1, 4); !slices.Equal(got, []int{0, 0, 0, 0, 1}) {
			t.Errorf("LV = %v", got)
		}
		if got := tab.Power(4, 5); !slices.Equal(got, []int{0, 0, 0, 0, 16}) {
			t.Errorf("V^5 = %v", got)
		}
	}
}

// cor:rphf-d4-q8: the sign of the invariant tensor differs.
func TestIndicator(t *testing.T) {
	for k := range 4 {
		if D4.Indicator(k) != 1 || Q8.Indicator(k) != 1 {
			t.Errorf("a line has an indicator that is not 1")
		}
	}
	if d, q := D4.Indicator(4), Q8.Indicator(4); d != 1 || q != -1 {
		t.Errorf("the indicators are %d and %d", d, q)
	}
	if S3.Indicator(2) != 1 {
		t.Errorf("the indicator of V for S_3 is %d", S3.Indicator(2))
	}
}

// thm:rphf-integrals and thm:rphf-maschke on examples: the left integrals form
// a line, and ε vanishes on it exactly if the algebra is not semisimple.
func TestLeftIntegrals(t *testing.T) {
	cyclic := func(n int) [][]int {
		table := make([][]int, n)
		for i := range table {
			for j := range n {
				table[i] = append(table[i], (i+j)%n)
			}
		}
		return table
	}
	for _, c := range []struct {
		name       string
		h          *hopf.Hopf
		semisimple bool
	}{
		{"Sweedler", hopf.Taft(2, 2, 3), false},
		{"Taft", hopf.Taft(3, 2, 7), false},
		{"dual Taft", hopf.Dual(hopf.Taft(3, 2, 7)), false},
		{"Z/3 over F_7", hopf.Group(cyclic(3), 7), true},
		{"Z/3 over F_3", hopf.Group(cyclic(3), 3), false},
		{"functions on Z/3 over F_3", hopf.Dual(hopf.Group(cyclic(3), 3)), true},
	} {
		basis := LeftIntegrals(c.h)
		if len(basis) != 1 {
			t.Errorf("%s: the space of left integrals has dimension %d", c.name, len(basis))
			continue
		}
		if got := Counit(c.h, basis[0]) != 0; got != c.semisimple {
			t.Errorf("%s: ε(t) ≠ 0 is %v", c.name, got)
		}
	}
	// (1 + g)x = x + gx = x - xg in the basis 1, g, x, xg over the field with 3 elements
	if got := LeftIntegrals(hopf.Taft(2, 2, 3))[0]; !slices.Equal(got, hopf.Vector{0, 0, 1, 2}) &&
		!slices.Equal(got, hopf.Vector{0, 0, 2, 1}) {
		t.Errorf("the left integral of Sweedler's algebra is %v", got)
	}
}
