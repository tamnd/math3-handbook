---
title: "Bài tập"
source: content/N24-integral-equations/02-fredholm-determinant/exercises.md
source_hash: "73fbcfaa"
translator: agent
reviewed_by: ""
---

::: exercise exr:fdet-rank-one {level=1}
Đặt $k(x, y) = xy$ trên $[0, 1]$. Tính tất cả các số $c_n$ của @def:fdet-determinant, và tìm $D(\lambda)$. Với những $\lambda$ nào thì $u = \lambda K u$ có một nghiệm $u \ne 0$?
:::

::: exercise exr:fdet-x-plus-y {level=1}
Giải $u(x) - \lambda \int_0^1 (x + y) \, u(y) \, dy = x$ với mỗi $\lambda$ mà phương trình có nghiệm.
:::

::: exercise exr:fdet-hadamard-four {level=1}
Cho $H$ là ma trận với các hàng $(1, 1, 1, 1)$, $(1, -1, 1, -1)$, $(1, 1, -1, -1)$, $(1, -1, -1, 1)$.

1. Tính $|\det H|$ từ $HH^{\mathsf T}$, và so sánh với cận của @thm:fdet-hadamard-inequality.
2. Khi nào bất đẳng thức Hadamard trở thành đẳng thức đối với một ma trận không có hàng nào bằng không?
:::

::: exercise exr:fdet-volterra-transpose {level=1}
Cho $k$ liên tục trên tam giác $0 \le y \le x \le 1$, và xét phương trình Volterra (@def:volt-equation) $u(x) - \int_0^x k(x, y) \, u(y) \, dy = g(x)$ trên $[0, 1]$.

1. Viết ra phương trình chuyển vị $v = K^{\mathsf T} v$, và chỉ ra rằng $v = 0$ là nghiệm liên tục duy nhất của phương trình này.
2. Khi đó @thm:fdet-alternative nói gì về phương trình thứ nhất?
:::

::: exercise exr:fdet-distance {level=2}
Đặt $k(x, y) = |x - y|$ trên $[0, 1]$.

1. Chỉ ra rằng một hàm liên tục $u$ là nghiệm của $u = \lambda K u$ khi và chỉ khi $u'' = 2\lambda u$, $u'(0) + u'(1) = 0$ và $u(0) + u(1) = u'(1)$.
2. Tách $u$ thành phần chẵn và phần lẻ đối với điểm $\frac12$, và tìm mọi giá trị đặc trưng. Chỉ ra rằng có đúng một giá trị trong số đó là dương.
:::

::: exercise exr:fdet-min-determinant {level=2}
Đặt $k(x, y) = \min(x, y)$ trên $[0, 1]$, và gọi $K_n$ là ma trận với các phần tử $\frac1n k(\frac in, \frac jn)$, $1 \le i, j \le n$. Chỉ ra như trong @ex:fdet-opening rằng
$$ \det(I - \lambda K_n) = \frac{\cos \big( (n + \frac12) s \big)}{\cos \frac s2} , \qquad \sin \frac s2 = \frac{\sqrt\lambda}{2n} , $$
và suy ra $D(\lambda) = \cos \sqrt\lambda$ mà không dùng các trị riêng.
:::

::: exercise exr:fdet-square-sum {level=2}
Cho $k$ liên tục trên $[a, b]^2$, và cho $\mu_1, \mu_2, \dots$ là các trị riêng khác 0 của $K$, mỗi trị riêng được lặp lại theo bội của nó. Chỉ ra rằng
$$ \sum_j |\mu_j|^2 \le \int_a^b \!\! \int_a^b |k(x, y)|^2 \, dx \, dy . $$
Trước hết hãy chứng minh điều này cho các ma trận. Sau đó dùng @thm:fdet-limit và @thm:argp-hurwitz.
:::

::: exercise exr:fdet-exponential-coefficients {level=2}
Đặt $k(x, y) = e^{xy}$ trên $[0, 1]$. Viết các hệ số của $1$, $\lambda$ và $\lambda^2$ trong $D(\lambda)$ thành các chuỗi, và tính chúng đến sáu chữ số. Đa thức bậc 2 xấp xỉ tốt đến mức nào tại $\lambda = \frac12$?
:::

::: exercise exr:fdet-two-intervals {level=2}
Cho $k_{11}, k_{12}, k_{21}, k_{22}$ là các nhân liên tục trên $[0, 1]$ với các toán tử $K_{pq}$. Xét hệ
$$ u_1 - \lambda (K_{11} u_1 + K_{12} u_2) = g_1 , \qquad u_2 - \lambda (K_{21} u_1 + K_{22} u_2) = g_2 . $$

1. Viết hệ này thành một phương trình $u - \lambda K u = g$ trên tập $X = [0, 1] \cup [2, 3]$. Phương trình này có định thức nào, và vì sao các chứng minh của @thm:fdet-limit và @thm:fdet-zeros vẫn đúng cho phương trình ấy?
2. Cho $k_{11} = k_{22} = 0$, và gọi $l$ là nhân của $K_{12} K_{21}$. Chỉ ra rằng định thức là $D_l(\lambda^2)$.
3. Tìm các giá trị đặc trưng khi $k_{11} = k_{22} = 0$, $k_{12}(x, y) = xy$ và $k_{21}(x, y) = 1$.
:::

::: exercise exr:fdet-weak-hs {level=2}
1. Cho $k$ là một nhân kỳ dị yếu trên $[0, 1]$ với một số mũ $\alpha < \frac12$. Chỉ ra rằng $K$ là một toán tử Hilbert-Schmidt trên $L^2[0, 1]$. Tính $\iint |x - y|^{-2\alpha} \, dx \, dy$.
2. Chỉ ra rằng nhân $|x - y|^{-1/2}$ không thuộc $L^2([0, 1]^2)$.
3. Tính chuẩn Hilbert-Schmidt cho nhân $\log |x - y|$ trên $[0, 1]$.
:::

::: exercise exr:fdet-ab-ba {level=2}
Cho $a$ và $b$ là các nhân liên tục trên một đoạn, và cho $l$ và $m$ là các nhân của $AB$ và $BA$. Chỉ ra rằng $D_l = D_m$. Từ đó suy ra điều gì về các trị riêng của $AB$ và $BA$?
:::

::: exercise exr:fdet-fourth-powers {level=2}
Tính $\int_0^1 k_2(x, x) \, dx$ cho $k(x, y) = \min(x, y) - xy$, và suy ra giá trị của $\sum_n \frac{1}{n^4}$. Kiểm tra giá trị này bằng các hệ số của $D(\lambda) = \frac{\sin \sqrt\lambda}{\sqrt\lambda}$.
:::

::: exercise exr:fdet-gauss-kernel {level=2 compute=true}
Đặt $k(x, y) = e^{-(x - y)^2}$ trên $[0, 1]$. Dùng @alg:fdet-matrix với các công thức Gauss, chẳng hạn bằng gói `examples/N24/fredholm`.

1. Tính $D(1)$ với 2, 4, 6 và 8 nút. Có bao nhiêu chữ số đúng?
2. Tìm hai không điểm nhỏ nhất của $D$ đến tám chữ số.
3. Giá trị $D(1)$ là bao nhiêu khi dùng tổng với bước $\frac1n$, với $n = 8$ và $n = 16$? Vì sao kết quả kém hơn nhiều như vậy?
:::

::: exercise exr:fdet-lean {level=2 lean=true}
1. Chứng minh bằng Lean rằng $\det(1 + AB) = \det(1 + BA)$ với một ma trận phức $A$ cỡ $m \times n$ và một ma trận phức $B$ cỡ $n \times m$. Dùng các ma trận khối như trong @lem:fdet-sylvester. Mathlib có mệnh đề này dưới tên `Matrix.det_one_add_mul_comm`, nhưng bạn đừng dùng định lý ấy.
2. Đặt $k(x, y) = \sum_r a_r(x) b_r(y)$. Suy ra rằng ma trận với các phần tử $\delta_{ij} - \lambda \, k(x_i, x_j) w_j$ có cùng định thức với ma trận với các phần tử $\delta_{rs} - \lambda \sum_i w_i b_r(x_i) a_s(x_i)$.
:::

::: exercise exr:fdet-real-kernel {level=3}
Cho $k$ là một nhân thực kỳ dị yếu trên $X$.

1. Chỉ ra rằng không gian các nghiệm phức của $u = Ku$ có một cơ sở gồm các hàm thực. Chỉ ra rằng trong phần 2 của @thm:fdet-alternative, chỉ cần thử $g$ với các hàm thực $v$, kể cả khi $g$ là phức.
2. Bây giờ cho $k$ liên tục trên $[0, 1]^2$ và $\lambda = \lambda_1 + i\lambda_2$. Viết $u - \lambda K u = g$ thành một hệ thực cho phần thực và phần ảo của $u$. Chỉ ra rằng định thức của hệ này, hiểu như trong @exr:fdet-two-intervals, là $|D(\lambda)|^2$.
:::

::: exercise exr:fdet-step {level=3}
Cho $c$ là một số phức, và trên $[0, 1]$ đặt $k(x, y) = 1$ với $y < x$, $k(x, x) = c$ và $k(x, y) = 0$ với $y > x$.

1. Chỉ ra rằng chuỗi @eq:fdet-series hội tụ, và $D(\lambda) = e^{-c\lambda}$.
2. Toán tử $K$ không có trị riêng nào, có thể trừ 0. Giải thích vì sao điều này không mâu thuẫn với @thm:fdet-trace-formula. Tổng $\sum_n \langle e_n, Ke_n \rangle$ với cơ sở $e_n(x) = e^{2\pi i n x}$, $n \in \mathbb{Z}$, bằng bao nhiêu nếu ta cộng các số hạng $n$ và $-n$ với nhau?
3. Tìm $\det_2(I - \lambda K)$, và so sánh với $D(\lambda) \, e^{\lambda \int k(x, x) \, dx}$.
:::

::: exercise exr:fdet-det2-product {level=3}
Cho $A$ và $B$ là các toán tử Hilbert-Schmidt.

1. Chỉ ra rằng $\det_2 \big( (I - A)(I - B) \big) = \det_2(I - A) \, \det_2(I - B) \, e^{- \operatorname{tr} AB}$.
2. Cho $A$ và $B$ có các nhân $a$ và $b$ trong $L^2$ trên một đoạn. Chỉ ra rằng $\operatorname{tr} AB = \iint a(x, y) \, b(y, x) \, dx \, dy$.
3. Suy ra rằng $\det_2(I - A) \, \det_2(I + A) = \det(I - A^2)$.
:::

::: exercise exr:fdet-derivative {level=3}
Cho $k$ và $h$ là các nhân liên tục trên $[a, b]^2$, và đặt $k_t = k + th$ với $t$ phức. Cho $\lambda_0$ là một không điểm cấp 1 của $D_k$. Cho $u \ne 0$ và $v \ne 0$ là các hàm liên tục với $u = \lambda_0 K u$ và $v = \lambda_0 K^{\mathsf T} v$.

1. Chỉ ra rằng $\int_a^b uv \, dx \ne 0$.
2. Chỉ ra rằng với $|t|$ nhỏ, nhân $k_t$ có đúng một giá trị đặc trưng $\lambda(t)$ ở gần $\lambda_0$, và $\lambda(t)$ là một hàm chỉnh hình của $t$.
3. Chỉ ra rằng
$$ \lambda'(0) = - \lambda_0^2 \, \frac{\iint h(x, y) \, u(y) \, v(x) \, dx \, dy}{\int uv \, dx} . $$
4. Kiểm tra công thức cho $k(x, y) = xy$ và $h(x, y) = 1$ trên $[0, 1]$.
:::

::: exercise exr:fdet-circle-kernel {level=4 source=rudin1959}
Trong bài tập này, bạn xây dựng một hàm liên tục $e$ có chu kỳ $2\pi$ sao cho nhân $e(x - y)$ trên $[0, 2\pi]$ có $\sum_j |\mu_j| = \infty$. Đặt $P_0 = Q_0 = 1$ và
$$ P_{j+1}(z) = P_j(z) + z^{2^j} Q_j(z) , \qquad Q_{j+1}(z) = P_j(z) - z^{2^j} Q_j(z) . $$

1. Chỉ ra rằng $P_j$ có bậc $2^j - 1$ và mọi hệ số là $\pm 1$, và $|P_j(z)|^2 + |Q_j(z)|^2 = 2^{j+1}$ với $|z| = 1$.
2. Chỉ ra rằng $e(t) = \sum_{j \ge 1} j^{-2} \, 2^{-j/2} \, e^{i 2^j t} P_j(e^{it})$ hội tụ đều.
3. Tìm các hệ số Fourier của $e$ và các trị riêng của toán tử, và chỉ ra rằng $\sum_j |\mu_j| = \infty$.
:::

## Cùng trao đổi

1. Định thức Fredholm cần nhân, còn $\det_2$ chỉ cần toán tử. Trong hai định thức này, bạn chọn định thức nào để tính toán, và định thức nào cho một chứng minh?
2. Định lý luân phiên có thể được chứng minh bằng các toán tử compact hoặc bằng $D(\lambda)$. Mỗi chứng minh cho điều gì mà chứng minh kia không cho?
3. Một không điểm cấp 2 của $D$ có thể ứng với một nghiệm hoặc hai nghiệm. Nếu chỉ biết nhân với một sai số, bạn quyết định thế nào từ các số để biết mình đang gặp trường hợp nào?
