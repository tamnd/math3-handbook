---
title: Bài tập
source: content/N7-functional-analysis/08-spectrum/exercises.md
source_hash: "63a7f4e5"
translator: agent
reviewed_by: ""
---

::: exercise exr:sptr-integral-adjoint {level=1}
Cho $k$ liên tục trên $[0, 1]^2$, và cho $(T_k f)(x) = \int_0^1 k(x, y) f(y) \, dy$ trên $L^2[0, 1]$.

1. Chứng minh rằng $T_k^*$ là toán tử tích phân với nhân $\overline{k(y, x)}$.
2. Chứng minh rằng $(V + V^*) f = \langle 1, f \rangle \, 1$ với toán tử Volterra $V$, trong đó $1$ là hàm hằng.
3. Suy ra rằng $2 \operatorname{Re} \langle f, V f \rangle = |\langle 1, f \rangle|^2$, nên $W(V)$ nằm trong nửa mặt phẳng $\operatorname{Re} z \ge 0$.
:::

::: exercise exr:sptr-diagonal {level=1}
Cho $(d_k)$ là một dãy số phức bị chặn, và cho $D x = (d_1 x_1, d_2 x_2, \ldots)$ trên $\ell^2$.

1. Chứng minh rằng $\sigma_p(D) = \{ d_k : k \ge 1 \}$.
2. Chứng minh rằng $\sigma(D)$ là bao đóng của tập này. Với $z$ nằm ngoài bao đóng đó, hãy viết ra $(z - D)^{-1}$.
3. Với $d_k = 1/k$, tìm ba phần của $\sigma(D)$.
:::

::: exercise exr:sptr-isometry {level=1}
Cho $T \in B(H)$ là một phép đẳng cự, $\lVert T x \rVert = \lVert x \rVert$ với mọi $x$.

1. Chứng minh rằng $T^* T = I$, nhờ đẳng thức phân cực.
2. Chứng minh rằng $T T^*$ là phép chiếu trực giao lên không gian con đóng $T(H)$.
3. Chứng minh rằng $T$ unita đúng khi $T(H) = H$.
4. Tìm $\sigma(S^* S)$ và $\sigma(S S^*)$ với phép dịch phải $S$.
:::

::: exercise exr:sptr-shift-other-spaces {level=2}
Cho $L x = (x_2, x_3, \ldots)$ là phép dịch trái trên $\ell^1$ và trên $\ell^\infty$.

1. Trên $\ell^1$, chứng minh rằng $\sigma_p(L) = \mathbb{D}$ và $\sigma(L) = \overline{\mathbb{D}}$.
2. Trên $\ell^\infty$, chứng minh rằng $\sigma_p(L) = \overline{\mathbb{D}}$.
3. Theo @ex:sptr-shift-ell1, phép dịch trái trên $\ell^\infty$ là ánh xạ đối ngẫu của phép dịch phải $S$ trên $\ell^1$. Chứng minh rằng $S$ không có trị riêng nào, và ảnh của $z - S$ không trù mật trong $\ell^1$ với $|z| \le 1$. Hãy dùng một phiếm hàm triệt tiêu trên ảnh.
:::

::: exercise exr:sptr-dual-spectrum {level=2}
Cho $X$ là một không gian Banach phức và $T \in B(X)$. Chứng minh rằng $\sigma(T') = \sigma(T)$. Hãy lấy @thm:sptr-adjoint làm mẫu cho nghịch đảo của $(z - T)'$, và dùng @thm:bop-closed-range cho bao hàm thức còn lại.
:::

::: exercise exr:sptr-multiplication-continuous {level=2}
Cho $g$ liên tục trên $[0, 1]$, và cho $M_g f = g f$ trên $L^2[0, 1]$.

1. Chứng minh rằng $M_g^* = M_{\overline{g}}$, và $\sigma(M_g) = g([0, 1])$.
2. Chứng minh rằng $z$ là một trị riêng của $M_g$ đúng khi tập $\{ g = z \}$ có độ dài dương.
3. Với $g(x) = \min(2x, 1)$, tìm ba phần của $\sigma(M_g)$.
:::

::: exercise exr:sptr-weighted-shift {level=2}
Cho $(a_k)$ là một dãy số dương bị chặn, và cho $Z x = (0, a_1 x_1, a_2 x_2, \ldots)$ trên $\ell^2$.

1. Với $a_k = 1/k$, chứng minh rằng $\lVert Z^n \rVert = 1/n!$, $\sigma(Z) = \{ 0 \}$, và $Z$ không có trị riêng nào. Phần nào của phổ chứa $0$?
2. Với các trọng số $2, 1, 2, 1, \ldots$, tìm $\lVert Z^n \rVert$ và $r(Z)$.
:::

::: exercise exr:sptr-bilateral-shift {level=2}
Cho $\ell^2(\mathbb{Z})$ là không gian Hilbert các dãy hai phía $(x_k)_{k \in \mathbb{Z}}$ với $\sum_k |x_k|^2 < \infty$, và cho $(U x)_k = x_{k-1}$.

1. Chứng minh rằng $U$ unita, và $U^*$ là phép dịch $(U^* x)_k = x_{k+1}$.
2. Chứng minh rằng $\sigma(U)$ nằm trên đường tròn đơn vị. Với $|z| < 1$, hãy viết $z - U = - U (I - z U^*)$.
3. Chứng minh rằng $U$ không có trị riêng nào.
4. Cho $|z| = 1$, và cho $x$ có các tọa độ $z^{-k}/\sqrt{n}$ với $1 \le k \le n$ và $0$ ở những chỗ khác. Tính $\lVert (z - U) x \rVert$, và suy ra rằng $\sigma(U) = \sigma_c(U)$ là đường tròn đơn vị. So sánh với @prop:sptr-shift.
:::

::: exercise exr:sptr-jordan-three {level=2}
Cho $J$ là ma trận $3 \times 3$ có các phần tử $1$ ngay phía trên đường chéo và $0$ ở những chỗ khác.

1. Chứng minh rằng $e^{it} J$ tương đương unita với $J$, và suy ra rằng $W(J)$ là một đĩa đóng tâm $0$.
2. Chứng minh rằng bán kính của đĩa này là trị riêng lớn nhất của $\frac12 (J + J^*)$, và tìm bán kính đó.
:::

::: exercise exr:sptr-products {level=3}
Cho $A, C \in B(X)$ với một không gian Banach phức $X \ne \{0\}$.

1. Cho $I - A C$ có nghịch đảo $E$. Chứng minh rằng $I + C E A$ là nghịch đảo của $I - C A$.
2. Suy ra rằng $\sigma(A C) \cup \{ 0 \} = \sigma(C A) \cup \{ 0 \}$.
3. Chứng minh rằng $A C - C A \ne I$. Giả sử điều ngược lại, và so sánh các điểm có phần thực nhỏ nhất và lớn nhất của tập compact khác rỗng $\sigma(C A)$.
:::

::: exercise exr:sptr-radius-rules {level=3}
Cho $A, C \in B(X)$ với một không gian Banach phức $X$.

1. Chứng minh rằng $r(A C) = r(C A)$, nhờ công thức Gelfand.
2. Cho $A C = C A$. Chứng minh rằng $r(A C) \le r(A) r(C)$ và $r(A + C) \le r(A) + r(C)$. Với tổng, hãy chặn $\lVert (A + C)^n \rVert$ bằng định lý nhị thức.
3. Tìm hai ma trận cỡ $2 \times 2$ là $A$ và $C$ với $r(A) = r(C) = 0$ và $r(A + C) = r(A C) = 1$.
:::

::: exercise exr:sptr-self-adjoint {level=3}
Chứng minh @thm:sptr-self-adjoint. Cho $T$ tự liên hợp, với $a$ và $b$ như ở đó.

1. Cho $z = s + i t$ với $t \ne 0$. Chứng minh rằng $\lVert (z - T) x \rVert \ge |t| \lVert x \rVert$, từ phần ảo của $\langle x, (z - T) x \rangle$.
2. Chứng minh rằng $\lVert (z - T) x \rVert \ge \operatorname{dist}(z, [a, b]) \lVert x \rVert$ với mọi $z \in \mathbb{C}$.
3. Suy ra từ phần 2 và @prop:sptr-kernel-range rằng $z - T$ khả nghịch với $z \notin [a, b]$.
4. Đặt $P = b - T$, nên $\langle x, P x \rangle \ge 0$. Chứng minh rằng $|\langle y, P x \rangle|^2 \le \langle x, P x \rangle \langle y, P y \rangle$. Lấy các vectơ đơn vị $x_n$ với $\langle x_n, P x_n \rangle \to 0$ và $y = P x_n$, và chứng minh rằng $b$ là một trị riêng xấp xỉ. Xử lý $a$ theo cách tương tự.
:::

::: exercise exr:sptr-boundary {level=3}
Chứng minh @prop:sptr-boundary. Cho $z$ là một điểm biên của $\sigma(T)$, và cho $z_n \notin \sigma(T)$ dần tới $z$.

1. Chứng minh rằng $\lVert R(z_n) \rVert \to \infty$.
2. Chọn các vectơ đơn vị $y_n$ với $\lVert R(z_n) y_n \rVert \ge \frac12 \lVert R(z_n) \rVert$, và đặt $x_n = R(z_n) y_n / \lVert R(z_n) y_n \rVert$. Chứng minh rằng $(z - T) x_n \to 0$.
3. Với phép dịch phải $S$ trên $\ell^2$, chứng minh rằng $\lVert (z - S) x \rVert \ge |1 - |z|| \, \lVert x \rVert$. Suy ra rằng biên của $\sigma(S)$ nằm trên đường tròn đơn vị, và $\sigma(S) = \overline{\mathbb{D}}$, vì $0 \in \sigma(S)$.
:::

::: exercise exr:sptr-numerical-range-operators {level=3}
Với một toán tử, $W(T)$ không nhất thiết đóng.

1. Chứng minh rằng $W(M) = (0, 1)$ với toán tử nhân $M$ trên $L^2[0, 1]$. Với $0 < t < 1$, hãy dùng hàm $\sqrt{n} \, \mathbb{1}_I$ với một khoảng $I$ có độ dài $1/n$ và trung điểm $t$.
2. Cho $T = S + S^*$ trên $\ell^2$. Chứng minh rằng $\langle x, T x \rangle = 2 \operatorname{Re} \sum_{k \ge 1} \overline{x_{k+1}} \, x_k$, và $|\langle x, T x \rangle| < 2$ với mỗi vectơ đơn vị $x$.
3. Cho $u$ có các tọa độ $1/\sqrt{n}$ với $k \le n$ và $0$ ở những chỗ khác, và cho $v_k = (-1)^k u_k$. Tìm $\langle u, T u \rangle$ và $\langle v, T v \rangle$. Suy ra rằng $W(T) = (-2, 2)$. Hãy dùng các vectơ đơn vị trên một đường đi từ $u$ tới $v$.
4. Suy ra rằng $-2$ và $2$ nằm trong $\sigma(T)$ nhưng không là trị riêng của $T$.
:::

::: exercise exr:sptr-toeplitz-hausdorff {level=4 source=toeplitz1918}
Cho $H$ là một không gian Hilbert phức và $T \in B(H)$.

1. Chứng minh rằng $W(T)$ lồi [@hausdorff1919]. Lấy các vectơ đơn vị $u$ và $v$, cho $E$ là bao tuyến tính của chúng và $P$ là phép chiếu trực giao lên $E$, rồi áp dụng @exr:cip-numerical-range cho toán tử $P T$ trên $E$.
2. Cho $z$ có khoảng cách $d > 0$ tới bao đóng $\overline{W(T)}$. Chứng minh rằng $\lVert (z - T) x \rVert \ge d \lVert x \rVert$ và $\lVert (\overline{z} - T^*) x \rVert \ge d \lVert x \rVert$.
3. Suy ra rằng $\sigma(T) \subseteq \overline{W(T)}$.
4. Chứng minh rằng $\overline{W(S)} = \overline{\mathbb{D}}$ với phép dịch phải, và $W(S) = \mathbb{D}$.
:::

::: exercise exr:sptr-gelfand-ring {level=4 source=gelfand1941}
Cho $A$ là một đại số Banach phức có đơn vị $1$. Nghĩa là, $A$ là một không gian Banach với một phép nhân song tuyến tính có tính kết hợp sao cho $\lVert a b \rVert \le \lVert a \rVert \lVert b \rVert$ và $\lVert 1 \rVert = 1$. Cho $\sigma(a)$ là tập các $z$ mà $z 1 - a$ không có nghịch đảo trong $A$.

1. Chứng minh rằng $\sigma(a)$ compact và nằm trong đĩa bán kính $\lVert a \rVert$.
2. Chứng minh rằng $\sigma(a)$ khác rỗng và $\max \{ |z| : z \in \sigma(a) \} = \lim_n \lVert a^n \rVert^{1/n}$. Hãy dùng các phiếm hàm $f \in A^*$ thay cho $f(\cdot \, x)$.
3. Cho $A$ là đại số các hàm liên tục trên đường tròn đơn vị với chuẩn max, và cho $B$ là bao đóng trong $A$ của các đa thức theo $z$. Chứng minh rằng phổ của hàm $z$ là đường tròn trong $A$ và là đĩa đóng $\overline{\mathbb{D}}$ trong $B$. Hãy dùng nguyên lý môđun cực đại.
:::

::: exercise exr:sptr-volterra-compute {level=2 compute=true}
Rời rạc hóa $V$ trên $L^2[0, 1]$ tại trung điểm của $N = 800$ ô bằng nhau: cho $V_N$ có các phần tử $h = 1/N$ ở phía dưới đường chéo, $h/2$ trên đường chéo và $0$ ở phía trên đường chéo.

1. Tính $\lVert V_N^n \rVert$ với $n \le 20$ bằng phương pháp lũy thừa cho $(V_N^n)^* V_N^n$, và so sánh nó với cận $1/n!$ của @prop:bop-volterra-powers.
2. Lập bảng các ước lượng $\lVert V_N^n \rVert^{1/n}$ của $r(V)$ bên cạnh $(1/n!)^{1/n}$, và mô tả chúng dần tới $0$ nhanh đến mức nào.
3. Lập bảng $n! \lVert V_N^n \rVert$. Bạn nhận thấy điều gì?
:::

::: exercise exr:sptr-lean {level=2 lean=true}
Trong Mathlib, `spectrum ℂ a` là phổ của một phần tử $a$ của một đại số phức, và `spectrum.nonempty a` nói rằng phổ này khác rỗng với một đại số Banach phức không tầm thường.

1. Phát biểu trong Lean rằng với mỗi $a$ có một $z \in \mathbb{C}$ với `¬ IsUnit (algebraMap ℂ A z - a)`, và chứng minh điều đó bằng `spectrum.nonempty a`.
2. Giả thiết nào của `spectrum.nonempty` ứng với điều kiện $X \ne \{0\}$ của @thm:sptr-nonempty, và giả thiết nào ứng với tính đầy đủ của $X$? Áp dụng kết quả cho $A = B(X)$.
:::

::: lean exr:sptr-lean
:::
