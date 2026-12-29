---
title: "Dưới vi phân xét như toán tử đơn điệu"
source: content/C17-convex-analysis/05-monotone-operators/04-mxmn-subdifferential.md
source_hash: "4b764a48"
translator: agent
reviewed_by: ""
---

Hàm dốc của @ex:mxmn-ramp là dưới vi phân của $f(x) = \frac12 x^2 + \lvert x \rvert$. Phép quay của @sec:mxmn-opening cũng đơn điệu cực đại, và nó không là dưới vi phân của hàm nào. Vậy những toán tử cực đại nào là dưới vi phân, và $\partial f$ có xác định $f$ không? Mục này chứng tỏ rằng $\partial f$ cực đại, rằng giải thức của nó là ánh xạ gần kề của C4, và rằng $\partial f$ xác định $f$ sai khác một hằng số cộng.

## Dưới vi phân là cực đại

Ta dùng $\Gamma_0(H)$ từ @def:lcvf-gamma-zero, và $\partial f$ từ @def:cvsd-subdifferential. Trên $H$, ta đồng nhất $H^*$ với $H$ theo @thm:hilb-riesz-frechet, nên $\partial f \colon H \rightrightarrows H$. Với $\lambda > 0$, ánh xạ gần kề $\operatorname{prox}_{\lambda f}$ và [[moreau-envelope|bao Moreau]] $M_{\lambda f}$ được cho trên $H$ bởi các công thức của @def:prox-operator và @def:prox-moreau-envelope.

::: theorem thm:mxmn-subdifferential (Dưới vi phân là đơn điệu cực đại) {lean="none: Mathlib không có toán tử đơn điệu đa trị trên một không gian Hilbert"}
Cho $f \in \Gamma_0(H)$ và $\lambda > 0$.

1. Với mỗi $y \in H$, hàm $h(x) = f(x) + \lVert x - y \rVert^2/(2\lambda)$ có đúng một điểm cực tiểu $p$. Một điểm $p$ là điểm cực tiểu này khi và chỉ khi $(y - p)/\lambda \in \partial f(p)$.
2. $\partial f$ đơn điệu cực đại, và $J_{\lambda \partial f} = \operatorname{prox}_{\lambda f}$.
3. $M_{\lambda f}$ khả vi Fréchet trên $H$, với $\nabla M_{\lambda f} = (\partial f)_\lambda = (I - \operatorname{prox}_{\lambda f})/\lambda$.
:::

::: proof
(1) Theo @thm:lcvf-affine, có $w \in H$ và $c \in \mathbb{R}$ với $f(x) \ge \langle w, x \rangle + c$ với mọi $x$. Vậy $h(x) \ge c + \langle w, x \rangle + \lVert x - y \rVert^2/(2\lambda)$, và vế phải dần tới $\infty$ khi $\lVert x \rVert \to \infty$. Do đó các tập mức dưới của $h$ bị chặn. Hàm $h$ nằm trong $\Gamma_0(H)$, nên @cor:lcvf-minimizer cho một điểm cực tiểu $p$.

Cho $p$ là một điểm cực tiểu, $x \in \operatorname{dom} f$ và $0 < t < 1$. Tính lồi của $f$ cho
$$ h(p) \le h(p + t(x - p)) \le (1 - t) f(p) + t f(x) + \frac{\lVert p - y \rVert^2 + 2t \langle p - y, x - p \rangle + t^2 \lVert x - p \rVert^2}{2 \lambda} . $$
Trừ đi $h(p)$, chia cho $t$ và cho $t \downarrow 0$: $f(x) \ge f(p) + \langle (y - p)/\lambda, x - p \rangle$. Với $x \notin \operatorname{dom} f$, điều này cũng đúng. Vậy $u = (y - p)/\lambda \in \partial f(p)$. Ngược lại, cho $u = (y - p)/\lambda \in \partial f(p)$. Với mỗi $x$,
$$ h(x) - h(p) \ge \langle u, x - p \rangle + \frac{\lVert x - y \rVert^2 - \lVert p - y \rVert^2}{2 \lambda} = \frac{\lVert x - p \rVert^2}{2 \lambda} , $$
vì $\lVert x - y \rVert^2 - \lVert p - y \rVert^2 = 2 \langle p - y, x - p \rangle + \lVert x - p \rVert^2$. Vậy $p$ là một điểm cực tiểu, và mọi điểm $x$ khác đều có $h(x) > h(p)$.

(2) @sec:mxmn-monotone đã chứng tỏ rằng $\partial f$ đơn điệu. Phần (1) nói rằng $y \in p + \lambda \partial f(p)$ có nghiệm với mỗi $y$. Với $\lambda = 1$, điều này là $\operatorname{ran}(I + \partial f) = H$, nên theo @thm:mxmn-minty, $\partial f$ cực đại. Nghiệm $p$ là $J_{\lambda \partial f} y$ và cũng là $\operatorname{prox}_{\lambda f} y$.

(3) Cho $x, x' \in H$, $p = \operatorname{prox}_{\lambda f} x$ và $g = (x - p)/\lambda$. Khi đó $M_{\lambda f}(x) = f(p) + \lVert p - x \rVert^2/(2\lambda)$ và $M_{\lambda f}(x') \le f(p) + \lVert p - x' \rVert^2/(2\lambda)$. Khai triển $\lVert p - x' \rVert^2 = \lVert p - x \rVert^2 + 2 \langle x - p, x' - x \rangle + \lVert x' - x \rVert^2$ để được
$$ M_{\lambda f}(x') - M_{\lambda f}(x) - \langle g, x' - x \rangle \le \frac{\lVert x' - x \rVert^2}{2 \lambda} . $$
Cho $g' = (x' - p')/\lambda$ với $p' = \operatorname{prox}_{\lambda f} x'$. Cùng cận đó, với $x$ và $x'$ đổi chỗ, cho $M_{\lambda f}(x') - M_{\lambda f}(x) \ge \langle g', x' - x \rangle - \lVert x' - x \rVert^2/(2\lambda)$. Ở đây $g = (\partial f)_\lambda x$ và $g' = (\partial f)_\lambda x'$, nên $\langle g' - g, x' - x \rangle \ge 0$ theo @prop:mxmn-yosida. Do đó
$$ \bigl\lvert M_{\lambda f}(x') - M_{\lambda f}(x) - \langle g, x' - x \rangle \bigr\rvert \le \frac{\lVert x' - x \rVert^2}{2 \lambda} , $$
và đó là tính khả vi Fréchet tại $x$ với gradient $g$.
:::

Với $f(x) = \frac12 x^2 + \lvert x \rvert$, hàm có dưới vi phân là hàm dốc đó, phần (1) yêu cầu $p$ thỏa mãn $y \in (1 + \lambda) p + \lambda \partial \lvert \cdot \rvert (p)$. Vậy $\operatorname{prox}_{\lambda f} y$ là ngưỡng mềm của $y$ ở mức $\lambda$, chia cho $1 + \lambda$.

## Dưới vi phân xác định hàm

::: corollary cor:mxmn-integration (Tích phân các dưới vi phân) {lean="none: Mathlib không có toán tử đơn điệu đa trị trên một không gian Hilbert"}
Cho $f, g \in \Gamma_0(H)$ với $\partial f = \partial g$. Khi đó có $c \in \mathbb{R}$ với $f = g + c$. Nói riêng, $f(x) = +\infty$ khi và chỉ khi $g(x) = +\infty$.
:::

::: proof
Theo @thm:mxmn-subdifferential, $\operatorname{prox}_{\lambda f} = J_{\lambda \partial f} = \operatorname{prox}_{\lambda g}$, nên $\nabla M_{\lambda f} = \nabla M_{\lambda g}$. Cho $\varphi = M_{\lambda f} - M_{\lambda g}$, và cố định $x, y$. Hàm thực $t \mapsto \varphi(x + t(y - x))$ có đạo hàm $0$ trên $[0, 1]$, nên theo định lý giá trị trung bình $\varphi(y) = \varphi(x)$. Do đó $M_{\lambda f} = M_{\lambda g} + c_\lambda$ với một hằng số $c_\lambda$.

Tiếp theo, ta chứng tỏ $M_{\lambda f}(x) \to f(x)$ khi $\lambda \downarrow 0$, với mọi $x$. Giá trị $f(z) + \lVert z - x \rVert^2/(2\lambda)$ tăng khi $\lambda$ giảm, và $z = x$ cho $M_{\lambda f}(x) \le f(x)$. Vậy giới hạn $L$ tồn tại trong $(-\infty, +\infty]$ và $L \le f(x)$. Nếu $L = +\infty$, thì $f(x) = +\infty = L$. Cho $L < \infty$, lấy $w, c$ từ @thm:lcvf-affine, và đặt $p_\lambda = \operatorname{prox}_{\lambda f} x$ và $r_\lambda = \lVert p_\lambda - x \rVert$. Khi đó
$$ L \ge M_{\lambda f}(x) = f(p_\lambda) + \frac{r_\lambda^2}{2 \lambda} \ge c - \lVert w \rVert (\lVert x \rVert + r_\lambda) + \frac{r_\lambda^2}{2 \lambda} . $$
Với $\lambda \le 1$, điều này chặn $r_\lambda$ bởi một số $R$, và khi đó $r_\lambda^2 \le 2 \lambda (L - c + \lVert w \rVert (\lVert x \rVert + R))$. Vậy $p_\lambda \to x$. Tính nửa liên tục dưới cho $f(x) \le \liminf f(p_\lambda) \le L$. Vậy $L = f(x)$, và điều tương tự đúng với $g$.

Miền hữu hiệu của toán tử cực đại $\partial f$ khác rỗng. Lấy $x_0 \in \operatorname{dom} \partial f = \operatorname{dom} \partial g$. Khi đó $f(x_0)$ và $g(x_0)$ hữu hạn, và $c_\lambda = M_{\lambda f}(x_0) - M_{\lambda g}(x_0) \to f(x_0) - g(x_0) = c$. Cho $\lambda \downarrow 0$ trong $M_{\lambda f}(x) = M_{\lambda g}(x) + c_\lambda$. Điều này cho $f(x) = g(x) + c$ với mọi $x$, trong đó cả hai vế có thể bằng $+\infty$.
:::

Không thể bỏ tính nửa liên tục dưới. Trên $\mathbb{R}$, cho $f$ bằng $0$ trên $(0, 1)$ và bằng $+\infty$ ở những nơi khác. Cho $g$ bằng $0$ trên $(0, 1)$, $g(0) = 1$, và bằng $+\infty$ ở những nơi khác. Cả hai đều chính thường và lồi, và không hàm nào nửa liên tục dưới. Cả hai đều có $\partial f(x) = \partial g(x) = \{ 0 \}$ với $x \in (0, 1)$. Tại $0$, một $u \in \partial g(0)$ sẽ cần $0 \ge 1 + u y$ với mọi $y \in (0, 1)$, và điều này không còn đúng khi $y \downarrow 0$. Vậy $\partial g(0) = \emptyset = \partial f(0)$, và hai toán tử bằng nhau. Nhưng $f(0) - g(0) = +\infty$, còn $f - g = 0$ trên $(0, 1)$.

## Không gian Banach

Cho $X$ là một không gian Banach thực với không gian đối ngẫu $X^*$ và phép ghép cặp $\langle x, x^* \rangle$. Một toán tử $T \colon X \rightrightarrows X^*$ là *đơn điệu* khi $\langle x - y, x^* - y^* \rangle \ge 0$ với $x^* \in T x$ và $y^* \in T y$. Nó là *đơn điệu tuần hoàn* khi
$$ \langle x_0 - x_1, x_0^* \rangle + \langle x_1 - x_2, x_1^* \rangle + \dots + \langle x_n - x_0, x_n^* \rangle \ge 0 \qquad \text{khi } x_i^* \in T x_i . $$
Đơn điệu cực đại và đơn điệu tuần hoàn cực đại có nghĩa là không có đồ thị lớn hơn nào cùng loại. Các dưới vi phân là đơn điệu tuần hoàn: cộng các bất đẳng thức $f(x_{i+1}) \ge f(x_i) + \langle x_{i+1} - x_i, x_i^* \rangle$ dọc theo chu trình. Trong một không gian Banach, ta không có định lý Minty ở cùng dạng đó, và chứng minh tính cực đại khó hơn. Ta phát biểu kết quả mà không chứng minh.

::: theorem thm:mxmn-rockafellar (Các định lý Rockafellar, chỉ phát biểu) {lean="none: chỉ phát biểu, không chứng minh"}
Cho $X$ là một không gian Banach thực, và cho $f$ là một hàm chính thường, lồi và nửa liên tục dưới trên $X$.

1. $\partial f$ là một toán tử đơn điệu cực đại từ $X$ vào $X^*$.
2. Một toán tử $T \colon X \rightrightarrows X^*$ bằng $\partial f$ với một hàm $f$ chính thường, lồi và nửa liên tục dưới nào đó khi và chỉ khi $T$ đơn điệu tuần hoàn cực đại. Khi đó $T$ xác định $f$ sai khác một hằng số cộng.

Định lý này được phát biểu theo Rockafellar [@rockafellar1970b, Theorems A and B], và nó không được chứng minh ở đây.
:::

Bài báo giải thích rằng các chứng minh trong một bài báo trước đó có một lỗ hổng, và nó đưa ra các chứng minh đầy đủ.

## Các toán tử tuyến tính

::: proposition prop:mxmn-linear (Các ma trận đơn điệu) {lean="none: Mathlib không có toán tử đơn điệu đa trị trên một không gian Hilbert"}
Cho $M$ là một ma trận thực $n \times n$ với $\langle M x, x \rangle \ge 0$ với mọi $x \in \mathbb{R}^n$.

1. $M$ đơn điệu cực đại.
2. $M = \partial f$ với một $f \in \Gamma_0(\mathbb{R}^n)$ nào đó khi và chỉ khi $M$ đối xứng. Khi đó $f(x) = f(0) + \frac12 \langle M x, x \rangle$.
:::

::: proof
(1) Vì $M$ tuyến tính, $\langle M x - M y, x - y \rangle = \langle M(x - y), x - y \rangle \ge 0$. Vậy $M$ đơn điệu. Nếu $(I + M) x = 0$, thì $0 = \lVert x \rVert^2 + \langle M x, x \rangle \ge \lVert x \rVert^2$, nên $x = 0$. Do đó $I + M$ khả nghịch, miền giá trị của nó là $\mathbb{R}^n$, và ta áp dụng được @thm:mxmn-minty.

(2) Cho $M$ đối xứng và $f(x) = \frac12 \langle M x, x \rangle$. Tính đối xứng cho $f(y) - f(x) - \langle M x, y - x \rangle = \frac12 \langle M(y - x), y - x \rangle \ge 0$. Vậy $f$ lồi, và $M x \in \partial f(x)$ với mỗi $x$. Đồ thị đơn điệu của $\partial f$ chứa đồ thị cực đại của $M$, nên hai đồ thị bằng nhau.

Ngược lại, cho $M = \partial f$ với $f \in \Gamma_0(\mathbb{R}^n)$. Khi đó $\operatorname{dom} \partial f = \mathbb{R}^n$, nên $f$ hữu hạn. Cố định $x$, đặt $\varphi(t) = f(t x)$ và $q = \langle M x, x \rangle$. Bất đẳng thức dưới gradient tại $t x$ và tại $s x$ cho, với $s > t$,
$$ (s - t) t q \le \varphi(s) - \varphi(t) \le (s - t) s q . $$
Chia $[0, 1]$ thành $N$ phần bằng nhau và cộng lại: $q \sum_{k = 0}^{N - 1} k/N^2 \le \varphi(1) - \varphi(0) \le q \sum_{k = 1}^{N} k / N^2$. Khi $N \to \infty$, cả hai tổng dần tới $q/2$. Vậy $f(x) = f(0) + \frac12 \langle M x, x \rangle = f(0) + \frac12 \langle M_s x, x \rangle$ với $M_s = \frac12 (M + M^{\mathsf T})$. Theo nửa thứ nhất, $\partial f(x) = \{ M_s x \}$. Do đó $M x = M_s x$ với mọi $x$, và $M = M^{\mathsf T}$.
:::

Phép quay $A(x_1, x_2) = (-x_2, x_1)$ đơn điệu, cực đại và không đối xứng. Vậy nó không là dưới vi phân của hàm nào trong $\Gamma_0(\mathbb{R}^2)$. Nó cũng không đơn điệu tuần hoàn: chu trình $x_0 = (1, 0)$, $x_1 = (0, 1)$, $x_2 = (-1, 0)$ cho tổng $-1 - 1 + 0 = -2 < 0$.

::: check chk:mxmn-subdifferential
1. Tính $M_{\lambda f}$ với $f = \lvert \cdot \rvert$ trên $\mathbb{R}$. Kiểm tra rằng đạo hàm của nó là $A_\lambda$ của @ex:mxmn-yosida-sign.
2. Ma trận với các hàng $(1, 1)$ và $(0, 1)$ có đơn điệu không? Nó có là một dưới vi phân không?
3. Cho $C, D$ khác rỗng, đóng và lồi với $N_C = N_D$. @cor:mxmn-integration cho điều gì?
:::
