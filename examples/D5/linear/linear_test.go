package linear

import (
	"math"
	"math/bits"
	"math/rand/v2"
	"reflect"
	"slices"
	"testing"
)

// hamming generates the [7,4] code of A1: the codewords of the messages 1000, 0100, 0010 and 0001.
var hamming = ParseAll("1110000", "1001100", "0101010", "1101001")

// hammingCheck is the check matrix of A1: column j is j in base two, with the lowest digit on top.
var hammingCheck = ParseAll("1010101", "0110011", "0001111")

// extended generates the [8,4,4] code of the text, in systematic form.
var extended = ParseAll("10000111", "01001011", "00101101", "00011110")

func toInts(rows []uint64, n int) [][]int {
	out := make([][]int, len(rows))
	for i, r := range rows {
		out[i] = make([]int, n)
		for j := range n {
			out[i][j] = int(r >> j & 1)
		}
	}
	return out
}

func TestSystematicHamming(t *testing.T) {
	id := []int{0, 1, 2, 3, 4, 5, 6}
	s, perm, ok := Systematic(toInts(hamming, 7), 2)
	want := toInts(ParseAll("1000011", "0100101", "0010110", "0001111"), 7)
	if !ok || !reflect.DeepEqual(s, want) || !reflect.DeepEqual(perm, id) {
		t.Fatalf("got %v %v %v", s, perm, ok)
	}
	// the example of the text: the positions 1, 3, 5, 7, 2, 4, 6 of the code of A1, in this order
	g := toInts(ParseAll("1100100", "1010010", "0000111", "1001110"), 7)
	s, perm, ok = Systematic(g, 2)
	t.Log(s, perm, ok)
	if !ok || !reflect.DeepEqual(perm, []int{0, 1, 2, 4, 3, 5, 6}) {
		t.Fatalf("got %v %v %v", s, perm, ok)
	}
}

func TestCheckMatrix(t *testing.T) {
	rng := rand.New(rand.NewPCG(1, 0))
	for _, p := range []int{2, 3, 5, 7} {
		for range 200 {
			n := 2 + rng.IntN(6)
			k := 1 + rng.IntN(n-1)
			g := make([][]int, k)
			for i := range g {
				g[i] = make([]int, n)
				for j := range g[i] {
					g[i][j] = rng.IntN(p)
				}
			}
			h, ok := CheckMatrix(g, p)
			if !ok {
				continue
			}
			if len(h) != n-k {
				t.Fatalf("p=%d: %d checks for an [%d,%d] code", p, len(h), n, k)
			}
			for _, row := range g {
				for _, v := range Syndrome(h, row, p) {
					if v != 0 {
						t.Fatalf("p=%d g=%v h=%v", p, g, h)
					}
				}
			}
			if _, _, ok := Systematic(h, p); !ok {
				t.Fatalf("p=%d: dependent checks %v", p, h)
			}
		}
	}
	if _, _, ok := Systematic([][]int{{1, 2, 0}, {2, 1, 0}}, 3); ok {
		t.Fatal("dependent rows accepted")
	}
}

func TestTetracode(t *testing.T) {
	g := [][]int{{1, 0, 1, 1}, {0, 1, 1, 2}}
	words := Words(g, 3)
	counts := map[int]int{}
	for _, w := range words {
		k := 0
		for _, v := range w {
			if v != 0 {
				k++
			}
		}
		counts[k]++
		if s := Syndrome(g, w, 3); s[0] != 0 || s[1] != 0 {
			t.Fatalf("%v is not in the dual", w)
		}
	}
	if len(words) != 9 || counts[0] != 1 || counts[3] != 8 {
		t.Fatalf("weights %v", counts)
	}
	h, _ := CheckMatrix(g, 3)
	if !reflect.DeepEqual(h, [][]int{{2, 2, 1, 0}, {2, 1, 0, 1}}) {
		t.Fatalf("h = %v", h)
	}
	if s := Syndrome(h, []int{1, 1, 2, 2}, 3); !reflect.DeepEqual(s, []int{0, 2}) {
		t.Fatalf("syndrome %v", s)
	}
}

func TestHammingCode(t *testing.T) {
	if MinWeight(hamming) != 3 {
		t.Fatal("d is not 3")
	}
	if got := Reduce(BinaryCheck(hamming, 7)); !reflect.DeepEqual(got, Reduce(hammingCheck)) {
		t.Fatalf("check matrix %v", got)
	}
	leader := SyndromeTable(hammingCheck, 7)
	for _, c := range Codewords(hamming) {
		for i := range 7 {
			if got := Decode(hammingCheck, leader, c^1<<i); got != c {
				t.Fatalf("%s with an error at %d gives %s", Format(c, 7), i+1, Format(got, 7))
			}
		}
	}
	y := Parse("0110111")
	if BinarySyndrome(hammingCheck, y) != 5 || Decode(hammingCheck, leader, y) != Parse("0110011") {
		t.Fatal("the run of A1 fails")
	}
	if n := len(Automorphisms(hamming, 7)); n != 168 {
		t.Fatalf("the group has order %d", n)
	}
	sets := 0
	for w := range WordsOfWeight(7, 4) {
		var set []int
		for j := range 7 {
			if w>>j&1 == 1 {
				set = append(set, j)
			}
		}
		if _, ok := Agree(hamming, 0, set); ok {
			sets++
		}
	}
	if sets != 28 {
		t.Fatalf("%d information sets", sets)
	}
}

func TestExtended(t *testing.T) {
	counts := map[int]int{}
	for _, c := range Codewords(extended) {
		counts[bits.OnesCount64(c)]++
		if BinarySyndrome(extended, c) != 0 {
			t.Fatal("not self-dual")
		}
	}
	if !reflect.DeepEqual(counts, map[int]int{0: 1, 4: 14, 8: 1}) {
		t.Fatalf("weights %v", counts)
	}
	if n := len(Automorphisms(extended, 8)); n != 1344 {
		t.Fatalf("the group has order %d", n)
	}
}

func TestCounts(t *testing.T) {
	if n := CountCodes(6); n != 1395 || GaussianBinomial(6, 3, 2).Int64() != 1395 {
		t.Fatalf("%d binary [6,3] codes", n)
	}
	if GaussianBinomial(4, 2, 2).Int64() != 35 || GaussianBinomial(4, 2, 3).Int64() != 130 {
		t.Fatal("[4,2] codes")
	}
	// each nonzero word of length 6 lies in the same number of [6,3] codes
	with := map[uint64]int{}
	seen := map[[3]uint64]bool{}
	for a := uint64(1); a < 64; a++ {
		for b := a + 1; b < 64; b++ {
			for c := b + 1; c < 64; c++ {
				m := Reduce([]uint64{a, b, c})
				if len(m) != 3 || seen[[3]uint64(m)] {
					continue
				}
				seen[[3]uint64(m)] = true
				for _, w := range Codewords(m) {
					with[w]++
				}
			}
		}
	}
	for w := uint64(1); w < 64; w++ {
		if with[w] != 155 {
			t.Fatalf("%s lies in %d codes", Format(w, 6), with[w])
		}
	}
}

func TestStandardArrayFive(t *testing.T) {
	arr := StandardArray(ParseAll("10110", "01011"), 5)
	for _, row := range arr {
		line := ""
		for _, w := range row {
			line += Format(w, 5) + " "
		}
		t.Log(line)
	}
	if len(arr) != 8 || bits.OnesCount64(arr[5][0]) != 1 || bits.OnesCount64(arr[6][0]) != 2 {
		t.Fatal("wrong leaders")
	}
}

// TestSixThree is the Compute exercise: all 64 words, by the array, by the table and by search.
func TestSixThree(t *testing.T) {
	g := ParseAll("100011", "010101", "001110")
	words := Codewords(g)
	h := BinaryCheck(g, 6)
	leader := SyndromeTable(h, 6)
	all, unique, ties := 0, 0, 0
	for _, row := range StandardArray(g, 6) {
		t.Log(Format(row[0], 6), bits.OnesCount64(row[0]), Format(BinarySyndrome(h, row[0]), 3))
		for i, y := range row {
			all++
			near := Nearest(words, y)
			got := Decode(h, leader, y)
			if got != words[i] || !slices.Contains(near, got) {
				t.Fatalf("%s decodes to %s", Format(y, 6), Format(got, 6))
			}
			if len(near) == 1 {
				unique++
			} else if len(near) == 3 {
				ties++
			}
		}
	}
	if MinWeight(g) != 3 || all != 64 || unique != 56 || ties != 8 {
		t.Fatal(all, unique, ties)
	}
}

func TestISD(t *testing.T) {
	rng := rand.New(rand.NewPCG(1, 0))
	const n, k, e = 60, 20, 5
	g := make([]uint64, k)
	for len(Reduce(g)) < k {
		for i := range g {
			g[i] = rng.Uint64N(1 << n)
		}
	}
	if d := MinWeight(g); d < 2*e+1 {
		t.Fatalf("d = %d", d)
	} else {
		t.Logf("d = %d", d)
	}
	sum := 0
	const runs = 1000
	for range runs {
		c := Encode(g, rng.Uint64N(1<<k))
		var z uint64
		for _, i := range rng.Perm(n)[:e] {
			z |= 1 << i
		}
		got, guesses, ok := ISD(g, n, c^z, e, 1_000_000, rng)
		if !ok || got != c {
			t.Fatal("wrong codeword")
		}
		sum += guesses
	}
	info := 0
	const samples = 100000
	for range samples {
		if _, ok := Agree(g, 0, rng.Perm(n)[:k]); ok {
			info++
		}
	}
	mean := float64(sum) / runs
	p := GuessProbability(n, k, e) * float64(info) / samples
	t.Logf("free %.5f info %.4f 1/p = %.2f, mean %.2f", GuessProbability(n, k, e), float64(info)/samples, 1/p, mean)
	if math.Abs(mean*p-1) > 0.15 {
		t.Fatalf("mean %.2f, expected %.2f", mean, 1/p)
	}
	for _, e := range []int{1, 2, 5, 10, 15, 20} {
		t.Logf("n=100 k=50 e=%d: %.3g", e, GuessProbability(100, 50, e))
	}
}
