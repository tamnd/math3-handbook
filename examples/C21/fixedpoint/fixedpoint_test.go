package fixedpoint

import (
	"math"
	"math/rand"
	"testing"
)

// The grid V_k has k^n Kuhn cells: each has the volume 1/n! in the coordinates y, and Y_k has the volume k^n/n!.
func TestCellCount(t *testing.T) {
	for n := 1; n <= 3; n++ {
		for k := 1; k <= 5; k++ {
			count := 0
			Cells(n, k, func(z, pi []int) { count++ })
			want := 1
			for i := 0; i < n; i++ {
				want *= k
			}
			if count != want {
				t.Fatalf("n=%d k=%d: %d cells, want %d", n, k, count, want)
			}
		}
	}
}

// Every facet that is not on the boundary lies in exactly two cells, and Pivot finds the second one.
func TestPivotIsInvolution(t *testing.T) {
	for n := 1; n <= 3; n++ {
		k := 4
		Cells(n, k, func(z, pi []int) {
			for j := 0; j <= n; j++ {
				nz, npi, pos := Pivot(z, pi, j)
				if !IsCell(nz, npi, k) {
					continue
				}
				bz, bpi, bpos := Pivot(nz, npi, pos)
				if !equal(bz, z) || !equal(bpi, pi) || bpos != j {
					t.Fatalf("pivot of (%v,%v) at %d does not return", z, pi, j)
				}
			}
		})
	}
}

func equal(a, b []int) bool {
	if len(a) != len(b) {
		return false
	}
	for i := range a {
		if a[i] != b[i] {
			return false
		}
	}
	return true
}

// thm:nfix-sperner: every Sperner labeling has an odd number of fully labeled cells.
func TestSpernerOdd(t *testing.T) {
	rng := rand.New(rand.NewSource(3))
	for _, nk := range [][2]int{{2, 6}, {3, 4}} {
		n, k := nk[0], nk[1]
		for trial := 0; trial < 1000; trial++ {
			label := map[string]int{}
			get := func(v []int) int {
				key := ""
				for _, a := range v {
					key += string(rune(a + 'a'))
				}
				if l, ok := label[key]; ok {
					return l
				}
				var supp []int
				for i, a := range v {
					if a > 0 {
						supp = append(supp, i)
					}
				}
				l := supp[rng.Intn(len(supp))]
				label[key] = l
				return l
			}
			full := 0
			Cells(n, k, func(z, pi []int) {
				pts := Points(z, pi, k)
				ls := make([]int, len(pts))
				for i, v := range pts {
					ls[i] = get(v)
				}
				if FullyLabeled(ls) {
					full++
				}
			})
			if full%2 != 1 {
				t.Fatalf("n=%d k=%d trial %d: %d fully labeled cells", n, k, trial, full)
			}
		}
	}
}

func rotate(x []float64) []float64 { return []float64{x[1], x[2], x[0]} }

// The table of the section "A labeling that we can compute" for the rotation on V_3.
func TestRotationLabels(t *testing.T) {
	want := map[[3]int]int{
		{3, 0, 0}: 0, {2, 1, 0}: 0, {1, 2, 0}: 1, {0, 3, 0}: 1, {2, 0, 1}: 0,
		{1, 1, 1}: 0, {0, 2, 1}: 1, {1, 0, 2}: 0, {0, 1, 2}: 2, {0, 0, 3}: 2,
	}
	for v, l := range want {
		if got := BrouwerLabel(rotate, v[:], 3); got != l {
			t.Fatalf("label of %v is %d, want %d", v, got, l)
		}
	}
}

// The walk ends at a fully labeled cell, and its points are delta-approximate fixed points.
func TestDoorWalk(t *testing.T) {
	for _, k := range []int{3, 10, 50} {
		r := DoorWalk(rotate, 2, k)
		for _, x := range r.X {
			// The rotation has the Lipschitz constant 1 in the maximum norm, so delta = 2(1/k + 1/k).
			if d := SupDist(rotate, x); d > 4/float64(k)+1e-12 {
				t.Fatalf("k=%d: |f(x)-x| = %v", k, d)
			}
		}
		if r.Steps > 2*(k+1)*(k+1) {
			t.Fatalf("k=%d: %d steps", k, r.Steps)
		}
	}
	// For n = 3 a map with the fixed point (0.1, 0.2, 0.3, 0.4): f(x) = (x + c)/2.
	c := []float64{0.1, 0.2, 0.3, 0.4}
	half := func(x []float64) []float64 {
		y := make([]float64, 4)
		for i := range y {
			y[i] = (x[i] + c[i]) / 2
		}
		return y
	}
	r := DoorWalk(half, 3, 40)
	for _, x := range r.X {
		for i := range x {
			if math.Abs(x[i]-c[i]) > 0.225 {
				t.Fatalf("point %v is far from %v", x, c)
			}
		}
	}
}

// For n = 2 and k = 3 the start cell has the points (3,0,1), (3,1,0), (4,0,0), as in chk:nfix-complexity.
func TestStartCell(t *testing.T) {
	pts := Points([]int{3, 3}, []int{2, 1}, 4)
	want := [][]int{{3, 0, 1}, {3, 1, 0}, {4, 0, 0}}
	for i := range want {
		if !equal(pts[i], want[i]) {
			t.Fatalf("point %d is %v, want %v", i, pts[i], want[i])
		}
	}
}

// Matching pennies: the Nash map fixes (1/2, 1/2) and moves every other profile on the grid.
func TestMatchingPennies(t *testing.T) {
	A := [][]float64{{1, -1}, {-1, 1}}
	B := [][]float64{{-1, 1}, {1, -1}}
	h := []float64{0.5, 0.5}
	np, nq := NashMap(A, B, h, h)
	if math.Abs(np[0]-0.5) > 1e-15 || math.Abs(nq[0]-0.5) > 1e-15 {
		t.Fatalf("phi(1/2, 1/2) = %v, %v", np, nq)
	}
	for i := 0; i <= 10; i++ {
		for j := 0; j <= 10; j++ {
			if i == 5 && j == 5 {
				continue
			}
			p := []float64{float64(i) / 10, 1 - float64(i)/10}
			q := []float64{float64(j) / 10, 1 - float64(j)/10}
			np, nq := NashMap(A, B, p, q)
			if math.Abs(np[0]-p[0])+math.Abs(nq[0]-q[0]) < 1e-12 {
				t.Fatalf("(%v, %v) is fixed", p[0], q[0])
			}
		}
	}
}

// Battle of the sexes of ex:nfix-bos: the three fixed points.
func TestBoS(t *testing.T) {
	A := [][]float64{{2, 0}, {0, 1}}
	B := [][]float64{{1, 0}, {0, 2}}
	for _, pq := range [][2]float64{{1, 1}, {0, 0}, {2.0 / 3, 1.0 / 3}} {
		p := []float64{pq[0], 1 - pq[0]}
		q := []float64{pq[1], 1 - pq[1]}
		np, nq := NashMap(A, B, p, q)
		if math.Abs(np[0]-p[0]) > 1e-12 || math.Abs(nq[0]-q[0]) > 1e-12 {
			t.Fatalf("(%v, %v) is not fixed", pq[0], pq[1])
		}
	}
}

// Rock, paper, scissors: the door walk on the diagonal finds an approximate symmetric equilibrium.
func TestRockPaperScissors(t *testing.T) {
	A := [][]float64{{0, -1, 1}, {1, 0, -1}, {-1, 1, 0}}
	f := SymmetricMap(A)
	r := DoorWalk(f, 2, 200)
	for _, x := range r.X {
		t.Logf("x=%.4f regret=%.3g", x, Regret(A, x))
		if reg := Regret(A, x); reg > 0.1 {
			t.Fatalf("regret %v at %v", reg, x)
		}
	}
}

// The map of exr:nfix-door-walk-compute.
func exerciseMap(x []float64) []float64 {
	s := 1 + x[0]*x[0] + x[1]*x[1] + x[2]*x[2]
	return []float64{(x[0] + x[1]*x[1]) / s, (x[1] + x[2]*x[2]) / s, (x[2] + x[0]*x[0]) / s}
}

func TestExercise(t *testing.T) {
	for _, k := range []int{10, 100, 1000} {
		r := DoorWalk(exerciseMap, 2, k)
		d := 0.0
		for _, x := range r.X {
			d = math.Max(d, SupDist(exerciseMap, x))
		}
		t.Logf("k=%d steps=%d evals=%d cell=%.4f maxdist=%.3g", k, r.Steps, r.Evals, r.X, d)
		if d > 6/float64(k) {
			t.Fatalf("k=%d: |f(x)-x| = %v", k, d)
		}
	}
}
