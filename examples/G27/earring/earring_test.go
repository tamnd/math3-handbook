package earring

import (
	"slices"
	"testing"
)

func TestReduce(t *testing.T) {
	w := Word{1, 2, -2, -1, 3}
	if got := Reduce(w); !slices.Equal(got, Word{3}) {
		t.Errorf("Reduce(%v) = %v, want a3", w, got)
	}
	if got := Concat(Word{1, 2}, Inverse(Word{1, 2})); len(got) != 0 {
		t.Errorf("w w^{-1} = %v, want 1", got)
	}
}

// The images of the commutator loop c of sec:anrs-earring form an element of the inverse limit: for n up to 8 the
// image in F_{n+1}, with a_{n+1} deleted, is the image in F_n.
func TestCommutatorLoopInverseSystem(t *testing.T) {
	for n := 1; n <= 8; n++ {
		if got, want := Truncate(CommutatorLoopImage(n+1), n), CommutatorLoopImage(n); !slices.Equal(got, want) {
			t.Errorf("n = %d: image of F_%d word is %v, want %v", n, n+1, got, want)
		}
	}
}

// The image of c in F_n is reduced of length 2n for n >= 2, and trivial for n = 1. The text of sec:anrs-earring and
// exr:anrs-earring-words quote these lengths.
func TestCommutatorLoopLengths(t *testing.T) {
	if w := CommutatorLoopImage(1); len(w) != 0 {
		t.Errorf("image in F_1 is %v, want 1", w)
	}
	for n := 2; n <= 8; n++ {
		w := CommutatorLoopImage(n)
		if !IsReduced(w) || len(w) != 2*n {
			t.Errorf("n = %d: image %v has length %d, want a reduced word of length %d", n, w, len(w), 2*n)
		}
	}
	if got, want := CommutatorLoopImage(3).String(), "a1 a2 A1 a3 A2 A3"; got != want {
		t.Errorf("image in F_3 is %s, want %s", got, want)
	}
}

// The loops l_S of prop:anrs-earring-uncountable for the even numbers and for the odd numbers have images that differ
// already in F_1: the odd loop gives a_1 and the even loop gives 1.
func TestSubsetLoops(t *testing.T) {
	even := func(k int) bool { return k%2 == 0 }
	odd := func(k int) bool { return k%2 == 1 }
	for n := 1; n <= 8; n++ {
		for _, s := range []func(int) bool{even, odd} {
			if got, want := Truncate(SubsetLoopImage(s, n+1), n), SubsetLoopImage(s, n); !slices.Equal(got, want) {
				t.Errorf("n = %d: %v, want %v", n, got, want)
			}
		}
	}
	if got := SubsetLoopImage(even, 1); len(got) != 0 {
		t.Errorf("even loop in F_1 is %v, want 1", got)
	}
	if got, want := SubsetLoopImage(odd, 1), (Word{1}); !slices.Equal(got, want) {
		t.Errorf("odd loop in F_1 is %v, want %v", got, want)
	}
	for n := 1; n <= 8; n++ {
		if a, b := SubsetLoopImage(even, n), SubsetLoopImage(odd, n); slices.Equal(a, b) {
			t.Errorf("even and odd loops agree in F_%d: %v", n, a)
		}
	}
}
