package pushouts

import (
	"fmt"
	"math/rand/v2"
	"slices"
	"testing"
)

func circle() Complex { return Sphere(1) }

func TestSpheres(t *testing.T) {
	for n := 0; n <= 4; n++ {
		s := Sphere(n)
		want := make([]int, n+1)
		want[0]++
		want[n]++
		if got := Betti(s); !slices.Equal(got, want) {
			t.Errorf("Betti(S^%d) = %v, want %v", n, got, want)
		}
		sus := Suspension(s)
		if !SquareZero(sus) {
			t.Fatalf("d d != 0 on the suspension of S^%d", n)
		}
		next := make([]int, n+2)
		next[0]++
		next[n+1]++
		if got := Betti(sus); !slices.Equal(got, next) {
			t.Errorf("Betti(Sigma S^%d) = %v, want %v", n, got, next)
		}
	}
}

// Exercise exr:hits-suspension-small: the suspension of 0 is two points, that of 1 is contractible.
func TestSmallSuspensions(t *testing.T) {
	if got := Betti(Suspension(Discrete(0))); !slices.Equal(got, []int{2}) {
		t.Errorf("Betti(Sigma 0) = %v", got)
	}
	if got := Betti(Suspension(Point())); !slices.Equal(got, []int{1}) {
		t.Errorf("Betti(Sigma 1) = %v", got)
	}
}

func TestProjectionsAreChainMaps(t *testing.T) {
	cases := []Complex{Discrete(3), circle(), Sphere(2), Suspension(circle())}
	for _, x := range cases {
		for _, y := range cases {
			p, px, py := Product(x, y)
			if !SquareZero(p) || !IsChainMap(px) || !IsChainMap(py) {
				t.Errorf("product %v x %v is not a chain complex with chain maps", x.Dim, y.Dim)
			}
			if Euler(p) != Euler(x)*Euler(y) {
				t.Errorf("chi of a product %v x %v", x.Dim, y.Dim)
			}
		}
	}
}

// region joingraph

// Exercise exr:hits-join-graph: Fin(m) * Fin(n) has m+n vertices, mn edges and (m-1)(n-1) independent cycles.
func TestJoinGraph(t *testing.T) {
	for m := 1; m <= 5; m++ {
		for n := 1; n <= 5; n++ {
			j := Join(Discrete(m), Discrete(n))
			if !slices.Equal(j.Dim, []int{m + n, m * n}) {
				t.Errorf("cells of Fin(%d) * Fin(%d) = %v", m, n, j.Dim)
			}
			want := []int{1, (m - 1) * (n - 1)}
			if (m-1)*(n-1) == 0 {
				want = []int{1}
			}
			if got := Betti(j); !slices.Equal(got, want) {
				t.Errorf("Betti(Fin(%d) * Fin(%d)) = %v, want %v", m, n, got, want)
			}
		}
	}
}

// endregion

// region euler

// Exercise exr:hits-euler: chi of a homotopy pushout, of a suspension and of a join.
func TestEuler(t *testing.T) {
	spaces := []Complex{Point(), Discrete(2), Discrete(3), circle(), Sphere(2), Join(circle(), Discrete(2))}
	for _, a := range spaces {
		if got, want := Euler(Suspension(a)), 2-Euler(a); got != want {
			t.Errorf("chi(Sigma %v) = %d, want %d", a.Dim, got, want)
		}
		for _, b := range spaces {
			if got, want := Euler(Join(a, b)), Euler(a)+Euler(b)-Euler(a)*Euler(b); got != want {
				t.Errorf("chi(%v * %v) = %d, want %d", a.Dim, b.Dim, got, want)
			}
		}
	}
}

// endregion

// region bettijoins

// Exercise exr:hits-betti-joins.
func TestBettiJoins(t *testing.T) {
	cases := []struct {
		name string
		x    Complex
		want []int
	}{
		{"S1 * S1", Join(circle(), circle()), []int{1, 0, 0, 1}},
		{"S1 * 2", Join(circle(), Discrete(2)), []int{1, 0, 1}},
		{"S1 * Fin 3", Join(circle(), Discrete(3)), []int{1, 0, 2}},
	}
	for _, c := range cases {
		if !SquareZero(c.x) {
			t.Fatalf("%s: d d != 0", c.name)
		}
		if got := Betti(c.x); !slices.Equal(got, c.want) {
			t.Errorf("Betti(%s) = %v, want %v", c.name, got, c.want)
		}
	}
}

// endregion

// Exercise exr:hits-lean-pushout: at the level of sets, 1 <- 2 -> 1 has one element, and 1 <- 0 -> 1 has two.
func TestSetPushout(t *testing.T) {
	if got := SetPushout(1, 1, []int{0, 0}, []int{0, 0}); got != 1 {
		t.Errorf("set pushout of 1 <- 2 -> 1 has %d elements", got)
	}
	if got := SetPushout(1, 1, nil, nil); got != 2 {
		t.Errorf("set pushout of 1 <- 0 -> 1 has %d elements", got)
	}
	// The homotopy pushout of 1 <- 2 -> 1 is a circle: one component and one loop.
	if got := Betti(Pushout(ToPoint(Discrete(2)), ToPoint(Discrete(2)))); !slices.Equal(got, []int{1, 1}) {
		t.Errorf("Betti of the homotopy pushout of 1 <- 2 -> 1 = %v", got)
	}
}

// region cycles

// Exercise exr:hits-cycles: the cycles of a permutation are the components of its mapping torus.
func TestCycles(t *testing.T) {
	sigma := []int{1, 0, 3, 4, 2}
	if Cycles(sigma) != 2 || TorusComponents(sigma) != 2 {
		t.Errorf("the permutation of ex:hits-two-cycles has %d cycles", Cycles(sigma))
	}
	r := rand.New(rand.NewPCG(6, 7))
	for trial := range 1000 {
		n := 1 + r.IntN(8)
		p := r.Perm(n)
		c := Cycles(p)
		b := Betti(Coequalizer(p))
		if TorusComponents(p) != c || !slices.Equal(b, []int{c, c}) {
			t.Fatalf("trial %d: p = %v has %d cycles, components %d, Betti %v", trial, p, c, TorusComponents(p), b)
		}
	}
}

// endregion

func ExampleBetti() {
	fmt.Println(Betti(Join(circle(), circle())))
	fmt.Println(Betti(Coequalizer([]int{1, 0, 3, 4, 2})))
	// Output:
	// [1 0 0 1]
	// [2 2]
}
