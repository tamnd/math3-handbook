package mapping_class

import (
	"math/rand"
	"strings"
	"testing"
)

func equal(p, q [][]int) bool {
	for i := range p {
		for j := range p[i] {
			if p[i][j] != q[i][j] {
				return false
			}
		}
	}
	return len(p) == len(q)
}

func identity(n int) [][]int { return Twist(make([]int, n)) }

func abs(x int) int { return max(x, -x) }

func TestTorusMatrices(t *testing.T) {
	a, b := Twist([]int{1, 0}), Twist([]int{0, 1})
	if !equal(a, [][]int{{1, 1}, {0, 1}}) || !equal(b, [][]int{{1, 0}, {-1, 1}}) {
		t.Fatal(a, b)
	}
	if !equal(Mul(a, b, a), [][]int{{0, 1}, {-1, 0}}) || !equal(Mul(b, a, b), Mul(a, b, a)) {
		t.Error("braid relation")
	}
	ab := Mul(a, b)
	if !equal(Mul(ab, ab, ab, ab, ab, ab), identity(2)) || equal(Mul(ab, ab, ab), identity(2)) {
		t.Error("order of T_aT_b")
	}
	if c := Twist([]int{1, 1}); !equal(c, [][]int{{0, 1}, {-1, 2}}) {
		t.Error("the curve of slope 1:", c)
	}
}

func TestHumphriesMatrices(t *testing.T) {
	for g := 2; g <= 3; g++ {
		curves := Humphries(g)
		if len(curves) != 2*g+1 {
			t.Fatal(len(curves))
		}
		crossings := 0
		for _, c := range curves {
			m := Twist(c)
			for i := range 2 * g {
				for j := range 2 * g {
					x, y := identity(2 * g)[i], identity(2 * g)[j]
					column := func(j int) []int {
						v := make([]int, 2*g)
						for k := range v {
							v[k] = m[k][j]
						}
						return v
					}
					if Dot(column(i), column(j)) != Dot(x, y) {
						t.Error("the form changes")
					}
				}
			}
			for _, d := range curves {
				n := Twist(d)
				if abs(Dot(c, d)) == 1 {
					crossings++
					if !equal(Mul(m, n, m), Mul(n, m, n)) {
						t.Error("no braid relation", c, d)
					}
				} else if !equal(Mul(m, n), Mul(n, m)) {
					t.Error("no commuting matrices", c, d)
				}
			}
		}
		if crossings != 4*g {
			t.Errorf("genus %d: %d crossing pairs", g, crossings/2)
		}
	}
	if c1 := Twist([]int{0, 1, 0, -1}); true {
		t.Log("c_1 for genus 2:", c1)
	}
}

// slope returns a random primitive vector.
func slope(rng *rand.Rand) []int {
	for {
		p, q := rng.Intn(19)-9, rng.Intn(19)-9
		x, y := abs(p), abs(q)
		for y > 0 {
			x, y = y, x%y
		}
		if x == 1 {
			return []int{p, q}
		}
	}
}

func apply(m [][]int, v []int) []int {
	out := make([]int, len(v))
	for i := range m {
		for j := range v {
			out[i] += m[i][j] * v[j]
		}
	}
	return out
}

func TestTwistFormula(t *testing.T) {
	rng := rand.New(rand.NewSource(10))
	for range 200 {
		a, b, c := slope(rng), slope(rng), slope(rng)
		e, f := b, c
		for k := 1; k <= 5; k++ {
			e, f = apply(Twist(a), e), apply(Twist(a), f)
			ab := abs(Dot(a, b))
			if abs(Dot(e, b)) != k*ab*ab {
				t.Error("image of b", a, b, k)
			}
			if abs(Dot(f, b)) < k*ab*abs(Dot(a, c))-abs(Dot(b, c)) {
				t.Error("image of c", a, b, c, k)
			}
		}
	}
}

func TestWords(t *testing.T) {
	inverseA := Rule("ab", map[byte]string{'b': "bA"})
	inverseB := Rule("ab", map[byte]string{'a': "ab"})
	if got := Apply(TwistA, Apply(TwistB, "a")); got != "B" {
		t.Error("T_aT_b(a) =", got)
	}
	w := "a"
	for _, want := range []string{"aba", "ababaaba"} {
		if w = Apply(TwistA, Apply(inverseB, w)); w != want {
			t.Error(w)
		}
	}
	if Substitute(Compose(TwistA, TwistB), "abAB") != "abAB" {
		t.Error("the boundary moves")
	}
	if !same(Compose(TwistA, TwistB, TwistA), Compose(TwistB, TwistA, TwistB)) {
		t.Error("braid relation")
	}
	rng := rand.New(rand.NewSource(11))
	a, b := []int{1, 0}, []int{0, 1}
	matrix := [][][]int{Twist(a), {{1, -1}, {0, 1}}, Twist(b), {{1, 0}, {1, 1}}}
	for range 200 {
		w, v := "a", a
		for range 12 {
			k := rng.Intn(4)
			w, v = Apply([]map[byte]string{TwistA, inverseA, TwistB, inverseB}[k], w), apply(matrix[k], v)
			na, nb := strings.Count(strings.ToLower(w), "a"), strings.Count(strings.ToLower(w), "b")
			if na != abs(v[0]) || nb != abs(v[1]) {
				t.Fatal(w, v)
			}
		}
	}
}

// The disc with three holes: a, b, c are the loops u_1, u_2, u_3, and p, q, r are the arcs e_1, e_2, e_3.
func TestLantern(t *testing.T) {
	turn := func(loop map[byte]string) map[byte]string {
		change := map[byte]string{}
		for c, v := range loop {
			u := string("abc"[c-'p'])
			change[c] = Inverse(v) + string(c)
			change[u[0]] = Inverse(v) + u + v
		}
		return Rule("abcpqr", change)
	}
	x := turn(map[byte]string{'p': "ab", 'q': "ab"})
	y := turn(map[byte]string{'q': "bc", 'r': "bc"})
	z := turn(map[byte]string{'p': "abcB", 'r': "Babc"})
	d0 := turn(map[byte]string{'p': "abc", 'q': "abc", 'r': "abc"})
	d1, d2, d3 := turn(map[byte]string{'p': "a"}), turn(map[byte]string{'q': "b"}), turn(map[byte]string{'r': "c"})
	for i, m := range []map[byte]string{x, y, z, d1, d2, d3} {
		if Substitute(m, "abc") != "abc" {
			t.Error("map", i, "moves the outer circle")
		}
	}
	right := Compose(d0, d1, d2, d3)
	if left := Compose(x, y, z); !same(left, right) {
		t.Error(left, right)
	}
	if same(Compose(z, y, x), right) {
		t.Error("the other order should not work")
	}
	t.Log(right)
}

func TestLanternMatrices(t *testing.T) {
	// Genus 3: the classes of d_1, d_2, d_3 are independent, and all seven curves are disjoint in homology or not at all.
	d := [][]int{{1, 0, 0, 0, 0, 0}, {0, 0, 1, 0, 0, 0}, {0, 0, 0, 0, 1, 0}}
	sum := func(vs ...[]int) []int {
		out := make([]int, 6)
		for _, v := range vs {
			for i := range v {
				out[i] += v[i]
			}
		}
		return out
	}
	left := Mul(Twist(sum(d[0], d[1])), Twist(sum(d[1], d[2])), Twist(sum(d[2], d[0])))
	right := Mul(Twist(sum(d...)), Twist(d[0]), Twist(d[1]), Twist(d[2]))
	if !equal(left, right) {
		t.Error(left, right)
	}
}

func TestGrowth(t *testing.T) {
	for seed := int64(1); seed <= 3; seed++ {
		t.Log(seed, Growth(seed, 1000))
	}
}
