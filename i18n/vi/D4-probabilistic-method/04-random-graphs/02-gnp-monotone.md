---
title: Tính chất đơn điệu và ngưỡng
source: content/D4-probabilistic-method/04-random-graphs/02-gnp-monotone.md
source_hash: "3955eae4"
translator: agent
reviewed_by: ""
---

Một đồ thị chứa một tam giác thì vẫn chứa nó sau khi bạn thêm một cạnh, và một đồ thị liên thông thì vẫn liên thông. Với những tính chất như vậy, $\mathbb{P}_p(Q)$ tăng theo $p$, và nó đi từ gần 0 đến gần 1 quanh một giá trị của $p$.

::: definition def:gnp-monotone (Tính chất đồ thị đơn điệu)
Cho $Q$ là một tính chất của các đồ thị trên $[n]$, đóng với phép đẳng cấu: nếu $G \in Q$ và $G'$ là $G$ với các đỉnh được đặt tên lại thì $G' \in Q$.

1. $Q$ là *tăng* nếu $G \in Q$ và $G \subseteq G'$ kéo theo $G' \in Q$, với mọi đồ thị $G, G'$ trên $[n]$.
2. $Q$ là *giảm* nếu $G \in Q$ và $G' \subseteq G$ kéo theo $G' \in Q$.
3. $Q$ là một **tính chất đồ thị đơn điệu** nếu nó tăng hoặc giảm.
4. $Q$ là *không tầm thường* nếu nó chứa một đồ thị nào đó trên $[n]$ nhưng không chứa tất cả các đồ thị đó.

Một dãy $Q = (Q_n)$ là tăng, giảm hay không tầm thường khi $Q_n$ có tính chất đó, với mọi $n$ đủ lớn.
:::

::: lean def:gnp-monotone
:::

Chứa một tam giác và liên thông là các tính chất tăng, tức là các [tính chất đồ thị tăng]{.idx}, còn không chứa tam giác là một tính chất giảm. Một tính chất tăng không tầm thường chứa $K_n$ nhưng không chứa đồ thị rỗng.

## Ghép cặp mọi G(n, p) cùng một lúc

Một mẫu gồm các số ngẫu nhiên đều lồng các đồ thị với mọi $p$ vào nhau cùng một lúc, như trong @fig:gnp-coupling.

::: figure fig:gnp-coupling {fig=d4-gnp-coupling width=1}
Phép ghép cặp với $n = 6$, $p = 0.3$ và $p' = 0.6$ (hạt giống 17). (a) Một số đều $U_e$ trên mỗi cặp. (b) $G_p$ (nét liền) gồm các cặp có $U_e \le p$, và $G_{p'}$ thêm các cặp nét đứt có $p < U_e \le p'$.
:::

::: proposition prop:gnp-monotone-coupling (Xác suất của một tính chất tăng tăng theo p) {lean="none: a coupling with uniform variables, not in Mathlib's `binomialRandom` API"}
Cho $(U_e)$ là các biến ngẫu nhiên đều độc lập trên $[0, 1]$, mỗi biến cho một cặp $e$ của $[n]$, và với $0 \le p \le 1$, gọi $G_p$ là đồ thị có các cạnh $\{e : U_e \le p\}$.

1. Mỗi $G_p$ có phân phối của $G(n, p)$, và $G_p \subseteq G_q$ với $p \le q$.
2. Nếu $Q$ tăng và $0 \le p \le q \le 1$ thì $\mathbb{P}_p(Q) \le \mathbb{P}_q(Q)$.
3. Nếu $Q$ tăng, không tầm thường và $0 \le p < q \le 1$ thì $\mathbb{P}_p(Q) < \mathbb{P}_q(Q)$.
:::

::: proof
Phần 1. Các biến cố $\{U_e \le p\}$ độc lập và có xác suất $p$, và $U_e \le p \le q$ kéo theo $U_e \le q$.

Phần 2. Vì $Q$ tăng và $G_p \subseteq G_q$, nên $\{G_p \in Q\} \subseteq \{G_q \in Q\}$. Vậy
$$ \mathbb{P}_q(Q) - \mathbb{P}_p(Q) = \mathbb{P}(G_q \in Q) - \mathbb{P}(G_p \in Q) = \mathbb{P}(G_p \notin Q, \ G_q \in Q) \ge 0 . $$ {#eq:gnp-coupling-gap}

Phần 3. Nếu mọi $U_e$ nằm trong $(p, q]$ thì $G_p$ rỗng và $G_q$ đầy đủ, nên $G_p \notin Q$ và $G_q \in Q$. Vậy vế phải của @eq:gnp-coupling-gap ít nhất bằng $\mathbb{P}(U_e \in (p, q] \text{ với mọi } e) = (q - p)^N > 0$.
:::

Đây là một [[coupling|phép ghép cặp]] (@def:coupling) của mọi $G(n, p)$. Khi $p$ tăng, các cặp đến theo một thứ tự ngẫu nhiên đều, và đồ thị sau $m$ lần đến là $G(n, m)$: đó là quá trình đồ thị ngẫu nhiên.

Hàm $p \mapsto \mathbb{P}_p(Q)$ là một đa thức:
$$ \mathbb{P}_p(Q) = \sum_{G \in Q} p^{e(G)} (1 - p)^{N - e(G)} . $$ {#eq:gnp-polynomial}
Với một $Q$ tăng không tầm thường, nó đi từ 0 đến 1 và tăng ngặt, nên có đúng một $p^*$ trong $(0, 1)$ có $\mathbb{P}_{p^*}(Q) = 1/2$.

## Hàm ngưỡng

::: definition def:gnp-threshold (Hàm ngưỡng)
Cho $Q = (Q_n)$ là một tính chất tăng không tầm thường. Một hàm $p^* = p^*(n)$ nhận giá trị trong $(0, 1)$ là một **hàm ngưỡng** của $Q$ nếu với mọi dãy $p = p(n)$ trong $[0, 1]$:

1. nếu $p / p^* \to 0$ thì $\mathbb{P}_p(Q_n) \to 0$;
2. nếu $p / p^* \to \infty$ thì $\mathbb{P}_p(Q_n) \to 1$.
:::

::: lean def:gnp-threshold
:::

Một ngưỡng là một cấp độ lớn: với $p^*$ là ngưỡng, mỗi $a p^*$ với một hằng số $a > 0$ cũng là một ngưỡng.

::: example ex:gnp-has-edge (Tính chất có một cạnh)
Cho $Q$ là tính chất “đồ thị có ít nhất một cạnh”. Khi đó $\mathbb{P}_p(Q) = 1 - (1 - p)^N$, và
$$ 1 - e^{-pN} \le \mathbb{P}_p(Q) \le pN . $$
Vậy $1/n^2$ là một ngưỡng, vì $pN \sim pn^2/2$. Tại $p = a / n^2$, số cạnh hội tụ tới phân phối Poisson với trung bình $a/2$ theo @thm:poisson-limit, nên $\mathbb{P}_{a / n^2}(Q) \to 1 - e^{-a/2}$. Xác suất thay đổi trên cả miền $p = \Theta(1/n^2)$.
:::

::: theorem thm:gnp-bollobas-thomason (Bollobás và Thomason) {lean="none: rests on the coupling of prop:gnp-monotone-coupling"}
Cho $Q$ là một tính chất tăng không tầm thường của các đồ thị trên $[n]$, và cho $p^*$ là giá trị có $\mathbb{P}_{p^*}(Q) = 1/2$. Cho $\omega \ge 1$ là một số thực và $k = \lfloor \omega \rfloor$.

1. Nếu $p \le p^* / \omega$ thì $\mathbb{P}_p(Q) \le (\ln 2) / k$.
2. Nếu $\omega p^* \le p \le 1$ thì $\mathbb{P}_p(Q) \ge 1 - 2^{-k}$.

Do đó, với một dãy tăng không tầm thường $Q = (Q_n)$, hàm $p^*(n)$ là một hàm ngưỡng.
:::

Chứng minh dùng hợp của $k$ bản sao độc lập của $G(n, p)$.

::: lemma lem:gnp-union (Hợp của các bản sao độc lập) {lean="none: rests on the coupling of prop:gnp-monotone-coupling"}
Cho $Q$ tăng, cho $k \ge 1$ là một số nguyên, và cho $0 \le p \le 1/k$. Khi đó
$$ 1 - \mathbb{P}_{kp}(Q) \le \big( 1 - \mathbb{P}_p(Q) \big)^k . $$ {#eq:gnp-union}
:::

::: proof
Gọi $G$ là hợp của các bản sao độc lập $G_1, \dots, G_k$ của $G(n, p)$. Một cặp không là cạnh của $G$ với xác suất $(1 - p)^k$, một cách độc lập, nên $G$ là $G(n, p')$ với $p' = 1 - (1 - p)^k \le kp$.

Nếu $G \notin Q$ thì không có $G_i \subseteq G$ nào nằm trong $Q$. Theo tính độc lập,
$$ 1 - \mathbb{P}_{p'}(Q) = \mathbb{P}(G \notin Q) \le \prod_{i = 1}^{k} \mathbb{P}(G_i \notin Q) = \big( 1 - \mathbb{P}_p(Q) \big)^k . $$
Khi đó $\mathbb{P}_{kp}(Q) \ge \mathbb{P}_{p'}(Q)$ theo @prop:gnp-monotone-coupling.
:::

::: proof
Chứng minh của @thm:gnp-bollobas-thomason. Phần 1. Áp dụng @lem:gnp-union cho $p^* / k$ thay cho $p$. Với $\varepsilon = \mathbb{P}_{p^*/k}(Q)$, bổ đề cho $1/2 \le (1 - \varepsilon)^k$, nên
$$ \varepsilon \le 1 - 2^{-1/k} = 1 - e^{-(\ln 2)/k} \le \frac{\ln 2}{k} , $$
theo $1 - e^{-x} \le x$, và $p \le p^* / \omega \le p^* / k$ cho $\mathbb{P}_p(Q) \le \varepsilon$.

Phần 2. Vì $k p^* \le 1$, @lem:gnp-union tại $p^*$ cho $1 - \mathbb{P}_{kp^*}(Q) \le 2^{-k}$, và $p \ge k p^*$ cho khẳng định.

Với khẳng định cuối cùng, lấy $\omega = p^* / p$ trong phần 1 và $\omega = p / p^*$ trong phần 2; $\mathbb{P}_0(Q_n) = 0$ bao gồm trường hợp $p = 0$.
:::

Định lý không nói $\mathbb{P}_p(Q)$ thay đổi nhanh đến đâu gần $p^*$: với “có một cạnh”, nó thay đổi trên miền $p = \Theta(p^*)$, còn với tính liên thông, nó thay đổi trên một miền độ rộng $o(p^*)$ (@sec:gnp-connectivity). Chứng minh dùng được cho mọi họ tăng gồm các tập con của một tập hữu hạn.

## Ngưỡng nhìn thấy trong mô phỏng

Với phép ghép cặp, rút các $U_e$ một lần và ghi lại $p$ nhỏ nhất mà tại đó $G_p$ có tính chất, tức thời điểm chạm của nó. @fig:gnp-thresholds cho thấy tỉ lệ các lần thử trong 200 lần thử có thời điểm chạm không vượt quá $p$.

::: figure fig:gnp-thresholds {fig=d4-gnp-thresholds width=1}
Xác suất để $G(200, p)$ chứa một tam giác, chứa một $K_4$, hay liên thông, trên trục lôgarit (200 lần thử, hạt giống 2026). Tính liên thông có đường dốc nhất. Các vạch đánh dấu $1/n$ và $\ln n / n$.
:::

Một phương pháp đơn giản hơn lấy mẫu các đồ thị mới trên một lưới các giá trị của $p$.

::: algorithm alg:gnp-threshold-scan (Ước lượng xác suất của một tính chất)
1. lấy một danh sách các giá trị $p_1, \dots, p_r$, một số $T$ lần thử và một phép kiểm tra cho tính chất $Q$
2. với mỗi $i$, rút $T$ đồ thị độc lập của $G(n, p_i)$ bằng @alg:gnp-sample và đếm các đồ thị qua được phép kiểm tra
3. trả về tỉ lệ của các số đếm, làm ước lượng của $\mathbb{P}_{p_i}(Q)$
:::

```go file=examples/D4/gnp/gnp.go region=scan
out := make([]float64, len(ps))
for i, p := range ps {
    hits := 0
    for t := 0; t < trials; t++ {
        if has(n, Sample(n, p, rng)) {
            hits++
        }
    }
    out[i] = float64(hits) / float64(trials)
}
```

Mỗi ước lượng có độ lệch chuẩn không vượt quá $1/(2\sqrt{T})$, khoảng $0.016$ với $T = 1000$.

::: check chk:gnp-monotone
1. Tính chất “đồ thị có một đỉnh bậc 0” là tăng, giảm hay không phải cả hai? Còn tính chất “đồ thị có một đỉnh bậc đúng bằng 1” thì sao?
2. Trong phép ghép cặp của @prop:gnp-monotone-coupling với $n = 3$, tìm xác suất để $G_{1/2}$ rỗng và $G_{3/4}$ là một tam giác.
3. Một $Q$ tăng không tầm thường có $\mathbb{P}_{p^*}(Q) = 1/2$ tại $p^* = 0.01$. @thm:gnp-bollobas-thomason cho cận dưới nào cho $\mathbb{P}_{0.05}(Q)$?
:::
