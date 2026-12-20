package priority

import (
	"reflect"
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/F5/hier"
	"github.com/tamnd/math3-handbook/examples/F5/regm"
)

// The run of Post's construction in Section 11.4: S = {1, 6, 9}.
func TestSimple(t *testing.T) {
	got := Simple(PostList, 40)
	want := []Pick{{E: 0, X: 1, Stage: 2}, {E: 2, X: 6, Stage: 10}, {E: 4, X: 9, Stage: 14}}
	if !reflect.DeepEqual(got, want) {
		t.Fatalf("Simple(PostList, 40) = %v; want %v", got, want)
	}
	// W_1 = ∅ and W_3 = {0, 1, 2, 3} have no element above 2e.
	for x := 0; x < 40; x++ {
		if InW(regm.Loop, x, 40) || InW(UpToThree, x, 40) != (x <= 3) {
			t.Errorf("W_1 or W_3 is wrong at %d", x)
		}
	}
	// HaltsIfEven halts on 6 after 10 steps, HaltsIfOdd on 9 after 14.
	if r := regm.Run(regm.HaltsIfEven, 100, 6); !r.Halted || r.Steps != 10 {
		t.Errorf("HaltsIfEven on 6: %+v", r)
	}
	if r := regm.Run(PostList[4], 100, 9); !r.Halted || r.Steps != 14 {
		t.Errorf("HaltsIfOdd on 9: %+v", r)
	}
	// S has at most e elements in [0, 2e] (thm:tdeg-post-simple), here for
	// the first 30 plain programs and 300 stages.
	picks := Simple(FirstPlain(30), 300)
	for e := range 30 {
		n := 0
		for _, p := range picks {
			if p.X <= 2*e {
				n++
			}
		}
		if n > e {
			t.Errorf("S has %d elements in [0, %d]", n, 2*e)
		}
	}
}

// The back and forth of Section 11.3, with A the even numbers, B the
// multiples of 3, f(x) = x + ⌊x/2⌋ and g(y) = 2y or 2y + 1.
func TestBackForth(t *testing.T) {
	got := BackForth(F, G, 10)
	want := []Match{
		{0, 0, false, []int{0}}, {3, 1, true, []int{3}}, {1, 4, false, []int{1, 4}},
		{5, 2, true, []int{5}}, {2, 3, false, []int{3}}, {11, 5, true, []int{11}},
		{4, 6, false, []int{6}}, {15, 7, true, []int{15}}, {6, 9, false, []int{9}},
		{17, 8, true, []int{17}},
	}
	if !reflect.DeepEqual(got, want) {
		t.Fatalf("BackForth = %v; want %v", got, want)
	}
	// f and g are one-one reductions, and h keeps A and B on 200 pairs.
	for x := range 1000 {
		if (x%2 == 0) != (F(x)%3 == 0) || (x%3 == 0) != (G(x)%2 == 0) || F(x+1) <= F(x) || G(x+1) == G(x) {
			t.Fatalf("f or g is not a one-one reduction at %d", x)
		}
	}
	seenX, seenY := map[int]bool{}, map[int]bool{}
	for _, m := range BackForth(F, G, 200) {
		if (m.X%2 == 0) != (m.Y%3 == 0) || seenX[m.X] || seenY[m.Y] {
			t.Fatalf("bad pair %+v", m)
		}
		seenX[m.X], seenY[m.Y] = true, true
	}
}

// The Kleene-Post run of Section 11.5: σ = 111010 and τ = 111100.
func TestKleenePost(t *testing.T) {
	str, steps := KleenePostSteps(Opponents, 200)
	if want := [2][]int{{1, 1, 1, 0, 1, 0}, {1, 1, 1, 1, 0, 0}}; !reflect.DeepEqual(str, want) {
		t.Fatalf("strings %v; want %v", str, want)
	}
	outs := []int{0, 0, 0, 0, 3, 4, -1, -1}
	xs := []int{0, 1, 2, 2, 3, 4, 5, 5}
	for i, s := range steps {
		out := s.Out
		if !s.Found {
			out = -1
		}
		if s.X != xs[i] || out != outs[i] {
			t.Errorf("step %d: %+v", i, s)
		}
	}
	// Each requirement holds for the final strings, read as finite sets: the
	// run of φ(x) halts with an output other than χ(x), or never halts.
	for i, s := range steps {
		own, other := str[i%2], str[1-i%2]
		r := hier.Run(Opponents[i/2], func(y int) bool { return y < len(other) && other[y] == 1 }, 1000, s.X)
		if r.Halted != s.Found || (r.Halted && r.Out == own[s.X]) {
			t.Errorf("R_%d fails: %+v", i, r)
		}
	}
}

// The run of Section 11.6 against Wait, Zero, NextIn and Loop for 12
// stages.
func TestFriedbergMuchnik(t *testing.T) {
	r := FriedbergMuchnik(Opponents, 12)
	if !reflect.DeepEqual(r.A, []int{1, 3, 11, 21}) || !reflect.DeepEqual(r.B, []int{2, 4, 10, 27}) {
		t.Errorf("A = %v, B = %v", r.A, r.B)
	}
	want := []Event{
		{3, 2, 3, 0, nil}, {4, 3, 4, 0, nil}, {5, 1, 2, 4, []int{2, 3}}, {6, 0, 1, 3, []int{1}},
		{7, 2, 11, 0, nil}, {8, 1, 10, 12, []int{2}}, {9, 2, 21, 0, nil}, {10, 3, 27, 0, nil},
	}
	if !reflect.DeepEqual(r.Events, want) {
		t.Errorf("events %v; want %v", r.Events, want)
	}
	if !reflect.DeepEqual(r.Acts, []int{1, 2, 3, 2, 0, 0, 0, 0}) ||
		!reflect.DeepEqual(r.Injuries, []int{0, 1, 2, 1, 0, 0, 0, 0}) {
		t.Errorf("acts %v, injuries %v", r.Acts, r.Injuries)
	}
	if !reflect.DeepEqual(r.Witnesses[:4], [][]int{{1}, {2, 10}, {3, 6, 11, 21}, {4, 7, 12, 16, 22, 27}}) {
		t.Errorf("witnesses %v", r.Witnesses[:4])
	}
	// Wait asks 2 and 3 with the oracle A = {3} at stage 5.
	q := hier.Run(Wait, func(y int) bool { return y == 3 }, 5, 2)
	if !q.Halted || q.Out != 0 || len(q.Queries) != 2 || Use(q) != 4 {
		t.Errorf("Wait on 2 with A = {3}: %+v", q)
	}
	checkRun(t, Opponents, r)
}

// checkRun checks that each requirement that has acted since its last
// initialization holds at the end: the witness is in its set, and the
// computation φ(x) = 0 is still there with the final oracle. It checks the
// bound of exr:tdeg-injury-bound too.
func checkRun(t *testing.T, opp []regm.Program, r FMRun) {
	t.Helper()
	sets := [2][]int{r.A, r.B}
	for i, ok := range r.Acted {
		if !ok {
			continue
		}
		x := r.Witnesses[i][len(r.Witnesses[i])-1]
		other := sets[1-i%2]
		q := hier.Run(opp[i/2], func(y int) bool { return slices.Contains(other, y) }, 10000, x)
		if !slices.Contains(sets[i%2], x) || !q.Halted || q.Out != 0 {
			t.Errorf("R_%d is not met at %d", i, x)
		}
	}
	for i, a := range r.Acts {
		if a > 1<<min(i, 30) {
			t.Errorf("R_%d acts %d times", i, a)
		}
	}
}

// The runs of exr:tdeg-compute.
func TestCompute(t *testing.T) {
	r := FriedbergMuchnik(First(50), 300)
	last := r.Events[len(r.Events)-1]
	if len(r.Events) != 74 || slices.Max(r.Injuries) != 0 || last.Stage != 100 || last.Req != 99 ||
		last.X != 107 || last.Use != 108 {
		t.Errorf("First(50): %d events, last %+v, injuries %v", len(r.Events), last, r.Injuries)
	}
	for _, ev := range r.Events {
		if ev.Stage != ev.Req+1 { // R_i acts at stage i + 1 or never
			t.Errorf("First(50): late action %+v", ev)
		}
	}
	checkRun(t, First(50), r)
	opp := append([]regm.Program{Wait}, First(49)...)
	r = FriedbergMuchnik(opp, 300)
	inj := make([]int, 100)
	inj[1], inj[2], inj[3] = 1, 2, 1
	if len(r.Events) != 78 || !reflect.DeepEqual(r.Injuries, inj) {
		t.Errorf("Wait and First(49): %d events, injuries %v", len(r.Events), r.Injuries)
	}
	checkRun(t, opp, r)
}
