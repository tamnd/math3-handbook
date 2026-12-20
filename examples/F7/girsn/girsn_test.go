package girsn

import (
	"testing"

	"github.com/tamnd/math3-handbook/examples/F7/ulc"
)

func TestAck(t *testing.T) {
	for m := 0; m <= 3; m++ {
		for n := 0; n <= 3; n++ {
			v, _, ok := AckF(m, n, 100000)
			if !ok || v != AckSpec(m, n) {
				t.Errorf("ack %d %d = %d, %v; want %d", m, n, v, ok, AckSpec(m, n))
			}
		}
	}
}

func TestLongestCycle(t *testing.T) {
	if _, err := NewLongest(100).Nu(ulc.P("(λx.x x) (λx.x x)")); err == nil {
		t.Error("ν of Ω: no error")
	}
}

func TestLeastHasNoAbstraction(t *testing.T) {
	u, err := Close([]*ulc.Term{ulc.P("(λx.x x) (λy.y)"), ulc.P("x ((λy.y) z)")}, 100)
	if err != nil {
		t.Fatal(err)
	}
	r := u.Least()
	if s := u.Check(r); s != "" {
		t.Error(s)
	}
	for i, m := range u.Terms {
		if r[i] && m.Kind == ulc.Lam {
			t.Errorf("%s is in the least set", ulc.Show(m))
		}
	}
}
