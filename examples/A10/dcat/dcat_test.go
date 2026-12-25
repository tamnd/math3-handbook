package dcat

import (
	"math/rand"
	"reflect"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A10/chcx"
	"github.com/tamnd/math3-handbook/examples/A10/exto"
)

func order(rank int, torsion []int64) (int, int64) {
	n := int64(1)
	for _, t := range torsion {
		n *= t
	}
	return rank, n
}

// The groups Hom(M, N[n]) are Hom, Ext and 0 for the resolutions of M and N.
func TestExt(t *testing.T) {
	groups := []chcx.Group{
		{Rank: 1}, {Torsion: []int64{2}}, {Torsion: []int64{4}}, {Torsion: []int64{2, 12}},
		{Rank: 2, Torsion: []int64{3}}, {Rank: 1, Torsion: []int64{2, 6}}, {},
	}
	for _, m := range groups {
		for _, n := range groups {
			h, err := Morphisms(Resolution(m), Resolution(n))
			if err != nil {
				t.Fatal(err)
			}
			_, _, hom, ext := exto.Functors(exto.Group(m), exto.Group(n))
			for i, g := range h {
				want := exto.Group{}
				switch i {
				case 0:
					want = hom
				case 1:
					want = ext
				}
				r, o := order(g.Rank, g.Torsion)
				if wr, wo := order(want.Rank, want.Torsion); r != wr || o != wo {
					t.Errorf("Hom(%v, %v[%d]) is %v, not %v", m, n, i, g, want)
				}
			}
		}
	}
}

func TestOpening(t *testing.T) {
	p := Resolution(chcx.Group{Torsion: []int64{2}})
	h, err := Morphisms(p, p)
	if err != nil {
		t.Fatal(err)
	}
	for i := -1; i <= 1; i++ {
		var want []int64
		if i >= 0 {
			want = []int64{2}
		}
		if h[i].Rank != 0 || !reflect.DeepEqual(h[i].Torsion, want) {
			t.Errorf("degree %d: %v", i, h[i])
		}
	}
	// Modulo 2 the complex is the sum of two shifted lines.
	if d := Dimensions(p, p, 2); !reflect.DeepEqual(d, map[int]int{-1: 1, 0: 2, 1: 1}) {
		t.Errorf("modulo 2 the dimensions are %v", d)
	}
}

// unimodular returns a random product of elementary matrices and its inverse.
func unimodular(n int, r *rand.Rand) (chcx.Matrix, chcx.Matrix) {
	m, inv := chcx.Identity(n), chcx.Identity(n)
	for k := 0; k < 2*n && n > 1; k++ {
		i, j := r.Intn(n), r.Intn(n)
		if i == j {
			continue
		}
		c := int64(r.Intn(3) - 1)
		e, f := chcx.Identity(n), chcx.Identity(n)
		e[i][j], f[i][j] = c, -c
		m, inv = chcx.Mul(e, m, n), chcx.Mul(inv, f, n)
	}
	return m, inv
}

// random returns a complex with four terms.
func random(r *rand.Rand) chcx.Complex {
	c := chcx.Complex{Low: -1, Dims: make([]int, 4)}
	pairs := [5]int{}
	for i := range c.Dims {
		if i < 3 {
			pairs[i+1] = r.Intn(3)
		}
		c.Dims[i] = pairs[i] + pairs[i+1] + r.Intn(2)
	}
	change := make([][2]chcx.Matrix, 4)
	for i, n := range c.Dims {
		change[i][0], change[i][1] = unimodular(n, r)
	}
	for i := 0; i < 3; i++ {
		d := chcx.Zero(c.Dims[i+1], c.Dims[i])
		for j := 0; j < pairs[i+1]; j++ {
			d[pairs[i+2]+j][j] = int64(1 + r.Intn(6))
		}
		c.Diff = append(c.Diff, chcx.Mul(change[i+1][0], chcx.Mul(d, change[i][1], c.Dims[i]), c.Dims[i]))
	}
	return c
}

func TestSplit(t *testing.T) {
	r := rand.New(rand.NewSource(12))
	for k := 0; k < 500; k++ {
		c := random(r)
		s, err := Split(c)
		if err != nil {
			t.Fatal(err)
		}
		h, err := chcx.Cohomology(c)
		if err != nil {
			t.Fatal(err)
		}
		for i := c.Low; i <= c.High(); i++ {
			// The columns of the two matrices are a basis.
			n := c.Dim(i)
			b := make(chcx.Matrix, n)
			for j := range b {
				b[j] = append(append([]int64(nil), s.Rest[i][j]...), s.Cocycles[i][j]...)
				if len(b[j]) != n {
					t.Fatalf("degree %d has %d columns", i, len(b[j]))
				}
			}
			if _, _, rank := normal(b, n, n); rank != n || !chcx.Equal(chcx.Mul(b, inverse(b, n), n), chcx.Identity(n)) {
				t.Fatalf("degree %d: no basis", i)
			}
			// The cocycles go to 0, and the rest goes to multiples of cocycles.
			if !chcx.IsZero(chcx.Mul(c.D(i), s.Cocycles[i], len(s.Order[i]))) {
				t.Fatalf("degree %d: no cocycles", i)
			}
			if i < c.High() {
				m := n - len(s.Order[i])
				left := chcx.Mul(c.D(i), s.Rest[i], m)
				right := columns(s.Cocycles[i+1], 0, m)
				for _, row := range right {
					for j := range row {
						row[j] *= s.Order[i+1][j]
					}
				}
				if !chcx.Equal(left, right) {
					t.Fatalf("degree %d: %v is not %v", i, left, right)
				}
			}
			// The orders give the cohomology.
			var g chcx.Group
			for _, o := range s.Order[i] {
				switch {
				case o == 0:
					g.Rank++
				case o > 1:
					g.Torsion = append(g.Torsion, o)
				}
			}
			if g.Rank != h[i].Rank || !reflect.DeepEqual(g.Torsion, h[i].Torsion) {
				t.Fatalf("degree %d: %v is not %v", i, g, h[i])
			}
		}
	}
}

// Two terms over Z/4: matrices up to equivalence and contractible summands.
func TestTwoTerms(t *testing.T) {
	type class struct{ two, left, right int }
	classes, square := map[class]int{}, map[class]int{}
	for a := 0; a <= 2; a++ {
		for b := 0; b <= 2; b++ {
			for code := 0; code < 1<<(2*a*b); code++ {
				m := chcx.Zero(b, a)
				for j := 0; j < a*b; j++ {
					m[j/a][j%a] = int64(code>>(2*j)) & 3
				}
				one, two := 0, 0
				if a*b > 0 {
					p, q, _ := normal(m, b, a)
					for _, x := range diagonal(chcx.Mul(p, chcx.Mul(m, q, a), a)) {
						switch {
						case x%2 != 0:
							one++
						case x%4 != 0:
							two++
						}
					}
				}
				c := class{two, a - one - two, b - one - two}
				classes[c]++
				if a == 2 && b == 2 {
					square[c]++
				}
			}
		}
	}
	if len(classes) != 14 || len(square) != 6 {
		t.Errorf("%d classes, %d of them by square matrices of size 2", len(classes), len(square))
	}
	t.Log(square)
}
