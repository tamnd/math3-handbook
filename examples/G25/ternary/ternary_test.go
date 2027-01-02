package ternary

import (
	"fmt"
	"math/rand/v2"
	"os"
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/G25/desargues"
)

// name writes an element a + b i of the field with 9 elements.
func name(f9 Quasifield, i, x int) string {
	for a := range 3 {
		for b := range 3 {
			if f9.F.Add[a][f9.F.Mul[b][i]] == x {
				switch {
				case b == 0:
					return fmt.Sprint(a)
				case a == 0 && b == 1:
					return "i"
				case a == 0:
					return fmt.Sprintf("%di", b)
				case b == 1:
					return fmt.Sprintf("%d+i", a)
				default:
					return fmt.Sprintf("%d+%di", a, b)
				}
			}
		}
	}
	return "?"
}

func TestNearField(t *testing.T) {
	k := NearField(3)
	if !k.IsQuasifield() || !k.Associative() {
		t.Fatal("the near-field of order 9 fails a rule")
	}
	a, b, c, ok := k.RightDistributive()
	if ok {
		t.Fatal("the near-field of order 9 is right distributive")
	}
	i := GaussI(k.F)
	t.Logf("(%s + %s) o %s != %s o %s + %s o %s", name(k, i, a), name(k, i, b), name(k, i, c), name(k, i, a), name(k, i, c), name(k, i, b), name(k, i, c))
	// The squares are the nonzero elements with one coordinate 0.
	var sq, non []string
	for x := 1; x < 9; x++ {
		if IsSquare(k.F, x) {
			sq = append(sq, name(k, i, x))
		} else {
			non = append(non, name(k, i, x))
		}
	}
	t.Logf("squares %v, non-squares %v", sq, non)
	for _, s := range sq {
		if len(s) > 2 {
			t.Fatalf("the square %s has two nonzero coordinates", s)
		}
	}
	// The group of units has six elements of order 4: it is the quaternion group.
	order4 := 0
	for x := 1; x < 9; x++ {
		if y := k.Mul[x][x]; y != 1 && k.Mul[y][y] == 1 {
			order4++
		}
	}
	if order4 != 6 {
		t.Fatalf("%d elements of order 4", order4)
	}
	// The field F_3 commutes with every element and distributes from both sides.
	for x := range 9 {
		for c := range 3 {
			if k.Mul[c][x] != k.Mul[x][c] {
				t.Fatal("F_3 is not central")
			}
		}
	}
	if FieldQ(9).IsQuasifield() == false || NearField(5).IsQuasifield() == false || !NearField(5).Associative() {
		t.Fatal("a quasifield fails")
	}
}

func TestPlanesOfOrder9(t *testing.T) {
	h := NewHughes(3)
	t.Logf("Singer matrix %v", h.A)
	cases := map[string]Ring{"field": FieldQ(9).Ring(), "near-field": NearField(3).Ring()}
	for n, r := range cases {
		if err := r.Planar(); err != nil {
			t.Fatal(n, err)
		}
		if !r.Plane().IsPlane() {
			t.Fatal(n, "is not a plane")
		}
	}
	for n, g := range map[string]interface{ IsPlane() bool }{"Hall": HallSpread(3).Plane(), "Hughes": h.Geometry, "dual Hall": HallSpread(3).Plane().Dual()} {
		if !g.IsPlane() {
			t.Fatal(n, "is not a plane")
		}
	}
	if len(h.Lines) != 91 || h.Points != 91 {
		t.Fatal("wrong size")
	}
	// The sets S(P, X) of the proof are the lines L_t A^k.
	s := h.SLines()
	key := func(ls [][]int) []string {
		var k []string
		for _, l := range ls {
			k = append(k, fmt.Sprint(l))
		}
		slices.Sort(k)
		return k
	}
	if !slices.Equal(key(s), key(h.Lines)) {
		t.Fatalf("the sets S(P, X) are not the lines: %d sets", len(s))
	}
	// Two lines through no point of the subplane, and their common point.
	var sub []int
	for p := range h.Points {
		if h.InSub(p) {
			sub = append(sub, p)
		}
	}
	if len(sub) != 13 {
		t.Fatal("the subplane has", len(sub), "points")
	}
	t.Logf("L_t for t = %d: %v", h.T[13], h.Lines[13])
}

func TestOrder25(t *testing.T) {
	if testing.Short() {
		t.Skip("order 25")
	}
	for n, g := range map[string]interface{ IsPlane() bool }{"near-field": NearField(5).Ring().Plane(), "Hall": HallSpread(5).Plane(), "Hughes": NewHughes(5).Geometry} {
		if !g.IsPlane() {
			t.Fatal(n, "is not a plane")
		}
	}
	if HallSpread(5).KernelSize() != 5 || QuasifieldSpread(NearField(5)).KernelSize() != 5 {
		t.Fatal("kernel of order 25")
	}
}

func TestSpreads(t *testing.T) {
	hall := HallSpread(3)
	near := QuasifieldSpread(NearField(3))
	field := QuasifieldSpread(FieldQ(9))
	for _, s := range []Spread{hall, near, field, HallSpread(2), HallSpread(5)} {
		if !s.IsSpread() {
			t.Fatal("not a spread")
		}
	}
	if k := field.KernelSize(); k != 9 {
		t.Fatal("kernel of the field spread", k)
	}
	if k := hall.KernelSize(); k != 3 {
		t.Fatal("kernel of the Hall spread", k)
	}
	if k := near.KernelSize(); k != 3 {
		t.Fatal("kernel of the near-field spread", k)
	}
	// (x, y) -> (x, y^3) maps the Hall spread of order 9 onto the near-field spread.
	f := hall.F
	cube := hall.Map(func(v int) int { return hall.Vec(v/9, f.Pow(v%9, 3)) })
	if !cube.Same(near) {
		t.Fatal("y -> y^3 does not map the Hall spread to the near-field spread")
	}
	// For q = 2, (x, y) -> (x, y^2) maps the Hall spread onto the field spread.
	h2 := HallSpread(2)
	sq := h2.Map(func(v int) int { return h2.Vec(v/4, h2.F.Pow(v%4, 2)) })
	if !sq.Same(QuasifieldSpread(FieldQ(4))) || h2.KernelSize() != 4 {
		t.Fatal("the Hall spread of order 4")
	}
	// The members y = m x^3 with N(m) = 1 for q = 3.
	i := GaussI(f)
	k := NearField(3)
	var ms []string
	for m := range 9 {
		if f.Pow(m, 4) == 1 {
			ms = append(ms, name(k, i, m))
		}
	}
	t.Logf("norm 1: %v", ms)
}

func TestRoundTrip(t *testing.T) {
	for _, k := range []Quasifield{NearField(3), FieldQ(9)} {
		r := k.Ring()
		n := r.N
		p := desargues.New(r.Plane())
		s, _, _ := Coordinates(p, r.Point(0, 0), n*n, n*n+n, r.Point(1, 1))
		for m := range n {
			for x := range n {
				for b := range n {
					if s.T(m, x, b) != r.T(m, x, b) {
						t.Fatal("the ternary ring changes")
					}
				}
			}
		}
	}
	// The ternary ring of the Hughes plane from four points of the subplane.
	h := NewHughes(3)
	p := desargues.New(h.Geometry)
	o, x, y, i := h.Index([3]int{0, 0, 1}), h.Index([3]int{1, 0, 0}), h.Index([3]int{0, 1, 0}), h.Index([3]int{1, 1, 1})
	s, _, _ := Coordinates(p, o, x, y, i)
	if err := s.Planar(); err != nil {
		t.Fatal(err)
	}
}

func TestOpenFigures(t *testing.T) {
	h := NewHughes(3)
	for n, g := range map[string]*desargues.Plane{"near-field": desargues.New(NearField(3).Ring().Plane()), "Hall": desargues.New(HallSpread(3).Plane()), "Hughes": desargues.New(h.Geometry)} {
		f, ok := OpenFigure(g)
		if !ok {
			t.Fatal(n, "has no open figure")
		}
		t.Logf("%s: %v meets %v", n, f, fmt.Sprint(g.Meets(f)))
	}
}

func TestFano(t *testing.T) {
	if testing.Short() {
		t.Skip("Fano")
	}
	h := NewHughes(3)
	for n, g := range map[string]*desargues.Plane{"field": desargues.New(FieldQ(9).Ring().Plane()), "near-field": desargues.New(NearField(3).Ring().Plane()), "Hughes": desargues.New(h.Geometry)} {
		c := FanoCount(g)
		t.Logf("%s: %d subplanes of order 2", n, c)
		if (n == "field") != (c == 0) {
			t.Fatal(n, c)
		}
	}
}

func randVec(r *rand.Rand, n int) []int64 {
	v := make([]int64, n)
	for i := range v {
		v[i] = int64(r.IntN(7) - 3)
	}
	return v
}

func equal(x, y []int64) bool { return slices.Equal(x, y) }

func TestOctonions(t *testing.T) {
	o := Octonions()
	r := rand.New(rand.NewPCG(1, 2))
	for range 300 {
		x, y, z := randVec(r, 8), randVec(r, 8), randVec(r, 8)
		if o.Norm(o.Mul(x, y)) != o.Norm(x)*o.Norm(y) {
			t.Fatal("the norm is not multiplicative")
		}
		if !equal(o.Mul(o.Mul(x, x), y), o.Mul(x, o.Mul(x, y))) || !equal(o.Mul(o.Mul(y, x), x), o.Mul(y, o.Mul(x, x))) {
			t.Fatal("an alternative law fails")
		}
		if !equal(o.Mul(o.Conj(x), o.Mul(x, y)), o.Scale(o.Norm(x), y)) {
			t.Fatal("conj(x)(xy) != N(x) y")
		}
		// The Moufang identity (xy)(zx) = (x(yz))x.
		if !equal(o.Mul(o.Mul(x, y), o.Mul(z, x)), o.Mul(o.Mul(x, o.Mul(y, z)), x)) {
			t.Fatal("the Moufang identity fails")
		}
		q := Algebra{Gamma: []int64{-1, -1}}
		if !equal(q.Mul(q.Mul(x[:4], y[:4]), z[:4]), q.Mul(x[:4], q.Mul(y[:4], z[:4]))) {
			t.Fatal("the quaternions are not associative")
		}
	}
	e := func(k int) []int64 { v := make([]int64, 8); v[k] = 1; return v }
	left, right := o.Mul(o.Mul(e(1), e(2)), e(4)), o.Mul(e(1), o.Mul(e(2), e(4)))
	if equal(left, right) {
		t.Fatal("the triple associates")
	}
	t.Logf("(e1 e2) e4 = %v, e1 (e2 e4) = %v, e1e2 = %v, e2e4 = %v", left, right, o.Mul(e(1), e(2)), o.Mul(e(2), e(4)))
}

func TestSplit(t *testing.T) {
	s := Split{Mod: 2}
	var all [][2]M2
	for n := range 256 {
		var x [2]M2
		for j := range 8 {
			x[j/4][j%4] = int64(n >> j & 1)
		}
		all = append(all, x)
	}
	for _, x := range all {
		for _, y := range all {
			if s.Norm(s.Mul(x, y)) != s.Norm(x)*s.Norm(y)%2 {
				t.Fatal("the norm is not multiplicative")
			}
			if s.Mul(s.Mul(x, x), y) != s.Mul(x, s.Mul(x, y)) || s.Mul(s.Mul(y, x), x) != s.Mul(y, s.Mul(x, x)) {
				t.Fatal("an alternative law fails")
			}
		}
	}
	one := M2{1, 0, 0, 1}
	x := [2]M2{one, one}
	if s.Norm(x) != 0 {
		t.Fatal("(I, I) has norm", s.Norm(x))
	}
	// Over the integers, (I, I)(I, -I) = 0.
	z := Split{}
	if p := z.Mul(x, [2]M2{one, {-1, 0, 0, -1}}); p != ([2]M2{}) {
		t.Fatal("(I, I)(I, -I) =", p)
	}
}

func TestMoulton(t *testing.T) {
	mul := func(m, x int) int { return Moulton(m, x, 0) }
	if mul(-1, 1+(-1)) == mul(-1, 1)+mul(-1, -1) {
		t.Fatal("left distributive")
	}
	if mul(-1+2, -1) == mul(-1, -1)+mul(2, -1) {
		t.Fatal("right distributive")
	}
	for a := -3; a <= 3; a++ {
		for b := -3; b <= 3; b++ {
			for c := -3; c <= 3; c++ {
				if mul(mul(a, b), c) != mul(a, mul(b, c)) {
					t.Fatal("not associative", a, b, c)
				}
				if Moulton(a, b, c) != mul(a, b)+c {
					t.Fatal("not linear")
				}
			}
		}
	}
}

func TestReguli(t *testing.T) {
	field := QuasifieldSpread(FieldQ(9))
	f := field.F
	var reg [][]int
	for m := range 9 {
		if f.Pow(m, 4) == 1 {
			reg = append(reg, field.graph(func(x int) int { return f.Mul[m][x] }))
		}
	}
	if len(field.Subspaces2()) != 130 {
		t.Fatal("subspaces", len(field.Subspaces2()))
	}
	all := field.Completions(reg)
	hall := HallSpread(3)
	nf, nh := 0, 0
	for _, s := range all {
		if !s.IsSpread() {
			t.Fatal("not a spread")
		}
		if s.Same(field) {
			nf++
		}
		if s.Same(hall) {
			nh++
		}
		t.Logf("kernel %d", s.KernelSize())
	}
	t.Logf("%d spreads contain the regulus; field %d, Hall %d", len(all), nf, nh)
	// The opposite regulus.
	var opp [][]int
	for m := range 9 {
		if f.Pow(m, 4) == 1 {
			opp = append(opp, field.graph(func(x int) int { return f.Mul[m][f.Pow(x, 3)] }))
		}
	}
	t.Logf("%d spreads contain the opposite regulus", len(field.Completions(opp)))
}

func TestSelfDual(t *testing.T) {
	if testing.Short() {
		t.Skip("self-dual")
	}
	h := NewHughes(3)
	f, ok := Isomorphism(h.Geometry, h.Geometry.Dual())
	if !ok {
		t.Fatal("no isomorphism onto the dual")
	}
	t.Logf("point -> line: %v", f)
	// The Hall plane and its dual are not isomorphic. The search tries all
	// ordered quadrangles and takes about a minute, so it runs only with
	// TERNARY_LONG=1.
	if os.Getenv("TERNARY_LONG") != "1" {
		return
	}
	g := HallSpread(3).Plane()
	if _, ok := Isomorphism(g, g.Dual()); ok {
		t.Fatal("the Hall plane is self-dual")
	}
}

// TestNumbers logs the numbers that the text of Chapter 6 uses.
func TestNumbers(t *testing.T) {
	k := NearField(3)
	i := GaussI(k.F)
	nm := func(x int) string { return name(k, i, x) }
	order := []int{}
	for _, s := range []string{"1", "2", "i", "2i", "1+i", "1+2i", "2+i", "2+2i"} {
		for x := range 9 {
			if nm(x) == s {
				order = append(order, x)
			}
		}
	}
	for _, a := range order {
		row := ""
		for _, b := range order {
			row += nm(k.Mul[a][b]) + " "
		}
		t.Logf("%s o: %s", nm(a), row)
	}
	// An open figure of the near-field plane with centre O and all points off the line at infinity.
	r := k.Ring()
	p := desargues.New(r.Plane())
	pt := func(v int) string {
		if v < 81 {
			return "(" + nm(v/9) + "," + nm(v%9) + ")"
		}
		if v == 90 {
			return "(inf)"
		}
		return "(" + nm(v-81) + ")"
	}
	ln := func(l int) string {
		if l < 81 {
			return "[" + nm(l/9) + "," + nm(l%9) + "]"
		}
		if l < 90 {
			return "x=" + nm(l-81)
		}
		return "linf"
	}
	count := 0
	for f := range p.Figures {
		if f.C != 0 {
			break
		}
		x, y, z := p.Meets(f)
		if p.Collinear(x, y, z) || x >= 81 || y >= 81 || z >= 81 {
			continue
		}
		ok := true
		for j := range 3 {
			if f.A[j] >= 81 || f.B[j] >= 81 {
				ok = false
			}
		}
		if !ok {
			continue
		}
		count++
		if count > 3 {
			break
		}
		s := "C=" + pt(f.C)
		for j := range 3 {
			s += " A" + fmt.Sprint(j) + "=" + pt(f.A[j]) + " B" + fmt.Sprint(j) + "=" + pt(f.B[j])
		}
		s += " X=" + pt(x) + " Y=" + pt(y) + " Z=" + pt(z)
		s += " lines: " + ln(p.Join[f.A[0]][f.A[1]]) + ln(p.Join[f.B[0]][f.B[1]]) + " " + ln(p.Join[f.A[1]][f.A[2]]) + ln(p.Join[f.B[1]][f.B[2]]) + " " + ln(p.Join[f.A[0]][f.A[2]]) + ln(p.Join[f.B[0]][f.B[2]]) + " XY=" + ln(p.Join[x][y]) + " CA=" + ln(p.Join[f.C][f.A[0]]) + ln(p.Join[f.C][f.A[1]]) + ln(p.Join[f.C][f.A[2]])
		t.Log(s)
	}
	// Hughes plane: the Singer matrix, two lines and their common point, and an open figure.
	h := NewHughes(3)
	vec := func(v [3]int) string {
		// normalize: first nonzero coordinate 1
		var first int
		for _, c := range v {
			if c != 0 {
				first = c
				break
			}
		}
		var kk int
		for kk = 1; kk < 9; kk++ {
			if k.Mul[kk][first] == 1 {
				break
			}
		}
		return "(" + nm(k.Mul[kk][v[0]]) + "," + nm(k.Mul[kk][v[1]]) + "," + nm(k.Mul[kk][v[2]]) + ")"
	}
	t.Logf("A = %v", h.A)
	for j, l := range h.Lines {
		if j%13 == 0 || j == 14 {
			s := fmt.Sprintf("line %d t=%s e=%d:", j, nm(h.T[j]), h.E[j])
			for _, q := range l {
				s += " " + vec(h.Pts[q])
			}
			t.Log(s)
		}
	}
	hp := desargues.New(h.Geometry)
	for a := 13; a < 91; a += 13 {
		for b := a + 14; b < 91; b += 13 {
			m := hp.Meet[a][b]
			if !h.InSub(m) {
				t.Logf("lines %d (t=%s,e=%d) and %d (t=%s,e=%d) meet in %s", a, nm(h.T[a]), h.E[a], b, nm(h.T[b]), h.E[b], vec(h.Pts[m]))
				a, b = 91, 91
			}
		}
	}
	f, _ := OpenFigure(hp)
	x, y, z := hp.Meets(f)
	s := "C=" + vec(h.Pts[f.C])
	for j := range 3 {
		s += " A=" + vec(h.Pts[f.A[j]]) + " B=" + vec(h.Pts[f.B[j]])
	}
	t.Log(s, " X=", vec(h.Pts[x]), " Y=", vec(h.Pts[y]), " Z=", vec(h.Pts[z]))
	// Octonions: e_a e_b = +- e_c.
	o := Octonions()
	e := func(k int) []int64 { v := make([]int64, 8); v[k] = 1; return v }
	for a := 1; a < 8; a++ {
		for b := a + 1; b < 8; b++ {
			pr := o.Mul(e(a), e(b))
			for c := range 8 {
				if pr[c] == 1 {
					t.Logf("e%d e%d = e%d", a, b, c)
				}
			}
		}
	}
}

// TestMoufangSteps checks the identities of the proof of lem:ndpl-inverse
// on random octonions: the associator changes sign under a swap, the
// identity (x^2, y, z) - x(x, y, z) = (x, xy, z), and the left Moufang
// identity ((xa)x)y = x(a(xy)).
func TestMoufangSteps(t *testing.T) {
	o := Octonions()
	r := rand.New(rand.NewPCG(3, 4))
	sub := func(x, y []int64) []int64 { return o.Add(x, o.Scale(-1, y)) }
	as := func(x, y, z []int64) []int64 { return sub(o.Mul(o.Mul(x, y), z), o.Mul(x, o.Mul(y, z))) }
	for range 200 {
		x, y, z, a := randVec(r, 8), randVec(r, 8), randVec(r, 8), randVec(r, 8)
		if !equal(as(x, y, z), o.Scale(-1, as(y, x, z))) || !equal(as(x, y, z), o.Scale(-1, as(x, z, y))) {
			t.Fatal("the associator does not change sign")
		}
		if !equal(sub(as(o.Mul(x, x), y, z), o.Mul(x, as(x, y, z))), as(x, o.Mul(x, y), z)) {
			t.Fatal("(x^2,y,z) - x(x,y,z) != (x,xy,z)")
		}
		if !equal(o.Mul(o.Mul(o.Mul(x, a), x), y), o.Mul(x, o.Mul(a, o.Mul(x, y)))) {
			t.Fatal("the left Moufang identity fails")
		}
	}
}
