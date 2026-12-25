---
title: Hàm sinh xác suất
source: content/P1-probability/09-generating-functions-and-transforms/01-gf-pgf.md
source_hash: "ac135854"
translator: agent
reviewed_by: ""
---

Gieo một con xúc xắc cân đối, và cho $X$ là số xuất hiện. Hãy viết sáu xác suất thành các hệ số của một đa thức:
$$ G(s) = \tfrac16 s + \tfrac16 s^2 + \tfrac16 s^3 + \tfrac16 s^4 + \tfrac16 s^5 + \tfrac16 s^6 . $$
Đa thức chứa toàn bộ phân phối của $X$: hệ số của $s^k$ là $\mathbb{P}(X = k)$. Nó còn cho nhiều hơn thế. Tại $s = 1$ các hệ số cộng lại, nên $G(1) = 1$. Đạo hàm là $G'(s) = \frac16 (1 + 2s + 3s^2 + 4s^3 + 5s^4 + 6s^5)$, và tại $s = 1$ nó bằng $\frac{21}{6} = 3.5$, kỳ vọng của $X$. Ở mục sau, đa thức này cũng sẽ cho phân phối của tổng hai con xúc xắc.

## Định nghĩa

Theo @thm:lotus, $G(s)$ là kỳ vọng của biến ngẫu nhiên $s^X$. Dạng này có nghĩa với mọi biến nhận giá trị trong $\{0, 1, 2, \ldots\}$.

::: definition def:pgf (Hàm sinh xác suất)
Cho $X$ là một biến ngẫu nhiên nhận giá trị trong $\{0, 1, 2, \ldots\}$, và đặt $p_k = \mathbb{P}(X = k)$. **Hàm sinh xác suất** của $X$ là
$$ G_X(s) = \mathbb{E}[s^X] = \sum_{k=0}^{\infty} p_k s^k , $$
với mọi số thực $s$ mà chuỗi hội tụ tuyệt đối. Ở đây $s^0 = 1$, kể cả khi $s = 0$.
:::

::: lean def:pgf
:::

Trong tiếng Anh, hàm này thường được viết tắt là pgf. Với $|s| \le 1$ ta có $\sum_k p_k |s|^k \le \sum_k p_k = 1$. Vậy chuỗi hội tụ tuyệt đối trên $[-1, 1]$, và [[radius-of-convergence|bán kính hội tụ]] $R$ của nó ít nhất bằng 1 (@prop:ps-radius). Hàm sinh xác suất chỉ phụ thuộc vào phân phối của $X$, nên ta cũng nói về hàm sinh xác suất của một phân phối.

::: example ex:gf-pgf-examples (Ví dụ: hàm sinh xác suất của các phân phối kinh điển)
Cho $0 < p < 1$, $q = 1 - p$ và $\lambda > 0$.

1. Với $X \sim \operatorname{Ber}(p)$, $G_X(s) = q + ps$.
2. Với $X \sim \operatorname{Bin}(n, p)$, định lý nhị thức cho $G_X(s) = \sum_{k=0}^{n} \binom{n}{k} (ps)^k q^{n-k} = (q + ps)^n$, với mọi $s$.
3. Với $X \sim \operatorname{Poisson}(\lambda)$, chuỗi mũ cho $G_X(s) = \sum_{k \ge 0} e^{-\lambda} (\lambda s)^k / k! = e^{\lambda (s - 1)}$, với mọi $s$.
4. Với $X \sim \operatorname{Geom}(p)$, chuỗi hình học cho $G_X(s) = \sum_{k \ge 1} q^{k-1} p s^k = \dfrac{ps}{1 - qs}$ với $|s| < 1/q$. Ở đây $R = 1/q$.
5. Cho $p_k = \frac{6}{\pi^2 k^2}$ với $k \ge 1$. Các số này có tổng bằng 1, vì $\sum 1/k^2 = \pi^2/6$. Hàm sinh xác suất $\frac{6}{\pi^2} \sum_{k \ge 1} s^k / k^2$ hội tụ tại $s = 1$ nhưng không hội tụ với $s > 1$, nên $R = 1$.
:::

Một phản ví dụ: cho $X$ nhận các giá trị $-1$, 0 và 1 với xác suất $\frac13$ mỗi giá trị. Khi đó $\mathbb{E}[s^X] = \frac13 (s^{-1} + 1 + s)$ với $s \ne 0$, và đây không phải là một chuỗi lũy thừa theo $s$. Một biến với các giá trị $\frac12$ và 1 cho $\frac12 (\sqrt{s} + s)$, cũng không phải là một chuỗi lũy thừa. Hàm sinh xác suất là một công cụ cho các số đếm. Với các biến khác, @sec:gf-mgf dùng $\mathbb{E}[e^{tX}]$ thay thế.

## Xác suất và mômen từ hàm sinh xác suất

@fig:gf-pgf-curve cho thấy hàm sinh xác suất của ba phân phối Poisson trên $[0, 1]$. Mỗi đường cong bắt đầu ở độ cao $p_0 = G(0)$, đi lên, cong lên trên và kết thúc tại điểm $(1, 1)$. Mệnh đề tiếp theo chứng minh các sự kiện này, và nó cho thấy đường cong xác định phân phối.

::: figure fig:gf-pgf-curve {fig=p1-pgf-curve width=1}
Các hàm sinh xác suất trên $[0, 1]$. (a) Các hàm sinh xác suất $e^{\lambda(s-1)}$ của $\operatorname{Poisson}(\lambda)$ với $\lambda = 0.5$, 1 và 2, cùng đường chéo $y = s$ vẽ nét đứt. Mỗi đường cong bắt đầu tại $p_0 = e^{-\lambda}$ và kết thúc tại $(1, 1)$. Đường cong với $\lambda = 2$ cũng cắt đường chéo tại $s \approx 0.203$. (b) Tiếp tuyến tại $s = 1$ của hàm sinh xác suất của $\operatorname{Poisson}(2)$ có hệ số góc 2, bằng kỳ vọng.
:::

Trước hết ta cần một bổ đề về một chuỗi lũy thừa với các hệ số không âm gần điểm đầu mút $s = 1$. Nó là một dạng của @thm:abel cho phép cả tổng vô hạn.

::: lemma lem:gf-limit-at-one (Giới hạn tại 1)
Cho $a_k \ge 0$, và cho $f(s) = \sum_{k \ge 0} a_k s^k$ hội tụ với $0 \le s < 1$. Khi đó $f(s) \to \sum_{k \ge 0} a_k$ khi $s$ tăng đến 1, trong đó tổng có thể bằng $+\infty$.
:::

::: proof
Mỗi số hạng $a_k s^k$ tăng theo $s$, nên $f$ tăng trên $[0, 1)$, và giới hạn $L$ của nó tại 1 tồn tại trong $[0, \infty]$. Mỗi số hạng không vượt quá $a_k$, nên $f(s) \le \sum a_k$ và $L \le \sum a_k$. Cố định $N$. Khi đó $f(s) \ge \sum_{k \le N} a_k s^k$, và tổng hữu hạn này dần tới $\sum_{k \le N} a_k$ khi $s \to 1$. Vậy $L \ge \sum_{k \le N} a_k$ với mọi $N$, và $L \ge \sum a_k$.
:::

::: lean lem:gf-limit-at-one
:::

::: proposition prop:gf-pgf-properties (Các tính chất của một hàm sinh xác suất)
Cho $X$ nhận giá trị trong $\{0, 1, 2, \ldots\}$, với $p_k = \mathbb{P}(X = k)$ và hàm sinh xác suất $G$.

1. $G(0) = p_0$ và $G(1) = 1$. Trên $[0, 1]$, $G$ tăng, lồi và liên tục, với các giá trị trong $[p_0, 1]$.
2. $G$ có đạo hàm mọi cấp trên $(-1, 1)$, và $p_k = G^{(k)}(0) / k!$ với mọi $k$.
3. Nếu $Y$ là một biến khác như vậy và $G_X(s) = G_Y(s)$ với mọi $s$ trong một khoảng $[0, \varepsilon)$ với $\varepsilon > 0$, thì $X$ và $Y$ có cùng phân phối.
:::

::: proof
Phần 2. Bán kính của chuỗi ít nhất bằng 1. Vậy @thm:power-series-differentiable, áp dụng lặp đi lặp lại, cho đạo hàm mọi cấp trên $(-1, 1)$, với $G^{(k)}(s) = \sum_{j \ge k} j (j-1) \cdots (j - k + 1) \, p_j s^{j-k}$. Tại $s = 0$ chỉ còn số hạng $j = k$, nên $G^{(k)}(0) = k! \, p_k$.

Phần 1. Các giá trị tại 0 và 1 suy ra từ định nghĩa. Trên $[0, 1)$, các đạo hàm $G'$ và $G''$ là tổng của các số hạng không âm, nên $G$ tăng và lồi ở đó. Trên $[0, 1]$ ta có $0 \le s^k \le 1$, nên $p_0 \le G(s) \le 1$. Tính liên tục tại 1 là trường hợp $a_k = p_k$ của @lem:gf-limit-at-one. Khi đó $G$ tăng và lồi trên toàn bộ $[0, 1]$, vì cả hai tính chất đều được giữ khi qua giới hạn tại điểm đầu mút.

Phần 3. Các hàm $G_X$ và $G_Y$ bằng nhau trên khoảng mở $(0, \varepsilon)$, nên các đạo hàm mọi cấp của chúng bằng nhau ở đó. Các đạo hàm của một chuỗi lũy thừa liên tục bên trong bán kính hội tụ. Cho $s \to 0$ từ bên phải: $G_X^{(k)}(0) = G_Y^{(k)}(0)$ với mọi $k$. Theo phần 2, $\mathbb{P}(X = k) = \mathbb{P}(Y = k)$ với mọi $k$.
:::

::: lean prop:gf-pgf-properties
:::

Với con xúc xắc, $G'(1)$ là kỳ vọng. Điều tương tự đúng với mọi hàm sinh xác suất, với một giới hạn thay cho giá trị khi bán kính bằng 1.

::: proposition prop:gf-pgf-moments (Mômen từ một hàm sinh xác suất)
Cho $X$ nhận giá trị trong $\{0, 1, 2, \ldots\}$ và có hàm sinh xác suất $G$. Khi $s$ tăng đến 1,
$$ G'(s) \to \mathbb{E}[X] \qquad \text{và} \qquad G''(s) \to \mathbb{E}[X (X - 1)] , $$
trong đó các giới hạn có thể bằng $+\infty$. Viết $G'(1)$ và $G''(1)$ cho các giới hạn này. Nếu $\mathbb{E}[X^2] < \infty$ thì
$$ \operatorname{Var}(X) = G''(1) + G'(1) - G'(1)^2 . $$
:::

::: proof
Với $0 \le s < 1$, $G'(s) = \sum_{k \ge 1} k p_k s^{k-1}$, một chuỗi với các hệ số không âm. Theo @lem:gf-limit-at-one, giới hạn của nó là $\sum_k k p_k = \mathbb{E}[X]$. Tương tự, $G''(s) = \sum_{k \ge 2} k (k-1) p_k s^{k-2}$ dần tới $\sum_k k(k-1) p_k = \mathbb{E}[X(X-1)]$ (@thm:lotus). Nếu $\mathbb{E}[X^2] < \infty$ thì $\mathbb{E}[X^2] = \mathbb{E}[X(X-1)] + \mathbb{E}[X]$ theo tính tuyến tính, và @prop:variance-formula cho $\operatorname{Var}(X) = \mathbb{E}[X^2] - \mathbb{E}[X]^2$.
:::

::: lean prop:gf-pgf-moments
:::

Nếu $R > 1$ thì $G$ khả vi tại 1, và các giới hạn chính là các giá trị $G'(1)$ và $G''(1)$. Tương tự, đạo hàm cấp $k$ tại 1 cho mômen giai thừa $\mathbb{E}[X (X-1) \cdots (X - k + 1)]$.

::: example ex:gf-poisson-geometric-moments (Ví dụ: hai kỳ vọng và phương sai từ hàm sinh xác suất)
Với $X \sim \operatorname{Poisson}(\lambda)$, $G(s) = e^{\lambda(s-1)}$, nên $G' = \lambda G$ và $G'' = \lambda^2 G$. Tại $s = 1$ chúng cho $\mathbb{E}[X] = \lambda$ và $\mathbb{E}[X(X-1)] = \lambda^2$. Vậy $\operatorname{Var}(X) = \lambda^2 + \lambda - \lambda^2 = \lambda$, như trong @thm:poisson-mean-variance.

Với $X \sim \operatorname{Geom}(p)$, $G(s) = ps / (1 - qs)$. Quy tắc đạo hàm của thương cho
$$ G'(s) = \frac{p}{(1 - qs)^2} , \qquad G''(s) = \frac{2pq}{(1 - qs)^3} . $$
Tại $s = 1$, $1 - q = p$, nên $\mathbb{E}[X] = 1/p$ và $\mathbb{E}[X(X-1)] = 2q/p^2$. Khi đó $\operatorname{Var}(X) = \frac{2q}{p^2} + \frac{1}{p} - \frac{1}{p^2} = \frac{2q + p - 1}{p^2} = \frac{q}{p^2}$. Chương 5 cần một tổng chứa $k^2$ cho điều này (@prop:dl-geometric-mean-variance); ở đây hai đạo hàm là đủ.
:::

::: pitfall pit:gf-infinite-mean (Một hàm sinh xác suất có thể hữu hạn tại 1 khi kỳ vọng vô hạn)
Mọi hàm sinh xác suất đều có $G(1) = 1$, nhưng $G'(1)$ có thể bằng $+\infty$. Cho $p_k = \frac{1}{k(k+1)}$ với $k \ge 1$. Các số này có tổng bằng 1, vì $\frac{1}{k(k+1)} = \frac1k - \frac{1}{k+1}$. Nhưng $\mathbb{E}[X] = \sum_k \frac{1}{k+1} = \infty$, và $G'(s) \to \infty$ khi $s \to 1$. Vậy đừng tính $G'(1)$ từ một công thức chỉ đúng với $s < 1$ mà không kiểm tra giới hạn.
:::

::: check chk:gf-pgf
1. Biến $X$ có hàm sinh xác suất $G(s) = (1 + s)^3 / 8$. Hãy gọi tên phân phối của nó, và tìm $\mathbb{P}(X = 2)$ và $\mathbb{E}[X]$.
2. Hãy tìm hàm sinh xác suất của một biến đều trên $\{0, 1, \ldots, n\}$, dưới dạng một thương với $s \ne 1$.
3. Những hàm nào sau đây là hàm sinh xác suất: (a) $s^2$; (b) $\frac12 (2 + s - s^2)$; (c) $s \, e^{s - 1}$? Với mỗi hàm sinh xác suất, hãy mô tả phân phối.
:::
