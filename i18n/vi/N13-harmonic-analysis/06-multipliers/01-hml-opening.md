---
title: "Những ký hiệu nào?"
source: content/N13-harmonic-analysis/06-multipliers/01-hml-opening.md
source_hash: "f30089ba"
translator: agent
reviewed_by: ""
---

Cho $m$ là một hàm đo được và bị chặn trên $\mathbb{R}^n$, và $f \in L^2(\mathbb{R}^n)$. Hàm $T_m f \in L^2(\mathbb{R}^n)$ được cho bởi $\widehat{T_m f} = m \hat f$ (@def:fpde-multiplier). Trên $L^2$ chuẩn của $T_m$ là $\lVert m \rVert_\infty$ (@exr:fpde-multiplier-norm). Ta hỏi có một cận $\lVert T_m f \rVert_p \le C \lVert f \rVert_p$ cho các hàm $f \in L^2 \cap L^p$ hay không.

Với ký hiệu $-i \operatorname{sgn} \xi$ của biến đổi Hilbert, một cận như vậy đúng với $1 < p < \infty$ (@thm:hht-riesz). Ký hiệu $e^{i\xi^2}$ xử sự khác, và một họ hàm cho thấy điều đó.

::: example ex:hml-chirp (Một hàm chirp và một hàm Gauss)
Cho $m(\xi) = e^{i\xi^2}$ trên $\mathbb{R}$, và $f(x) = e^{-\pi a x^2}$ với $a > 0$. Khi đó $\hat f(\xi) = a^{-1/2} e^{-\pi \xi^2 / a}$ theo @thm:ftr-gaussian. Với $c = a / \pi$ ta được
$$ m(\xi) \hat f(\xi) = a^{-1/2} e^{-\pi z \xi^2} , \qquad z = \frac1a - \frac i\pi = \frac{1 - ic}{a} . $$
Công thức cho biến đổi của một hàm Gauss cũng đúng với $z$ phức có phần thực dương, vì cả hai vế giải tích theo $z$. Do đó
$$ T_m f(x) = (1 - ic)^{-1/2} e^{-\pi a x^2 / (1 - ic)} , \qquad |T_m f(x)| = (1 + c^2)^{-1/4} \, e^{-\pi a x^2 / (1 + c^2)} . $$ {#eq:hml-chirp-image}
Vậy ảnh thấp hơn theo thừa số $(1 + c^2)^{-1/4}$ và rộng hơn theo thừa số $(1 + c^2)^{1/2}$. Vì $\int e^{-p \pi b x^2} dx = (pb)^{-1/2}$, các chuẩn có tỉ số
$$ \frac{\lVert T_m f \rVert_p}{\lVert f \rVert_p} = (1 + c^2)^{\frac12 \left( \frac1p - \frac12 \right)} \qquad (1 \le p \le \infty) . $$ {#eq:hml-chirp}
Số $c$ tăng khi $f$ hẹp lại. Với $p < 2$ số mũ dương, nên tỉ số không bị chặn. Với $p = 4$ các tỉ số là $0.917$, $0.750$ và $0.562$ khi $c = 1$, $3$ và $10$ (@fig:hml-chirp).
:::

::: figure fig:hml-chirp {fig=n13-hml-chirp width=0.95}
Hàm Gauss $f = e^{-\pi a x^2}$ và môđun của ảnh của nó qua $e^{i\xi^2}$ (nét đứt), với $c = a / \pi = 1$, $3$ và $10$. Các chuẩn trong $L^2$ bằng nhau. Chuẩn của ảnh trong $L^4$ bằng $0.917$, $0.750$ và $0.562$ lần chuẩn của $f$.
:::

Với $p > 2$ tỉ số nhỏ, nhưng điều này không giúp được gì. Ký hiệu $\overline m$ đưa ảnh $g = T_m f$ trở lại $f$, và ở đó tỉ số lớn. Điều này cho mệnh đề sau.

::: proposition prop:hml-chirp (Các hàm chirp không phải là nhân tử) {lean="none: new; Mathlib has no multipliers on Lp"}
Cho $1 \le p \le \infty$ với $p \ne 2$, và cho $q \ne 0$ là một dạng toàn phương thực trên $\mathbb{R}^n$. Với ký hiệu $m = e^{iq(\xi)}$ không có hằng số $C$ nào sao cho $\lVert T_m f \rVert_p \le C \lVert f \rVert_p$ với mọi $f \in \mathcal{S}(\mathbb{R}^n)$.
:::

Lời giải của @exr:hml-chirp cho chứng minh. Nghiệm của phương trình Schrödinger tại một thời điểm cố định $t \ne 0$ có một ký hiệu như vậy (@thm:fpde-schrodinger). Vậy dữ kiện trong $L^p$ không cho một nghiệm trong $L^p$ cùng với một cận, trừ khi $p = 2$.

Có gì không ổn với $e^{i\xi^2}$? Hàm này có môđun $1$ và trơn, nhưng đạo hàm của nó tăng. Trên quãng tám $2^j \le \xi < 2^{j+1}$ nó quay quanh đường tròn khoảng $4^j / 2$ vòng. Hàm dấu chỉ có một bước nhảy. Các định lý của chương này làm cho sự khác nhau đó thành chính xác. Hàm chỉ thị của một hình tròn trong mặt phẳng có nhiều nhất hai bước nhảy trên mỗi đường thẳng, nên không định lý nào về đường thẳng loại trừ được nó. Mục 12.7 chứng minh rằng nó không phải là một nhân tử với $p \ne 2$.

::: check chk:hml-opening
1. Với những $p$ nào ta có $\lVert T_m f \rVert_p \le \lVert f \rVert_p$ với mọi hàm Gauss $f$ trong @ex:hml-chirp?
2. Toán tử nào có ký hiệu $e^{2\pi i a \xi}$? Tính chuẩn của nó trên $L^p$.
3. Hai ký hiệu $e^{i\xi^2}$ và $e^{i\xi^2 + i\xi}$ có cùng môđun. Hai toán tử liên hệ với nhau như thế nào?
:::
