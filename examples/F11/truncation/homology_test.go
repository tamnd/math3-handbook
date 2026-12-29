package truncation

import "testing"

// Example ex:trnc-join-table: in the finite model of S^m * S^n the first reduced homology mod 2 that is not zero is in
// degree m+n+1, one above the bound of the join theorem.
func TestJoinHomology(t *testing.T) {
	for m := range 4 {
		for n := range 4 {
			d, ok := FirstHomology(SphereJoin(m, n))
			if want := JoinBound(SphereConnectivity(m), SphereConnectivity(n)) + 1; !ok || d != want {
				t.Errorf("S^%d * S^%d: first homology in degree %d (%v), want %d", m, n, d, ok, want)
			}
		}
	}
	if d, ok := FirstHomology([]uint{0, 1, 2, 3}); ok {
		t.Errorf("an edge: homology in degree %d, want none", d)
	}
}
