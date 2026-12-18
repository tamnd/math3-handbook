---
title: "Liên kết: mômen và các kiểu hội tụ"
source: content/N6-measure/08-lp-spaces/09-lsp-link-p1.md
source_hash: "8a3b6fe5"
translator: agent
reviewed_by: ""
---

Một không gian xác suất là một không gian độ đo có tổng khối lượng $1$. Vậy mỗi kết quả của chương này cũng là một kết quả về các biến ngẫu nhiên. Mục này đọc chúng bằng ngôn ngữ của P1.

## Biến ngẫu nhiên trong $L^p$ {#sec:lsp-probability link=P1}

Một biến ngẫu nhiên $X$ thuộc $L^p(\mathbb{P})$ khi $\mathbb{E}[|X|^p] < \infty$, và khi đó $\lVert X \rVert_p = (\mathbb{E}[|X|^p])^{1/p}$. Vì $\mathbb{P}(\Omega) = 1$, phần 1 của @prop:lsp-inclusions cho $\lVert X \rVert_p \le \lVert X \rVert_r$ với $1 \le p \le r$. Vậy một mômen hữu hạn cấp $r$ cho các mômen hữu hạn mọi cấp $p$ với $1 \le p \le r$. Điều này mở rộng @prop:exp-lower-moments. Với $\mu = \mathbb{P}$, @prop:lsp-jensen là bất đẳng thức Jensen của P1 (@thm:jensen).

[[variance|Phương sai]] là một bình phương khoảng cách trong $L^2$: $\operatorname{Var}(X) = \lVert X - \mathbb{E}[X] \rVert_2^2$. Các hằng số tạo thành một không gian con đóng của $L^2(\mathbb{P})$, và $\langle X - c, 1 \rangle = \mathbb{E}[X] - c$. Vậy theo @thm:lsp-projection hằng số gần $X$ nhất là $\mathbb{E}[X]$. P1 đã tìm dự đoán tốt nhất $\mathbb{E}[Y \mid X]$ (@thm:best-predictor) và vẽ nó như một hình chiếu (@rem:ce-link-a1). Trong $L^2(\mathbb{P})$ hình vẽ đó trở thành một chứng minh cho mọi $X$, một khi ta biết rằng các hàm của $X$ tạo thành một không gian con đóng.

Các kiểu hội tụ của P1 là các kiểu hội tụ của @sec:lsp-modes. Hội tụ hầu chắc chắn (@def:almost-sure-convergence) là hội tụ hầu khắp nơi đối với $\mathbb{P}$. Hội tụ theo xác suất (@def:convergence-in-probability) là hội tụ theo độ đo đối với $\mathbb{P}$. Phần 2 của @prop:lsp-modes là @prop:as-implies-probability, và dãy của @fig:lsp-typewriter là dãy máy đánh chữ của @ex:lln-typewriter. Theo @prop:lsp-riesz-subsequence, một dãy hội tụ theo xác suất có một dãy con hội tụ hầu chắc chắn.

Luật yếu số lớn là một phát biểu trong $L^2$. Cho $X_1, X_2, \dots$ là i.i.d. với kỳ vọng $a$ và phương sai $\sigma^2$, và cho $\overline{X}_n$ là trung bình của chúng. Theo @thm:variance-of-sum, $\lVert \overline{X}_n - a \rVert_2 = \sigma / \sqrt{n} \to 0$. Vậy $\overline{X}_n \to a$ trong $L^2$, và phần 1 của @prop:lsp-modes cho hội tụ theo xác suất. Đây là @thm:weak-law. Với dãy con $n = k^2$, bất đẳng thức Chebyshev (@thm:chebyshev-inequality) cho $\sum_k \mathbb{P}(|\overline{X}_{k^2} - a| > \varepsilon) \le \sum_k \frac{\sigma^2}{k^2 \varepsilon^2} < \infty$. Với $\varepsilon = \frac1j$, @prop:mct-borel-cantelli cho một tập không $N_j$ mà ngoài nó $|\overline{X}_{k^2} - a| \le \frac1j$ với mọi $k$ lớn. Ngoài tập không $N_1 \cup N_2 \cup \cdots$ điều này đúng với mọi $j$, nên $\overline{X}_{k^2} \to a$ hầu chắc chắn.

::: check chk:lsp-link-p1
1. Cho $X$ phân phối đều trên $[0, 1]$. Tìm $\lVert X \rVert_1$, $\lVert X \rVert_2$ và $\lVert X \rVert_\infty$, và kiểm tra rằng chúng tăng.
2. Cho $X_n = \mathbf{1}_{A_n}$ với $\mathbb{P}(A_n) = \frac1n$. Với mọi cách chọn các biến cố $A_n$ như vậy, $X_n \to 0$ theo những kiểu nào?
3. Với các lần tung một đồng xu cân đối có giá trị $0$ và $1$, tìm $\lVert \overline{X}_n - \frac12 \rVert_2$.
:::
