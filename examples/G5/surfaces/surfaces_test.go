package surfaces

import (
	"fmt"
	"testing"
)

// TestWord checks alg:cw-word on the words of Section 5.5.
func TestWord(t *testing.T) {
	cases := []struct {
		w        string
		v, chi   int
		orient   bool
		name     string
		classes0 []int
	}{
		{"abAB", 1, 0, true, "M_1", []int{0, 0, 0, 0}},
		{"abab", 2, 1, false, "N_1", []int{0, 1, 0, 1}},
		{"abaB", 1, 0, false, "N_2", nil},
		{"aabb", 1, 0, false, "N_2", nil},
		{"aA", 2, 2, true, "S^2", []int{0, 1}},
		{"aa", 1, 1, false, "N_1", nil},
		{"abcABC", 2, 0, true, "M_1", nil},
		{"abcabc", 3, 1, false, "N_1", nil},
		{"abABcc", 1, -1, false, "N_3", nil},
		{"abABcdCD", 1, -2, true, "M_2", nil},
	}
	for _, c := range cases {
		w := MustParse(c.w)
		if w.Vertices() != c.v || w.Euler() != c.chi || w.Orientable() != c.orient {
			t.Errorf("%s: V=%d chi=%d orientable=%v", c.w, w.Vertices(), w.Euler(), w.Orientable())
		}
		if got := w.Classify().String(); got != c.name {
			t.Errorf("%s: %s, want %s", c.w, got, c.name)
		}
		if c.classes0 != nil && fmt.Sprint(w.Classes()) != fmt.Sprint(c.classes0) {
			t.Errorf("%s: classes %v", c.w, w.Classes())
		}
	}
	for _, s := range []string{"a", "ab", "aab", "a1"} {
		if _, err := Parse(s); err == nil {
			t.Errorf("Parse accepted %q", s)
		}
	}
}

// TestMoves checks the moves of lem:cw-twisted and lem:cw-moves on the
// examples of the text.
func TestMoves(t *testing.T) {
	if got := Twisted(MustParse("abaB"), 1).String(); got != "ccbb" {
		t.Errorf("Twisted(abaB) = %s", got)
	}
	if got := Twisted(MustParse("xabxba"), 24).String(); got != "yyabAB" {
		t.Errorf("Twisted(xabxba) = %s", got)
	}
	if got, _ := Cancel(MustParse("aAbcBC")); got.String() != "bcBC" {
		t.Errorf("Cancel = %s", got)
	}
	// a P b Q A R B S with P = c, Q = d, R = e, S = f: the letters are
	// a, b, c, ... so the new letters are the next two.
	w := MustParse("acbdAeBfCDEF")
	if got := Handle(w, 0, 2).String(); got != "ghGHedcfCDEF" {
		t.Errorf("Handle = %s", got)
	}
}

// TestThreeCrosscaps follows prop:cw-three-crosscaps step by step.
func TestThreeCrosscaps(t *testing.T) {
	w := MustParse("cabcba")
	w = Twisted(w, 1)
	if w.String() != "ddbcbC" {
		t.Errorf("step 1: %s", w)
	}
	for _, x := range []int{2, 3} {
		w = Twisted(w, x)
	}
	if !IsNormal(w) || w.Classify().String() != "N_3" {
		t.Errorf("three cross-caps: %s", w)
	}
	if nf, _ := NormalForm(MustParse("abABcc")); nf.String() != "aabbcc" {
		t.Errorf("NormalForm(abABcc) = %s", nf)
	}
}

// TestFivePairs runs words with 5 pairs that need a handle move and the
// mixed moves of step 5, as in exr:cw-step-four.
func TestFivePairs(t *testing.T) {
	for _, c := range []struct {
		word, nf string
		moves    []string
	}{
		{"xxabcdABCD", "aabbccddee", []string{"handle", "mixed"}},
		{"xxabABcdCDee", "aabbccddeeff", []string{"mixed"}},
	} {
		w := MustParse(c.word)
		nf, steps := NormalForm(w)
		if nf.String() != c.nf || nf.Classify() != w.Classify() {
			t.Errorf("NormalForm(%s) = %s, want %s", c.word, nf, c.nf)
		}
		seen := map[string]bool{}
		for _, s := range steps {
			seen[s.Move] = true
		}
		for _, m := range c.moves {
			if !seen[m] {
				t.Errorf("NormalForm(%s) uses no %s move", c.word, m)
			}
		}
	}
}

// TestVertexMove checks that a vertex move keeps the surface and moves one
// corner from one class to the other.
func TestVertexMove(t *testing.T) {
	for n := 2; n <= 4; n++ {
		for _, w := range Words(n) {
			if _, ok := Cancel(w); ok || w.Vertices() == 1 {
				continue
			}
			cls := w.Classes()
			k := len(w)
			for i := 0; i < k; i++ {
				if cls[i] == cls[(i+1)%k] {
					continue
				}
				v := VertexMove(w, i)
				if v.Classify() != w.Classify() || len(v) != k || v.Vertices() != w.Vertices() {
					t.Fatalf("VertexMove(%s, %d) = %s", w, i, v)
				}
				p := 0
				for _, c := range cls {
					if c == cls[i] {
						p++
					}
				}
				sizes := map[int]int{}
				for _, c := range v.Classes() {
					sizes[c]++
				}
				found := false
				for _, s := range sizes {
					if s == p-1 {
						found = true
					}
				}
				if !found {
					t.Fatalf("VertexMove(%s, %d) = %s: no class with %d corners", w, i, v, p-1)
				}
			}
		}
	}
}

// TestNormalForm runs alg:cw-normal-form on all words with at most 4 pairs.
func TestNormalForm(t *testing.T) {
	for n := 1; n <= 4; n++ {
		for _, w := range Words(n) {
			nf, steps := NormalForm(w)
			if !IsNormal(nf) || nf.Classify() != w.Classify() {
				t.Fatalf("NormalForm(%s) = %s", w, nf)
			}
			for _, s := range steps {
				if s.Word.Classify() != w.Classify() {
					t.Fatalf("NormalForm(%s): %s gives %s", w, s.Move, s.Word)
				}
			}
		}
	}
}

// TestCount checks the table of the compute exercise exr:cw-compute-words.
func TestCount(t *testing.T) {
	want := map[int]string{
		1: "map[N_1:1 S^2:1]",
		2: "map[M_1:1 N_1:5 N_2:4 S^2:2]",
		3: "map[M_1:10 N_1:22 N_2:42 N_3:41 S^2:5]",
		4: "map[M_1:70 M_2:21 N_1:93 N_2:304 N_3:690 N_4:488 S^2:14]",
	}
	for n := 1; n <= 4; n++ {
		count := map[string]int{}
		for _, w := range Words(n) {
			count[w.Classify().String()]++
		}
		if got := fmt.Sprint(count); got != want[n] {
			t.Errorf("n = %d: %s", n, got)
		}
	}
}

func ExampleNormalForm() {
	nf, steps := NormalForm(MustParse("abaB"))
	for _, s := range steps {
		fmt.Println(s.Move, s.Word)
	}
	fmt.Println(nf, nf.Classify())
	// Output:
	// twisted ccbb
	// aabb N_2
}
