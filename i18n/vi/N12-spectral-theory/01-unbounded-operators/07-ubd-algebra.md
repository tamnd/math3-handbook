---
title: "Nghịch đảo và tổng"
source: content/N12-spectral-theory/01-unbounded-operators/07-ubd-algebra.md
source_hash: "289f8242"
translator: agent
reviewed_by: ""
---

Các toán tử bị chặn trên $\mathcal{H}$ lập thành một đại số. Các toán tử không bị chặn thì không: tổng và tích được định nghĩa trên giao và nghịch ảnh của các miền xác định, theo @eq:ubd-sum-product, và các tập này có thể nhỏ. Mục này gom lại những gì còn đúng.

## Nghịch đảo

::: proposition prop:ubd-closed-inverse (Nghịch đảo của một toán tử đóng)
Cho $A$ đóng và là đơn ánh. Khi đó $A^{-1}$ đóng. Nếu thêm nữa $\operatorname{ran} A = \mathcal{H}$, thì $A^{-1}$ bị chặn.
:::

Chứng minh là @exr:ubd-closed-inverse. Đảo lại, một toán tử có nghịch đảo bị chặn trên toàn bộ $\mathcal{H}$ là đóng. Theo @eq:ubd-volterra-resolvent, $A_0$ là nghịch đảo của toán tử Volterra compact $f \mapsto \int_0^x f$.

## Tổng

::: proposition prop:ubd-closed-sum (Một toán tử đóng cộng một toán tử bị chặn)
Cho $A$ đóng và cho $T$ là một toán tử bị chặn trên $\mathcal{H}$. Khi đó $A + T$, với miền xác định $D(A)$, là đóng. Nếu $A$ đóng hóa được, thì $A + T$ đóng hóa được với bao đóng $\overline{A} + T$.
:::

Chứng minh là @exr:ubd-closed-sum. Các chuẩn đồ thị của $A$ và $A + T$ tương đương trên $D(A)$, và đó là điểm cốt lõi.

Tổng của hai toán tử đóng, đều không bị chặn, không nhất thiết đóng, thậm chí không nhất thiết đóng hóa được (@exr:ubd-sum-not-closable). Khó khăn là $D(A) \cap D(B)$ có thể nhỏ, và $\lVert A x + B x \rVert$ có thể nhỏ trong khi $\lVert A x \rVert$ và $\lVert B x \rVert$ lớn.

## Tích

Tích còn kém tốt hơn tổng, và thứ tự là quan trọng.

::: example ex:ubd-product-closed
Cho $A$ đóng và $T$ bị chặn trên $\mathcal{H}$. Tích $A T$, với $D(A T) = \{ x : T x \in D(A) \}$, là đóng. Cho $x_n \in D(A T)$ với $x_n \to x$ và $A T x_n \to y$. Khi đó $T x_n \to T x$, và $A$ đóng, nên $T x \in D(A)$ và $A T x = y$.
:::

::: example ex:ubd-product-not-closed
Tích theo thứ tự kia không nhất thiết đóng. Cho $T = 0$. Khi đó $T A$ là toán tử không trên $D(A)$, toán tử này không đóng khi $D(A) \ne \mathcal{H}$ trù mật. Và $T A$ thậm chí không nhất thiết đóng hóa được. Cho $A = M_x$ trên $L^2(\mathbb{R})$, cho $e(x) = 1/(1 + |x|)$, cố định $h \ne 0$ và đặt $T f = \langle e, f \rangle h$. Khi đó $T A f = \big( \int e(x) \, x f(x) \, dx \big) h$, một phiếm hàm nhân với $h$. Phiếm hàm này không bị chặn trên $D(M_x)$, vì $x e(x)$ không nằm trong $L^2$, nên $T A$ không đóng hóa được, như ở phần sau @ex:ubd-not-closable.
:::

Các miền xác định có thể sụp xuống. Nếu $B$ là đơn ánh và ảnh của nó chỉ gặp $D(A)$ tại $0$, thì $D(A B) = \{ 0 \}$, ngay cả khi $A$ và $B$ có miền xác định trù mật. @exr:ubd-square-domain dựng một $A$ có miền xác định trù mật với $D(A^2) = \{ 0 \}$. Một ví dụ sâu hơn của von Neumann (@exr:ubd-von-neumann) cho một toán tử đóng $T$ có miền xác định trù mật với $D(T) \cap D(T^*) = \{ 0 \}$, trong đó $T^*$ là toán tử liên hợp của Chương 2.

::: remark rem:ubd-algebra-rules
Các quy tắc còn lại như sau. Tổng và tích có tính kết hợp: $(A + B) + C = A + (B + C)$ và $(A B) C = A (B C)$, với cùng miền xác định ở hai vế. Tổng có tính giao hoán. Luật phân phối chỉ đúng dưới dạng $A (B + C) \supset A B + A C$ và $(B + C) A = B A + C A$. Với $T$ bị chặn trên $\mathcal{H}$ và $z \in \mathbb{C}$, các toán tử $A + T$, $A + z$ và $z A$ có miền xác định $D(A)$.
:::

::: pitfall
Đừng giản ước. $A A^{-1} = I$ chỉ đúng trên $\operatorname{ran} A$, và $A - A$ là toán tử không trên $D(A)$, không phải trên $\mathcal{H}$. Đồng nhất thức $R(z) (z - A) = I$ chỉ đúng trên $D(A)$, còn $(z - A) R(z) = I$ đúng trên toàn bộ $\mathcal{H}$.
:::

::: check chk:ubd-algebra
1. Cho $A$ đóng. Chứng minh rằng $A + 3i$ đóng, không dùng @prop:ubd-closed-sum.
2. $A_{max}$ và $A_{per}$ có là đơn ánh không?
3. Tìm $D(A_0 T)$ và $A_0 T$ với $T = 0$.
:::
