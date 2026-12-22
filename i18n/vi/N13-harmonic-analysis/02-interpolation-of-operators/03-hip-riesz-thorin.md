---
title: "Định lý của Riesz và Thorin"
source: content/N13-harmonic-analysis/02-interpolation-of-operators/03-hip-riesz-thorin.md
source_hash: "d932ca39"
translator: agent
reviewed_by: ""
---

Một cận của $\lVert Tf \rVert_q$ là một cận của các số $\int (Tf) h \, d\nu$ với $\lVert h \rVert_{q'} \le 1$. Theo bổ đề sau, chỉ cần xét các hàm đơn giản $h$.

::: lemma lem:hip-converse (Chiều đảo của bất đẳng thức Hölder) {lean="none: Mathlib has isGreatest_Lp for finite sums, but not this statement for measures"}
Cho $\nu$ là $\sigma$-hữu hạn và $1 \le q \le \infty$. Cho $g$ là một hàm đo được trên $Y$, khả tích trên mỗi tập có độ đo hữu hạn, và giả sử $\big| \int g h \, d\nu \big| \le K \lVert h \rVert_{q'}$ với mọi $h \in S(\nu)$. Khi đó $\lVert g \rVert_q \le K$.
:::

::: proof
Cho $Y_1 \subseteq Y_2 \subseteq \cdots$ là các tập có độ đo hữu hạn với hợp là $Y$. Một hàm $h$ đo được, bị chặn và triệt tiêu ở ngoài $Y_n$ là giới hạn đều của các hàm đơn giản cũng triệt tiêu ở đó. Vậy bất đẳng thức đã cho cũng đúng với $h$.

Đặt $E_n = Y_n \cap \{ |g| \le n \}$ và $g_n = g 1_{E_n}$. Viết $\operatorname{sgn} w = w / |w|$ với $w \ne 0$ và $\operatorname{sgn} 0 = 0$. Nếu $q < \infty$, ta lấy $h = \overline{\operatorname{sgn} g_n} \, |g_n|^{q-1}$. Khi đó $\int g h = \lVert g_n \rVert_q^q$. Nếu $q > 1$, thì $\lVert h \rVert_{q'} = \lVert g_n \rVert_q^{q-1}$, còn nếu $q = 1$, thì $\lVert h \rVert_\infty \le 1$. Vậy $\lVert g_n \rVert_q \le K$, và định lý hội tụ đơn điệu cho $\lVert g \rVert_q \le K$.

Cho $q = \infty$. Nếu $\{ |g| > K \}$ có độ đo dương, thì có $\delta > 0$, có $n$ và có một tập $B \subseteq E_n$ với $0 < \nu(B) < \infty$ và $|g| \ge K + \delta$ trên $B$. Với $h = \overline{\operatorname{sgn} g} \, 1_B$ ta sẽ có $\int g h \ge (K + \delta) \nu(B) = (K + \delta) \lVert h \rVert_1$, một mâu thuẫn.
:::

::: theorem thm:hip-riesz-thorin (Định lý nội suy Riesz-Thorin) {lean="none: new; Mathlib has the three lines theorem but no interpolation of operators"}
Cho $\nu$ là $\sigma$-hữu hạn, và cho $1 \le p_0, p_1, q_0, q_1 \le \infty$. Cho $T$ là một ánh xạ tuyến tính từ không gian $L^{p_0}(\mu) + L^{p_1}(\mu)$ các hàm phức vào các hàm đo được trên $Y$, với
$$ \lVert Tf \rVert_{q_0} \le M_0 \lVert f \rVert_{p_0} \quad (f \in L^{p_0}) , \qquad \lVert Tf \rVert_{q_1} \le M_1 \lVert f \rVert_{p_1} \quad (f \in L^{p_1}) . $$
Cho $0 < \theta < 1$, và cho $p$ và $q$ như trong @eq:hip-theta. Khi đó $L^p(\mu) \subseteq L^{p_0}(\mu) + L^{p_1}(\mu)$, và
$$ \lVert Tf \rVert_q \le M_0^{1 - \theta} M_1^{\theta} \, \lVert f \rVert_p \qquad (f \in L^p(\mu)) . $$ {#eq:hip-riesz-thorin}
:::

Chứng minh di chuyển $f$ dọc theo một đường giải tích. Hàm $|f|^{p/p_0}$ thuộc $L^{p_0}$, và $|f|^{p/p_1}$ thuộc $L^{p_1}$. Vậy ta đổi số mũ của $|f|$ từ $\frac{p}{p_0}$ sang $\frac{p}{p_1}$ dọc theo dải, còn acgumen của $f$ thì không đổi. Trên một đường thẳng đứng, chỉ acgumen của $|f|^{P(z)}$ thay đổi. Ở đây các vô hướng phải là phức.

::: proof
*Trường hợp $p_0 = p_1$.* Khi đó $p = p_0$, và $Tf$ thuộc $L^{q_0}$ và thuộc $L^{q_1}$ với $f \in L^p$. Theo @eq:hip-log-convex, $\lVert Tf \rVert_q \le \lVert Tf \rVert_{q_0}^{1-\theta} \lVert Tf \rVert_{q_1}^{\theta}$, và số này không quá vế phải của @eq:hip-riesz-thorin. Từ đây trở đi $p_0 \ne p_1$, nên $1 < p < \infty$.

*Các hàm đơn giản.* Cho $f \in S(\mu)$ với $\lVert f \rVert_p = 1$ và $h \in S(\nu)$ với $\lVert h \rVert_{q'} = 1$. Viết
$$ f = \sum_k |a_k| e^{i \alpha_k} 1_{A_k} , \qquad h = \sum_l |b_l| e^{i \beta_l} 1_{B_l} , $$
là các tổng hữu hạn với các số $a_k, b_l$ khác không, các tập $A_k$ rời nhau và các tập $B_l$ rời nhau, tất cả đều có độ đo hữu hạn. Với $z \in S$ đặt
$$ P(z) = p \Big( \frac{1 - z}{p_0} + \frac{z}{p_1} \Big) , \qquad Q(z) = q' \Big( \frac{1 - z}{q_0'} + \frac{z}{q_1'} \Big) , $$
và $Q(z) = 1$ nếu $q' = \infty$. Khi đó $P(\theta) = Q(\theta) = 1$, vì @eq:hip-theta kéo theo cùng hệ thức đó cho $\frac{1}{q'}$. Đặt
$$ f_z = \sum_k |a_k|^{P(z)} e^{i \alpha_k} 1_{A_k} , \qquad h_z = \sum_l |b_l|^{Q(z)} e^{i \beta_l} 1_{B_l} , \qquad F(z) = \int_Y (T f_z) \, h_z \, d\nu . $$
Vì $T$ tuyến tính,
$$ F(z) = \sum_{k, l} |a_k|^{P(z)} |b_l|^{Q(z)} e^{i (\alpha_k + \beta_l)} \int_{B_l} T 1_{A_k} \, d\nu . $$
Các tích phân này hữu hạn, vì $T 1_{A_k} \in L^{q_0}(\nu)$ và $\nu(B_l) < \infty$. Vậy $F$ là một tổng hữu hạn các hạng tử $c \, e^{\lambda z}$ với $\lambda$ thực. Nó là một hàm nguyên, và bị chặn trên $S$.

*Hai cạnh.* Cho $z = iy$. Nếu $p_0 < \infty$, thì $\operatorname{Re} P(iy) = \frac{p}{p_0}$, nên $|f_{iy}|^{p_0} = |f|^p$ và $\lVert f_{iy} \rVert_{p_0} = 1$. Nếu $p_0 = \infty$, thì $\operatorname{Re} P(iy) = 0$, nên $|f_{iy}| \le 1$. Tương tự $\lVert h_{iy} \rVert_{q_0'} \le 1$. (Nếu $q' = \infty$, thì $q_0 = q_1 = 1$ và $h_z = h$.) Bất đẳng thức Hölder và cận thứ nhất của $T$ cho $|F(iy)| \le \lVert T f_{iy} \rVert_{q_0} \lVert h_{iy} \rVert_{q_0'} \le M_0$. Cùng phép tính đó tại $z = 1 + iy$ cho $|F(1 + iy)| \le M_1$. Theo @thm:hip-three-lines, $\big| \int_Y (Tf) h \, d\nu \big| = |F(\theta)| \le M_0^{1 - \theta} M_1^{\theta}$. Điều này đúng với mọi $h \in S(\nu)$ có chuẩn $1$ trong $L^{q'}$, và $Tf$ khả tích trên các tập có độ đo hữu hạn. Vậy @lem:hip-converse cho @eq:hip-riesz-thorin với $f \in S(\mu)$.

*Toàn bộ $L^p$.* Ta có thể giả sử $p_0 < p < p_1$; nếu không, ta đổi chỗ hai đầu mút và thay $\theta$ bằng $1 - \theta$. Cho $f \in L^p(\mu)$, đặt $E = \{ |f| > 1 \}$, và viết $f = g + h$ với $g = f 1_E$ và $h = f - g$. Khi đó $|g|^{p_0} \le |f|^p$, và $|h|^{p_1} \le |f|^p$ nếu $p_1 < \infty$, và $|h| \le 1$. Vậy $g \in L^{p_0}$ và $h \in L^{p_1}$, và điều này chứng minh bao hàm thức.

Chọn các hàm đơn giản $s_n$ với $|s_n| \le |f|$ và $s_n \to f$, hội tụ đều trên tập mà ở đó $|f| \le 1$. Vì $s_n$ đơn giản và thuộc $L^p$, nó thuộc $S(\mu)$. Đặt $g_n = s_n 1_E$ và $h_n = s_n - g_n$. Khi đó $|g_n - g|^{p_0} \le 2^{p_0} |f|^p$, nên $g_n \to g$ trong $L^{p_0}$ theo định lý hội tụ bị trội. Tương tự $h_n \to h$ trong $L^{p_1}$, theo hội tụ đều nếu $p_1 = \infty$. Do đó $T g_n \to T g$ trong $L^{q_0}$ và $T h_n \to T h$ trong $L^{q_1}$. Trong cả hai trường hợp, một dãy con hội tụ hầu khắp nơi, nên $T s_n \to T f$ hầu khắp nơi dọc theo nó. Theo bổ đề Fatou (hoặc trực tiếp, nếu $q = \infty$)
$$ \lVert T f \rVert_q \le \liminf_n \lVert T s_n \rVert_q \le M_0^{1-\theta} M_1^{\theta} \liminf_n \lVert s_n \rVert_p \le M_0^{1-\theta} M_1^{\theta} \lVert f \rVert_p . $$
:::

Theo **định lý nội suy Riesz-Thorin**, biểu đồ kiểu của một toán tử tuyến tính trên $S(\mu)$ là lồi nếu $\nu$ là $\sigma$-hữu hạn, và lôgarit của chuẩn là một hàm lồi trên nó.

::: remark rem:hip-extension (Các toán tử trên hàm đơn giản)
Nếu $T$ chỉ được định nghĩa trên $S(\mu)$, với hai cận ở đó, thì chứng minh cho @eq:hip-riesz-thorin trên $S(\mu)$. Với $p < \infty$ không gian này trù mật trong $L^p(\mu)$, nên $T$ có đúng một mở rộng thành một toán tử bị chặn $L^p(\mu) \to L^q(\nu)$. Một mở rộng thứ hai như vậy, trên $L^r(\mu)$ với $r < \infty$, trùng với nó trên $L^p \cap L^r$, vì các hàm $s_n$ của bước cuối hội tụ tới $f$ theo cả hai chuẩn.
:::

## Bất đẳng thức Hausdorff-Young

Sau đây là chứng minh mà N8 đã bỏ lại ở @thm:plch-hausdorff-young. Ta viết $\mathcal{F} f = \hat f$ cho phép biến đổi của N8.

::: corollary cor:hip-hausdorff-young (Bất đẳng thức Hausdorff-Young) {lean="none: Mathlib has the transform on L1 and on L2, but not this inequality"}
Cho $1 \le p \le 2$ và $f \in L^p(\mathbb{R}^n)$. Khi đó $\lVert \mathcal{F} f \rVert_{p'} \le \lVert f \rVert_p$.
:::

::: proof
Phép biến đổi $\mathcal{F}$ tuyến tính trên $L^1(\mathbb{R}^n) + L^2(\mathbb{R}^n)$, với $\lVert \mathcal{F} f \rVert_\infty \le \lVert f \rVert_1$ và $\lVert \mathcal{F} f \rVert_2 = \lVert f \rVert_2$. Với $1 < p < 2$ ta áp dụng @thm:hip-riesz-thorin với $p_0 = 1$, $q_0 = \infty$, $p_1 = q_1 = 2$, $M_0 = M_1 = 1$ và $\theta = 2 - \frac2p$. Khi đó $1 - \theta + \frac{\theta}{2} = \frac1p$ và $\frac{\theta}{2} = 1 - \frac1p = \frac{1}{p'}$.
:::

Cùng chứng minh đó cho $\lVert \hat f \rVert_{\ell^{p'}} \le \lVert f \rVert_{L^p(\mathbb{T})}$ với chuỗi Fourier, và dấu bằng xảy ra với $f = 1$. Trên $\mathbb{R}^n$ hằng số $1$ không phải là hằng số tốt nhất.

::: example ex:hip-gaussian (Các hàm Gauss)
Cho $f(x) = e^{-\pi |x|^2}$ trên $\mathbb{R}^n$. Khi đó $\hat f = f$ (@thm:ftr-gaussian), và $\lVert f \rVert_p = p^{-n/(2p)}$. Vậy
$$ \frac{\lVert \hat f \rVert_{p'}}{\lVert f \rVert_p} = \bigg( \frac{p^{1/p}}{(p')^{1/p'}} \bigg)^{n/2} . $$
Với $n = 1$ số này là $0.9367$ tại $p = \frac43$ và $0.9532$ tại $p = \frac32$. Khối ở phần mở đầu cho $0.9036$ tại $p = \frac43$. Beckner đã chứng minh rằng tỉ số trên là chuẩn của $\mathcal{F}$ từ $L^p$ đến $L^{p'}$ [@beckner1975]; xem @exr:hip-beckner.
:::

## Các vô hướng thực là chưa đủ

Cho $T$ đưa các hàm thực vào các hàm thực, và giả sử ta chỉ biết hai cận của nó với các hàm thực. Với $f = u + iv$ ta có $\lVert Tf \rVert_{q_j} \le \lVert Tu \rVert_{q_j} + \lVert Tv \rVert_{q_j} \le 2 M_j \lVert f \rVert_{p_j}$, nên định lý đúng với thêm một thừa số $2$. Ta cần thêm một thừa số nào đó.

::: example ex:hip-real-complex (Một ma trận cỡ 2)
Cho $A = \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix}$, khi đó $Ax = (x_1 + x_2, x_1 - x_2)$.

*Từ $\ell^\infty$ đến $\ell^1$.* Với các số thực ta có $|x_1 + x_2| + |x_1 - x_2| = 2 \max(|x_1|, |x_2|)$, nên chuẩn là $2$ với vô hướng thực. Với vô hướng phức, vectơ $(1, i)$ cho $2 |1 + i| = 2 \sqrt2$. Đây là chuẩn, vì $|x_1 + x_2| + |x_1 - x_2| \le \sqrt2 \, (|x_1 + x_2|^2 + |x_1 - x_2|^2)^{1/2} = 2 \, (|x_1|^2 + |x_2|^2)^{1/2}$.

*Từ $\ell^2$ đến $\ell^2$* ta có $\lVert Ax \rVert_2 = \sqrt2 \, \lVert x \rVert_2$ trong cả hai trường hợp. *Từ $\ell^1$ đến $\ell^\infty$* chuẩn là $1$, môđun lớn nhất của một phần tử.

*Từ $\ell^4$ đến $\ell^{4/3}$.* Đây là trung điểm của hai trường hợp đầu. Với vô hướng phức, định lý cho cận $(2 \sqrt2)^{1/2} (\sqrt2)^{1/2} = 2$, và vectơ $(1, i)$ đạt được nó. Với vô hướng thực, định lý sẽ cho $2^{1/2} (\sqrt2)^{1/2} = 2^{3/4} = 1.6818$. Bây giờ cho $\varphi = \frac{1 + \sqrt5}{2}$ và $x = (\varphi, 1)$. Khi đó $Ax = (\varphi^2, \varphi^{-1})$. Vì $\varphi^4 + 1 = 3 \varphi^2$,
$$ \lVert x \rVert_4^4 = 3 \varphi^2 , \qquad \lVert Ax \rVert_{4/3}^{4/3} = \varphi^{8/3} + \varphi^{-4/3} = \varphi^{-4/3} (\varphi^4 + 1) = 3 \varphi^{2/3} , $$
và $\lVert Ax \rVert_{4/3} / \lVert x \rVert_4 = 3^{3/4} \varphi^{1/2} / (3^{1/4} \varphi^{1/2}) = \sqrt3 = 1.7321$. Số này lớn hơn $1.6818$, và nó là chuẩn thực (câu hỏi thứ ba ở dưới).
:::

@fig:hip-real-complex theo dõi hai chuẩn trên cả đoạn thẳng từ $\ell^\infty \to \ell^1$ đến $\ell^2 \to \ell^2$.

::: figure fig:hip-real-complex {fig=n13-hip-real-complex width=0.75}
Chuẩn của ma trận từ $\ell^p$ đến $\ell^{p'}$ với $0 \le \frac1p \le \frac12$, theo thang lôgarit. Với vô hướng phức, chuẩn là $2^{3/2 - 2/p}$, một đường thẳng. Với vô hướng thực, nó nằm trên dây cung của chính nó. Tại $\frac1p = \frac14$ ba giá trị là $2$, $\sqrt3$ và $2^{3/4}$.
:::

::: check chk:hip-riesz-thorin
1. Một toán tử tuyến tính đưa $L^1$ vào $L^2$ với chuẩn không quá $8$ và đưa $L^3$ vào $L^6$ với chuẩn không quá $1$. Cận nào suy ra với $\theta = \frac13$?
2. Chứng minh dùng tính tuyến tính của $T$ ở chỗ nào?
3. Chứng minh rằng ma trận của @ex:hip-real-complex có chuẩn $\sqrt3$ từ $\ell^4$ đến $\ell^{4/3}$ với vô hướng thực.
:::
