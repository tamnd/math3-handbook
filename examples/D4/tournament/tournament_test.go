package tournament

import (
	"math/rand/v2"
	"testing"
)

func TestNoSixPlayerS2(t *testing.T) {
	for n := 3; n <= 6; n++ {
		if count, _ := Search(n, 2); count != 0 {
			t.Fatalf("%d tournaments on %d players have S_2, want 0", count, n)
		}
	}
}

func TestSevenPlayerS2(t *testing.T) {
	count, first := Search(7, 2)
	if first == nil {
		t.Fatal("no tournament on 7 players has S_2")
	}
	// The residue tournament has 21 automorphisms x -> ax + b with a a nonzero square, so it has 7!/21 = 240 labelings.
	if count != 240 {
		t.Fatalf("%d tournaments on 7 players have S_2, want 240", count)
	}
	t.Logf("S_2 tournaments on 7 labeled players: %d; the first beats masks %v", count, first.Beats)
}

func TestResidue(t *testing.T) {
	tr := Residue(7)
	for i := 0; i < 7; i++ {
		for j := 0; j < 7; j++ {
			if i != j && tr.Wins(i, j) == tr.Wins(j, i) {
				t.Fatalf("players %d and %d: not a tournament", i, j)
			}
		}
	}
	if ok, _ := HasSk(tr, 2); !ok {
		t.Fatal("the residue tournament on 7 players lacks S_2")
	}
	if ok, set := HasSk(tr, 3); ok {
		t.Fatal("the residue tournament on 7 players has S_3")
	} else {
		t.Logf("three players of QR_7 with no common winner: %v", set)
	}
	for _, p := range []int{3, 7, 11, 19, 23} {
		ok2, _ := HasSk(Residue(p), 2)
		ok3, _ := HasSk(Residue(p), 3)
		t.Logf("QR_%d: S_2 %v, S_3 %v", p, ok2, ok3)
	}
	if ok, _ := HasSk(Residue(19), 3); !ok {
		t.Fatal("QR_19 lacks S_3")
	}
	if ok, _ := HasSk(Residue(11), 3); ok {
		t.Fatal("QR_11 has S_3")
	}
}

func TestHamPaths(t *testing.T) {
	if h := HamPaths(Residue(7)); h != 189 {
		t.Fatalf("QR_7 has %d Hamiltonian paths, want 189", h)
	}
	want := []int64{0, 1, 1, 3, 5, 15, 45}
	for n := 1; n <= 6; n++ {
		if got := MaxHamPaths(n); got != want[n] {
			t.Fatalf("max Hamiltonian paths on %d players: %d, want %d", n, got, want[n])
		}
	}
}

func TestSample(t *testing.T) {
	rng := rand.New(rand.NewPCG(1, 0))
	// Loose ranges around the counts of this seed: 1, 23, 952 and 4519.
	want := map[int][2]int{7: {0, 10}, 10: {5, 60}, 15: {850, 1050}, 21: {4350, 4700}}
	for _, n := range []int{7, 10, 15, 21} {
		hits := SampleSk(rng, n, 2, 10000)
		t.Logf("n = %d: %d of 10000 random tournaments have S_2", n, hits)
		if hits < want[n][0] || hits > want[n][1] {
			t.Fatalf("n = %d: %d tournaments with S_2, want %d to %d", n, hits, want[n][0], want[n][1])
		}
	}
	rng = rand.New(rand.NewPCG(1, 0))
	for _, n := range []int{8, 12, 16} {
		total := 0
		for s := 0; s < 200; s++ {
			total += LargestTransitive(Random(rng, n))
		}
		t.Logf("n = %d: mean largest transitive subtournament %.3f over 200", n, float64(total)/200)
	}
}
