package tm

import "testing"

// TestSearch3 runs the search for three states; it takes some seconds.
func TestSearch3(t *testing.T) {
	if testing.Short() {
		t.Skip()
	}
	sigma, s, cs, cS, total, halting := Search(3, 50)
	t.Logf("n = 3: Σ %d, S %d, %d machines, %d halt", sigma, s, total, halting)
	t.Logf("Σ champion %v", cs.Machine().Rows())
	t.Logf("S champion %v", cS.Machine().Rows())
	if sigma != 6 || s != 21 {
		t.Fatalf("Σ(3) = %d, S(3) = %d", sigma, s)
	}
	for n := 1; n <= 2; n++ {
		sg, st, a, b, tot, h := Search(n, 50)
		t.Logf("n = %d: Σ %d, S %d, %d machines, %d halt, %v, %v", n, sg, st, tot, h, a.Machine().Rows(), b.Machine().Rows())
	}
}
