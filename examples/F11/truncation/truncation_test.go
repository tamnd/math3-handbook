package truncation

import (
	"reflect"
	"testing"
)

// Example ex:trnc-quotient-fin: Fin 6 modulo 3 has the classes {0,3}, {1,4} and {2,5}.
func TestQuotientMod3(t *testing.T) {
	got := Quotient(6, func(a, b int) bool { return a%3 == b%3 })
	want := [][]int{{0, 3}, {1, 4}, {2, 5}}
	if !reflect.DeepEqual(got, want) {
		t.Errorf("Fin 6 mod 3: %v, want %v", got, want)
	}
}

// Exercise exr:trnc-generated-relation: a relation and the equivalence relation that it generates have the same
// classes. The relation b = a+1 on five points generates the full relation.
func TestQuotientGenerated(t *testing.T) {
	step := Quotient(5, func(a, b int) bool { return b == a+1 })
	full := Quotient(5, func(a, b int) bool { return true })
	if !reflect.DeepEqual(step, full) || len(step) != 1 {
		t.Errorf("b = a+1 on 5 points: %v, full relation: %v", step, full)
	}
	none := Quotient(4, func(a, b int) bool { return false })
	if len(none) != 4 {
		t.Errorf("empty relation on 4 points: %v, want 4 classes", none)
	}
}

// Example ex:trnc-join-table: the join theorem and the joins of spheres give the same value m+n.
func TestJoinTable(t *testing.T) {
	table, agree := JoinTable(4)
	if !agree {
		t.Errorf("the two routes disagree")
	}
	for m := range 4 {
		for n := range 4 {
			if table[m][n] != m+n {
				t.Errorf("S^%d * S^%d: %d, want %d", m, n, table[m][n], m+n)
			}
		}
	}
}

// surjections returns the number of maps from n points onto s points, by inclusion and exclusion.
func surjections(n, s int) int {
	total := 0
	for j := 0; j <= s; j++ {
		term := binomial(s, j)
		for range n {
			term *= s - j
		}
		if j%2 == 0 {
			total += term
		} else {
			total -= term
		}
	}
	return total
}

func binomial(n, k int) int {
	b := 1
	for i := range k {
		b = b * (n - i) / (i + 1)
	}
	return b
}

// Exercise exr:trnc-image-count: the maps Fin 3 -> Fin 4 have images of sizes 1, 2 and 3 in 4, 36 and 24 cases.
func TestImageCounts(t *testing.T) {
	if got, want := ImageCounts(3, 4), []int{0, 4, 36, 24, 0}; !reflect.DeepEqual(got, want) {
		t.Errorf("Fin 3 -> Fin 4: %v, want %v", got, want)
	}
	for n := range 5 {
		for k := range 5 {
			c := ImageCounts(n, k)
			for s := range k + 1 {
				if want := binomial(k, s) * surjections(n, s); c[s] != want {
					t.Errorf("n=%d k=%d s=%d: %d maps, want %d", n, k, s, c[s], want)
				}
			}
		}
	}
}

// Exercise exr:trnc-image-count: for each map Fin 3 -> Fin 4 the image is the least subset through which it factors.
func TestLeastSubset(t *testing.T) {
	f := make([]int, 3)
	for code := range 64 {
		c := code
		for i := range 3 {
			f[i] = c % 4
			c /= 4
		}
		if !LeastSubset(f, 4) {
			t.Errorf("map %v: the image is not the least subset", f)
		}
	}
}
