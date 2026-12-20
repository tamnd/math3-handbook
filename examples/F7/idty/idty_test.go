package idty

import "testing"

func TestLaws(t *testing.T) {
	e, err := Env()
	if err != nil {
		t.Fatal(err)
	}
	for _, l := range Laws {
		if _, err := Check(e, l[2], l[1]); err != nil {
			t.Errorf("%s: %v", l[0], err)
		}
	}
	if _, err := Check(e, UIPTry, UIP); err == nil {
		t.Error("the kernel accepts the proof of UIP by based path induction")
	}
}

func TestEquivCounts(t *testing.T) {
	fact := 1
	for n := 0; n <= 4; n++ {
		if n > 0 {
			fact *= n
		}
		for m := 0; m <= 4; m++ {
			want := 0
			if n == m {
				want = fact
			}
			if got := len(Equivs(n, m)); got != want {
				t.Errorf("Fin %d ≃ Fin %d: %d equivalences, want %d", n, m, got, want)
			}
		}
	}
}
