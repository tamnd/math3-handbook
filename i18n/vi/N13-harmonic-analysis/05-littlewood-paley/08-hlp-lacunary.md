---
title: "Các tổng riêng thưa"
source: content/N13-harmonic-analysis/05-littlewood-paley/08-hlp-lacunary.md
source_hash: "cbc05fe8"
translator: agent
reviewed_by: ""
---

Chương 3 đã cho thấy rằng các tổng riêng $S_N f$ của một chuỗi Fourier hội tụ tới $f$ trong $L^p(\mathbb{T})$ với $1 < p < \infty$. Sự hội tụ hầu khắp nơi là định lý của Carleson và Hunt (@rem:hht-carleson), không có chứng minh ở đây. Với các tổng riêng bậc $2^j$ hàm bình phương cho một chứng minh ngắn.

Trước hết ta cần hàm bình phương trên đường tròn. Cho $f \in L^1(\mathbb{T})$ có các hệ số Fourier $c_k$. Với $j \ge 0$ đặt
$$ \Delta_j f = \sum_{k \in \mathbb{Z}} \hat\psi(2^{-j} k) \, c_k \, e_k , \qquad V_j f = \sum_{k \in \mathbb{Z}} \hat\Phi(2^{-j} k) \, c_k \, e_k . $$ {#eq:hlp-circle-pieces}
Các tổng này hữu hạn, và $V_j f = c_0 + \sum_{0 \le i \le j} \Delta_i f$ theo @eq:hlp-telescope. Ta xem $f$ như một hàm trên $\mathbb{R}$ với chu kỳ $1$. Tích phân $\int_{\mathbb{R}} f(x - y) \, \psi_{2^{-j}}(y) \, dy$ hội tụ tuyệt đối, vì $\psi$ giảm nhanh, và theo định lý Fubini các hệ số Fourier của nó là $\hat\psi(2^{-j} k) c_k$. Vậy $\Delta_j f = f * \psi_{2^{-j}}$ và $V_j f = f * \Phi_{2^{-j}}$ với các tích chập trên $\mathbb{R}$.

::: lemma lem:hlp-circle (Hàm bình phương trên đường tròn) {lean="none: new; Mathlib has no Littlewood-Paley decomposition"}
Cho $1 < p < \infty$. Có một hằng số tuyệt đối $C$ với
$$ \Big\lVert \Big( \sum_{j \ge 0} |\Delta_j f|^2 \Big)^{1/2} \Big\rVert_p \le C \max(p, p') \lVert f \rVert_p \qquad (f \in L^p(\mathbb{T})) . $$ {#eq:hlp-circle}
Nếu $c_0 = 0$, thì ta cũng có $\lVert f \rVert_p \le C \max(p, p') \, \big\lVert \big( \sum_{j \ge 0} |\Delta_j f|^2 \big)^{1/2} \big\rVert_p$.
:::

Một hàm có chu kỳ $1$ không thuộc $L^p(\mathbb{R})$. Ta cắt nó ở xa và dùng định lý trên đường thẳng. Phép cắt chỉ thay đổi các mảnh ở gần hai điểm cắt.

::: proof
Cho $R \ge 2$ là một số nguyên chẵn, đặt $F = f 1_{(-R, R)}$ trên $\mathbb{R}$, và cố định $J$. Với $|x| \le \frac R2$ và $0 \le j \le J$
$$ |\Delta_j f(x) - \Delta_j F(x)| \le \int_{|y| \ge R} |f(y)| \, |\psi_{2^{-j}}(x - y)| \, dy \le C_J \int_{|y| \ge R} \frac{|f(y)|}{y^2} \, dy \le \frac{C'_J}{R} \lVert f \rVert_1 , $$
vì $|x - y| \ge \frac12 |y|$ ở đó. Khoảng $(-\frac R2, \frac R2)$ có $R$ chu kỳ, và $(-R, R)$ có $2R$ chu kỳ. Vậy phần 1 của @thm:hlp-littlewood-paley cho
$$ R^{1/p} \Big\lVert \Big( \sum_{j \le J} |\Delta_j f|^2 \Big)^{1/2} \Big\rVert_{L^p(\mathbb{T})} \le C \max(p, p') \, (2R)^{1/p} \lVert f \rVert_{L^p(\mathbb{T})} + R^{1/p} \, \frac{(J + 1) \, C'_J}{R} \lVert f \rVert_1 . $$
Chia cho $R^{1/p}$, rồi cho $R \to \infty$ và sau đó $J \to \infty$. Đây là @eq:hlp-circle.

Cho $c_0 = 0$, và cho $h$ là một hàm bị chặn trên $\mathbb{T}$ với $\lVert h \rVert_{p'} \le 1$. Đặt $\tilde\Delta_j = \Delta_{j-1} + \Delta_j + \Delta_{j+1}$ với $\Delta_{-1} = 0$. Khi đó $\Delta_j f = \tilde\Delta_j \Delta_j f$ như trên đường thẳng. Theo công thức Parseval và @eq:hlp-circle với $p'$
$$ \Big| \int_{\mathbb{T}} (V_J f) \, \overline h \, dx \Big| = \Big| \sum_{j=0}^J \int_{\mathbb{T}} \Delta_j f \, \overline{\tilde\Delta_j h} \, dx \Big| \le 3 C \max(p, p') \, \Big\lVert \Big( \sum_{j \ge 0} |\Delta_j f|^2 \Big)^{1/2} \Big\rVert_p . $$
Theo @lem:hip-converse chuẩn của $V_J f$ có cùng cận. Vì $V_J f \to f$ trong $L^p$, theo lập luận của phần 2 của @prop:hlp-decomposition, ta được khẳng định.
:::

::: theorem thm:hlp-lacunary (Các tổng riêng bậc $2^j$) {lean="none: new; Mathlib has convergence of Fourier series in L2 but not almost everywhere"}
Cho $1 < p < \infty$ và $f \in L^p(\mathbb{T})$. Khi đó $S_{2^j} f \to f$ hầu khắp nơi khi $j \to \infty$, và
$$ \Big\lVert \sup_{j \ge 0} |S_{2^j} f| \Big\rVert_p \le C_p \lVert f \rVert_p . $$ {#eq:hlp-lacunary}
:::

Ta so sánh $S_{2^j}$ với tổng trơn $V_j$, là tổng mà hàm cực đại kiểm soát. Hiệu $V_j f - S_{2^j} f$ có các tần số trong một quãng tám. Vậy các hiệu với mọi $j$ có tổng các bình phương hữu hạn. Trong @fig:hlp-lacunary các tổng riêng hội tụ tại mọi điểm trừ một điểm.

::: proof
*Một danh sách các tổng riêng.* Với $N_j \ge 1$ và $f_j \in L^p(\mathbb{T})$
$$ \Big\lVert \Big( \sum_j |S_{N_j} f_j|^2 \Big)^{1/2} \Big\rVert_p \le C_p \Big\lVert \Big( \sum_j |f_j|^2 \Big)^{1/2} \Big\rVert_p . $$ {#eq:hlp-circle-list}
Theo @eq:hht-modulation-circle $|S_N f|$ không quá $\frac12 |(e_N f)^\sim| + \frac12 |(e_{-N} f)^\sim| + \frac12 |c_N(f)| + \frac12 |c_{-N}(f)|$. Với hai số hạng đầu ta dùng @prop:hlp-marcinkiewicz-zygmund cho ánh xạ lấy hàm liên hợp, là ánh xạ bị chặn trên $L^p(\mathbb{T})$ theo @prop:hht-conjugate. Với hai số hạng còn lại, bất đẳng thức Minkowski trong $\ell^2$ cho
$$ \Big( \sum_j |c_{\pm N_j}(f_j)|^2 \Big)^{1/2} \le \int_{\mathbb{T}} \Big( \sum_j |f_j|^2 \Big)^{1/2} dx \le \Big\lVert \Big( \sum_j |f_j|^2 \Big)^{1/2} \Big\rVert_p . $$

*Các hiệu.* Ký hiệu của $V_j$ bằng $1$ với $|k| \le 2^j$. Với $2^j < |k| < 2^{j+1}$ ta có $\hat\Phi(2^{-j} k) = \hat\psi(2^{-j} k)$, vì $\hat\Phi(2^{1-j} k) = 0$ ở đó. Vậy
$$ V_j f - S_{2^j} f = \Delta_j f - S_{2^j} \Delta_j f \qquad (j \ge 0) . $$ {#eq:hlp-difference}
Đặt $G = \big( \sum_{j \ge 0} |V_j f - S_{2^j} f|^2 \big)^{1/2}$. Theo @eq:hlp-circle-list với $f_j = \Delta_j f$, và theo @lem:hlp-circle, $\lVert G \rVert_p \le C_p \lVert f \rVert_p$.

*Các tổng trơn.* Theo @thm:hmx-majorant $|V_j f| \le C Mf$, ở đó $Mf$ là hàm cực đại trên $\mathbb{R}$ của hàm có chu kỳ $1$. Với $0 < x < 1$ một khoảng có tâm $x$ và bán kính $r \le 1$ nằm trong $(-1, 2)$. Với $r > 1$ nó gặp nhiều nhất $2r + 2 \le 4r$ chu kỳ, nên trung bình của $|f|$ trên nó không quá $2 \lVert f \rVert_1$. Vậy $Mf \le M(f 1_{(-1, 2)}) + 2 \lVert f \rVert_1$ trên $(0, 1)$, và định lý cực đại cho $\lVert Mf \rVert_{L^p(0,1)} \le C_p \lVert f \rVert_p$. Do đó
$$ \sup_{j \ge 0} |S_{2^j} f| \le \sup_{j \ge 0} |V_j f| + G \le C Mf + G , $$
và điều này chứng minh @eq:hlp-lacunary. Với các đa thức lượng giác $S_{2^j} h = h$ khi $j$ lớn. Chúng trù mật, nên @prop:hht-maximal-principle cho sự hội tụ hầu khắp nơi.
:::

::: figure fig:hlp-lacunary {fig=n13-hlp-lacunary width=0.95}
Hàm $f(x) = -\log |2 \sin \pi x| = \sum_{k \ge 1} \frac{\cos 2\pi k x}{k}$, nét đứt, và các tổng riêng $S_4 f$, $S_{16} f$ và $S_{64} f$ của nó. Tại điểm kỳ dị $0$ chúng có các giá trị $2.0833$, $3.3807$ và $4.7439$, và tăng không bị chặn. Tại mọi điểm khác chúng hội tụ tới $f$.
:::

## Chuỗi thưa

::: definition def:hlp-lacunary-sequence (Dãy thưa) {lean="none: Mathlib has no name for these sequences"}
Một dãy $k_1 < k_2 < \cdots$ các số nguyên dương là một **dãy thưa** nếu có $q > 1$ sao cho $k_{j+1} \ge q \, k_j$ với mọi $j$.
:::

Dãy các lũy thừa của $2$ và dãy các số Fibonacci là dãy thưa, còn dãy các số chính phương thì không. Các tổng có tần số thưa có các chuẩn so sánh được với nhau trong mọi $L^p$, giống như các tổng của những hàm Rademacher.

::: proposition prop:hlp-lacunary-series (Chuỗi thưa) {lean="none: new; Mathlib has no Littlewood-Paley decomposition"}
Cho $q > 1$ và $0 < p < \infty$. Có $c, C > 0$ chỉ phụ thuộc vào $p$ và $q$ sao cho với mọi tổng hữu hạn $f = \sum_j a_j e_{k_j}$, trong đó các $k_j$ là số nguyên dương và $k_{j+1} \ge q \, k_j$ với mọi $j$,
$$ c \Big( \sum_j |a_j|^2 \Big)^{1/2} \le \lVert f \rVert_{L^p(\mathbb{T})} \le C \Big( \sum_j |a_j|^2 \Big)^{1/2} . $$ {#eq:hlp-lacunary-series}
:::

::: proof
Đặt $\sigma^2 = \sum |a_j|^2 = \lVert f \rVert_2^2$. Lấy $m$ với $q^m \ge 4$. Chia $f$ thành $m$ tổng, ở đó tổng thứ $i$ lấy các $j$ với $j \equiv i$ modulo $m$. Gọi $f^{(i)}$ là một trong các tổng đó. Các tần số của nó tăng ít nhất theo thừa số $4$, nên $\Delta_l f^{(i)}$ có nhiều nhất một số hạng $\hat\psi(2^{-l} k_j) \, a_j e_{k_j}$, và môđun của nó là hằng. Theo @eq:hlp-sum-of-squares
$$ \sum_{l \ge 0} |\Delta_l f^{(i)}(x)|^2 = \sum_{j \equiv i} |a_j|^2 \sum_{l \ge 0} \hat\psi(2^{-l} k_j)^2 \le \sigma^2 \qquad \text{với mỗi } x . $$

*Trường hợp $p \ge 2$.* Theo @lem:hlp-circle $\lVert f^{(i)} \rVert_p \le C p \, \sigma$, nên $\lVert f \rVert_p \le m C p \, \sigma$. Ta cũng có $\lVert f \rVert_p \ge \lVert f \rVert_2 = \sigma$.

*Trường hợp $p < 2$.* Ở đây $\lVert f \rVert_p \le \lVert f \rVert_2 = \sigma$. Như trong chứng minh của @thm:hlp-khinchin, $\sigma^2 \le \lVert f \rVert_p^{p/2} \, \lVert f \rVert_{4-p}^{(4-p)/2}$, và chuẩn cuối cùng không quá $C \sigma$ theo trường hợp thứ nhất. Vậy $\lVert f \rVert_p \ge c \, \sigma$.
:::

Nếu $\sum |a_j|^2 < \infty$, thì các tổng riêng là một dãy Cauchy trong mỗi $L^p(\mathbb{T})$ với $p < \infty$, và @eq:hlp-lacunary-series đúng cho chuỗi. Với $p = \infty$ điều này sai: một chuỗi thưa có tổng bị chặn thì có $\sum |a_j| < \infty$ (@exr:hlp-riesz-products).

::: check chk:hlp-lacunary
1. Chứng minh của @thm:hlp-lacunary dùng ở đâu việc các bậc là lũy thừa của $2$? Nó có dùng được cho $S_{3^j}$ không?
2. Chứng minh rằng dãy các số chính phương không phải là dãy thưa.
3. Vì sao $p = 1$ bị loại trong @thm:hlp-lacunary?
:::
