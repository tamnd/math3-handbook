---
title: Các ứng dụng
source: content/N3-real-analysis/14-stone-weierstrass/06-sw-applications.md
source_hash: "b3460dc7"
translator: agent
reviewed_by: ""
---

Định lý Stone-Weierstrass biến một câu hỏi về tính trù mật thành hai câu hỏi về các điểm. Mục này đưa ra bốn câu trả lời thuộc loại đó.

## Nhiều biến

::: corollary cor:sw-several-variables (Đa thức nhiều biến)
Cho $K$ là một tập con compact của $\mathbb{R}^n$. Mỗi $f \in C(K)$ là giới hạn đều trên $K$ của các đa thức theo $x_1, \dots, x_n$.
:::

::: proof
Các đa thức $n$ biến tạo thành một đại số chứa $1$. Nếu $x \ne y$ trong $K$, thì $x_j \ne y_j$ với một $j$ nào đó, và hàm tọa độ $x_j$ tách $x$ khỏi $y$. Áp dụng @thm:sw-stone-weierstrass.
:::

Cùng lập luận đó dùng được trên tích của hai không gian mêtric compact $K$ và $L$, tích này compact theo @prop:cpt-product-two. Các tổng
$$ \sum_{j=1}^{m} f_j(x) g_j(y) \qquad (f_j \in C(K), \ g_j \in C(L)) $$
tạo thành một đại số trong $C(K \times L)$ chứa $1$. Với $(x, y) \ne (x', y')$, hoặc $x \ne x'$ và tích $(s, t) \mapsto d(s, x) \cdot 1$ tách hai điểm, hoặc $y \ne y'$ và $(s, t) \mapsto 1 \cdot d(t, y)$ tách chúng. Vậy mỗi hàm liên tục hai biến là giới hạn đều của các tổng như vậy. @exr:sw-products dùng điều này để đổi thứ tự lấy tích phân.

## Không gian C(K) khả li

::: corollary cor:sw-separable (Không gian $C(K)$ khả li)
Với mỗi không gian mêtric compact $K$, không gian $C(K)$ khả li.
:::

::: proof
Theo @prop:cpt-separable, không gian $K$ có một tập trù mật đếm được $\{a_1, a_2, \dots\}$. Đặt $\varphi_k(x) = d(x, a_k)$. Cho $A$ là đại số các đa thức theo hữu hạn hàm $\varphi_k$, có hệ số tự do. Nó chứa $1$. Với $x \ne y$, đặt $r = d(x, y)$ và chọn $a_k$ với $d(x, a_k) < r/2$. Khi đó $d(y, a_k) \ge r - d(x, a_k) > r/2$, nên $\varphi_k(x) < \varphi_k(y)$. Theo @thm:sw-stone-weierstrass, $A$ trù mật trong $C(K)$.

Cho $A_{\mathbb{Q}}$ là tập các đa thức theo các $\varphi_k$ với hệ số hữu tỉ. Nó đếm được, vì là hợp đếm được của các tập đếm được. Mỗi phần tử của $A$ là giới hạn đều của các phần tử của $A_{\mathbb{Q}}$, vì ta có thể thay đổi từng hệ số một một lượng nhỏ, và mỗi $\varphi_k$ bị chặn trên $K$. Vậy $A_{\mathbb{Q}}$ trù mật trong $C(K)$.
:::

::: lean cor:sw-separable
:::

Không gian $\ell^\infty$ các dãy bị chặn là không gian $C_b(\mathbb{N})$ các hàm liên tục bị chặn trên $\mathbb{N}$, và nó không khả li (@thm:mtop-linf-not-separable). Tập $\mathbb{N}$ không compact, nên điều này phù hợp với @cor:sw-separable. Với $C[a, b]$ có một chứng minh ngắn hơn: các đa thức với hệ số hữu tỉ trù mật (@ex:mtop-separable-spaces).

## Mômen

Các số $\int_a^b g(x) x^k \, dx$ với $k = 0, 1, 2, \dots$ là các mômen của $g$. Chúng xác định một hàm liên tục.

::: proposition prop:sw-moments (Một hàm liên tục được xác định bởi các mômen của nó)
Cho $g \in C[a, b]$ với $\int_a^b g(x) x^k \, dx = 0$ với mọi $k \ge 0$. Khi đó $g = 0$.
:::

::: proof
Do tính tuyến tính, $\int_a^b g p = 0$ với mỗi đa thức $p$. Chọn các đa thức $p_n$ với $\lVert g - p_n \rVert_\infty \to 0$. Khi đó
$$ \int_a^b g^2 = \int_a^b g (g - p_n) \le (b - a) \lVert g \rVert_\infty \lVert g - p_n \rVert_\infty \to 0 . $$
Vậy $\int_a^b g^2 = 0$. Nếu $g(x_0) \ne 0$ tại một $x_0$ nào đó, hàm liên tục $g^2$ dương tại $x_0$, và tích phân của nó dương theo @prop:ri-positive-integral. Vậy $g = 0$.
:::

## Tổng các hàm mũ

Cho $C[0, \infty]$ là không gian các hàm liên tục $f$ trên $[0, \infty)$ có giới hạn hữu hạn $f(\infty)$ tại $\infty$, với chuẩn $\lVert f \rVert_\infty = \sup_{x \ge 0} |f(x)|$. Phép đổi biến $t = e^{-x}$ biến $[0, \infty)$ lên $(0, 1]$. Với $f \in C[0, \infty]$, đặt $g(t) = f(-\ln t)$ với $0 < t \le 1$ và $g(0) = f(\infty)$. Khi đó $g \in C[0, 1]$, và $\lVert g \rVert_\infty = \lVert f \rVert_\infty$. Các đa thức theo $t$ tương ứng với các tổng hàm mũ
$$ \sum_{k=0}^{n} c_k e^{-kx} . $$
Theo định lý Weierstrass cho $g$, mỗi $f \in C[0, \infty]$ là giới hạn đều trên $[0, \infty)$ của các tổng hàm mũ. @exr:sw-exponentials dùng điều này cho các tích phân $\int_0^\infty f(x) e^{-sx} \, dx$.

Trong mỗi ứng dụng trên, công việc là kiểm tra hai điều kiện về các điểm. Định lý không cho công thức nào cho các hàm xấp xỉ và không cho tốc độ hội tụ nào. Mục tiếp theo tìm xấp xỉ tốt nhất với một bậc cho trước.

::: check chk:sw-applications
1. Chứng minh rằng $\{ (x, y) : x^2 + y^2 \le 1 \}$ compact, và nêu tên một đại số trù mật trong không gian các hàm liên tục trên tập này.
2. Cho $g \in C[0, 1]$ với $\int_0^1 g(x) x^{2k} \, dx = 0$ với mọi $k \ge 0$. Chứng minh rằng $g = 0$.
3. Hàm nào của $C[0, \infty]$ tương ứng với $g(t) = t^2$ trong phép đổi biến $t = e^{-x}$?
:::
