package species

// Arrow is a morphism from the object From to the object To of a finite
// category, with its action on a functor F to finite sets (Left[x] is fx) and
// on a presheaf W (Right[w] is wf). Elements are numbered from 0.
type Arrow struct {
	From, To    int
	Left, Right []int
}

// Coend returns the classes of the coend of W(c) × F(c), where w[c] and f[c]
// are the numbers of elements of W(c) and F(c). It joins (wf, x) and (w, fx)
// for all arrows. The answer gives a number to each class, and class[c][i][j]
// is the class of the pair (i, j) at the object c.
func Coend(w, f []int, arrows []Arrow) (class [][][]int, count int) {
	var parent []int
	start := make([]int, len(w))
	for c := range w {
		start[c] = len(parent)
		for range w[c] * f[c] {
			parent = append(parent, len(parent))
		}
	}
	find := func(p int) int {
		for parent[p] != p {
			parent[p] = parent[parent[p]]
			p = parent[p]
		}
		return p
	}
	at := func(c, i, j int) int { return start[c] + i*f[c] + j }
	for _, a := range arrows {
		for i := range w[a.To] {
			for x := range f[a.From] {
				parent[find(at(a.From, a.Right[i], x))] = find(at(a.To, i, a.Left[x]))
			}
		}
	}
	number := map[int]int{}
	class = make([][][]int, len(w))
	for c := range w {
		class[c] = make([][]int, w[c])
		for i := range class[c] {
			for j := range f[c] {
				r := find(at(c, i, j))
				if _, ok := number[r]; !ok {
					number[r] = len(number)
				}
				class[c][i] = append(class[c][i], number[r])
			}
		}
	}
	return class, len(number)
}

// Cauchy returns the sizes of the product of two sequences of finite sets.
func Cauchy(a, b []int) []int {
	out := make([]int, len(a)+len(b)-1)
	for i, x := range a {
		for j, y := range b {
			out[i+j] += x * y
		}
	}
	return out
}
