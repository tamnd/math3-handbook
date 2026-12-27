---
title: "Bài tập"
source: content/N24-integral-equations/10-toeplitz-szego/exercises.md
source_hash: "613a9c52"
translator: agent
reviewed_by: ""
---

::: exercise exr:tplz-matrices {level=1}
1. Viết ra bốn hàng đầu và bốn cột đầu của các ma trận của $T(z^2)$ và $T(z^{-1})$. Hai toán tử này làm gì với các hệ số $f_0, f_1, f_2, \dots$ của một hàm?
2. Tính $T(z^{-1}) T(z^2)$ và $T(z^2) T(z^{-1})$. Tích nào trong hai tích này là một toán tử Toeplitz?
:::

::: exercise exr:tplz-triangular {level=1}
1. Tính $D_n(a)$ với $a(z) = 3 + z$, và so sánh với định lý giới hạn mạnh.
2. Tính $D_n(a)$ với $a(z) = 1 + 3z$. Ở đây trung bình của $\log |a|$ cũng là $\log 3$. Vì sao điều này không mâu thuẫn với định lý?
:::

::: exercise exr:tplz-self-adjoint {level=1}
Cho $a \in L^\infty(\mathbb{T})$.

1. Khi nào $T(a)$ tự liên hợp?
2. Chỉ ra rằng $\langle f, T(a) f \rangle \ge 0$ với mọi $f \in H^2$ khi và chỉ khi $a \ge 0$ hầu khắp nơi.
:::

::: exercise exr:tplz-hankel-polynomial {level=1}
1. Cho $a$ là một đa thức theo $z^{-1}$. Chỉ ra rằng $H(a) = 0$.
2. Với những $a \in L^\infty(\mathbb{T})$ nào thì $H(a) = 0$?
3. Cho $a = a_1 z + \dots + a_d z^d$ với $a_d \ne 0$. Hạng của $H(a)$ là bao nhiêu?
:::

::: exercise exr:tplz-zero {level=2}
Cho $a \in L^\infty(\mathbb{T})$.

1. Không dùng @thm:tplz-brown-halmos, chỉ ra rằng $T(a) = 0$ chỉ khi $a = 0$.
2. Chỉ ra rằng $T(a) S = S \, T(a)$ khi và chỉ khi $a \in H^\infty$. Dùng @prop:tplz-product.
:::

::: exercise exr:tplz-geometric {level=2}
Cho $0 < |c| < 1$ và $a(z) = \frac{1}{|1 - cz|^2}$ trên đường tròn.

1. Tính các hệ số Fourier $a_k$.
2. Trong $T_n(a)$, lấy hàng $j$ trừ đi $c$ lần hàng $j - 1$, và tìm $D_n(a)$.
3. Tìm lại cùng số đó khi $n$ lớn từ cả hai định lý giới hạn.
:::

::: exercise exr:tplz-mean-polynomial {level=2}
Cho $p(z) = c_d (z - w_1)(z - w_2) \cdots (z - w_d)$ với $c_d \ne 0$, và cho $a = |p|^2$ trên đường tròn.

1. Chỉ ra rằng $G(a) = |c_d|^2 \prod_{j=1}^{d} \max(1, |w_j|)^2$.
2. Tính giới hạn của $D_{n+1}/D_n$ với $a = |2z^2 - 5z + 2|^2$.
3. Khi nào $p$ là một hàm ngoài?
4. Cho $p$ có các hệ số nguyên. Chỉ ra rằng $G(a) \ge 1$.
:::

::: exercise exr:tplz-weight-one {level=2}
Lấy trọng số $a = 1$.

1. Tìm giá trị nhỏ nhất của $\int |p|^2 \, dm$ trên các đa thức bậc $n$ có hệ số cao nhất bằng 1, và mọi $p$ đạt được giá trị đó.
2. Cho $w \in \mathbb{C}$. Tìm giá trị nhỏ nhất của $\int |q|^2 \, dm$ trên các đa thức $q$ có bậc không vượt quá $n$ với $q(w) = 1$. Giới hạn của giá trị này khi $n \to \infty$ là gì, tùy theo $|w|$?
:::

::: exercise exr:tplz-shifted-norm {level=2}
Cho $a \in L^\infty(\mathbb{T})$ và $f \in H^2$. Chỉ ra rằng $\lVert T(a) z^n f \rVert_2 \to \lVert a f \rVert_2$ khi $n \to \infty$. Giới hạn của $\lVert T(a) z^n \rVert_2$ là gì?
:::

::: exercise exr:tplz-two-factors {level=2}
Cho $a(z) = (1 - \frac z2)(1 - \frac{1}{3z})$. Ma trận $T_n(a)$ không đối xứng.

1. Tính $D_n(a)$ bằng một hệ thức truy hồi, và tìm giới hạn của nó.
2. Tìm cùng giới hạn đó bằng định lý giới hạn mạnh.
3. Chỉ ra rằng $D_n = \frac{1 - (cd)^{n+1}}{1 - cd}$ với ký hiệu $(1 - cz)(1 - \frac dz)$, trong đó $cd \ne 1$. Với $c = 2$ và $d = \frac13$, giới hạn của $D_n$ là 3. Vì sao định lý giới hạn mạnh không nói gì ở đây?
:::

::: exercise exr:tplz-second-difference {level=2}
Cho $a = 2 - z - \frac1z$.

1. Đặt $\lambda = 2 - 2\cos\varphi$ với $0 < \varphi < \pi$. Chỉ ra rằng $D_n(a - \lambda) = \frac{\sin (n+1)\varphi}{\sin \varphi}$, và tìm các trị riêng của $T_n(a)$ từ công thức này.
2. Suy ra $\prod_{j=1}^{n} 4 \sin^2 \frac{j\pi}{2(n+1)} = n + 1$.
3. Chỉ ra rằng $T_n(c)$ với $c(z) = 2 - 4z - \frac{1}{4z}$ có cùng các trị riêng. Các trị riêng này có ở gần đường cong $c(\mathbb{T})$ không?
:::

::: exercise exr:tplz-no-compact {level=2}
1. Cho $a \in L^\infty(\mathbb{T})$, và giả sử $T(a)$ compact. Chỉ ra rằng $a = 0$.
2. Chỉ ra điều mạnh hơn: $\lVert T(a) + K \rVert \ge \lVert a \rVert_\infty$ với mỗi toán tử compact $K$ trên $H^2$.
:::

::: exercise exr:tplz-analytic-inverse {level=3}
Cho $a \in H^\infty$.

1. Chỉ ra rằng $T(a)$ khả nghịch khi và chỉ khi $\frac1a \in H^\infty$.
2. Chỉ ra rằng phổ của $T(a)$ là bao đóng của $a(\mathbb{D})$, trong đó $\mathbb{D}$ là đĩa mở.
3. Cho $a(z) = z + \frac14 z^4$ như trong @fig:tplz-hull. Chỉ ra rằng $-1$ thuộc bao lồi của $a(\mathbb{T})$, nhưng không thuộc phổ của $T(a)$.
:::

::: exercise exr:tplz-hilbert-norm {level=3}
Cho $H$ là ma trận Hilbert với các phần tử $\frac{1}{j + k + 1}$, $j, k \ge 0$, và cho $f_n$ là vectơ có các phần tử $(j + 1)^{-1/2}$ với $0 \le j < n$ và 0 với $j \ge n$. Đặt $h_n = 1 + \frac12 + \dots + \frac1n$.

1. Chỉ ra rằng với $j \ge 1$,
$$ \sum_{k=1}^{n} \frac{1}{\sqrt k \, (j + k)} \ge \frac{1}{\sqrt j} \Big( \pi - 2 \sqrt{\frac{j}{n+1}} - \frac{2}{\sqrt j} \Big) . $$
2. Chỉ ra rằng $\langle f_n, H f_n \rangle \ge \pi h_n - 10$. Kết luận rằng $\lVert H \rVert = \pi$.
3. Cho $b \in L^\infty(\mathbb{T})$ là một hàm có $b_k = \frac1k$ với mọi $k \ge 1$. Chỉ ra rằng $\lVert b \rVert_\infty \ge \pi$. Không dùng định lý Nehari.
:::

::: exercise exr:tplz-winding-one {level=3}
Cho $c \in L^1(\mathbb{T})$ và $a = zc$.

1. Chỉ ra rằng $D_n(a)$ là định thức của ma trận mà ta nhận được từ $T_{n+1}(c)$ khi bỏ đi cột đầu tiên và hàng cuối cùng. Kết luận rằng $D_n(a) = (-1)^n \, D_{n+1}(c) \, \big( T_{n+1}(c)^{-1} \big)_{0, n}$ nếu $T_{n+1}(c)$ khả nghịch.
2. Tính $D_n(a)$ với $a = z \big( \frac52 - z - \frac1z \big)$.
3. Cho $c = e^b$ với $b$ như trong @thm:tplz-strong-szego, và $G = e^{b_0}$. Chỉ ra rằng $D_n(a) / G^n \to 0$. Dùng toán tử $A$ của @eq:tplz-four và các góc của nó.
:::

::: exercise exr:tplz-arc {level=3}
Cho $a \ge 0$ là một hàm trong $L^1(\mathbb{T})$ với $a > 0$ trên một tập có độ đo dương, và giả sử $a = 0$ trên cung $|\theta| < \delta$, trong đó $0 < \delta < \pi$. Theo định lý giới hạn thứ nhất, $D_{n+1}/D_n \to 0$. Trong bài tập này, bạn chứng minh nhiều hơn thế.

1. Đặt $h(z) = 2 \sum_{k=1}^{N} \big( 1 - \frac{k}{N+1} \big) z^k$. Chỉ ra rằng $\operatorname{Re} h = F_N - 1$ trên đường tròn, trong đó $F_N$ là nhân Fejér, và rằng $\operatorname{Re} h \le - \frac12$ ở ngoài cung nếu $N$ đủ lớn.
2. Tìm một đa thức $q$ với $q(0) = 1$ và một số $\rho < 1$ sao cho $|q| \le \rho$ ở ngoài cung.
3. Chỉ ra rằng có các số $C$ và $\kappa < 1$ sao cho $D_{n+1}/D_n \le C \kappa^n$ với mọi $n$. Định thức $D_n$ tiến tới 0 nhanh đến mức nào?
:::

::: exercise exr:tplz-largest-eigenvalue {level=4 source=kacmurdockszego1953}
Cho $a$ là một hàm thực trên $\mathbb{T}$ có đạo hàm cấp hai liên tục theo $\theta$. Giả sử $a$ đạt giá trị lớn nhất $M$ tại đúng một điểm $\theta_0$, và $a''(\theta_0) < 0$. Gọi $\lambda_n$ là trị riêng lớn nhất của $T_n(a)$.

1. Đặt $s(\theta) = 2 - 2\cos(\theta - \theta_0)$. Chỉ ra rằng có các hằng số $c_1, c_2 > 0$ với $c_1 s \le M - a \le c_2 s$.
2. Chỉ ra rằng $4 c_1 \sin^2 \frac{\pi}{2(n+1)} \le M - \lambda_n \le 4 c_2 \sin^2 \frac{\pi}{2(n+1)}$. Vậy khoảng cách này có cấp $\frac{1}{n^2}$.
3. Chỉ ra rằng $\limsup_{n \to \infty} n^2 (M - \lambda_n) \le \frac{\pi^2}{2} |a''(\theta_0)|$. Dùng vectơ riêng của @ex:tplz-second-difference.
4. Chỉ ra rằng $\lim_{n \to \infty} n^2 (M - \lambda_n) = \frac{\pi^2}{2} |a''(\theta_0)|$.
:::

::: exercise exr:tplz-jump-power {level=3 compute=true}
Cho $\beta \in \mathbb{C}$ không phải là số nguyên, và cho $a(e^{i\theta}) = e^{i\beta(\theta - \pi)}$ với $0 < \theta < 2\pi$.

1. Chỉ ra rằng $a_k = \frac{\sin \pi\beta}{\pi(\beta - k)}$.
2. Với các số $x_j$ và $y_k$ có $x_j + y_k \ne 0$, gọi $C_n$ là định thức của ma trận $\big( \frac{1}{x_j + y_k} \big)_{0 \le j, k \le n-1}$. Chỉ ra rằng
$$ \frac{C_{n+1}}{C_n} = \frac{1}{x_n + y_n} \prod_{j=0}^{n-1} \frac{(x_n - x_j)(y_n - y_j)}{(x_n + y_j)(x_j + y_n)} . $$
3. Chỉ ra rằng $\frac{D_{n+1}(a)}{D_n(a)} = \prod_{m=n+1}^{\infty} \big( 1 - \frac{\beta^2}{m^2} \big)$. Kết luận rằng $D_n(a) \, n^{\beta^2}$ có một giới hạn khác 0.
4. Tính $D_n(a)$ với $\beta = \frac14$, $\frac12$, $\frac34$ và $\frac i2$ khi $n = 4, 16, 64, 256$, và kiểm tra các lũy thừa của $n$. Với $\beta = \frac i2$, hàm $a$ thuộc loại nào?
:::

::: exercise exr:tplz-lean-tridiagonal {level=2 lean=true}
Cho $A_n$ là ma trận cỡ $n$ có số 2 trên đường chéo, $-1$ trên hai đường chéo bên cạnh và 0 ở mọi vị trí khác. Chứng minh trong Lean rằng $\det A_n = n + 1$ với mỗi $n \ge 0$.
:::

## Cùng trao đổi

1. Định lý giới hạn thứ nhất tìm ra tốc độ tăng theo hàm mũ của $D_n$, còn định lý giới hạn mạnh tìm ra nhân tử hằng. Bạn sẽ dùng định lý nào trong hai định lý này để tính $D_{1000}$ đến ba chữ số, và trước hết bạn phải kiểm tra điều gì?
2. Các góc $T_n(z)$ chỉ có trị riêng 0, nhưng phổ của $T(z)$ là đĩa đóng. Điều này nói gì về ý định tính phổ của một toán tử từ các phần cắt hữu hạn của nó?
3. Một đồng nghiệp nói: “Sai số của $T(ab) = T(a) T(b)$ nhỏ với các ký hiệu liên tục, nên tôi có thể bỏ qua nó.” Trong những phép tính nào của chương này, sai số ấy là toàn bộ câu trả lời?
