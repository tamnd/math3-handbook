---
title: "Cân bằng Nash"
source: content/C21-game-theory/01-strategic-games/04-sgam-nash.md
source_hash: "bb3af7a7"
translator: agent
reviewed_by: ""
---

Sự trội thường để lại nhiều chiến lược. Trong trận chiến giới tính, nó không loại bỏ được gì. Cân bằng Nash đòi hỏi ít hơn sự trội: một bộ chiến lược mà tại đó mỗi người chơi chơi một phản ứng tốt nhất đối với những người khác.

::: definition def:sgam-nash-equilibrium (Cân bằng Nash) {lean="none: không dự định nối với Lean"}
Cho $G$ là một trò chơi hữu hạn. Một bộ chiến lược hỗn hợp $\sigma$ là một **cân bằng Nash** nếu với mỗi người chơi $i$ và mỗi $\tau_i \in \Delta(S_i)$,
$$ u_i(\sigma_i, \sigma_{-i}) \ge u_i(\tau_i, \sigma_{-i}) . $$
Một cân bằng thuần là một cân bằng Nash trong đó mỗi $\sigma_i$ là một độ đo một điểm.
:::

Trong cuốn sách này, một cân bằng của một trò chơi dạng chiến lược là một cân bằng Nash. Một bộ chiến lược thuần $s$ là một cân bằng khi và chỉ khi $u_i(s) \ge u_i(t, s_{-i})$ với mỗi $i$ và mỗi $t \in S_i$, vì theo @prop:sgam-multilinear một chiến lược hỗn hợp $\tau_i$ không thể tốt hơn chiến lược thuần tốt nhất. Kết quả tiếp theo biến vô số bất đẳng thức của định nghĩa thành một số hữu hạn bất đẳng thức.

::: proposition prop:sgam-support (Điều kiện về giá) {lean="none: không dự định nối với Lean"}
Một bộ chiến lược hỗn hợp $\sigma$ của một trò chơi hữu hạn là một cân bằng Nash khi và chỉ khi, với mỗi người chơi $i$, mỗi $t \in S_i$ với $\sigma_i(t) > 0$ là một phản ứng tốt nhất đối với $\sigma_{-i}$. Trong một trò chơi hai ma trận, $(x, y)$ là một cân bằng khi và chỉ khi
$$ x_k > 0 \implies (A y)_k = \max_l \, (A y)_l , \qquad y_k > 0 \implies (B^{\mathsf T} x)_k = \max_l \, (B^{\mathsf T} x)_l . $$ {#eq:sgam-support}
:::

::: proof
Theo định nghĩa, $\sigma$ là một cân bằng khi và chỉ khi mỗi $\sigma_i$ cực đại hóa $u_i(\cdot, \sigma_{-i})$ trên $\Delta(S_i)$. Theo phần 4 của @prop:sgam-multilinear, điều này đúng khi và chỉ khi mỗi $t$ trong giá của chiến lược $\sigma_i$ cực đại hóa $u_i(\cdot, \sigma_{-i})$ trên $S_i$. Trong một trò chơi hai ma trận, $u_1(k, y) = (A y)_k$ và $u_2(x, k) = (B^{\mathsf T} x)_k$.
:::

Vậy trong một cân bằng, mỗi người chơi bàng quan giữa các chiến lược thuần mà mình dùng. Điều này giải thích phép tính ở @sec:sgam-opening: trong trò khớp đồng xu, chiến lược hỗn hợp của người chơi cột phải làm cho người chơi hàng bàng quan, và ngược lại.

::: proposition prop:sgam-survive (Cân bằng sống sót qua phép loại bỏ) {lean="none: không dự định nối với Lean"}
Cho $G$ là một trò chơi hữu hạn với tập $X^\infty$ của @thm:sgam-iterated-elimination.

1. Nếu $\sigma$ là một cân bằng Nash, thì mỗi chiến lược thuần trong giá của $\sigma_i$ nằm trong $X^\infty_i$.
2. Nếu $X^\infty$ chỉ gồm một bộ chiến lược $s$, thì $s$ là cân bằng Nash duy nhất của $G$.
:::

::: proof
Phần 1. Cho $X^0 \supsetneq \dots \supsetneq X^K = X^\infty$ là một dãy cực đại. Ta chứng minh bằng quy nạp rằng giá của mỗi $\sigma_i$ nằm trong $X^k_i$. Điều này đúng với $k = 0$. Giả sử nó đúng với $k$, và cho $\sigma_i(t) > 0$. Theo @prop:sgam-support, $t$ là một phản ứng tốt nhất trong $S_i$ đối với niềm tin tích của $\sigma_{-i}$, niềm tin này chỉ đặt xác suất lên $X^k_{-i}$. Theo nửa đầu của @thm:sgam-never-best-response trong trò chơi $G_{X^k}$, $t$ không bị trội ngặt ở đó, nên nó nằm trong $X^{k+1}_i$.

Phần 2. Theo @thm:sgam-iterated-elimination, $s_i$ là một phản ứng tốt nhất trong $S_i$ đối với một niềm tin trên $X^\infty_{-i} = \{ s_{-i} \}$, tức là đối với $s_{-i}$. Vậy $s$ là một cân bằng thuần. Theo phần 1, mỗi cân bằng có các giá nằm trong $X^\infty$, nên nó là $s$.
:::

Bây giờ dễ tìm các cân bằng của ba trò chơi ở @sec:sgam-opening. Trong thế lưỡng nan của người tù, phép loại bỏ để lại $(D, D)$, nên theo phần 2 đó là cân bằng duy nhất. Trong trò khớp đồng xu, không bộ chiến lược thuần nào là cân bằng. Nếu người chơi hàng dùng một chiến lược thuần, người chơi cột có một phản ứng tốt nhất duy nhất, và phản ứng tốt nhất của người chơi hàng đối với nó là hàng kia. Vậy trong một cân bằng, người chơi hàng trộn các chiến lược. Theo @prop:sgam-support, khi đó người chơi cột làm cho người chơi hàng bàng quan, điều này buộc $q = \frac12$, và theo cùng cách $p = \frac12$. Vậy các đồng xu công bằng là cân bằng duy nhất, với các lợi ích $(0, 0)$.

::: example ex:sgam-bos-support (Cân bằng hỗn hợp của trận chiến giới tính)
Các cân bằng thuần là $(O, O)$ và $(F, F)$. Hãy tìm một cân bằng trong đó cả hai người chơi đều trộn, với $x = (p, 1 - p)$ và $y = (q, 1 - q)$. Theo @eq:sgam-support, người chơi hàng bàng quan: $2 q = 1 - q$, nên $q = \frac13$. Người chơi cột bàng quan: $p = 2 (1 - p)$, nên $p = \frac23$. Mỗi người chơi được
$$ u_1 = 2 \cdot \tfrac23 \cdot \tfrac13 + \tfrac13 \cdot \tfrac23 = \tfrac23 , \qquad u_2 = \tfrac23 \cdot \tfrac13 + 2 \cdot \tfrac13 \cdot \tfrac23 = \tfrac23 . $$
Mỗi người chơi được ít hơn phần mình được ở mỗi cân bằng thuần. Nếu đúng một người chơi trộn, người kia chơi một chiến lược thuần có một phản ứng tốt nhất duy nhất, và người chơi đang trộn không bàng quan. Vậy trò chơi có ba cân bằng.
:::

## Liệt kê giá

Điều kiện về giá cho một thuật toán đối với một trò chơi hai ma trận. Chọn một tập $I$ các hàng và một tập $J$ các cột có cùng số phần tử. Giải các phương trình tuyến tính làm cho người chơi hàng bàng quan trên $I$ đối với một $y$ có giá của chiến lược là $J$, và làm cho người chơi cột bàng quan trên $J$ đối với một $x$ có giá là $I$. Giữ lại cặp đó nếu $x$ và $y$ là các vectơ xác suất và không chiến lược nào ngoài các giá cho kết quả tốt hơn. Trong một trò chơi không suy biến, mà Chương 4 định nghĩa, mỗi cân bằng có các giá cùng số phần tử, nên thuật toán tìm được mọi cân bằng. Hàm `Supports` làm điều này trong số học chính xác. Nó tìm được ba cân bằng của trận chiến giới tính, với cân bằng hỗn hợp tại $x = (\frac23, \frac13)$ và $y = (\frac13, \frac23)$.

```go file=examples/C21/strategic/strategic.go region=support
y, v, ok1 := indifferent(I, J, n, func(i, j int) *big.Rat { return g.A[i][j] })
x, w, ok2 := indifferent(J, I, m, func(j, i int) *big.Rat { return g.B[i][j] })
if !ok1 || !ok2 {
    continue
}
best := true // no pure strategy outside the supports may do better
for i := 0; i < m; i++ {
    ai := new(big.Rat)
    for j := 0; j < n; j++ {
        ai.Add(ai, new(big.Rat).Mul(g.A[i][j], y[j]))
    }
    best = best && ai.Cmp(v) <= 0
}
for j := 0; j < n; j++ {
    bj := new(big.Rat)
    for i := 0; i < m; i++ {
        bj.Add(bj, new(big.Rat).Mul(g.B[i][j], x[i]))
    }
    best = best && bj.Cmp(w) <= 0
}
```

Số các cặp giá tăng theo hàm mũ với kích thước của trò chơi. Chương 4 cho một phương pháp tốt hơn, và cho thấy vì sao có thể không có phương pháp nhanh nào.

## Sự tồn tại

Trò khớp đồng xu không có cân bằng thuần, nhưng nó có một cân bằng hỗn hợp. Điều này đúng một cách tổng quát.

::: theorem thm:sgam-nash (Định lý Nash, chỉ phát biểu) {lean="none: phát biểu ở đây, chứng minh ở Chương 3"}
Mọi trò chơi hữu hạn đều có một cân bằng Nash.
:::

Nash chứng minh điều này năm 1950 bằng định lý điểm bất động Kakutani [@nash1950]. Ta phát biểu nó ở đây và chứng minh nó ở Chương 3, bằng định lý Brouwer và bằng định lý Kakutani. Chứng minh không cho thuật toán nào, và Chương 4 nghiên cứu việc tìm kiếm khó đến mức nào.

::: check chk:sgam-nash
1. Tìm mọi cân bằng của trò chơi với $A = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}$ và $B = A$.
2. Trong một cân bằng của một trò chơi hai ma trận, người chơi hàng dùng các hàng $1$ và $2$ với xác suất dương. Bạn nói được gì về $(A y)_1$ và $(A y)_2$?
3. Bộ chiến lược $(C, C)$ của thế lưỡng nan của người tù có phải là một cân bằng không?
:::
