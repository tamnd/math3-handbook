---
title: Bổ đề Kronecker và luật mạnh Kolmogorov
source: content/P3-probability-theory/04-strong-law/05-slaw-kolmogorov.md
source_hash: "f00bf7fc"
translator: agent
reviewed_by: ""
---

@sec:slaw-random-series đã đưa luật mạnh về một chuỗi ngẫu nhiên: nếu $\sum_k (X_k - \mu)/k$ hội tụ thì các trung bình tiến tới $\mu$. Bước này là một sự kiện về số thực, và nó không chứa gì ngẫu nhiên. Trước hết ta xem nó trên một đường đi của chuỗi điều hòa với dấu.

::: example ex:slaw-kronecker-signs (Từ một chuỗi đến một trung bình)
Cho $\varepsilon_k$ là các dấu cân đối, $u_n = \sum_{k \le n} \varepsilon_k / k$, và $u_0 = 0$. Mỗi dấu bằng $\varepsilon_k = k (u_k - u_{k-1})$, nên phép lấy tổng từng phần cho
$$ \varepsilon_1 + \cdots + \varepsilon_n = \sum_{k \le n} k (u_k - u_{k-1}) = n u_n - \sum_{k=0}^{n-1} u_k . $$
Chia cho $n$:
$$ \frac{\varepsilon_1 + \cdots + \varepsilon_n}{n} = u_n - \frac1n \sum_{k=0}^{n-1} u_k . $$
Chuỗi hội tụ hầu chắc chắn, theo @thm:slaw-variance-series. Trên một đường đi như vậy, $u_n \to u$, và trung bình của $u_0, \ldots, u_{n-1}$ tiến tới cùng giá trị $u$. Vậy trung bình của các dấu tiến tới $0$. @fig:slaw-kronecker vẽ $u_n$ và trung bình của các $u_k$ trên một đường đi: hai đường cong gặp nhau, và khoảng cách giữa chúng là trung bình của các dấu.
:::

::: figure fig:slaw-kronecker {fig=p3-slaw-kronecker width=1.0 panels=2}
Một đường đi của các dấu cân đối, theo $\log_{10} n$ với $n$ đến $10^5$. (a) Các tổng riêng $u_n = \sum_{k \le n} \varepsilon_k / k$ (nét liền) và trung bình chạy của chúng $\frac1n \sum_{k < n} u_k$ (nét đứt); cả hai ổn định tại cùng một giá trị. (b) Các trọng số $1/n$ mà trung bình gán cho $u_0, \ldots, u_{n-1}$, với $n = 10$ và $n = 40$: mỗi $u_k$ cố định nhận một trọng số tiến tới $0$.
:::

## Bổ đề Kronecker

::: lemma lem:slaw-kronecker (Bổ đề Kronecker)
Cho $0 < b_1 \le b_2 \le \cdots$ với $b_n \to \infty$, và cho $x_1, x_2, \ldots$ là các số thực. Nếu $\sum_n x_n / b_n$ hội tụ thì
$$ \frac{1}{b_n} \sum_{k \le n} x_k \to 0 . $$
:::

::: proof
Đặt $u_n = \sum_{k \le n} x_k / b_k$, với $u_0 = 0$ và $b_0 = 0$, và đặt $u = \lim_n u_n$. Khi đó $x_k = b_k (u_k - u_{k-1})$, và phép lấy tổng từng phần cho
$$ \sum_{k \le n} x_k = b_n u_n - \sum_{k \le n} (b_k - b_{k-1}) u_{k-1} . $$
Đặt $w_k = (b_k - b_{k-1}) / b_n$ với $k \le n$. Các trọng số này không nhỏ hơn $0$ và có tổng bằng $1$. Do đó
$$ \frac{1}{b_n} \sum_{k \le n} x_k = u_n - \sum_{k \le n} w_k u_{k-1} = (u_n - u) - \sum_{k \le n} w_k (u_{k-1} - u) . $$
Số hạng thứ nhất tiến tới $0$. Với số hạng thứ hai, cố định $\varepsilon > 0$ và chọn $K$ sao cho $|u_{k-1} - u| < \varepsilon$ với $k > K$. Đặt $B = \max_k |u_k - u|$, đại lượng này hữu hạn vì $(u_k)$ hội tụ. Khi đó
$$ \Big| \sum_{k \le n} w_k (u_{k-1} - u) \Big| \le \frac{b_K}{b_n} B + \varepsilon , $$
và vế phải nhỏ hơn $2\varepsilon$ khi $n$ lớn, vì $b_n \to \infty$.
:::

::: lean lem:slaw-kronecker
:::

Chứng minh cho thấy một trung bình có trọng số với các trọng số $w_k$ giữ nguyên giới hạn, khi trọng số của mỗi số hạng cố định tiến tới $0$. Đây là **bổ đề Kronecker**. Các trọng số của @fig:slaw-kronecker là trường hợp $b_k = k$, với $w_k = 1/n$.

## Luật mạnh Kolmogorov

::: theorem thm:slaw-kolmogorov (Luật mạnh Kolmogorov)
Cho $X_1, X_2, \ldots$ độc lập với phương sai hữu hạn, và giả sử
$$ \sum_n \frac{\operatorname{Var}(X_n)}{n^2} < \infty . $$
Khi đó $\frac1n \sum_{k \le n} (X_k - \mathbb{E}[X_k]) \to 0$ hầu chắc chắn.
:::

::: proof
Các biến $(X_k - \mathbb{E}[X_k])/k$ độc lập, có kỳ vọng $0$ và phương sai $\operatorname{Var}(X_k)/k^2$. Tổng các phương sai này hữu hạn, nên $\sum_k (X_k - \mathbb{E}[X_k])/k$ hội tụ hầu chắc chắn theo @thm:slaw-variance-series. Trên biến cố này, @lem:slaw-kronecker với $b_k = k$ và $x_k = X_k - \mathbb{E}[X_k]$ cho kết luận.
:::

::: lean thm:slaw-kolmogorov
:::

Đây là **luật mạnh Kolmogorov**. Nó không cần một phân phối chung, và các phương sai có thể tăng.

::: example ex:slaw-growing-terms (Các số hạng tăng dần)
Cho $X_n = \varepsilon_n n^{0.4}$ với các dấu cân đối. Các phương sai $n^{0.8}$ tăng, nhưng $\sum_n n^{0.8}/n^2 = \sum_n n^{-1.2} < \infty$. Do đó $S_n / n \to 0$ hầu chắc chắn. Với $X_n = \varepsilon_n n^{a}$, điều kiện đúng khi $a < \frac12$. Tại $a = \frac12$, điều kiện không thỏa, và kết luận cũng vậy: $\operatorname{Var}(S_n / n) = (n+1)/(2n) \to \frac12$, và Chương 7 chỉ ra rằng $S_n / n$ gần với một phân phối chuẩn có phương sai $\frac12$. Điều kiện này vẫn không phải là điều kiện cần, và @exr:slaw-not-necessary đưa ra một dãy mà điều kiện không thỏa nhưng $S_n / n \to 0$.
:::

::: example ex:slaw-varying-coins (Các đồng xu có độ lệch thay đổi)
Cho $X_n$ là các biến chỉ thị độc lập với $\mathbb{P}(X_n = 1) = p_n$, với các số $p_n \in [0, 1]$ bất kỳ. Khi đó $\operatorname{Var}(X_n) \le \frac14$, nên
$$ \frac{X_1 + \cdots + X_n}{n} - \frac{p_1 + \cdots + p_n}{n} \to 0 \quad \text{hầu chắc chắn.} $$
Tần suất mặt ngửa đi theo độ lệch trung bình, ngay cả khi các độ lệch không có giới hạn.
:::

## Trường hợp độc lập cùng phân phối qua phép cắt cụt

Với một dãy độc lập cùng phân phối có kỳ vọng hữu hạn nhưng không có phương sai, @thm:slaw-kolmogorov không áp dụng trực tiếp được. Phép cắt cụt tại mức $n$ cho số hạng thứ $n$ khắc phục điều này. Kết quả là luật mạnh của N6 (@thm:fub-strong-law) cho các biến độc lập toàn phần, bằng một chứng minh thứ hai.

::: proposition prop:slaw-iid-truncation (Luật mạnh qua phép cắt cụt)
Cho $X_1, X_2, \ldots$ độc lập cùng phân phối với $\mathbb{E}[|X_1|] < \infty$ và kỳ vọng $\mu$. Khi đó $S_n / n \to \mu$ hầu chắc chắn.
:::

::: proof
Đặt $Y_n = X_n \mathbf{1}\{|X_n| \le n\}$, biến cắt cụt tại mức $n$ (@def:slaw-truncation).

Bước 1. Theo công thức đuôi của N6 (@prop:fub-tail-formula),
$$ \sum_{n \ge 1} \mathbb{P}(|X_n| > n) = \sum_{n \ge 1} \mathbb{P}(|X_1| > n) \le \int_0^\infty \mathbb{P}(|X_1| > t) \, dt = \mathbb{E}[|X_1|] < \infty . $$
Theo @thm:borel-cantelli-first, $X_n = Y_n$ với mọi $n$ lớn, hầu chắc chắn. Do đó $\frac1n \sum_{k \le n} (X_k - Y_k) \to 0$ hầu chắc chắn.

Bước 2. Với $y > 0$ ta có $\sum_{n \ge \max(y, 1)} 1/n^2 \le 2 / \max(y, 1)$. Thật vậy, với $m \ge 1$, $\sum_{n \ge m} 1/n^2 \le 1/m^2 + 1/m \le 2/m$, và số nguyên nhỏ nhất $m \ge \max(y, 1)$ thỏa $2/m \le 2/\max(y, 1)$. Do đó theo @prop:mct-series, mệnh đề cho phép đổi chỗ tổng và kỳ vọng,
$$ \sum_n \frac{\operatorname{Var}(Y_n)}{n^2} \le \sum_n \frac{\mathbb{E}[X_1^2 \mathbf{1}\{|X_1| \le n\}]}{n^2} = \mathbb{E}\Big[ X_1^2 \sum_{n \ge \max(|X_1|, 1)} \frac{1}{n^2} \Big] \le \mathbb{E}\Big[ \frac{2 X_1^2}{\max(|X_1|, 1)} \Big] \le 2 \, \mathbb{E}[|X_1|] . $$
Theo @thm:slaw-kolmogorov, $\frac1n \sum_{k \le n} (Y_k - \mathbb{E}[Y_k]) \to 0$ hầu chắc chắn.

Bước 3. $\mathbb{E}[Y_k] = \mathbb{E}[X_1 \mathbf{1}\{|X_1| \le k\}] \to \mu$ theo hội tụ bị trội (@thm:mct-dominated), với cận $|X_1|$. Do đó các trung bình $\frac1n \sum_{k \le n} \mathbb{E}[Y_k]$ cũng tiến tới $\mu$, bằng cùng lập luận như ở cuối chứng minh của @lem:slaw-kronecker. Ba bước cho $S_n / n \to \mu$.
:::

::: lean prop:slaw-iid-truncation
:::

::: example ex:slaw-pareto-means (Một phân phối Pareto có kỳ vọng hữu hạn)
Cho $X$ có phân phối Pareto với $\mathbb{P}(X > x) = x^{-1.5}$ với $x \ge 1$. Nó có kỳ vọng $3$ và phương sai vô hạn. Ở Bước 1, $\sum_{n \ge 1} \mathbb{P}(X > n) = \sum_n n^{-1.5} = \zeta(1.5) = 2.612$, số này nhỏ hơn $\mathbb{E}[X] = 3$. Chương trình in ra các trung bình chạy với các hạt giống $17$, $18$ và $19$:

| hạt giống | $n = 10^2$ | $10^4$ | $10^6$ |
| --- | --- | --- | --- |
| $17$ | $2.171$ | $2.993$ | $2.984$ |
| $18$ | $3.628$ | $2.838$ | $2.996$ |
| $19$ | $2.626$ | $2.933$ | $2.952$ |

Các trung bình tiến tới $3$, nhưng chậm. Tại $n = 10^6$, cả ba đều thấp hơn $3$ một chút: các giá trị lớn hiếm gặp, những giá trị kéo trung bình lên, vẫn chưa xuất hiện hết.
:::

Chứng minh của Etemadi trong N6 chỉ cần tính độc lập từng đôi, còn chứng minh này cần tính độc lập toàn phần cho bất đẳng thức cực đại. Đổi lại, phương pháp chuỗi cho @thm:slaw-kolmogorov với các biến có phân phối khác nhau, điều mà phương pháp của Etemadi không bao quát được.

::: check chk:slaw-kolmogorov
1. Áp dụng @lem:slaw-kronecker với $b_n = n$ và $x_n = (-1)^n$. Bổ đề nói gì?
2. Cho $X_n$ độc lập với kỳ vọng $0$ và $\operatorname{Var}(X_n) = \sqrt{n}$. Có $S_n / n \to 0$ hầu chắc chắn không?
3. Trong chứng minh của @prop:slaw-iid-truncation, điều gì hỏng nếu ta cắt cụt tại một mức cố định $c$ thay cho mức $n$?
:::
