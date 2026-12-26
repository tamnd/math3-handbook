package braids

// Free is a word in the free group with the generators x_1, x_2, …: j stands
// for x_j and -j for its inverse.
type Free []int

// Reduce removes all neighbours that cancel.
func Reduce(u Free) Free {
	out := Free{}
	for _, x := range u {
		if k := len(out); k > 0 && out[k-1] == -x {
			out = out[:k-1]
		} else {
			out = append(out, x)
		}
	}
	return out
}

func inverse(u Free) Free { return Free(Word(u).Inverse()) }

// generator returns the image of x_j under Artin's automorphism of s_i for
// i > 0, and under its inverse for i < 0.
func generator(i, j int) Free {
	// region artin
	switch {
	case i > 0 && j == i:
		return Free{i + 1}
	case i > 0 && j == i+1:
		return Free{-(i + 1), i, i + 1}
	case i < 0 && j == -i:
		return Free{-i, -i + 1, i}
	case i < 0 && j == -i+1:
		return Free{-i}
	}
	return Free{j}
	// endregion
}

// substitute replaces each x_j in u by image[j-1].
func substitute(u Free, image []Free) Free {
	out := Free{}
	for _, x := range u {
		if x > 0 {
			out = append(out, image[x-1]...)
		} else {
			out = append(out, inverse(image[-x-1])...)
		}
	}
	return Reduce(out)
}

// Artin returns the images of x_1, …, x_n under Artin's automorphism of w.
// The letters act from the last one to the first one.
func (w Word) Artin(n int) []Free {
	out := make([]Free, n)
	for j := range out {
		out[j] = Free{j + 1}
	}
	for k := len(w) - 1; k >= 0; k-- {
		image := make([]Free, n)
		for j := range image {
			image[j] = generator(w[k], j+1)
		}
		for j := range out {
			out[j] = substitute(out[j], image)
		}
	}
	return out
}

// Labels follows labels through the picture from top to bottom. The strands
// at the top carry x_1, …, x_n. A strand that passes over keeps its label, and
// the labels of the bottom have the same product as those of the top.
func (w Word) Labels(n int) []Free {
	g := make([]Free, n)
	for j := range g {
		g[j] = Free{j + 1}
	}
	for k := len(w) - 1; k >= 0; k-- {
		i := max(w[k], -w[k])
		a, b := g[i-1], g[i]
		if w[k] > 0 {
			g[i-1], g[i] = Reduce(append(append(append(Free{}, a...), b...), inverse(a)...)), a
		} else {
			g[i-1], g[i] = b, Reduce(append(append(append(Free{}, inverse(b)...), a...), b...))
		}
	}
	return g
}
