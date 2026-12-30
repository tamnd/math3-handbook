package spaces

import (
	"slices"
	"testing"
)

func TestAxioms(t *testing.T) {
	for _, c := range []struct{ n, p, points, lines int }{{3, 2, 7, 7}, {4, 2, 15, 35}, {5, 2, 31, 155}, {4, 3, 40, 130}} {
		s := Linear(c.n, c.p)
		if s.Points != c.points || len(s.Lines) != c.lines {
			t.Errorf("n=%d p=%d: %d points, %d lines", c.n, c.p, s.Points, len(s.Lines))
		}
		if !s.V1() || !s.V2() || !s.V3() {
			t.Errorf("n=%d p=%d: an axiom fails", c.n, c.p)
		}
	}
	// The affine space F_3^3 has V1 and V3 and not V2.
	var lines [][]int
	s := Linear(4, 3)
	var pts []int
	for i, v := range s.Vectors {
		if v[0] == 1 {
			pts = append(pts, i)
		}
	}
	for _, l := range s.Lines {
		var k []int
		for _, x := range l {
			if i := slices.Index(pts, x); i >= 0 {
				k = append(k, i)
			}
		}
		if len(k) > 1 {
			lines = append(lines, k)
		}
	}
	a := Make(len(pts), lines)
	if a.Points != 27 || len(lines) != 117 || !a.V1() || a.V2() || !a.V3() {
		t.Error("the affine space")
	}
}

// TestDimension tests lem:vebl-join and thm:vebl-dimension-formula for all pairs of subspaces.
func TestDimension(t *testing.T) {
	for _, c := range []struct {
		n, p  int
		count []int
	}{{4, 2, []int{1, 15, 35, 15, 1}}, {5, 2, []int{1, 31, 155, 155, 31, 1}}} {
		s := Linear(c.n, c.p)
		var all [][]int
		for d := -1; d < c.n; d++ {
			x := s.Subspaces(d)
			if len(x) != c.count[d+1] {
				t.Errorf("%d subspaces of dimension %d", len(x), d)
			}
			for _, y := range x {
				if !s.IsSubspace(y) || s.Dim(y) != d {
					t.Error("not a subspace of dimension", d)
				}
			}
			all = append(all, x...)
		}
		dim := map[string]int{}
		for _, x := range all {
			dim[string(runes(x))] = s.Dim(x)
		}
		for i, x := range all {
			for _, y := range all[i:] {
				var meet []int
				for _, a := range x {
					if slices.Contains(y, a) {
						meet = append(meet, a)
					}
				}
				join := s.Span(append(slices.Clone(x), y...)...)
				if dim[string(runes(x))]+dim[string(runes(y))] != dim[string(runes(join))]+dim[string(runes(meet))] {
					t.Fatal("the formula fails", x, y)
				}
			}
		}
	}
}

// TestDesargues tests thm:vebl-desargues for the triangles in perspective from the point 0 with the first vertex 1.
func TestDesargues(t *testing.T) {
	for _, c := range []struct{ p, flat, solid int }{{2, 0, 96}, {3, 720, 7776}} {
		s := Linear(4, c.p)
		flat, solid := 0, 0
		others := func(x int) []int { // the points of the line from 0 to x that are not 0
			var y []int
			for _, z := range s.Line(0, x) {
				if z != 0 {
					y = append(y, z)
				}
			}
			return y
		}
		for p := 1; p < 2; p++ {
			for q := 1; q < s.Points; q++ {
				for r := 1; r < s.Points; r++ {
					lp, lq, lr := s.join[0][p], s.join[0][q], s.join[0][r]
					if lp == lq || lp == lr || lq == lr || s.join[p][q] == s.join[p][r] {
						continue
					}
					plane := s.Dim(s.Span(0, p, q, r)) == 2
					for _, p1 := range others(p) {
						for _, q1 := range others(q) {
							for _, r1 := range others(r) {
								if p1 == p || q1 == q || r1 == r || s.join[p1][q1] == s.join[p1][r1] {
									continue
								}
								x, y, z := s.Meet(p, q, p1, q1), s.Meet(p, r, p1, r1), s.Meet(q, r, q1, r1)
								if x < 0 || y < 0 || z < 0 || !slices.Contains(s.Line(x, y), z) {
									t.Fatal("the figure does not close")
								}
								if plane {
									flat++
								} else {
									solid++
								}
							}
						}
					}
				}
			}
		}
		if flat != c.flat || solid != c.solid {
			t.Errorf("p=%d: %d figures in a plane, %d in space", c.p, flat, solid)
		}
	}
}

// TestCentral makes all central collineations of thm:vebl-central for some hyperplanes and centres.
func TestCentral(t *testing.T) {
	for _, s := range []Space{Fifteen(), Linear(4, 3)} {
		planes := s.Subspaces(2)
		q := len(s.Lines[0]) - 1
		for _, h := range planes[:3] {
			for c := range s.Points {
				in := slices.Contains(h, c)
				maps := map[string]bool{}
				for a := range s.Points {
					if a == c || slices.Contains(h, a) {
						continue
					}
					for _, b := range s.Line(c, a) {
						if b == c || slices.Contains(h, b) {
							continue
						}
						f, ok := s.Central(h, c, a, b)
						if !ok || !s.IsCollineation(f) || f[a] != b {
							t.Fatal("no collineation")
						}
						maps[string(runes(f))] = true
					}
				}
				if in && len(maps) != q || !in && len(maps) != q-1 {
					t.Error("number of maps", in, len(maps))
				}
			}
		}
	}
}

// days is the table of the first section of the chapter.
var days = [7][5][3]int{
	{{1, 2, 3}, {4, 8, 12}, {5, 10, 15}, {6, 11, 13}, {7, 9, 14}},
	{{1, 4, 5}, {2, 8, 10}, {3, 13, 14}, {6, 9, 15}, {7, 11, 12}},
	{{1, 6, 7}, {2, 9, 11}, {3, 12, 15}, {4, 10, 14}, {5, 8, 13}},
	{{1, 8, 9}, {2, 12, 14}, {3, 5, 6}, {4, 11, 15}, {7, 10, 13}},
	{{1, 10, 11}, {2, 13, 15}, {3, 4, 7}, {5, 9, 12}, {6, 8, 14}},
	{{1, 12, 13}, {2, 4, 6}, {3, 9, 10}, {5, 11, 14}, {7, 8, 15}},
	{{1, 14, 15}, {2, 5, 7}, {3, 8, 11}, {4, 9, 13}, {6, 10, 12}},
}

// TestKirkman checks the table, and counts the spreads and the packings of the space with fifteen points.
func TestKirkman(t *testing.T) {
	s := Fifteen()
	met := map[[2]int]int{}
	for _, day := range days {
		out := map[int]bool{}
		for _, r := range day {
			if r[0]^r[1]^r[2] != 0 || !slices.Contains(s.Line(r[0]-1, r[1]-1), r[2]-1) {
				t.Error("no line", r)
			}
			for i, a := range r {
				out[a] = true
				met[[2]int{a, r[(i+1)%3]}]++
				met[[2]int{r[(i+1)%3], a}]++
			}
		}
		if len(out) != 15 {
			t.Error("a day without all girls")
		}
	}
	if len(met) != 15*14 {
		t.Errorf("%d pairs", len(met))
	}
	spreads := s.Spreads()
	packings := s.Packings(spreads)
	if len(spreads) != 56 || len(packings) != 240 {
		t.Errorf("%d spreads, %d packings", len(spreads), len(packings))
	}
	// The first day comes from the field with four elements: the row of (a, b) has the numbers 4a + b.
	times := func(x, y int) int {
		if x == 0 || y == 0 {
			return 0
		}
		return (x+y-2)%3 + 1
	}
	for _, r := range days[0] {
		a, b := r[0]/4, r[0]%4
		for c := 1; c < 4; c++ {
			if !slices.Contains(r[:], 4*times(a, c)+times(b, c)) {
				t.Error("the first day", r)
			}
		}
	}
}

// TestWeek checks the solution of exr:vebl-not-a-space. Each day comes from the day before by the maps
// 1 -> 2 -> ... -> 7 -> 1 and 8 -> 9 -> ... -> 14 -> 8, and 15 stays.
func TestWeek(t *testing.T) {
	step := func(x int) int {
		switch x {
		case 7, 14:
			return x - 6
		case 15:
			return x
		}
		return x + 1
	}
	day := [][]int{{1, 8, 15}, {2, 3, 5}, {4, 9, 13}, {6, 12, 14}, {7, 10, 11}}
	var lines [][]int
	for range 7 {
		var next [][]int
		seen := map[int]bool{}
		for _, r := range day {
			l, n := []int{}, []int{}
			for _, x := range r {
				seen[x] = true
				l, n = append(l, x-1), append(n, step(x))
			}
			lines, next = append(lines, l), append(next, n)
		}
		if len(seen) != 15 {
			t.Error("a day without all girls")
		}
		day = next
	}
	s := Make(15, lines)
	if len(lines) != 35 || !s.V1() || !s.V3() || s.V2() {
		t.Error("the rotating week")
	}
	if s.Meet(0, 1, 7, 13) != 3 || s.Meet(0, 7, 1, 13) >= 0 {
		t.Error("the four points of the solution")
	}
}

// TestCounts checks the numbers of exr:vebl-spread-count and exr:vebl-count-central.
func TestCounts(t *testing.T) {
	s := Fifteen()
	spreads := s.Spreads()
	disjoint := func(k, l int) bool {
		return !slices.ContainsFunc(s.Lines[k], func(x int) bool { return slices.Contains(s.Lines[l], x) })
	}
	with := func(ls ...int) int {
		n := 0
		for _, sp := range spreads {
			if !slices.ContainsFunc(ls, func(l int) bool { return !slices.Contains(sp, l) }) {
				n++
			}
		}
		return n
	}
	for k := range s.Lines {
		if with(k) != 8 {
			t.Error("spreads through a line", with(k))
		}
		skew := 0
		for l := range s.Lines {
			if !disjoint(k, l) {
				continue
			}
			skew++
			if with(k, l) != 2 {
				t.Error("spreads through two lines", with(k, l))
			}
			third := 0
			for m := range s.Lines {
				if disjoint(k, m) && disjoint(l, m) {
					third++
					if with(k, l, m) != 1 {
						t.Error("spreads through three lines", with(k, l, m))
					}
				}
			}
			if third != 6 {
				t.Error("third lines", third)
			}
		}
		if skew != 16 {
			t.Error("disjoint lines", skew)
		}
	}
	in := make([]int, len(spreads))
	for _, p := range s.Packings(spreads) {
		for _, i := range p {
			in[i]++
		}
	}
	for _, n := range in {
		if n != 30 {
			t.Error("packings through a spread", n)
		}
	}
	for q, want := range map[int][2]int{2: {105, 0}, 3: {1040, 1080}} {
		p := Linear(4, q)
		var got [2]int
		for _, h := range p.Subspaces(2) {
			for c := range p.Points {
				kind := 1
				if slices.Contains(h, c) {
					kind = 0
				}
				a := 0
				for a == c || slices.Contains(h, a) {
					a++
				}
				for _, b := range p.Line(c, a) {
					if b == a || b == c || slices.Contains(h, b) {
						continue
					}
					if f, ok := p.Central(h, c, a, b); ok && p.IsCollineation(f) {
						got[kind]++
					}
				}
			}
		}
		if got != want {
			t.Error("central collineations", q, got)
		}
	}
}

// TestNine checks the nine lines of exr:vebl-partial-spread. The field with eight elements has w^3 = w + 1, and a number
// is a vector with the digits of 1, w, w^2.
func TestNine(t *testing.T) {
	times := func(a, b int) int {
		r := 0
		for i := range 3 {
			if b>>i&1 == 1 {
				r ^= a << i
			}
		}
		for i := 4; i >= 3; i-- {
			if r>>i&1 == 1 {
				r ^= 0b1011 << (i - 3)
			}
		}
		return r
	}
	seen := map[int]bool{}
	for a := range 8 {
		for x := 1; x < 4; x++ {
			seen[8*x+times(a, x)] = true
		}
	}
	for y := 1; y < 4; y++ {
		seen[y] = true
	}
	if len(seen) != 27 {
		t.Error("the nine lines cover", len(seen))
	}
}

// TestTen checks the spread of exr:vebl-complex-spread over the integers modulo 3.
func TestTen(t *testing.T) {
	s := Linear(4, 3)
	number := func(v ...int) int {
		w := normal(v, 3)
		return slices.IndexFunc(s.Vectors, func(u []int) bool { return slices.Equal(u, w) })
	}
	k := []([]int){s.Line(number(0, 0, 1, 0), number(0, 0, 0, 1))}
	for a := range 3 {
		for b := range 3 {
			k = append(k, s.Line(number(1, 0, a, b), number(0, 1, -b, a)))
		}
	}
	seen := map[int]bool{}
	for _, l := range k {
		for _, x := range l {
			seen[x] = true
		}
	}
	if len(k) != 10 || len(seen) != 40 {
		t.Error("the ten lines cover", len(seen))
	}
}
