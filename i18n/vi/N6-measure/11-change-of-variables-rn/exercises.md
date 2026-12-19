---
title: "Bài tập"
source: content/N6-measure/11-change-of-variables-rn/exercises.md
source_hash: "b3296b61"
translator: agent
reviewed_by: ""
---

::: exercise exr:cvar-three-matrices {level=1}
Tìm diện tích của ảnh của $[0, 1]^2$ qua các ma trận $\begin{pmatrix} 3 & 1 \\ 1 & 2 \end{pmatrix}$, $\begin{pmatrix} 1 & 2 \\ 2 & 4 \end{pmatrix}$ và $\begin{pmatrix} 0 & 2 \\ -3 & 0 \end{pmatrix}$.
:::

::: exercise exr:cvar-image-ball {level=1}
Cho $T : \mathbb{R}^3 \to \mathbb{R}^3$ tuyến tính với $\det T = -2$. Tìm $m(T(B(0, 1)))$ và $m(T^{-1}(B(0, 1)))$.
:::

::: exercise exr:cvar-ellipsoid {level=2}
Tìm thể tích của ellipsoid $\{ x^2 / a^2 + y^2 / b^2 + z^2 / c^2 \le 1 \}$ với $a, b, c > 0$.
:::

::: exercise exr:cvar-power-ball3 {level=2}
Với $a$ nào thì $|x|^{-a}$ khả tích trên hình cầu đơn vị của $\mathbb{R}^3$? Tìm tích phân.
:::

::: exercise exr:cvar-normal-ratio {level=2}
Cho $X$ và $Y$ độc lập và có phân phối chuẩn tắc. Tìm mật độ của $X / Y$.
:::

::: exercise exr:cvar-cantor-image {level=2}
Cho $c$ là hàm Cantor và $K$ là tập Cantor (@prop:ldiff-cantor). Chứng tỏ rằng $c(K) = [0, 1]$. Vì sao điều này không mâu thuẫn với @thm:cvar-lipschitz-null?
:::

::: exercise exr:cvar-gaussian-moments {level=2}
Cho $k \in \mathbb{R}$. Chứng tỏ rằng $\int_{\mathbb{R}^n} |x|^k e^{-|x|^2} \, dm(x) = \pi^{n/2} \, \Gamma(\frac{n + k}{2}) / \Gamma(\frac n2)$ khi $k > -n$, và tích phân bằng vô cùng khi $k \le -n$. Tìm nó với $n = 3$ và $k = -1$.
:::

::: exercise exr:cvar-lower-dimension {level=2}
Cho $k < n$ và cho $\psi : \mathbb{R}^k \to \mathbb{R}^n$ thuộc lớp $C^1$. Chứng tỏ rằng $m(\psi(\mathbb{R}^k)) = 0$.
:::

::: exercise exr:cvar-compute {level=2 compute=true}
Với gói Go `jacobian`, gói này cài đặt @alg:cvar-image-area, tìm `ImageArea(k)` và `Quadrature(k)` với $k = 10$, $100$ và $1000$, và so sánh chúng với $\frac{17}{3}$.
:::

::: exercise exr:cvar-lean {level=2 lean=true}
Trong Lean với Mathlib, chứng minh $\int f(2x) \, dx = \frac12 \int f(x) \, dx$ với $f : \mathbb{R} \to \mathbb{R}$. Sau đó tìm phát biểu của @thm:cvar-change-of-variables.
:::

::: exercise exr:cvar-fold {level=3}
Cho $\varphi(x, y) = (x, y^2)$ là phép gấp của @ex:cvar-fold, và cho $E = [0, 1] \times [-1, 1]$. So sánh $m(\varphi(E))$ với $\int_E |\det D\varphi| \, dm$. Sau đó chứng tỏ rằng $\int_E |\det D\varphi| \, dm = \int_{\mathbb{R}^2} N \, dm$, trong đó $N(u, v)$ là số các điểm của $E$ mà $\varphi$ ánh xạ tới $(u, v)$.
:::

::: exercise exr:cvar-injective {level=3}
Cho $\varphi : U \to \mathbb{R}^n$ thuộc lớp $C^1$ và là đơn ánh trên một tập mở $U$. Chứng tỏ rằng @eq:cvar-cov đúng với mọi hàm đo được $f \ge 0$ trên $\varphi(U)$, ngay cả khi $\det D\varphi$ có các không điểm.
:::

::: exercise exr:cvar-sphere-uniform {level=3}
Cho $X$ có mật độ $(2\pi)^{-n/2} e^{-|x|^2/2}$ trên $\mathbb{R}^n$. Chứng tỏ rằng $\mathbb{P}(X / |X| \in A) = \sigma(A) / \sigma(S^{n-1})$ với các tập Borel $A \subseteq S^{n-1}$, và rằng $|X|$ và $X / |X|$ độc lập.
:::

::: exercise exr:cvar-sphere-moments {level=3}
Dùng tính bất biến qua phép quay của $\sigma$ (@thm:cvar-polar) để chứng tỏ rằng $\int_{S^{n-1}} \xi_i \xi_j \, d\sigma(\xi)$ bằng $0$ với $i \ne j$ và bằng $\omega_n$ với $i = j$. Sau đó chứng tỏ rằng $\int_{B(0, 1)} x_1^2 \, dm(x) = \frac{\omega_n}{n + 2}$, và kiểm tra điều này với $n = 1$ và $n = 2$.
:::

::: exercise exr:cvar-jacobi1841 {level=4 source=jacobi1841}
Jacobi đã nghiên cứu định thức của các đạo hàm riêng của $n$ hàm theo $n$ biến. Chứng minh quy tắc nhân của ông $\det D(\varphi \circ \psi)(x) = \det D\varphi(\psi(x)) \det D\psi(x)$. Sau đó giả sử @eq:cvar-cov đúng với $n = 1$, và chứng minh nó bằng định lý Tonelli cho một vi phôi chỉ thay đổi một tọa độ, $\varphi(x) = (x_1, \dots, x_{n-1}, h(x))$.
:::

::: exercise exr:cvar-lax1999 {level=4 source=lax1999}
Lax đã chứng minh công thức cho các ánh xạ bằng ánh xạ đồng nhất ngoài một tập bị chặn, với $\det$ thay cho $|\det|$. Cho $\varphi : \mathbb{R} \to \mathbb{R}$ thuộc lớp $C^1$ với $\varphi(x) = x$ khi $|x| \ge R$. Chứng tỏ rằng $\int f(\varphi(x)) \varphi'(x) \, dx = \int f(y) \, dy$ với mọi hàm liên tục $f$ bằng $0$ ngoài một tập bị chặn. Với $\varphi(x) = x - 3x(1 - x^2)^2$ trên $[-1, 1]$ và $\varphi(x) = x$ ở những chỗ khác, tìm các điểm có $\varphi(x) = 0$ và dấu của $\varphi'$ tại đó.
:::
