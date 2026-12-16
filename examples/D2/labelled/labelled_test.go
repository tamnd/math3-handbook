package labelled

import (
	"math/big"
	"slices"
	"testing"
)

func ints(a []*big.Int) []int64 {
	out := make([]int64, len(a))
	for i, x := range a {
		out[i] = x.Int64()
	}
	return out
}

func check(t *testing.T, name string, got []*big.Int, want []int64) {
	t.Helper()
	g := ints(got)[:len(want)]
	if !slices.Equal(g, want) {
		t.Errorf("%s = %v, want %v", name, g, want)
	}
}

// OEIS A001187, with 0 for n = 0.
var connected = []int64{0, 1, 1, 4, 38, 728, 26704, 1866256, 251548592}

func TestConnectedGraphs(t *testing.T) {
	check(t, "ConnectedGraphs", ConnectedGraphs(9), connected)
	check(t, "ConnectedRec", ConnectedRec(9), connected)
	a, b := ConnectedGraphs(30), ConnectedRec(30)
	for n := range a {
		if a[n].Cmp(b[n]) != 0 {
			t.Fatalf("n = %d: log gives %v, recurrence gives %v", n, a[n], b[n])
		}
	}
	for n := 1; n <= 6; n++ {
		if got := BruteConnected(n); int64(got) != connected[n] {
			t.Errorf("BruteConnected(%d) = %d, want %d", n, got, connected[n])
		}
	}
}

func TestRestricted(t *testing.T) {
	check(t, "involutions", CyclesIn([]int{1, 2}, 11), []int64{1, 1, 2, 4, 10, 26, 76, 232, 764, 2620, 9496})
	check(t, "odd cycles", CyclesIn([]int{1, 3, 5, 7, 9}, 10), []int64{1, 1, 1, 3, 9, 45, 225, 1575, 11025, 99225})
	check(t, "cycles at most 3", CyclesIn([]int{1, 2, 3}, 8), []int64{1, 1, 2, 6, 18, 66, 276, 1212})
	all := make([]int, 12)
	for i := range all {
		all[i] = i + 1
	}
	check(t, "Bell", BlocksIn(all, 12), []int64{1, 1, 2, 5, 15, 52, 203, 877, 4140, 21147, 115975, 678570})
	check(t, "blocks 2 and 3", BlocksIn([]int{2, 3}, 11), []int64{1, 0, 1, 1, 3, 10, 25, 105, 385, 1540, 7245})
	// derangements: no cycle of length 1
	check(t, "derangements", CyclesIn(all[1:], 10), []int64{1, 0, 1, 2, 9, 44, 265, 1854, 14833, 133496})
}

func TestTreesAndMappings(t *testing.T) {
	tr, _ := Counts(RootedTrees(12))
	m := Mappings(12)
	for n := 1; n < 12; n++ {
		nn := big.NewInt(int64(n))
		if want := new(big.Int).Exp(nn, big.NewInt(int64(n-1)), nil); tr[n].Cmp(want) != 0 {
			t.Errorf("rooted trees on %d labels: %v, want %v", n, tr[n], want)
		}
		if want := new(big.Int).Exp(nn, nn, nil); m[n].Cmp(want) != 0 {
			t.Errorf("mappings of %d labels: %v, want %v", n, m[n], want)
		}
	}
}

func permutations(n int) [][]int {
	if n == 0 {
		return [][]int{{}}
	}
	var out [][]int
	for _, p := range permutations(n - 1) {
		for i := 0; i <= len(p); i++ {
			q := slices.Concat(p[:i], []int{n}, p[i:])
			out = append(out, q)
		}
	}
	return out
}

func TestZigzag(t *testing.T) {
	want := []int64{1, 1, 1, 2, 5, 16, 61, 272, 1385, 7936, 50521, 353792, 2702765}
	e := Boustrophedon(13)
	check(t, "Boustrophedon", e, want)
	z, ok := Counts(ZigzagSeries(13))
	if !ok {
		t.Fatal("sec + tan has a coefficient whose n! multiple is not an integer")
	}
	check(t, "sec + tan", z, want)
	for n := 0; n <= 8; n++ {
		count := 0
		for _, w := range permutations(n) {
			if UpDown(w) {
				count++
			}
		}
		if int64(count) != want[n] {
			t.Errorf("up-down permutations of %d: %d, want %d", n, count, want[n])
		}
	}
}
