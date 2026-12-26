package braids

import (
	"fmt"
	"math/rand"
	"reflect"
	"slices"
	"strings"
	"testing"
)

// relations returns pairs of words that are equal in B_n.
func relations(n int) [][2]Word {
	var out [][2]Word
	for i := 1; i < n; i++ {
		out = append(out, [2]Word{{i, -i}, {}}, [2]Word{{-i, i}, {}})
		if i+1 < n {
			out = append(out, [2]Word{{i, i + 1, i}, {i + 1, i, i + 1}})
		}
		for j := i + 2; j < n; j++ {
			out = append(out, [2]Word{{i, j}, {j, i}})
		}
	}
	return out
}

func random(r *rand.Rand, n, length int) Word {
	w := Word{}
	for range length {
		w = append(w, (1+r.Intn(n-1))*(1-2*r.Intn(2)))
	}
	return w
}

// same reports whether u and w have the same image under all maps of the package.
func same(n int, u, w Word) bool {
	return u.ExponentSum() == w.ExponentSum() && slices.Equal(u.Perm(n), w.Perm(n)) &&
		reflect.DeepEqual(u.Artin(n), w.Artin(n)) && (n != 3 || u.SL2() == w.SL2())
}

func TestRelations(t *testing.T) {
	for n := 2; n <= 6; n++ {
		for _, rel := range relations(n) {
			if !same(n, rel[0], rel[1]) {
				t.Errorf("n = %d: the relation %v fails", n, rel)
			}
		}
	}
}

// TestOrder checks that Perm, SL2 and Artin are homomorphisms: the product ab
// is first b and then a.
func TestOrder(t *testing.T) {
	r := rand.New(rand.NewSource(5))
	for range 200 {
		a, b := random(r, 3, 5), random(r, 3, 5)
		p, q, pq := a.Perm(3), b.Perm(3), Mul(a, b).Perm(3)
		ma, mb := a.Artin(3), b.Artin(3)
		for i := range pq {
			if pq[i] != p[q[i]-1] {
				t.Fatal("the permutation of ab is not p∘q")
			}
			if !slices.Equal(Mul(a, b).Artin(3)[i], substitute(mb[i], ma)) {
				t.Fatal("the automorphism of ab is not the composite")
			}
		}
		if Mul(a, b).SL2() != a.SL2().Times(b.SL2()) {
			t.Fatal("the matrix of ab is not the product")
		}
	}
	if got := (Word{1, 2}).Perm(3); !slices.Equal(got, []int{2, 3, 1}) {
		t.Errorf("s_1 s_2 has the permutation %v", got)
	}
}

// TestLabels compares the labels of the picture with Artin's automorphism:
// x_j is the image of x_j, written in the labels of the bottom.
func TestLabels(t *testing.T) {
	r := rand.New(rand.NewSource(6))
	for range 200 {
		w := random(r, 4, 7)
		bottom, image := w.Labels(4), w.Artin(4)
		var product Free
		for j := range image {
			if got := substitute(image[j], bottom); !slices.Equal(got, Free{j + 1}) {
				t.Fatalf("%v: strand %d has the label %v", w, j+1, got)
			}
			product = append(product, bottom[j]...)
		}
		if !slices.Equal(Reduce(product), Free{1, 2, 3, 4}) {
			t.Fatalf("%v: the product of the labels changes", w)
		}
	}
}

// TestFullTwist: exponent sum n(n-1), central under all maps, conjugation by
// x_1 … x_n on the free group, -1 in SL_2(Z).
func TestFullTwist(t *testing.T) {
	for n := 2; n <= 6; n++ {
		w := FullTwist(n)
		if w.ExponentSum() != n*(n-1) || !same(n, w, Mul(Block(n-1, 1), Block(1, n-1), FullTwist(n-1).Shift(1))) {
			t.Errorf("n = %d: wrong full twist", n)
		}
		for i := 1; i < n; i++ {
			if !same(n, Mul(w, Word{i}), Mul(Word{i}, w)) {
				t.Errorf("n = %d: the full twist does not commute with s_%d", n, i)
			}
		}
		all := Free(Run(1, n))
		for j, u := range w.Artin(n) {
			if !slices.Equal(u, Reduce(append(append(inverse(all), j+1), all...))) {
				t.Errorf("n = %d: x_%d goes to %v", n, j+1, u)
			}
		}
	}
	if (Word{1, 2, 1}).SL2() != (Matrix{{0, 1}, {-1, 0}}) || FullTwist(3).SL2() != (Matrix{{-1, 0}, {0, -1}}) {
		t.Error("wrong matrices in SL_2(Z)")
	}
}

// TestBlock checks the hexagons and the naturality of the block braids.
func TestBlock(t *testing.T) {
	for m := range 4 {
		for n := range 4 {
			for k := range 3 {
				N := m + n + k
				if N < 2 {
					continue
				}
				if !same(N, Block(m, n+k), Mul(Block(m, k).Shift(n), Block(m, n))) ||
					!same(N, Block(m+k, n), Mul(Block(m, n), Block(k, n).Shift(m))) {
					t.Errorf("a hexagon fails for %d, %d, %d", m, n, k)
				}
			}
			for i := 1; i < m; i++ {
				if !same(m+n, Mul(Block(m, n), Word{i}), Mul(Word{i + n}, Block(m, n))) {
					t.Errorf("not natural in the left strands")
				}
			}
			for i := 1; i < n; i++ {
				if !same(m+n, Mul(Block(m, n), Word{i + m}), Mul(Word{i}, Block(m, n))) {
					t.Errorf("not natural in the right strands")
				}
			}
		}
	}
}

// TestReverse checks the two pairs of composites A⊗B⊗C → C⊗B⊗A of ex:brcr-reverse.
func TestReverse(t *testing.T) {
	if !same(3, Word{1, 2, 1}, Word{2, 1, 2}) {
		t.Error("the two sides of the Yang-Baxter equation differ")
	}
	u, w := Word{1, -2, 1}, Word{2, -1, 2}
	if u.ExponentSum() != 1 || w.ExponentSum() != 1 || !slices.Equal(u.Perm(3), w.Perm(3)) {
		t.Error("the second pair has different first maps")
	}
	if u.SL2() != (Matrix{{2, 3}, {1, 2}}) || w.SL2() != (Matrix{{2, -1}, {-3, 2}}) {
		t.Errorf("matrices %v and %v", u.SL2(), w.SL2())
	}
}

// TestFour is exr:brcr-four-braids.
func TestFour(t *testing.T) {
	for _, c := range []struct {
		w    Word
		sum  int
		perm []int
	}{
		{Word{1, 2, 3}, 3, []int{2, 3, 4, 1}}, {Word{1, -2, 1, -2}, 0, []int{3, 1, 2, 4}},
		{Word{2, 2}, 2, []int{1, 2, 3, 4}}, {Word{1, -3, 2}, 1, []int{2, 4, 1, 3}},
	} {
		if c.w.ExponentSum() != c.sum || !slices.Equal(c.w.Perm(4), c.perm) {
			t.Errorf("%v: %d %v", c.w, c.w.ExponentSum(), c.w.Perm(4))
		}
	}
}

// TestCosets checks the proof of thm:brcr-symmetric-presentation for n = 4 and
// the normal forms for n up to 6: the products of one coset representative for
// each size give every permutation once.
func TestCosets(t *testing.T) {
	for n := 2; n <= 6; n++ {
		forms := []Word{{}}
		for m := 2; m <= n; m++ {
			var next []Word
			for k := 1; k <= m; k++ {
				for _, w := range forms {
					next = append(next, Mul(Run(k, m-1), w))
				}
			}
			forms = next
		}
		seen := map[string]bool{}
		for _, w := range forms {
			seen[fmt.Sprint(w.Perm(n))] = true
		}
		if len(seen) != len(forms) {
			t.Errorf("n = %d: %d forms, %d permutations", n, len(forms), len(seen))
		}
	}
	for k := 1; k <= 4; k++ {
		if got := Run(k, 3).Perm(4)[3]; got != k {
			t.Errorf("p_%d sends 4 to %d", k, got)
		}
		for j := 1; j <= 3; j++ {
			want := k
			switch j {
			case k - 1:
				want = k - 1
			case k:
				want = k + 1
			}
			if got := Mul(Word{j}, Run(k, 3)).Perm(4)[3]; got != want {
				t.Errorf("s_%d p_%d is in the coset %d, want %d", j, k, got, want)
			}
		}
	}
}

// TestPositive is the last part of exr:brcr-faithful. Two positive words of
// length at most 6 in B_3 with the same automorphism are joined by steps
// s_1 s_2 s_1 = s_2 s_1 s_2.
func TestPositive(t *testing.T) {
	classes := map[string][]Word{}
	var words []Word
	level := []Word{{}}
	for l := 0; l <= 6; l++ {
		var next []Word
		for _, w := range level {
			key := fmt.Sprint(w.Artin(3))
			classes[key] = append(classes[key], w)
			next = append(next, Mul(w, Word{1}), Mul(w, Word{2}))
		}
		words = append(words, level...)
		level = next
	}
	for _, class := range classes {
		reached := map[string]bool{fmt.Sprint(class[0]): true}
		queue := []Word{class[0]}
		for len(queue) > 0 {
			w := queue[0]
			queue = queue[1:]
			for i := 0; i+2 < len(w); i++ {
				if w[i] == w[i+2] && w[i] != w[i+1] {
					v := slices.Clone(w)
					v[i], v[i+1], v[i+2] = w[i+1], w[i], w[i+1]
					if !reached[fmt.Sprint(v)] {
						reached[fmt.Sprint(v)] = true
						queue = append(queue, v)
					}
				}
			}
		}
		if len(reached) != len(class) {
			t.Errorf("a class with %d words splits", len(class))
		}
	}
	if len(words) != 127 || len(classes) != 79 {
		t.Errorf("%d words, %d classes", len(words), len(classes))
	}
}

func TestCenter(t *testing.T) {
	cyc := func(n int, cycles ...[]int) []int {
		p := make([]int, n)
		for i := range p {
			p[i] = i
		}
		for _, c := range cycles {
			for i := range c {
				p[c[i]] = c[(i+1)%len(c)]
			}
		}
		return p
	}
	s3 := FromPerms(cyc(3, []int{0, 1}), cyc(3, []int{0, 1, 2}))
	d4 := FromPerms(cyc(4, []int{0, 1, 2, 3}), cyc(4, []int{0, 2}))
	q8 := FromPerms(cyc(8, []int{0, 1, 2, 3}, []int{4, 5, 6, 7}), cyc(8, []int{0, 4, 2, 6}, []int{1, 7, 3, 5}))
	for _, c := range []struct {
		name          string
		g             Group
		order, simple int
	}{{"S_3", s3, 6, 8}, {"D_4", d4, 8, 22}, {"Q_8", q8, 8, 22}} {
		total := 0
		for _, p := range c.g.Center() {
			total += p.Simples
			if p.Class*p.Centralizer != c.order {
				t.Errorf("%s: %v", c.name, p)
			}
		}
		if len(c.g) != c.order || total != c.simple {
			t.Errorf("%s: order %d, %d simple objects, %v", c.name, len(c.g), total, c.g.Center())
		}
	}
	// The squares in Q_8 show that it is not D_4: only one element of order 2.
	two := 0
	for a := 1; a < 8; a++ {
		if q8[a][a] == 0 {
			two++
		}
	}
	if two != 1 {
		t.Error("the second group of order 8 is not Q_8")
	}
}

func TestSVG(t *testing.T) {
	if s := FullTwist(3).SVG(3); strings.Count(s, `"white"`) != 6 || !strings.HasSuffix(s, "</svg>") {
		t.Error("the picture of the full twist has a wrong number of crossings")
	}
}
