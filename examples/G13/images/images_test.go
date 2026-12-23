package images

import (
	"reflect"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A7/groebner"
)

func parse(t *testing.T, vars []string, texts ...string) []groebner.Poly {
	t.Helper()
	var out []groebner.Poly
	for _, s := range texts {
		f, err := groebner.Order(groebner.Lex).Parse(s, vars...)
		if err != nil {
			t.Fatal(err)
		}
		out = append(out, f)
	}
	return out
}

func show(ps []Piece, vars []string) [][2][]string {
	var out [][2][]string
	for _, p := range ps {
		var q [2][]string
		for _, f := range p.Closed {
			q[0] = append(q[0], groebner.Format(f, vars...))
		}
		for _, f := range p.Open {
			q[1] = append(q[1], groebner.Format(f, vars...))
		}
		out = append(out, q)
	}
	return out
}

func TestOpening(t *testing.T) {
	vars := []string{"x", "y", "u", "v"}
	got := show(Image(2, parse(t, vars, "u - x", "v - x*y")), vars)
	want := [][2][]string{{nil, {"u"}}, {{"u", "v"}, nil}}
	if !reflect.DeepEqual(got, want) {
		t.Fatalf("got %q, want %q", got, want)
	}
}

// A map is a list of polynomials in x, y (and z) with the same functions modulo p.
type affine struct {
	vars   []string
	texts  []string
	n      int
	f      func(x []int) []int
	primes []int
}

var maps = map[string]affine{
	"opening": {[]string{"x", "y", "u", "v"}, []string{"u - x", "v - x*y"}, 2,
		func(x []int) []int { return []int{x[0], x[0] * x[1]} }, []int{2, 3, 5, 7, 11, 13}},
	"check 1a": {[]string{"x", "y", "u", "v"}, []string{"u - x", "v - x^2*y"}, 2,
		func(x []int) []int { return []int{x[0], x[0] * x[0] * x[1]} }, []int{2, 3, 5, 7}},
	"check 1b": {[]string{"x", "y", "u", "v"}, []string{"u - x*y", "v - x*y^2"}, 2,
		func(x []int) []int { return []int{x[0] * x[1], x[0] * x[1] * x[1]} }, []int{2, 3, 5, 7}},
	"products": {[]string{"x", "y", "z", "a", "b", "c"}, []string{"a - x*y", "b - x*z", "c - y*z"}, 3,
		nil, nil},
	"exercise": {[]string{"x", "y", "u", "v"}, []string{"u - x*y", "v - x^2*y - x"}, 2,
		func(x []int) []int { return []int{x[0] * x[1], x[0]*x[0]*x[1] + x[0]} }, []int{2, 3, 5, 7, 11, 13}},
}

// The maps in the table have rational inverses on the open pieces, so the points of the image over F_p are images of pairs.
func TestImagesOverFiniteFields(t *testing.T) {
	for name, m := range maps {
		if m.f == nil {
			continue
		}
		ps := Image(m.n, parse(t, m.vars, m.texts...))
		t.Logf("%s: %q", name, show(ps, m.vars))
		for _, p := range m.primes {
			hit := map[[2]int]bool{}
			for x := range p {
				for y := range p {
					v := m.f([]int{x, y})
					hit[[2]int{v[0] % p, v[1] % p}] = true
				}
			}
			for u := range p {
				for v := range p {
					if got := Contains(ps, m.n, []int{u, v}, p); got != hit[[2]int{u, v}] {
						t.Errorf("%s, p = %d, (%d, %d): the pieces give %v", name, p, u, v, got)
					}
				}
			}
			if name == "opening" && len(hit) != p*p-p+1 {
				t.Errorf("p = %d: %d pairs", p, len(hit))
			}
		}
	}
}

// Over F_p the pairwise products of three numbers: abc must be a square, so only one inclusion holds for F_p-points.
// The union of the pieces is compared with D(abc), V(a, b), V(a, c), V(b, c).
func TestProducts(t *testing.T) {
	m := maps["products"]
	ps := Image(m.n, parse(t, m.vars, m.texts...))
	t.Logf("%q", show(ps, m.vars))
	const p = 5
	for a := range p {
		for b := range p {
			for c := range p {
				zeros := 0
				for _, v := range []int{a, b, c} {
					if v == 0 {
						zeros++
					}
				}
				if got, want := Contains(ps, 3, []int{a, b, c}, p), zeros != 1; got != want {
					t.Errorf("(%d, %d, %d): got %v", a, b, c, got)
				}
			}
		}
	}
}

func TestClosedPointsOfTheLine(t *testing.T) {
	want := []int{2, 1, 2, 3, 6}
	for i, l := range Irreducible(2, 5)[1:] {
		if len(l) != want[i] {
			t.Errorf("degree %d: %d polynomials", i+1, len(l))
		}
	}
	if got := Degrees([]int{2, 4, 8, 16, 32}); !reflect.DeepEqual(got, want) {
		t.Errorf("line over F_2: %v", got)
	}
	three := []int{3, 3, 8}
	for i, l := range Irreducible(3, 3)[1:] {
		if len(l) != three[i] {
			t.Errorf("p = 3, degree %d: %d polynomials", i+1, len(l))
		}
	}
	if got := Degrees([]int{3, 9, 27}); !reflect.DeepEqual(got, three) {
		t.Errorf("line over F_3: %v", got)
	}
}

func TestPlaneAndCircle(t *testing.T) {
	if got := Degrees([]int{4, 16, 64}); !reflect.DeepEqual(got, []int{4, 6, 20}) {
		t.Errorf("plane over F_2: %v", got)
	}
	// The circle x^2 + y^2 = 1 over F_7.
	var values []int
	for n := 1; n <= 3; n++ {
		F := NewField(7, n)
		k := 0
		for x := range F.Q {
			for y := range F.Q {
				if F.Add[F.Mul[x][x]][F.Mul[y][y]] == 1 {
					k++
				}
			}
		}
		values = append(values, k)
	}
	if !reflect.DeepEqual(values, []int{8, 48, 344}) {
		t.Errorf("circle over F_7: values %v", values)
	}
	if got := Degrees(values); !reflect.DeepEqual(got, []int{8, 20, 112}) {
		t.Errorf("circle over F_7: %v", got)
	}
}
