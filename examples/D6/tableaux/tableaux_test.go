package tableaux

import (
	"fmt"
	"math/big"
	"testing"
)

func factorial(n int) *big.Int { return new(big.Int).MulRange(1, int64(n)) }

// The sum of the squares of cor:ptab-sum-squares, and the hook length formula
// against the count of the chains.
func TestSumOfSquares(t *testing.T) {
	for n := 0; n <= 10; n++ {
		sum := new(big.Int)
		for _, p := range Partitions(n) {
			f := HookCount(p)
			if g := Chains(p, nil); f.Cmp(g) != 0 {
				t.Errorf("%v: hooks give %v, chains give %v", p, f, g)
			}
			sum.Add(sum, new(big.Int).Mul(f, f))
			if len(p.Up()) != len(p.Down())+1 {
				t.Errorf("%v has %d covers above and %d below", p, len(p.Up()), len(p.Down()))
			}
		}
		if sum.Cmp(factorial(n)) != 0 {
			t.Errorf("n = %d: the sum of the squares is %v", n, sum)
		}
	}
}

// Exercise exr:ptab-involution-compute: t_n in two ways for n <= 20.
func TestInvolutions(t *testing.T) {
	inv := Involutions(20)
	for n := 0; n <= 20; n++ {
		sum := new(big.Int)
		for _, p := range Partitions(n) {
			sum.Add(sum, HookCount(p))
		}
		if sum.Cmp(inv[n]) != 0 {
			t.Errorf("t_%d = %v, the tableaux give %v", n, inv[n], sum)
		}
	}
	if got := inv[20].String(); got != "23758664096" {
		t.Errorf("t_20 = %s", got)
	}
	if got := len(Partitions(20)); got != 627 {
		t.Errorf("p(20) = %d", got)
	}
}

// The closed walks of prop:ptab-closed-walks.
func TestClosedWalks(t *testing.T) {
	count := map[string]int{"[]": 1}
	byKey := map[string]Partition{"[]": nil}
	want := 1
	for step := 1; step <= 12; step++ {
		next := map[string]int{}
		for key, n := range count {
			p := byKey[key]
			for _, q := range append(p.Up(), p.Down()...) {
				k := fmt.Sprint([]int(q))
				byKey[k] = q
				next[k] += n
			}
		}
		count = next
		if step%2 == 0 {
			want *= step - 1
		}
		if got := count["[]"]; (step%2 == 0 && got != want) || (step%2 == 1 && got != 0) {
			t.Errorf("%d closed walks of length %d", got, step)
		}
	}
}

// skewTableaux returns all skew tableaux of shape lambda/mu with entries <= top.
func skewTableaux(lambda, mu Partition, top int) []map[Cell]int {
	var cells []Cell
	for i, a := range lambda {
		b := 0
		if i < len(mu) {
			b = mu[i]
		}
		for j := b; j < a; j++ {
			cells = append(cells, Cell{i, j})
		}
	}
	var out []map[Cell]int
	t := map[Cell]int{}
	var rec func(k int)
	rec = func(k int) {
		if k == len(cells) {
			c := make(map[Cell]int, len(t))
			for q, v := range t {
				c[q] = v
			}
			out = append(out, c)
			return
		}
		c := cells[k]
		for v := max(1, t[Cell{c.Row, c.Col - 1}], t[Cell{c.Row - 1, c.Col}]+1); v <= top; v++ {
			t[c] = v
			rec(k + 1)
			delete(t, c)
		}
	}
	rec(0)
	return out
}

func skewShapes(size int, visit func(lambda, mu Partition)) {
	for n := 0; n <= size; n++ {
		for _, lambda := range Partitions(n) {
			for k := 0; k <= n; k++ {
				for _, mu := range Partitions(k) {
					if lambda.Contains(mu) {
						visit(lambda, mu)
					}
				}
			}
		}
	}
}

// The involution keeps skew tableaux, is its own inverse and exchanges the
// numbers of entries i and i + 1.
func TestBenderKnuth(t *testing.T) {
	skewShapes(6, func(lambda, mu Partition) {
		for _, a := range skewTableaux(lambda, mu, 3) {
			for i := 1; i <= 2; i++ {
				b := BenderKnuth(a, i)
				var na, nb [5]int
				for c, v := range b {
					nb[v]++
					na[a[c]]++
					if r, ok := b[Cell{c.Row, c.Col + 1}]; ok && r < v {
						t.Fatalf("%v is no skew tableau", b)
					}
					if r, ok := b[Cell{c.Row + 1, c.Col}]; ok && r <= v {
						t.Fatalf("%v is no skew tableau", b)
					}
				}
				if na[i] != nb[i+1] || na[i+1] != nb[i] {
					t.Fatalf("weights %v and %v for i = %d", na, nb, i)
				}
				if fmt.Sprint(BenderKnuth(b, i)) != fmt.Sprint(a) {
					t.Fatalf("not an involution on %v", a)
				}
			}
		}
	})
}

// reverse calls visit for all reverse plane partitions of a shape with sum <= n.
func reverse(shape Partition, n int, visit func(Filling)) {
	a := zero(shape)
	var rec func(i, j, left int)
	rec = func(i, j, left int) {
		if i == len(shape) {
			visit(a)
			return
		}
		if j == shape[i] {
			rec(i+1, 0, left)
			return
		}
		low := 0
		if j > 0 {
			low = a[i][j-1]
		}
		if i > 0 {
			low = max(low, a[i-1][j])
		}
		for v := low; v <= left; v++ {
			a[i][j] = v
			rec(i, j+1, left-v)
		}
		a[i][j] = 0
	}
	rec(0, 0, n)
}

// tables counts the tables m with sum of h(c) m(c) = 0, ..., n.
func tables(shape Partition, n int) []int {
	c := make([]int, n+1)
	c[0] = 1
	for i, a := range shape {
		for j := range a {
			h := shape.Hook(Cell{i, j})
			for k := h; k <= n; k++ {
				c[k] += c[k-h]
			}
		}
	}
	return c
}

// The bijection of Hillman and Grassl for all fillings of size <= 8 of four
// shapes: the size, the inverse, and the number of different tables.
func TestHillmanGrassl(t *testing.T) {
	const n = 8
	for _, shape := range []Partition{{3, 2}, {2, 2, 1}, {3, 2, 1}, {3, 3}} {
		got := make([]int, n+1)
		seen := map[string]bool{}
		reverse(shape, n, func(a Filling) {
			m := HillmanGrassl(shape, a)
			size := 0
			for i := range m {
				for j, v := range m[i] {
					size += v * shape.Hook(Cell{i, j})
				}
			}
			if size != a.Sum() {
				t.Fatalf("%v: size %d and hooks %d", a, a.Sum(), size)
			}
			if b, ok := Inverse(shape, m); !ok || fmt.Sprint(b) != fmt.Sprint(a) {
				t.Fatalf("%v: the inverse gives %v", a, b)
			}
			if key := fmt.Sprint(m); seen[key] {
				t.Fatalf("the table %v occurs twice", m)
			} else {
				seen[key] = true
			}
			got[size]++
		})
		if want := tables(shape, n); fmt.Sprint(got) != fmt.Sprint(want) {
			t.Errorf("%v: %v fillings, %v tables", shape, got, want)
		}
	}
}

// The example ex:ptab-paths.
func TestPaths(t *testing.T) {
	m := HillmanGrassl(Partition{3, 2}, Filling{{0, 1, 2}, {1, 2}})
	if got := fmt.Sprint(m); got != "[[0 1 1] [1 0]]" {
		t.Errorf("the table is %s", got)
	}
}

// Naruse's formula for all skew shapes with at most 7 cells in lambda, and for
// the staircase of prop:ptab-zigzag with m = 4.
func TestNaruse(t *testing.T) {
	check := func(lambda, mu Partition) {
		if got, want := Naruse(lambda, mu), Chains(lambda, mu); got.Cmp(new(big.Rat).SetInt(want)) != 0 {
			t.Errorf("%v/%v: %v and %v", lambda, mu, got, want)
		}
	}
	skewShapes(7, check)
	check(Partition{4, 3, 2, 1}, Partition{2, 1})
	if got := Chains(Partition{4, 3, 2, 1}, Partition{2, 1}); got.Int64() != 272 {
		t.Errorf("the staircase has %v tableaux", got)
	}
	if got := len(Excited(Partition{4, 3, 2, 1}, Partition{2, 1})); got != 5 {
		t.Errorf("%d excited diagrams", got)
	}
}
