package cm

import (
	"math/big"
	"reflect"
	"testing"
)

func TestClassNumbers(t *testing.T) {
	want := map[int64]int{-3: 1, -4: 1, -7: 1, -15: 2, -20: 2, -23: 3, -24: 2, -56: 4}
	for d, h := range want {
		got, err := ClassNumber(d)
		if err != nil || got != h {
			t.Errorf("h(%d) = %d, %v; want %d", d, got, err, h)
		}
	}
	if _, err := ClassNumber(-5); err != ErrDisc {
		t.Errorf("h(-5): want ErrDisc, got %v", err)
	}
}

func TestClassNumberOne(t *testing.T) {
	var got []int64
	for d := int64(-3); d >= -200; d-- {
		if h, err := ClassNumber(d); err == nil && h == 1 {
			got = append(got, d)
		}
	}
	want := []int64{-3, -4, -7, -8, -11, -12, -16, -19, -27, -28, -43, -67, -163}
	if !reflect.DeepEqual(got, want) {
		t.Errorf("class number one: got %v, want %v", got, want)
	}
}

func TestReducedForms(t *testing.T) {
	got, _ := ReducedForms(-23)
	want := []Form{{1, 1, 6}, {2, -1, 3}, {2, 1, 3}}
	if !reflect.DeepEqual(got, want) {
		t.Errorf("forms(-23) = %v, want %v", got, want)
	}
	if r := Reduce(Form{21, 34, 14}); r != (Form{1, 0, 5}) {
		t.Errorf("Reduce[21,34,14] = %v", r)
	}
	if r := Reduce(Form{3, 4, 3}); r != (Form{2, 2, 3}) {
		t.Errorf("Reduce[3,4,3] = %v", r)
	}
}

// nearInt reports whether z is within 1e-30 of the integer n.
func nearInt(z Complex, n *big.Int) bool {
	eps := new(big.Float).SetFloat64(1e-30)
	d := new(big.Float).Sub(z.Re, new(big.Float).SetInt(n))
	return d.Abs(d).Cmp(eps) < 0 && new(big.Float).Abs(z.Im).Cmp(eps) < 0
}

func TestJ(t *testing.T) {
	cube := func(n int64) *big.Int { b := big.NewInt(n); return b.Mul(b, new(big.Int).Mul(b, b)) }
	cases := []struct {
		f Form
		j *big.Int
	}{
		{Form{1, 1, 1}, big.NewInt(0)},
		{Form{1, 0, 1}, big.NewInt(1728)},
		{Form{1, 1, 2}, big.NewInt(-3375)},
		{Form{1, 0, 2}, big.NewInt(8000)},
		{Form{1, 1, 3}, cube(-32)},
		{Form{1, 0, 3}, new(big.Int).Mul(big.NewInt(2), cube(30))},
		{Form{1, 0, 4}, cube(66)},
		{Form{1, 1, 5}, cube(-96)},
		{Form{1, 1, 7}, new(big.Int).Mul(big.NewInt(3), cube(-160))},
		{Form{1, 0, 7}, cube(255)},
		{Form{1, 1, 11}, cube(-960)},
		{Form{1, 1, 17}, cube(-5280)},
		{Form{1, 1, 41}, cube(-640320)},
	}
	for _, c := range cases {
		j, err := J(c.f, 256)
		if err != nil || !nearInt(j, c.j) {
			t.Errorf("j(%v) = %s + %s i, %v; want %s", c.f, j.Re.Text('g', 30), j.Im.Text('g', 30), err, c.j)
		}
	}
	if _, err := J(Form{3, 4, 3}, 64); err != ErrNotReduced {
		t.Errorf("J of an unreduced form: want ErrNotReduced, got %v", err)
	}
}

func TestHilbert(t *testing.T) {
	cases := map[int64][]int64{
		-15: {-121287375, 191025, 1},
		-20: {-681472000, -1264000, 1},
		-23: {12771880859375, -5151296875, 3491750, 1},
	}
	for d, w := range cases {
		got, err := Hilbert(d, 256)
		if err != nil || len(got) != len(w) {
			t.Fatalf("H_%d: %v, %v", d, got, err)
		}
		for i := range w {
			if got[i].Cmp(big.NewInt(w[i])) != 0 {
				t.Errorf("H_%d coefficient %d = %s, want %d", d, i, got[i], w[i])
			}
		}
	}
	if got, _ := Hilbert(-23, 256); len(got)-1 != 3 {
		t.Errorf("deg H_-23 = %d, want 3", len(got)-1)
	}
}
