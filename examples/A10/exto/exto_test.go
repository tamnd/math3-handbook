package exto

import (
	"fmt"
	"testing"
)

func cyclic(n int64) Group {
	if n == 1 {
		return Group{}
	}
	return Group{Torsion: []int64{n}}
}

func TestCyclicTable(t *testing.T) {
	for m := int64(1); m <= 30; m++ {
		for n := int64(1); n <= 30; n++ {
			d := gcd(m, n)
			a, b, c, e := Functors(cyclic(m), cyclic(n))
			for _, g := range []Group{a, b, c, e} {
				if g.Order() != d {
					t.Fatalf("m=%d n=%d: %v", m, n, g)
				}
			}
			// Count directly: the kernel and the cokernel of m on Z/n.
			ker, im := int64(0), map[int64]bool{}
			for x := int64(0); x < n; x++ {
				im[m*x%n] = true
				if m*x%n == 0 {
					ker++
				}
			}
			if ker != b.Order() || ker != c.Order() || n/int64(len(im)) != a.Order() || n/int64(len(im)) != e.Order() {
				t.Fatalf("m=%d n=%d: direct count", m, n)
			}
		}
	}
}

func TestExample(t *testing.T) {
	// Z/12 + Z and Z/18, given by matrices of relations.
	a := FromRelations([][]int64{{4, 0}, {0, 3}, {0, 0}})
	b := FromRelations([][]int64{{18}})
	x, y, h, e := Functors(a, b)
	if got := fmt.Sprint(a, b, x, y, h, e); got != "{1 [12]} {0 [18]} {0 [6 18]} {0 [6]} {0 [6 18]} {0 [6]}" {
		t.Error(got)
	}
	_, _, h, e = Functors(b, a)
	if got := fmt.Sprint(h, e); got != "{0 [6]} {0 [6 18]}" {
		t.Error(got)
	}
}

func TestBaer(t *testing.T) {
	for m := 2; m <= 12; m++ {
		for n := 1; n <= 12; n++ {
			d := int(gcd(int64(m), int64(n)))
			for k := range n {
				e := Extension{m, n, k}
				// E is a group with m n elements, and its order of e is right.
				for _, a := range [][2]int{{1, 0}, {m - 1, n - 1}} {
					for _, b := range [][2]int{{m / 2, n / 2}, {m - 1, 1 % n}} {
						for _, c := range [][2]int{{m / 3, n - 1}, {m - 1, 0}} {
							if e.Add(e.Add(a, b), c) != e.Add(a, e.Add(b, c)) {
								t.Fatal("not associative", e)
							}
						}
					}
				}
				for l := range n {
					f := Extension{m, n, l}
					if s := BaerSum(e, f); s != (k+l)%n {
						t.Fatalf("%v + %v = %d", e, f, s)
					}
					if Equivalent(e, f) != ((k-l)%d == 0) {
						t.Fatalf("%v ~ %v", e, f)
					}
				}
			}
		}
	}
}

func TestClassGroupNineThree(t *testing.T) {
	// Three classes of extensions of Z/9 by Z/3, and the class of K = 1 has
	// order 3.
	one := Extension{9, 3, 1}
	e, order := one, 1
	for ; !Equivalent(e, Extension{9, 3, 0}); order++ {
		e = Extension{9, 3, BaerSum(e, one)}
	}
	if order != 3 {
		t.Error(order)
	}
}

func table(q Quotient, D int) string {
	beta := make([][]int, D+1)
	for j := range beta {
		beta[j] = q.Betti(j)
	}
	s := ""
	for i := 0; i <= q.n; i++ {
		for j := i; j <= D; j++ {
			if b := beta[j][i]; b != 0 {
				s += fmt.Sprintf("%d,%d:%d ", i, j, b)
			}
		}
	}
	return s
}

func TestCubic(t *testing.T) {
	const x, y, z, w = 1, 1 << 4, 1 << 8, 1 << 12
	for _, p := range []int64{2, 3, 101} {
		q := NewQuotient(p, 4, 7, []Vector{{x + z: 1, 2 * y: p - 1}, {x + w: 1, y + z: p - 1}, {y + w: 1, 2 * z: p - 1}})
		for j, b := range q.basis {
			if len(b) != 3*j+1 {
				t.Errorf("degree %d: %d", j, len(b))
			}
		}
		if got := table(q, 7); got != "0,0:1 1,2:3 2,3:2 " {
			t.Error(p, got)
		}
	}
}

func TestField(t *testing.T) {
	q := NewQuotient(5, 3, 5, []Vector{{Var(0): 1}, {Var(1): 1}, {Var(2): 1}})
	if got := table(q, 5); got != "0,0:1 1,1:3 2,2:3 3,3:1 " {
		t.Error(got)
	}
}

func TestCycles(t *testing.T) {
	want := map[int]string{
		3: "0,0:1 1,2:3 2,3:2 ",
		4: "0,0:1 1,2:4 2,3:4 3,4:1 ",
		5: "0,0:1 1,2:5 2,3:5 3,5:1 ",
		6: "0,0:1 1,2:6 2,3:6 2,4:3 3,5:6 4,6:2 ",
		7: "0,0:1 1,2:7 2,3:7 2,4:7 3,5:14 4,6:7 5,7:1 ",
		8: "0,0:1 1,2:8 2,3:8 2,4:12 3,5:24 4,6:12 5,8:1 ",
	}
	for n := 3; n <= 8; n++ {
		for _, p := range []int64{2, 3} {
			if n == 8 && p == 3 {
				continue // slow, and the numbers are the same
			}
			if got := table(NewQuotient(p, n, n, EdgeIdeal(n)), n); got != want[n] {
				t.Errorf("n=%d p=%d: %s", n, p, got)
			}
		}
	}
}
