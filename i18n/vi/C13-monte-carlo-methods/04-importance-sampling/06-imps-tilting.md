---
title: "Phép nghiêng và các biến cố hiếm"
source: content/C13-monte-carlo-methods/04-importance-sampling/06-imps-tilting.md
source_hash: "1d2de0ec"
translator: agent
reviewed_by: ""
---

Cho $p_n$ là một xác suất dần tới 0 khi một tham số $n$ tăng. Theo @eq:mcin-relative-error, Monte Carlo thô cần khoảng $1/p_n$ lần rút để đạt một sai số tương đối cố định. Mục này định nghĩa hai cách để một ước lượng làm tốt hơn, và chứng minh rằng phép nghiêng mũ có tính chất yếu hơn trong hai tính chất đó cho đuôi của một tổng.

## Hai loại hiệu quả

Với mỗi $n$, cho $R_n$ là một biến ngẫu nhiên với $\mathbb{E} R_n = p_n > 0$, và cho $p_n \to 0$. Trung bình của $N$ bản sao của $R_n$ có phương sai tương đối $\operatorname{Var}(R_n)/(N p_n^2)$. Vì vậy tỉ số $\mathbb{E} R_n^2 / p_n^2 = 1 + \operatorname{Var}(R_n)/p_n^2$ cho biết chi phí của một sai số tương đối cố định.

::: definition def:imps-bounded-relative-error (Sai số tương đối bị chặn) {lean="none: Mathlib has no name for this property"}
Họ $(R_n)$ có **sai số tương đối bị chặn** nếu $\sup_n \mathbb{E} R_n^2 / p_n^2 < \infty$.
:::

::: definition def:imps-logarithmic-efficiency (Hiệu quả lôgarit) {lean="none: Mathlib has no name for this property"}
Họ $(R_n)$ có **hiệu quả lôgarit** nếu

$$ \lim_{n \to \infty} \frac{\log \mathbb{E} R_n^2}{2 \log p_n} = 1 . $$
:::

Vì $\mathbb{E} R_n^2 \ge (\mathbb{E} R_n)^2 = p_n^2$ và $\log p_n < 0$, tỉ số trong giới hạn luôn không quá 1. Vậy hiệu quả lôgarit nói rằng $\mathbb{E} R_n^2$ không lớn hơn $p_n^2$ nhiều lắm trên thang của các số mũ: với mỗi $\varepsilon > 0$, $\mathbb{E} R_n^2 \le p_n^{2 - \varepsilon}$ với mọi $n$ đủ lớn. Sai số tương đối bị chặn kéo theo hiệu quả lôgarit. Nếu $\mathbb{E} R_n^2 \le C p_n^2$, thì

$$ 1 \ge \frac{\log \mathbb{E} R_n^2}{2 \log p_n} \ge \frac{\log C}{2 \log p_n} + 1 \to 1 . $$

Giá trị ghi lại thô $R_n = \mathbf{1}_A$ với $\mathbb{P}(A) = p_n$ có $\mathbb{E} R_n^2 = p_n$, nên tỉ số bằng $\frac{1}{2}$. Nó không có tính chất nào trong hai tính chất trên.

## Ước lượng theo phép nghiêng

Cho $X_1, X_2, \ldots$ là các biến ngẫu nhiên thực độc lập cùng phân phối, không phải hằng số, với kỳ vọng $m$ và một [[cumulant-generating-function|hàm sinh tích lũy]] $\Lambda$ hữu hạn trên $\mathbb{R}$. Đặt $S_n = X_1 + \cdots + X_n$, cho $a > m$, và đặt $p_n = \mathbb{P}(S_n \ge na)$. [[rate-function|Hàm tốc độ]] $I$ của nó được cho bởi @eq:ldev-rate.

Phân phối đề xuất là [[exponential-tilting|phép nghiêng mũ]] của @def:ldev-tilted. Trong mục này ta viết $\lambda$ cho phép nghiêng, ở chỗ P3 viết $\theta$. Cho $\Lambda'(\lambda) = a$. Dưới $\mathbb{P}_\lambda$ của phần 2 của @prop:ldev-tilted-mean, các $X_i$ độc lập cùng phân phối với kỳ vọng $a$, nên biến cố $\{S_n \ge na\}$ không còn hiếm nữa. Giá trị ghi lại là

$$ R_n = W_n \mathbf{1}\{S_n \ge na\} , \qquad W_n = e^{-\lambda S_n + n\Lambda(\lambda)} , $$ {#eq:imps-tilted-record}

và $\mathbb{E}_\lambda R_n = p_n$ theo phần 3 của @prop:ldev-tilted-mean. Ở đây $W_n$ là trọng số quan trọng của vectơ $(X_1, \ldots, X_n)$.

::: theorem thm:imps-log-efficiency (Ước lượng theo phép nghiêng có hiệu quả lôgarit) {lean="none: the change of law is MeasureTheory.integral_toReal_rnDeriv_mul; Cramér's theorem is not in Mathlib"}
Với các giả thiết trên, cho $\lambda \in \mathbb{R}$ thỏa $\Lambda'(\lambda) = a$. Khi đó $\lambda > 0$, $0 < I(a) < \infty$, và

$$ \lim_{n \to \infty} \frac{1}{n} \log \mathbb{E}_\lambda R_n^2 = -2I(a) = 2 \lim_{n \to \infty} \frac{1}{n} \log p_n . $$

Vậy họ $(R_n)$ dưới $\mathbb{P}_\lambda$ có hiệu quả lôgarit.
:::

::: proof
*Kế hoạch.* Cận trên của $\mathbb{E}_\lambda R_n^2$ là @prop:ldev-importance, và cận dưới là $p_n^2$. Định lý Cramér cho tốc độ của $p_n$ trong cả hai cận.

*Dấu của $\lambda$ và giá trị của $I(a)$.* Theo phần 4 của @prop:ldev-tilted-mean, $\Lambda'$ tăng ngặt, và $\Lambda'(0) = m < a = \Lambda'(\lambda)$. Vậy $\lambda > 0$. Hàm $\theta \mapsto \theta a - \Lambda(\theta)$ lõm và có đạo hàm bằng 0 tại $\lambda$, nên $I(a) = \lambda a - \Lambda(\lambda)$, một số hữu hạn. Vì $\Lambda'' > 0$, bất đẳng thức tiếp tuyến ngặt tại $\lambda$ cho $0 = \Lambda(0) > \Lambda(\lambda) - \lambda a$. Vậy $I(a) > 0$.

*Một lần trúng có xác suất dương.* Nếu $\mathbb{P}(X_1 \ge a) = 0$, thì $X_1 < a$ hầu chắc chắn dưới $\mathbb{P}$, và cũng dưới $\mathbb{P}_\lambda$, vì $\mathbb{P}_\lambda$ có cùng các tập có độ đo không. Khi đó kỳ vọng nghiêng $\Lambda'(\lambda)$ sẽ nhỏ hơn $a$. Vậy $\mathbb{P}(X_1 \ge a) > 0$, và phần 2 của @thm:ldev-cramer, tức [[cramer-theorem|định lý Cramér]], cho $\frac{1}{n} \log p_n \to -I(a)$.

*Cận trên.* Với $\theta = \lambda$ và $x = a$, @prop:ldev-importance cho $\operatorname{Var}_\lambda(R_n)/p_n^2 \le e^{-nI(a)}/p_n - 1$, tức là $\mathbb{E}_\lambda R_n^2 \le e^{-nI(a)} p_n$. Vậy

$$ \limsup_n \frac{1}{n} \log \mathbb{E}_\lambda R_n^2 \le -I(a) + \lim_n \frac{1}{n} \log p_n = -2I(a) . $$

*Cận dưới.* $\mathbb{E}_\lambda R_n^2 \ge (\mathbb{E}_\lambda R_n)^2 = p_n^2$, nên $\liminf_n \frac{1}{n} \log \mathbb{E}_\lambda R_n^2 \ge -2I(a)$.

*Hiệu quả.* Chia hai giới hạn cho nhau. Vì $I(a) > 0$, $\log \mathbb{E}_\lambda R_n^2 / (2 \log p_n) \to (-2I(a))/(-2I(a)) = 1$.
:::

Chứng minh dùng cận $W_n \le e^{-n(\lambda a - \Lambda(\lambda))}$ trên biến cố, và $\lambda$ làm cho số mũ lớn nhất. Một phép nghiêng với kỳ vọng $b > a$ làm cho biến cố dễ xảy ra, nhưng khi đó các trọng số gần $S_n = na$ lớn hơn $e^{-nI(a)}$, và ta mất số mũ; @exr:imps-shift-efficiency cho thấy cùng sự mất mát đó cho một đuôi chuẩn. Với một biến cố hai phía như $\{\lvert S_n \rvert \ge na\}$ với các bước chuẩn tắc, không có phép nghiêng đơn lẻ nào có hiệu quả, nhưng hỗn hợp của các phép nghiêng theo $a$ và $-a$ thì có (@exr:imps-two-sided).

## Một đồng xu ra mặt ngửa 80 phần trăm

Cho các $X_i$ là các lần tung một đồng xu cân đối, với các giá trị 0 và 1, và cho $a = 0.8$. Khi đó $\Lambda(\theta) = \log\big( (1 + e^\theta)/2 \big)$, phép nghiêng là $\lambda = \log 4 = 1.386294$, và $\mathbb{P}_\lambda$ tung một đồng xu có xác suất ra mặt ngửa $0.8$. Tốc độ là $I(0.8) = 0.8 \log 1.6 + 0.2 \log 0.4 = 0.192745$. Cả $p_n$ và

$$ \mathbb{E}_\lambda R_n^2 = \mathbb{E}[W_n \mathbf{1}\{S_n \ge na\}] = \sum_{k \ge 0.8n} \binom{n}{k} 2^{-n} \, 4^{-k} \Big( \frac{5}{2} \Big)^n $$

đều là các tổng hữu hạn, và chương trình Go tính chúng một cách chính xác:

| $n$ | $p_n$ | $\frac{1}{n} \log p_n$ | $\frac{1}{n} \log \mathbb{E}_\lambda R_n^2$ | $\operatorname{Var}_\lambda(R_n)/p_n^2$ | $(1 - p_n)/p_n$ |
| --- | --- | --- | --- | --- | --- |
| 25 | $2.038658 \cdot 10^{-3}$ | $-0.24782$ | $-0.44825$ | $2.2693$ | $4.8952 \cdot 10^{2}$ |
| 100 | $5.579545 \cdot 10^{-10}$ | $-0.21307$ | $-0.40795$ | $5.1619$ | $1.7923 \cdot 10^{9}$ |
| 400 | $2.177241 \cdot 10^{-35}$ | $-0.19953$ | $-0.39283$ | $11.1075$ | $4.5930 \cdot 10^{34}$ |
| 1600 | $3.877349 \cdot 10^{-136}$ | $-0.19487$ | $-0.38776$ | $23.1018$ | $2.5791 \cdot 10^{135}$ |

Cột thứ ba dần tới $-I(0.8) = -0.192745$ một cách chậm chạp, và cột thứ tư dần tới $-2I(0.8) = -0.38549$, như định lý khẳng định. Cột cuối là phương sai tương đối của giá trị ghi lại thô. Phương sai tương đối của giá trị ghi lại theo phép nghiêng cũng tăng, nhưng chỉ theo một thừa số gần 2 khi $n$ tăng 4 lần, xấp xỉ như $\sqrt{n}$. Vậy ở đây ước lượng theo phép nghiêng không có sai số tương đối bị chặn. Chi phí của một sai số tương đối cố định tăng như $\sqrt{n}$ với phép nghiêng và như $e^{0.19 n}$ với phương pháp thô.

Với $n = 100$, cận của @prop:ldev-importance là $e^{-nI}/p_n - 1 = 6.6314$, lớn hơn giá trị chính xác $5.1619$. Một lần chạy gồm $10^4$ giá trị ghi lại theo phép nghiêng với hạt giống $(2026, 8)$ cho $5.767914 \cdot 10^{-10}$ với sai số chuẩn $1.292 \cdot 10^{-11}$, tức là cách $p_{100}$ một khoảng $1.46$ sai số chuẩn. Monte Carlo thô sẽ cần khoảng $10^4 \cdot 1.7923 \cdot 10^9 / 5.1619 = 3.5 \cdot 10^{12}$ lần rút để đạt cùng sai số tương đối. @fig:imps-tilting cho thấy vì sao phép nghiêng hiệu quả: phân phối nghiêng đặt khối lượng của nó tại biên của biến cố.

::: figure fig:imps-tilting {fig=c13-imps-tilting width=0.85}
Phân phối của $S_{100}$ với một đồng xu cân đối (các chấm) và với đồng xu nghiêng có xác suất ra mặt ngửa $0.8$ (các vòng tròn), trên thang lôgarit. Biến cố $S_{100} \ge 80$ nằm bên phải đường nét đứt. Phân phối nghiêng có kỳ vọng $na = 80$ nằm trên đường này, nên khoảng một nửa số lần chạy theo phép nghiêng trúng biến cố.
:::

::: pitfall pit:imps-overshoot (Một phép nghiêng vượt quá)
Nghiêng nhiều hơn không cho thêm lần trúng mà không phải trả giá. Một phép nghiêng vượt quá biên $a$ làm cho hầu như mọi lần chạy đều trúng, nhưng các trọng số $e^{-\lambda S_n + n\Lambda(\lambda)}$ gần biên trở nên lớn hơn $p_n$ theo một thừa số tăng theo hàm mũ của $n$. Hãy đặt kỳ vọng nghiêng tại điểm mà biến cố dễ xảy ra nhất; với một đuôi, đó là biên.
:::

::: check chk:imps-tilting

1. Giá trị ghi lại thô của một biến cố hiếm có hiệu quả lôgarit không? Cho giá trị của giới hạn trong @def:imps-logarithmic-efficiency.
2. Với các gia số chuẩn $\mathcal{N}(0, 1)$ và $a > 0$, hãy tìm $\lambda$ và phân phối nghiêng.
3. Trong bảng, phương sai tương đối thô tăng theo thừa số nào khi $n$ đi từ 100 đến 400? So sánh nó với $e^{300 I(0.8)}$.
:::
