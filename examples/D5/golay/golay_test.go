package golay

import (
	"math/bits"
	"reflect"
	"slices"
	"testing"
)

// at turns the list weight, count, weight, count, ... into a weight distribution of length n+1.
func at(n int, pairs ...int) []int {
	out := make([]int, n+1)
	for i := 0; i < len(pairs); i += 2 {
		out[pairs[i]] = pairs[i+1]
	}
	return out
}

func ints(rows []uint64, n int) [][]int {
	out := make([][]int, len(rows))
	for i, r := range rows {
		out[i] = make([]int, n)
		for j := range n {
			out[i][j] = int(r >> j & 1)
		}
	}
	return out
}

func power(p, k int) int {
	v := 1
	for range k {
		v *= p
	}
	return v
}

// word returns the word of length n whose letters are the digits of x in base p.
func word(x, n, p int) []int {
	w := make([]int, n)
	for i := range w {
		w[i] = x % p
		x /= p
	}
	return w
}

func weight(w []int) int {
	n := 0
	for _, a := range w {
		if a != 0 {
			n++
		}
	}
	return n
}

func zero(w []int) bool { return weight(w) == 0 }

func dot(x, y []int, p int) int {
	s := 0
	for i := range x {
		s += x[i] * y[i]
	}
	return s % p
}

func TestHammingCheck(t *testing.T) {
	want := [][]int{{1, 0, 1, 0, 1, 0, 1}, {0, 1, 1, 0, 0, 1, 1}, {0, 0, 0, 1, 1, 1, 1}}
	if h := HammingCheck(2, 3); !reflect.DeepEqual(h, want) {
		t.Fatalf("the matrix of A1: got %v", h)
	}
	if h := HammingCheck(3, 2); !reflect.DeepEqual(h, [][]int{{1, 0, 1, 2}, {0, 1, 1, 1}}) {
		t.Fatalf("Ham(2,3): got %v", h)
	}
	for _, c := range [][3]int{{2, 2, 3}, {2, 3, 7}, {2, 6, 63}, {3, 2, 4}, {3, 3, 13}, {5, 2, 6}, {5, 3, 31}, {7, 2, 8}} {
		p, r, n := c[0], c[1], c[2]
		h := HammingCheck(p, r)
		if len(h[0]) != n || HammingLength(p, r) != n {
			t.Fatalf("p=%d r=%d: length %d", p, r, len(h[0]))
		}
		// each nonzero vector is a*h_j for one pair (j, a), and HammingError finds the pair
		seen := map[[2]int]bool{}
		for x := 1; x < power(p, r); x++ {
			s := word(x, r, p)
			j, a := HammingError(s, p)
			for i := range s {
				if s[i] != a*h[i][j-1]%p {
					t.Fatalf("p=%d s=%v: j=%d a=%d", p, s, j, a)
				}
			}
			seen[[2]int{j, a}] = true
		}
		if len(seen) != n*(p-1) {
			t.Fatalf("p=%d r=%d: %d pairs", p, r, len(seen))
		}
	}
}

// Every word of the space is within distance 1 of its decoded word, and that word is a codeword.
func TestHammingPerfect(t *testing.T) {
	for _, c := range [][2]int{{2, 2}, {2, 3}, {2, 4}, {3, 2}, {5, 2}, {3, 3}} {
		p, r := c[0], c[1]
		h := HammingCheck(p, r)
		n := len(h[0])
		size := min(power(p, n), 200000)
		codewords := 0
		for x := range size {
			y := word(x, n, p)
			d := HammingDecode(h, y, p)
			if !zero(Syndrome(h, d, p)) {
				t.Fatalf("p=%d r=%d y=%v: %v is not a codeword", p, r, y, d)
			}
			diff := 0
			for i := range d {
				if d[i] != y[i] {
					diff++
				}
			}
			if diff > 1 {
				t.Fatalf("p=%d r=%d y=%v: distance %d", p, r, y, diff)
			}
			if diff == 0 {
				codewords++
			}
		}
		if size == power(p, n) && codewords != power(p, n-r) {
			t.Fatalf("p=%d r=%d: %d codewords", p, r, codewords)
		}
	}
}

func TestExamplesOfTheText(t *testing.T) {
	if j, a := HammingError([]int{2, 0, 2}, 3); j != 6 || a != 2 {
		t.Fatalf("s=202: j=%d a=%d", j, a)
	}
	h := HammingCheck(3, 2)
	if s := Syndrome(h, []int{1, 1, 1, 1}, 3); !reflect.DeepEqual(s, []int{1, 0}) {
		t.Fatalf("syndrome of 1111: %v", s)
	}
	if c := HammingDecode(h, []int{1, 1, 1, 1}, 3); !reflect.DeepEqual(c, []int{0, 1, 1, 1}) {
		t.Fatalf("1111 decodes to %v", c)
	}
}

func TestSimplex(t *testing.T) {
	for _, c := range [][2]int{{2, 2}, {2, 3}, {2, 4}, {2, 7}, {3, 2}, {3, 3}, {5, 2}, {5, 3}} {
		p, r := c[0], c[1]
		w := Weights(HammingCheck(p, r), p)
		n := HammingLength(p, r)
		if !reflect.DeepEqual(w, at(n, 0, 1, power(p, r-1), power(p, r)-1)) {
			t.Fatalf("p=%d r=%d: %v", p, r, w)
		}
	}
}

func TestGolay24(t *testing.T) {
	g := Golay24()
	rowWeights := map[int]int{}
	for i, x := range g {
		rowWeights[bits.OnesCount64(x)]++
		for _, y := range g[i:] {
			if bits.OnesCount64(x&y)%2 != 0 {
				t.Fatal("two rows are not orthogonal")
			}
		}
	}
	if !reflect.DeepEqual(rowWeights, map[int]int{8: 11, 12: 1}) {
		t.Fatalf("row weights %v", rowWeights)
	}
	if w := BinaryWeights(g, 24); !reflect.DeepEqual(w, at(24, 0, 1, 8, 759, 12, 2576, 16, 759, 24, 1)) {
		t.Fatalf("weights %v", w)
	}
	// the rows of [B^T | I] are codewords: they are orthogonal to all rows of [I | B]
	for j := range 12 {
		row := uint64(1) << (12 + j)
		for i := range 12 {
			row |= g[i] >> (12 + j) & 1 << i
		}
		for _, x := range g {
			if bits.OnesCount64(row&x)%2 != 0 {
				t.Fatalf("row %d of [B^T | I] is not in the code", j)
			}
		}
	}
}

func TestGolay23(t *testing.T) {
	want := at(23, 0, 1, 7, 253, 8, 506, 11, 1288, 12, 1288, 15, 506, 16, 253, 23, 1)
	if w := BinaryWeights(Golay23(), 23); !reflect.DeepEqual(w, want) {
		t.Fatalf("weights %v", w)
	}
	// deleting any other position gives the same weights
	for j := 1; j <= 24; j++ {
		if w := Weights(Puncture(ints(Golay24(), 24), j), 2); !reflect.DeepEqual(w, want) {
			t.Fatalf("position %d: %v", j, w)
		}
	}
	// perfect: the 2048 errors of weight at most 3 have all different syndromes
	g := Golay23()
	h := make([]uint64, 11) // rows of [A^T | I] for g = [I | A]
	for j := range h {
		h[j] = 1 << (12 + j)
		for i := range 12 {
			h[j] |= g[i] >> (12 + j) & 1 << i
		}
	}
	seen := map[int]bool{}
	errors := 0
	for a := range uint(24) {
		for b := range a + 1 {
			for c := range b + 1 {
				if (a == b && a > 0) || (b == c && b > 0) {
					continue
				}
				e := (1<<a | 1<<b | 1<<c) >> 1 // the value 0 of an index stands for no error
				s := 0
				for i, row := range h {
					s |= bits.OnesCount64(row&uint64(e)) % 2 << i
				}
				seen[s] = true
				errors++
			}
		}
	}
	if errors != 2048 || len(seen) != 2048 {
		t.Fatalf("%d errors, %d syndromes", errors, len(seen))
	}
}

func TestTernary(t *testing.T) {
	g := Golay12()
	rows := []string{"011111", "101221", "110122", "121012", "122101", "112210"}
	for i, r := range rows {
		for j := range r {
			if g[i][6+j] != int(r[j]-'0') {
				t.Fatalf("row %d of S is %v", i, g[i][6:])
			}
		}
		for _, y := range g {
			if dot(g[i], y, 3) != 0 {
				t.Fatal("two rows are not orthogonal")
			}
		}
	}
	if w := Weights(g, 3); !reflect.DeepEqual(w, at(12, 0, 1, 6, 264, 9, 440, 12, 24)) {
		t.Fatalf("weights %v", w)
	}
	for j := 1; j <= 12; j++ {
		w := Weights(Puncture(g, j), 3)
		if !reflect.DeepEqual(w, at(11, 0, 1, 5, 132, 6, 132, 8, 330, 9, 110, 11, 24)) {
			t.Fatalf("position %d: %v", j, w)
		}
	}
	// a sum check on the punctured code does not always give distance 6
	w := Weights(Extend(Puncture(g, 12), 3), 3)
	t.Logf("sum check on the [11,6,5] code: %v", w)
	if !slices.Equal(w[:5], []int{1, 0, 0, 0, 0}) || w[5] == 0 {
		t.Fatal("the text says that this extension has distance 5")
	}
}

func TestModify(t *testing.T) {
	simplex := HammingCheck(2, 3)
	hamming := [][]int{{1, 1, 1, 0, 0, 0, 0}, {1, 0, 0, 1, 1, 0, 0}, {0, 1, 0, 1, 0, 1, 0}, {1, 1, 0, 1, 0, 0, 1}}
	for _, row := range hamming {
		if !zero(Syndrome(simplex, row, 2)) {
			t.Fatal("not a codeword")
		}
	}
	if w := Weights(Extend(hamming, 2), 2); !reflect.DeepEqual(w, at(8, 0, 1, 4, 14, 8, 1)) {
		t.Fatalf("extended: %v", w)
	}
	if w := Weights(Puncture(hamming, 7), 2); w[1] != 0 || w[2] != 3 {
		t.Fatalf("punctured: %v", w)
	}
	if w := Weights(Shorten(hamming, 7, 2), 2); !reflect.DeepEqual(w, at(6, 0, 1, 3, 4, 4, 3)) {
		t.Fatalf("shortened: %v", w)
	}
	// the tetracode has d = 3, and the sum check adds only zeros
	tetra := [][]int{{1, 0, 1, 1}, {0, 1, 1, 2}}
	if w := Weights(Extend(tetra, 3), 3); w[3] == 0 {
		t.Fatalf("extended tetracode: %v", w)
	}
}

// The hat game of the exercises: 7 players win for all colourings that are not codewords.
func TestHats(t *testing.T) {
	win := 0
	for x := range 128 {
		s := 0
		for j := 1; j <= 7; j++ {
			if x>>(j-1)&1 == 1 {
				s ^= j
			}
		}
		right, wrong := 0, 0
		for j := 1; j <= 7; j++ {
			hat := x >> (j - 1) & 1
			rest := s
			if hat == 1 {
				rest ^= j
			}
			switch rest { // the syndrome if the own hat is 0
			case 0: // hat 0 would give a codeword: say 1
				if hat == 1 {
					right++
				} else {
					wrong++
				}
			case j: // hat 1 would give a codeword: say 0
				if hat == 0 {
					right++
				} else {
					wrong++
				}
			}
		}
		if right > 0 && wrong == 0 {
			win++
		}
	}
	if win != 112 {
		t.Fatalf("%d of 128", win)
	}
}
