---
title: "Định lý Marcinkiewicz"
source: content/N13-harmonic-analysis/02-interpolation-of-operators/05-hip-marcinkiewicz.md
source_hash: "3b9c3fa0"
translator: agent
reviewed_by: ""
---

Hàm cực đại $M$ thỏa mãn $\lVert Mf \rVert_\infty \le \lVert f \rVert_\infty$ và có một cận yếu trên $L^1$. Nó không tuyến tính, và trên $L^1$ nó không có cận mạnh, nên @thm:hip-riesz-thorin không nói gì về nó. Nhưng nó có một tính chất yếu hơn.

::: definition def:hip-sublinear (Toán tử dưới tuyến tính) {lean="none: Mathlib states this property inside single theorems and has no name for it"}
Cho $T$ là một ánh xạ từ một không gian tuyến tính $D$ các hàm đo được trên $X$ vào các hàm đo được trên $Y$. Toán tử $T$ là **dưới tuyến tính** nếu $|T(f + g)| \le |Tf| + |Tg|$ và $|T(cf)| = |c| \, |Tf|$ hầu khắp nơi, với mọi $f, g \in D$ và mọi vô hướng $c$.
:::

Mỗi toán tử tuyến tính đều dưới tuyến tính. Cận trên đúng $\sup_j |T_j f|$ của một số đếm được các toán tử tuyến tính cũng vậy, nếu nó hữu hạn hầu khắp nơi.

::: theorem thm:hip-marcinkiewicz (Định lý nội suy Marcinkiewicz) {lean="none: new; the Carleson project has a version, but Mathlib does not"}
Cho $\mu$ và $\nu$ là $\sigma$-hữu hạn, cho $1 \le p_0 \le q_0 \le \infty$ và $1 \le p_1 \le q_1 \le \infty$, và cho $q_0 \ne q_1$. Cho $T$ là một toán tử dưới tuyến tính trên $L^{p_0}(\mu) + L^{p_1}(\mu)$, có kiểu yếu $(p_0, q_0)$ với hằng số $M_0$ và có kiểu yếu $(p_1, q_1)$ với hằng số $M_1$. Với $0 < \theta < 1$ cho $p$ và $q$ như trong @eq:hip-theta. Khi đó
$$ \lVert Tf \rVert_q \le C \, M_0^{1 - \theta} M_1^{\theta} \, \lVert f \rVert_p \quad (f \in L^p(\mu)) , \qquad C = 2 \bigg( \frac{q \, r_0}{|q - q_0|} + \frac{q \, r_1}{|q - q_1|} \bigg)^{1/q} , $$ {#eq:hip-marcinkiewicz}
ở đó $r_j = \frac{q_j}{p_j}$, và hạng tử ứng với một số mũ $q_j = \infty$ được bỏ đi.
:::

Như trong phần mở đầu, ta cắt $f$ ở một độ cao $A$ (@fig:hip-marcinkiewicz) và dùng cho mỗi phần một cận yếu. Điểm mới là $A$ phụ thuộc vào độ cao $\alpha$ mà ở đó ta đo $Tf$.

::: figure fig:hip-marcinkiewicz {fig=n13-hip-marcinkiewicz width=0.95}
Hàm $f(x) = x^{-1/2}$ trên $(0, 6)$, được cắt ở độ cao $A = 1$. Phần giá trị lớn $g$ không bị chặn, nhưng nó triệt tiêu ngoài $(0, 1)$ và có tích phân $2$. Phần giá trị nhỏ $h$ không quá $A$.
:::

::: proof
*Chuẩn hóa.* Ta có thể giả sử $M_0, M_1 > 0$: mỗi hằng số lớn hơn cũng dùng được, và cuối cùng ta có thể cho nó tiến tới $M_j$. Thay $T$ bằng $sT$ và $\nu$ bằng $c \nu$ với $s, c > 0$. Điều này đổi hằng số yếu $M_j$ thành $s c^{1/q_j} M_j$, và nhân chuẩn của $T$ từ $L^p$ đến $L^q$ với thừa số $s c^{1/q}$. Vì $q_0 \ne q_1$, ta có thể chọn $c$ rồi chọn $s$ sao cho $s c^{1/q_j} M_j = 1$ với $j = 0, 1$. Khi đó $s c^{1/q} = M_0^{\theta - 1} M_1^{-\theta}$. Vậy chỉ cần chứng minh định lý với $M_0 = M_1 = 1$, và cũng với $\lVert f \rVert_p = 1$.

Vì $q$ nằm ngặt giữa $q_0$ và $q_1$, nó hữu hạn, và $p \le q$ cũng hữu hạn. Dùng hàm phân phối $d_{Tf}(\alpha) = \nu\{ |Tf| > \alpha \}$ của @def:hmx-distribution và áp dụng công thức bánh nhiều tầng cho $|Tf|^q$, ta được
$$ \lVert Tf \rVert_q^q = q \int_0^\infty \alpha^{q-1} d_{Tf}(\alpha) \, d\alpha = 2^q \, q \int_0^\infty \alpha^{q-1} d_{Tf}(2\alpha) \, d\alpha . $$ {#eq:hip-layer}

*Trường hợp $p_0 = p_1$.* Ở đây $p = p_0$, và $d_{Tf}(\alpha) \le \min(\alpha^{-q_0}, \alpha^{-q_1})$. Nếu một $q_j = \infty$, thì $|Tf| \le 1$, và $d_{Tf}(\alpha) = 0$ với $\alpha \ge 1$. Dạng thứ nhất trong @eq:hip-layer, cắt tại $\alpha = 1$, cho $\lVert Tf \rVert_q^q \le \frac{q}{|q - q_0|} + \frac{q}{|q - q_1|}$, trong đó hạng tử ứng với một $q_j$ vô hạn được bỏ đi. Số này không quá $C^q$, vì $r_j \ge 1$.

*Phép cắt.* Bây giờ cho $p_0 < p_1$; nếu không, ta đổi chỗ hai đầu mút. Với $\alpha > 0$ đặt $A = \alpha^\sigma$ với một số thực $\sigma \ne 0$ mà ta sẽ chọn ở dưới. Cho $g = f$ ở nơi $|f| > A$ và $g = 0$ ở nơi khác, và cho $h = f - g$. Đặt
$$ G_0(\alpha) = \int_{\{|f| > A\}} |f|^{p_0} \, d\mu \le A^{p_0 - p} , \qquad G_1(\alpha) = \int_{\{|f| \le A\}} |f|^{p_1} \, d\mu \le A^{p_1 - p} \quad (p_1 < \infty) . $$
Hai cận này đúng vì $|f|^{p_j} \le A^{p_j - p} |f|^p$ trên tập của $G_j$, và $\lVert f \rVert_p = 1$. Vậy $g \in L^{p_0}$ và $h \in L^{p_1}$. Từ $|Tf| \le |Tg| + |Th|$ ta có
$$ d_{Tf}(2\alpha) \le d_{Tg}(\alpha) + d_{Th}(\alpha) . $$ {#eq:hip-split}

*Trường hợp $q_0, q_1 < \infty$.* Khi đó $p_1 < \infty$. Các cận yếu cho $d_{Tg}(\alpha) \le \alpha^{-q_0} G_0(\alpha)^{r_0}$ và $d_{Th}(\alpha) \le \alpha^{-q_1} G_1(\alpha)^{r_1}$. Vậy @eq:hip-split cho $d_{Tf}(2\alpha) \le \alpha^{-q_0} G_0(\alpha)^{r_0} + \alpha^{-q_1} G_1(\alpha)^{r_1}$. Các hàm $G_j$ đơn điệu theo $\alpha$, nên chúng đo được. Ta cần lũy thừa bậc nhất của $G_j$. Vì $r_j \ge 1$ và $G_j \le A^{p_j - p}$, ta có $G_j^{r_j} \le A^{(p_j - p)(r_j - 1)} G_j$. Do đó, theo định lý Tonelli,
$$ \int_0^\infty \alpha^{q-1-q_0} G_0(\alpha)^{r_0} \, d\alpha \le \int_X |f|^{p_0} \int_{\{ \alpha : \, \alpha^\sigma < |f| \}} \alpha^{e_0 - 1} \, d\alpha \, d\mu , \qquad e_0 = q - q_0 + \sigma (p_0 - p)(r_0 - 1) . $$
Ta muốn kết quả là một bội của $\int |f|^p \, d\mu = 1$. Tích phân bên trong lấy trên $(0, |f|^{1/\sigma})$ nếu $\sigma > 0$, và trên $(|f|^{1/\sigma}, \infty)$ nếu $\sigma < 0$. Nó bằng $\frac{1}{|e_0|} |f|^{e_0/\sigma}$ nếu $e_0$ và $\sigma$ cùng dấu. Vậy ta cần $e_0 = \sigma (p - p_0)$, và điều này nghĩa là $q - q_0 = \sigma r_0 (p - p_0)$. Khi đó $e_0 = \frac{q - q_0}{r_0}$ có dấu của $\sigma$, và tích phân là $\frac{r_0}{|q - q_0|}$. Tương tự, tích phân với $G_1$ không quá
$$ \int_X |f|^{p_1} \int_{\{ \alpha : \, \alpha^\sigma \ge |f| \}} \alpha^{e_1 - 1} \, d\alpha \, d\mu = \frac{r_1}{|q - q_1|} , \qquad \text{nếu} \quad q - q_1 = \sigma \, r_1 \, (p - p_1) . $$
Cả hai điều kiện về $\sigma$ đều nói rằng
$$ \sigma = \frac{q}{p} \cdot \frac{\frac{1}{q_j} - \frac1q}{\frac{1}{p_j} - \frac1p} \qquad (j = 0, 1) . $$ {#eq:hip-sigma}
Hai thương này bằng nhau, vì ba điểm $(\frac1p, \frac1q)$ và $(\frac{1}{p_j}, \frac{1}{q_j})$ nằm trên một đường thẳng. Vậy một $\sigma$ thỏa mãn cả hai, và $\sigma \ne 0$ vì $q_0 \ne q_1$. Theo @eq:hip-layer và cận của $d_{Tf}(2\alpha)$, ta có $\lVert Tf \rVert_q^q \le 2^q q \big( \frac{r_0}{|q - q_0|} + \frac{r_1}{|q - q_1|} \big) = C^q$.

*Trường hợp $q_1 = \infty$.* Ta lấy $\sigma$ từ @eq:hip-sigma một lần nữa. Với $j = 1$ nó nói rằng $\sigma = \frac{p_1}{p_1 - p}$, và $\sigma = 1$ nếu $p_1 = \infty$. Vậy $\lVert h \rVert_{p_1} \le A^{(p_1 - p)/p_1} = \alpha$ nếu $p_1 < \infty$, và $|h| \le A = \alpha$ nếu $p_1 = \infty$. Do đó $|Th| \le \alpha$ hầu khắp nơi, và $d_{Th}(\alpha) = 0$. Hạng tử với $G_0$ như trước, vì $q_0 < \infty$.

*Trường hợp $q_0 = \infty$.* Bây giờ @eq:hip-sigma với $j = 0$ nói rằng $\sigma = -\frac{p_0}{p - p_0}$, nên $\lVert g \rVert_{p_0} \le A^{(p_0 - p)/p_0} = \alpha$ và $d_{Tg}(\alpha) = 0$. Hạng tử với $G_1$ như trước, vì $q_1 < \infty$ và do đó $p_1 < \infty$.
:::

Đây là **định lý nội suy Marcinkiewicz**. Nó cho phép các cận yếu, các toán tử dưới tuyến tính và các vô hướng thực. Cái giá phải trả là hằng số $C$ và điều kiện $p_j \le q_j$.

## Độ lớn của hằng số

Ở gần một đầu mút, $C$ tăng như $|q - q_j|^{-1/q}$. Nó phải tiến tới $\infty$ nếu không có cận mạnh tại đầu mút đó. Với các đầu mút $(1, 1)$ và $(2, 2)$ hằng số là
$$ C(p) = 2 \Big( \frac{p}{p - 1} + \frac{p}{2 - p} \Big)^{1/p} \qquad (1 < p < 2) . $$
@fig:hip-constant cho thấy hằng số này. Nó bằng $19.469$ tại $p = 1.1$ và $7.6673$ tại $p = \frac43$. Biến đổi Fourier có các đầu mút $(1, \infty)$ và $(2, 2)$. Tại $p = \frac43$ định lý cho nó hằng số $2 \cdot 2^{1/4} = 2.3784$, còn trên đường thẳng hằng số thật là $0.9367$.

::: figure fig:hip-constant {fig=n13-hip-constant width=0.7}
Hằng số $C(p)$ với các đầu mút $(1, 1)$ và $(2, 2)$. Giá trị nhỏ nhất $6.5275$ đạt tại $p = 1.567$.
:::

::: example ex:hip-maximal (Hàm cực đại)
Toán tử $M$ dưới tuyến tính. Nó có kiểu yếu $(1, 1)$ với hằng số $3^n$ (@thm:ldiff-maximal-inequality) và có kiểu $(\infty, \infty)$ với hằng số $1$. Ở đây $r_0 = 1$, hạng tử thứ hai được bỏ đi, và $1 - \theta = \frac1p$. Vậy $\lVert Mf \rVert_p \le 2 (3^n p')^{1/p} \lVert f \rVert_p$ với $1 < p < \infty$, chính là cận của @prop:ldiff-maximal-lp.

Độ tăng khi $p \to 1$ có cấp đúng. Trên đường thẳng cho $f = 1_{[-1, 1]}$. Với $|x| > 1$ khoảng tốt nhất quanh $x$ kéo tới đầu xa của $[-1, 1]$, nên $Mf(x) = \frac{1}{1 + |x|}$. Do đó $\lVert Mf \rVert_p^p \ge 2 \int_1^\infty (1 + x)^{-p} \, dx = \frac{2^{2-p}}{p - 1}$, trong khi $\lVert f \rVert_p^p = 2$. Xem @exr:hip-maximal.
:::

## Các giả thiết

::: example ex:hip-limits (Điều gì sai khi thiếu các giả thiết)
*Các số mũ bằng nhau $q_0 = q_1$.* Trên $(0, 1)$ cho $Tf(y) = y^{-1/q} \int_0^1 f \, dx$ với $1 \le q < \infty$. Vì $\lVert y^{-1/q} \rVert_{q,\infty} = 1$ và $|\int f| \le \lVert f \rVert_p$, toán tử $T$ có kiểu yếu $(p, q)$ với mọi $p \ge 1$. Nhưng $y^{-1/q}$ không thuộc $L^q$, nên không có $p$ nào để $T$ có kiểu $(p, q)$.

*Các số mũ với $q_j < p_j$.* Trên $(0, \infty)$ cho $Tf(x) = x^{-1/s} f(x)$ với $1 < s < \infty$. Với $s' \le p < \infty$ đặt $\frac1r = \frac1p + \frac1s$. Khi đó $T$ có kiểu yếu $(p, r)$ với mỗi $p$ như vậy, nhưng không có kiểu $(p, r)$ trong trường hợp nào cả. Câu hỏi thứ ba ở dưới yêu cầu chứng minh điều này.
:::

::: check chk:hip-marcinkiewicz
1. Một toán tử dưới tuyến tính có kiểu yếu $(1, 1)$ và có kiểu yếu $(3, 3)$. Với những $p$ nào nó có kiểu $(p, p)$?
2. Một toán tử dưới tuyến tính có kiểu yếu $(1, 2)$ và có kiểu $(2, \infty)$, cả hai với hằng số $1$. Tìm $p$, $q$ và $C$ tại $\theta = \frac12$.
3. Chứng minh khẳng định cuối của @ex:hip-limits. Với kiểu yếu, cắt tại $x^{-1/s} > t$, và dùng $f(x) = x^{-1/p} (\log x)^{-1/r}$ trên $(e, \infty)$.
:::
