---
title: Công thức Cayley
source: content/D1-discrete-mathematics/11-trees/06-cayley-formula.md
source_hash: "674252c1"
translator: agent
reviewed_by: ""
---

Có bao nhiêu cây có tập đỉnh $\{1, 2, \dots, n\}$? Hai cây được tính là khác nhau khi tập cạnh của chúng khác nhau, kể cả khi chúng đẳng cấu. Với $n = 4$ có 16 cây, được vẽ trong @fig:cayley-counts: 4 hình sao và 12 đường đi. Câu trả lời với mọi $n$ là $n^{n-2}$, và Prüfer đã tìm ra một chứng minh ngắn: một mã liệt kê mỗi cây dưới dạng một từ có độ dài $n - 2$.

::: figure fig:cayley-counts {fig=d1-cayley-counts width=0.95}
16 cây trên tập đỉnh $\{1, 2, 3, 4\}$. Bốn cây đầu tiên là các hình sao, mỗi tâm cho một hình sao. Mười hai cây còn lại là các đường đi: có $4!$ thứ tự của các đỉnh, và mỗi đường đi ứng với hai thứ tự trong số đó.
:::

## Mã

::: definition def:pruefer-code (Mã Prüfer)
Cho $T$ là một cây có tập đỉnh là một tập gồm $n \ge 2$ số. **Mã Prüfer** của $T$ là danh sách $(c_1, \dots, c_{n-2})$ được tạo như sau. Với $i = 1, \dots, n - 2$: cho $\ell$ là lá nhỏ nhất của cây còn lại, ghi đỉnh kề của nó thành $c_i$, rồi bỏ $\ell$.
:::

::: lean def:pruefer-code
:::

Theo @prop:tree-two-leaves và @prop:tree-remove-leaf, ở mỗi bước đều có một lá và phần còn lại lại là một cây. Sau $n - 2$ bước còn lại hai đỉnh và một cạnh. Với $n = 2$, mã là rỗng. @fig:pruefer cho thấy các bước với một cây có 8 đỉnh, có mã $(6, 4, 6, 8, 4, 8)$.

::: figure fig:pruefer {fig=d1-pruefer width=0.95}
Mã Prüfer của một cây có 8 đỉnh. Trong mỗi khung hình, lá nhỏ nhất được vẽ rỗng và cạnh của nó được tô màu. Bước đó bỏ lá và ghi đỉnh kề của nó. Dưới mỗi khung hình là phần mã đã có cho tới lúc đó. Cạnh $78$ còn lại ở cuối.
:::

::: proposition prop:tree-code-degree (Bậc trong mã) {lean="none: needs an invariant of the Prüfer encoder `treePrueferCode` through each removal of a leaf; the proof is long"}
Mỗi đỉnh $v$ của $T$ xuất hiện đúng $\deg v - 1$ lần trong mã Prüfer của $T$. Nói riêng, các lá của $T$ chính là các đỉnh không xuất hiện trong mã.
:::

::: proof
Một đỉnh $v$ được ghi mỗi khi một đỉnh kề của $v$ bị bỏ trong khi $v$ vẫn còn. Khi kết thúc, hoặc chính $v$ đã bị bỏ, là một lá còn một đỉnh kề, hoặc nó là một trong hai đỉnh cuối cùng, cũng còn một đỉnh kề. Vậy $v$ đã mất $\deg v - 1$ đỉnh kề, và mỗi lần mất ghi $v$ một lần.
:::

## Giải mã

Mệnh đề trên cho ta biết cách đi ngược lại. Lá bị bỏ đầu tiên là đỉnh nhỏ nhất không xuất hiện trong mã, và đỉnh kề của nó là $c_1$. Sau khi bỏ, phần còn lại của mã là mã của cây nhỏ hơn, và cùng quy tắc đó lại áp dụng được.

::: algorithm alg:pruefer (Từ mã tới cây)
1. cho $V$ là tập gồm $n$ số và $(c_1, \dots, c_{n-2})$ là mã
2. với $i = 1, \dots, n - 2$:
3. $\quad$ cho $\ell$ là phần tử nhỏ nhất của $V$ không xuất hiện trong $(c_i, \dots, c_{n-2})$
4. $\quad$ thêm cạnh $\ell c_i$, và bỏ $\ell$ khỏi $V$
5. thêm cạnh nối hai phần tử còn lại trong $V$
:::

::: lean alg:pruefer
:::

Trong @fig:pruefer, các đỉnh không xuất hiện trong $(6, 4, 6, 8, 4, 8)$ là 1, 2, 3, 5 và 7, nên cạnh đầu tiên là $16$. Sau đó 1 không còn nữa, và đỉnh nhỏ nhất không xuất hiện trong $(4, 6, 8, 4, 8)$ là 2, cho cạnh $24$. Hàm `Decode` của `examples/D1/pruefer` đánh số các đỉnh từ 0. Với mỗi đỉnh, nó lưu số chỗ của đỉnh đó trong phần còn lại của mã cộng thêm 1. Khi đó một đỉnh có giá trị 1 là một lá của cây còn lại:

```go file=examples/D1/pruefer/pruefer.go region=decode
deg := make([]int, n) // deg[v] = 1 + the number of times v occurs in the rest of the code
for v := range deg {
    deg[v] = 1
}
for _, v := range c {
    deg[v]++
}
var edges [][2]int
for _, v := range c {
    leaf := 0
    for deg[leaf] != 1 { // the smallest vertex that does not occur any more and is not used up
        leaf++
    }
    edges = append(edges, [2]int{leaf, v})
    deg[leaf]-- // the leaf is used up
    deg[v]--
}
u := -1
for w := range deg { // two vertices are left, and they form the last edge
    if deg[w] == 1 {
        if u < 0 {
            u = w
        } else {
            edges = append(edges, [2]int{u, w})
        }
    }
}
```

## Phép đếm

::: theorem thm:cayley-formula (Công thức Cayley) {lean="none: Mathlib has no Cayley formula; the proof that the Prüfer code is a bijection onto the words of length n - 2 is long"}
Với $n \ge 2$ có đúng $n^{n-2}$ cây có tập đỉnh $\{1, 2, \dots, n\}$.
:::

::: proof
Mã là một ánh xạ từ các cây trên một tập $V$ gồm $n$ số tới các từ có độ dài $n - 2$ trên $V$. Có $n^{n-2}$ từ, nên chỉ cần chứng minh ánh xạ này là một song ánh. Ta chứng minh bằng quy nạp theo $n$ rằng mỗi từ là mã của đúng một cây. Với $n = 2$ có một cây và một từ, là từ rỗng.

Cho $n \ge 3$ và cho $c = (c_1, \dots, c_{n-2})$ là một từ. Giả sử $T$ là một cây có mã $c$. Theo @prop:tree-code-degree, các lá của $T$ là các phần tử của $V$ không xuất hiện trong $c$, nên bước đầu tiên bỏ phần tử nhỏ nhất $\ell$ như vậy, và $\ell c_1$ là một cạnh của $T$. Cây $T - \ell$ trên $V \setminus \{\ell\}$ có mã $(c_2, \dots, c_{n-2})$. Theo giả thiết quy nạp có đúng một cây có mã này, nên $T$ là cây đó thêm cạnh $\ell c_1$. Vậy có nhiều nhất một cây có mã $c$.

Ngược lại, cho $\ell$ là phần tử nhỏ nhất của $V$ không xuất hiện trong $c$; phần tử này tồn tại, vì $c$ có $n - 2$ mục còn $V$ có $n$ phần tử. Theo giả thiết quy nạp có một cây $T'$ trên $V \setminus \{\ell\}$ có mã $(c_2, \dots, c_{n-2})$. Thêm $\ell$ làm một lá tại $c_1$. Đồ thị nhận được $T$ là một cây theo @prop:tree-remove-leaf. Các lá của nó khác $\ell$ là các lá của $T'$ khác $c_1$, nên theo @prop:tree-code-degree chúng không xuất hiện ở đâu trong $c$, và chúng lớn hơn $\ell$. Vậy bước đầu tiên của mã của $T$ bỏ $\ell$ và ghi $c_1$, các bước sau là các bước của $T'$, và $T$ có mã $c$.
:::

Vậy $\tau(K_n) = n^{n-2}$: các cây khung của $K_n$ chính là các cây trên tập đỉnh của nó. Các giá trị là $1, 3, 16, 125, 1296$ với $n = 2, \dots, 6$. 1296 cây trên sáu đỉnh chia thành sáu lớp đẳng cấu của @fig:trees-six, với cỡ khác nhau: đường đi có $6!/2 = 360$ cách gán nhãn còn hình sao chỉ có 6.

::: example ex:tree-code-run (Giải một mã bằng tay)
Mã $(3, 3, 1)$ với $n = 5$. Các số không có trong mã là 2, 4, 5, nên cạnh đầu tiên là $23$. Trong $(3, 1)$, số nhỏ nhất của $\{1, 3, 4, 5\}$ vắng mặt là 4, nên cạnh tiếp theo là $43$. Trong $(1)$, số nhỏ nhất của $\{1, 3, 5\}$ vắng mặt là 3, cho $31$. Còn lại các phần tử 1 và 5, cho $15$. Cây có các cạnh $23$, $34$, $13$, $15$, và bậc của 3 là 3, đúng như @prop:tree-code-degree nói.
:::

::: pitfall pit:tree-code-labels (Mã cần nhãn)
Công thức Cayley đếm các cây có nhãn. Số cây có $n$ đỉnh khi không phân biệt các cây đẳng cấu nhỏ hơn nhiều, và chưa ai biết một công thức dạng đóng cho nó: số đó là 6 với $n = 6$, so với $6^4 = 1296$ cây có nhãn. Đừng chia $n^{n-2}$ cho $n!$: các lớp có cỡ khác nhau.
:::

::: check chk:tree-pruefer
1. Tìm mã Prüfer của đường đi $(1, 2, 3, 4, 5)$ và của hình sao có tâm 5 trên $\{1, \dots, 5\}$.
2. Cây nào trên $\{1, \dots, 6\}$ có mã $(5, 5, 5, 5)$? Cây nào có mã $(2, 3, 4, 5)$?
3. Có bao nhiêu cây trên $\{1, \dots, n\}$ nhận đỉnh 1 làm lá?
:::
