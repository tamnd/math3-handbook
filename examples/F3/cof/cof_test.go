package cof

import (
	"math/rand"
	"testing"

	"github.com/tamnd/math3-handbook/examples/F3/cnf"
)

var (
	one   = cnf.Nat(1)
	omega = cnf.Omega()
)

func eq(a, b cnf.Ord) bool { return cnf.Compare(a, b) == 0 }

func TestSmallCofinalities(t *testing.T) {
	w2 := cnf.Add(omega, omega)
	cases := []struct {
		a, cf cnf.Ord
	}{
		{nil, nil},
		{cnf.Nat(7), one},
		{omega, omega},
		{cnf.Add(omega, one), one},
		{w2, omega},
		{cnf.Mul(omega, omega), omega},
		{cnf.OmegaPow(omega), omega},
		{cnf.Add(cnf.OmegaPow(omega), cnf.Nat(3)), one},
	}
	for _, c := range cases {
		if got := Cof(c.a); !eq(got, c.cf) {
			t.Errorf("cf %v = %v, want %v", c.a, got, c.cf)
		}
	}
	seqs := []struct {
		a    cnf.Ord
		n    uint64
		want cnf.Ord
	}{
		{omega, 5, cnf.Nat(5)},
		{w2, 3, cnf.Add(omega, cnf.Nat(3))},
		{cnf.Mul(omega, omega), 3, cnf.Mul(omega, cnf.Nat(3))},
		{cnf.OmegaPow(omega), 3, cnf.OmegaPow(cnf.Nat(3))},
		{cnf.OmegaPow(cnf.OmegaPow(omega)), 2, cnf.OmegaPow(cnf.OmegaPow(cnf.Nat(2)))},
	}
	for _, s := range seqs {
		if got := Seq(s.a, s.n); !eq(got, s.want) {
			t.Errorf("%v[%d] = %v, want %v", s.a, s.n, got, s.want)
		}
	}
}

func random(r *rand.Rand, depth int) cnf.Ord {
	if depth == 0 || r.Intn(3) == 0 {
		return cnf.Nat(uint64(r.Intn(4)))
	}
	var o cnf.Ord
	for k := 1 + r.Intn(3); k > 0; k-- {
		o = cnf.Add(o, cnf.Ord{{Exp: random(r, depth-1), Coef: uint64(1 + r.Intn(3))}})
	}
	return o
}

// The sequence of a limit lies below it, increases and is cofinal: each smaller ordinal is passed.
func TestSequencesAreCofinal(t *testing.T) {
	r := rand.New(rand.NewSource(8))
	limits := 0
	for trial := 0; trial < 3000; trial++ {
		a := random(r, 3)
		if !a.IsLimit() {
			continue
		}
		limits++
		if !eq(Cof(a), omega) {
			t.Fatalf("cf %v is not ω", a)
		}
		for n := uint64(0); n < 8; n++ {
			s := Seq(a, n)
			if !s.Valid() || cnf.Compare(s, a) >= 0 || cnf.Compare(s, Seq(a, n+1)) >= 0 {
				t.Fatalf("%v: bad term %d, %v", a, n, s)
			}
		}
		b := random(r, 3)
		if cnf.Compare(b, a) >= 0 {
			continue
		}
		passed := false
		for n := uint64(0); n < 40 && !passed; n++ {
			passed = cnf.Compare(b, Seq(a, n)) < 0
		}
		if !passed {
			t.Fatalf("the sequence of %v does not pass %v", a, b)
		}
	}
	if limits < 500 {
		t.Fatalf("only %d limits", limits)
	}
}

// all calls fn on each map from the sum of kappa to the product of lambda.
func all(kappa, lambda []int, fn func(f func(i, j int) []int)) {
	var dom [][2]int
	for i, k := range kappa {
		for j := 0; j < k; j++ {
			dom = append(dom, [2]int{i, j})
		}
	}
	var prod [][]int
	var rec func(t []int)
	rec = func(t []int) {
		if len(t) == len(lambda) {
			prod = append(prod, append([]int{}, t...))
			return
		}
		for v := 0; v < lambda[len(t)]; v++ {
			rec(append(t, v))
		}
	}
	rec(nil)
	choice := make([]int, len(dom))
	for {
		img := map[[2]int][]int{}
		for x, p := range dom {
			img[p] = prod[choice[x]]
		}
		fn(func(i, j int) []int { return img[[2]int{i, j}] })
		x := 0
		for x < len(dom) && choice[x] == len(prod)-1 {
			choice[x] = 0
			x++
		}
		if x == len(dom) {
			return
		}
		choice[x]++
	}
}

func missed(kappa []int, f func(i, j int) []int, d []int) bool {
	for i, k := range kappa {
		for j := 0; j < k; j++ {
			same := true
			for c := range d {
				same = same && f(i, j)[c] == d[c]
			}
			if same {
				return false
			}
		}
	}
	return true
}

// For small families, the diagonal point is new for each map from the sum to the product.
func TestDiagonalAllMaps(t *testing.T) {
	families := [][2][]int{
		{{1, 2}, {2, 3}},
		{{0, 1, 1}, {1, 2, 2}},
		{{1, 1, 1}, {2, 2, 2}},
		{{2, 1}, {3, 2}},
	}
	for _, fam := range families {
		count := 0
		all(fam[0], fam[1], func(f func(i, j int) []int) {
			count++
			if d := Diagonal(fam[0], fam[1], f); !missed(fam[0], f, d) {
				t.Fatalf("%v: %v is in the image", fam, d)
			}
		})
		if count == 0 {
			t.Fatalf("%v: no maps", fam)
		}
	}
}

func TestDiagonalRandom(t *testing.T) {
	r := rand.New(rand.NewSource(27))
	for trial := 0; trial < 2000; trial++ {
		n := 1 + r.Intn(5)
		kappa, lambda := make([]int, n), make([]int, n)
		for i := range kappa {
			kappa[i] = r.Intn(5)
			lambda[i] = kappa[i] + 1 + r.Intn(3)
		}
		img := map[[2]int][]int{}
		for i := range kappa {
			for j := 0; j < kappa[i]; j++ {
				t := make([]int, n)
				for c := range t {
					t[c] = r.Intn(lambda[c])
				}
				img[[2]int{i, j}] = t
			}
		}
		f := func(i, j int) []int { return img[[2]int{i, j}] }
		d := Diagonal(kappa, lambda, f)
		for i := range d {
			if d[i] < 0 || d[i] >= lambda[i] {
				t.Fatalf("entry %d of %v is out of range", i, d)
			}
		}
		if !missed(kappa, f, d) {
			t.Fatalf("%v is in the image", d)
		}
	}
}
