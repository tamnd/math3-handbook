package rootdata

import (
	"fmt"
	"math/rand"
	"reflect"
	"testing"
)

func text(finite []int, free int) string { return fmt.Sprint(finite, free) }

func TestSmith(t *testing.T) {
	for _, c := range []struct {
		m    [][]int
		want []int
	}{
		{[][]int{{2, 0}, {0, 3}}, []int{1, 6}},
		{[][]int{{2, 4}, {4, 8}}, []int{2}},
		{[][]int{{1, 1}, {1, -1}}, []int{1, 2}},
		{[][]int{{0, 0}}, nil},
		{nil, nil},
	} {
		if len(c.m) == 0 {
			if finite, free := Quotient(3, nil); finite != nil || free != 3 {
				t.Errorf("torus: %v %d", finite, free)
			}
			continue
		}
		if got := Smith(c.m); !reflect.DeepEqual(got, c.want) {
			t.Errorf("Smith(%v) = %v, want %v", c.m, got, c.want)
		}
	}
}

// classical returns the datum Z^n with the simple roots and coroots of the
// classical groups.
func classical(group string, n int) Datum {
	d := Datum{Rank: n}
	put := func(f func(v []int, s int)) {
		root, coroot := make([]int, n), make([]int, n)
		f(root, 0)
		f(coroot, 1)
		d.Roots = append(d.Roots, root)
		d.Coroots = append(d.Coroots, coroot)
	}
	for i := 0; i+1 < n; i++ {
		put(func(v []int, _ int) { v[i], v[i+1] = 1, -1 })
	}
	switch group {
	case "SO odd":
		put(func(v []int, s int) { v[n-1] = 1 + s })
	case "Sp":
		put(func(v []int, s int) { v[n-1] = 2 - s })
	case "SO even":
		if n > 1 {
			put(func(v []int, _ int) { v[n-2], v[n-1] = 1, 1 })
		}
	}
	return d
}

func TestClassical(t *testing.T) {
	for n := 1; n <= 8; n++ {
		for _, c := range []struct{ group, pi1, center string }{
			{"U", "[] 1", "[] 1"},
			{"SO odd", "[2] 0", "[] 0"},
			{"Sp", "[] 0", "[2] 0"},
			{"SO even", "[2] 0", "[2] 0"},
		} {
			if c.group == "SO even" && n == 1 {
				c.pi1, c.center = "[] 1", "[] 1"
			}
			d := classical(c.group, n)
			if got := text(d.Pi1()); got != c.pi1 {
				t.Errorf("%s %d: pi1 = %s", c.group, n, got)
			}
			if got := text(d.Center()); got != c.center {
				t.Errorf("%s %d: center = %s", c.group, n, got)
			}
			if got := text(d.Dual().Center()); got != text(d.Pi1()) {
				t.Errorf("%s %d: center of the dual = %s", c.group, n, got)
			}
		}
	}
}

func TestExamplesRankTwo(t *testing.T) {
	for _, c := range []struct {
		name, pi1, center string
		d                 Datum
	}{
		{"SU(2)xU(1)", "[] 1", "[2] 1", Datum{2, [][]int{{2, 0}}, [][]int{{1, 0}}}},
		{"SO(3)xU(1)", "[2] 1", "[] 1", Datum{2, [][]int{{1, 0}}, [][]int{{2, 0}}}},
		{"U(2)", "[] 1", "[] 1", Datum{2, [][]int{{1, -1}}, [][]int{{1, -1}}}},
	} {
		if text(c.d.Pi1()) != c.pi1 || text(c.d.Center()) != c.center {
			t.Errorf("%s: %s, %s", c.name, text(c.d.Pi1()), text(c.d.Center()))
		}
	}
}

// types lists the simple types with rank at most 8 and the center of the
// simply connected group.
func types() map[string]string {
	want := map[string]string{"E6": "[3]", "E7": "[2]", "E8": "[]", "F4": "[]", "G2": "[]"}
	for n := 1; n <= 8; n++ {
		want[fmt.Sprint("A", n)] = fmt.Sprint([]int{n + 1})
		if n >= 2 {
			want[fmt.Sprint("B", n)] = "[2]"
		}
		if n >= 3 {
			want[fmt.Sprint("C", n)] = "[2]"
		}
		if n >= 4 {
			want[fmt.Sprint("D", n)] = []string{"[2 2]", "[4]"}[n%2]
		}
	}
	return want
}

func TestCenters(t *testing.T) {
	if len(types()) != 8+7+6+5+5 {
		t.Fatal("wrong number of types")
	}
	for name, want := range types() {
		c := Cartan(name[0], int(name[1]-'0'))
		list := Between(c)
		cover, small := list[0], list[len(list)-1]
		if got := text(cover.Center()); got != want+" 0" {
			t.Errorf("%s: center %s, want %s", name, got, want)
		}
		if got := text(cover.Pi1()); got != "[] 0" {
			t.Errorf("%s: pi1 %s", name, got)
		}
		if text(small.Center()) != "[] 0" || text(small.Pi1()) != want+" 0" {
			t.Errorf("%s: group with trivial center is wrong", name)
		}
		for _, d := range list {
			for i := range c {
				for j := range c {
					s := 0
					for k := range c {
						s += d.Roots[i][k] * d.Coroots[j][k]
					}
					if s != c[i][j] {
						t.Fatalf("%s: wrong pairing", name)
					}
				}
			}
		}
	}
}

func TestBetween(t *testing.T) {
	for _, c := range []struct {
		kind byte
		n    int
		want string // the pairs (pi1, center), one for each lattice
	}{
		{'A', 5, "[] [6]; [2] [3]; [3] [2]; [6] []; "},
		{'D', 4, "[] [2 2]; [2] [2]; [2] [2]; [2] [2]; [2 2] []; "},
		{'D', 5, "[] [4]; [2] [2]; [4] []; "},
		{'D', 6, "[] [2 2]; [2] [2]; [2] [2]; [2] [2]; [2 2] []; "},
		{'A', 3, "[] [4]; [2] [2]; [4] []; "},
	} {
		got := ""
		for _, d := range Between(Cartan(c.kind, c.n)) {
			p, _ := d.Pi1()
			z, _ := d.Center()
			got += fmt.Sprint(p, " ", z, "; ")
		}
		if got != c.want {
			t.Errorf("%c%d: %s", c.kind, c.n, got)
		}
	}
}

func TestOctonions(t *testing.T) {
	e := func(i int) []int { return Unit(8, i) }
	// The seven lines of the figure.
	for _, l := range [][3]int{{1, 2, 3}, {1, 4, 5}, {1, 7, 6}, {2, 4, 6}, {2, 5, 7}, {3, 4, 7}, {3, 6, 5}} {
		for k := 0; k < 3; k++ {
			a, b, c := l[k], l[(k+1)%3], l[(k+2)%3]
			if !reflect.DeepEqual(Mul(e(a), e(b)), e(c)) || !reflect.DeepEqual(Mul(e(b), e(a)), add(make([]int, 8), e(c), -1)) {
				t.Errorf("line %v", l)
			}
		}
	}
	if x := Mul(Mul(e(1), e(2)), e(4)); x[7] != 1 {
		t.Error("(e1 e2) e4 =", x)
	}
	if x := Mul(e(1), Mul(e(2), e(4))); x[7] != -1 {
		t.Error("e1 (e2 e4) =", x)
	}
	r := rand.New(rand.NewSource(1))
	random := func() []int {
		x := make([]int, 8)
		for i := range x {
			x[i] = r.Intn(19) - 9
		}
		return x
	}
	norm := func(x []int) int { return Mul(x, Conj(x))[0] }
	for k := 0; k < 1000; k++ {
		x, y := random(), random()
		if norm(Mul(x, y)) != norm(x)*norm(y) {
			t.Fatal("the norm is not multiplicative")
		}
		if !reflect.DeepEqual(Mul(x, Mul(x, y)), Mul(Mul(x, x), y)) {
			t.Fatal("x(xy) is not (xx)y")
		}
	}
	// The products of the exercise and of the section.
	x := Mul([]int{1, 1, 0, 0, 0, 0, 0, 0}, []int{0, 0, 1, 0, 1, 0, 0, 0})
	if want := []int{0, 0, 1, 1, 1, 1, 0, 0}; !reflect.DeepEqual(x, want) {
		t.Error("(1 + e1)(e2 + e4) =", x)
	}
}

func TestDerivations(t *testing.T) {
	for _, c := range []struct {
		n    int
		kill []int
		want int
	}{{8, nil, 14}, {8, []int{4}, 8}, {8, []int{1, 2}, 3}, {4, nil, 3}, {2, nil, 0}} {
		if got := Derivations(c.n, c.kill...); got != c.want {
			t.Errorf("dimension %d without %v: %d, want %d", c.n, c.kill, got, c.want)
		}
	}
}
