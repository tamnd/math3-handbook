---
title: Định lý Schauder
source: content/N7-functional-analysis/09-compact-fredholm/03-fred-schauder.md
source_hash: "0149dadf"
translator: agent
reviewed_by: ""
---

Mục 9.1 đã thấy rằng điều kiện để giải $f - 3 A f = g$ liên quan tới phương trình thuần nhất với nhân chuyển vị. Trong một không gian Banach, chuyển vị của $T$ là toán tử liên hợp Banach $T' \colon Y^* \to X^*$ của nó, với $(T' g)(x) = g(T x)$ (@def:sptr-banach-adjoint). Mục này chứng minh rằng $T'$ compact khi $T$ compact. Sau đó Mục 9.5 áp dụng lý thuyết các toán tử compact cho cả $T'$ lẫn $T$.

::: example ex:fred-adjoint-a (Toán tử liên hợp của $A$ trên $C[0, 1]$)
Lấy vô hướng thực. Theo @thm:rmk-dual, đối ngẫu của $C[0, 1]$ gồm các độ đo Radon có dấu $\nu$ trên $[0, 1]$, với $\nu(f) = \int f \, d\nu$. Với toán tử $A$ của Mục 9.1,
$$ (A' \nu)(f) = \nu(A f) = \int_0^1 x \, d\nu(x) \cdot \int_0^1 y \, f(y) \, dy . $$
Vậy $A' \nu$ là độ đo có mật độ $c \, y$, trong đó $c = \int_0^1 x \, d\nu(x)$. Toán tử liên hợp $A'$ có hạng $1$, và nó biến các độ đo, chẳng hạn độ đo Dirac $\delta_{1/2}$, thành các độ đo có mật độ liên tục.
:::

::: theorem thm:fred-schauder (Định lý Schauder về toán tử liên hợp)
Cho $X$ và $Y$ là các không gian Banach, và cho $T \in B(X, Y)$. Khi đó $T$ compact khi và chỉ khi $T'$ compact.
:::

::: lean thm:fred-schauder
:::

Đây là **định lý Schauder về toán tử liên hợp**. Chứng minh chiều thuận biến các phiếm hàm trong hình cầu đơn vị của $Y^*$ thành các hàm liên tục trên một không gian mêtric compact, và dùng định lý Arzelà-Ascoli.

::: proof
Cho $T$ compact, và cho $L$ là bao đóng của $T(B_X)$, trong đó $B_X$ là hình cầu đơn vị đóng của $X$. Khi đó $L$ là một không gian mêtric compact, và $\lVert y \rVert \le \lVert T \rVert$ với $y \in L$. Cho $(g_n)$ là một dãy trong hình cầu đơn vị đóng của $Y^*$, và cho $u_n$ là thu hẹp của $g_n$ lên $L$. Khi đó $|u_n(y)| \le \lVert T \rVert$ và $|u_n(y) - u_n(y')| \le \lVert y - y' \rVert$ với $y, y' \in L$. Vậy $\{ u_n \}$ bị chặn và đồng liên tục trong $C(L)$. Theo @thm:asc-arzela-ascoli, áp dụng cho phần thực và phần ảo khi vô hướng phức, một dãy con $(u_{n_k})$ hội tụ đều trên $L$, nên nó là một dãy Cauchy với chuẩn sup trên $L$. Bây giờ
$$ \lVert T' g_{n_k} - T' g_{n_j} \rVert = \sup_{\lVert x \rVert \le 1} | g_{n_k}(T x) - g_{n_j}(T x) | \le \sup_{y \in L} | u_{n_k}(y) - u_{n_j}(y) | . $$
Vậy $(T' g_{n_k})$ là một dãy Cauchy trong không gian Banach $X^*$, và nó hội tụ. Do đó $T'$ compact.

Ngược lại, cho $T'$ compact. Theo phần thứ nhất, $T'' \colon X^{**} \to Y^{**}$ compact. Cho $J_X$ và $J_Y$ là các phép nhúng chính tắc (@def:hahn-bidual). Với $x \in X$ và $g \in Y^*$,
$$ (T'' J_X x)(g) = (J_X x)(T' g) = (T' g)(x) = g(T x) = (J_Y T x)(g) . $$
Vậy $J_Y(T(B_X)) = T''(J_X(B_X))$ nằm trong ảnh của hình cầu đơn vị của $X^{**}$ qua $T''$, và nó hoàn toàn bị chặn. Vì $J_Y$ là một phép đẳng cự (@prop:hahn-bidual-isometry), $T(B_X)$ hoàn toàn bị chặn trong $Y$. Vì $Y$ đầy đủ, bao đóng của nó là compact (@cor:cpt-closed-totally-bounded).
:::

Trên một không gian Hilbert $H$, toán tử liên hợp Hilbert $T^*$ của Chương 8 (@def:sptr-hilbert-adjoint) chính là $T'$ đọc qua định lý Riesz-Fréchet. Cụ thể, $T^* = R^{-1} T' R$, trong đó $R y = \langle y, \cdot \rangle$ là phép đẳng cự từ $H$ lên $H^*$ (@thm:hilb-riesz-frechet). Ánh xạ $R$ là tuyến tính liên hợp, nhưng nó biến các dãy bị chặn thành các dãy bị chặn và các dãy hội tụ thành các dãy hội tụ. Vậy $T$ compact đúng khi $T^*$ compact. Chẳng hạn $V^*$, với $(V^* f)(x) = \int_x^1 f(y) \, dy$, là compact trên $L^2[0, 1]$.

::: check chk:fred-schauder
1. Cho $D$ là toán tử đường chéo trên $c_0$ với các phần tử $1/n$. Tìm $D'$ trên $\ell^1 = c_0^*$. Nó có compact không?
2. Tìm $A' \delta_{1/2}$ với toán tử $A$ của @ex:fred-adjoint-a.
3. Phép dịch phải $S$ trên $\ell^2$ không compact. @thm:fred-schauder nói gì về $S^*$?
:::
