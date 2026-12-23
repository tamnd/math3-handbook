package cubes

import (
	"math/rand"
	"slices"
	"testing"
)

func randomWord(rng *rand.Rand, vertices, length int) []Letter {
	w := make([]Letter, length)
	for i := range w {
		w[i] = Letter(rng.Intn(2 * vertices))
	}
	return w
}

// shuffle does random swaps and inserts random pairs of a letter and its inverse. It does not change the element.
func shuffle(rng *rand.Rand, g Graph, w []Letter) []Letter {
	w = slices.Clone(w)
	for range 200 {
		if len(w) > 1 {
			if i := rng.Intn(len(w) - 1); g.Joined(w[i], w[i+1]) {
				w[i], w[i+1] = w[i+1], w[i]
			}
		}
		if rng.Intn(10) == 0 {
			x := Letter(rng.Intn(2 * len(g)))
			w = slices.Insert(w, rng.Intn(len(w)+1), x, x^1)
		}
	}
	return w
}

func TestNormalForm(t *testing.T) {
	path := Path(4)
	for _, c := range [][2]string{{"cabACB", ""}, {"adAD", "adAD"}, {"bacBC", "a"}, {"dacDbA", "dacDAb"}, {"abcABC", "acAC"}, {"cbaBdC", "caCd"},
		{"bacABC", "acAC"}, {"cabdAC", "cabdAC"}, {"dacbCAD", "dbD"}} {
		n := String(path.First(path.Reduce(Parse(c[0]))))
		t.Log(c[0], n)
		if n != c[1] {
			t.Errorf("%s: %s, want %s", c[0], n, c[1])
		}
	}
	rng := rand.New(rand.NewSource(11))
	for range 300 {
		g := []Graph{path, Cycle(5), Cycle(4), NewGraph(3, [2]int{0, 1})}[rng.Intn(4)]
		w := randomWord(rng, len(g), 30)
		a, b := g.First(g.Reduce(w)), g.First(g.Reduce(shuffle(rng, g, w)))
		if !slices.Equal(a, b) {
			t.Errorf("%s: %s and %s", String(w), String(a), String(b))
		}
	}
}

func TestEuler(t *testing.T) {
	for _, c := range []struct {
		g    Graph
		want int
	}{{Path(4), 0}, {Cycle(5), 1}, {Cycle(4), 1}, {Cycle(3), 0}, {NewGraph(3), -2}, {Cycle(6), 1}} {
		if chi := c.g.Euler(); chi != c.want {
			t.Errorf("chi = %d, want %d, cliques %v", chi, c.want, c.g.Cliques())
		}
	}
	t.Log("cliques of the path", Path(4).Cliques())
}

func TestCompletion(t *testing.T) {
	rng := rand.New(rand.NewSource(12))
	trivial, largest := 0, 0
	for i := range 1000 {
		g := []Graph{Path(4), Cycle(5), Cycle(4)}[i%3]
		w := randomWord(rng, len(g), 8)
		if i%4 == 0 { // a word that is trivial
			w = shuffle(rng, g, nil)
		}
		short := g.Reduce(w)
		p := NewPartial(g, 1)
		end := p.Read(0, short)
		if !p.Local() {
			t.Fatalf("%s: the partial arrows do not commute", String(w))
		}
		p.Close()
		if !p.Whole() || !p.Local() {
			t.Fatalf("%s: no action", String(w))
		}
		// the word itself acts as its reduced word, and the start is fixed exactly if the element is 1
		if p.Read(0, w) != end || (end == 0) != (len(short) == 0) {
			t.Errorf("%s: end %d", String(w), end)
		}
		if len(short) == 0 {
			trivial++
		}
		largest = max(largest, p.Size())
	}
	t.Log("trivial words", trivial, "largest cover", largest)
}

func TestExamples(t *testing.T) {
	free := NewGraph(2)
	// the subgroup of a^2 and b
	x := NewPartial(free, 2)
	x.join(0, 0, 1)
	x.join(1, 0, 0)
	x.join(0, 2, 0)
	for _, w := range []string{"ab", "abA", "abab", "abaB"} {
		p := x.Copy()
		end := p.Read(0, Parse(w))
		before := p.Size()
		p.Close()
		t.Log(w, "vertices", before, "end", end, "steps", p.Step, "least", LeastIndex([]string{"aa", "b"}, w, 4))
	}
	for _, c := range []struct {
		g Graph
		w string
	}{{Path(3), "acb"}, {Path(4), "adAD"}, {Path(4), "acbd"}, {Path(4), "abcd"}, {Path(4), "acAC"}, {Cycle(5), "acebd"}, {Cycle(3), "abc"}} {
		p := NewPartial(c.g, 1)
		end := p.Read(0, c.g.Reduce(Parse(c.w)))
		missing := 0
		for v := range c.g {
			for _, to := range p.Step[2*v] {
				if to < 0 {
					missing++
				}
			}
		}
		p.Close()
		t.Log(c.w, "vertices", p.Size(), "end", end, "new arrows", missing, "steps", p.Step)
	}
}

func TestLeastIndex(t *testing.T) {
	free := NewGraph(2)
	x := NewPartial(free, 2)
	x.join(0, 0, 1)
	x.join(1, 0, 0)
	x.join(0, 2, 0)
	count := map[int]int{}
	inside := 0
	var sample = map[int][]string{}
	var walk func(w []Letter)
	walk = func(w []Letter) {
		if len(w) > 0 {
			q := 0
			for _, l := range w {
				if q >= 0 {
					q = x.Step[l][q]
				}
			}
			if q == 0 {
				inside++
			} else {
				n := LeastIndex([]string{"aa", "b"}, String(w), 4)
				count[n]++
				if len(sample[n]) < 12 {
					sample[n] = append(sample[n], String(w))
				}
			}
		}
		if len(w) == 5 {
			return
		}
		for l := range Letter(4) {
			if len(w) == 0 || w[len(w)-1] != l^1 {
				walk(append(slices.Clone(w), l))
			}
		}
	}
	walk(nil)
	t.Log("inside", inside, "least index", count, sample)
}

func TestSpecial(t *testing.T) {
	show := func(name string, r Report) { t.Logf("%s: %+v", name, r) }
	torus, klein, path, two := Study(Torus), Study(Klein), Study(PathSalvetti), Study(Genus2)
	show("torus", torus)
	show("Klein bottle", klein)
	show("path", path)
	show("genus 2", two)
	if !torus.Special() || !path.Special() || !two.Special() || klein.Special() {
		t.Error("special")
	}
	if two.Vertices != 4 || two.Edges != 12 || two.Squares != 6 || len(two.Hyperplanes) != 6 || len(two.Crossings) != 6 {
		t.Error("genus 2")
	}
	if klein.Embedded || !klein.TwoSided || !klein.Curved || len(klein.Hyperplanes) != 1 {
		t.Error("Klein bottle")
	}
	for i, r := range []Report{klein, Study(Moebius), Study(Direct, DirectGlue), Study(Inter, InterGlue)} {
		show("picture", r)
		good := []bool{r.Embedded, r.TwoSided, r.NoDirect, r.NoInter}
		if !r.Curved || good[i] {
			t.Error("picture", i)
		}
		for j := range good {
			// the strip of picture 2 has the fourth fault too
			if i > 0 && j != i && !good[j] && i != 2 {
				t.Error("picture", i, "fails also", j)
			}
		}
	}
}
