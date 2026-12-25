---
title: "Bài tập"
source: content/N12-spectral-theory/01-unbounded-operators/exercises.md
source_hash: "77486551"
translator: agent
reviewed_by: ""
---

::: exercise exr:ubd-one-over-x {level=1}
Cho $g(x) = 1/x$ trên $(0, 1)$, và cho $M_g$ tác động trên $L^2(0, 1)$. Chứng minh rằng $x^s \in D(M_g)$ khi và chỉ khi $s > \frac12$, rằng mọi $f \in L^2(0, 1)$ triệt tiêu trên một khoảng $(0, \delta)$ nào đó nằm trong $D(M_g)$, và rằng $1 \notin D(M_g)$. $D(M_g)$ có là một không gian con đóng không?
:::

::: exercise exr:ubd-c1-not-closed {level=1}
Cho $B u = u'$ trên $D(B) = C^1[0, 1]$, xem như một toán tử trong $L^2(0, 1)$. Cho $u_n(x) = \sqrt{(x - \frac12)^2 + \frac1{n^2}}$. Chứng minh rằng $u_n \to |x - \frac12|$ và $B u_n$ hội tụ trong $L^2(0, 1)$. Suy ra rằng $B$ không đóng. Nó có đóng hóa được không?
:::

::: exercise exr:ubd-graph-norm-h2 {level=1}
Cho $A = -d^2/dx^2$ trên $H^2(\mathbb{R})$, với phép biến đổi và chuẩn của N8. Chứng minh rằng
$$ \frac{16 \pi^4}{1 + 16 \pi^4} \lVert u \rVert_{H^2}^2 \le \lVert u \rVert_A^2 \le 16 \pi^4 \lVert u \rVert_{H^2}^2 $$
với mọi $u \in H^2(\mathbb{R})$, và không hằng số nào trong hai hằng số có thể cải thiện được.
:::

::: exercise exr:ubd-rationals-range {level=1}
Tìm miền giá trị cốt yếu của hàm chỉ thị $\mathbf{1}_{\mathbb{Q}}$ trên $\mathbb{R}$ với độ đo Lebesgue, và phổ của toán tử nhân tương ứng trên $L^2(\mathbb{R})$. Sau đó chứng minh, với mọi $g$ đo được trên một không gian $\sigma$-hữu hạn, rằng mỗi $z$ với $\mu \{ g = z \} > 0$ nằm trong miền giá trị cốt yếu của $g$.
:::

::: exercise exr:ubd-closed-inverse {level=2}
Chứng minh @prop:ubd-closed-inverse. Sau đó chứng minh rằng một toán tử đóng, đơn ánh $A$ có ảnh đóng nhưng không phải toàn bộ $\mathcal{H}$ có một nghịch đảo bị chặn trên $\operatorname{ran} A$, và cho một ví dụ với $\mathcal{H} = \ell^2$.
:::

::: exercise exr:ubd-closed-sum {level=2}
Chứng minh @prop:ubd-closed-sum. Dùng ánh xạ $\Phi(x, y) = (x, y + T x)$ của $\mathcal{H} \oplus \mathcal{H}$, và chứng minh rằng $\Phi$ bị chặn với một nghịch đảo bị chặn và $\Phi(\Gamma(A)) = \Gamma(A + T)$. Cũng chứng minh rằng các chuẩn đồ thị của $A$ và $A + T$ tương đương trên $D(A)$.
:::

::: exercise exr:ubd-closure-cc {level=2}
Cho $A_{00} u = u'$ trên $D(A_{00}) = \{ u \in H^1(0, 1) : u(0) = u(1) = 0 \}$. Chứng minh rằng $A_{00}$ đóng, và rằng nó là bao đóng của $A_c$. Với phần thứ hai, cho $u \in D(A_{00})$, xấp xỉ $u'$ trong $L^2$ bởi các hàm $\varphi_n \in C_c^\infty(0, 1)$ với $\int_0^1 \varphi_n = 0$, rồi lấy tích phân.
:::

::: exercise exr:ubd-boundary-spectrum {level=2}
Với $\alpha \in \mathbb{C}$, cho $A_\alpha u = u'$ trên $D(A_\alpha) = \{ u \in H^1(0, 1) : u(0) = \alpha u(1) \}$, điều kiện của Mục 1.8. Vậy $A_0$ là toán tử của @eq:ubd-four-domains, và $A_1 = A_{per}$. Chứng minh rằng $A_\alpha$ đóng, và với $\alpha \ne 0$
$$ \sigma(A_\alpha) = \{ z \in \mathbb{C} : \alpha e^z = 1 \} = \{ -\log |\alpha| - i \arg \alpha + 2 \pi i k : k \in \mathbb{Z} \} , $$
rằng mỗi điểm của nó là một trị riêng, và tìm $R(z)$ với $\alpha e^z \ne 1$. Phổ thay đổi ra sao khi $\alpha \to 0$ và khi $|\alpha| \to \infty$, và các giới hạn là những toán tử nào có phổ rỗng?
:::

::: exercise exr:ubd-square-domain {level=2}
Cho $D$ là không gian các đa thức trong $L^2(0, 1)$, và cho $A p = e^x p$ trên $D(A) = D$. Chứng minh rằng $A$ có miền xác định trù mật và là đơn ánh, và $D(A^2) = \{ 0 \}$. Chứng minh rằng $A$ đóng hóa được, tìm $\overline{A}$, và so sánh $D(A^2)$ với $D(\overline{A}^2)$.
:::

::: exercise exr:ubd-closable-graph {level=3}
Chứng minh sự tương đương của các phần 1 và 3 của @prop:ubd-closable-criterion mà không dùng dãy. Trước hết chứng minh rằng một không gian con $G$ của $\mathcal{H} \oplus \mathcal{H}$ là đồ thị của một toán tử khi và chỉ khi $G \cap (\{ 0 \} \oplus \mathcal{H}) = \{ 0 \}$. Sau đó so sánh $\overline{\Gamma(A)}$ với đồ thị của một mở rộng đóng.
:::

::: exercise exr:ubd-given-spectrum {level=3}
Cho $K \subset \mathbb{C}$ đóng, có thể rỗng hoặc không bị chặn. Tìm một toán tử đóng $A$ có miền xác định trù mật với $\sigma(A) = K$. Bạn có thể làm cho thêm nữa mọi điểm của một tập con đếm được trù mật của $K$ là một trị riêng không?
:::

::: exercise exr:ubd-resolvent-norm {level=3}
Cho $R(z)$ là giải thức @eq:ubd-volterra-resolvent của $A_0$, và $a = \operatorname{Re} z$.

1. Chứng minh rằng $\lVert R(z) \rVert = \lVert R(a) \rVert$.
2. Tìm $R(a)^*$, và chứng minh rằng một hàm riêng $f$ của $R(a)^* R(a)$ ứng với trị riêng $\mu > 0$ cho $v = R(a)^* R(a) f$ với $v'' = (a^2 - 1/\mu) v$, $v(1) = 0$ và $v'(0) + a v(0) = 0$.
3. Suy ra rằng với $a > 1$, $\lVert R(a) \rVert = (a^2 - \kappa^2)^{-1/2}$, trong đó $\kappa$ là nghiệm dương của $\tanh \kappa = \kappa / a$, và $\lVert R(1) \rVert = 1$. Tính $\lVert R(z) \rVert$ với $\operatorname{Re} z = 2$ và $3$.
4. Chứng minh rằng $\lVert R(a) \rVert \sim e^{a} / (2a)$ khi $a \to \infty$.
:::

::: exercise exr:ubd-wielandt-banach {level=3 source=wielandt1949}
Cho $\mathcal{A}$ là một đại số Banach với đơn vị $1$.

1. Chứng minh rằng $x y - y x = 1$ không có nghiệm $x, y \in \mathcal{A}$, bằng phương pháp của @thm:ubd-wielandt.
2. Suy ra rằng $x y - y x = \lambda 1$ không có nghiệm với $\lambda \ne 0$.
3. Với $\mathcal{A}$ là các ma trận $n \times n$, cho một chứng minh thứ hai bằng vết. Vì sao nó không mở rộng được cho các toán tử bị chặn trên $\ell^2$?
:::

::: exercise exr:ubd-sum-not-closable {level=3}
Cho $h \in L^2(0, 1)$, $h \ne 0$, và cho $N u = u(0) h$ với $u \in H^1(0, 1)$.

1. Chứng minh rằng $|u(0)| \le \delta^{-1/2} \lVert u \rVert + \delta^{1/2} \lVert u' \rVert$ với $0 < \delta \le 1$.
2. Chứng minh rằng $A = A_{max} + N$ trên $H^1(0, 1)$ là đóng.
3. Suy ra rằng $A$ và $B = -A_{max}$ là các toán tử đóng có tổng không đóng hóa được.
:::

::: exercise exr:ubd-von-neumann {level=4 source=vonneumann1929b}
Với $T$ có miền xác định trù mật, cho $D(T^*)$ là tập các $y \in \mathcal{H}$ mà $x \mapsto \langle y, T x \rangle$ bị chặn trên $D(T)$. Đây là miền xác định của toán tử liên hợp của Chương 2.

1. Cho $A = M_x$ trên $L^2(\mathbb{R})$. Chứng minh rằng $D(A^*) = D(A)$.
2. Cho $U$ là unita và $T = U A$ trên $D(T) = D(A)$. Chứng minh rằng $T$ đóng và $D(T^*) = U D(A)$.
3. Von Neumann đã chứng minh rằng với mọi toán tử tự liên hợp không bị chặn $A$, như $M_x$, có một toán tử unita $U$ với $U D(A) \cap D(A) = \{ 0 \}$. Suy ra rằng có một toán tử đóng $T$ có miền xác định trù mật với $D(T) \cap D(T^*) = \{ 0 \}$.
:::

::: exercise exr:ubd-wintner {level=4 source=wintner1947}
Wintner đã cho chứng minh đầu tiên rằng các toán tử bị chặn không thể thỏa hệ thức giao hoán, bằng một lập luận về phổ. Đây là một lập luận như vậy. Cho $P$ và $Q$ là các toán tử bị chặn trên $\mathcal{H}$.

1. Chứng minh rằng nếu $1 - P Q$ khả nghịch thì $1 - Q P$ cũng vậy, với nghịch đảo $1 + Q (1 - P Q)^{-1} P$. Suy ra rằng $\sigma(P Q) \cup \{ 0 \} = \sigma(Q P) \cup \{ 0 \}$.
2. Giả sử $P Q - Q P = c I$ với $c \ne 0$. Chứng minh rằng $\sigma(P Q) = \sigma(Q P) + c$, và dùng việc $\sigma(Q P)$ compact và không rỗng (@thm:sptr-nonempty) để đi tới một mâu thuẫn.
:::

::: exercise exr:ubd-difference-compute {level=2 compute=true}
Dùng `Spectrum` và `ResolventNorm` của `examples/N12/unbounded`.

1. Với $N = 8, 64, 512$ và $\alpha = 1$, tính khoảng cách từ $\lambda_1$ tới $-2 \pi i$, và so sánh nó với $2 \pi^2 / N$.
2. Kiểm tra rằng mọi trị riêng với $\alpha = 0$ đều bằng $N$. Sau đó lấy $\alpha = 10^{-16}$ và $N = 32$, và tìm khoảng cách từ các trị riêng tới $N$.
3. Tính chuẩn của $R(0)$ rời rạc với cùng các $N$, và so sánh khoảng cách của nó tới $2/\pi$ với $1/(N \pi)$.
:::

::: exercise exr:ubd-lean-closable {level=2 lean=true}
Trong Mathlib một toán tử là một `LinearPMap`, viết là `E →ₗ.[ℂ] F`, và `LinearPMap.IsClosable` nói rằng bao đóng của đồ thị là một đồ thị, đó là phần 3 của @prop:ubd-closable-criterion. Phát biểu trong Lean rằng một `f` đóng hóa được có một mở rộng đóng `g` với `f ≤ g`, và chứng minh điều đó với `f.closure`, `LinearPMap.IsClosable.closure_isClosed` và `LinearPMap.le_closure`. Chứng minh chiều đảo với `LinearPMap.IsClosable.leIsClosable`, và so sánh với `LinearPMap.isClosable_iff_exists_closed_extension`.
:::

## Cùng trao đổi

- Toán tử động lượng là $-i \, d/dx$, nhưng trên những hàm nào? Giải thích cho một bạn học vì sao việc chọn miền xác định là một phần của toán tử, dùng bốn đạo hàm của @eq:ubd-four-domains và các phổ của chúng.
- Một toán tử có phổ rỗng có thể có một giải thức rất lớn. Trao đổi xem phổ cho bạn biết gì về $A_0$, và nó che giấu điều gì.
- Các nhà vật lý thường viết $[P, Q] = -i$ và tính toán thoải mái với nó. Trao đổi xem những bước nào của một tính toán như vậy cần miền xác định, và định lý Wielandt buộc phải có chúng ở đâu.
- Dự án: vẽ các đường mức $\lVert (z - D_0)^{-1} \rVert = 10^k$ của các ma trận của Mục 1.8 trong mặt phẳng phức với $N = 16$ và $N = 64$, và so sánh chúng với chuẩn của giải thức của $A_0$.
