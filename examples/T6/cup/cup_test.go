package cup

import (
	"fmt"
	"math/rand"
	"strings"
	"testing"
)

type named struct {
	name string
	g    Group
}

var groups = []named{{"C2", Cyclic(2)}, {"C3", Cyclic(3)}, {"C4", Cyclic(4)}, {"S3", S3()}}

func key(l, r []int) string { return fmt.Sprint(l, "|", r) }

func add(m map[string]int64, k string, c int64) {
	m[k] += c
	if m[k] == 0 {
		delete(m, k)
	}
}

func equal(a, b map[string]int64) bool {
	if len(a) != len(b) {
		return false
	}
	for k, v := range a {
		if b[k] != v {
			return false
		}
	}
	return true
}

// The diagonal is a chain map: Delta_{i,j}(dx) = (d (x) 1) Delta_{i+1,j}(x) + (-1)^i (1 (x) d) Delta_{i,j+1}(x)
// for all basis elements x of X_{i+j+1}, in the degrees -3 <= i, j <= 2.
func TestChainMap(t *testing.T) {
	for _, gr := range groups {
		g := gr.g
		count := 0
		for i := -3; i <= 2; i++ {
			for j := -3; j <= 2; j++ {
				k := i + j + 1
				if k < -3 || k > 3 {
					continue
				}
				for _, rest := range Tuples(g.Order(), Len(k)-1) {
					x := append([]int{0}, rest...)
					lhs := map[string]int64{}
					for _, y := range g.Boundary(k, x) {
						for _, p := range g.Diagonal(i, j, y.T) {
							add(lhs, key(p.L, p.R), y.C*p.C)
						}
					}
					rhs := map[string]int64{}
					for _, p := range g.Diagonal(i+1, j, x) {
						for _, y := range g.Boundary(i+1, p.L) {
							add(rhs, key(y.T, p.R), p.C*y.C)
						}
					}
					for _, p := range g.Diagonal(i, j+1, x) {
						for _, y := range g.Boundary(j+1, p.R) {
							add(rhs, key(p.L, y.T), sign(i)*p.C*y.C)
						}
					}
					if !equal(lhs, rhs) {
						t.Fatalf("%s: Delta_{%d,%d} fails at %v", gr.name, i, j, x)
					}
					count++
				}
			}
		}
		t.Logf("%s: %d basis elements checked", gr.name, count)
	}
}

// The diagonal commutes with the action of the group.
func TestEquivariant(t *testing.T) {
	for _, gr := range groups {
		g := gr.g
		for i := -3; i <= 3; i++ {
			for j := -3; j <= 3; j++ {
				k := i + j
				if k < -3 || k > 3 {
					continue
				}
				for _, x := range Tuples(g.Order(), Len(k)) {
					for s := range g.Order() {
						sx := make([]int, len(x))
						for a := range x {
							sx[a] = g.Mul[s][x[a]]
						}
						lhs, rhs := map[string]int64{}, map[string]int64{}
						for _, p := range g.Diagonal(i, j, sx) {
							add(lhs, key(p.L, p.R), p.C)
						}
						for _, p := range g.Diagonal(i, j, x) {
							l, r := make([]int, len(p.L)), make([]int, len(p.R))
							for a := range l {
								l[a] = g.Mul[s][p.L[a]]
							}
							for a := range r {
								r[a] = g.Mul[s][p.R[a]]
							}
							add(rhs, key(l, r), p.C)
						}
						if !equal(lhs, rhs) {
							t.Fatalf("%s: Delta_{%d,%d} does not commute with %d at %v", gr.name, i, j, s, x)
						}
					}
				}
			}
		}
	}
}

// random returns a random cochain of degree k with values in Z/m. It is invariant: its value on x is the value on
// x_0^-1 x.
func random(g Group, r *rand.Rand, k int, m int64) Cochain {
	val := map[string]int64{}
	return Cochain{k, m, func(x []int) int64 {
		y := make([]int, len(x))
		for a := range x {
			y[a] = g.Mul[g.Inv[x[0]]][x[a]]
		}
		s := fmt.Sprint(y)
		if _, ok := val[s]; !ok {
			val[s] = r.Int63n(m)
		}
		return val[s]
	}}
}

// The Leibniz rule d(f u h) = df u h + (-1)^i f u dh for random cochains.
func TestLeibniz(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	for _, gr := range groups {
		g := gr.g
		for i := -3; i <= 2; i++ {
			for j := -3; j <= 2; j++ {
				k := i + j + 1
				if k < -3 || k > 3 {
					continue
				}
				f, h := random(g, r, i, 7), random(g, r, j, 7)
				lhs := g.Coboundary(g.Cup(f, h))
				a, b := g.Cup(g.Coboundary(f), h), g.Cup(f, g.Coboundary(h))
				for _, x := range Tuples(g.Order(), Len(k)) {
					if lhs.F(x) != reduce(a.F(x)+sign(i)*b.F(x), 7) {
						t.Fatalf("%s: Leibniz fails in degrees (%d,%d) at %v", gr.name, i, j, x)
					}
				}
			}
		}
	}
}

// The constant cochain 1 of degree 0 is a unit on both sides, on cochains.
func TestUnit(t *testing.T) {
	r := rand.New(rand.NewSource(2))
	for _, gr := range groups {
		g := gr.g
		one := Cochain{0, 0, func([]int) int64 { return 1 }}
		for k := -3; k <= 3; k++ {
			f := random(g, r, k, 11)
			fl, fr := g.Cup(one, f), g.Cup(f, one)
			for _, x := range Tuples(g.Order(), Len(k)) {
				if fl.F(x) != f.F(x) || fr.F(x) != f.F(x) {
					t.Fatalf("%s: 1 is not a unit in degree %d", gr.name, k)
				}
			}
		}
	}
}

// Bar(e) is a cocycle, and the classes of Bar(e) u delta(chi) and delta(chi) u Bar(e) in H^0(G, Z) = Z/n are both
// n chi(e). This is the test of prop:clfm-character-cup for the cyclic groups of order n <= 12, and for S_3 with
// the sign character.
func TestCharacterCup(t *testing.T) {
	type cas struct {
		g   Group
		chi []int64
		n   int64
	}
	var cases []cas
	for n := 1; n <= 12; n++ {
		for b := range int64(n) {
			cases = append(cases, cas{Cyclic(n), Character(n, b), int64(n)})
		}
	}
	cases = append(cases, cas{S3(), []int64{0, 1, 1, 1, 0, 0}, 2})
	for _, c := range cases {
		g := c.g
		order := int64(g.Order())
		u := g.FromInhomogeneous(2, 0, g.DeltaChi(c.chi, c.n))
		du := g.Coboundary(u)
		for _, rest := range Tuples(g.Order(), 3) {
			if du.F(append([]int{0}, rest...)) != 0 {
				t.Fatalf("delta chi is not a cocycle")
			}
		}
		for e := range g.Order() {
			bar := g.Bar(e)
			db := g.Coboundary(bar)
			for _, x := range Tuples(g.Order(), 1) {
				if db.F(x) != 0 {
					t.Fatalf("Bar(%d) is not a cocycle", e)
				}
			}
			want := reduce(order*c.chi[e]/c.n, order)
			l, r := g.H0(g.Cup(bar, u)), g.H0(g.Cup(u, bar))
			if l != want || r != want {
				t.Fatalf("order %d, chi %v, e %d: got %d and %d, want %d", order, c.chi, e, l, r, want)
			}
		}
	}
}

// The value of Bar(e) u u at (1) is the sum of phi(e, t) over t, and the cocycle rule makes it equal to the sum of
// phi(t, e). We test this for delta(chi) plus the coboundary of a random 1-cochain.
func TestIota(t *testing.T) {
	r := rand.New(rand.NewSource(3))
	for _, gr := range groups {
		g := gr.g
		n := int64(g.Order())
		chi := Character(g.Order(), 1)
		if gr.name == "S3" {
			chi, n = []int64{0, 1, 1, 1, 0, 0}, 2
		}
		psi := make([]int64, g.Order())
		for a := range psi {
			psi[a] = r.Int63n(21) - 10
		}
		psi[0] = 0
		dc := g.DeltaChi(chi, n)
		phi := func(a []int) int64 {
			return dc(a) + psi[a[1]] - psi[g.Mul[a[0]][a[1]]] + psi[a[0]]
		}
		u := g.FromInhomogeneous(2, 0, phi)
		for e := range g.Order() {
			v := g.Cup(g.Bar(e), u).F([]int{0})
			var w int64
			for s := range g.Order() {
				w += phi([]int{s, e})
			}
			if v != g.Iota(phi, e) || v != w {
				t.Fatalf("%s: e %d: cup %d, sums %d and %d", gr.name, e, v, g.Iota(phi, e), w)
			}
		}
	}
}

// The table of the pairing H^-2(C_4, Z) x H^2(C_4, Z) -> H^0(C_4, Z) = Z/4 on sigma^a-bar and delta(chi_b),
// where chi_b(sigma) = b/4.
func ExampleGroup_Cup() {
	g := Cyclic(4)
	for a := range 4 {
		row := []string{}
		for b := range int64(4) {
			u := g.FromInhomogeneous(2, 0, g.DeltaChi(Character(4, b), 4))
			row = append(row, fmt.Sprint(g.H0(g.Cup(g.Bar(a), u))))
		}
		fmt.Println(strings.Join(row, " "))
	}
	// Output:
	// 0 0 0 0
	// 0 1 2 3
	// 0 2 0 2
	// 0 3 2 1
}

// The products x_a u x_b in H^2(C_n, Z/n) for the classes x_a in H^1(C_n, Z/n) = Hom(C_n, Z/n) with
// x_a(sigma) = a, measured by the sum of phi(t, sigma) over t; the example also checks the value Iota(phi, 1), the
// sum of phi(sigma, t) over t, through the cup product with sigma-bar. For n = 6 the value is 3ab mod 6; for n = 5
// it is 0.
func ExampleGroup_Iota() {
	for _, n := range []int{6, 5} {
		g := Cyclic(n)
		m := int64(n)
		for a := range m {
			row := []string{}
			for b := range m {
				xa := g.FromInhomogeneous(1, m, func(s []int) int64 { return a * int64(s[0]) })
				xb := g.FromInhomogeneous(1, m, func(s []int) int64 { return b * int64(s[0]) })
				c := g.Cup(xa, xb)
				phi := func(s []int) int64 { return c.F([]int{0, s[0], g.Mul[s[0]][s[1]]}) }
				// the same value through the cup product with sigma-bar
				if v := g.H0(g.Cup(g.Bar(1), c)); v != reduce(g.Iota(phi, 1), m) {
					fmt.Println("mismatch")
				}
				var w int64
				for s := range g.Order() {
					w += phi([]int{s, 1})
				}
				row = append(row, fmt.Sprint(reduce(w, m)))
			}
			fmt.Println(strings.Join(row, " "))
		}
	}
	// Output:
	// 0 0 0 0 0 0
	// 0 3 0 3 0 3
	// 0 0 0 0 0 0
	// 0 3 0 3 0 3
	// 0 0 0 0 0 0
	// 0 3 0 3 0 3
	// 0 0 0 0 0
	// 0 0 0 0 0
	// 0 0 0 0 0
	// 0 0 0 0 0
	// 0 0 0 0 0
}
