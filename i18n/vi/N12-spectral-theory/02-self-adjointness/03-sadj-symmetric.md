---
title: "Toán tử đối xứng và toán tử tự liên hợp"
source: content/N12-spectral-theory/02-self-adjointness/03-sadj-symmetric.md
source_hash: "cf1d6af5"
translator: agent
reviewed_by: ""
---

Với một toán tử bị chặn, $\langle y, A x \rangle = \langle A y, x \rangle$ với mọi $x, y$ cũng chính là $A = A^*$. Khi có miền xác định, hai điều kiện này khác nhau, và sự khác nhau đó là chủ đề của chương này.

::: definition def:sadj-symmetric (Toán tử đối xứng)
Một toán tử $A$ có miền xác định trù mật là một **toán tử đối xứng** nếu $\langle y, A x \rangle = \langle A y, x \rangle$ với mọi $x, y \in D(A)$, tức là nếu $A \subset A^*$.
:::

::: definition def:sadj-self-adjoint (Toán tử tự liên hợp)
Một toán tử $A$ có miền xác định trù mật là [[self-adjoint-operator|tự liên hợp]] nếu $A = A^*$, tức là nếu $A$ đối xứng và $D(A^*) = D(A)$.
:::

Một toán tử tự liên hợp là đóng, vì $A^*$ là đóng (@prop:sadj-adjoint-graph). Một toán tử đối xứng $A$ có miền xác định $D(A^*) \supset D(A)$ trù mật, nên nó đóng hóa được theo @thm:sadj-closable, và $\bar A = A^{**} \subset A^*$ vì $A \subset A^*$ cho $A^{**} \subset A^*$. Cùng với $(\bar A)^* = A^*$, điều này đọc là
$$ A \subset \bar A \subset A^* = (\bar A)^* , $$ {#eq:sadj-symmetric-chain}
nên $\bar A$ cũng đối xứng. Các toán tử đáng quan tâm nằm giữa $\bar A$ và $A^*$.

::: definition def:sadj-essentially-self-adjoint (Tính tự liên hợp cốt yếu)
Một toán tử đối xứng $A$ là **tự liên hợp cốt yếu** nếu bao đóng $\bar A$ của nó là tự liên hợp.
:::

Theo định lý Hellinger-Toeplitz (@thm:omap-hellinger-toeplitz), một toán tử đối xứng với $D(A) = \mathcal{H}$ là bị chặn. Vậy một toán tử tự liên hợp không bị chặn luôn có một miền xác định nhỏ hơn, và việc chọn miền xác định là một phần của bài toán. Một toán tử đối xứng không thể được mở rộng tùy ý, và một toán tử tự liên hợp thì hoàn toàn không thể được mở rộng.

::: proposition prop:sadj-maximal (Toán tử tự liên hợp là tối đại)
Cho $A$ tự liên hợp và $B$ đối xứng với $A \subset B$. Khi đó $A = B$.
:::

Chứng minh là @exr:sadj-maximal: quy tắc đầu tiên của @sec:sadj-adjoint kẹp $B$ giữa $A$ và $A^*$.

::: example ex:sadj-momentum-theta (Động lượng với một điều kiện pha)
Cho $A_\theta$ là $-i \frac{d}{dx}$ trên @eq:sadj-momentum-theta. Khi đó $A_\theta$ là tự liên hợp. Từ $A_c \subset A_\theta \subset A_{\max}$ và @ex:sadj-momentum-adjoint, $A_\theta^* \subset A_c^* = A_{\max}$. Vậy mọi $v \in D(A_\theta^*)$ nằm trong $H^1(0, 1)$ với $A_\theta^* v = -i v'$, và với $u \in D(A_\theta)$, tích phân từng phần cho
$$ 0 = \langle v, A_\theta u \rangle - \langle -i v', u \rangle = -i \big( \overline{v(1)} u(1) - \overline{v(0)} u(0) \big) = -i \, u(0) \big( \overline{v(1)} e^{i\theta} - \overline{v(0)} \big) . $$
Hàm $u(x) = 1 + (e^{i\theta} - 1) x$ nằm trong $D(A_\theta)$ và có $u(0) = 1$. Do đó $\overline{v(1)} e^{i\theta} = \overline{v(0)}$, tức là $v(1) = e^{i\theta} v(0)$, và $v \in D(A_\theta)$. Toán tử cực tiểu $A_c$ đối xứng và không tự liên hợp cốt yếu. Bao đóng của nó nằm trong mọi $A_\theta$, vì $A_\theta$ là đóng. Nếu $\bar A_c$ tự liên hợp, @prop:sadj-maximal sẽ cho $\bar A_c = A_\theta$ với mọi $\theta$, nhưng các toán tử $A_\theta$ có các trị riêng khác nhau.
:::

## Tiêu chuẩn cơ bản

Phép thử tính tự liên hợp so sánh $A$ với các số $\pm i$. Nó dựa trên một đồng nhất thức. Cho $A$ đối xứng, $x \in D(A)$ và $z = a + i b$ với $a, b$ thực. Số $t = \langle x, (A - a) x \rangle$ là thực, nên các số hạng chéo trong $\lVert (A - a) x - i b x \rVert^2$ là $-i b \, \bar t + i b \, t = 0$, và
$$ \lVert (A - z) x \rVert^2 = \lVert (A - a) x \rVert^2 + b^2 \lVert x \rVert^2 \ge b^2 \lVert x \rVert^2 . $$ {#eq:sadj-norm-identity}
Với $z = \pm i$, đây là $\lVert (A \pm i) x \rVert^2 = \lVert A x \rVert^2 + \lVert x \rVert^2$. Có hai hệ quả: với $b \ne 0$, toán tử $A - z$ là đơn ánh, và nếu $A$ đóng thì $\operatorname{ran}(A - z)$ đóng. Thật vậy, nếu $(A - z) x_n \to y$, thì $(x_n)$ là một dãy Cauchy theo @eq:sadj-norm-identity, $(A x_n)$ cũng vậy, và vì $A$ đóng nên giới hạn $x$ nằm trong $D(A)$ với $(A - z) x = y$.

::: theorem thm:sadj-basic-criterion (Tiêu chuẩn cơ bản)
Cho $A$ đối xứng. Các điều sau tương đương.

1. $A$ là tự liên hợp.
2. $A$ là đóng, và $\ker(A^* - i) = \ker(A^* + i) = 0$.
3. $\operatorname{ran}(A + i) = \operatorname{ran}(A - i) = \mathcal{H}$.
:::

::: proof
1 kéo theo 2. $A = A^*$ là đóng. Nếu $A^* y = i y$, thì $y \in D(A)$ và $i \lVert y \rVert^2 = \langle y, A y \rangle$, là số thực vì $A$ đối xứng. Vậy $y = 0$, và theo cùng cách $\ker(A^* + i) = 0$.

2 kéo theo 3. Theo @prop:sadj-sum-product, $(A - i)^* = A^* + i$, và theo @prop:sadj-kernel-range, $\operatorname{ran}(A - i)^\perp = \ker(A^* + i) = 0$. Vậy $\operatorname{ran}(A - i)$ trù mật, và nó đóng theo @eq:sadj-norm-identity vì $A$ đóng. Do đó $\operatorname{ran}(A - i) = \mathcal{H}$, và theo cùng cách $\operatorname{ran}(A + i) = \mathcal{H}$.

3 kéo theo 1. Vì $A \subset A^*$, ta phải chỉ ra $D(A^*) \subset D(A)$. Cho $y \in D(A^*)$. Vì $\operatorname{ran}(A - i) = \mathcal{H}$, có $x \in D(A)$ với $(A - i) x = (A^* - i) y$. Vì $A^* x = A x$, điều này cho $(A^* - i)(y - x) = 0$. Nhưng $\ker(A^* - i) = \operatorname{ran}(A + i)^\perp = 0$, nên $y = x \in D(A)$.
:::

Bước từ 3 sang 1 chỉ dùng việc $A$ đối xứng. @fig:sadj-criterion cho thấy điều gì có thể không ổn: với $A$ đối xứng đóng, ảnh của $A \pm i$ là các không gian con đóng, và các phần bù trực giao của chúng là hạt nhân của $A^* \mp i$.

::: figure fig:sadj-criterion {fig=n12-sadj-criterion width=0.85}
Với $A$ đối xứng đóng, ảnh của $A + i$ và của $A - i$ là các không gian con đóng của $\mathcal{H}$. Các phần bù trực giao của chúng là $\ker(A^* - i)$ và $\ker(A^* + i)$. Toán tử là tự liên hợp đúng khi cả hai phần bù là $0$.
:::

::: corollary cor:sadj-essential-criterion (Tiêu chuẩn cho tính tự liên hợp cốt yếu)
Cho $A$ đối xứng. Khi đó $A$ là tự liên hợp cốt yếu khi và chỉ khi $\ker(A^* - i) = \ker(A^* + i) = 0$, khi và chỉ khi $\operatorname{ran}(A + i)$ và $\operatorname{ran}(A - i)$ trù mật. Một toán tử tự liên hợp cốt yếu có đúng một mở rộng tự liên hợp, là bao đóng của nó.
:::

::: proof
Áp dụng @thm:sadj-basic-criterion cho toán tử đối xứng đóng $\bar A$, có toán tử liên hợp là $A^*$ theo @thm:sadj-closable. Với $x \in D(\bar A)$, chọn $x_n \in D(A)$ với $x_n \to x$ và $A x_n \to \bar A x$. Khi đó $(A \pm i) x_n \to (\bar A \pm i) x$. Vậy $\operatorname{ran}(\bar A \pm i)$ nằm trong bao đóng của $\operatorname{ran}(A \pm i)$, và nó đóng và chứa $\operatorname{ran}(A \pm i)$. Do đó $\operatorname{ran}(\bar A \pm i)$ là bao đóng của $\operatorname{ran}(A \pm i)$, và @prop:sadj-kernel-range cho các hạt nhân.

Nếu $B$ là một mở rộng tự liên hợp của $A$, thì $B$ đóng, nên $\bar A \subset B$, và $B = \bar A$ theo @prop:sadj-maximal.
:::

Vậy để chứng minh một toán tử là tự liên hợp cốt yếu, chỉ cần chỉ ra rằng các phương trình $A^* u = \pm i u$ không có nghiệm $u \ne 0$. Với $A_c$ trên $(0, 1)$, cả hai phương trình có nghiệm trong $L^2(0, 1)$ (@ex:sadj-momentum-indices), và đây là lý do $A_c$ có nhiều mở rộng.

## Phổ của một toán tử tự liên hợp

::: proposition prop:sadj-resolvent-bound (Phổ là thực)
Cho $A$ tự liên hợp. Khi đó $\sigma(A) \subset \mathbb{R}$, và với $z = a + i b$ với $b \ne 0$, $\lVert R(z) \rVert \le \frac{1}{|b|} = \frac{1}{|\operatorname{Im} z|}$.
:::

::: proof
Toán tử $A' = b^{-1}(A - a)$ là tự liên hợp theo @prop:sadj-sum-product. Theo @thm:sadj-basic-criterion, $\operatorname{ran}(A' \mp i) = \mathcal{H}$, nên $A - z = b (A' - i)$ đưa $D(A)$ lên $\mathcal{H}$. Nó là đơn ánh theo @eq:sadj-norm-identity, và nghịch đảo của nó có chuẩn không quá $\frac{1}{|b|}$ theo cùng đồng nhất thức đó. Vậy $z \in \rho(A)$ (@def:ubd-spectrum), và $R(z) = -(A - z)^{-1}$ có cận đã nêu.
:::

Cận này là tối ưu: với $M_x$ trên $L^2(\mathbb{R})$, $R(z)$ là phép nhân với $\frac{1}{z - x}$, có cận trên đúng của môđun là $\frac{1}{|b|}$, đạt được tại $x = a$.

::: check chk:sadj-symmetric
1. Chứng minh rằng $\lVert (A + i) x \rVert = \lVert (A - i) x \rVert$ với $A$ đối xứng và $x \in D(A)$.
2. Dùng cơ sở riêng của @sec:sadj-opening để tìm $\lVert R(z) \rVert$ cho $A_\theta$ với $\theta = 0$ và $z = \pi + i$. So sánh với cận của @prop:sadj-resolvent-bound.
:::
