package dataset

import (
	"math"
	"testing"
)

const dir = "../data"

func count[T any](xs []T, keep func(T) bool) int {
	n := 0
	for _, x := range xs {
		if keep(x) {
			n++
		}
	}
	return n
}

func TestSizes(t *testing.T) {
	iris, err := Iris(dir)
	if err != nil {
		t.Fatal(err)
	}
	if len(iris.X) != 150 {
		t.Errorf("iris: %d rows, want 150", len(iris.X))
	}

	ps, err := Penguins(dir)
	if err != nil {
		t.Fatal(err)
	}
	complete := count(ps, Penguin.Complete)
	withSex := count(ps, func(p Penguin) bool { return p.Complete() && p.Sex != "" })
	if len(ps) != 344 || complete != 342 || withSex != 333 {
		t.Errorf("penguins: %d, %d complete, %d with sex; want 344, 342, 333", len(ps), complete, withSex)
	}
	if m := PenguinMatrix(ps); len(m.X) != 342 || len(m.X[0]) != 4 {
		t.Errorf("penguin matrix: %d by %d, want 342 by 4", len(m.X), len(m.X[0]))
	}

	g, err := LoadGeyser(dir)
	if err != nil {
		t.Fatal(err)
	}
	if len(g.Waiting) != 299 || len(g.Measured()) != 221 {
		t.Errorf("geyser: %d, %d measured; want 299, 221", len(g.Waiting), len(g.Measured()))
	}

	w, err := Wine(dir)
	if err != nil {
		t.Fatal(err)
	}
	if len(w.X) != 1599 || len(w.Names) != 11 {
		t.Errorf("wine: %d rows, %d columns; want 1599, 11", len(w.X), len(w.Names))
	}

	b, err := WDBC(dir)
	if err != nil {
		t.Fatal(err)
	}
	mal := count(b.Label, func(s string) bool { return s == "M" })
	if len(b.X) != 569 || mal != 212 || len(b.X)-mal != 357 || len(b.Names) != 30 {
		t.Errorf("wdbc: %d rows, %d malignant, %d columns; want 569, 212, 30", len(b.X), mal, len(b.Names))
	}
	if m := MeanColumns(b); len(m.Names) != 10 || len(m.X[0]) != 10 {
		t.Errorf("wdbc: %d mean columns, want 10", len(m.Names))
	}

	d, err := Digits(dir)
	if err != nil {
		t.Fatal(err)
	}
	bm, err := Bitmaps(dir)
	if err != nil {
		t.Fatal(err)
	}
	if len(d.X) != 1797 || len(bm.X) != 1797 || len(bm.X[0]) != 1024 {
		t.Errorf("digits: %d images, %d bitmaps of %d pixels; want 1797, 1797, 1024", len(d.X), len(bm.X), len(bm.X[0]))
	}

	cars, err := Auto(dir)
	if err != nil {
		t.Fatal(err)
	}
	missing := count(cars, func(c Car) bool { return math.IsNaN(c.Horsepower) })
	if len(cars) != 398 || missing != 6 {
		t.Errorf("auto: %d cars, %d missing; want 398, 6", len(cars), missing)
	}

	k, err := LoadKarate(dir)
	if err != nil {
		t.Fatal(err)
	}
	if len(k.Club) != 34 || len(k.Edges) != 78 {
		t.Errorf("karate: %d members, %d ties; want 34, 78", len(k.Club), len(k.Edges))
	}

	cs, err := Cities(dir)
	if err != nil {
		t.Fatal(err)
	}
	if len(cs) != 20 {
		t.Errorf("cities: %d, want 20", len(cs))
	}
}

// The counts of 1 bits in the 4 by 4 blocks of each bitmap give the row of the 8 by 8 file.
func TestBitmapBlocks(t *testing.T) {
	d, err := Digits(dir)
	if err != nil {
		t.Fatal(err)
	}
	bm, err := Bitmaps(dir)
	if err != nil {
		t.Fatal(err)
	}
	for n := range d.X {
		if d.Label[n] != bm.Label[n] {
			t.Fatalf("image %d: label %s and %s", n, d.Label[n], bm.Label[n])
		}
		for i := 0; i < 8; i++ {
			for j := 0; j < 8; j++ {
				s := 0.0
				for r := 4 * i; r < 4*i+4; r++ {
					for c := 4 * j; c < 4*j+4; c++ {
						s += bm.X[n][32*r+c]
					}
				}
				if s != d.X[n][8*i+j] {
					t.Fatalf("image %d, block (%d, %d): %g bits, want %g", n, i, j, s, d.X[n][8*i+j])
				}
			}
		}
	}
}
