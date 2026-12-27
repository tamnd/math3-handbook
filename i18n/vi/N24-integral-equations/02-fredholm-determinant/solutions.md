---
title: "Lời giải"
source: content/N24-integral-equations/02-fredholm-determinant/solutions.md
source_hash: "b784f22b"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fdet-opening
1. Các phần tử khác 0 của $K_3$ là $\frac13 k(\frac13, \frac13) = \frac13 k(\frac23, \frac23) = \frac{2}{27}$ và $\frac13 k(\frac13, \frac23) = \frac{1}{27}$, xuất hiện hai lần. Vậy $\det(I - \lambda K_3) = (1 - \frac{2\lambda}{27})^2 - (\frac{\lambda}{27})^2 = (1 - \frac{\lambda}{27})(1 - \frac{\lambda}{9})$, và với $\lambda = 1$ giá trị này là $\frac{208}{243}$. Trong @eq:fdet-opening-exact, $\sin \frac s2 = \frac16$ cho $\sin^2 s = \frac{35}{324}$, và $\frac{\sin 3s}{3 \sin s} = 1 - \frac43 \sin^2 s = \frac{208}{243}$.
2. Mọi phần tử của $K_n$ đều là $\frac1n$. Ma trận này có hạng 1 và vết 1, nên $\det(I - \lambda K_n) = 1 - \lambda$ với mỗi $n$. Phương trình $u = \lambda \int_0^1 u$ có các nghiệm hằng khác 0 khi và chỉ khi $\lambda = 1$.
3. Không có $\lambda$ nào. Với $\lambda = -t^2$, $t > 0$, giá trị là $\frac{\sinh t}{t} > 1$.
:::

::: answer chk:fdet-degenerate
1. Với $a = (1, x)$ và $b = (1, y)$, ta được $A = \begin{bmatrix} 2 & 0 \\ 0 & \frac23 \end{bmatrix}$ và $\det(I - \lambda A) = (1 - 2\lambda)(1 - \frac23\lambda)$.
2. Ta có $\cos(x - y) = \cos x \cos y + \sin x \sin y$, và $A = \pi I$. Vậy định thức là $(1 - \pi\lambda)^2$. Giá trị đặc trưng duy nhất là $\frac1\pi$, và các nghiệm là mọi hàm $c_1 \cos x + c_2 \sin x$, một không gian có số chiều 2.
3. Lấy $g = 1$. Nhân phương trình $u(x) - 3x \int_0^1 y \, u(y) \, dy = g(x)$ với $x$ rồi lấy tích phân. Vế trái trở thành 0, nên muốn có nghiệm thì phải có $\int_0^1 x \, g(x) \, dx = 0$. Với $g = 1$, tích phân này là $\frac12$.
:::

::: answer chk:fdet-alternative
1. Ở đây $d = 2$, nên đây là một nhân kỳ dị yếu với $0 \le \alpha < 2$. Tập các điểm có khoảng cách nhỏ hơn $\rho$ có độ đo $\pi\rho^2$, nên $\int_X \frac{dy}{|x - y|} = \int_0^2 \frac1\rho \, 2\pi\rho \, d\rho = 4\pi$.
2. Toán tử $K^2$ có số mũ $1.5 + 1.5 - 2 = 1$, và $K^3$ có số mũ $1 + 1.5 - 2 = 0.5$. Với $K^4$, tổng là $0.5 + 1.5 = 2 = d$, nên mỗi $\gamma > 0$ là một số mũ, và nhân có thể tiến ra vô cùng như một lôgarit.
3. Điều kiện là $\int_X gv = 0$ với mỗi hàm liên tục $v$ thỏa mãn $v = Kv$.
:::

::: answer chk:fdet-series
1. Ta có $c_0 = 1$, $c_1 = \int_0^1 2x \, dx = 1$, và $c_2 = \iint \big( 4xy - (x + y)^2 \big) = - \iint (x - y)^2 = -\frac16$. Ma trận $(x_i + x_j)$ là tổng của hai ma trận hạng 1, nên định thức của nó bằng 0 với $n \ge 3$. Do đó $D(\lambda) = 1 - \lambda - \frac{\lambda^2}{12}$.
2. Với $n = 4$, hai cận là $4^2 = 16$ và $24$. Với $n = 10$, hai cận là $10^5 = 100\,000$ và $3\,628\,800$.
3. Ta có $k_h \to k$ đều, nên đây là phần 3 của @thm:fdet-limit.
:::

::: answer chk:fdet-minor
1. Ta có $c_0(x, y) = xy$. Các định thức cỡ 2 trở lên bằng 0, vì ma trận có hạng 1. Vậy $D(x, y; \lambda) = xy$ và $D(\lambda) = 1 - \frac\lambda3$. Với $\lambda \ne 3$, nghiệm là $u(x) = g(x) + \frac{3\lambda x}{3 - \lambda} \int_0^1 y \, g(y) \, dy$.
2. Ta có $\frac1\lambda \int_0^1 \sin(\omega x) \sin(\omega(1 - x)) \, dx = \frac{1}{2\lambda} \int_0^1 \big( \cos(\omega(2x - 1)) - \cos\omega \big) dx = \frac{1}{2\lambda} \big( \frac{\sin\omega}{\omega} - \cos\omega \big)$. Mặt khác, $D'(\lambda) = \frac{1}{2\omega} \cdot \frac{\omega\cos\omega - \sin\omega}{\omega^2}$, và đây là cùng số ấy với dấu ngược lại.
3. Ma trận $(k(x_j, x_i))$ là chuyển vị của $(k(x_i, x_j))$ và có cùng định thức. Trong định thức con thứ nhất, việc đổi chỗ hàng và cột cũng đổi chỗ $x$ và $y$.
:::

::: answer chk:fdet-products
1. Theo @thm:fdet-resolvent với $\lambda = 1$, ta có $(I - A)^{-1} = I + R$ với một nhân liên tục. Đặt $B = -R$. Khi đó $(I - A)(I - B) = I$, nên $C = 0$ và $D_c(1) = 1$. Quy tắc tích cho $D_a(1) D_b(1) = 1$.
2. Toán tử $K$ tự liên hợp trên $L^2$, nên $\lambda_0$ là số thực và $S = I - \lambda_0 K$ tự liên hợp. Nếu $S^2 u = 0$, thì $\lVert Su \rVert_2^2 = \langle u, S^2 u \rangle = 0$. Vậy $N = \ker S$, và cấp của không điểm là số nghiệm độc lập tuyến tính của $u = \lambda_0 K u$.
3. Không gian $N$ là bao tuyến tính của $\cos x$ và $\sin x$, với $\lambda_0 = \frac1\pi$. Cấp là 2, và $D(\lambda) = (1 - \pi\lambda)^2$.
:::

::: answer chk:fdet-traces
1. Ta có $\int_0^1 k_2(x, x) \, dx = \iint k(x, y)^2 \, dx \, dy = \frac19 + \frac{2}{16} + \frac{1}{25} = \frac{497}{1800}$. Mặt khác, $\mu_1 + \mu_2 = \frac{8}{15}$ và $\mu_1\mu_2 = \frac{1}{240}$, nên $\mu_1^2 + \mu_2^2 = \frac{64}{225} - \frac{1}{120} = \frac{497}{1800}$.
2. Tổng của các $\mu_j$ là $\frac12$, và tổng của các tích $\mu_i\mu_j$ với $i < j$ là $\frac{1}{24}$. Vậy $\sum_j \mu_j^2 = \frac14 - \frac{1}{12} = \frac16$.
3. Nhân có số mũ Hölder $\frac12$ và không có số mũ nào lớn hơn, nên không áp dụng được phần 2. Định lý cho công thức với $n \ge 3$.
:::

::: answer chk:fdet-regularized
1. Ta có $\det(I - A) = \frac12 \cdot \frac32 = \frac34$. Vết bằng 0, nên ta cũng có $\det_2(I - A) = \frac34$. Cận là $\exp\big(\frac12 (\frac14 + 1 + \frac14)\big) = e^{3/4} = 2.117$.
2. Theo @thm:fdet-regularized, $f(\lambda) = \det_2(I - \lambda A)$ là hàm nguyên có cấp không vượt quá 2, và hàm này không có không điểm. Vậy @thm:ent-hadamard cho $f = e^g$ với một đa thức $g$ có bậc không vượt quá 2, và $g(0) = 0$ vì $f(0) = 1$. Với hạng hữu hạn, $f'(0) = 0$ theo @eq:fdet-det2-matrix. Các hàm ứng với $A_n \to A$ hội tụ đều khi $\lambda$ bị chặn, nên $f'(0) = 0$ với mọi $A$. Do đó $g'(0) = 0$ và $g(\lambda) = \beta\lambda^2$.
3. Theo @eq:fdet-det2-product, có thêm thừa số $e^{-\operatorname{tr} AB}$. Với hai số $A = B = \frac12$, tích là $(\frac12 e^{1/2})^2 = \frac14 e = .6796$. Nhưng $(I - A)(I - B) = \frac14 = 1 - \frac34$ có $\det_2 = \frac14 e^{3/4} = .5293$.
:::

::: answer chk:fdet-trace-class
1. Ta dùng quy tắc $\operatorname{tr} AB = \operatorname{tr} BA$ của @prop:fdet-trace hai lần. Ta được $\operatorname{tr} CT = \operatorname{tr} (CA)B = \operatorname{tr} B(CA) = \operatorname{tr} (BC)A = \operatorname{tr} A(BC) = \operatorname{tr} TC$.
2. Toán tử $T$ là tích của hai toán tử chéo với các phần tử $|t_n|^{1/2}$ và $t_n |t_n|^{-1/2}$ (bằng 0 khi $t_n = 0$), và cả hai đều là các toán tử Hilbert-Schmidt. Các ma trận hữu hạn $n \times n$ ở góc đầu trong cơ sở chính tắc có các định thức $\prod_{i \le n} (1 + t_i)$. Theo phần 1 của @thm:fdet-trace-class-determinant, chúng hội tụ tới $\det(I + T)$.
3. Ta có $S = -(I + T)^{-1} T$, vì $(I + T)^{-1}(I + T - T) = (I + T)^{-1}$. Đây là một toán tử bị chặn nhân với $T$, nên $S$ thuộc cùng lớp với $T$. Quy tắc tích cho $\det(I + S) = \frac{1}{\det(I + T)}$.
:::

## Bài tập

::: solution exr:fdet-rank-one
Ta có $c_0 = 1$ và $c_1 = \int_0^1 x^2 \, dx = \frac13$. Với $n \ge 2$, ma trận $(x_i x_j)$ có hạng không vượt quá 1, nên $c_n = 0$. Do đó $D(\lambda) = 1 - \frac\lambda3$. Giá trị đặc trưng duy nhất là 3, với các nghiệm $u(x) = cx$.
:::

::: solution exr:fdet-x-plus-y
Lấy $a_1 = x$, $b_1 = 1$, $a_2 = 1$, $b_2 = y$ trong @prop:fdet-degenerate. Khi đó
$$ A = \begin{bmatrix} \frac12 & 1 \\ \frac13 & \frac12 \end{bmatrix} , \qquad D = \det(I - \lambda A) = \Big( 1 - \frac\lambda2 \Big)^2 - \frac{\lambda^2}{3} = 1 - \lambda - \frac{\lambda^2}{12} , \qquad \beta = \Big( \frac12, \frac13 \Big) . $$
Với $D \ne 0$, quy tắc Cramer cho $c_1 = \frac1D \big( \frac12 + \frac{\lambda}{12} \big)$ và $c_2 = \frac{1}{3D}$. Vậy
$$ u(x) = x + \lambda (c_1 x + c_2) = \frac{6(2 - \lambda) \, x + 4\lambda}{12 - 12\lambda - \lambda^2} . $$
Ta có $D = 0$ khi $\lambda = -6 \pm 4\sqrt3$, khoảng $.9282$ và $-12.9282$. Trong trường hợp này, đặt $M = I - \lambda A$ và gọi $M'$ là ma trận phụ hợp của $M$, vậy $M'M = D \cdot I = 0$. Một nghiệm của $Mc = \beta$ sẽ cho $M'\beta = 0$. Nhưng $M'\beta = \big( \frac12 + \frac{\lambda}{12}, \frac13 \big) \ne 0$. Vậy với hai giá trị $\lambda$ này, phương trình không có nghiệm.
:::

::: solution exr:fdet-hadamard-four
1. Ta có $HH^{\mathsf T} = 4I$, nên $|\det H|^2 = 4^4$ và $|\det H| = 16$. Cận là $4^{4/2} = 16$, nên dấu bằng xảy ra.
2. Nếu các hàng phụ thuộc tuyến tính, thì định thức bằng 0 còn cận khác 0. Nếu các hàng độc lập tuyến tính, thì chứng minh cho $|\det A| = \prod_i |l_{ii}|$. Số này bằng cận khi và chỉ khi $l_{ij} = 0$ với mọi $j < i$, tức là khi mỗi hàng $i$ là một bội của $q_i$. Vậy dấu bằng xảy ra khi và chỉ khi các hàng trực giao với nhau từng đôi một.
:::

::: solution exr:fdet-volterra-transpose
1. Nhân bằng $k(x, y)$ với $y \le x$ và bằng 0 với $y > x$. Nhân này liên tục với $x \ne y$ và bị chặn, nên có số mũ 0. Phương trình chuyển vị là $v(x) = \int_x^1 k(y, x) \, v(y) \, dy$. Cho $|k| \le M$ và $|v| \le C$. Bằng quy nạp, $|v(x)| \le C \frac{M^n (1 - x)^n}{n!}$: nếu điều này đúng với $n$, thì $|v(x)| \le M \int_x^1 C \frac{M^n (1 - y)^n}{n!} \, dy = C \frac{M^{n+1} (1 - x)^{n+1}}{(n+1)!}$. Khi $n \to \infty$, ta được $v = 0$.
2. Điều kiện trong phần 2 của định lý luôn được thỏa mãn, vì chỉ có $v = 0$. Vậy $u - Ku = g$ có một nghiệm với mỗi hàm liên tục $g$. Theo phần 1 của định lý, các nghiệm của $u = Ku$ tạo thành một không gian có số chiều 0, nên có đúng một nghiệm.
:::

::: solution exr:fdet-distance
1. Đặt $w(x) = \lambda \int_0^1 |x - y| \, u(y) \, dy$. Tách tích phân tại $x$ và lấy đạo hàm hai lần:
$$ w'(x) = \lambda \int_0^x u - \lambda \int_x^1 u , \qquad w''(x) = 2\lambda u(x) . $$
Vậy $w'(0) = -\lambda\int_0^1 u$ và $w'(1) = \lambda\int_0^1 u$. Ta cũng có $w(0) + w(1) = \lambda\int_0^1 (y + 1 - y) \, u(y) \, dy = w'(1)$. Nếu $u = w$, thì ba phương trình đều đúng. Ngược lại, cho $u$ thỏa mãn ba phương trình ấy. Khi đó $q = u - w$ có $q'' = 0$, $q'(0) + q'(1) = 0$ và $q(0) + q(1) = q'(1)$. Hai phương trình đầu cho thấy $q$ là một hằng số, và phương trình thứ ba cho thấy hằng số này bằng 0.
2. Số $\lambda = 0$ không là giá trị đặc trưng. Đặt $c^2 = 2\lambda$ và $t = x - \frac12$. Các nghiệm của $u'' = c^2u$ là $u = p\cosh ct + q\sinh ct$. Các điều kiện đối xứng đối với phép đổi $t \to -t$, nên mỗi phần đều thỏa mãn chúng.

*Phần lẻ.* Với $u = \sinh ct$, ta có $u(0) + u(1) = 0$ và $u'(0) = u'(1) = c\cosh\frac c2$. Cả hai điều kiện đều nói rằng $\cosh\frac c2 = 0$, nên $c = i(2k + 1)\pi$ và $\lambda = -\frac{(2k+1)^2\pi^2}{2}$ với $k \ge 0$.

*Phần chẵn.* Với $u = \cosh ct$, điều kiện thứ nhất đúng. Điều kiện thứ hai là $2\cosh\frac c2 = c\sinh\frac c2$. Toán tử tự liên hợp, nên $\lambda$ là số thực, và $c$ là số thực hoặc thuần ảo. Với $c > 0$, phương trình là $c\tanh\frac c2 = 2$. Vế trái tăng từ 0 đến $\infty$, nên có đúng một nghiệm, $c = 2.39936$, và $\lambda = 2.878458$. Với $c = i\nu$ và $\nu > 0$, phương trình là $\nu\tan\frac\nu2 = -2$. Vế trái có đạo hàm $\frac{\nu + \sin\nu}{2\cos^2(\nu/2)} > 0$. Vế trái dương trên $(2k\pi, (2k + 1)\pi)$, và tăng từ $-\infty$ đến 0 trên $((2k - 1)\pi, 2k\pi)$. Vậy có đúng một nghiệm trong mỗi khoảng $((2k - 1)\pi, 2k\pi)$, $k \ge 1$, và $\lambda = -\frac{\nu^2}{2}$.

Vậy có đúng một giá trị đặc trưng dương. Các giá trị đặc trưng âm bắt đầu với $-4.9348$, $-15.662$ và $-44.413$, trong đó số thứ nhất và số thứ ba là $-\frac{\pi^2}{2}$ và $-\frac{9\pi^2}{2}$.
:::

::: solution exr:fdet-min-determinant
Mỗi hàm $x \mapsto \min(x, x_j)$ bằng 0 tại 0, hệ số góc của nó giảm từ 1 xuống 0 tại $x_j$, và hàm là hằng số sau $x_j$. Gọi $T$ là ma trận cỡ $n$ với các phần tử 2 trên đường chéo, $-1$ ngay cạnh đường chéo, và với phần tử cuối cùng trên đường chéo là 1 thay cho 2. Khi đó $T \cdot nK_n = \frac1n I$: ở hàng cuối, đẳng thức này nói rằng $k(1, x_j) - k(x_{n-1}, x_j)$ bằng $\frac1n$ với $j = n$ và bằng 0 với $j < n$. Vậy $\det(I - \lambda K_n) = \det(T - \frac{\lambda}{n^2} I) / \det T$.

Viết $2 - \frac{\lambda}{n^2} = 2\cos s$, và cho $d_m = \frac{\sin(m+1)s}{\sin s}$ là định thức cỡ $m$ của @ex:fdet-opening. Phần tử cuối cùng trên đường chéo của $T - \frac{\lambda}{n^2}I$ là $2\cos s - 1$. Ta khai triển theo hàng cuối:
$$ \det \Big( T - \frac{\lambda}{n^2} I \Big) = (2\cos s - 1) \, d_{n-1} - d_{n-2} = d_n - d_{n-1} = \frac{\sin(n+1)s - \sin ns}{\sin s} = \frac{\cos\big((n + \frac12)s\big)}{\cos\frac s2} . $$
Với $s = 0$, giá trị này là $\det T = 1$. Khi $n \to \infty$, ta có $s \to 0$ và $ns \to \sqrt\lambda$, nên giới hạn là $\cos\sqrt\lambda$. Theo @thm:fdet-limit, giới hạn này là $D(\lambda)$.
:::

::: solution exr:fdet-square-sum
*Các ma trận.* Theo @thm:spec-schur, một ma trận $B$ đồng dạng unita với một ma trận tam giác có cùng tổng các bình phương của mọi phần tử và có các trị riêng $\nu_i$ trên đường chéo. Vậy $\sum_i |\nu_i|^2 \le \sum_{i,j} |b_{ij}|^2$.

*Các nhân.* Đặt $B_n = (h \, k(x_i, x_j))$ với $n$ nút và bước $h = \frac{b-a}{n}$. Khi đó
$$ \sum_i |\nu_i(B_n)|^2 \le h^2 \sum_{i,j} |k(x_i, x_j)|^2 \to \iint |k|^2 \, dx \, dy . $$
Lấy hữu hạn không điểm khác nhau $\lambda_1, \dots, \lambda_q$ của $D$ với các cấp $m_1, \dots, m_q$, và các đĩa nhỏ rời nhau quanh các không điểm này, không chứa không điểm nào khác. Các hàm $\det(I - \lambda B_n)$ hội tụ tới $D$ đều trên các tập bị chặn. Theo @thm:argp-hurwitz, với $n$ lớn, chúng có đúng $m_j$ không điểm trong đĩa thứ $j$, đếm theo cấp của chúng. Các không điểm này là các số $\frac{1}{\nu_i(B_n)}$, được lặp lại theo bội của $\nu_i$. Các đĩa có thể nhỏ tùy ý, nên
$$ \sum_{j \le q} m_j \frac{1}{|\lambda_j|^2} \le \iint |k|^2 \, dx \, dy . $$
Theo @thm:fdet-multiplicity, vế trái là tổng của $|\mu|^2$ trên các trị riêng $\frac{1}{\lambda_j}$, kể cả bội. Bất đẳng thức đúng với mỗi tập hữu hạn các không điểm, nên đúng với cả tổng.
:::

::: solution exr:fdet-exponential-coefficients
Hệ số của $\lambda$ là $-c_1$ với
$$ c_1 = \int_0^1 e^{x^2} dx = \sum_{j=0}^\infty \frac{1}{j! \, (2j + 1)} = 1.462652 . $$
Hệ số của $\lambda^2$ là $\frac12 c_2 = \frac12 \big( c_1^2 - \iint e^{2xy} \, dx \, dy \big)$ với
$$ \iint e^{2xy} \, dx \, dy = \sum_{j=0}^\infty \frac{2^j}{j! \, (j + 1)^2} = 1.841936 . $$
Từ đó $\frac12 c_2 = .148707$. Vậy $D(\lambda) = 1 - 1.462652\,\lambda + .148707\,\lambda^2 - \cdots$ Tại $\lambda = \frac12$, đa thức có giá trị $.305851$, và $D(\frac12) = .305786$. Hiệu là khoảng $6.5 \cdot 10^{-5}$.
:::

::: solution exr:fdet-two-intervals
1. Đặt $u(x) = u_1(x)$ trên $[0, 1]$ và $u(x) = u_2(x - 2)$ trên $[2, 3]$. Cho $k(x, y)$ bằng $k_{pq}$ tại các điểm đã tịnh tiến nếu $x$ thuộc đoạn thứ $p$ và $y$ thuộc đoạn thứ $q$. Hàm $k$ này liên tục trên $X \times X$, và hệ là $u - \lambda K u = g$. Định thức là chuỗi @eq:fdet-series với các tích phân trên $X$:
$$ D(\lambda) = \sum_{n \ge 0} \frac{(-\lambda)^n}{n!} \sum_{p_1, \dots, p_n = 1}^{2} \int_0^1 \!\! \cdots \! \int_0^1 \det \big( k_{p_i p_j}(x_i, x_j) \big)_{i,j \le n} \, dx_1 \cdots dx_n . $$
Chứng minh của @thm:fdet-limit dùng bất đẳng thức Hadamard, một công thức cầu phương cho tập ấy (lấy một công thức trên mỗi đoạn), và việc xấp xỉ bằng các đa thức trên tập compact $X^m \subseteq \mathbb{R}^m$. Các chứng minh của @thm:fdet-resolvent và @thm:fdet-zeros chỉ dùng các định thức và các tích phân. Không có gì phụ thuộc vào hình dạng của $X$.
2. Với một công thức có $n$ nút và trọng số $h = \frac1n$ trên mỗi đoạn, đặt $B = (h \, k_{12}(x_i, x_j))$ và $C = (h \, k_{21}(x_i, x_j))$. Khi đó
$$ \begin{bmatrix} I & -\lambda B \\ -\lambda C & I \end{bmatrix} \begin{bmatrix} I & 0 \\ \lambda C & I \end{bmatrix} = \begin{bmatrix} I - \lambda^2 BC & -\lambda B \\ 0 & I \end{bmatrix} , $$
nên ma trận của hệ có định thức $\det(I - \lambda^2 BC)$. Các phần tử của $BC$ là $h \, l_n(x_i, x_j)$ với $l_n(x, y) = h \sum_r k_{12}(x, x_r) \, k_{21}(x_r, y)$, và $l_n \to l$ đều. Theo phần 2 của @thm:fdet-limit, giới hạn là $D_l(\lambda^2)$.
3. Ta có $l(x, y) = \int_0^1 xz \, dz = \frac x2$, nên $D_l(\mu) = 1 - \mu\int_0^1 \frac x2 \, dx = 1 - \frac\mu4$. Định thức là $1 - \frac{\lambda^2}{4}$, và các giá trị đặc trưng là $2$ và $-2$.
:::

::: solution exr:fdet-weak-hs
1. Ta có $|k|^2 \le M^2|x - y|^{-2\alpha}$. Do tính đối xứng, và với $t = y - x$,
$$ \iint |x - y|^{-2\alpha} \, dx \, dy = 2\int_0^1 (1 - t) \, t^{-2\alpha} \, dt = \frac{2}{(1 - 2\alpha)(2 - 2\alpha)} < \infty . $$
Vậy $k \in L^2$, và $K$ là một toán tử Hilbert-Schmidt theo @thm:cst-hilbert-schmidt-kernel.
2. Với $\alpha = \frac12$, tích phân là $2\int_0^1 \frac{1 - t}{t} \, dt = \infty$.
3. Bình phương của chuẩn là $\iint \log^2|x - y| \, dx \, dy = 2\int_0^1 (1 - t)\log^2 t \, dt = 2\big( 2 - \frac14 \big) = \frac72$. Vậy chuẩn là $\sqrt{7/2} = 1.8708$.
:::

::: solution exr:fdet-ab-ba
Lấy các nút với bước $h$, và đặt $A_n = (h \, a(x_i, x_j))$, $B_n = (h \, b(x_i, x_j))$. Các phần tử của $A_nB_n$ là $h \, l_n(x_i, x_j)$ với $l_n(x, y) = h\sum_r a(x, x_r) \, b(x_r, y)$, và $l_n \to l$ đều. Vậy $\det(I - \lambda A_nB_n) \to D_l(\lambda)$ theo phần 2 của @thm:fdet-limit. Theo cùng cách, $\det(I - \lambda B_nA_n) \to D_m(\lambda)$. Theo @lem:fdet-sylvester, hai định thức của các ma trận bằng nhau, nên $D_l = D_m$.

Các không điểm và cấp của chúng bằng nhau. Theo @thm:fdet-multiplicity, $AB$ và $BA$ có cùng các trị riêng khác 0 với cùng các bội.
:::

::: solution exr:fdet-fourth-powers
Vì $k(x, y) = k(y, x)$, ta có
$$ \int_0^1 k_2(x, x) \, dx = \iint k(x, y)^2 \, dx \, dy = 2\int_0^1 (1 - y)^2 \int_0^y x^2 \, dx \, dy = \frac23\int_0^1 y^3(1 - y)^2 \, dy = \frac23 \cdot \frac{1}{60} = \frac{1}{90} . $$
Nhân là Lipschitz, nên @eq:fdet-trace-formula đúng với $n = 2$. Các trị riêng là $\frac{1}{n^2\pi^2}$, nên $\sum_n \frac{1}{n^4\pi^4} = \frac{1}{90}$ và $\sum_n \frac{1}{n^4} = \frac{\pi^4}{90}$.

Từ $D(\lambda) = 1 - \frac\lambda6 + \frac{\lambda^2}{120} - \cdots = \prod_j (1 - \lambda\mu_j)$, ta đọc được $\sum_j \mu_j = \frac16$ và $\sum_{i<j} \mu_i\mu_j = \frac{1}{120}$. Vậy $\sum_j \mu_j^2 = \frac{1}{36} - \frac{1}{60} = \frac{1}{90}$.
:::

::: solution exr:fdet-gauss-kernel
1. Các giá trị với 2, 4, 6 và 8 nút là $.121646$, $.117047689$, $.117043444278$ và $.117043442863$. Với nhiều nút hơn, giá trị cuối không thay đổi trong 12 chữ số. Các sai số là khoảng $5 \cdot 10^{-3}$, $4 \cdot 10^{-6}$, $1 \cdot 10^{-9}$ và $2 \cdot 10^{-13}$.
2. Hàm `Zero` với 8 hoặc 16 nút cho $1.15628100$ và $7.92276100$.
3. Các tổng cho $.115977$ với $n = 8$ và $.116778$ với $n = 16$. Các sai số là $1.1 \cdot 10^{-3}$ và $2.7 \cdot 10^{-4}$. Nếu $n$ tăng gấp đôi, sai số chỉ được chia cho 4. Công thức Gauss với $n$ nút chính xác với các đa thức có bậc nhỏ hơn $2n$, và ngay với $n$ nhỏ, nhân đã ở gần các đa thức như vậy.
:::

::: solution exr:fdet-lean
Phần 1 nhân ma trận khối với một ma trận tam giác theo hai thứ tự. Phần 2 lấy $A_{ir} = -\lambda \, a_r(x_i)$ và $B_{rj} = b_r(x_j) \, w_j$. Các tên $A$ và $B$ trong đoạn mã là các ma trận này, và $z$ là $\lambda$.

```lean
import Mathlib.LinearAlgebra.Matrix.SchurComplement
import Mathlib.Analysis.Complex.Basic

open Matrix

theorem det_two_orders {m n : Type*} [Fintype m] [DecidableEq m]
    [Fintype n] [DecidableEq n] (A : Matrix m n ℂ) (B : Matrix n m ℂ) :
    (1 + A * B).det = (1 + B * A).det := by
  have h1 : fromBlocks 1 (-A) B 1 * fromBlocks 1 A 0 1
      = fromBlocks 1 0 B (1 + B * A) := by
    simp [fromBlocks_multiply, add_comm]
  have h2 : fromBlocks 1 A 0 1 * fromBlocks 1 (-A) B 1
      = fromBlocks (1 + A * B) 0 B 1 := by
    simp [fromBlocks_multiply]
  have e1 := congrArg det h1
  have e2 := congrArg det h2
  simp only [det_mul, det_fromBlocks_zero₂₁, det_fromBlocks_zero₁₂,
    det_one, one_mul, mul_one] at e1 e2
  rw [← e2, ← e1]

theorem det_degenerate {n N : ℕ} (a b : Fin N → ℝ → ℂ)
    (x : Fin n → ℝ) (w : Fin n → ℂ) (z : ℂ) :
    (1 - z • (of fun i j => (∑ r, a r (x i) * b r (x j)) * w j)).det =
      (1 - z • (of fun r s => ∑ i, w i * b r (x i) * a s (x i))).det := by
  let A : Matrix (Fin n) (Fin N) ℂ := of fun i r => -z * a r (x i)
  let B : Matrix (Fin N) (Fin n) ℂ := of fun r j => b r (x j) * w j
  have h1 : 1 - z • (of fun i j => (∑ r, a r (x i) * b r (x j)) * w j)
      = 1 + A * B := by
    rw [sub_eq_add_neg]
    refine congrArg _ (Matrix.ext fun i j => ?_)
    simp only [A, B, Matrix.neg_apply, Matrix.smul_apply, Matrix.of_apply,
      Matrix.mul_apply, smul_eq_mul, Finset.sum_mul, Finset.mul_sum,
      ← Finset.sum_neg_distrib]
    exact Finset.sum_congr rfl fun r _ => by ring
  have h2 : 1 - z • (of fun r s => ∑ i, w i * b r (x i) * a s (x i))
      = 1 + B * A := by
    rw [sub_eq_add_neg]
    refine congrArg _ (Matrix.ext fun r s => ?_)
    simp only [A, B, Matrix.neg_apply, Matrix.smul_apply, Matrix.of_apply,
      Matrix.mul_apply, smul_eq_mul, Finset.mul_sum,
      ← Finset.sum_neg_distrib]
    exact Finset.sum_congr rfl fun i _ => by ring
  rw [h1, h2, det_two_orders]
```
:::

::: solution exr:fdet-real-kernel
1. Cho $u = u_1 + iu_2$ với $u_1, u_2$ thực. Vì $k$ thực, $Ku_1$ và $Ku_2$ là phần thực và phần ảo của $Ku$. Vậy $u = Ku$ khi và chỉ khi $u_1 = Ku_1$ và $u_2 = Ku_2$. Lấy một cơ sở của không gian các nghiệm. Các phần thực và phần ảo của các hàm trong cơ sở này là các nghiệm và sinh ra không gian ấy, nên có thể chọn một cơ sở từ chúng. Điều tương tự đúng với các nghiệm của $v = K^{\mathsf T}v$. Số $\int gv$ tuyến tính theo $v$. Vậy số này bằng 0 với mọi nghiệm $v$ nếu nó bằng 0 với các hàm của một cơ sở thực, và $g$ có thể là phức.
2. Cho $u = u_1 + iu_2$ và $g = g_1 + ig_2$. Phần thực và phần ảo của $u - \lambda Ku = g$ là
$$ u_1 - \lambda_1 Ku_1 + \lambda_2 Ku_2 = g_1 , \qquad u_2 - \lambda_2 Ku_1 - \lambda_1 Ku_2 = g_2 . $$
Với các nút và bước $h$, đặt $B = (h \, k(x_i, x_j))$. Ma trận của hệ là $M = \begin{bmatrix} I - \lambda_1 B & \lambda_2 B \\ -\lambda_2 B & I - \lambda_1 B \end{bmatrix}$. Với $J = \begin{bmatrix} I & iI \\ I & -iI \end{bmatrix}$, ta tính được
$$ JM = \begin{bmatrix} I - \lambda B & 0 \\ 0 & I - \bar\lambda B \end{bmatrix} J . $$
Ma trận $J$ khả nghịch, nên $\det M = \det(I - \lambda B) \det(I - \bar\lambda B)$. Khi qua giới hạn, định thức của hệ là $D(\lambda) \, D(\bar\lambda)$. Các số $c_n$ của $D$ là thực, nên $D(\bar\lambda) = \overline{D(\lambda)}$, và tích là $|D(\lambda)|^2$.
:::

::: solution exr:fdet-step
1. Đặt $M = \max(1, |c|)$. Bất đẳng thức Hadamard cho $|c_n| \le M^n n^{n/2}$, nên chuỗi hội tụ như trong @thm:fdet-limit. Với $x_1 < \dots < x_n$, ma trận $(k(x_i, x_j))$ là tam giác dưới với các phần tử $c$ trên đường chéo, nên định thức của nó là $c^n$. Một thứ tự khác của các điểm cho cùng số ấy. Các điểm có $x_i = x_j$ với một cặp $i \ne j$ nào đó tạo thành một tập có độ đo 0. Vậy $c_n = c^n$ và $D(\lambda) = \sum_n \frac{(-\lambda c)^n}{n!} = e^{-c\lambda}$.
2. Phương trình $u = \lambda Ku$ là $u(x) = \lambda\int_0^x u$, nên $u' = \lambda u$ và $u(0) = 0$, và $u = 0$. Định lý được phát biểu cho các nhân liên tục, còn nhân này có một bước nhảy. Vậy không có gì nói rằng $c = \int k(x, x) \, dx$ là tổng của các trị riêng, vốn bằng 0. Với cơ sở đã cho, ta được
$$ \langle e_0, Ke_0 \rangle = \int_0^1 x \, dx = \frac12 , \qquad \langle e_n, Ke_n \rangle = \int_0^1 \!\! \int_0^x e^{-2\pi in(x - y)} \, dy \, dx = \frac{1}{2\pi in} \quad (n \ne 0) . $$
Các số hạng $n$ và $-n$ triệt tiêu nhau, nên tổng là $\frac12$. Tổng này không hội tụ tuyệt đối. Theo @prop:fdet-trace, $K$ không phải là một tích của hai toán tử Hilbert-Schmidt, và định lý Lidskii cũng không áp dụng được. Số $\frac12$ là trung bình của hai giá trị 0 và 1 ở hai bên đường chéo.
3. Toán tử $K$ có một nhân trong $L^2$ và không có trị riêng nào, có thể trừ 0. Vậy $\det_2(I - \lambda K) = e^{\beta\lambda^2}$ theo phần 2 của @chk:fdet-regularized. Với hạng hữu hạn, hệ số của $\lambda^2$ là $-\frac12\operatorname{tr} A^2$, theo @eq:fdet-det2-matrix và $(1 - z)e^z = 1 - \frac{z^2}{2} - \cdots$. Do tính liên tục, $\beta = -\frac12\operatorname{tr} K^2$, và theo @exr:fdet-det2-product, số này là $-\frac12\iint k(x, y) \, k(y, x) \, dx \, dy = 0$. Vậy $\det_2(I - \lambda K) = 1$. Ta cũng có $D(\lambda) \, e^{\lambda c} = 1$ với mỗi $c$. Như vậy, cách chọn sai trên đường chéo bị triệt tiêu.
:::

::: solution exr:fdet-det2-product
1. Với hạng hữu hạn, đây là @eq:fdet-det2-product với $C = A + B - AB$. Cho $A_n \to A$ và $B_n \to B$ theo chuẩn Hilbert-Schmidt, với hạng hữu hạn. Khi đó $C_n \to C$, và ba định thức chính quy hóa hội tụ theo @thm:fdet-regularized. Theo @prop:fdet-trace,
$$ |\operatorname{tr} A_nB_n - \operatorname{tr} AB| \le \lVert A_n - A \rVert_{\mathrm{HS}} \lVert B_n \rVert_{\mathrm{HS}} + \lVert A \rVert_{\mathrm{HS}} \lVert B_n - B \rVert_{\mathrm{HS}} \to 0 . $$
2. Theo chứng minh của @prop:fdet-trace, $\operatorname{tr} AB = \sum_n \langle A^*e_n, Be_n \rangle$. Đây là tích trong của $A^*$ và $B$ ứng với chuẩn Hilbert-Schmidt. Chuẩn này là chuẩn của nhân trong $L^2$, và một chuẩn xác định tích trong của nó. Nhân của $A^*$ là $\overline{a(y, x)}$. Vậy $\operatorname{tr} AB = \iint a(y, x) \, b(x, y) \, dx \, dy$, và ta có thể đổi tên $x$ và $y$ cho nhau.
3. Đặt $B = -A$ trong phần 1. Khi đó $(I - A)(I + A) = I - A^2$ và $-\operatorname{tr} AB = \operatorname{tr} A^2$. Vậy $\det_2(I - A^2) = \det_2(I - A) \det_2(I + A) \, e^{\operatorname{tr} A^2}$. Bây giờ $T = -A^2$ là một tích của hai toán tử Hilbert-Schmidt, và @def:fdet-trace-class-determinant cho $\det(I - A^2) = \det_2(I - A^2) \, e^{-\operatorname{tr} A^2}$.
:::

::: solution exr:fdet-derivative
1. Theo @thm:fdet-multiplicity, không gian $N$ có số chiều 1. Không gian này chứa $\ker(I - \lambda_0K) \ne 0$, nên cả hai đều là tập các bội của $u$. Trong chứng minh của @thm:fdet-multiplicity, ta có $C[a, b] = N \oplus R$ với $R = \operatorname{ran}(I - \lambda_0K)^p$, nên $R$ có đối chiều $\dim N = 1$. Không gian $R$ là tập con của $\operatorname{ran}(I - \lambda_0K)$, và theo @prop:fred-solvability, ảnh này có đối chiều $\dim\ker(I - \lambda_0K) = 1$. Vậy $R = \operatorname{ran}(I - \lambda_0K)$. Vì $u \ne 0$ thuộc $N$, ta có $u \notin R$. Theo @thm:fdet-alternative, các nghiệm của phương trình chuyển vị là các bội của $v$, và $R$ là tập mọi $g$ với $\int gv = 0$. Vậy $\int uv \ne 0$.
2. Đặt $F(\lambda, t) = D_{k_t}(\lambda)$. Mỗi số hạng của chuỗi này là một đa thức của $\lambda$ và $t$, và theo bất đẳng thức Hadamard, chuỗi hội tụ đều khi $\lambda$ và $t$ bị chặn. Vậy $F$ liên tục, và chỉnh hình theo từng biến. Chọn một đường tròn $\Gamma$ quanh $\lambda_0$ sao cho $\lambda_0$ là không điểm duy nhất của $F(\cdot, 0)$ trên $\Gamma$ và bên trong $\Gamma$. Với $|t|$ nhỏ, hàm $F(\cdot, t)$ không có không điểm nào trên $\Gamma$. Theo @thm:argp-hurwitz, hàm này có đúng một không điểm $\lambda(t)$ ở bên trong. Định lý thặng dư cho
$$ \lambda(t) = \frac{1}{2\pi i}\oint_\Gamma \lambda \, \frac{\partial_\lambda F(\lambda, t)}{F(\lambda, t)} \, d\lambda . $$
Hàm dưới dấu tích phân liên tục theo $(\lambda, t)$ và chỉnh hình theo $t$, nên $\lambda(t)$ chỉnh hình.
3. Gọi $D_t(x, y; \lambda)$ là định thức con thứ nhất của $k_t$. Trong chứng minh của @thm:fdet-zeros, ta có $p \le m - 1 = 0$, nên $D_0(x, y; \lambda_0)$ không đồng nhất bằng 0 như một hàm của $x$ và $y$. Cố định $y$ sao cho $u_0(x) = D_0(x, y; \lambda_0)$ không phải là hàm không, và đặt $u_t(x) = D_t(x, y; \lambda(t))$. Theo @eq:fdet-minor và $D_{k_t}(\lambda(t)) = 0$, ta có $u_t = \lambda(t)K_tu_t$. Chuỗi của định thức con thứ nhất hội tụ đều với $t$ nhỏ, nên $u_t \to u_0$ đều. Hàm $u_0$ là một bội của $u$, và khẳng định không thay đổi nếu ta nhân $u$ với một hằng số khác 0. Vậy ta có thể lấy $u_0 = u$. Nhân $u_t = \lambda(t)(K + tH)u_t$ với $v$ rồi lấy tích phân. Vì $\int (Ku_t)v = \int u_t \, K^{\mathsf T}v = \frac{1}{\lambda_0}\int u_tv$, ta được
$$ \Big( 1 - \frac{\lambda(t)}{\lambda_0} \Big)\int u_tv = t \, \lambda(t)\int (Hu_t) \, v , \qquad \frac{\lambda(t) - \lambda_0}{t} = - \lambda_0\lambda(t) \, \frac{\int (Hu_t) \, v}{\int u_tv} . $$
Cho $t \to 0$.
4. Ở đây $\lambda_0 = 3$ và $u = v = x$, nên $\lambda'(0) = -9 \, \frac{(1/2)^2}{1/3} = -\frac{27}{4}$. Kiểm tra trực tiếp: nhân $k_t(x, y) = xy + t$ có định thức $(1 - \frac\lambda3)(1 - \lambda t) - \frac{\lambda^2t}{4}$. Lấy đạo hàm theo $t$ tại $t = 0$ và $\lambda = 3$: $-\frac13\lambda'(0) - \frac94 = 0$.
:::

::: solution exr:fdet-circle-kernel
1. Bằng quy nạp, bậc của $z^{2^j}Q_j$ là $2^{j+1} - 1$, và lũy thừa thấp nhất của đa thức này là $z^{2^j}$. Vậy các số hạng của $P_j$ và của $\pm z^{2^j}Q_j$ không trùng nhau về lũy thừa, và mọi hệ số là $\pm 1$. Với $|z| = 1$, ta có $|p + q|^2 + |p - q|^2 = 2|p|^2 + 2|q|^2$, nên $|P_{j+1}|^2 + |Q_{j+1}|^2 = 2(|P_j|^2 + |Q_j|^2)$, bắt đầu với giá trị 2 khi $j = 0$.
2. Theo phần 1, $|P_j(e^{it})| \le 2^{(j+1)/2}$. Vậy số hạng thứ $j$ có độ lớn không vượt quá $\sqrt2 \, j^{-2}$, và chuỗi hội tụ đều. Hàm $e$ liên tục và có chu kỳ $2\pi$.
3. Số hạng thứ $j$ chứa các tần số $2^j, \dots, 2^{j+1} - 1$, và các $j$ khác nhau có các tần số khác nhau. Ta được phép lấy tích phân từng số hạng của chuỗi. Vậy hệ số Fourier $\hat e(n) = \frac{1}{2\pi}\int_0^{2\pi} e(t) \, e^{-int} \, dt$ là $\pm j^{-2} \, 2^{-j/2}$ với $2^j \le n < 2^{j+1}$, $j \ge 1$, và bằng 0 với mọi $n$ khác. Với $u(y) = e^{iny}$,
$$ \int_0^{2\pi} e(x - y) \, e^{iny} \, dy = e^{inx}\int_0^{2\pi} e(t) \, e^{-int} \, dt = 2\pi \, \hat e(n) \, e^{inx} . $$
Các hàm $e^{inx}$ là một hệ trực giao đầy đủ, nên các trị riêng khác 0 là các số khác 0 trong các số $2\pi\hat e(n)$, và số các $n$ cho cùng một trị riêng bằng bội của trị riêng ấy. Có $2^j$ số $n$ ứng với mỗi $j$, nên
$$ \sum_n |\mu_n| = 2\pi\sum_{j \ge 1} 2^j \, \frac{2^{-j/2}}{j^2} = 2\pi\sum_{j \ge 1} \frac{2^{j/2}}{j^2} = \infty . $$
Tổng của các bình phương là $4\pi^2\sum_j j^{-4}$, và tổng này hữu hạn, như @exr:fdet-square-sum nói.
:::
