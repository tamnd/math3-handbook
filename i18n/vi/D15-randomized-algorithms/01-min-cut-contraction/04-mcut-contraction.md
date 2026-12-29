---
title: "Thuật toán co cạnh"
source: content/D15-randomized-algorithms/01-min-cut-contraction/04-mcut-contraction.md
source_hash: "6a3e429b"
translator: agent
reviewed_by: ""
---

Trò chơi của Mục 1.1 tạo ra các cạnh song song: sau lần gộp đầu tiên, hai cạnh nối $ab$ và $c$. Thuật toán phải giữ chúng, nên nó làm việc trên các [[multigraph|đa đồ thị]]. Trong chương này, một đa đồ thị có một tập hữu hạn các đỉnh và một tập hữu hạn các cạnh, và mỗi cạnh có hai đầu khác nhau. Hai cạnh có thể có cùng hai đầu; khi đó chúng song song. Không có khuyên. Bậc của một đỉnh là số cạnh tại đỉnh đó, trong đó các cạnh song song được đếm từng cạnh một.

## Phép co một cạnh

::: definition def:mcut-contraction (Phép co cạnh trong đa đồ thị) {lean="none: planned for Math3/D15/Ch01MinCut.lean, which is not written yet"}
Cho $G$ là một đa đồ thị và cho $e$ là một cạnh có các đầu $u$ và $v$. Đa đồ thị $G/e$, kết quả của phép co cạnh $e$, có các đỉnh của $G$ trừ $u$ và $v$, và một đỉnh mới $w$. Mỗi cạnh của $G$ không có đầu nào trong $\{u, v\}$ giữ nguyên. Mỗi cạnh có một đầu trong $\{u, v\}$ và đầu kia $z \notin \{u, v\}$ trở thành một cạnh từ $w$ tới $z$. Cạnh $e$ và các cạnh khác giữa $u$ và $v$ sẽ trở thành các khuyên tại $w$, và chúng bị bỏ đi.
:::

Vậy $G/e$ có ít hơn $G$ một đỉnh, và nó mất đúng các cạnh giữa $u$ và $v$. Mỗi đỉnh của $G/e$ đại diện cho một nhóm các đỉnh của $G$: đỉnh $w$ đại diện cho $\{u, v\}$, và mỗi đỉnh khác đại diện cho chính nó. Sau nhiều lần co, mỗi đỉnh đại diện cho hợp của các nhóm đã được gộp vào nó. Phép co của D3, Chương 1 (@def:kcon-contraction) là cùng phép toán này trên các đồ thị đơn, nơi các cạnh song song được gộp thành một. @fig:mcut-multigraph cho thấy vì sao chương này giữ chúng.

::: figure fig:mcut-multigraph {fig=d15-mcut-multigraph width=0.95}
Một phép co cạnh trong một đa đồ thị. Bên trái: các đỉnh $u, v, w, x$ với hai cạnh song song giữa $u$ và $v$, và các cạnh $uw$, $vw$, $vx$ và $wx$; một cạnh $uv$ được vẽ có màu. Ở giữa: sau khi co cạnh đó, cạnh $uv$ kia sẽ là một khuyên tại đỉnh mới $uv$, được vẽ bằng nét đứt. Bên phải: khuyên đã bị bỏ, và còn bốn cạnh; các cạnh $uw$ và $vw$ bây giờ là hai cạnh song song giữa $uv$ và $w$.
:::

Hai nhận xét về phép co cạnh là nền của toàn bộ phân tích. Cho $\lambda(G)$ là kích thước của một lát cắt nhỏ nhất, như trong Mục 1.2.

Thứ nhất, một lát cắt của $G/e$ là một lát cắt của $G$. Một tập $S'$ các đỉnh của $G/e$ cho tập $S$ gồm các đỉnh của $G$ trong các nhóm của $S'$. Một cạnh của $G/e$ nối $S'$ với phần bù của nó khi và chỉ khi cạnh của $G$ sinh ra nó nối $S$ với phần bù của $S$. Vậy lát cắt của $S'$ trong $G/e$ có cùng các cạnh như lát cắt của $S$ trong $G$. Do đó $\lambda(G/e) \ge \lambda(G)$. Các lát cắt của $G$ sống sót trong $G/e$ là các lát cắt có $u$ và $v$ ở cùng một phía, tức là các lát cắt không chứa cạnh nào giữa $u$ và $v$.

Thứ hai, nếu $\lambda(G) = k$ và $G$ có $n$ đỉnh, thì $G$ có ít nhất $nk/2$ cạnh. Với mỗi đỉnh $z$, tập $\{z\}$ là một phía của một lát cắt, và lát cắt này gồm các cạnh tại $z$. Vậy mỗi bậc ít nhất là $k$, và tổng của $n$ bậc đếm mỗi cạnh hai lần.

## Thuật toán

::: algorithm alg:mcut-contract (Thuật toán co cạnh)
1. cho một đa đồ thị liên thông $G$ có $n \ge 2$ đỉnh
2. trong khi $G$ có nhiều hơn hai đỉnh
3. | chọn một cạnh $e$ của $G$ một cách ngẫu nhiên đều: mỗi cạnh trong $m$ cạnh với xác suất $1/m$
4. | thay $G$ bằng $G/e$
5. trả về lát cắt giữa hai nhóm mà hai đỉnh còn lại đại diện
:::

Khi co một cạnh của một đa đồ thị liên thông, ta được một đa đồ thị liên thông. Vậy $G$ có một cạnh ở dòng 3 chừng nào nó còn từ hai đỉnh trở lên, và vòng lặp dừng sau $n - 2$ vòng. Dòng 3 rút một cạnh theo số bội của nó: hai cạnh song song có khả năng được chọn gấp đôi một cạnh. Mã Go giữ các cạnh của $G$ và một nhãn cho nhóm của mỗi đỉnh. Một vòng chọn một cạnh ngẫu nhiên, gộp hai nhóm, và bỏ các cạnh đã trở thành khuyên.

```go file=examples/D15/mincut/mincut.go region=contract
func Contract(g Graph, t int, rnd *rand.Rand) (h Graph, group []int) {
    label := make([]int, g.N) // label[v] names the group of v
    for v := range label {
        label[v] = v
    }
    edges := append([]Edge(nil), g.Edges...) // the edges between groups
    for groups := g.N; groups > t && len(edges) > 0; groups-- {
        e := edges[rnd.Intn(len(edges))] // each edge with probability 1/len(edges)
        a, b := label[e.U], label[e.V]
        for v := range label { // merge the group b into the group a
            if label[v] == b {
                label[v] = a
            }
        }
        kept := edges[:0] // remove the loops, keep the parallel edges
        for _, f := range edges {
            if label[f.U] != label[f.V] {
                kept = append(kept, f)
            }
        }
        edges = kept
    }
    return quotient(g.N, label, edges)
}
```

Hàm này dừng khi còn $t$ nhóm, để Mục 1.6 cũng dùng được nó. Một lần chạy của @alg:mcut-contract là lần gọi với $t = 2$. Mỗi vòng của mã này mất $O(n + m)$ bước. @exr:mcut-matrix thực hiện cả một lần chạy trong $O(n^2)$ bước, và Mục 1.7 thực hiện nó trong $O(m \, \alpha(n))$ bước.

## Cận của Karger

::: theorem thm:mcut-karger (Karger) {lean="none: planned for Math3/D15/Ch01MinCut.lean, which is not written yet"}
Cho $G$ là một đa đồ thị liên thông với $n \ge 2$ đỉnh, và cho $C$ là một lát cắt nhỏ nhất của $G$. Khi đó @alg:mcut-contract trả về $C$ với xác suất ít nhất là
$$ \frac{2}{n(n-1)} = \binom{n}{2}^{-1} . $$
:::

::: proof
Cho $C = (S, V \setminus S)$ và $k = \lambda(G) = |C|$. Khi đó $k \ge 1$, vì $G$ liên thông. Với $j = 1, \dots, n - 2$, gọi $E_j$ là biến cố cạnh của vòng $j$ không thuộc $C$.

Giả sử $E_1, \dots, E_j$ xảy ra, và gọi $H$ là đa đồ thị sau $j$ vòng. Mỗi vòng đã gộp hai đầu của một cạnh không thuộc $C$, và hai đầu này ở cùng một phía của $C$. Vậy, theo quy nạp trên các vòng, mỗi nhóm nằm bên trong $S$ hoặc bên trong $V \setminus S$. Khi đó không cạnh nào của $C$ trở thành khuyên, cả $k$ cạnh của $C$ đều là cạnh của $H$, và chúng tạo thành một lát cắt của $H$. Đa đồ thị $H$ có $n - j$ đỉnh, và $\lambda(H) \ge \lambda(G) = k$ theo nhận xét thứ nhất ở trên. Theo nhận xét thứ hai, $H$ có ít nhất $(n - j)k/2$ cạnh.

Khi biết các lựa chọn của $j$ vòng đầu, vòng $j + 1$ chọn đều một cạnh của $H$. Nó chọn một cạnh của $C$ với xác suất nhiều nhất là
$$ \frac{k}{(n - j)k/2} = \frac{2}{n - j} . $$
Điều này đúng với mỗi diễn biến của các vòng trước nằm trong $E_1 \cap \dots \cap E_j$, nên $\mathbb{P}(E_{j+1} \mid E_1 \cap \dots \cap E_j) \ge 1 - 2/(n - j)$.

Nếu cả $n - 2$ biến cố đều xảy ra, thì mỗi nhóm trong hai nhóm cuối cùng nằm ở một phía của $C$. Cả hai phía đều khác rỗng, nên hai nhóm là $S$ và $V \setminus S$, và thuật toán trả về $C$. Theo quy tắc nhân các xác suất có điều kiện, xác suất của điều này ít nhất là
$$
\begin{aligned} \prod_{j=0}^{n-3} \Bigl(1 - \frac{2}{n - j}\Bigr) = \prod_{i=3}^{n} \frac{i - 2}{i} &= \frac{1 \cdot 2 \cdot 3 \cdots (n - 2)}{3 \cdot 4 \cdot 5 \cdots n} \\ &= \frac{2}{n(n - 1)} , \end{aligned}
$$
trong đó $i = n - j$, và mọi thừa số từ 3 đến $n - 2$ triệt tiêu.
:::

@fig:mcut-survive cho thấy tích này với $n = 10$. Các thừa số đầu gần 1: một đa đồ thị lớn có nhiều cạnh, và một cạnh ngẫu nhiên hiếm khi nằm trong một lát cắt nhỏ. Các thừa số cuối là $3/5$, $1/2$ và $1/3$, và chúng gây ra phần lớn thiệt hại. Mục 1.6 dùng hình ảnh này.

::: figure fig:mcut-survive {fig=d15-mcut-survive width=0.8}
Cận của @thm:mcut-karger với $n = 10$. Với mỗi số đỉnh $i$ từ 10 xuống 3, cột nhạt là thừa số $1 - 2/i$, và cột đậm là tích của các thừa số tính đến đó. Tích cuối cùng là $2/(10 \cdot 9) = 1/45$.
:::

::: example ex:mcut-k4-steps (Chứng minh trên $K_4$)
Hãy theo dõi chứng minh với $K_4$ và lát cắt $C$ của đỉnh $d$, với $k = 3$. Ở vòng đầu, ba cạnh của $C$ được chọn với xác suất $3/6$. Chứng minh chặn số này bởi $2/4$, và ở đây cận là chính xác, vì mỗi bậc bằng $k$. Sau một vòng đầu an toàn, chẳng hạn phép co $ab$, đa đồ thị có 5 cạnh, và $C$ vẫn có 3 cạnh trong số đó. Lần chọn tiếp theo tránh $C$ với xác suất $2/5$. Chứng minh chỉ dùng $1 - 2/3 = 1/3$, vì nó đếm $3 \cdot 3/2 = 4.5$ cạnh chứ không phải 5: đỉnh $ab$ có bậc 4, lớn hơn $k$. Vậy $C$ xuất hiện với xác suất $\frac12 \cdot \frac25 = \frac15$, so với cận $\frac12 \cdot \frac13 = \frac16$.
:::

Tính liên thông của $G$ là quan trọng. Một đa đồ thị không liên thông có $\lambda(G) = 0$, và cận về bậc không nói gì cả. Chẳng hạn, đồ thị có 6 đỉnh và không có cạnh nào có $2^5 - 1 = 31$ lát cắt, tất cả có kích thước 0, và dòng 3 không tìm được cạnh nào.

::: pitfall pit:mcut-merge (Gộp các cạnh song song)
Đừng gộp các cạnh song song sau một phép co cạnh. Trong $K_4$, sau khi co $ab$, một đồ thị đơn sẽ là tam giác trên $ab$, $c$ và $d$. Một cạnh được chọn đều của tam giác là $cd$ với xác suất $1/3$ thay vì $1/5$, nên trò chơi sẽ thành công với xác suất $2/3$ thay vì $4/5$. Lát cắt cuối cùng cũng sẽ có kích thước sai: tam giác cho một cạnh giữa $abc$ và $d$, nhưng $K_4$ có ba. Trong chứng minh, đỉnh $ab$ của tam giác có bậc 2, nhỏ hơn $\lambda(K_4) = 3$, nên phép đếm $(n - j)k/2$ cạnh không còn đúng.
:::

## Bao nhiêu lần chạy

Một lần chạy trả về một lát cắt nhỏ nhất với xác suất $q \ge 1/\binom{n}{2}$, và sai số của nó là một phía: mỗi lát cắt có ít nhất $\lambda(G)$ cạnh. Theo @prop:mcut-amplify, $k$ lần chạy, giữ lại lát cắt nhỏ nhất tìm được, bỏ lỡ mọi lát cắt nhỏ nhất của $G$ với xác suất nhiều nhất là $e^{-k/\binom{n}{2}}$. Với $k = \lceil \binom{n}{2} \ln n \rceil$ lần chạy, xác suất này nhiều nhất là $1/n$.

::: example ex:mcut-hundred (Số lần chạy cho 100 đỉnh)
Với $n = 100$ và sai số nhiều nhất là $1/100$, cận $e^{-k/4950} \le 1/100$ đòi hỏi $k \ge 4950 \ln 100 \approx 22795.6$, tức là 22796 lần chạy. Dạng chính xác $(1 - 1/4950)^k \le 1/100$ đòi hỏi $k \ge 22794$, như chương trình của chúng tôi tìm ra. Cận $1 - y \le e^{-y}$ làm tốn thêm hai lần chạy. Nói chung một lần chạy của @exr:mcut-matrix mất $O(n^2)$ bước, nên sai số $1/n$ tốn $O(n^4 \log n)$ bước.
:::

Cận của @thm:mcut-karger đúng với mọi đồ thị, và trên nhiều đồ thị giá trị thật tốt hơn nhiều. Nối hai bản sao của $K_4$ bằng một cạnh, như trong @fig:mcut-bridge. Đồ thị này có 8 đỉnh và 13 cạnh. Cầu là lát cắt nhỏ nhất duy nhất của nó, có kích thước 1, vì mỗi lát cắt khác cắt một bản sao của $K_4$ và do đó có ít nhất 3 cạnh.

::: figure fig:mcut-bridge {fig=d15-mcut-bridge width=0.7}
Hai bản sao của $K_4$, mỗi bản sao được vẽ thành một tam giác có một đỉnh ở giữa, được nối bằng một cạnh, gọi là cầu. Cầu là lát cắt nhỏ nhất duy nhất.
:::

::: example ex:mcut-bridge (Cầu)
Với đồ thị này, cận của @thm:mcut-karger là $2/(8 \cdot 7) = 1/28 \approx 0.036$. Xác suất chính xác để một lần chạy trả về cầu là
$$ \frac{6571}{15015} \approx 0.4376 , $$
được tính bằng một bảng trên mọi đa đồ thị mà các phép co cạnh có thể đạt tới (@exr:mcut-bridge-exact). @ex:mcut-kruskal-bridge tìm ra cùng số này bằng các cây khung. Cận ở đây yếu vì các bậc là 3 và 4, lớn hơn nhiều so với $\lambda(G) = 1$, và lần chọn đầu tiên trúng cầu với xác suất $1/13$, không phải $2/8$. Mười lần chạy bỏ lỡ cầu với xác suất $(1 - 6571/15015)^{10} \approx 0.0032$.
:::

::: check chk:mcut-contraction

1. Trong đa đồ thị ở giữa của @fig:mcut-k4, hãy co cạnh $cd$. Còn bao nhiêu cạnh, và chúng tạo thành lát cắt nào của $K_4$?
2. Tính cận của @thm:mcut-karger với $n = 5$ và với $n = 20$.
3. Một đa đồ thị liên thông có 10 đỉnh và $\lambda(G) = 4$. Nó có ít nhất bao nhiêu cạnh?
:::
