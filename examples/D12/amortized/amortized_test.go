package amortized

import (
	"math/bits"
	"math/rand"
	"slices"
	"testing"
)

const maxN = 100000

func TestFlag(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	for n := 0; n <= 2000; n++ {
		a := make([]int, n)
		for i := range a {
			a[i] = r.Intn(3)
		}
		want := slices.Clone(a)
		slices.Sort(want)
		if s := Flag(a); s != n {
			t.Fatalf("n=%d: %d passes, want n", n, s)
		}
		if !slices.Equal(a, want) {
			t.Fatalf("n=%d: not sorted: %v", n, a)
		}
	}
}

func TestCounter(t *testing.T) {
	var c Counter
	for n := 1; n <= maxN; n++ {
		c.Increment()
		if c.Value() != n && n < 5000 {
			t.Fatalf("value %d after %d increments", c.Value(), n)
		}
		// Theorem: n increments flip 2n − s(n) < 2n bits, s(n) the number of ones of n.
		if c.Steps != 2*n-bits.OnesCount(uint(n)) || c.Steps >= 2*n {
			t.Fatalf("n=%d: %d flips", n, c.Steps)
		}
	}
}

func TestAppend(t *testing.T) {
	var d Array
	for n := 1; n <= maxN; n++ {
		d.Append(n)
		if d.Steps >= 3*n {
			t.Fatalf("n=%d: %d steps, bound 3n", n, d.Steps)
		}
	}
	for i := 0; i < maxN; i++ {
		if d.Get(i) != i+1 {
			t.Fatalf("item %d is %d", i, d.Get(i))
		}
	}
}

func TestAppendDelete(t *testing.T) {
	r := rand.New(rand.NewSource(2))
	var d Array
	var ref []int
	for m := 1; m <= maxN; m++ {
		before := d.Steps
		phi := d.Potential()
		if len(ref) > 0 && r.Intn(2) == 0 {
			if x := d.Delete(); x != ref[len(ref)-1] {
				t.Fatalf("delete gave %d, want %d", x, ref[len(ref)-1])
			}
			ref = ref[:len(ref)-1]
		} else {
			d.Append(m)
			ref = append(ref, m)
		}
		// Amortized cost = actual cost + change of Φ ≤ 3, and 4n ≥ c unless the array is empty.
		if 2*(d.Steps-before)+d.Potential()-phi > 6 {
			t.Fatalf("m=%d: amortized cost above 3", m)
		}
		if d.Steps > 3*m || d.Potential() < 0 || (d.n > 0 && 4*d.n < d.Cap()) {
			t.Fatalf("m=%d: steps %d, n %d, cap %d", m, d.Steps, d.n, d.Cap())
		}
		if d.Len() != len(ref) {
			t.Fatalf("m=%d: length %d, want %d", m, d.Len(), len(ref))
		}
	}
}

func TestQueue(t *testing.T) {
	r := rand.New(rand.NewSource(3))
	var q Queue
	var ref []int
	for m := 1; m <= maxN; m++ {
		if r.Intn(3) == 0 {
			x, ok := q.Dequeue()
			if ok != (len(ref) > 0) || (ok && x != ref[0]) {
				t.Fatalf("m=%d: dequeue gave %d %v", m, x, ok)
			}
			if ok {
				ref = ref[1:]
			}
		} else {
			q.Enqueue(m)
			ref = append(ref, m)
		}
		if q.Len() != len(ref) || q.Steps > 3*m {
			t.Fatalf("m=%d: length %d, steps %d", m, q.Len(), q.Steps)
		}
	}
}
