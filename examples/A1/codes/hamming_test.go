package codes

import "testing"

// Each of the 16 code words has syndrome 0, and each single error is
// found and corrected.
func TestEveryError(t *testing.T) {
	for n := 0; n < 16; n++ {
		d := [4]uint8{uint8(n & 1), uint8(n >> 1 & 1), uint8(n >> 2 & 1), uint8(n >> 3 & 1)}
		w := Encode(d)
		if Syndrome(w) != 0 {
			t.Fatalf("Encode(%v) = %v has syndrome %d", d, w, Syndrome(w))
		}
		if Correct(w) != d {
			t.Fatalf("Correct(%v) changed the data", w)
		}
		for i := 0; i < 7; i++ {
			e := w
			e[i] ^= 1
			if Syndrome(e) != i+1 {
				t.Fatalf("an error at place %d gives syndrome %d", i+1, Syndrome(e))
			}
			if Correct(e) != d {
				t.Fatalf("an error at place %d is not corrected", i+1)
			}
		}
	}
}

// The sum of two code words is a code word: the code is a subspace.
func TestSubspace(t *testing.T) {
	for a := 0; a < 16; a++ {
		for b := 0; b < 16; b++ {
			u := Encode([4]uint8{uint8(a & 1), uint8(a >> 1 & 1), uint8(a >> 2 & 1), uint8(a >> 3 & 1)})
			v := Encode([4]uint8{uint8(b & 1), uint8(b >> 1 & 1), uint8(b >> 2 & 1), uint8(b >> 3 & 1)})
			var s Word
			for i := range s {
				s[i] = (u[i] + v[i]) % 2
			}
			if Syndrome(s) != 0 {
				t.Fatalf("%v + %v = %v is not a code word", u, v, s)
			}
		}
	}
}

// The example of Section 4.7.
func TestExample(t *testing.T) {
	w := Encode([4]uint8{1, 0, 1, 1})
	if w != (Word{0, 1, 1, 0, 0, 1, 1}) {
		t.Fatalf("Encode(1011) = %v", w)
	}
	w[4] ^= 1
	if Syndrome(w) != 5 {
		t.Fatalf("syndrome %d", Syndrome(w))
	}
}
