---
title: "Tích của hai toán tử Hilbert-Schmidt"
source: content/N24-integral-equations/02-fredholm-determinant/09-fdet-trace-class.md
source_hash: "01a7ed2d"
translator: agent
reviewed_by: ""
---

Định thức chính quy hóa tồn tại với nhiều toán tử, nhưng quy tắc của nó cho các tích có thêm một thừa số (@eq:fdet-det2-product). Với một lớp toán tử nhỏ hơn, ta có thể đưa vết trở lại. Trong cuốn sách này, một toán tử như vậy luôn xuất hiện dưới dạng tích $T = AB$ của hai toán tử Hilbert-Schmidt, chẳng hạn của hai toán tử Hankel trong Chương 10.

Mọi không gian Hilbert đều là phức và khả li, và $\lVert \cdot \rVert_{\mathrm{HS}}$ là chuẩn Hilbert-Schmidt. Các toán tử $A : H_2 \to H_1$ và $B : H_1 \to H_2$ có thể tác động giữa hai không gian khác nhau. Nếu $S$ là một toán tử bị chặn và $T$ là một toán tử Hilbert-Schmidt, thì $|STe_n| \le \lVert S \rVert \, |Te_n|$ với mỗi vectơ của một cơ sở trực chuẩn $(e_n)$, nên $\lVert ST \rVert_{\mathrm{HS}} \le \lVert S \rVert \, \lVert T \rVert_{\mathrm{HS}}$ theo @def:cst-hilbert-schmidt. Toán tử liên hợp có cùng chuẩn Hilbert-Schmidt, nên ta cũng có $\lVert TS \rVert_{\mathrm{HS}} \le \lVert S \rVert \, \lVert T \rVert_{\mathrm{HS}}$.

::: proposition prop:fdet-trace (Vết của một tích) {lean="none: Mathlib chỉ có vết cho các toán tử hạng hữu hạn"}
Cho $A : H_2 \to H_1$ và $B : H_1 \to H_2$ là các toán tử Hilbert-Schmidt và $T = AB$. Với mỗi cơ sở trực chuẩn $(e_n)$ của $H_1$, chuỗi
$$ \operatorname{tr} T = \sum_n \langle e_n, T e_n \rangle $$
hội tụ tuyệt đối, và tổng của chuỗi không phụ thuộc vào cơ sở. Hơn nữa, $|\operatorname{tr} AB| \le \lVert A \rVert_{\mathrm{HS}} \lVert B \rVert_{\mathrm{HS}}$ và $\operatorname{tr} AB = \operatorname{tr} BA$.
:::

::: proof
Ta có $\langle e_n, ABe_n \rangle = \langle A^*e_n, Be_n \rangle$. Theo bất đẳng thức Cauchy-Schwarz, $\sum_n |\langle A^*e_n, Be_n \rangle| \le \lVert A^* \rVert_{\mathrm{HS}} \lVert B \rVert_{\mathrm{HS}}$, và $\lVert A^* \rVert_{\mathrm{HS}} = \lVert A \rVert_{\mathrm{HS}}$. Điều này cho sự hội tụ tuyệt đối và cận.

Cho $(f_m)$ là một cơ sở trực chuẩn của $H_2$. Theo đẳng thức Parseval,
$$ \langle A^*e_n, Be_n \rangle = \sum_m \langle A^*e_n, f_m \rangle \langle f_m, Be_n \rangle = \sum_m \langle B^*f_m, e_n \rangle \langle e_n, Af_m \rangle . $$
Chuỗi kép theo $n$ và $m$ hội tụ tuyệt đối, vì $\sum_{n,m} |\langle e_n, Af_m \rangle|^2 = \lVert A \rVert_{\mathrm{HS}}^2$ và điều tương tự đúng với $B$. Vậy ta được phép lấy tổng theo $n$ trước. Ta được $\sum_m \langle B^*f_m, Af_m \rangle = \sum_m \langle f_m, BAf_m \rangle$, và do đó
$$ \sum_n \langle e_n, ABe_n \rangle = \sum_m \langle f_m, BAf_m \rangle . $$
Vế phải không chứa $(e_n)$, nên vế trái là như nhau với mỗi cơ sở. Đây là $\operatorname{tr} AB = \operatorname{tr} BA$.
:::

Tổng này chỉ dùng $T$, nên cũng không phụ thuộc vào các thừa số $A$ và $B$.

Một tổng $T = A_1B_1 + \dots + A_rB_r$ cũng viết được thành một tích. Cho $A : H_2^r \to H_1$ là toán tử $(y_1, \dots, y_r) \mapsto \sum_i A_i y_i$ và $B : H_1 \to H_2^r$ là toán tử $x \mapsto (B_1x, \dots, B_rx)$. Khi đó $T = AB$, và cả hai đều là các toán tử Hilbert-Schmidt. Nếu $C$ bị chặn, thì $CT = (CA)B$ và $TC = A(BC)$ lại là các tích. Vậy các toán tử này tạo thành một iđêan hai phía, và vết là tuyến tính.

N7 gọi một toán tử compact với $\sum_n s_n(T) < \infty$ là một [[trace-class-operator|toán tử lớp vết]] (@def:cst-trace-class). Đây là cùng một lớp. Nếu $Tx = \sum_n s_n \langle e_n, x \rangle f_n$ như trong @thm:cst-schmidt, đặt $Bx = \sum_n s_n^{1/2} \langle e_n, x \rangle e_n$ và $Ax = \sum_n s_n^{1/2} \langle e_n, x \rangle f_n$. Khi đó $T = AB$ và $\lVert A \rVert_{\mathrm{HS}}^2 = \lVert B \rVert_{\mathrm{HS}}^2 = \sum_n s_n$. Ngược lại, cho $T = AB$. Khi đó $\sum_n s_n = \sum_n \langle f_n, Te_n \rangle = \sum_n \langle A^*f_n, Be_n \rangle \le \lVert A \rVert_{\mathrm{HS}} \lVert B \rVert_{\mathrm{HS}}$.

::: definition def:fdet-trace-class-determinant (Định thức của toán tử đồng nhất cộng một toán tử lớp vết)
Cho $T = AB$ là một tích của hai toán tử Hilbert-Schmidt. Số
$$ \det(I + T) = \det\nolimits_2(I + T) \, e^{\operatorname{tr} T} $$
là **định thức của toán tử đồng nhất cộng một toán tử lớp vết**, nói gọn là định thức cho các toán tử lớp vết. Ở đây $\det_2(I + T)$ là định thức chính quy hóa $\det_2(I - A')$ của toán tử $A' = -T$.
:::

Đây là định thức thông thường nếu $T$ có hạng hữu hạn, theo định nghĩa của $\det_2$. Hai thừa số ở vế phải chỉ phụ thuộc vào $T$. Vậy giá trị này không phụ thuộc vào tích $AB$ mà ta dùng để viết $T$.

::: theorem thm:fdet-trace-class-determinant (Các quy tắc cho định thức) {lean="none: Mathlib không có định thức của toán tử trên không gian vô hạn chiều"}
Cho $S$ và $T = AB$ là các tích của hai toán tử Hilbert-Schmidt.

1. Nếu $A_n \to A$ và $B_n \to B$ theo chuẩn Hilbert-Schmidt, thì $\det(I + A_nB_n) \to \det(I + AB)$. Nói riêng, nếu $\Pi_n$ là phép chiếu trực giao lên bao tuyến tính của $n$ vectơ đầu tiên $e_1, \dots, e_n$ của một cơ sở trực chuẩn, thì
$$ \det \big( \delta_{ij} + \langle e_i, T e_j \rangle \big)_{i, j \le n} = \det(I + \Pi_n T \Pi_n) \to \det(I + T) . $$
2. Ta có $\det \big( (I + S)(I + T) \big) = \det(I + S) \det(I + T)$.
3. Ta có $\det(I + AB) = \det(I + BA)$.
4. Ta có $\det(I + T) = 0$ khi và chỉ khi $I + T$ không khả nghịch.
5. Cho $T(t) = A(t)B(t)$ với $t$ trong một khoảng mở, trong đó $A(t)$ và $B(t)$ khả vi theo chuẩn Hilbert-Schmidt. Khi đó $T' = A'B + AB'$. Tại mỗi $t$ mà $I + T(t)$ khả nghịch, $\det(I + T(t))$ khả vi, và
$$ \frac{1}{\det(I + T(t))} \, \frac{d}{dt} \det(I + T(t)) = \operatorname{tr} \big( (I + T(t))^{-1} \, T'(t) \big) . $$ {#eq:fdet-log-derivative}
:::

Vế trái của @eq:fdet-log-derivative là đạo hàm của $\log\det(I + T(t))$ với mỗi nhánh của lôgarit.

::: proof
*Phần 1.* Ta có $\lVert A_nB_n - AB \rVert_{\mathrm{HS}} \le \lVert A_n - A \rVert_{\mathrm{HS}} \lVert B_n \rVert_{\mathrm{HS}} + \lVert A \rVert_{\mathrm{HS}} \lVert B_n - B \rVert_{\mathrm{HS}} \to 0$. Vậy $\det_2(I + A_nB_n) \to \det_2(I + AB)$ theo @thm:fdet-regularized. Số $\operatorname{tr} A_nB_n - \operatorname{tr} AB$ bằng $\operatorname{tr} (A_n - A)B_n + \operatorname{tr} A(B_n - B)$, và số này tiến tới 0 với cùng cận ấy. Ta được giới hạn. Với trường hợp đặc biệt, đặt $A_n = \Pi_n A$ và $B_n = B\Pi_n$. Ta có $\Pi_n A \to A$ theo chuẩn Hilbert-Schmidt, vì $\lVert A - \Pi_n A \rVert_{\mathrm{HS}}^2 = \sum_{j > n} |A^*e_j|^2 \to 0$. Theo cùng cách, $B\Pi_n \to B$. Ma trận trong phát biểu là ma trận của $\Pi_nT\Pi_n$ trong cơ sở $e_1, \dots, e_n$ của không gian mà $\Pi_n$ chiếu lên.

*Phần 2.* Cho $S = A_1B_1$ và $T = A_2B_2$. Khi đó $(I + S)(I + T) = I + U$ với
$$ U = S + T + ST = A_1B_1 + A_2B_2 + A_1 (B_1T) . $$
Đây là một tổng của ba tích, nên viết được thành một tích $\mathcal{A}\mathcal{B}$ với các thừa số $\mathcal{A} = (A_1, A_2, A_1)$ và $\mathcal{B} = (B_1, B_2, B_1T)$. Thay $A_i$ bằng $\Pi_nA_i$ và $B_i$ bằng $B_i\Pi_n$, cả ở trong $T$. Mọi thừa số đều hội tụ theo chuẩn Hilbert-Schmidt. Với mỗi $n$, các toán tử có hạng hữu hạn, và quy tắc đúng với các ma trận. Theo phần 1, cả ba định thức hội tụ, và quy tắc vẫn đúng khi qua giới hạn.

*Phần 3.* Trước hết cho $A$ và $B$ có hạng hữu hạn. Cho $V_1$ và $V_2$ là các không gian có số chiều hữu hạn chứa $\operatorname{ran} A$ và $\operatorname{ran} B$. Khi đó $A : V_2 \to V_1$ và $B : V_1 \to V_2$ là các ma trận, và khẳng định là @lem:fdet-sylvester với $P = -A$ và $Q = B$. Với trường hợp tổng quát, lấy $A_n = \Pi_nA$ và $B_n = B\Pi_n$, rồi dùng phần 1 cho $A_nB_n$ và cho $B_nA_n$.

*Phần 4* là phần 3 của @thm:fdet-regularized, vì $e^{\operatorname{tr} T} \ne 0$.

*Phần 5.* Trước hết ta cần định thức ở gần $I$. Cho $X$ là một toán tử Hilbert-Schmidt với $\eta = \lVert X \rVert_{\mathrm{HS}} \le \frac12$, và đặt $f(z) = \det_2(I + zX)$. Với $X$ có hạng hữu hạn, $f(0) = 1$ và $f'(0) = 0$, vì $f(z) = \det(I + zX)e^{-z\operatorname{tr}X}$. Theo @thm:cif-weierstrass, điều này vẫn đúng với mọi $X$. Theo phần 1 của @thm:fdet-regularized, $|f(z)| \le e^{1/2}$ với $|z| \le \frac1\eta$. Vậy các ước lượng Cauchy chặn hệ số của $z^n$ bởi $e^{1/2}\eta^n$, và
$$ |\det\nolimits_2(I + X) - 1| \le e^{1/2} \sum_{n \ge 2} \eta^n \le 2 e^{1/2} \eta^2 . $$ {#eq:fdet-near-one}

Bây giờ cố định $t$ và viết $A = A(t)$, $B = B(t)$, $T = AB$, và $T_h = T(t + h)$. Ta có
$$ \frac{T_h - T}{h} = \frac{A(t + h) - A}{h} \, B(t + h) + A \, \frac{B(t + h) - B}{h} . $$ {#eq:fdet-difference-quotient}
Mọi thừa số đều hội tụ theo chuẩn Hilbert-Schmidt, nên tỉ số này hội tụ tới $T' = A'B + AB'$. Cho $I + T$ khả nghịch với nghịch đảo $Q$. Khi đó $I + T_h = (I + T)(I + X_h)$ với $X_h = Q(T_h - T)$. Theo phần 2,
$$ \frac{\det(I + T_h)}{\det(I + T)} = \det(I + X_h) = \det\nolimits_2(I + X_h) \, e^{\operatorname{tr} X_h} . $$
Theo @eq:fdet-difference-quotient, $\lVert X_h \rVert_{\mathrm{HS}} \le C|h|$ với $h$ nhỏ, nên $\det_2(I + X_h) = 1 + O(h^2)$ theo @eq:fdet-near-one. Cận của vết trong @prop:fdet-trace và @eq:fdet-difference-quotient cho $\frac1h \operatorname{tr} X_h \to \operatorname{tr} (QT')$. Do đó thương là $1 + h \operatorname{tr}(QT') + o(h)$, và đây là @eq:fdet-log-derivative.
:::

## Ba định thức

Với một nhân $k$ trên $[a, b]$ và toán tử $K$ của nó, bây giờ ta có ba hàm của $\lambda$.

| Hàm | Cần có gì | Không điểm |
| --- | --- | --- |
| $D(\lambda)$ | một nhân liên tục cùng với các giá trị $k(x, x)$ của nó | các giá trị đặc trưng, kể cả bội |
| $\det_2(I - \lambda K)$ | một nhân trong $L^2$ | các giá trị đặc trưng |
| $\det(I - \lambda K)$ | $K$ là một tích của hai toán tử Hilbert-Schmidt | các giá trị đặc trưng |

Nếu cả ba đều tồn tại, thì
$$ \det\nolimits_2(I - \lambda K) = D(\lambda) \, e^{\lambda \int_a^b k(x, x) \, dx} = \det(I - \lambda K) \, e^{\lambda \operatorname{tr} K} . $$ {#eq:fdet-three}
Vậy $D(\lambda) = \det(I - \lambda K)$ với mọi $\lambda$ khi và chỉ khi $\operatorname{tr} K = \int_a^b k(x, x) \, dx$. Sau đây là một chứng minh cho trường hợp $k(x, y) = \int_a^b a(x, z) \, b(z, y) \, dz$ với các nhân liên tục $a$ và $b$. Chuẩn $\lVert B \rVert_{\mathrm{HS}}^2 = \iint |b|^2$ ứng với tích trong $\sum_n \langle A^*e_n, Be_n \rangle = \iint a(y, x) \, b(x, y) \, dx \, dy$, vì một chuẩn xác định tích trong của nó. Vậy $\operatorname{tr} AB = \int_a^b k(y, y) \, dy$. Đẳng thức $\operatorname{tr} K = \int_a^b k(x, x) \, dx$ đúng với mỗi nhân liên tục của một toán tử lớp vết [@bornemann2010, Mục 2]. Ta phát biểu điều này mà không chứng minh.

::: example ex:fdet-factors (Một nhân, hai thừa số)
Cho $M$ là toán tử trên $L^2[0, 1]$ với nhân bằng 1 khi $y \le x$ và bằng 0 khi $y > x$. Đây là một toán tử Hilbert-Schmidt, và $M^{\mathsf T}$ cũng vậy. Nhân của $MM^{\mathsf T}$ là $\int_0^1 \mathbf{1}_{z \le x} \mathbf{1}_{z \le y} \, dz = \min(x, y)$, và nhân của $M^{\mathsf T}M$ là $1 - \max(x, y)$. Theo phần 3 của @thm:fdet-trace-class-determinant, hai nhân này có cùng một định thức $\det(I - \lambda MM^{\mathsf T}) = \det(I - \lambda M^{\mathsf T}M)$. Vết của $MM^{\mathsf T}$ là $\iint \mathbf{1}_{z \le x} \, dz \, dx = \frac12$, cũng bằng $\int_0^1 x \, dx$. Vậy định thức này là $D(\lambda) = \cos\sqrt\lambda$ của @ex:fdet-min-kernel.

Bây giờ lấy $A(t) = -tM$ và $B = M^{\mathsf T}$. Theo @eq:fdet-log-derivative, đạo hàm của $\log \cos \sqrt t$ là $- \operatorname{tr} \big( (I - tK)^{-1} K \big)$ với $K = MM^{\mathsf T}$. Tại $t = 0$, cả hai vế đều bằng $-\frac12$.
:::

::: pitfall pit:fdet-commutator (Vết của $AB - BA$)
Quy tắc $\operatorname{tr} AB = \operatorname{tr} BA$ cần hai toán tử Hilbert-Schmidt, hoặc một toán tử lớp vết và một toán tử bị chặn. Chỉ có $AB - BA$ có hạng hữu hạn thì chưa đủ. Trên $\ell^2$, đặt $S(x_1, x_2, \dots) = (0, x_1, x_2, \dots)$. Khi đó $S^*S - SS^*$ là phép chiếu lên tọa độ thứ nhất, và vết của nó là 1 chứ không phải 0.
:::

::: check chk:fdet-trace-class
1. Cho $T = AB$ là một tích của hai toán tử Hilbert-Schmidt và $C$ bị chặn. Chỉ ra rằng $\operatorname{tr} CT = \operatorname{tr} TC$.
2. Cho $T$ là toán tử chéo $(x_n) \mapsto (t_n x_n)$ trên $\ell^2$ với $\sum_n |t_n| < \infty$. Chỉ ra rằng $\det(I + T) = \prod_n (1 + t_n)$.
3. Cho $I + T$ khả nghịch. Chỉ ra rằng $(I + T)^{-1} = I + S$ với một toán tử lớp vết $S$, và tìm $\det(I + S)$.
:::
