---
title: Ngưỡng của K_4
source: content/D4-probabilistic-method/03-second-moment/05-smm-k4.md
source_hash: "eb799cdb"
translator: agent
reviewed_by: ""
---

Bây giờ ta trả lời câu hỏi ở phần mở đầu. Cho $X$ là số bản sao của $K_4$ trong $G(n, p)$, tức là số tập 4 đỉnh sinh ra cả sáu cạnh. Với một tập 4 đỉnh $S$, gọi $A_S$ là biến cố $S$ sinh ra một $K_4$. Khi đó $\mathbb{P}(A_S) = p^6$ và
$$ \mu = \mathbb{E} X = \binom{n}{4} p^6 . $$ {#eq:smm-k4-mean}
Trung bình có bậc $n^4 p^6 = (p \, n^{2/3})^6$. Vậy nó dần tới 0 khi $p \ll n^{-2/3}$ và dần tới vô cùng khi $p \gg n^{-2/3}$. Ở đây $p \ll q$ nghĩa là $p/q \to 0$, và $p \gg q$ nghĩa là $p/q \to \infty$. Mômen bậc nhất quyết định trường hợp thứ nhất, và mômen bậc hai quyết định trường hợp thứ hai.

## Định lý

::: theorem thm:smm-k4-threshold (Ngưỡng của $K_4$) {lean="none: needs copies of `K_4` in `G(n, p)` and their variance; the proof is long"}
Cho $X$ là số bản sao của $K_4$ trong $G(n, p)$, với $p = p(n)$.

1. Nếu $p \, n^{2/3} \to 0$ thì $X = 0$ whp.
2. Nếu $p \, n^{2/3} \to \infty$ thì $X > 0$ whp, và $X / \mathbb{E} X \to 1$ theo xác suất.
:::

::: proof
1. Theo @eq:fmm-first-moment và @eq:smm-k4-mean, $\mathbb{P}(X > 0) \le \mu \le n^4 p^6 / 24 = (p \, n^{2/3})^6 / 24 \to 0$.

2. Ta có thể giả sử $p \le 1$ và $n \ge 8$. Ta dùng @prop:smm-variance-indicators với quan hệ $S \sim T$ khi $S \ne T$ và $\lvert S \cap T \rvert \ge 2$. Nếu $\lvert S \cap T \rvert \le 1$ thì $A_S$ và $A_T$ phụ thuộc vào các tập cạnh rời nhau, nên chúng độc lập (@fig:smm-delta).

Nếu $\lvert S \cap T \rvert = 2$ thì hợp của chúng sinh ra $6 + 6 - 1 = 11$ cạnh. Để chọn một cặp có thứ tự như vậy, ta chọn $S$, rồi chọn hai đỉnh chung theo $\binom{4}{2} = 6$ cách, rồi chọn hai đỉnh của $T$ nằm ngoài $S$ theo $\binom{n - 4}{2}$ cách. Nếu $\lvert S \cap T \rvert = 3$ thì hợp sinh ra $6 + 6 - 3 = 9$ cạnh, và có $\binom{n}{4} \cdot 4 \cdot (n - 4)$ cặp như vậy. Vậy
$$ \Delta = \binom{n}{4} \Bigl( 6 \binom{n - 4}{2} p^{11} + 4 (n - 4) \, p^9 \Bigr) . $$
Ta chia cho $\mu^2 = \binom{n}{4}^2 p^{12}$, và dùng $\binom{n}{4} = n(n - 1)(n - 2)(n - 3)/24$:
$$ \frac{\Delta}{\mu^2} = \frac{72 (n - 4)(n - 5)}{n (n - 1)(n - 2)(n - 3) \, p} + \frac{96 (n - 4)}{n (n - 1)(n - 2)(n - 3) \, p^3} \le \frac{72}{n^2 p} + \frac{96}{(n - 3)^3 p^3} . $$ {#eq:smm-k4-ratio}
Với số hạng thứ nhất, $n (n - 4)(n - 5) \le (n - 1)(n - 2)(n - 3)$, vì hiệu của chúng là $3n^2 - 9n - 6 \ge 0$. Với số hạng thứ hai, $n - 4 \le n$.

Bây giờ đặt $c = p \, n^{2/3} \to \infty$. Khi đó $n^2 p = c \, n^{4/3} \to \infty$ và $(n - 3)^3 p^3 \ge (np/2)^3 = c^3 n / 8 \to \infty$. Ngoài ra $\mu \ge (n - 3)^4 p^6 / 24 \ge c^6 / 384 \to \infty$. Theo @prop:smm-variance-indicators, $\mathbb{P}(X = 0) \le 1/\mu + \Delta/\mu^2 \to 0$. Cũng cận đó cho $\operatorname{Var} X / \mu^2$ cùng với @eq:smm-concentration cho $X / \mu \to 1$ theo xác suất.
:::

Vậy $n^{-2/3}$ là một ngưỡng cho tính chất “chứa một $K_4$”. Phía trên ngưỡng, hầu hết mọi đồ thị có khoảng $\binom{n}{4} p^6$ bản sao. Tại $p = c \, n^{-2/3}$ cả hai số hạng của @eq:smm-k4-ratio đều dần tới 0, nên $\Delta = o(\mu^2)$ đúng ngay cả tại ngưỡng. Ở đó cận thất bại chỉ vì $\mu$ vẫn bị chặn.

@fig:smm-k4 cho thấy $\mathbb{P}(X > 0)$ gần ngưỡng với ba giá trị của $n$. Ba đường cong nằm gần nhau, nên xác suất chủ yếu phụ thuộc vào $c = p \, n^{2/3}$.

::: figure fig:smm-k4 {fig=d4-smm-k4 width=1}
Tỉ lệ các đồ thị chứa một $K_4$ trong 200 đồ thị mẫu $G(n, p)$ với $p = c \, n^{-2/3}$, với $n = 50$, 100 và 200, và $c = 0.5, 0.75, \dots, 3$. Các tỉ lệ tăng từ 0 gần $c = 1$ lên 1 gần $c = 2.5$. Đường cong nét đứt là $1 - \exp(-c^6/24)$ (hạt giống 5).
:::

Tại $p = c \, n^{-2/3}$ với $c$ cố định, số đếm dần tới một phân phối Poisson với trung bình $c^6/24$, nên xác suất có một $K_4$ dần tới $1 - e^{-c^6/24}$, tức đường cong nét đứt. Chương 4 phát biểu giới hạn này, và Chương 9 chứng minh nó.

## Các đồ thị nhỏ khác

Cùng lập luận đó áp dụng được cho mọi đồ thị cố định $H$ với $v$ đỉnh và $e \ge 1$ cạnh. Một bản sao của $H$ trong $K_n$ là một đồ thị con đẳng cấu với $H$. Có $n (n - 1) \cdots (n - v + 1) / a_H$ bản sao, trong đó $a_H$ là số tự đẳng cấu của $H$. Vậy số $X_H$ các bản sao của $H$ trong $G(n, p)$ có trung bình
$$ \mathbb{E} X_H = \frac{n (n - 1) \cdots (n - v + 1)}{a_H} \, p^e , $$ {#eq:smm-xh-mean}
có bậc $n^v p^e$. Nó dần tới 0 khi $p \ll n^{-v/e}$, nên khi đó $X_H = 0$ whp. Với $K_4$, $v/e = 4/6 = 2/3$. Với một tam giác, $v/e = 1$, và @exr:smm-triangle-threshold chứng minh rằng $n^{-1}$ là ngưỡng. Khi một phần của $H$ đặc hơn chính $H$, ngưỡng lớn hơn $n^{-v/e}$, và @sec:smm-limits đưa ra một ví dụ.

## Đếm các bản sao

Phép đếm trên mọi tập 4 đỉnh tốn $\binom{n}{4}$ bước, và một phép đếm nhanh hơn đi theo các láng giềng.

::: algorithm alg:smm-count-k4 (Đếm các bản sao của $K_4$)
1. với mỗi đỉnh $u$, và mỗi láng giềng $v > u$ của $u$: gọi $C$ là tập các láng giềng chung $w > v$ của $u$ và $v$
2. với mỗi $w \in C$: cộng vào tổng số các đỉnh $x > w$ trong $C$ kề với $w$
3. trả về tổng
:::

Mỗi bản sao $\{u, v, w, x\}$ với $u < v < w < x$ được đếm đúng một lần, tại đỉnh nhỏ nhất $u$ của nó, rồi $v$, rồi $w$. Chương trình `CountK4` lưu các láng giềng của mỗi đỉnh dưới dạng một tập bit, nên các láng giềng chung của hai đỉnh là một phép AND theo bit.

```go file=examples/D4/secondmoment/secondmoment.go region=count-k4
total := 0
for u := 0; u < g.N; u++ {
    for _, v := range members(above(g.adj[u], u)) {
        c := above(and(g.adj[u], g.adj[v]), v)
        for _, w := range members(c) {
            total += count(above(and(c, g.adj[w]), w))
        }
    }
}
return total
```

Phép thử kiểm tra rằng $K_9$ có $\binom{9}{4} = 126$ bản sao, và rằng số đếm khớp với số đếm trên mọi tập 4 đỉnh trên 20 đồ thị ngẫu nhiên.

::: check chk:smm-k4
1. Với $n = 1000$, tại $p$ nào thì $\mathbb{E} X = 1$? Cho $p$ dưới dạng một bội của $n^{-2/3}$.
2. Trong chứng minh của @thm:smm-k4-threshold, vì sao các cặp với $\lvert S \cap T \rvert = 1$ bị loại khỏi $\Delta$?
3. Số hạng nào của @eq:smm-k4-ratio lớn hơn khi $p = n^{-1/2}$?
:::
