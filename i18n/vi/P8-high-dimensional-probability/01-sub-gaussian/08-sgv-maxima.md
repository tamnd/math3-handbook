---
title: "Biến lớn nhất trong N biến"
source: content/P8-high-dimensional-probability/01-sub-gaussian/08-sgv-maxima.md
source_hash: "b8747a55"
translator: agent
reviewed_by: ""
---

Mỗi nhà cung cấp trong số 1000 nhà cung cấp có một điểm số là một biến Gauss chuẩn tắc. Điểm số 3 trông như một thành công, nhưng nhà cung cấp tốt nhất trong 1000 nhà cung cấp độc lập loại này trung bình đạt $3.24$ điểm. Tính trung bình, giá trị lớn nhất của $N$ biến lớn đến đâu? Hàm sinh mômen trả lời câu hỏi này, và không cần tính độc lập.

## Giá trị lớn nhất và hàm sinh mômen

::: proposition prop:sgv-maximum (Kỳ vọng của một giá trị lớn nhất) {lean="none: không có trong Mathlib"}
Cho $X_1, \ldots, X_N$ là các biến khả tích, và cho $\sigma > 0$ thỏa mãn $\mathbb{E}[e^{\lambda X_i}] \le e^{\sigma^2\lambda^2/2}$ với mọi $\lambda > 0$ và mọi $i$. Khi đó
$$ \mathbb{E}\Big[\max_{i \le N} X_i\Big] \le \sigma\sqrt{2\log N} . $$
Nếu giả thiết đúng với mọi $\lambda \in \mathbb{R}$ thì ta còn có $\mathbb{E}[\max_{i \le N}|X_i|] \le \sigma\sqrt{2\log(2N)}$.
:::

Chứng minh chặn hàm mũ lớn nhất bằng tổng của tất cả các hàm mũ, và sau khi lấy lôgarit, phần mất đi chỉ là $\log N$.

::: proof
Đặt $Z = \max_i X_i$ và cho $\lambda > 0$. Bất đẳng thức Jensen và $e^{\lambda Z} \le \sum_i e^{\lambda X_i}$ cho
$$ e^{\lambda\,\mathbb{E}[Z]} \le \mathbb{E}[e^{\lambda Z}] \le \sum_{i=1}^N \mathbb{E}[e^{\lambda X_i}] \le N e^{\sigma^2\lambda^2/2} , \qquad \text{nên} \qquad \mathbb{E}[Z] \le \frac{\log N}{\lambda} + \frac{\sigma^2\lambda}{2} . $$
Với $N \ge 2$, lấy $\lambda = \sqrt{2\log N}/\sigma$. Với $N = 1$, cho $\lambda \to 0$. Khẳng định thứ hai là khẳng định thứ nhất cho $2N$ biến $X_1, -X_1, \ldots, X_N, -X_N$.
:::

Giả thiết đúng với các biến Gauss có kỳ vọng 0 và phương sai không quá $\sigma^2$ (@prop:mgf-normal). Theo @thm:sgv-equivalence, giả thiết đúng với $\sigma^2 = 2K^2$ cho các biến có kỳ vọng 0 và $\lVert X_i \rVert_{\psi_2} \le K$. Cận hợp khống chế đuôi theo cùng cách: với $t \ge 0$
$$ \mathbb{P}\Big(\max_{i \le N} X_i \ge \sigma\sqrt{2\log N} + t\Big) \le N\exp\Big(-\frac{(\sigma\sqrt{2\log N} + t)^2}{2\sigma^2}\Big) \le e^{-t^2/(2\sigma^2)} . $$ {#eq:sgv-maximum-tail}

Với các biến Gauss độc lập, hằng số này là đúng.

::: proposition prop:sgv-gaussian-maximum (Các biến Gauss độc lập) {lean="none: không có trong Mathlib"}
Cho $g_1, g_2, \ldots$ là các biến Gauss chuẩn tắc độc lập. Khi đó $\mathbb{E}[\max_{i \le N} g_i]/\sqrt{2\log N}$ tiến tới 1 khi $N \to \infty$.
:::

Cận trên là @prop:sgv-maximum. Để có cận dưới, cho $0 < \eta < 1$ và đặt $u = (1 - \eta)\sqrt{2\log N}$. Kỳ vọng của số các $g_i$ lớn hơn $u$ là $N\,\mathbb{P}(g \ge u)$, có cỡ $N^{1 - (1 - \eta)^2}$, sai khác những nhân tử nhỏ hơn, và đại lượng này tiến tới vô cực. Khi đó, do tính độc lập, xác suất để không $g_i$ nào lớn hơn $u$ tiến tới 0. @exr:sgv-gaussian-max yêu cầu bạn trình bày chi tiết.

Sự hội tụ này chậm. Hàm Go `GaussianMaximum` lấy tích phân của đuôi của giá trị lớn nhất, và @fig:sgv-maxima vẽ kết quả.

| $N$ | $10$ | $100$ | $1000$ | $10^4$ | $10^6$ |
| --- | --- | --- | --- | --- | --- |
| $\mathbb{E}[\max_{i \le N} g_i]$ | $1.54$ | $2.51$ | $3.24$ | $3.85$ | $4.86$ |
| $\sqrt{2\log N}$ | $2.15$ | $3.03$ | $3.72$ | $4.29$ | $5.26$ |

::: figure fig:sgv-maxima {fig=p8-sgv-maxima width=0.8}
Kỳ vọng của biến lớn nhất trong $N$ biến Gauss chuẩn tắc độc lập (chấm) và cận $\sqrt{2\log N}$ (nét liền), với $N$ từ 1 đến $10^6$ trên thang lôgarit. Các thanh thẳng đứng chứa 90 phần trăm ở giữa của phân phối của giá trị lớn nhất. Chúng ngắn lại khi $N$ tăng.
:::

## Các đuôi khác

Một định nghĩa xử lý mọi loại đuôi cùng một lúc.

::: definition def:sgv-orlicz (Chuẩn Orlicz) {lean="none: Mathlib không có chuẩn Orlicz"}
Cho $\psi : [0, \infty) \to [0, \infty)$ là hàm lồi và tăng ngặt với $\psi(0) = 0$. **Chuẩn Orlicz** của một biến ngẫu nhiên $X$ là
$$ \lVert X \rVert_\psi = \inf\Big\{ s > 0 : \mathbb{E}\,\psi\Big(\frac{|X|}{s}\Big) \le 1 \Big\} , $$
với giá trị $\infty$ nếu không có $s$ nào như vậy.
:::

Với $\psi(x) = x^p$ và $p \ge 1$, đây là $\lVert X \rVert_{L^p}$. Với $\psi_2(x) = e^{x^2} - 1$ và $\psi_1(x) = e^x - 1$, đây là chuẩn dưới Gauss và chuẩn dưới mũ. Hàm $\psi$ liên tục và tiến tới vô cực, nên nó có hàm ngược $\psi^{-1}$ trên $[0, \infty)$.

::: proposition prop:sgv-orlicz-maximum (Giá trị lớn nhất và chuẩn Orlicz) {lean="none: Mathlib không có chuẩn Orlicz"}
Các biến có $\lVert X \rVert_\psi < \infty$ lập thành một không gian vectơ, và $\lVert \cdot \rVert_\psi$ là một chuẩn trên không gian đó, nếu đồng nhất các biến bằng nhau hầu chắc chắn. Nếu $\lVert X_i \rVert_\psi \le K$ với $i = 1, \ldots, N$ thì $\mathbb{E}[\max_{i \le N}|X_i|] \le K\,\psi^{-1}(N)$.
:::

::: proof
Chứng minh phần 1 của @prop:sgv-norm dùng được cho mọi hàm lồi tăng. Đặt $\psi(x) = 0$ với $x < 0$. Khi đó $\psi$ lồi trên $\mathbb{R}$, vì nó tăng và $\psi(0) = 0$. Tính lồi cũng cho $\psi(x) \ge x\,\psi(1)$ với $x \ge 1$, nên một biến có chuẩn hữu hạn là khả tích, và áp dụng được bất đẳng thức Jensen (@prop:lsp-jensen). Chỉ $X = 0$ có chuẩn 0: nếu $\psi(\mathbb{E}|X|/s) \le 1$ với mọi $s > 0$ thì $\mathbb{E}|X| \le s\,\psi^{-1}(1)$ với mọi $s > 0$. Đối với giá trị lớn nhất, cho $K > 0$ và đặt $Z = \max_i|X_i|$. Giống như trong @eq:sgv-attained, $\mathbb{E}\,\psi(|X_i|/K) \le 1$. Vì $\psi$ tăng, $\psi(Z/K) \le \sum_i \psi(|X_i|/K)$, và bất đẳng thức Jensen cho $\psi(\mathbb{E}[Z]/K) \le \mathbb{E}\,\psi(Z/K) \le N$.
:::

Vậy kỳ vọng của giá trị lớn nhất không vượt quá $KN^{1/p}$ khi các mômen cấp $p$ bị chặn, $K\log(N + 1)$ khi có đuôi mũ, và $K\sqrt{\log(N + 1)}$ khi có đuôi dưới Gauss.

::: example ex:sgv-disjoint (Cận này đạt được)
Chia không gian xác suất thành $N$ biến cố $A_1, \ldots, A_N$, mỗi biến cố có xác suất $\frac{1}{N}$, và đặt $X_i = \psi^{-1}(N)\,\mathbf{1}_{A_i}$. Khi đó $\mathbb{E}\,\psi(X_i) = \frac{1}{N} \cdot N = 1$, nên $\lVert X_i \rVert_\psi = 1$. Đúng một trong các biến khác 0, nên giá trị lớn nhất luôn là $\psi^{-1}(N)$.
:::

::: check chk:sgv-maxima
1. Hãy chặn kỳ vọng của biến lớn nhất trong 500 biến Gauss có kỳ vọng 0 và phương sai 4. Bạn có cần biết hiệp phương sai của chúng không?
2. Cho $X_1, \ldots, X_N$ thỏa mãn $\mathbb{E}[X_i^4] \le 1$. Hãy chặn $\mathbb{E}[\max_i|X_i|]$, và tính cận đó khi $N = 10^4$.
:::
