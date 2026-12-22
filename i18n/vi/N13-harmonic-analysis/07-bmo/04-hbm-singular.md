---
title: "Tích phân kỳ dị của các hàm bị chặn"
source: content/N13-harmonic-analysis/07-bmo/04-hbm-singular.md
source_hash: "dbe1d94d"
translator: agent
reviewed_by: ""
---

Cho $T$ là một toán tử Calderón-Zygmund với nhân $K$ và các hằng số $A$ và $\delta$ (@def:hcz-operator). Với $f \in L^\infty(\mathbb{R}^n)$ tích phân $\int K(x, y) f(y) \, dy$ có thể phân kỳ ở vô cực, như ta đã thấy với $\operatorname{sgn}$ trong @eq:hbm-sgn. Nhưng một hiệu $K(x, y) - K(z, y)$ giảm như $|y|^{-n-\delta}$, và hàm này khả tích ở vô cực. Vậy ta có thể định nghĩa $Tf$ sai khác một hằng số.

Với một hình lập phương $Q$ có tâm $z$ đặt $Q^* = 2 \sqrt n \, Q$, là hình lập phương đóng có tâm $z$ và cạnh $2 \sqrt n \, \ell(Q)$. Với $f \in L^\infty(\mathbb{R}^n)$ và $x \in Q$ đặt
$$ F_Q(x) = T(f 1_{Q^*})(x) + \int_{\mathbb{R}^n \setminus Q^*} \big( K(x, y) - K(z, y) \big) f(y) \, dy . $$ {#eq:hbm-local}
Số hạng thứ nhất được xác định hầu khắp nơi, vì $f 1_{Q^*} \in L^2$. Nếu $x \in Q$ và $y \notin Q^*$, thì $|x - z| \le \frac12 \sqrt n \, \ell(Q) = \rho$ và $|y - z| > 2 \rho$. Vậy ta áp dụng được điều kiện 3 của @def:hcz-kernel, và như trong @eq:hcz-kernel-hormander
$$ \int_{\mathbb{R}^n \setminus Q^*} |K(x, y) - K(z, y)| \, dy \le A \rho^\delta \int_{|y - z| > 2 \rho} \frac{dy}{|y - z|^{n + \delta}} = \frac{n \omega_n}{2^\delta \delta} \, A . $$ {#eq:hbm-far-part}
Do đó tích phân trong @eq:hbm-local hội tụ tuyệt đối.

::: theorem thm:hbm-singular (Các hàm bị chặn đi vào BMO) {lean="none: new; Mathlib has no singular integrals and no BMO"}
Cho $T$ là một toán tử Calderón-Zygmund với các hằng số $A$ và $\delta$, và cho $f \in L^\infty(\mathbb{R}^n)$.

1. Có một hàm $Tf \in L^1_{\mathrm{loc}}(\mathbb{R}^n)$ sao cho với mỗi hình lập phương $Q$ hiệu $Tf - F_Q$ không đổi hầu khắp nơi trên $Q$. Hai hàm như vậy khác nhau một hằng số.
2. Nếu $f$ còn thuộc $L^p(\mathbb{R}^n)$ với một $p < \infty$ nào đó, thì hàm $Tf$ của Chương 4 có tính chất trong phần 1.
3. Có $C$ chỉ phụ thuộc vào $n$ và $\delta$ sao cho
$$ \lVert Tf \rVert_{\mathrm{BMO}} \le C A \, \lVert f \rVert_\infty . $$ {#eq:hbm-singular}
:::

::: proof
*Phần 1.* Cho $Q \subseteq R$ là các hình lập phương có các tâm $z$ và $w$. Ta chứng minh rằng $F_R - F_Q$ không đổi hầu khắp nơi trên $Q$. Trong mỗi tọa độ $z$ và $w$ khác nhau không quá $\frac12 (\ell(R) - \ell(Q))$, nên $Q^* \subseteq R^*$. Theo @prop:hcz-kernel-formula, tại hầu hết mọi $x \in Q$ hiệu $T(f 1_{R^*}) - T(f 1_{Q^*})$ là tích phân của $K(x, y) f(y)$ trên $R^* \setminus Q^*$. Ta trừ các tích phân trong @eq:hbm-local, và mọi số hạng có $K(x, y)$ triệt tiêu nhau. Vậy với hầu hết mọi $x \in Q$
$$ F_R(x) - F_Q(x) = \int_{R^* \setminus Q^*} K(z, y) f(y) \, dy + \int_{\mathbb{R}^n \setminus R^*} \big( K(z, y) - K(w, y) \big) f(y) \, dy . $$ {#eq:hbm-constant}
Tích phân thứ nhất hữu hạn theo điều kiện 1 của @def:hcz-kernel, và tích phân thứ hai hữu hạn theo @eq:hbm-far-part với $R$ và $z \in R$. Vế phải không phụ thuộc vào $x$.

Bây giờ cho $Q_N = [-N, N]^n$, và gọi $c_N$ là giá trị không đổi của $F_{Q_N} - F_{Q_1}$ trên $Q_1$. Với $N < N'$ các hàm $F_{Q_N} - c_N$ và $F_{Q_{N'}} - c_{N'}$ khác nhau một hằng số trên $Q_N$. Trên $Q_1$ cả hai đều là $F_{Q_1}$, nên chúng bằng nhau hầu khắp nơi trên $Q_N$. Vậy hợp lại chúng xác định $Tf$ trên $\mathbb{R}^n$. Mỗi hình lập phương $Q$ nằm trong một $Q_N$ nào đó. Ở đó $Tf - F_{Q_N}$ không đổi, và $F_{Q_N} - F_Q$ không đổi trên $Q$. Nếu $g$ là một hàm khác có tính chất này, thì $Tf - g$ không đổi trên mỗi $Q_N$, nên nó không đổi. Theo @eq:hbm-far-part $F_Q$ khả tích trên $Q$, nên $Tf \in L^1_{\mathrm{loc}}$.

*Phần 2.* Hai phần $f 1_{Q^*}$ và $f - f 1_{Q^*}$ của $f$ thuộc $L^p$. Theo @prop:hcz-kernel-formula hầu hết mọi $x \in Q$ thỏa mãn
$$ Tf(x) = T(f 1_{Q^*})(x) + \int_{\mathbb{R}^n \setminus Q^*} K(x, y) f(y) \, dy = F_Q(x) + \int_{\mathbb{R}^n \setminus Q^*} K(z, y) f(y) \, dy . $$
Theo bất đẳng thức Hölder tích phân cuối hội tụ, vì $|K(z, y)| \le A |y - z|^{-n}$ thuộc $L^{p'}$ của phần bù của $Q^*$. Nó không phụ thuộc vào $x$.

*Phần 3.* Theo bất đẳng thức Cauchy-Schwarz và cận của $T$ trên $L^2$, trung bình của $|T(f 1_{Q^*})|$ trên $Q$ không quá $|Q|^{-1/2} A \, \lVert f \rVert_\infty |Q^*|^{1/2} = (2 \sqrt n)^{n/2} A \, \lVert f \rVert_\infty$. Theo @eq:hbm-far-part phần thứ hai của $F_Q$ không quá $\frac{n \omega_n}{2^\delta \delta} A \lVert f \rVert_\infty$. Vậy trung bình của $|F_Q|$ trên $Q$ không quá $C A \lVert f \rVert_\infty$. Vì $Tf$ và $F_Q$ khác nhau một hằng số trên $Q$, @eq:hbm-any-constant cho @eq:hbm-singular.
:::

Nhiều chứng minh về BMO có hai phần này. Ở gần hình lập phương ta dùng cận trên $L^2$. Ở xa nó nhân trơn, và ta trừ đi một hằng số.

Cách dựng này tuyến tính theo $f$, nên $T$ là một ánh xạ tuyến tính từ $L^\infty$ vào các lớp của BMO. Với $T = H$, $f = \operatorname{sgn}$ và $Q = [-r, r]$ ta có thể tính các tích phân, và $F_Q(x) = \frac2\pi \log |x| - \frac2\pi \log 2r$. Vậy $H \operatorname{sgn}$ là lớp của $\frac2\pi \log |x|$, phù hợp với @eq:hbm-sgn.

Với $|f| \le 1$, @thm:hbm-john-nirenberg chặn tỉ phần của một hình lập phương $Q$ mà trên đó $|Tf - (Tf)_Q| > \alpha$ bởi $C e^{-c \alpha / A}$, với $c$, $C > 0$ chỉ phụ thuộc vào $n$ và $\delta$. Với $T = H$ điều này gần với @cor:hht-exponential, vốn có một chứng minh khác. Mỗi $f \in \mathrm{BMO}$ là tổng của một hàm bị chặn và của các phép biến đổi Riesz của những hàm bị chặn [@feffermanstein1972].

::: check chk:hbm-singular
1. Vì sao $T(f 1_{Q^*})$ được xác định, dù $Tf$ không được cho bởi một tích phân?
2. Chứng minh dùng điều kiện 3 của @def:hcz-kernel ở đâu, và dùng điều kiện 1 ở đâu?
3. Tìm $H1$, lớp của biến đổi Hilbert của hằng số $1$.
:::
