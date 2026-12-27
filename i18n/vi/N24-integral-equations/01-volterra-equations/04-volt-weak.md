---
title: "Nhân kỳ dị yếu"
source: content/N24-integral-equations/01-volterra-equations/04-volt-weak.md
source_hash: "7779281a"
translator: agent
reviewed_by: ""
---

Nhiều nhân trong vật lý không bị chặn ở gần đường chéo. Một nhân điển hình là $\frac{1}{\sqrt{t - s}}$, xuất hiện khi nhiệt truyền qua đầu mút của một thanh dài. Khoảnh khắc cuối cùng trước $t$ có trọng số lớn, nhưng tích phân của trọng số là hữu hạn.

::: definition def:volt-weak (Kỳ dị yếu) {lean="none: Mathlib không có phương trình Volterra"}
Một **nhân Volterra kỳ dị yếu** là một hàm
$$ k(t, s) = m(t, s) \, (t - s)^{\beta - 1} , \qquad 0 \le s < t \le T , $$ {#eq:volt-weak-kernel}
với $0 < \beta < 1$ và một hàm liên tục $m$ trên $\Delta$. Ta ký hiệu giá trị lớn nhất của $|m|$ là $M$.
:::

Công cụ chính của ta là một tích phân. Với $\alpha, \beta > 0$ và $s < t$, phép thế $x = s + (t - s)\tau$ cho
$$ \int_s^t (t - x)^{\alpha - 1} (x - s)^{\beta - 1} \, dx = B(\alpha, \beta) \, (t - s)^{\alpha + \beta - 1} = \frac{\Gamma(\alpha) \Gamma(\beta)}{\Gamma(\alpha + \beta)} \, (t - s)^{\alpha + \beta - 1} $$ {#eq:volt-beta-integral}
theo @prop:gz-beta-gamma. Vậy nếu ta hợp thành một kỳ dị yếu với chính nó, thì tính kỳ dị giảm đi, và sau đủ nhiều bước tính kỳ dị biến mất.

::: lemma lem:volt-weak-composition (Hợp thành với kỳ dị yếu) {lean="none: Mathlib không có hợp thành của các nhân trên một tam giác"}
Cho $\alpha, \beta > 0$, cho $m_1$ và $m_2$ liên tục trên $\Delta$, và đặt $a = m_1 \cdot (t - s)^{\alpha - 1}$ và $b = m_2 \cdot (t - s)^{\beta - 1}$ với $s < t$. Khi đó $a \circ b = m_3 \cdot (t - s)^{\alpha + \beta - 1}$ với một hàm liên tục $m_3$ trên $\Delta$. Các toán tử $A$ và $B$ với các nhân $a$ và $b$ bị chặn trên $L^1(0, T)$, chúng ánh xạ $C[0, T]$ vào chính nó, và $AB$ có nhân $a \circ b$. Hợp thành của ba nhân như vậy có tính kết hợp.
:::

::: proof
Phép thế ở trên cho $a \circ b = m_3 \cdot (t - s)^{\alpha + \beta - 1}$ với
$$ m_3(t, s) = \int_0^1 m_1 \big( t, s + (t - s) \tau \big) \, m_2 \big( s + (t - s) \tau, s \big) \, (1 - \tau)^{\alpha - 1} \tau^{\beta - 1} \, d\tau . $$ {#eq:volt-weak-factor}
Tích $m_1 m_2$ trong công thức này liên tục đều theo $(t, s, \tau)$, và trọng số khả tích. Vậy $m_3$ liên tục trên $\Delta$, kể cả trên đường chéo.

Với $u \in L^1(0, T)$, định lý Tonelli cho
$$ \int_0^T \int_0^t |a(t, s)| |u(s)| \, ds \, dt = \int_0^T |u(s)| \int_s^T |a(t, s)| \, dt \, ds \le \frac{T^\alpha \max |m_1|}{\alpha} \, \lVert u \rVert_1 . $$
Vậy $(Au)(t)$ tồn tại với hầu khắp $t$, và $A$ bị chặn. Với $u \in C[0, T]$, phép thế $s = t\tau$ cho $(Au)(t) = t^\alpha \int_0^1 m_1(t, t\tau) \, u(t\tau) \, (1 - \tau)^{\alpha - 1} \, d\tau$, và hàm này liên tục trên $[0, T]$. Nếu ta lấy giá trị tuyệt đối ở mọi chỗ, thì $ABu$ hữu hạn hầu khắp nơi, theo cận cho $A$ và $B$. Vậy định lý Fubini cho phép ta đổi thứ tự lấy tích phân, như trong @lem:volt-composition. Tính kết hợp tại một điểm $s < t$ được chứng minh theo cùng cách, vì tích phân bội ba với các giá trị tuyệt đối là hữu hạn theo @eq:volt-beta-integral.
:::

::: theorem thm:volt-weak-resolvent (Nhân kỳ dị yếu) {lean="none: Mathlib không có phương trình Volterra"}
Cho $k$ như trong @eq:volt-weak-kernel, với $0 < \beta < 1$, và đặt $k_1 = k$ và $k_{n+1} = k \circ k_n$.

1. Với $s < t$ và $n \ge 1$,
$$ |k_n(t, s)| \le \frac{(M \Gamma(\beta))^n}{\Gamma(n\beta)} \, (t - s)^{n\beta - 1} , $$ {#eq:volt-weak-bound}
và $k_n = m_n \cdot (t - s)^{n\beta - 1}$ với một hàm liên tục $m_n$ trên $\Delta$. Vậy $k_n$ liên tục trên $\Delta$ nếu $n\beta \ge 1$.
2. Chuỗi $r = \sum_{n=1}^\infty k_n$ hội tụ với $s < t$, và $r = \rho \cdot (t - s)^{\beta - 1}$ với một hàm liên tục $\rho$ trên $\Delta$. Ngoài ra $r = k + k \circ r = k + r \circ k$ với $s < t$.
3. Gọi $R$ là toán tử với nhân $r$. Với $g \in C[0, T]$, phương trình $u = g + Ku$ có đúng một nghiệm trong $C[0, T]$. Với $g \in L^1(0, T)$, phương trình này có đúng một nghiệm trong $L^1(0, T)$. Trong cả hai trường hợp, nghiệm là $u = g + Rg$.
:::

::: proof
*Phần 1.* Theo @lem:volt-weak-composition và quy nạp, $k_n = m_n \cdot (t-s)^{n\beta - 1}$ với $m_n$ liên tục. Với $n\beta > 1$, hàm $(t - s)^{n\beta - 1}$ liên tục trên $\Delta$, và với $n\beta = 1$ hàm này là hằng số, nên $k_n = m_n$ trên $\{s < t\}$ và $m_n$ là thác triển liên tục của $k_n$. Cận đúng với $n = 1$. Nếu cận đúng với $n$, thì @eq:volt-beta-integral cho
$$ |k_{n+1}(t, s)| \le M \, \frac{(M \Gamma(\beta))^n}{\Gamma(n\beta)} \cdot \frac{\Gamma(\beta) \Gamma(n\beta)}{\Gamma((n+1)\beta)} \, (t - s)^{(n+1)\beta - 1} , $$
và đây là cận với $n + 1$.

*Phần 2.* Đặt $c_n = (M\Gamma(\beta))^n / \Gamma(n\beta)$. Theo @eq:volt-weak-bound, $|m_n| \le c_n$ trên $\{s < t\}$, và do tính liên tục, bất đẳng thức này đúng trên $\Delta$. Ta có thể giả sử $M > 0$. Thương $\frac{c_{n+1}}{c_n} = M \, B(n\beta, \beta) = M \int_0^1 \tau^{n\beta - 1} (1 - \tau)^{\beta - 1} \, d\tau$ tiến tới 0 khi $n \to \infty$, theo định lý hội tụ bị trội. Vậy $\sum c_n x^n$ hội tụ với mọi $x > 0$. Chuỗi
$$ \rho(t, s) = \sum_{n=1}^\infty m_n(t, s) \, (t - s)^{(n-1)\beta} $$
có các số hạng với độ lớn không vượt quá $c_n T^{(n-1)\beta}$. Vậy chuỗi hội tụ đều trên $\Delta$, và $\rho$ liên tục. Nhân với $(t - s)^{\beta - 1}$ để được $r$. Với $s < t$ cố định, các tích phân $\int_s^t |k(t, x)| |k_n(x, s)| \, dx$ không vượt quá $c_{n+1} (t - s)^{(n+1)\beta - 1}$, và tổng của chúng hữu hạn. Vậy ta có thể lấy tích phân từng số hạng, và $k \circ r = \sum k_{n+1} = r - k$. Theo tính kết hợp, $k_n \circ k = k_{n+1}$, nên $r \circ k = r - k$ theo cùng cách.

*Phần 3.* Các nhân $k$ và $r$ thỏa mãn các giả thiết của @lem:volt-weak-composition, với số mũ $\beta$. Vậy $K$ và $R$ bị chặn trên $L^1(0, T)$ và ánh xạ $C[0, T]$ vào chính nó. Bây giờ chứng minh của phần 2 và phần 3 của @thm:volt-resolvent dùng được mà không cần thay đổi gì.
:::

@fig:volt-weak cho một ví dụ.

::: figure fig:volt-weak {fig=n24-volt-weak width=0.72}
Các nhân lặp của $k(t, s) = \frac{1}{\sqrt{\pi (t - s)}}$, xem là hàm của $t - s$. Ở đây $\beta = \frac12$, và $k_2 = 1$ là nhân đầu tiên liên tục trên tam giác đóng.
:::

## Hàm Mittag-Leffler

Với một hằng số $m \ge 0$, cận @eq:volt-weak-bound trở thành một đẳng thức, và chuỗi có một tên riêng.

::: definition def:volt-mittag-leffler (Hàm Mittag-Leffler) {lean="none: Mathlib không có hàm này"}
Với $\beta > 0$, **hàm Mittag-Leffler** là
$$ E_\beta(z) = \sum_{n=0}^\infty \frac{z^n}{\Gamma(n\beta + 1)} , \qquad z \in \mathbb{C} . $$ {#eq:volt-mittag-leffler}
:::

Chuỗi hội tụ với mọi $z$, nhờ xét thương của hai số hạng liên tiếp như trong chứng minh vừa rồi. Vậy $E_\beta$ là một hàm nguyên. Với $\beta = 1$, ta có $E_1(z) = e^z$.

::: proposition prop:volt-mittag-leffler (Phương trình với nhân lũy thừa) {lean="none: Mathlib không có hàm Mittag-Leffler"}
Cho $0 < \beta \le 1$ và $\lambda \in \mathbb{C}$.

1. Nhân $k(t, s) = \frac{\lambda}{\Gamma(\beta)} (t - s)^{\beta - 1}$ có các nhân lặp $k_n(t, s) = \frac{\lambda^n}{\Gamma(n\beta)} (t - s)^{n\beta - 1}$. Nghiệm trong $C[0, T]$ của
$$ u(t) = 1 + \frac{\lambda}{\Gamma(\beta)} \int_0^t (t - s)^{\beta - 1} u(s) \, ds $$ {#eq:volt-power-equation}
là $u(t) = E_\beta(\lambda t^\beta)$.
2. Với mọi $z \in \mathbb{C}$,
$$ E_{1/2}(z) = e^{z^2} \Big( 1 + \frac{2}{\sqrt\pi} \int_0^z e^{-w^2} \, dw \Big) . $$ {#eq:volt-half}
Với $\beta = \frac12$ và $\lambda = -1$, nghiệm của @eq:volt-power-equation là $u(t) = e^t \operatorname{erfc}(\sqrt t)$, trong đó $\operatorname{erfc}(x) = \frac{2}{\sqrt\pi} \int_x^\infty e^{-w^2} \, dw$.
:::

::: proof
*Phần 1.* Công thức cho $k_n$ suy ra bằng quy nạp từ @eq:volt-beta-integral với $\alpha = \beta$ và với $n\beta$ thay cho $\beta$. Theo @thm:volt-weak-resolvent, hoặc theo @thm:volt-resolvent khi $\beta = 1$, nghiệm là
$$ u(t) = 1 + \sum_{n=1}^\infty \frac{\lambda^n}{\Gamma(n\beta)} \int_0^t (t - s)^{n\beta - 1} \, ds = 1 + \sum_{n=1}^\infty \frac{\lambda^n t^{n\beta}}{n\beta \, \Gamma(n\beta)} = E_\beta(\lambda t^\beta) . $$
Ta có thể lấy tích phân từng số hạng, vì tổng của các giá trị tuyệt đối có tích phân hữu hạn.

*Phần 2.* Các số hạng của $E_{1/2}(z)$ với $n = 2j$ là $z^{2j}/j!$, và tổng của chúng là $e^{z^2}$. Gọi $F(z) = \sum_{j=0}^\infty z^{2j+1} / \Gamma(j + \frac32)$ là tổng của các số hạng còn lại. Vì $(2j + 1)/\Gamma(j + \frac32) = 2/\Gamma(j + \frac12)$, ta có
$$ F'(z) = \sum_{j=0}^\infty \frac{2 z^{2j}}{\Gamma(j + \frac12)} = \frac{2}{\sqrt\pi} + 2z \sum_{j=1}^\infty \frac{z^{2j-1}}{\Gamma(j + \frac12)} = \frac{2}{\sqrt\pi} + 2z F(z) . $$
Vậy $(e^{-z^2} F(z))' = \frac{2}{\sqrt\pi} e^{-z^2}$. Vì $F(0) = 0$, ta được $F(z) = e^{z^2} \frac{2}{\sqrt\pi} \int_0^z e^{-w^2} \, dw$, và @eq:volt-half được chứng minh. Tại $z = -\sqrt t$, biểu thức trong ngoặc là $1 - \frac{2}{\sqrt\pi} \int_0^{\sqrt t} e^{-w^2} \, dw = \operatorname{erfc}(\sqrt t)$, vì $\int_0^\infty e^{-w^2} \, dw = \frac{\sqrt\pi}{2}$.
:::

::: example ex:volt-erfc (Một nghiệm có tiếp tuyến thẳng đứng)
Phương trình $u(t) = 1 - \int_0^t \frac{u(s)}{\sqrt{\pi (t - s)}} \, ds$ có nghiệm $u(t) = E_{1/2}(-\sqrt t) = e^t \operatorname{erfc}(\sqrt t)$.

| $t$ | 0.1 | 1 | 4 |
| --- | --- | --- | --- |
| $E_{1/2}(-t^{1/2})$ | 0.7236 | 0.4276 | 0.2554 |
| $E_{3/4}(-t^{3/4})$ | 0.8283 | 0.3931 | 0.1351 |
| $E_1(-t) = e^{-t}$ | 0.9048 | 0.3679 | 0.0183 |

Có hai điều mới. Chuỗi bắt đầu bằng $u(t) = 1 - \frac{2 \sqrt t}{\sqrt\pi} + t - \cdots$. Vậy $u'(t) \to -\infty$ khi $t \to 0$, dù $g = 1$ có đạo hàm mọi cấp. Ngoài ra $u$ tiến tới 0 chậm, như @fig:volt-mittag cho thấy.
:::

::: figure fig:volt-mittag {fig=n24-volt-mittag width=0.72}
Các nghiệm $E_\beta(-t^\beta)$ của @eq:volt-power-equation với $\lambda = -1$, ứng với $\beta = \frac12, \frac34$ và $1$.
:::

::: check chk:volt-weak
1. Cho $\beta = \frac13$. Những nhân lặp nào của @eq:volt-weak-kernel bị chặn trên $\{s < t\}$ với mọi cách chọn $m$?
2. Tìm $\lim_{t \to 0} (u(t) - 1)/t^\beta$ cho nghiệm của @eq:volt-power-equation.
3. Công thức cho $k_n$ trong @prop:volt-mittag-leffler đúng với mọi $\beta > 0$. Các nhân $k_1$ và $r$ là gì khi $\beta = 2$ và $\lambda = -1$?
:::
