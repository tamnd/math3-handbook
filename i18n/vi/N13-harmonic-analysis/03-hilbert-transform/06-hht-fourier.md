---
title: "Tích phân Fourier và chuỗi Fourier"
source: content/N13-harmonic-analysis/03-hilbert-transform/06-hht-fourier.md
source_hash: "ebf5439b"
translator: agent
reviewed_by: ""
---

Tích phân riêng $S_R f$ của một tích phân Fourier giữ lại các tần số trong $(-R, R)$. Ký hiệu của nó là $1_{(-R, R)}(\xi) = \frac12 ( \operatorname{sgn}(\xi + R) - \operatorname{sgn}(\xi - R) )$. Tịnh tiến ký hiệu đi $a$ là nhân hàm với $e^{2 \pi i a x}$. Vậy $S_R$ được làm từ hai bản sao của $H$, và nó có các cận của $H$ với mọi $R$ cùng một lúc.

## Hàm liên hợp tuần hoàn

Cho $\mathbb{T} = \mathbb{R} / \mathbb{Z}$ với độ đo Lebesgue trên $[0, 1)$, đặt $e_k(x) = e^{2 \pi i k x}$, và đặt $c_k(f) = \int_0^1 f \overline{e_k} \, dx$. Phép thế $\theta = 2 \pi x$ chuyển các kết quả của N8 sang đây.

::: definition def:hht-conjugate (Hàm liên hợp tuần hoàn)
**Hàm liên hợp tuần hoàn** của $f \in L^2(\mathbb{T})$ là hàm $\tilde f \in L^2(\mathbb{T})$ với
$$ c_k(\tilde f) = -i \operatorname{sgn}(k) \, c_k(f) \qquad (k \in \mathbb{Z}) . $$ {#eq:hht-conjugate}
:::

::: lean def:hht-conjugate
:::

Vậy hàm liên hợp của $\cos 2 \pi k x$ là $\sin 2 \pi k x$ với $k \ge 1$, và hàm liên hợp của một hằng số là $0$. Nếu $f$ là một đa thức lượng giác với $c_0(f) = 0$, được kéo dài với chu kỳ $1$, thì $\tilde f$ là $Hf$ theo nghĩa của @exr:hht-sine. @exr:hht-cotangent cho nhân $\cot \pi x$.

::: proposition prop:hht-conjugate (Các cận của hàm liên hợp) {lean="none: Mathlib has no conjugate function"}
Với $1 < p < \infty$ có một hằng số $B_p$ sao cho $\lVert \tilde f \rVert_p \le B_p \lVert f \rVert_p$ với mọi $f \in L^2(\mathbb{T}) \cap L^p(\mathbb{T})$. Vậy $f \mapsto \tilde f$ mở rộng thành một toán tử bị chặn trên $L^p(\mathbb{T})$.
:::

::: proof
*Các đa thức với $c_0 = 0$.* Cho $f = f_+ + f_-$ là một đa thức lượng giác, trong đó $f_+$ chỉ có các tần số $k > 0$ và $f_-$ chỉ có $k < 0$. Khi đó $\tilde f = -i f_+ + i f_-$. Vậy $f \tilde f = -i f_+^2 + i f_-^2$, hàm liên hợp của nó là $-f_+^2 - f_-^2$, và
$$ \tilde f^{\,2} = -f_+^2 + 2 f_+ f_- - f_-^2 = f^2 + 2 (f \tilde f)^{\sim} . $$ {#eq:hht-square-circle}
Tích $f \tilde f$ lại là một đa thức với $c_0 = 0$. Vậy @eq:hht-doubling đúng, và như trong Bước 1 của @thm:hht-riesz ta có $\lVert \tilde f \rVert_p \le \cot \frac{\pi}{2p} \lVert f \rVert_p$ với $p = 2, 4, 8, \dots$

*Mọi $f$, với $p = 2^k$.* Với một đa thức $f$ ta áp dụng điều này cho $f - c_0(f)$, vốn có chuẩn không quá $2 \lVert f \rVert_p$ và có cùng hàm liên hợp. Với $f \in L^p$ các trung bình Fejér $\sigma_N f$ hội tụ về $f$ trong $L^p$ và trong $L^2$ (@thm:fejr-fejer). Một dãy con của các hàm liên hợp của chúng hội tụ về $\tilde f$ hầu khắp nơi, và bổ đề Fatou cho $B_p = 2 \cot \frac{\pi}{2p}$.

*Các $p$ khác.* Với $p > 2$ ta dùng @thm:hip-riesz-thorin giữa hai lũy thừa của $2$. Theo đẳng thức Parseval, $\int \tilde f g = - \int f \tilde g$ với $f, g \in L^2$. Vậy @lem:hip-converse cho trường hợp $p < 2$ với $B_p = B_{p'}$, như trước.
:::

## Sự hội tụ trong $L^p$

Với $f \in L^p(\mathbb{R})$, $1 \le p < \infty$ và $R > 0$ đặt
$$ S_R f(x) = \int_{\mathbb{R}} f(x - y) \, \frac{\sin 2 \pi R y}{\pi y} \, dy . $$ {#eq:hht-partial-integral}
Nhân này thuộc $L^{p'}$. Với $f \in L^1 \cap L^2$ đây là $\int_{-R}^R \hat f(\xi) e^{2 \pi i x \xi} \, d\xi$. Trên đường tròn đặt $S_N f = \sum_{|k| \le N} c_k(f) e_k$ (@def:fser-partial-sum).

::: theorem thm:hht-partial-sums (Sự hội tụ trong $L^p$) {lean="none: Mathlib has convergence of Fourier series in L2 only"}
Cho $1 < p < \infty$.

1. Với $f \in L^p(\mathbb{R})$ và $R > 0$ ta có $\lVert S_R f \rVert_p \le N_p \lVert f \rVert_p$, và $\lVert S_R f - f \rVert_p \to 0$ khi $R \to \infty$.
2. Với $f \in L^p(\mathbb{T})$ và $N \ge 0$ ta có $\lVert S_N f \rVert_p \le (B_p + 1) \lVert f \rVert_p$, và $\lVert S_N f - f \rVert_p \to 0$ khi $N \to \infty$.
3. Với $p = 1$ cả hai đều sai. Nếu $f \in L^1(\mathbb{R})$ và $\hat f(R) \ne 0$, thì $S_R f \notin L^1(\mathbb{R})$. Có $f \in L^1(\mathbb{T})$ sao cho $S_N f$ không hội tụ trong $L^1(\mathbb{T})$.
:::

::: proof
*Phần 1.* Đặt $M_a f(x) = e^{2 \pi i a x} f(x)$. Biến đổi của $M_a f$ là $\hat f(\xi - a)$. Vậy $M_{-R} H M_R$ có ký hiệu $-i \operatorname{sgn}(\xi + R)$, và
$$ S_R = \frac{i}{2} \big( M_{-R} H M_R - M_R H M_{-R} \big) $$ {#eq:hht-modulation}
trên $L^1 \cap L^2$. Các thừa số $M_a$ không thay đổi chuẩn, nên $\lVert S_R f \rVert_p \le N_p \lVert f \rVert_p$ với $f \in L^1 \cap L^2 \cap L^p$. Với $f \in L^p$ lấy các $f_n$ như vậy với $f_n \to f$ trong $L^p$. Khi đó $S_R f_n(x) \to S_R f(x)$ với mọi $x$ theo bất đẳng thức Hölder, và bổ đề Fatou cho cận cần tìm.

Để chứng minh sự hội tụ, đặt $F_\lambda(x) = \lambda \big( \frac{\sin \pi \lambda x}{\pi \lambda x} \big)^2$, tức nhân Fejér của đường thẳng. Biến đổi của nó là $\max(0, 1 - \frac{|\xi|}{\lambda})$. Với $g \in L^1 \cap L^2 \cap L^p$ hàm $g_\lambda = g * F_\lambda$ không có tần số nào ngoài $[-\lambda, \lambda]$, nên $S_R g_\lambda = g_\lambda$ với $R > \lambda$. Vì $\int F_1 = 1$ và $F_\lambda(x) = \lambda F_1(\lambda x)$, @prop:lsp-translation và sự hội tụ bị trội cho $\lVert g_\lambda - g \rVert_p \le \int F_1(y) \lVert g(\cdot - \tfrac{y}{\lambda}) - g \rVert_p \, dy \to 0$ khi $\lambda \to \infty$. Vậy các hàm $h$ thỏa mãn $S_R h = h$ với mọi $R$ đủ lớn là trù mật, và với $h$ như vậy
$$ \limsup_{R \to \infty} \lVert S_R f - f \rVert_p \le \limsup_{R \to \infty} \lVert S_R (f - h) \rVert_p + \lVert h - f \rVert_p \le (N_p + 1) \lVert f - h \rVert_p . $$

*Phần 2.* Với $N = 0$ ta có $S_0 f = c_0(f)$. Với $f \in L^2(\mathbb{T})$ và $N \ge 1$, so sánh các hệ số cho
$$ S_N f = \frac{i}{2} \big( e_{-N} \, (e_N f)^{\sim} - e_N \, (e_{-N} f)^{\sim} \big) + \frac12 \big( c_{-N}(f) e_{-N} + c_N(f) e_N \big) . $$ {#eq:hht-modulation-circle}
Phần thứ nhất giữ lại các tần số $\pm N$ với thừa số $\frac12$, và phần thứ hai sửa lại điều này. Vì $|c_k(f)| \le \lVert f \rVert_p$, cận đúng với $f \in L^2 \cap L^p$, rồi đúng với mọi $f \in L^p$. Các đa thức lượng giác trù mật theo @thm:fejr-fejer, và với chúng $S_N h = h$ khi $N$ lớn.

*Phần 3.* Với $f \in L^1(\mathbb{R})$ hàm $S_R f$ thuộc $L^2$, vì nhân thuộc $L^2$, và biến đổi của nó là $1_{(-R, R)} \hat f$. Nếu $S_R f$ thuộc $L^1$, thì biến đổi của nó bằng một hàm liên tục hầu khắp nơi. Nhưng biến đổi đó có một bước nhảy tại $R$. Trường hợp đường tròn là @exr:hht-l1-divergence.
:::

@fig:hht-partial-sums cho thấy các tổng riêng của một hàm có một điểm kỳ dị.

::: figure fig:hht-partial-sums {fig=n13-hht-partial-sums width=0.95}
Trái: hàm $|x|^{-1/2}$ trên $(-\frac12, \frac12)$, được kéo dài với chu kỳ $1$, và các tổng riêng của nó với $N = 4$ và $N = 16$. Phải: khoảng cách $\lVert S_N f - f \rVert_{3/2}$ với $N = 1, 2, 4, \dots, 64$. Đường cong nét đứt là một bội của $N^{-1/6}$. Hàm này thuộc $L^p$ với $p < 2$ và không thuộc $L^2$.
:::

::: example ex:hht-cos-log (Một hàm trong $L^1$ có chuỗi liên hợp không đến từ $L^1$)
Cho $a_k = \frac{1}{\log k}$ với $k \ge 2$. Ta chọn $a_1$ và $a_0$ sao cho $a_k - 2 a_{k+1} + a_{k+2} \ge 0$ với mọi $k \ge 0$. Điều này làm được vì $\frac{1}{\log x}$ lồi với $x > 1$. Gọi $F_n$ là nhân Fejér tuần hoàn với các hệ số $\max(0, 1 - \frac{|k|}{n})$. Nó dương và có tích phân $1$. Hai lần lấy tổng từng phần cho
$$ f = \sum_{n \ge 1} n (a_{n-1} - 2 a_n + a_{n+1}) F_n , \qquad \sum_{n \ge 1} n (a_{n-1} - 2 a_n + a_{n+1}) = a_0 , \qquad c_k(f) = a_{|k|} . $$
Vậy $f \in L^1(\mathbb{T})$, và $\sum_{k \ge 2} \frac{\cos 2 \pi k x}{\log k}$ là chuỗi Fourier của $\frac12 (f - a_0) - a_1 \cos 2 \pi x$, một hàm trong $L^1$.

Bây giờ giả sử $\sum_{k \ge 2} \frac{\sin 2 \pi k x}{\log k}$ là chuỗi Fourier của $g \in L^1(\mathbb{T})$. Đặt $G(x) = \int_0^x g \, dy$. Vì $c_0(g) = 0$, hàm $G$ liên tục trên $\mathbb{T}$, và $c_k(G) = \frac{c_k(g)}{2 \pi i k} = - \frac{1}{4 \pi |k| \log |k|}$ với $|k| \ge 2$. Các trung bình Fejér của $G$ tại $0$ hội tụ, theo @thm:fejr-fejer. Mọi hệ số này có cùng dấu, nên $\sum \frac{1}{k \log k}$ sẽ phải hội tụ. Nhưng chuỗi đó phân kỳ, nên không có $g$ như vậy.

Nếu cận của @prop:hht-conjugate đúng với $p = 1$, thì các hàm liên hợp của các trung bình Fejér của $f$ sẽ là một dãy Cauchy trong $L^1(\mathbb{T})$. Giới hạn của chúng sẽ có các hệ số $-i \operatorname{sgn}(k) \, a_{|k|}$. Đây là các hệ số của $2 g + 2 a_1 \sin 2 \pi x$, và ta đã thấy rằng không có $g$ nào như vậy. Vậy cận này sai tại $p = 1$.
:::

## Chuỗi trực giao

Ta nói được gì về sự hội tụ tại một điểm? Trước hết ta chỉ dùng việc các hàm trực giao. Cho $\mu$ là một độ đo và cho $u_1, u_2, \dots$ trực giao trong $L^2(\mu)$. Một tổng riêng $u_1 + \dots + u_j$ phụ thuộc vào $j$, và có nhiều $j$. Nhưng mỗi tổng riêng là tổng của một ít đoạn lấy từ một danh sách nhỏ.

::: lemma lem:hht-dyadic-max (Giá trị lớn nhất của các tổng riêng) {lean="none: new; Mathlib has no maximal inequality for orthogonal functions"}
Cho $u_1, \dots, u_n$ trực giao trong $L^2(\mu)$ với $n \le 2^m$. Khi đó
$$ \Big\lVert \max_{1 \le j \le n} |u_1 + \dots + u_j| \Big\rVert_2 \le (m + 1) \Big( \sum_{k=1}^n \lVert u_k \rVert_2^2 \Big)^{1/2} . $$ {#eq:hht-dyadic-max}
:::

::: proof
Ta có thể thêm các hàm không, nên cho $n = 2^m$. Với $0 \le i \le m$ chia $\{1, \dots, 2^m\}$ thành $2^{m-i}$ đoạn có độ dài $2^i$, và gọi $v_{i,1}, v_{i,2}, \dots$ là các tổng của $u_k$ trên các đoạn này (@fig:hht-dyadic-sums). Theo các chữ số nhị phân của $j$, tập $\{1, \dots, j\}$ là một hợp rời của các đoạn với nhiều nhất một đoạn cho mỗi độ dài. Vậy
$$ \max_j |u_1 + \dots + u_j| \le \sum_{i=0}^m \max_l |v_{i,l}| \le \sum_{i=0}^m \Big( \sum_l |v_{i,l}|^2 \Big)^{1/2} . $$
Với mỗi $i$ chuẩn của căn cuối cùng trong $L^2(\mu)$ là $\big( \sum_l \lVert v_{i,l} \rVert_2^2 \big)^{1/2} = \big( \sum_k \lVert u_k \rVert_2^2 \big)^{1/2}$, theo tính trực giao. Có $m + 1$ giá trị của $i$.
:::

::: figure fig:hht-dyadic-sums {fig=n13-hht-dyadic-sums width=0.85}
Các đoạn của những chỉ số từ $1$ đến $16$. Tập $\{1, \dots, 13\}$ là hợp của ba đoạn sẫm màu, vì $13 = 8 + 4 + 1$. Mỗi hàng góp nhiều nhất một đoạn.
:::

::: theorem thm:hht-rademacher-menshov (Rademacher-Menshov) {lean="none: new; Mathlib has no theorem on almost everywhere convergence of orthogonal series"}
Cho $\varphi_1, \varphi_2, \dots$ trực chuẩn trong $L^2(\mu)$, và cho $a_k$ là các số phức với
$$ A^2 = \sum_{k \ge 1} |a_k|^2 (1 + \log_2 k)^2 < \infty . $$
Khi đó $\sum_k a_k \varphi_k$ hội tụ hầu khắp nơi, và $\big\lVert \sup_n \big| \sum_{k \le n} a_k \varphi_k \big| \big\rVert_2 \le 3 A$.
:::

Đây là **định lý Rademacher-Menshov**. Lôgarit là cái giá phải trả cho số lượng các tổng riêng.

::: proof
Với $m \ge 0$ gọi $P_m$ là tổng của $a_k \varphi_k$ trên $2^m \le k < 2^{m+1}$, và gọi $Q_m$ là giá trị lớn nhất của môđun các tổng riêng của đoạn này. Trong đoạn này $1 + \log_2 k \ge m + 1$. Vậy với $A_m^2 = \sum |a_k|^2 (1 + \log_2 k)^2$ lấy trên đoạn này, @lem:hht-dyadic-max cho
$$ \lVert P_m \rVert_2 \le \frac{A_m}{m + 1} , \qquad \lVert Q_m \rVert_2 \le (m + 1) \cdot \frac{A_m}{m + 1} = A_m , \qquad \sum_m A_m^2 = A^2 . $$
Theo bất đẳng thức Cauchy-Schwarz $\sum_m \lVert P_m \rVert_2 \le \big( \sum_m \frac{1}{(m+1)^2} \big)^{1/2} A = \frac{\pi}{\sqrt6} A$. Vậy $\sum_m |P_m|$ thuộc $L^2$, và nó hữu hạn hầu khắp nơi. Do đó các tổng riêng tới $k = 2^m - 1$ hội tụ hầu khắp nơi. Ta cũng có $\int \sum_m Q_m^2 \, d\mu \le A^2$, nên $Q_m \to 0$ hầu khắp nơi. Giữa $2^m$ và $2^{m+1}$ các tổng riêng thay đổi không quá $Q_m$, nên cả dãy hội tụ. Cuối cùng $\sup_n | \cdot | \le \sum_m |P_m| + \big( \sum_m Q_m^2 \big)^{1/2}$, và $\frac{\pi}{\sqrt6} + 1 < 3$.
:::

Menshov đã chứng minh rằng với các hệ trực chuẩn tổng quát, không thể thay thừa số $\log^2 k$ bởi một thừa số nhỏ hơn [@menshov1923]. Với các hàm mũ, định lý này còn kém xa điều thực sự đúng.

## Định lý Carleson

Với $f \in L^1(\mathbb{T})$ **toán tử Carleson** là tổng riêng cực đại
$$ \mathcal{C} f(x) = \sup_{N \ge 0} |S_N f(x)| . $$ {#eq:hht-carleson-operator}

::: proposition prop:hht-maximal-principle (Một cận cực đại cho sự hội tụ) {lean="none: Mathlib has no general form of this principle"}
Cho $1 \le p < \infty$, và cho $T_1, T_2, \dots$ là các toán tử tuyến tính từ $L^p(\mu)$ vào các hàm đo được nhận giá trị trong $\mathbb{C}$. Giả sử có $C$ sao cho
$$ \mu\Big\{ \sup_N |T_N f| > \alpha \Big\} \le \frac{C}{\alpha^p} \lVert f \rVert_p^p \qquad (f \in L^p(\mu), \ \alpha > 0) , $$
và $T_N h \to h$ hầu khắp nơi với mỗi $h$ trong một tập con trù mật của $L^p(\mu)$. Khi đó $T_N f \to f$ hầu khắp nơi với mỗi $f \in L^p(\mu)$.
:::

::: proof
Đặt $\Lambda f = \limsup_N |T_N f - f|$. Với $h$ trong tập trù mật ta có $\Lambda f \le \sup_N |T_N(f - h)| + |f - h|$ hầu khắp nơi. Vậy $\mu\{ \Lambda f > 2 \alpha \} \le \frac{C + 1}{\alpha^p} \lVert f - h \rVert_p^p$, và có thể làm cho vế phải nhỏ tùy ý. Vậy $\Lambda f = 0$ hầu khắp nơi.
:::

Với chuỗi Fourier, tập trù mật là tập các đa thức lượng giác. Vậy sự hội tụ hầu khắp nơi với mọi $f \in L^p(\mathbb{T})$ suy ra từ một cận yếu cho $\mathcal{C}$.

::: remark rem:hht-carleson (Các định lý của Carleson và Hunt)
**Định lý Carleson** nói rằng chuỗi Fourier của mỗi $f \in L^2(\mathbb{T})$ hội tụ về $f$ hầu khắp nơi [@carleson1966]. Hunt đã chứng minh $\lVert \mathcal{C} f \rVert_p \le C_p \lVert f \rVert_p$ với $1 < p < \infty$, nên chuỗi hội tụ hầu khắp nơi với mỗi $f \in L^p(\mathbb{T})$ khi $p > 1$ [@hunt1968]. Với $p = 1$ điều này sai: Kolmogorov đã dựng một hàm trong $L^1(\mathbb{T})$ có chuỗi Fourier phân kỳ hầu khắp nơi [@kolmogorov1923]. Ta phát biểu các định lý này và không chứng minh chúng. Theo @eq:hht-modulation-circle, cận cho $\mathcal{C}$ là một cận cho cận trên đúng của các hàm liên hợp được điều biến theo mọi $N$. @thm:hht-cotlar kiểm soát cận trên đúng theo các phép cắt, nhưng không kiểm soát cận trên đúng này.
:::

## Chứng minh của định lý Carleson {#sec:hht-n37-link}

Tập N37 về sau chứng minh cận cho $\mathcal{C}$ bằng giải tích thời gian-tần số. Chứng minh đó chia toán tử thành các mảnh sống trên các hình chữ nhật trong mặt phẳng của vị trí và tần số. @lem:hht-dyadic-max là một ví dụ đầu tiên về cái lợi thu được từ một danh sách các đoạn.

::: check chk:hht-fourier
1. Trên $L^2(\mathbb{T})$, $f \mapsto \frac12 (f + i \tilde f) + \frac12 c_0(f)$ là toán tử nào? Nó có bị chặn trên $L^p(\mathbb{T})$ với $1 < p < \infty$ không?
2. Cho $f \in L^1(\mathbb{R})$ với $\hat f \ge 0$ và $\hat f(0) = 1$. Hàm $S_R f$ có khả tích với mỗi $R > 0$ không?
3. Có áp dụng được @thm:hht-rademacher-menshov cho $\sum_{k \ge 2} \frac{1}{\sqrt k \log^2 k} \varphi_k$ không?
:::
