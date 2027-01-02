package cantor

import "testing"

// The worked example of exercise exr:indd-cantor-compute: w = 010011 gives [170/729, 171/729], its even letters give 001
// with [2/27, 3/27], and its odd letters give 101 with [20/27, 21/27].
func TestExample(t *testing.T) {
	if lo, hi, den := Interval("010011"); lo != 170 || hi != 171 || den != 729 {
		t.Errorf("Interval(010011) = %d, %d, %d", lo, hi, den)
	}
	x, y := Split("010011")
	if x != "001" || y != "101" {
		t.Fatalf("Split(010011) = %q, %q", x, y)
	}
	if lo, hi, den := Interval(x); lo != 2 || hi != 3 || den != 27 {
		t.Errorf("Interval(001) = %d, %d, %d", lo, hi, den)
	}
	if lo, hi, den := Interval(y); lo != 20 || hi != 21 || den != 27 {
		t.Errorf("Interval(101) = %d, %d, %d", lo, hi, den)
	}
	if lo, hi, den := Interval(""); lo != 0 || hi != 1 || den != 1 {
		t.Errorf("Interval of the empty word = %d, %d, %d", lo, hi, den)
	}
}

// Merge inverts Split on the 4096 words of length 12, Split is injective there, and Split inverts Merge on the
// pairs of words of length 6. So alpha maps the cover of level 12 one to one onto the products of covers of level 6.
func TestSplitMerge(t *testing.T) {
	seen := make(map[[2]Word]bool)
	for _, w := range Cover(12) {
		x, y := Split(w)
		if len(x) != 6 || len(y) != 6 {
			t.Fatalf("Split(%s) = %q, %q", w, x, y)
		}
		if Merge(x, y) != w {
			t.Fatalf("Merge(Split(%s)) = %s", w, Merge(x, y))
		}
		if seen[[2]Word{x, y}] {
			t.Fatalf("Split is not injective at %s", w)
		}
		seen[[2]Word{x, y}] = true
	}
	if len(seen) != 4096 {
		t.Errorf("%d images, want 4096", len(seen))
	}
	six := Cover(6)
	for _, x := range six {
		for _, y := range six {
			a, b := Split(Merge(x, y))
			if a != x || b != y {
				t.Fatalf("Split(Merge(%s, %s)) = %s, %s", x, y, a, b)
			}
		}
	}
	// Odd length: the first word has one letter more.
	if w := Merge("011", "10"); w != "01101" {
		t.Errorf("Merge(011, 10) = %s", w)
	}
	if x, y := Split("01101"); x != "011" || y != "10" {
		t.Errorf("Split(01101) = %s, %s", x, y)
	}
}

// The intervals nest: the interval of a word lies in the interval of each prefix.
func TestNesting(t *testing.T) {
	for L := 1; L <= 10; L++ {
		for _, w := range Cover(L) {
			lo, hi, den := Interval(w)
			plo, phi, pden := Interval(w[:L-1])
			if den != 3*pden || lo < 3*plo || hi > 3*phi {
				t.Fatalf("%s: [%d, %d]/%d is not in [%d, %d]/%d", w, lo, hi, den, plo, phi, pden)
			}
		}
	}
}

// Cover(6) has 64 words in increasing order, their intervals are disjoint and increasing, and the total length is
// 64/729 = (2/3)^6.
func TestCover(t *testing.T) {
	ws := Cover(6)
	if len(ws) != 64 {
		t.Fatalf("Cover(6) has %d words", len(ws))
	}
	var total int64
	prevHi := int64(-1)
	for i, w := range ws {
		if i > 0 && ws[i-1] >= w {
			t.Fatalf("Cover(6) is not in order at %d", i)
		}
		lo, hi, den := Interval(w)
		if den != 729 {
			t.Fatalf("den = %d", den)
		}
		if lo <= prevHi {
			t.Fatalf("%s: interval [%d, %d] meets the one before", w, lo, hi)
		}
		prevHi = hi
		total += hi - lo
	}
	if total != 64 {
		t.Errorf("total length %d/729, want 64/729", total)
	}
	if got := Cover(0); len(got) != 1 || got[0] != "" {
		t.Errorf("Cover(0) = %q", got)
	}
}

func mustPanic(t *testing.T, name string, f func()) {
	t.Helper()
	defer func() {
		if recover() == nil {
			t.Errorf("%s did not panic", name)
		}
	}()
	f()
}

func TestPanics(t *testing.T) {
	mustPanic(t, "Interval(012)", func() { Interval("012") })
	mustPanic(t, "Split(ab)", func() { Split("ab") })
	mustPanic(t, "Merge(0, 011)", func() { Merge("0", "011") })
	mustPanic(t, "Cover(-1)", func() { Cover(-1) })
}
