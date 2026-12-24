package spectrum

import (
	"fmt"
	"math"
	"slices"
	"testing"
)

func TestConstant(t *testing.T) {
	for _, c := range []struct {
		period []int64
		d, s   int64
		value  string
	}{
		{[]int64{1}, 5, 1, "2.2361"},
		{[]int64{2}, 8, 1, "2.8284"},
		{[]int64{2, 2, 1, 1}, 221, 5, "2.9732"},
		{[]int64{2, 1}, 12, 1, "3.4641"},
		{[]int64{3}, 13, 1, "3.6056"},
	} {
		d, s := Constant(c.period)
		value := fmt.Sprintf("%.4f", math.Sqrt(float64(d))/float64(s))
		if d != c.d || s != c.s || value != c.value {
			t.Errorf("period %v: sqrt(%d)/%d = %s", c.period, d, s, value)
		}
	}
	// The periods of the Markov numbers 13 and 29: d/s^2 = 9 - 4/m^2.
	for m, c := range map[int64][]int64{13: {2, 2, 1, 1, 1, 1}, 29: {2, 2, 2, 2, 1, 1}} {
		if d, s := Constant(c); d*m*m != (9*m*m-4)*s*s {
			t.Errorf("m = %d: sqrt(%d)/%d", m, d, s)
		}
	}
}

// period returns the period of sqrt(d), or nil if d is a square.
func period(d int64) []int64 {
	a0 := int64(math.Sqrt(float64(d)))
	if a0*a0 == d {
		return nil
	}
	var out []int64
	p, q, a := int64(0), int64(1), a0
	for a != 2*a0 {
		p = a*q - p
		q = (d - p*p) / q
		a = (a0 + p) / q
		out = append(out, a)
	}
	return out
}

func TestSquareRoots(t *testing.T) {
	for d := int64(2); d <= 50; d++ {
		c := period(d)
		if c == nil {
			continue
		}
		if x, s := Constant(c); x != 4*d*s*s {
			t.Errorf("1/k(sqrt %d) = sqrt(%d)/%d, want sqrt(%d)", d, x, s, 4*d)
		}
	}
}

func TestTriples(t *testing.T) {
	numbers := func(bound int64) []int64 {
		set := map[int64]bool{}
		for _, m := range Triples(bound) {
			if m.X*m.X+m.Y*m.Y+m.Z*m.Z != 3*m.X*m.Y*m.Z || m.X > m.Y || m.Y > m.Z {
				t.Errorf("%v is not a triple in order", m)
			}
			set[m.Z] = true
		}
		var out []int64
		for z := range set {
			out = append(out, z)
		}
		slices.Sort(out)
		return out
	}
	want := []int64{1, 2, 5, 13, 29, 34, 89, 169, 194, 233, 433, 610, 985, 1325, 1597, 2897}
	if got := numbers(3000); !slices.Equal(got, want) {
		t.Errorf("Markov numbers up to 3000: %v", got)
	}
	if got := numbers(1000); len(got) != 13 || len(Triples(1000)) != 13 {
		t.Errorf("%d numbers and %d triples up to 1000", len(got), len(Triples(1000)))
	}
	for i, s := range []string{"2.2361", "2.8284", "2.9732", "2.9961", "2.9992", "2.9994"} {
		m := float64(want[i])
		if got := fmt.Sprintf("%.4f", math.Sqrt(9-4/(m*m))); got != s {
			t.Errorf("m = %v: %s, want %s", m, got, s)
		}
	}
	// The search over all triples finds the same ones as the tree.
	n := 0
	for x := int64(1); x <= 200; x++ {
		for y := x; y <= 200; y++ {
			for z := y; z <= 200; z++ {
				if x*x+y*y+z*z == 3*x*y*z {
					n++
				}
			}
		}
	}
	if n != len(Triples(200)) {
		t.Errorf("%d triples up to 200, the tree has %d", n, len(Triples(200)))
	}
}

func TestArcs(t *testing.T) {
	const goldenP, goldenQ = 433494437, 267914296 // F_43/F_42
	const rootP, rootQ = 15994428, 38613965       // a convergent of sqrt 2 - 1
	const eP, eQ = 28245729, 10391023
	show := func(P, Q, n int64) string {
		s := ""
		for _, a := range Arcs(P, Q, n) {
			s += fmt.Sprintf("%dx%.4f ", a.Count, float64(a.Length)/float64(Q))
		}
		return s
	}
	for _, c := range []struct {
		P, Q, n int64
		want    string
	}{
		{goldenP, goldenQ, 10, "5x0.0902 2x0.0557 3x0.1459 "},
		{goldenP, goldenQ, 5, "3x0.2361 2x0.1459 0x0.3820 "},
		{rootP, rootQ, 7, "2x0.0711 5x0.1716 0x0.2426 "},
		{eP, eQ, 10, "3x0.0280 6x0.1269 1x0.1548 "},
	} {
		if got := show(c.P, c.Q, c.n); got != c.want {
			t.Errorf("n = %d, %d/%d: %s", c.n, c.P, c.Q, got)
		}
	}
	// Compare with the sorted points for many n.
	for n := int64(2); n <= 200; n++ {
		var pts []int64
		for k := int64(0); k < n; k++ {
			pts = append(pts, k*rootP%rootQ)
		}
		slices.Sort(pts)
		count := map[int64]int64{}
		for i := range pts {
			next := int64(rootQ)
			if i+1 < len(pts) {
				next = pts[i+1]
			}
			count[next-pts[i]]++
		}
		for _, a := range Arcs(rootP, rootQ, n) {
			if count[a.Length] != a.Count {
				t.Errorf("n = %d: length %d occurs %d times, want %d", n, a.Length, count[a.Length], a.Count)
			}
		}
	}
}

func TestBound(t *testing.T) {
	count := map[int64]int{}
	var five []int64
	for q := int64(2); q <= 400; q++ {
		b := Bound(q)
		if q <= 200 {
			count[b]++
		}
		if b >= 5 {
			five = append(five, q)
		}
		if b > 5 {
			t.Errorf("denominator %d needs the bound %d", q, b)
		}
	}
	if count[1] != 0 || count[2] != 97 || count[3] != 91 || count[4] != 8 || count[5] != 3 {
		t.Errorf("bounds up to 200: %v", count)
	}
	if !slices.Equal(five, []int64{6, 54, 150}) {
		t.Errorf("denominators up to 400 with bound 5: %v", five)
	}
}

func TestExponentE(t *testing.T) {
	// The convergents of e from the partial quotients of the theorem.
	p0, q0, p, q := int64(1), int64(0), int64(2), int64(1)
	want := map[int64][3]string{
		7: {"19", "2.838", "0.572"}, 71: {"193", "2.459", "0.415"}, 1001: {"2721", "2.319", "0.395"},
	}
	seen := 0
	for j := int64(1); j <= 10; j++ {
		a := int64(1)
		if j%3 == 2 {
			a = 2 * (j + 1) / 3
		}
		p0, q0, p, q = p, q, a*p+p0, a*q+q0
		w, ok := want[q]
		if !ok {
			continue
		}
		seen++
		x, err := float64(q), math.Abs(math.E-float64(p)/float64(q))
		l := math.Log(x)
		mu, c := fmt.Sprintf("%.3f", -math.Log(err)/l), fmt.Sprintf("%.3f", x*x*err*l/math.Log(l))
		if fmt.Sprint(p) != w[0] || mu != w[1] || c != w[2] {
			t.Errorf("%d/%d: exponent %s, quotient %s", p, q, mu, c)
		}
	}
	if seen != 3 {
		t.Errorf("found %d of 3 convergents", seen)
	}
	for _, c := range []struct {
		p, q float64
		want string
	}{{22, 7, "3.429"}, {355, 113, "3.202"}} {
		if got := fmt.Sprintf("%.3f", -math.Log(math.Abs(math.Pi-c.p/c.q))/math.Log(c.q)); got != c.want {
			t.Errorf("exponent of %g/%g: %s", c.p, c.q, got)
		}
	}
}

func TestExponentThree(t *testing.T) {
	// a_{n+1} = q_n gives the exponent 3.
	want := []int64{1, 2, 5, 27, 734, 538783, 290287121823}
	q0, q := int64(0), int64(1)
	for i, w := range want {
		if q != w {
			t.Errorf("q_%d = %d, want %d", i, q, w)
		}
		a := q
		if i == 0 {
			a = 2
		}
		q0, q = q, a*q+q0
	}
}
