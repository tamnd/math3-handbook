package propertyb

import (
	"math/rand/v2"
	"testing"
)

func TestFano(t *testing.T) {
	if _, ok := PropertyB(Fano()); ok {
		t.Fatal("the Fano plane has a coloring with no monochromatic line")
	}
	f := Fano()
	for i := range f.Edges {
		g := Hypergraph{N: 7, Edges: append(append([]uint64{}, f.Edges[:i]...), f.Edges[i+1:]...)}
		if _, ok := PropertyB(g); !ok {
			t.Fatalf("the Fano plane without line %d has no property B", i)
		}
	}
	best := 7
	for red := uint64(0); red < 1<<7; red++ {
		if m := f.Monochromatic(red); m < best {
			best = m
		}
	}
	if best != 1 {
		t.Fatalf("the least number of monochromatic lines is %d, want 1", best)
	}
}

func TestComplete(t *testing.T) {
	for k := 2; k <= 5; k++ {
		if _, ok := PropertyB(Complete(k)); ok {
			t.Fatalf("all %d-subsets of %d points have property B", k, 2*k-1)
		}
	}
}

func TestSixTriples(t *testing.T) {
	families, bad := SixTriples()
	if families != 29034396 || bad != 0 {
		t.Fatalf("families %d, without property B %d; want 29034396 and 0", families, bad)
	}
}

func TestRandomColoring(t *testing.T) {
	rng := rand.New(rand.NewPCG(2, 0))
	// A 5-uniform family with 15 < 2^4 edges: a random coloring is good with probability at least 1 - 15/16.
	h := RandomFamily(rng, 20, 5, 15)
	total := 0
	for s := 0; s < 10000; s++ {
		_, used, ok := RandomColoring(rng, h, 1000)
		if !ok {
			t.Fatal("no good coloring in 1000 tries")
		}
		total += used
	}
	mean := float64(total) / 10000
	t.Logf("mean number of colorings drawn: %.4f", mean)
	// The text quotes 2.27 for this seed; the bound 1/(1 - 15/16) = 16 is far above it.
	if mean < 2.1 || mean > 2.45 {
		t.Fatalf("mean number of colorings drawn %.4f, want about 2.27", mean)
	}
}

func TestRandomFamily(t *testing.T) {
	rng := rand.New(rand.NewPCG(3, 0))
	// The text quotes 59 for m = 20 and 944 for m = 42 with this seed.
	want := map[int][2]int{20: {30, 90}, 30: {500, 620}, 42: {920, 965}}
	for _, m := range []int{20, 30, 42} {
		bad := 0
		for s := 0; s < 1000; s++ {
			if _, ok := PropertyB(RandomFamily(rng, 10, 3, m)); !ok {
				bad++
			}
		}
		t.Logf("v = 10, k = 3, m = %d: %d of 1000 random families have no property B", m, bad)
		if bad < want[m][0] || bad > want[m][1] {
			t.Fatalf("m = %d: %d families without property B, want %d to %d", m, bad, want[m][0], want[m][1])
		}
	}
}

func TestSplit(t *testing.T) {
	rng := rand.New(rand.NewPCG(4, 0))
	// K_{4,4} with lists of size 3 from the colors 0..5.
	left := []uint64{Mask(0, 1, 2), Mask(0, 3, 4), Mask(1, 3, 5), Mask(2, 4, 5)}
	right := []uint64{Mask(0, 1, 3), Mask(0, 2, 5), Mask(1, 4, 5), Mask(2, 3, 4)}
	side, used, ok := Split(rng, left, right, 100)
	if !ok {
		t.Fatal("no split in 100 tries")
	}
	t.Logf("left colors %06b after %d splits", side&63, used)
	good := 0
	for s := uint64(0); s < 64; s++ {
		ok := true
		for _, l := range left {
			ok = ok && l&s != 0
		}
		for _, r := range right {
			ok = ok && r&^s != 0
		}
		if ok {
			good++
		}
	}
	t.Logf("%d of the 64 splits of the six colors work", good)
	if good != 19 {
		t.Fatalf("%d of the 64 splits work, want 19", good)
	}
}
