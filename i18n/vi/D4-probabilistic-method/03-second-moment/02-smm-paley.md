---
title: Bất đẳng thức Paley-Zygmund
source: content/D4-probabilistic-method/03-second-moment/02-smm-paley.md
source_hash: "6fc866cf"
translator: agent
reviewed_by: ""
---

Cận của @thm:smm-second-moment không nói gì khi $\operatorname{Var} X \ge (\mathbb{E} X)^2$, như với nhiều số đếm có trung bình cỡ 1. Một cận chặt hơn có $\mathbb{E}[X^2]$ ở mẫu số.

## Bất đẳng thức

::: theorem thm:smm-paley-zygmund (Paley và Zygmund)
Cho $X \ge 0$ là một biến ngẫu nhiên với $0 < \mathbb{E}[X^2] < \infty$, và cho $0 \le \theta < 1$. Khi đó
$$ \mathbb{P}(X > \theta \, \mathbb{E} X) \ge (1 - \theta)^2 \, \frac{(\mathbb{E} X)^2}{\mathbb{E}[X^2]} . $$ {#eq:smm-paley-zygmund}
:::

::: proof
Trung bình $\mathbb{E} X$ hữu hạn, vì $X \le 1 + X^2$. Gọi $B$ là biến cố $\{X > \theta \, \mathbb{E} X\}$. Tách $X = X \mathbf{1}_{B^c} + X \mathbf{1}_B$. Trên phần bù $B^c$ ta có $X \le \theta \, \mathbb{E} X$, nên $\mathbb{E}[X \mathbf{1}_{B^c}] \le \theta \, \mathbb{E} X$. Bất đẳng thức của Cauchy và Schwarz (@thm:cauchy-schwarz-expectation) cho $X$ và $\mathbf{1}_B$ cho
$$ \mathbb{E}[X \mathbf{1}_B] \le \sqrt{\mathbb{E}[X^2] \, \mathbb{E}[\mathbf{1}_B^2]} = \sqrt{\mathbb{E}[X^2] \, \mathbb{P}(B)} . $$
Cộng hai cận lại, ta được $(1 - \theta) \, \mathbb{E} X \le \sqrt{\mathbb{E}[X^2] \, \mathbb{P}(B)}$. Cả hai vế đều không âm. Bình phương hai vế và chia cho $\mathbb{E}[X^2] > 0$, ta được @eq:smm-paley-zygmund.
:::

::: lean thm:smm-paley-zygmund
:::

Kết quả này là **bất đẳng thức Paley-Zygmund** [@paleyzygmund1932]. Với $\theta = 0$, nó nói rằng
$$ \mathbb{P}(X > 0) \ge \frac{(\mathbb{E} X)^2}{\mathbb{E}[X^2]} , \qquad \text{do đó} \qquad \mathbb{P}(X = 0) \le \frac{\operatorname{Var} X}{\mathbb{E}[X^2]} . $$ {#eq:smm-pz-zero}
Vì $\mathbb{E}[X^2] \ge (\mathbb{E} X)^2$, cận này không bao giờ tệ hơn @eq:smm-second-moment, và nó nhỏ hơn 1. Với các bản sao của $K_4$ trong $G(100, p)$, nó là đường cong thấp hơn của @fig:smm-chebyshev, và tại $c = 2$ nó cho $0.371$ thay vì $0.589$.

## Điểm bất động của một hoán vị

Một [[permutation|hoán vị]] $\sigma$ của $[n]$ có một điểm bất động $i$ khi $\sigma(i) = i$. Một hoán vị không có điểm bất động nào là một [[derangement|hoán vị không điểm bất động]] (@def:derangement). Cho $\sigma$ có phân phối đều trên $n!$ hoán vị, và gọi $F$ là số điểm bất động của nó.

::: proposition prop:smm-fixed-points (Điểm bất động) {lean="none: random permutations as a probability space and their moments; the proof is long"}
Cho $n \ge 2$. Khi đó $\mathbb{E} F = 1$, $\mathbb{E}[F^2] = 2$ và $\operatorname{Var} F = 1$. Cận của @thm:smm-second-moment cho $\mathbb{P}(F = 0)$ bằng 1, trong khi @thm:smm-paley-zygmund cho
$$ \mathbb{P}(F > \theta) \ge \frac{(1 - \theta)^2}{2} \quad \text{với } 0 \le \theta < 1 , \qquad \text{do đó} \quad \mathbb{P}(F \ge 1) \ge \frac{1}{2} . $$
:::

::: proof
Gọi $A_i$ là biến cố $\sigma(i) = i$. Một hoán vị giữ cố định $i$ là một hoán vị của $n - 1$ điểm còn lại, nên $\mathbb{P}(A_i) = (n - 1)!/n! = 1/n$. Tương tự, $\mathbb{P}(A_i \cap A_j) = (n - 2)!/n! = 1/(n(n - 1))$ với $i \ne j$. Vậy $\mathbb{E} F = n \cdot (1/n) = 1$. Khai triển $F^2 = \sum_i \sum_j \mathbf{1}_{A_i} \mathbf{1}_{A_j}$. Mỗi số hạng trong $n$ số hạng với $i = j$ có trung bình $1/n$, và mỗi số hạng trong $n(n - 1)$ số hạng với $i \ne j$ có trung bình $1/(n(n - 1))$. Vậy $\mathbb{E}[F^2] = 1 + 1 = 2$, và $\operatorname{Var} F = 2 - 1 = 1 = (\mathbb{E} F)^2$. Do đó @eq:smm-second-moment cho $\mathbb{P}(F = 0) \le 1$. Với $\mathbb{E} F = 1$ và $\mathbb{E}[F^2] = 2$, @eq:smm-paley-zygmund chính là cận đã nêu. Với $\theta = 0$, biến cố $F > 0$ là biến cố $F \ge 1$.
:::

Giá trị thực là $\mathbb{P}(F \ge 1) = 1 - D_n / n!$, trong đó $D_n$ là số hoán vị không điểm bất động (@thm:derangement-count). Nó dần tới $1 - 1/e \approx 0.632$ (@prop:ie-derangement-limit). Vậy cận $1/2$ chỉ lệch một thừa số nhỏ.

@fig:smm-paley vẽ cận cho $F$ với $n = 10$, và cho $X$ có phân phối nhị thức $B(20, 1/2)$. Ở đó $\mathbb{E} X = 10$ và $\mathbb{E}[X^2] = \operatorname{Var} X + 100 = 105$. Cận $(1 - \theta)^2 \cdot 100/105$ gần với giá trị thực ở gần $\theta = 0$, và giảm về 0 khi $\theta \to 1$. Giá trị thực chỉ giảm xuống $\mathbb{P}(X \ge 10) \approx 0.588$.

::: figure fig:smm-paley {fig=d4-smm-paley width=1}
Cận Paley-Zygmund (nét đứt) so với xác suất thực $\mathbb{P}(X > \theta \, \mathbb{E} X)$ (nét liền), với $0 \le \theta < 1$. (a) Số $F$ các điểm bất động của một hoán vị ngẫu nhiên của 10 điểm: giá trị thực là $\mathbb{P}(F \ge 1) = 0.632$ với mọi $\theta$, và cận là $(1 - \theta)^2/2$. (b) Một biến $X$ có phân phối nhị thức $B(20, 1/2)$: giá trị thực giảm theo từng bậc từ 1 xuống $0.588$, và cận là $(1 - \theta)^2 \cdot 100/105$.
:::

::: check chk:smm-paley
1. Một biến $X \ge 0$ có $\mathbb{E} X = 3$ và $\mathbb{E}[X^2] = 18$. So sánh các cận của @eq:smm-second-moment và @eq:smm-pz-zero cho $\mathbb{P}(X = 0)$.
2. Bước nào trong chứng minh của @thm:smm-paley-zygmund dùng $X \ge 0$?
3. Trong @prop:smm-fixed-points, vì sao $A_1$ và $A_2$ không độc lập?
:::
