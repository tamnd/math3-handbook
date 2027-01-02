package finiteplanes

import (
	"maps"
	"slices"
	"testing"
)

// TestPlanes checks that the planes over the small fields and the cyclic planes of Section 5.6 are planes.
func TestPlanes(t *testing.T) {
	for _, q := range []int{2, 3, 4, 5, 7, 8, 9} {
		if !NewPG(q).IsPlane() {
			t.Errorf("the plane over the field with %d elements is not a plane", q)
		}
	}
	for _, d := range [][]int{{0, 1, 3}, {0, 1, 3, 9}, {0, 1, 4, 14, 16}} {
		if !Cyclic(d).IsPlane() {
			t.Errorf("the cyclic plane of %v is not a plane", d)
		}
	}
}

// TestDeterminant checks the determinants of the incidence matrices of orders 2 and 3 (Section 5.2).
func TestDeterminant(t *testing.T) {
	for _, c := range []struct{ q, det int64 }{{2, 24}, {3, 2916}} {
		d := Det(NewPG(int(c.q)).Matrix())
		d.Abs(d)
		if d.Int64() != c.det {
			t.Errorf("order %d: |det A| = %v, want %d", c.q, d, c.det)
		}
	}
}

// TestBruckRyser checks the orders that the theorem of Bruck and Ryser excludes (Section 5.3).
func TestBruckRyser(t *testing.T) {
	if got, want := BruckRyserExcluded(40), []int{6, 14, 21, 22, 30, 33, 38}; !slices.Equal(got, want) {
		t.Errorf("excluded up to 40: %v, want %v", got, want)
	}
	if got, want := BruckRyserExcluded(60), []int{6, 14, 21, 22, 30, 33, 38, 42, 46, 54, 57}; !slices.Equal(got, want) {
		t.Errorf("excluded up to 60: %v, want %v", got, want)
	}
	for _, n := range []int{7, 23, 2026, 6} {
		s := FourSquares(n)
		if s[0]*s[0]+s[1]*s[1]+s[2]*s[2]+s[3]*s[3] != n {
			t.Errorf("FourSquares(%d) = %v", n, s)
		}
	}
	if _, _, ok := TwoSquares(6); ok {
		t.Error("6 is not a sum of two squares")
	}
}

// TestDifferenceSets checks the planar difference sets of small orders (Section 5.6).
func TestDifferenceSets(t *testing.T) {
	counts := map[int]int{2: 2, 3: 4, 4: 2, 5: 10, 6: 0, 7: 12}
	for n, c := range counts {
		ds := DifferenceSets(n)
		if len(ds) != c {
			t.Errorf("order %d: %d difference sets with 0 and 1, want %d", n, len(ds), c)
		}
		for _, d := range ds {
			if !IsDifferenceSet(d, n*n+n+1) {
				t.Errorf("order %d: %v is not a planar difference set", n, d)
			}
		}
	}
	if d := DifferenceSets(5); len(d) == 0 || !slices.Equal(d[0], []int{0, 1, 3, 8, 12, 18}) {
		t.Errorf("first planar difference set modulo 31: %v", d)
	}
	for _, q := range []int{2, 3, 4, 5, 7, 8, 9} {
		if d := Singer(q); !IsDifferenceSet(d, q*q+q+1) {
			t.Errorf("Singer(%d) = %v is not a planar difference set", q, d)
		}
	}
}

// TestMultipliers checks that no cyclic plane of order 6, 10, 12, 14 or 15 is fixed by a multiplier (Section 5.6).
func TestMultipliers(t *testing.T) {
	var sizes []int
	for _, o := range Orbits(111, 2) {
		sizes = append(sizes, len(o))
	}
	slices.Sort(sizes)
	if want := []int{1, 2, 36, 36, 36}; !slices.Equal(sizes, want) {
		t.Errorf("orbits of x -> 2x modulo 111: %v, want %v", sizes, want)
	}
	for _, c := range [][2]int{{6, 2}, {10, 2}, {12, 2}, {12, 3}, {14, 2}, {15, 3}} {
		sets, _ := FixedByMultiplier(c[0], c[1])
		if len(sets) != 0 {
			t.Errorf("order %d, multiplier %d: found %v", c[0], c[1], sets)
		}
	}
	if sets, _ := FixedByMultiplier(4, 2); len(sets) == 0 {
		t.Error("order 4: no difference set fixed by the multiplier 2")
	}
}

// TestRanks checks the ranks of the incidence matrices over small prime fields (Section 5.7).
func TestRanks(t *testing.T) {
	want := map[int][4]int{2: {4, 6, 7, 7}, 3: {12, 7, 13, 13}, 4: {10, 21, 20, 21}, 5: {30, 30, 16, 31}, 7: {56, 57, 57, 29}}
	for q, w := range want {
		a := NewPG(q).Matrix()
		for i, p := range []int{2, 3, 5, 7} {
			if r := RankMod(a, p); r != w[i] {
				t.Errorf("order %d: rank over the field with %d elements is %d, want %d", q, p, r, w[i])
			}
		}
	}
}

// TestOvals checks that each oval is a conic for q <= 5, counts the hyperovals and tests the lemma of tangents (Sections 5.4 and 5.5).
func TestOvals(t *testing.T) {
	ovals := map[int]int{2: 28, 3: 234, 4: 1008, 5: 3100}
	hyper := map[int]int{2: 7, 3: 0, 4: 168, 5: 0}
	for q, c := range ovals {
		g := NewPG(q)
		os := g.Arcs(q + 1)
		if len(os) != c {
			t.Errorf("q = %d: %d ovals, want %d", q, len(os), c)
		}
		for _, o := range os {
			if !g.IsConic(o) {
				t.Errorf("q = %d: the oval %v is not a conic", q, o)
				break
			}
		}
		if h := len(g.Arcs(q + 2)); h != hyper[q] {
			t.Errorf("q = %d: %d hyperovals, want %d", q, h, hyper[q])
		}
	}
	g := NewPG(5)
	for _, o := range g.Arcs(6) {
		for _, a := range o {
			for _, b := range o {
				for _, c := range o {
					if a != b && b != c && a != c && g.TangentProduct(o, a, b, c) != g.F.Neg[1] {
						t.Fatalf("the tangent lemma fails for %v", o)
					}
				}
			}
		}
	}
}

// TestConics checks the nucleus of the conic y^2 = xz and the conic through five points over the field with 7 elements.
func TestConics(t *testing.T) {
	for _, c := range []struct {
		q       int
		nucleus [3]int
	}{{4, [3]int{0, 1, 0}}, {8, [3]int{0, 1, 0}}} {
		g := NewPG(c.q)
		o := g.Zeros(Form{0, 1, 0, 0, g.F.Neg[1], 0})
		if nu := g.Nucleus(o); nu < 0 || g.Pts[nu] != c.nucleus {
			t.Errorf("q = %d: the nucleus is not %v", c.q, c.nucleus)
		}
	}
	g5 := NewPG(5)
	if nu := g5.Nucleus(g5.Zeros(Form{0, 1, 0, 0, g5.F.Neg[1], 0})); nu >= 0 {
		t.Error("q = 5: the conic has a nucleus")
	}
	g := NewPG(7)
	var pts []int
	for _, x := range [][3]int{{1, 0, 0}, {0, 1, 0}, {0, 0, 1}, {1, 1, 1}, {1, 2, 3}} {
		pts = append(pts, g.Index(x))
	}
	z := g.Zeros(g.FormThrough(pts))
	var got [][3]int
	for _, x := range z {
		got = append(got, g.Pts[x])
	}
	want := [][3]int{{0, 0, 1}, {0, 1, 0}, {1, 0, 0}, {1, 1, 1}, {1, 2, 3}, {1, 3, 2}, {1, 5, 6}, {1, 6, 5}}
	slices.SortFunc(got, func(a, b [3]int) int { return slices.Compare(a[:], b[:]) })
	if !slices.Equal(got, want) {
		t.Errorf("the conic through the five points: %v", got)
	}
}

// TestAbsolute counts the absolute points of the polarity x -> x and of the Hermitian polarity (Section 5.2).
func TestAbsolute(t *testing.T) {
	for _, q := range []int{2, 3, 4, 5, 8, 9} {
		if n, _ := NewPG(q).Absolute(1); n != q+1 {
			t.Errorf("q = %d: %d absolute points, want %d", q, n, q+1)
		}
	}
	for _, c := range [][2]int{{4, 2}, {9, 3}} {
		if n, _ := NewPG(c[0]).Absolute(c[1]); n != c[1]*c[1]*c[1]+1 {
			t.Errorf("q = %d: %d absolute points of the Hermitian polarity", c[0], n)
		}
	}
}

// TestCode checks the weights of the binary codes of the planes of orders 2 and 4 (Section 5.7).
func TestCode(t *testing.T) {
	g := NewPG(2)
	if got, want := Weights(g.Words(), 7), []int{1, 0, 0, 7, 7, 0, 0, 1}; !slices.Equal(got, want) {
		t.Errorf("order 2: weights %v, want %v", got, want)
	}
	g4 := NewPG(4)
	w := Weights(g4.Words(), 21)
	want := make([]int, 22)
	for i, c := range map[int]int{0: 1, 5: 21, 8: 210, 9: 280, 12: 280, 13: 210, 16: 21, 21: 1} {
		want[i] = c
	}
	if !slices.Equal(w, want) {
		t.Errorf("order 4: weights %v, want %v", w, want)
	}
	if e := g4.EvenSets(6); e != 168 {
		t.Errorf("order 4: %d sets of 6 points that meet each line evenly, want 168", e)
	}
}

// TestTangentCounts counts the points off the conic y^2 = xz by the number of tangents through them (Section 5.4).
func TestTangentCounts(t *testing.T) {
	for _, q := range []int{3, 4, 5, 7, 8, 9} {
		g := NewPG(q)
		o := g.Zeros(Form{0, 1, 0, 0, g.F.Neg[1], 0})
		on := make([]bool, len(g.Pts))
		for _, x := range o {
			on[x] = true
		}
		count := make([]int, len(g.Pts))
		for _, ls := range g.Tangents(o) {
			for _, l := range ls {
				for _, x := range g.Lines[l] {
					count[x]++
				}
			}
		}
		hist := map[int]int{}
		for x, c := range count {
			if !on[x] {
				hist[c]++
			}
		}
		want := map[int]int{0: q * (q - 1) / 2, 2: q * (q + 1) / 2}
		if q%2 == 0 {
			want = map[int]int{1: q*q - 1, q + 1: 1}
		}
		if !maps.Equal(hist, want) {
			t.Errorf("q = %d: points by tangents %v, want %v", q, hist, want)
		}
	}
}
