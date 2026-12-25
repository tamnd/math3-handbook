---
title: "Không gian Schwartz"
source: content/N8-fourier-analysis/05-fourier-transform/05-ftr-schwartz.md
source_hash: "21c96387"
translator: agent
reviewed_by: ""
---

Theo @eq:ftr-decay, đạo hàm của $f$ cho sự giảm của $\hat f$, và sự giảm của $f$ cho đạo hàm của $\hat f$. Một lớp các hàm có cả hai tính chất đến mọi cấp hẳn phải được phép biến đổi giữ nguyên. Đó là không gian Schwartz. Ta dùng ký hiệu đa chỉ số của Mục 5.3.

::: definition def:ftr-schwartz (Không gian Schwartz)
Ta gọi **không gian Schwartz** $\mathcal{S}(\mathbb{R}^n)$ là tập các hàm $f : \mathbb{R}^n \to \mathbb{C}$ có đạo hàm mọi cấp sao cho
$$ \lVert f \rVert_{\alpha, \beta} = \sup_{x \in \mathbb{R}^n} \big| x^\alpha \, \partial^\beta f(x) \big| < \infty $$ {#eq:ftr-seminorm}
với mọi đa chỉ số $\alpha$ và $\beta$. Các phần tử của nó là **các hàm giảm nhanh**. Một dãy $f_k$ hội tụ tới $f$ trong $\mathcal{S}(\mathbb{R}^n)$ khi $\lVert f_k - f \rVert_{\alpha, \beta} \to 0$ với mọi $\alpha$ và $\beta$.
:::

::: lean def:ftr-schwartz
:::

Các đại lượng $\lVert \cdot \rVert_{\alpha, \beta}$ là các nửa chuẩn Schwartz. Mỗi đại lượng là một nửa chuẩn, và cùng nhau chúng tách các hàm. N7 Chương 12 nghiên cứu tổng quát các không gian có một họ nửa chuẩn như vậy (@def:lcvx-locally-convex). Ở đây ta chỉ cần sự hội tụ của dãy mà chúng xác định. Một ánh xạ tuyến tính $T$ từ $\mathcal{S}(\mathbb{R}^n)$ vào chính nó là liên tục khi mỗi $\lVert Tf \rVert_{\alpha, \beta}$ không vượt quá một hằng số nhân với một tổng hữu hạn các nửa chuẩn của $f$. Khi đó $f_k \to f$ kéo theo $T f_k \to T f$.

Điều kiện này nói rằng $\partial^\beta f(x)$ giảm nhanh hơn mọi lũy thừa của $|x|$. Vì $(1 + |x|^2)^N$ là một tổng hữu hạn các đơn thức $x^{2\alpha}$, và $|x^\alpha| \le (1 + |x|^2)^{|\alpha|}$, nó tương đương với
$$ \sup_{x} \, (1 + |x|^2)^N |\partial^\beta f(x)| < \infty \quad \text{với mọi } N \text{ và } \beta . $$ {#eq:ftr-schwartz-weight}
Với $N = n$, điều này cho $|\partial^\beta f(x)| \le C (1 + |x|^2)^{-n}$, một hàm khả tích theo tọa độ cực (@thm:cvar-polar). Vậy mọi $\partial^\beta f$ nằm trong $L^1(\mathbb{R}^n)$, và mọi $x^\alpha \partial^\beta f$ cũng vậy.

::: example ex:ftr-schwartz-members (Các hàm thuộc và không thuộc không gian)
1. Hàm Gauss $e^{-\pi |x|^2}$ nằm trong $\mathcal{S}(\mathbb{R}^n)$. Mỗi đạo hàm là một đa thức nhân với $e^{-\pi |x|^2}$, và $|x|^N e^{-\pi |x|^2}$ bị chặn với mỗi $N$.
2. Mọi hàm có đạo hàm mọi cấp và giá compact đều nằm trong $\mathcal{S}(\mathbb{R}^n)$, vì mỗi $x^\alpha \partial^\beta f$ liên tục và có giá compact. Ta viết $C_c^\infty(\mathbb{R}^n)$ cho không gian này. Một ví dụ là hàm làm trơn $e^{-1/(1 - |x|^2)}$ của @def:lsp-mollifier, đặt bằng $0$ khi $|x| \ge 1$.
3. Hàm $\frac{1}{1 + x^2}$ trơn, nhưng $\frac{x^3}{1 + x^2}$ không bị chặn, nên nó không giảm nhanh. Hàm $e^{-|x|}$ giảm với tốc độ lớn nhưng có một góc.
:::

Không gian này là một không gian vectơ. Nó được giữ nguyên bởi các đạo hàm $\partial^\beta$, bởi phép nhân với đa thức, bởi các phép tịnh tiến và điều biến, và bởi phép nhân hai hàm. Theo quy tắc Leibniz, mỗi nửa chuẩn của $fg$ không vượt quá một tổng hữu hạn các tích của nửa chuẩn của $f$ và $g$. Các phép toán này đều liên tục.

::: theorem thm:ftr-schwartz-invariant (Phép biến đổi giữ nguyên không gian Schwartz)
Cho $f \in \mathcal{S}(\mathbb{R}^n)$. Khi đó $\hat f \in \mathcal{S}(\mathbb{R}^n)$, và với mọi đa chỉ số $\alpha$ và $\beta$
$$ \xi^\alpha \, \partial^\beta \hat f(\xi) = \frac{(-2\pi i)^{|\beta|}}{(2\pi i)^{|\alpha|}} \, \widehat{g}(\xi) , \qquad g = \partial^\alpha \big( x^\beta f \big) . $$ {#eq:ftr-schwartz-rule}
Ánh xạ $f \mapsto \hat f$ từ $\mathcal{S}(\mathbb{R}^n)$ vào chính nó là tuyến tính và liên tục.
:::

::: proof
Các hàm $x^\beta f$ nằm trong $L^1$ với mọi $\beta$. Theo phần 2 của @prop:ftr-derivative, áp dụng $|\beta|$ lần, $\hat f$ có đạo hàm liên tục mọi cấp, và $\partial^\beta \hat f$ là biến đổi của $(-2\pi i x)^\beta f$. Hàm này nằm trong $\mathcal{S}(\mathbb{R}^n)$, nên mọi đạo hàm của nó đều khả tích. Theo @eq:ftr-decay với $\partial^\alpha$, $(2\pi i \xi)^\alpha \partial^\beta \hat f$ là biến đổi của $\partial^\alpha ((-2\pi i x)^\beta f)$. Đây là @eq:ftr-schwartz-rule.

Theo @thm:ftr-riemann-lebesgue,
$$ \lVert \hat f \rVert_{\alpha, \beta} \le (2\pi)^{|\beta| - |\alpha|} \, \lVert \partial^\alpha (x^\beta f) \rVert_1 \le C \sup_x \, (1 + |x|^2)^n \, |\partial^\alpha (x^\beta f)(x)| , $$
với $C = (2\pi)^{|\beta| - |\alpha|} \int (1 + |x|^2)^{-n} \, dx$. Quy tắc Leibniz viết $\partial^\alpha (x^\beta f)$ thành một tổng hữu hạn các số hạng $c \, x^{\beta'} \partial^{\alpha'} f$. Khai triển $(1 + |x|^2)^n$, vế phải không vượt quá một tổng hữu hạn các nửa chuẩn của $f$. Vậy mọi nửa chuẩn của $\hat f$ đều hữu hạn, và ánh xạ là liên tục.
:::

::: lean thm:ftr-schwartz-invariant
:::

@fig:ftr-schwartz vẽ ba hàm giảm nhanh cùng các biến đổi của chúng. Hàm Gauss là biến đổi của chính nó. Biến đổi của $x e^{-\pi x^2}$ là hàm lẻ và thuần ảo, theo các phần 3 và 4 của @prop:ftr-rules, và @exr:ftr-derivative-gaussian tính nó. Hàm làm trơn có giá compact, nhưng biến đổi của nó thì không. Một hàm khác không và biến đổi của nó không thể cùng có giá compact, vì biến đổi của một hàm có giá compact mở rộng được thành một hàm nguyên của $\xi$. Chương 11 chứng minh điều này thành định lý Paley-Wiener.

::: figure fig:ftr-schwartz {fig=n8-ftr-schwartz width=0.95}
Ba hàm của $\mathcal{S}(\mathbb{R})$ (nét liền) và các biến đổi của chúng (nét đứt), trên $[-3, 3]$. (a) $e^{-\pi x^2}$, biến đổi của chính nó. (b) $x e^{-\pi x^2}$ và phần ảo của biến đổi của nó; phần thực bằng $0$. (c) Hàm làm trơn $\psi(x) = e^{-1/(1 - x^2)}$ trên $(-1, 1)$, và biến đổi của nó, tính bằng cầu phương, với $\hat \psi(0) = \int \psi = 0.4440$ và không điểm đầu tiên gần $\xi = 0.80$.
:::

Mục 5.6 chứng tỏ rằng ánh xạ của @thm:ftr-schwartz-invariant là toàn ánh, với một nghịch đảo cùng dạng. Khi đó các định lý đã chứng minh trên $\mathcal{S}(\mathbb{R}^n)$ được chuyển sang các không gian lớn hơn nhờ tính trù mật. Tính trù mật đúng trong mọi $L^p$ với $p < \infty$.

::: proposition prop:ftr-schwartz-dense (Tính trù mật)
Cho $1 \le p < \infty$. Khi đó $C_c^\infty(\mathbb{R}^n)$, và do đó $\mathcal{S}(\mathbb{R}^n)$, trù mật trong $L^p(\mathbb{R}^n)$.
:::

::: proof
Cho $f \in L^p(\mathbb{R}^n)$ và $\varepsilon > 0$. Theo @thm:lsp-dense, có một hàm liên tục $g$ có giá compact và $\lVert f - g \rVert_p < \varepsilon$. Cho $\varphi$ là một hàm làm trơn. Theo @prop:lsp-mollify, $\lVert g * \varphi_r - g \rVert_p < \varepsilon$ với $r > 0$ nhỏ. Hàm $g * \varphi_r$ có giá compact. Nó có đạo hàm mọi cấp, vì $\partial^\beta (g * \varphi_r) = g * \partial^\beta \varphi_r$ theo @thm:mct-parameter-derivative. Vậy $g * \varphi_r \in C_c^\infty(\mathbb{R}^n)$, ở khoảng cách nhỏ hơn $2\varepsilon$ tới $f$. Cuối cùng, $\mathcal{S}(\mathbb{R}^n) \subset L^p(\mathbb{R}^n)$: mỗi $f \in \mathcal{S}(\mathbb{R}^n)$ bị chặn và khả tích, và $|f|^p \le \lVert f \rVert_\infty^{p-1} |f|$.
:::

::: lean prop:ftr-schwartz-dense
:::

Mathlib có $\mathcal{S}(\mathbb{R}^n)$ dưới tên `SchwartzMap`, với các nửa chuẩn của @eq:ftr-seminorm, và có phép biến đổi như một ánh xạ tuyến tính liên tục của nó. Phần ghi chú của chương nêu các tên này.

::: check chk:ftr-schwartz
1. Hàm $x^3 e^{-\pi x^2}$ có nằm trong $\mathcal{S}(\mathbb{R})$ không? Còn $e^{-\pi x^2} \sin(e^{x^2})$ thì sao?
2. Tính $\lVert e^{-\pi x^2} \rVert_{1, 0}$, cận trên đúng của $|x| e^{-\pi x^2}$.
3. Cho $f \in \mathcal{S}(\mathbb{R}^2)$. Dùng @eq:ftr-schwartz-rule để viết $\xi_1 \, \partial_2 \hat f(\xi)$ thành biến đổi của một hàm dựng từ $f$.
:::
