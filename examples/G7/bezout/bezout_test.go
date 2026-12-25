package bezout

import (
	"math/rand/v2"
	"testing"
)

const prime = 101

func number(t *testing.T, name string, f, g Poly, point [3]int, p, want int) {
	t.Helper()
	if got := Number(f, g, point, p); got != want {
		t.Errorf("%s: the number is %d, want %d", name, got, want)
	}
	if got := Number(g, f, point, p); got != want {
		t.Errorf("%s: the number is %d after an exchange, want %d", name, got, want)
	}
}

// key returns the key of x^i y^j in a form of degree d.
func key(i, j, d int) [3]int { return [3]int{i, j, d - i - j} }

func TestCuspAndNode(t *testing.T) {
	for _, p := range []int{3, 5, 7, 101} {
		cusp := Poly{key(0, 2, 3): 1, key(3, 0, 3): p - 1}
		node := Poly{key(0, 2, 3): 1, key(3, 0, 3): p - 1, key(2, 0, 3): p - 1}
		number(t, "cusp and node", cusp, node, [3]int{0, 0, 1}, p, 4)
		number(t, "cusp and node at infinity", cusp, node, [3]int{0, 1, 0}, p, 5)
		number(t, "staircase", cusp, Poly{key(2, 1, 3): 1}, [3]int{0, 0, 1}, p, 7)
	}
}

func fulton(p int) (f, g Poly) {
	circle := Poly{key(2, 0, 2): 1, key(0, 2, 2): 1}
	f = circle.Times(circle, p)
	f.add(key(2, 1, 4), 3, p)
	f.add(key(0, 3, 4), -1, p)
	g = circle.Times(circle, p).Times(circle, p)
	g.add(key(2, 2, 6), -4, p)
	return f, g
}

func TestFulton(t *testing.T) {
	for _, p := range []int{3, 7, 11, 101} {
		f, g := fulton(p)
		number(t, "Fulton's pair", f, g, [3]int{0, 0, 1}, p, 14)
	}
	f, g := fulton(5)
	if got := Number(f, g, [3]int{0, 0, 1}, 5); got <= 14 {
		t.Errorf("in characteristic 5 the number is %d, want more than 14", got)
	}
}

func TestSpecialPairs(t *testing.T) {
	p := prime
	origin := [3]int{0, 0, 1}
	f := Poly{{0, 1, 3}: 1, {4, 0, 0}: p - 1}
	g := Poly{{0, 1, 3}: 1, {4, 0, 0}: p - 1, {0, 4, 0}: p - 1}
	number(t, "two quartics with one point", f, g, origin, p, 16)
	line := Poly{{0, 1, 0}: 1}
	number(t, "common line", f.Times(line, p), g.Times(line, p), origin, p, Infinite)
	number(t, "common line away from the point", f.Times(line, p), g.Times(line, p), [3]int{1, 1, 1}, p, 0)
	cusp := Poly{{0, 2, 1}: 1, {3, 0, 0}: p - 1}
	turned := Poly{{2, 0, 1}: 1, {0, 3, 0}: p - 1}
	number(t, "two cusps", cusp, turned, origin, p, 4)
	number(t, "two cusps, the second point", cusp, turned, [3]int{1, 1, 1}, p, 1)
	number(t, "two cusps in characteristic 5", Poly{{0, 2, 1}: 1, {3, 0, 0}: 4},
		Poly{{2, 0, 1}: 1, {0, 3, 0}: 4}, [3]int{1, 1, 1}, 5, 5)
}

func TestEllipses(t *testing.T) {
	p := prime
	f := Poly{{2, 0, 0}: 1, {0, 2, 0}: 4, {0, 0, 2}: p - 4}
	g := Poly{{2, 0, 0}: 4, {0, 2, 0}: 1, {0, 0, 2}: p - 4}
	want := []int{144, 0, -360, 0, 225} // 9 (5 x^2 - 4)^2
	for i, c := range Resultant(f, g, p) {
		if c != mod(want[i], p) {
			t.Errorf("coefficient of x^%d is %d, want %d", i, c, mod(want[i], p))
		}
	}
}

func randomForm(d, p int, rng *rand.Rand) Poly {
	f := Poly{}
	for i := 0; i <= d; i++ {
		for j := 0; i+j <= d; j++ {
			f.add(key(i, j, d), rng.IntN(p), p)
		}
	}
	return f
}

func randomChange(p int, rng *rand.Rand) [3][3]int {
	for {
		var m [3][3]int
		for i := range 9 {
			m[i/3][i%3] = rng.IntN(p)
		}
		det := m[0][0]*(m[1][1]*m[2][2]-m[1][2]*m[2][1]) -
			m[0][1]*(m[1][0]*m[2][2]-m[1][2]*m[2][0]) +
			m[0][2]*(m[1][0]*m[2][1]-m[1][1]*m[2][0])
		if mod(det, p) != 0 {
			return m
		}
	}
}

// points returns the points of the projective plane over the field.
func points(p int) [][3]int {
	out := [][3]int{{1, 0, 0}}
	for a := range p {
		out = append(out, [3]int{a, 1, 0})
		for b := range p {
			out = append(out, [3]int{a, b, 1})
		}
	}
	return out
}

// TestBezout compares the two programs. The rules give the numbers at the
// points over the field. The resultant gives the total degree and, after a
// change of coordinates that separates the points, the same numbers again. The
// points outside the field belong to the factors without a zero in the field.
func TestBezout(t *testing.T) {
	p := prime
	rng := rand.New(rand.NewPCG(7, 7))
	all := points(p)
	for trial := range 100 {
		d, e := 1+rng.IntN(4), 1+rng.IntN(4)
		f, g := randomForm(d, p, rng), randomForm(e, p, rng)
		if trial%4 == 0 && d > 1 { // sometimes a curve with two components
			f = randomForm(d-1, p, rng).Times(randomForm(1, p, rng), p)
		}
		var common [][3]int
		for _, q := range all {
			if f.At(q, p) == 0 && g.At(q, p) == 0 {
				common = append(common, q)
			}
		}
		sum := 0
		for _, q := range common {
			sum += Number(f, g, q, p)
		}
		if !separated(t, f, g, common, sum, d*e, rng) {
			t.Errorf("trial %d: no change of coordinates separates the points", trial)
		}
	}
}

func separated(t *testing.T, f, g Poly, common [][3]int, sum, total int, rng *rand.Rand) bool {
	t.Helper()
	p := prime
	for range 20 {
		m := randomChange(p, rng)
		fm, gm := f.Change(m, p), g.Change(m, p)
		if fm.At([3]int{0, 1, 0}, p) == 0 || gm.At([3]int{0, 1, 0}, p) == 0 {
			continue
		}
		orders, rest := Orders(fm, gm, p)
		inField := 0
		for _, n := range orders {
			inField += n
		}
		if inField+rest != total {
			t.Errorf("the resultant has degree %d, want %d", inField+rest, total)
		}
		if inField == sum { // no point outside the field lies over a root in it
			return sum+rest == total
		}
	}
	return false
}

// TestCommonCusp draws pairs of cubics y^2 z + c(x, y) with a common cusp and a
// common tangent there, for the exercise with the computer.
func TestCommonCusp(t *testing.T) {
	p := prime
	rng := rand.New(rand.NewPCG(1, 2))
	count := map[int]int{}
	for range 20000 {
		var f [2]Poly
		for i := range f {
			f[i] = Poly{{0, 2, 1}: 1, {3, 0, 0}: 1 + rng.IntN(p-1)}
			f[i].add([3]int{2, 1, 0}, rng.IntN(p), p)
			f[i].add([3]int{1, 2, 0}, rng.IntN(p), p)
			f[i].add([3]int{0, 3, 0}, rng.IntN(p), p)
		}
		count[Origin(f[0].affine(), f[1].affine(), 9, p)]++
	}
	t.Log(count)
	for n, want := range map[int]int{6: 19600, 7: 100} {
		if count[n] < want {
			t.Errorf("the number %d occurs %d times, want at least %d", n, count[n], want)
		}
	}
	for n := range count {
		if n != Infinite && (n < 6 || n > 9) {
			t.Errorf("the number %d is not between 6 and 9", n)
		}
	}
}
