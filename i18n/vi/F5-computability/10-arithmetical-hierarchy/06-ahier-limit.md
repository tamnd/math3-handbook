---
title: "Bổ đề giới hạn"
source: content/F5-computability/10-arithmetical-hierarchy/06-ahier-limit.md
source_hash: "2ccc16eb"
translator: agent
reviewed_by: ""
---

Một mô tả thứ hai cho các tập $\Delta_2$ không cần lời sấm: một chương trình dự đoán, và đổi ý một số hữu hạn lần.

::: definition def:ahier-limit-computable (Tính được theo giới hạn)
Một hàm toàn phần $f \colon \mathbb{N} \to \mathbb{N}$ là **tính được theo giới hạn** nếu có một hàm toàn phần tính được $g \colon \mathbb{N}^2 \to \mathbb{N}$ với $f(x) = \lim_{s \to \infty} g(x, s)$ với mọi $x$. Một tập là tính được theo giới hạn nếu hàm chỉ thị của nó là như vậy.
:::

::: lean def:ahier-limit-computable
:::

Tập dừng là tính được theo giới hạn. Đặt $g(e, s) = 1$ nếu $P_e$ dừng trên $e$ trong vòng $s$ bước, và $g(e, s) = 0$ trong trường hợp ngược lại. Dự đoán đổi nhiều nhất một lần, và giới hạn của nó là $\chi_K(e)$.

::: theorem thm:ahier-limit (Bổ đề giới hạn) {lean="none: chứng minh cần nguyên lý sử dụng, mà thư viện này chưa phát biểu"}
Với một tập $A \subseteq \mathbb{N}$, các điều sau tương đương:

1. $A$ là $\Delta_2$;
2. $A \le_T \emptyset'$;
3. $A$ là tính được theo giới hạn.
:::

::: proof
($1 \Leftrightarrow 2$) Đây là phần 3 của @thm:ahier-post với $n = 1$.

($2 \Rightarrow 3$) Theo @prop:ahier-empty-jump và @prop:ahier-preorder, $A \le_T K$; cho chương trình có lời sấm $e$ tính $\chi_A$ với lời sấm $K$. Cho $K[s]$ là tập các $d < s$ sao cho $P_d$ dừng trên $d$ trong vòng $s$ bước. Các tập hữu hạn này tăng dần với hợp là $K$. Cho $g(x, s)$ là đầu ra của chương trình $e$ trên $x$ với lời sấm $K[s]$ nếu nó dừng trong vòng $s$ bước, và là $0$ trong trường hợp ngược lại. Cố định $x$. Lần chạy với lời sấm $K$ dừng sau $t$ bước nào đó và chỉ hỏi về các số nhỏ hơn một $u$ nào đó. Có một $s_0 \ge t$ với $K[s] \cap \{ 0, \dots, u - 1 \} = K \cap \{ 0, \dots, u - 1 \}$ với mọi $s \ge s_0$. Với các $s$ như vậy, $g(x, s) = \chi_A(x)$ theo @prop:ahier-use.

($3 \Rightarrow 1$) Nếu $\chi_A = \lim_s g(\cdot, s)$ thì
$$ x \in A \iff \exists s \, \forall t \ge s \; g(x, t) = 1, \qquad x \notin A \iff \exists s \, \forall t \ge s \; g(x, t) = 0 . $$
Vậy $A$ vừa là $\Sigma_2$ vừa là $\Pi_2$.
:::

## Dự đoán cho một tập $\Pi_2$

$\mathrm{Tot}$ không là $\Delta_2$ (@sec:ahier-post), nên không có dự đoán nào cho nó hội tụ. Nó có một kiểu dự đoán khác. Cho $\ell(e, s)$ là số $n \le s$ lớn nhất sao cho $P_e$ dừng trong vòng $s$ bước trên mỗi đầu vào $x < n$. Một giai đoạn $s \ge 1$ là giai đoạn mở rộng nếu $\ell(e, s) > \ell(e, s - 1)$.

::: algorithm alg:ahier-limit (Dự đoán cho tính toàn phần)
Đầu vào: một chương trình $P_e$ và một giai đoạn $s$. Đầu ra: $1$ hoặc $0$.

1. Tính $\ell(e, s)$ và $\ell(e, s - 1)$, chạy $P_e$ trên các đầu vào $0, 1, 2, \dots$ cho tới khi có một đầu vào không dừng kịp.
2. Xuất ra $1$ nếu $s \ge 1$ và $\ell(e, s) > \ell(e, s - 1)$, và $0$ trong trường hợp ngược lại.
:::

```go file=examples/F5/hier/limit.go region=guess
if s > 0 && Length(p, s) > Length(p, s-1) {
    return 1
}
return 0
```

::: proposition prop:ahier-expansionary (Các giai đoạn mở rộng) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
$e \in \mathrm{Tot}$ khi và chỉ khi dự đoán của @alg:ahier-limit bằng $1$ tại vô hạn giai đoạn.
:::

::: proof
Độ dài $\ell(e, s)$ không bao giờ giảm theo $s$. Nếu $P_e$ toàn phần và cho trước $n$, lấy $s \ge n$ chặn trên các thời gian dừng trên các đầu vào nhỏ hơn $n$. Khi đó $\ell(e, s) \ge n$, nên $\ell$ không bị chặn và tăng tại vô hạn giai đoạn. Nếu $P_e$ không dừng trên $x_0$ thì $\ell(e, s) \le x_0$, nên nó tăng nhiều nhất $x_0$ lần.
:::

Đây là dạng $\Pi_2$ $\forall s \, \exists t > s \, g(e, t) = 1$. @fig:ahier-limit so sánh hai kiểu dự đoán. Chương trình đếm ngược $P_{1298} = \mathrm{dec}(1, 3), \mathrm{dec}(0, 1)$ dừng trên $x$ sau $2x + 1$ bước, nên dự đoán của nó bằng $1$ tại các giai đoạn lẻ. Chương trình `Three` $= \mathrm{dec}(1, 5), \mathrm{dec}(1, 5), \mathrm{dec}(1, 5), \mathrm{dec}(0, 4)$ dừng trên $0$, $1$ và $2$ sau $1$, $2$ và $3$ bước và chạy mãi trên các đầu vào lớn hơn.

::: figure fig:ahier-limit {fig=f5-ahier-limit width=1.0}
Trên: các dự đoán cho $e \in K$; $P_2$ chuyển sang $1$ tại giai đoạn $1$, $P_{374}$ tại giai đoạn $749$, còn $P_{22}$ ở yên tại $0$. Dưới: các dự đoán cho tính toàn phần với $P_{1298}$ và `Three`.
:::

::: check chk:ahier-limit
1. Hãy đưa ra một dự đoán cho $\overline{K}$. Nó có thể đổi bao nhiêu lần?
2. $\ell(22, s)$ bằng bao nhiêu với $P_{22} = \mathrm{dec}(0, 1)$?
3. Vì sao chứng minh của @thm:ahier-limit chọn $s_0 \ge t$?
:::
