---
title: Sắc số chỉ nhận ít giá trị
source: content/D4-probabilistic-method/07-exposure-martingales/03-expo-chromatic.md
source_hash: "fba61188"
translator: agent
reviewed_by: ""
---

Sắc số là Lipschitz theo đỉnh, nên phần 2 của @cor:expo-graph-lipschitz cho một cửa sổ cỡ $\sqrt{n}$ quanh trung bình của nó. Với các đồ thị thưa, Shamir và Spencer [@shamirspencer1987] tìm được một cửa sổ nhỏ hơn nhiều. Họ áp dụng hệ quả này cho số đỉnh làm hỏng một cách tô với ít màu.

## Các đường đi của martingale

@fig:expo-paths cho thấy martingale phơi bày đỉnh của $\chi$ trên sáu đỉnh. Các đường đi bắt đầu tại trung bình, và mỗi bước làm lộ các cặp nối một đỉnh mới với các đỉnh trước nó.

::: figure fig:expo-paths {fig=d4-expo-paths width=1}
Martingale phơi bày đỉnh $Y_1, \dots, Y_6$ của sắc số của $G(6, 1/2)$ dọc theo 20 đồ thị lấy mẫu (hạt giống 11). Các trung bình được tính đúng, trên toàn bộ $2^{15}$ đồ thị trên $[6]$. Mọi đường đi bắt đầu tại $\mathbb{E}\chi = 98513/32768 \approx 3.01$ và di chuyển không quá 1 ở mỗi bước. Có 4, 11 và 5 đồ thị có đường đi kết thúc lần lượt tại 2, 3 và 4.
:::

Một phép tìm kiếm cho sắc số của một đồ thị có 60 đỉnh.

::: algorithm alg:expo-chromatic-exact (Sắc số chính xác)
1. đặt $b = n$, vì $n$ màu luôn đủ, và gọi $\mathrm{place}(0)$ khi chưa đỉnh nào được tô; ở đây $\mathrm{place}(u)$, với $u$ màu đang dùng, thực hiện các bước 2 đến 4
2. nếu mọi đỉnh đã có màu, đặt $b = u$ và trả về
3. chọn một đỉnh chưa tô $v$ mà các đỉnh kề đã tô của nó có nhiều màu khác nhau nhất
4. với mỗi màu $c = 1, \dots, \min(u + 1, b - 1)$ không đỉnh kề nào của $v$ có: tô $v$ bằng màu $c$, gọi $\mathrm{place}(\max(u, c))$, rồi bỏ màu của $v$
5. trả về $b$
:::

Một màu mới luôn là màu $u + 1$, nên phép tìm kiếm không thử những cách tô chỉ khác nhau ở tên các màu. Mỗi nhánh dừng khi nó cần đến $b$ màu, nên cách tô tìm được sau cùng dùng ít màu nhất.

```go file=examples/D4/martingale/martingale.go region=chromatic
// ChromaticNumber gives the least number of colors of a proper coloring of g, for at most MaxChromatic vertices.
// It colors next the vertex that sees the most colors, tries the colors in order, and stops a branch that uses as
// many colors as the best coloring found so far.
func ChromaticNumber(g Graph) (int, error) {
    if g.N < 0 || g.N > MaxChromatic {
        return 0, ErrSize
    }
    color := make([]int, g.N) // 0 means not colored yet
    best := g.N
    var place func(done, used int)
    place = func(done, used int) {
        if done == g.N {
            best = used
            return
        }
        v, seen := -1, -1
        for w := 0; w < g.N; w++ {
            if color[w] != 0 {
                continue
            }
            var mask uint64
            for u := 0; u < g.N; u++ {
                if color[u] != 0 && g.HasEdge(u, w) {
                    mask |= 1 << uint(color[u])
                }
            }
            if s := bits.OnesCount64(mask); s > seen {
                v, seen = w, s
            }
        }
        for c := 1; c <= used+1 && c < best; c++ {
            free := true
            for u := 0; u < g.N; u++ {
                if color[u] == c && g.HasEdge(u, v) {
                    free = false
                    break
                }
            }
            if free {
                color[v] = c
                place(done+1, max(used, c))
                color[v] = 0
            }
        }
    }
    place(0, 0)
    return best, nil
}
```

Phép thử `TestChromaticEdgeLipschitz` đổi một cặp ngẫu nhiên trong mỗi đồ thị của 100 đồ thị $G(20, 1/2)$ (hạt giống 7) và kiểm tra rằng $\chi$ thay đổi không quá 1. Phép thử `TestChromaticKnown` kiểm tra đồ thị rỗng, một đường đi, chu trình $C_7$, đồ thị đầy đủ $K_7$ và đồ thị Petersen.

## Các tập nhỏ tô được bằng 3 màu

Trong một đồ thị ngẫu nhiên thưa, các tập đỉnh nhỏ chỉ chứa ít cạnh. Một đồ thị cần bốn màu có một phần với nhiều cạnh, nên các tập nhỏ cần không quá ba màu.

::: lemma lem:expo-three-colorable (Các tập nhỏ tô được bằng 3 màu) {lean="none: a first moment bound on dense small subgraphs of `G(n, p)`; the proof is long"}
Cố định $\alpha > 5/6$ và $c > 0$, và đặt $p = n^{-\alpha}$. Khi đó whp mọi tập có không quá $c \sqrt{n}$ đỉnh của $G(n, p)$ cảm sinh một đồ thị tô được bằng 3 màu.
:::

::: proof
Giả sử có một tập $S$ với $|S| \le c \sqrt{n}$ cảm sinh một đồ thị không tô được bằng 3 màu. Chọn $T \subseteq S$ tối tiểu sao cho $G[T]$ không tô được bằng 3 màu, và đặt $t = |T|$. Mỗi đỉnh $v$ của $T$ có ít nhất 3 đỉnh kề trong $T$. Thật vậy, nếu không, ta tô $G[T \setminus \{v\}]$ bằng 3 màu, điều này làm được nhờ tính tối tiểu của $T$, rồi cho $v$ một màu mà không quá 2 đỉnh kề của nó không dùng. Vậy $G[T]$ có ít nhất $3t/2$ cạnh. Ngoài ra $t \ge 4$, vì mọi đồ thị có không quá 3 đỉnh đều tô được bằng 3 màu.

Đặt $m = \lceil 3t/2 \rceil$. Một tập $t$ đỉnh chứa ít nhất $m$ cạnh với xác suất không quá $\binom{\binom{t}{2}}{m} p^m$. Dùng $\binom{a}{m} \le (ea/m)^m$ và $\binom{t}{2} \le t^2/2$, xác suất này không quá $(e t^2 p/(2m))^m \le (etp/3)^m$. Với $t \le c\sqrt{n}$ ta có $etp/3 \le ec n^{1/2 - \alpha}/3 < 1$ khi $n$ lớn, nên $(etp/3)^m \le (etp/3)^{3t/2}$. Theo cận hợp (P1, @thm:union-bound),
$$ \mathbb{P}(\text{có } S \text{ không đạt}) \le \sum_{t=4}^{\lfloor c\sqrt{n} \rfloor} \binom{n}{t} \Big( \frac{etp}{3} \Big)^{3t/2} \le \sum_{t=4}^{\lfloor c\sqrt{n} \rfloor} \Big( \frac{en}{t} \Big)^t \Big( \frac{etp}{3} \Big)^{3t/2} . $$
Cơ số của lũy thừa bậc $t$ là
$$ \frac{e^{5/2}}{3^{3/2}} \, n \, t^{1/2} \, p^{3/2} \le \frac{e^{5/2} c^{1/2}}{3^{3/2}} \, n^{5/4 - 3\alpha/2} = q . $$
Vì $\alpha > 5/6$ nên số mũ $5/4 - 3\alpha/2$ âm, và $q \to 0$. Tổng không quá $\sum_{t \ge 4} q^t = q^4/(1 - q)$, và giá trị này dần về 0.
:::

## Định lý Shamir và Spencer

::: theorem thm:expo-shamir-spencer (Bốn giá trị cho đồ thị thưa) {lean="none: rests on lem:expo-three-colorable and martingale concentration"}
Cố định $\alpha > 5/6$, và đặt $p = n^{-\alpha}$. Khi đó có các số nguyên $u = u(n)$ sao cho
$$ \mathbb{P}\big( u \le \chi(G(n, p)) \le u + 3 \big) \to 1 \qquad \text{khi } n \to \infty . $$
:::

::: proof
Đặt $G = G(n, p)$ và cố định $\varepsilon$ với $0 < \varepsilon < 1$. Gọi $u = u(n, \varepsilon)$ là số nguyên nhỏ nhất thỏa $\mathbb{P}(\chi(G) \le u) > \varepsilon$. Khi đó $\mathbb{P}(\chi(G) \le u - 1) \le \varepsilon$, nên $\mathbb{P}(\chi(G) \ge u) \ge 1 - \varepsilon$.

Gọi $Y(H)$ là cỡ nhỏ nhất của một tập đỉnh $S$ của $H$ sao cho $H - S$ tô được bằng $u$ màu. Khi đó $Y$ là Lipschitz theo đỉnh. Thật vậy, nếu $H$ và $H'$ trùng nhau ngoài đỉnh $v$ và $S$ dùng được cho $H$ thì $H' - (S \cup \{v\})$ là một đồ thị con của $H - S$. Do đó $S \cup \{v\}$ dùng được cho $H'$ và $Y(H') \le Y(H) + 1$.

Đặt $\lambda = \sqrt{\ln(1/\varepsilon)/2}$, sao cho $e^{-2\lambda^2} = \varepsilon$, và đặt $w = \lambda \sqrt{n - 1}$. Giả sử $\mathbb{E}Y \ge w$. Khi đó đuôi dưới trong phần 2 của @cor:expo-graph-lipschitz cho
$$ \mathbb{P}(\chi(G) \le u) = \mathbb{P}(Y = 0) \le \mathbb{P}(Y - \mathbb{E}Y \le -w) \le \varepsilon , $$
trái với cách chọn $u$. Vậy $\mathbb{E}Y < w$, và đuôi trên cho $\mathbb{P}(Y \ge 2w) \le \mathbb{P}(Y - \mathbb{E}Y \ge w) \le \varepsilon$.

Vậy với xác suất ít nhất $1 - \varepsilon$, có một tập $S$ gồm ít hơn $2w \le 2\lambda \sqrt{n}$ đỉnh sao cho $G - S$ tô được bằng $u$ màu. Theo @lem:expo-three-colorable với $c = 2\lambda$, whp mọi tập $S$ như vậy cảm sinh một đồ thị tô được bằng 3 màu. Ba màu mới trên $S$ khi đó cho một cách tô $G$ bằng $u + 3$ màu. Do đó
$$ \mathbb{P}\big( u(n, \varepsilon) \le \chi(G) \le u(n, \varepsilon) + 3 \big) \ge 1 - 2\varepsilon - o(1) . $$

Còn phải bỏ $\varepsilon$ đi. Với $j \ge 2$, chọn $n_j$ sao cho xác suất trên với $\varepsilon = 1/j$ ít nhất là $1 - 3/j$ với mọi $n \ge n_j$, và $n_2 < n_3 < \cdots$. Với $n_j \le n < n_{j+1}$, đặt $u(n) = u(n, 1/j)$, và với $n < n_2$, đặt $u(n) = 1$. Với $n \ge n_j$ xác suất này ít nhất là $1 - 3/j$, nên nó dần về 1.
:::

Chứng minh không hề tìm ra $u$. Nó chỉ cho thấy rằng phân phối của $\chi$ dồn phần lớn khối lượng vào bốn số nguyên liên tiếp. Shamir và Spencer chứng minh năm giá trị trong miền này, và dạng với bốn giá trị có trong [@alon2016]. T. Łuczak chứng minh hai giá trị liên tiếp với $\alpha > 5/6$ [@luczak1991], và N. Alon cùng M. Krivelevich mở rộng kết quả này cho mọi $\alpha > 1/2$ [@alonkrivelevich1997]. Shamir và Spencer cũng chứng minh rằng với mỗi $\alpha > 1/2$, sắc số chỉ nhận một số bị chặn giá trị (@exr:expo-bounded-values).

::: check chk:expo-chromatic
1. Trong chứng minh của @thm:expo-shamir-spencer, tại sao $\mathbb{P}(Y = 0) = \mathbb{P}(\chi(G) \le u)$?
2. Với $\varepsilon = 0.01$, hãy tìm $\lambda$ và hằng số $c$ của @lem:expo-three-colorable mà chứng minh dùng.
3. Tại sao @lem:expo-three-colorable không đúng với $p = 1/2$?
:::
