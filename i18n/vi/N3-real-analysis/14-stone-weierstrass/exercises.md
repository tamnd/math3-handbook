---
title: Bài tập
source: content/N3-real-analysis/14-stone-weierstrass/exercises.md
source_hash: "739a84db"
translator: agent
reviewed_by: ""
---

::: exercise exr:sw-separate {level=1}
Với mỗi tập dưới đây, hãy xác định nó có phải là một đại số hàm không, nó có tách điểm không, và nó có không triệt tiêu tại điểm nào không.

1. Các đa thức theo $x^2$ trên $[-1, 2]$.
2. Các đa thức theo $\sin x$, có hệ số tự do, trên $[0, \pi]$ và trên $[-\frac\pi2, \frac\pi2]$.
3. Các hàm $f \in C[0, 1]$ với $f(\frac12) = 0$.
4. Các hàm $f(x, y) = g(x)$ trên hình vuông $[0, 1]^2$, với $g \in C[0, 1]$.
:::

::: exercise exr:sw-chebyshev-small {level=1}
1. Tính $T_4$ và $T_5$ bằng @eq:sw-chebyshev-recurrence, và liệt kê các nghiệm và các điểm cực trị của $T_4$.
2. Chứng minh rằng $T_m(T_n(x)) = T_{mn}(x)$ với $x \in [-1, 1]$.
3. Chứng minh rằng $T_n(1) = 1$ và $T_n(-x) = (-1)^n T_n(x)$.
:::

::: exercise exr:sw-square-root-line {level=1}
1. Tìm xấp xỉ tốt nhất bậc $0$ của $\sqrt x$ trên $[0, 1]$.
2. Chứng minh rằng xấp xỉ tốt nhất bậc $1$ của $\sqrt x$ trên $[0, 1]$ là $x + \frac18$, với sai số $\frac18$. Chỉ ra ba điểm dao động đều.
:::

::: exercise exr:sw-even {level=2}
1. Chứng minh rằng các đa thức chẵn trù mật trong $C[0, 1]$ nhưng không trù mật trong $C[-1, 1]$.
2. Chứng minh rằng bao đóng của chúng trong $C[-1, 1]$ là tập các hàm chẵn trong $C[-1, 1]$.
3. Đại số sinh bởi $x^3$ xấp xỉ được những hàm nào trên $[-1, 1]$? Còn đại số sinh bởi $x^3$ và $1$ thì sao?
:::

::: exercise exr:sw-landau-constants {level=2}
Đặt $I_n = \int_{-1}^{1} (1 - t^2)^n \, dt$, sao cho $c_n = 1/I_n$ trong @eq:sw-landau.

1. Tích phân từng phần để chứng minh $I_n = \frac{2n}{2n + 1} I_{n-1}$, và suy ra $I_n = \dfrac{2 \cdot 4^n (n!)^2}{(2n + 1)!}$.
2. Tính $c_1$, $c_2$ và $c_3$, và kiểm tra rằng $c_n < \sqrt n$.
3. Tính đa thức Landau $P_1$ của @thm:sw-weierstrass cho $f(x) = \sin \pi x$.
:::

::: exercise exr:sw-exponentials {level=2}
Dùng không gian $C[0, \infty]$ và phép đổi biến $t = e^{-x}$ của @sec:sw-applications.

1. Chứng minh rằng các tổng $\sum_{k=1}^{n} c_k e^{-kx}$ trù mật trong không gian con gồm các $f \in C[0, \infty]$ với $f(\infty) = 0$.
2. Cho $f \in C[0, \infty]$ với $\int_0^\infty f(x) e^{-kx} \, dx = 0$ với mọi $k \ge 1$. Chứng minh rằng $f = 0$.
3. Hàm $\sin x$ có phải là giới hạn đều trên $[0, \infty)$ của các tổng $\sum_{k=0}^{n} c_k e^{-kx}$ không?
:::

::: exercise exr:sw-vanishing-point {level=2}
Cho $A$ là một đại số con của $C(K)$ tách điểm, và giả sử mọi hàm của $A$ triệt tiêu tại một điểm $x_0$, và với mỗi $x \ne x_0$ có một $f \in A$ với $f(x) \ne 0$.

1. Chứng minh rằng $A + \mathbb{R} = \{ f + c : f \in A, \ c \in \mathbb{R} \}$ là một đại số thỏa mãn các điều kiện của @thm:sw-stone-weierstrass.
2. Suy ra rằng bao đóng của $A$ là $\{ f \in C(K) : f(x_0) = 0 \}$.
3. Áp dụng điều này cho các đa thức không có hệ số tự do trên $[0, 1]$.
:::

::: exercise exr:sw-cosines {level=2}
1. Chứng minh rằng $\cos k\theta = T_k(\cos\theta)$.
2. Chứng minh theo hai cách rằng mỗi $f \in C[0, \pi]$ là giới hạn đều của các tổng $\sum_{k=0}^{n} a_k \cos k\theta$: bằng @thm:sw-stone-weierstrass, và bằng phần 1 cùng định lý Weierstrass trên $[-1, 1]$.
3. Các tổng $\sum_{k=1}^{n} b_k \sin k\theta$ có trù mật trong $C[0, \pi]$ không?
:::

::: exercise exr:sw-abs-best {level=2}
1. Chứng minh rằng $x^2 + \frac18$ là xấp xỉ tốt nhất bậc $2$ của $|x|$ trên $[-1, 1]$. Chỉ ra các điểm dao động đều.
2. Chứng minh rằng nó cũng là xấp xỉ tốt nhất bậc $3$.
3. Chứng minh rằng với một hàm chẵn $f$ trên $[-1, 1]$, xấp xỉ tốt nhất bậc $n$ là chẵn. Dùng @exr:sw-unique.
:::

::: exercise exr:sw-abs-weierstrass {level=2}
Hãy đưa ra một chứng minh thứ hai của @prop:sw-square-root từ định lý Weierstrass. Chọn các đa thức $q_n$ với $\lVert |t| - q_n \rVert_{[-1, 1]} \to 0$, thay $q_n$ bằng $q_n - q_n(0)$, và dùng $q_n(f/M)$ với $M = \lVert f \rVert_\infty$. Vì sao cần bước $q_n - q_n(0)$?
:::

::: exercise exr:sw-injective {level=3}
Cho $K$ là một không gian mêtric compact, và cho $g \colon K \to \mathbb{R}^n$ liên tục và đơn ánh, với các thành phần $g_1, \dots, g_n$.

1. Chứng minh rằng các đa thức theo $g_1, \dots, g_n$ trù mật trong $C(K)$.
2. Chứng minh rằng $g(K)$ compact, và mỗi $f \in C(K)$ có dạng $F \circ g$ với $F \in C(g(K))$. Suy ra phần 1 từ @cor:sw-several-variables.
3. Chứng minh rằng mỗi $f \in C(K)$ là giới hạn đều của các đa thức theo một hàm $g_1$ khi $g_1$ đơn ánh. Tìm một hàm như vậy trên đường tròn đơn vị, hoặc chứng minh rằng không có hàm nào như vậy.
:::

::: exercise exr:sw-products {level=3}
Cho $K$ và $L$ là các không gian mêtric compact.

1. Chứng minh rằng các tổng $\sum_{j=1}^{m} f_j(x) g_j(y)$ với $f_j \in C(K)$ và $g_j \in C(L)$ trù mật trong $C(K \times L)$, bằng cách bổ sung các chi tiết của @sec:sw-applications.
2. Cho $F$ liên tục trên $[a, b] \times [c, d]$. Chứng minh rằng
$$ \int_a^b \Big( \int_c^d F(x, y) \, dy \Big) dx = \int_c^d \Big( \int_a^b F(x, y) \, dx \Big) dy . $$
Trước hết kiểm tra nó với $F(x, y) = f(x) g(y)$, rồi chuyển qua giới hạn. Trên đường đi, chứng minh rằng cả hai tích phân bên trong là các hàm liên tục.
:::

::: exercise exr:sw-unique {level=3}
Cho $f \in C[a, b]$ và $n \ge 0$.

1. Chứng minh rằng các xấp xỉ tốt nhất bậc $n$ của $f$ tạo thành một tập lồi.
2. Cho $p$ và $q$ là các xấp xỉ tốt nhất, và đặt $r = \frac12 (p + q)$. Áp dụng @thm:sw-equioscillation cho $r$, và chứng minh rằng $p$ và $q$ trùng nhau tại $n + 2$ điểm. Suy ra rằng xấp xỉ tốt nhất là duy nhất.
3. Chứng minh rằng ánh xạ $f \mapsto p^*$ từ $f$ tới xấp xỉ tốt nhất của nó không tuyến tính. Dùng $f = |x|$ và $f = x$ trên $[-1, 1]$ với $n = 0$.
:::

::: exercise exr:sw-muntz {level=4 source=muntz1914}
Cho $0 < \lambda_1 < \lambda_2 < \dots$ với $\lambda_k \to \infty$. Định lý Müntz nói rằng bao tuyến tính của $1, x^{\lambda_1}, x^{\lambda_2}, \dots$ trù mật trong $C[0, 1]$ đúng khi $\sum_k 1/\lambda_k = \infty$. Bài tập này chứng minh rằng điều kiện đó là đủ. Hãy chấp nhận công thức sau từ lý thuyết định thức Gram. Với $m \ge 0$ không bằng $\lambda_k$ nào, khoảng cách $D_n$ theo chuẩn $\big( \int_0^1 h^2 \big)^{1/2}$ từ $x^m$ tới bao tuyến tính của $x^{\lambda_1}, \dots, x^{\lambda_n}$ là
$$ D_n = \frac{1}{\sqrt{2m + 1}} \prod_{k=1}^{n} \frac{|\lambda_k - m|}{\lambda_k + m + 1} . $$

1. Chứng minh rằng $D_n \to 0$ khi $\sum_k 1/\lambda_k = \infty$. Dùng $\ln(1 - u) \le -u$.
2. Cho $\lambda_k > 1$ với mọi $k$, và đặt $h(x) = x^m - \sum_k a_k x^{\lambda_k}$ với $m \ge 1$. Viết $h(x) = \int_0^x h'(t) \, dt$ và dùng bất đẳng thức $\big( \int_0^1 |u| \big)^2 \le \int_0^1 u^2$ để chứng minh $\lVert h \rVert_\infty \le \big( \int_0^1 h'^2 \big)^{1/2}$.
3. Áp dụng phần 1 cho các số mũ $\lambda_k - 1$ và $m - 1$, và cùng với phần 2 suy ra rằng mỗi $x^m$ là giới hạn đều của các tổng $\sum_k a_k x^{\lambda_k}$. Kết luận bằng định lý Weierstrass.
:::

::: exercise exr:sw-c0 {level=4}
Cho $C_0(\mathbb{R})$ là không gian các hàm liên tục $f$ trên $\mathbb{R}$ với $f(x) \to 0$ khi $x \to \pm\infty$, với chuẩn $\sup |f|$. Cho $A$ là tập các tổng $\sum_{k=1}^{n} p_k(x) e^{-k x^2}$ với các đa thức $p_k$.

1. Chứng minh rằng $A$ là một đại số trong $C_0(\mathbb{R})$.
2. Ánh xạ $\phi(x) = \big( \frac{1 - x^2}{1 + x^2}, \frac{2x}{1 + x^2} \big)$ biến $\mathbb{R}$ lên đường tròn đơn vị $S$ bỏ đi điểm $s_0 = (-1, 0)$. Chứng minh rằng mỗi $f \in C_0(\mathbb{R})$ xác định một hàm liên tục $F$ trên $S$ với $F \circ \phi = f$ và $F(s_0) = 0$.
3. Dùng @exr:sw-vanishing-point để chứng minh rằng $A$ trù mật trong $C_0(\mathbb{R})$.
:::

::: exercise exr:sw-heat {level=4 source=weierstrass1885}
Đây là chứng minh của chính Weierstrass. Cho $f$ liên tục trên $\mathbb{R}$ và bằng $0$ bên ngoài $[0, 1]$, và với $s > 0$ đặt
$$ W_s f(x) = \frac{1}{\sqrt{\pi s}} \int_{-\infty}^{\infty} f(t) \, e^{-(x - t)^2 / s} \, dt . $$
Hãy chấp nhận rằng $\int_{-\infty}^{\infty} e^{-u^2} \, du = \sqrt\pi$.

1. Chứng minh rằng $W_s f \to f$ đều trên $\mathbb{R}$ khi $s \to 0$. Làm theo chứng minh của @thm:sw-weierstrass.
2. Cố định $s$. Chuỗi lũy thừa của $e^{-u}$ hội tụ đều với $0 \le u \le 1/s$. Thay $e^{-(x - t)^2 / s}$ bằng một tổng riêng, và chứng minh rằng $W_s f$ là giới hạn đều của các đa thức trên $[0, 1]$.
3. Suy ra định lý Weierstrass.
:::

::: exercise exr:sw-remez-compute {level=2 compute=true}
Dùng chương trình của @alg:sw-remez.

1. Tạo lại bảng của @sec:sw-chebyshev. So sánh $E_n(e^x)$ với $1/\big(2^n (n + 1)!\big)$, chuẩn của số hạng $x^{n+1}/(n + 1)!$ của chuỗi của $e^x$ sau khi trừ đi xấp xỉ tốt nhất của nó.
2. Chạy chương trình cho $|x|$ với $n = 2$ và $n = 3$, và so sánh với @exr:sw-abs-best.
3. Chạy nó cho $|x|$ với $n = 4$. Giải thích vì sao hệ phương trình cân mức của bước 3 cho $E = 0$ với tập tham chiếu ban đầu, và vì sao chương trình dừng. Thay vào đó, chạy nó với $n = 5$.
:::

::: exercise exr:sw-lean {level=2 lean=true}
Trong Mathlib, `polynomialFunctions s` là đại số con của các hàm liên tục trên một tập `s` cho bởi các đa thức. Hãy phát biểu và chứng minh trong Lean:

1. có một đa thức $p$ thỏa mãn $|p(x) - |x|| < \frac1{100}$ với mọi $x \in [-1, 1]$;
2. bao đóng của `polynomialFunctions (Set.Icc (0 : ℝ) 1)` là toàn bộ không gian.

Dùng `exists_polynomial_near_of_continuousOn` cho phần 1. Với phần 2, dùng `ContinuousMap.subalgebra_topologicalClosure_eq_top_of_separatesPoints` và `polynomialFunctions_separatesPoints`, như trong @thm:sw-stone-weierstrass.
:::

::: lean exr:sw-lean
:::
