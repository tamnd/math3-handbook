---
title: "Các tích"
source: content/N13-harmonic-analysis/08-hardy-spaces/07-hhs-div-curl.md
source_hash: "a7a653a1"
translator: agent
reviewed_by: ""
---

Nếu $E \in L^p$ và $B \in L^{p'}$ là các trường vectơ trên $\mathbb{R}^n$, thì $E \cdot B = \sum_i E_i B_i$ thuộc $L^1$ theo bất đẳng thức Hölder. Nếu $\operatorname{div} E = 0$ và $B = \nabla v$, thì $E \cdot B = \operatorname{div}(vE)$, và tích phân của nó là $0$ nếu các trường giảm.

Với các trường trong $L^p$ ta hiểu cả hai điều kiện theo nghĩa phân bố. Với $E = (E_1, \dots, E_n)$ và $B = (B_1, \dots, B_n)$ trong $L^1_{\mathrm{loc}}$, điều kiện $\operatorname{div} E = 0$ nghĩa là $\int E \cdot \nabla \psi \, dx = 0$ với mọi $\psi \in C_c^\infty(\mathbb{R}^n)$. Điều kiện $\operatorname{curl} B = 0$ nghĩa là $\int (B_i \, \partial_j \psi - B_j \, \partial_i \psi) \, dx = 0$ với mọi $\psi$ như vậy và mọi $i, j$.

::: theorem thm:hhs-div-curl (Định lý div-curl trong $H^1$) {lean="none: new; Mathlib has no Hardy spaces of functions on the space"}
Cho $n \ge 2$ và $1 < p < \infty$. Cho $E \in L^p(\mathbb{R}^n; \mathbb{C}^n)$ với $\operatorname{div} E = 0$ và $B \in L^{p'}(\mathbb{R}^n; \mathbb{C}^n)$ với $\operatorname{curl} B = 0$ theo nghĩa phân bố. Khi đó $E \cdot B \in H^1(\mathbb{R}^n)$ và
$$ \lVert E \cdot B \rVert_{H^1} \le C \, \lVert E \rVert_p \, \lVert B \rVert_{p'} $$ {#eq:hhs-div-curl}
với $C$ chỉ phụ thuộc vào $n$ và $p$.
:::

Đây là **định lý div-curl trong $H^1$** [@coifmanlions1993]. Theo @thm:hhs-maximal ta phải chặn các trung bình của $E \cdot B$ với hàm trọng trơn. Ta lấy tích phân từng phần. Bất đẳng thức tiếp theo khi đó trả lại một trung bình của $|\nabla v|$ với số mũ nhỏ hơn số mũ mà bất đẳng thức Hölder cần. Vì vậy ta có thể dùng định lý cực đại.

::: lemma lem:hhs-poincare (Bất đẳng thức Sobolev-Poincaré trên một hình cầu) {lean="none: Mathlib has Sobolev inequalities for functions with compact support, but no version with a mean over a ball"}
Cho $1 < r < n$ và $\frac1q = \frac1r - \frac1n$. Có $C$ chỉ phụ thuộc vào $n$ và $r$ với tính chất sau. Cho $D$ là một hình cầu bán kính $t$, cho $v \in C^1$ trên một lân cận của $\overline D$, và cho $v_D$ là trung bình của $v$ trên $D$. Khi đó
$$ \Big( \frac{1}{|D|} \int_D |v - v_D|^q \, dx \Big)^{1/q} \le C \, t \, \Big( \frac{1}{|D|} \int_D |\nabla v|^r \, dx \Big)^{1/r} . $$ {#eq:hhs-poincare}
:::

::: proof
Cho $F = |\nabla v|$ trên $D$ và $F = 0$ ở những nơi khác. Cho $x, y \in D$, $y = x + \rho \theta$ với $|\theta| = 1$. Đoạn từ $x$ tới $y$ nằm trong $D$, nên $|v(y) - v(x)| \le \int_0^\infty F(x + s \theta) \, ds$. Ta lấy trung bình theo $y \in D$ trong tọa độ cực (@thm:cvar-polar), trong đó $\rho < 2t$:
$$ |v(x) - v_D| \le \frac{1}{|D|} \int_0^{2t} \rho^{n-1} \, d\rho \int_{|\theta| = 1} \int_0^\infty F(x + s \theta) \, ds \, d\sigma(\theta) = \frac{2^n}{n \omega_n} \int_{\mathbb{R}^n} \frac{F(w)}{|x - w|^{n-1}} \, dw . $$
Tích phân cuối là $T_1 F(x)$ trong @thm:hip-hls với $a = 1$. Vậy $\lVert (v - v_D) 1_D \rVert_q \le C \lVert F \rVert_r$. Chia cho $|D|^{1/q}$, trong đó $|D|^{-1/q} = |D|^{1/n} |D|^{-1/r} = \omega_n^{1/n} \, t \, |D|^{-1/r}$.
:::

::: proof (Chứng minh của @thm:hhs-div-curl)
*Các số mũ.* Chọn $s$ với
$$ \max \Big( \frac1p, \frac1n \Big) < \frac1s < \min \Big( 1, \frac1p + \frac1n \Big) , \qquad \text{và cho} \quad \frac1r = 1 + \frac1n - \frac1s . $$ {#eq:hhs-exponents}
Một $s$ như vậy tồn tại vì $p > 1$ và $n \ge 2$. Khi đó $1 < s < p$. Từ $\frac1s < 1$ và $\frac1s > \frac1n$ ta được $1 < r < n$, và $\frac1s < \frac1p + \frac1n$ cho $\frac1r > 1 - \frac1p = \frac{1}{p'}$, nên $r < p'$. Hơn nữa $\frac1r - \frac1n = 1 - \frac1s = \frac{1}{s'}$.

*Các trường trơn.* Trước hết cho $E$ và $B$ cũng thuộc $C^\infty$. Khi đó $\operatorname{curl} B = 0$ tại mỗi điểm. Ta dùng @thm:poincare-lemma cho phần thực và phần ảo của $B$, và được $B = \nabla v$ với $v \in C^\infty(\mathbb{R}^n)$. Cho $\Phi \in C_c^\infty(\mathbb{R}^n)$ bằng $0$ ở ngoài hình cầu $B_1(0)$ và có $\int \Phi = 1$. Cố định $x$ và $t > 0$, cho $D$ là hình cầu $B_t(x)$, và cho $c = v_D$. Vì $\operatorname{div} E = 0$, $E \cdot B = \operatorname{div}((v - c) E)$. Ta lấy tích phân từng phần:
$$ (E \cdot B) * \Phi_t(x) = \frac1t \int_D (v(y) - c) \, E(y) \cdot (\nabla \Phi)_t(x - y) \, dy . $$
Vì $|(\nabla \Phi)_t| \le \frac{C}{|D|}$, bất đẳng thức Hölder với $s$ và $s'$ và @lem:hhs-poincare với $q = s'$ cho
$$ |(E \cdot B) * \Phi_t(x)| \le C \Big( \frac{1}{|D|} \int_D |E|^s \Big)^{1/s} \Big( \frac{1}{|D|} \int_D |B|^r \Big)^{1/r} . $$ {#eq:hhs-local}
Do đó $M_\Phi(E \cdot B) \le C \, (M|E|^s)^{1/s} (M|B|^r)^{1/r}$ tại mỗi điểm. Vì $s < p$ và $r < p'$, $M$ bị chặn trên $L^{p/s}$ và trên $L^{p'/r}$ (@prop:ldiff-maximal-lp). Vậy theo bất đẳng thức Hölder
$$ \lVert M_\Phi (E \cdot B) \rVert_1 \le C \, \big\lVert (M|E|^s)^{1/s} \big\rVert_p \, \big\lVert (M|B|^r)^{1/r} \big\rVert_{p'} \le C \, \lVert E \rVert_p \, \lVert B \rVert_{p'} . $$ {#eq:hhs-div-curl-smooth}

*Mọi trường.* Cho $\varphi$ là một hàm làm trơn, $E^k = E * \varphi_{1/k}$ và $B^k = B * \varphi_{1/k}$. Các trường này thuộc $C^\infty$, và theo định nghĩa với $\psi(y) = \varphi_{1/k}(x - y)$ chúng thỏa mãn $\operatorname{div} E^k = 0$ và $\operatorname{curl} B^k = 0$. Theo @prop:lsp-mollify, $E^k \to E$ trong $L^p$ và $B^k \to B$ trong $L^{p'}$. Vậy $E^k \cdot B^k \to E \cdot B$ trong $L^1$, và $(E^k \cdot B^k) * \Phi_t(x) \to (E \cdot B) * \Phi_t(x)$ với mọi $x$ và $t$. Do đó $M_\Phi(E \cdot B) \le \liminf_k M_\Phi(E^k \cdot B^k)$. Theo bổ đề Fatou (@thm:mct-fatou), @eq:hhs-div-curl-smooth cũng đúng với $E$ và $B$. Ở đây vế phải ban đầu lấy với $E^k$ và $B^k$, và chuẩn của chúng không quá $\lVert E \rVert_p$ và $\lVert B \rVert_{p'}$. Bây giờ dùng @thm:hhs-maximal.
:::

## Các định thức

::: corollary cor:hhs-jacobian (Các định thức Jacobi) {lean="none: new; Mathlib has no Hardy spaces of functions on the space"}
Cho $n \ge 2$, và cho $u = (u_1, \dots, u_n)$ với các hàm thực $u_i \in W^{1,n}(\mathbb{R}^n)$. Khi đó $\det Du \in H^1(\mathbb{R}^n)$ và $\lVert \det Du \rVert_{H^1} \le C_n \prod_{i=1}^n \lVert \nabla u_i \rVert_n$.
:::

::: proof
Trước hết cho các $u_i$ cũng thuộc $C^\infty$. Khai triển theo hàng đầu cho $\det Du = E \cdot \nabla u_1$, trong đó $E_j$ là phần bù đại số của $\partial_j u_1$, và $|E| \le C \prod_{i \ge 2} |\nabla u_i|$. Vậy $E \in L^{n/(n-1)}$ theo bất đẳng thức Hölder. Ta khẳng định rằng $\operatorname{div} E = 0$. Tổng $\sum_j \partial_j E_j$ gồm các số hạng
$$ \operatorname{sgn}(\pi) \; \partial_{\pi(1)} \partial_{\pi(i)} u_i \prod_{m \ne 1, i} \partial_{\pi(m)} u_m , \qquad \pi \text{ là một hoán vị}, \; i \ge 2 . $$
Nếu ta đổi chỗ các giá trị $\pi(1)$ và $\pi(i)$, dấu thay đổi, còn phần khác thì không. Vậy các số hạng khử nhau theo từng cặp. Vì $\operatorname{curl} \nabla u_1 = 0$, @thm:hhs-div-curl với $p = \frac{n}{n-1}$ cho khẳng định của hệ quả.

Với mọi $u_i \in W^{1,n}$ ta làm trơn. Các định thức của $u^k = u * \varphi_{1/k}$ dần tới $\det Du$ trong $L^1$, và ta dùng bổ đề Fatou cho $M_\Phi$ như trước.
:::

Với $n = 2$, các trường $E = (\partial_2 u, -\partial_1 u)$ và $B = \nabla v$ có tích $E \cdot B = - \det D(u, v)$.

::: example ex:hhs-determinant (Một tích có cả hai dấu)
Cho $u = x_1 e^{-|x|^2/2}$ và $v = x_2 e^{-|x|^2/2}$ trên mặt phẳng. Khi đó
$$ - E \cdot B = \det D(u, v) = e^{-|x|^2} \big( (1 - x_1^2)(1 - x_2^2) - x_1^2 x_2^2 \big) = (1 - |x|^2) \, e^{-|x|^2} . $$
Định thức dương trong hình tròn đơn vị và âm ở ngoài (@fig:hhs-div-curl). Hai phần có các tích phân $\frac{\pi}{e}$ và $- \frac{\pi}{e}$.
:::

::: figure fig:hhs-div-curl {fig=n13-hhs-div-curl width=0.95}
Các trường của @ex:hhs-determinant. Trái: các đường của trường $E$, tức là các đường mức của $u$, và các đường mức của $v$ (nét đứt). Phải: hướng của $E$ (mũi tên đậm) và của $B$ tại $12$ điểm. Trong hình tròn đơn vị $E \cdot B < 0$, ở ngoài $E \cdot B > 0$. Trên đường tròn đơn vị hai họ đường tiếp xúc với nhau.
:::

Nếu $\det Du \ge 0$ trên một hình cầu, thì $\det Du \cdot \log^+ \det Du$ khả tích trên mỗi hình cầu đồng tâm nhỏ hơn theo @exr:hhs-positive.

::: check chk:hhs-div-curl
1. Chứng minh dùng $n \ge 2$ ở đâu?
2. Cho $n = 2$ và $p = 2$. Những $s$ nào được phép trong @eq:hhs-exponents? Tìm $r$ với $s = \frac43$.
3. Tìm $E$ và $B$ trong $L^2(\mathbb{R}^2; \mathbb{R}^2)$ với $\operatorname{div} E = 0$ và $E \cdot B \notin H^1$.
:::
