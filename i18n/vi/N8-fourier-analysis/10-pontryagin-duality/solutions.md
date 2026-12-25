---
title: "Lời giải"
source: content/N8-fourier-analysis/10-pontryagin-duality/solutions.md
source_hash: "a1c2b146"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pont-examples
1. Phương trình cho $\chi(0) = 1$ và $\chi(n) = \chi(1)^n$ với mọi $n \in \mathbb{Z}$.
2. Các giá trị là $3$ và $\frac13$.
3. Không. Nó bằng $0$ tại $x = \frac{1}{4\xi}$, còn một nghiệm có môđun $1$.
:::

::: answer chk:pont-lca
1. $\mathbb{T}^2$ là compact, $\mathbb{Z}$ rời rạc, và $\mathbb{R} \times \mathbb{Z}/2\mathbb{Z}$ không compact cũng không rời rạc.
2. Nó là $N$ tại $0$ và $0$ ở những chỗ khác.
3. $(f * f)(x)$ là độ dài của $[0, 1] \cap [x - 1, x]$. Nó là $x$ trên $[0, 1]$, $2 - x$ trên $[1, 2]$ và $0$ ở những chỗ khác.
:::

::: answer chk:pont-dual
1. Với $\xi \in \mathbb{Z}$, vì $\chi_\xi(1) = e^{2\pi i \xi}$.
2. Lấy $K = \{1\}$. Vì $|e^{i\theta} - 1| = 2 \big| \sin \frac{\theta}{2} \big|$, số cần tìm là $\varepsilon = 2 \sin \frac{\pi}{12}$.
3. Nó là $\varphi_\chi$ với $\chi = 1$, nên @eq:pont-multiplicative áp dụng được.
:::

::: answer chk:pont-fourier
1. $\hat f(1) = \int_G f(x) \, dx$.
2. Có, theo phần 2 của @thm:pont-compact-discrete.
3. Trên đường chéo $e^{i(n_1 \theta_1 + n_2 \theta_2)}$ là $e^{i(n_1 + n_2)\theta}$. Nó là hằng khi $n_2 = -n_1$.
:::

::: answer chk:pont-positive-definite
1. Theo @eq:pont-positive-bound $|\varphi(x)| \le \varphi(0) = 0$.
2. Không. Giá trị của nó tại $0$ là $0$, nhưng nó không phải là hàm không.
3. Khối lượng đơn vị $\delta_0$ tại $\xi = 0$.
:::

::: answer chk:pont-plancherel
1. Thừa số trên $\mathbb{T}$ là $2\pi$, nên mỗi điểm của $\mathbb{Z}$ có khối lượng $\frac{1}{2\pi}$.
2. Đó là $\sum_n 4^{-|n|} = \frac{1}{2\pi} \int_{-\pi}^{\pi} \frac{9}{(5 - 4\cos\theta)^2} \, d\theta$. Vế trái là $1 + 2 \cdot \frac13 = \frac53$.
3. Ta cần $\frac{1}{100 h} = h$, nên $h = \frac{1}{10}$.
:::

::: answer chk:pont-duality
1. $e_\theta(n) = e^{in\theta}$ trên $\mathbb{Z}$, và $e_\theta e_\eta = e_{\theta + \eta}$.
2. $H^\perp$ là tập các góc $\frac{2\pi k}{5}$, $0 \le k < 5$. Ánh xạ $\theta \mapsto 5\theta$ cho $\mathbb{T}/H^\perp \cong \mathbb{T}$, đối ngẫu của $5\mathbb{Z} \cong \mathbb{Z}$.
3. Có. Theo @thm:pont-duality nó là $G = \hat{\mathbb{Q}}$, và nó compact theo @thm:pont-compact-discrete.
:::

::: answer chk:pont-link-p3
1. $\frac12(\delta_1 + \delta_{-1})$. Biến ngẫu nhiên là $1$ hoặc $-1$, mỗi giá trị với xác suất $\frac12$.
2. Ma trận ứng với các điểm này có các hàng $(1, \frac34, 0)$, $(\frac34, 1, \frac34)$, $(0, \frac34, 1)$. Định thức của nó là $\frac{7}{16} - \frac{9}{16} = -\frac18 < 0$.
3. Hàm dưới dấu tích phân là $0$ với $s < |t|$. Vậy tích phân là $\int_{|t|}^\infty (s - |t|) e^{-s} \, ds = e^{-|t|} \int_0^\infty u e^{-u} \, du = e^{-|t|}$.
:::

## Lời giải

::: solution exr:pont-z6
Các đặc trưng là $\chi_k(j) = e^{2\pi i jk/6}$, với các giá trị $\chi_k(1) = e^{\pi i k/3}$ với $k = 0, \dots, 5$. Nhóm đối ngẫu được sinh bởi $\chi_1$ và bởi $\chi_5$. Vì $\chi_k(3) = (-1)^k$, các đặc trưng bằng $1$ trên $\{0, 3\}$ là $\chi_0, \chi_2, \chi_4$.
:::

::: solution exr:pont-torus
Vì $A$ có các phần tử nguyên, $\theta \mapsto A\theta$ được xác định tốt trên $\mathbb{R}^m / 2\pi\mathbb{Z}^m$. Ta có $n \cdot A\theta = (A^{\mathsf T} n) \cdot \theta$, và do đó $\chi_n(A\theta) = e^{i (A^{\mathsf T} n) \cdot \theta} = \chi_{A^{\mathsf T} n}(\theta)$.
:::

::: solution exr:pont-circle-haar
Tích phân là $1$ khi $n = 0$. Với $n \ne 0$ nó là $0$ theo @eq:pont-orthogonal. Ảnh $\mu'$ của $\mu$ qua $z \mapsto z^2$ có khối lượng $1$. Nó bất biến qua phép nhân với $w^2$, vì $\mu$ bất biến qua phép nhân với $w$. Mọi điểm của đường tròn là một bình phương, nên $\mu'$ là một độ đo Haar có khối lượng $1$, và $\mu' = \mu$.
:::

::: solution exr:pont-dual-z
Cho $H$ là một nhóm con đóng của $\mathbb{T}$. Linh hóa tử $H^\perp$ là một nhóm con của $\mathbb{Z}$, nên nó là $m\mathbb{Z}$ với $m \ge 0$. Theo phần 2 của @prop:pont-subgroups $H = (H^\perp)^\perp$ là tập các $\theta$ với $m\theta \in 2\pi\mathbb{Z}$. Với $m = 0$ đây là $\mathbb{T}$. Với $m \ge 1$ đó là nhóm của $m$ góc $\frac{2\pi k}{m}$.

Phần 2 dùng tính đối ngẫu cho $\mathbb{T}/H$. Kết quả cũng rõ ràng khi không có nó. Nếu $H$ có các góc dương nhỏ tùy ý, $H$ trù mật và bằng $\mathbb{T}$. Nếu không thì $H$ được sinh bởi góc dương nhỏ nhất $a \le 2\pi$ của nó, và $2\pi$ là một bội của $a$.
:::

::: solution exr:pont-dual-r
Lôgarit là một đẳng cấu nhóm tôpô từ $G$ lên $\mathbb{R}$. Với $t = \log x$ nó đưa $\frac{dx}{x}$ đến $dt$. Vậy các đặc trưng là $x \mapsto x^{i\lambda} = e^{i\lambda t}$ với $\lambda \in \mathbb{R}$. Vì $\lambda = 2\pi \xi$, độ đo đối ngẫu là $\frac{d\lambda}{2\pi}$. Biến đổi là
$$ \hat f(\lambda) = \int_0^\infty x e^{-x} x^{-i\lambda} \, \frac{dx}{x} = \int_0^\infty x^{-i\lambda} e^{-x} \, dx = \Gamma(1 - i\lambda) . $$
:::

::: solution exr:pont-total-mass
1. Ta có $\hat 1(\chi) = \int_G \overline{\chi} \, d\mu$. Số này là $M$ khi $\chi = 1$ và $0$ với mọi $\chi$ khác theo @eq:pont-orthogonal. Nhóm $\hat G$ rời rạc, và mỗi điểm có cùng khối lượng đối ngẫu $c$. Công thức nghịch đảo cho hàm $1$ cho $1 = cM$.
2. Cho $f(0) = 1$ và $f(x) = 0$ với $x \ne 0$. Khi đó $\hat f(\chi) = m$ với mỗi $\chi$, và hàm này khả tích trên nhóm compact $\hat G$. Công thức nghịch đảo tại $0$ cho $1 = m \, \nu(\hat G)$, trong đó $\nu$ là độ đo đối ngẫu.
:::

::: solution exr:pont-exp-positive
Với $x \ge 0$ ta được $(f * f^*)(x) = \int f(x + y) f(y) \, dy = \int_0^\infty e^{-x - 2y} \, dy = \frac12 e^{-x}$. Với $x < 0$ tích phân lấy trên $y > -x$, và nó là $\frac12 e^{x}$. Vậy $e^{-|x|} = 2 (f * f^*)(x)$. Phép tính trong @eq:pont-square đúng cho $f$ này, vì mọi tích phân hội tụ tuyệt đối.
:::

::: solution exr:pont-schur
Cố định các điểm $x_j$, và cho $a_{jk} = \varphi(x_j - x_k)$ và $b_{jk} = \psi(x_j - x_k)$. Ma trận $(b_{jk})$ là Hermite và nửa xác định dương. Theo định lý phổ $b_{jk} = \sum_l v_{lj} \overline{v_{lk}}$ với các số phức $v_{lj}$ nào đó. Do đó
$$ \sum_{j, k} a_{jk} b_{jk} \, z_j \overline{z_k} = \sum_l \sum_{j, k} a_{jk} \, (z_j v_{lj}) \, \overline{(z_k v_{lk})} \ge 0 . $$
Vậy $\varphi\psi$ là xác định dương, và mọi lũy thừa $\varphi^n$ cũng vậy. Các tổng riêng của $e^\varphi = \sum_n \frac{\varphi^n}{n!}$ là xác định dương, và giới hạn của chúng cũng vậy.
:::

::: solution exr:pont-which
- $\cos^2 2\pi x = \frac12 + \frac12 \cos 4\pi x$ là xác định dương, với độ đo $\frac12 \delta_0 + \frac14 (\delta_2 + \delta_{-2})$.
- $\frac{1}{1 + x^2}$ là xác định dương, với mật độ $\pi e^{-2\pi|\xi|}$. Thật vậy, $2\pi \int_0^\infty e^{-2\pi\xi} \cos 2\pi x\xi \, d\xi = \frac{1}{1 + x^2}$.
- $e^{-x^4}$ thì không. Giả sử $\nu$ biểu diễn nó. Khi đó $\int \frac{4 \sin^2 \pi x\xi}{x^2} \, d\nu(\xi) = \frac{2 - 2e^{-x^4}}{x^2}$, và số này dần tới $0$ khi $x \to 0$. Theo bổ đề Fatou $\int 4\pi^2 \xi^2 \, d\nu(\xi) = 0$, nên $\nu$ là một bội của $\delta_0$, và hàm này sẽ là hằng.
- $\varphi(x) = \cos 2\pi x - \frac12$ thì không. Ta có $\varphi(0) = \frac12$ và $\varphi(\frac12) = -\frac32$, trái với @eq:pont-positive-bound.
:::

::: hint exr:pont-dual-examples
Trong phần 1 có $a > 0$ với $\int_0^a \chi \ne 0$, vì nếu không thì $\chi = 0$ hầu khắp nơi. Sau đó dùng công thức thứ nhất trong chứng minh của @thm:pont-dual-examples. Trong phần 2 lấy một cơ sở của $\mathbb{R}$ trên $\mathbb{Q}$ có chứa $1$. Nó cho một ánh xạ $\mathbb{Q}$-tuyến tính $g \colon \mathbb{R} \to \mathbb{Q}$ với $g(1) = 0$ và $g \ne 0$, nên $g$ là toàn ánh. Khi đó $\chi = e^{2\pi i g}$ bằng $1$ trên $\mathbb{Q}$. Nếu nó liên tục, nó sẽ bằng $1$ khắp nơi, nhưng $g(x) = \frac12$ với một $x$ nào đó.
:::

::: hint exr:pont-compact-discrete
Trong phần 1 không gian $L^2(G)$ khả li, và theo @eq:pont-orthogonal các đặc trưng là một hệ trực chuẩn trong đó. Trong phần 2 cho $x_1, x_2, \dots$ là các điểm của $G$. Chứng tỏ rằng $d(\chi, \psi) = \sum_k 2^{-k} |\chi(x_k) - \psi(x_k)|$ là một mêtric cho tôpô của sự hội tụ tại mỗi điểm.
:::

::: hint exr:pont-plancherel
Các tổ hợp tuyến tính hữu hạn của các đặc trưng lập thành một đại số chứa các hằng số và đóng với phép lấy liên hợp. Theo định lý Stone-Weierstrass nó trù mật trong $C(G)$, nên các đặc trưng là một cơ sở trực chuẩn của $L^2(G)$. Điều này cho @eq:pont-plancherel, và ánh xạ là toàn ánh vì mọi họ hệ số bình phương khả tổng đều xuất hiện. Nếu $\sum |\hat f(\chi)| < \infty$, chuỗi $\sum \hat f(\chi) \chi$ hội tụ đều đến một hàm có biến đổi $\hat f$. Một hàm trong $L^1(G)$ có biến đổi $0$ là $0$, vì tích phân của nó với mọi hàm liên tục bằng không.
:::

::: hint exr:pont-duality
Cho $K = \hat{\hat G}$. Nó là compact, và $x \mapsto e_x$ là một phép đồng phôi từ $G$ lên một nhóm con đóng $A$ của $K$. Với $\gamma \in \hat G$ cho $E_\gamma(\omega) = \omega(\gamma)$ trên $K$. Các hàm $E_\gamma$ tách các điểm của $K$, nên các tổ hợp tuyến tính của chúng trù mật trong $C(K)$. Với $\gamma \ne 1$ tích phân của $E_\gamma$ là $0$ đối với độ đo Haar của $K$, và cũng vậy đối với độ đo Haar của $A$. Vậy hai độ đo có khối lượng $1$ này trùng nhau. Nếu $A \ne K$, một hàm liên tục $g \ge 0$ với $g = 0$ trên $A$ và $g \ne 0$ cho một mâu thuẫn.
:::

::: hint exr:pont-krein
Dạng $\langle z, w \rangle = \sum_{j,k} \varphi(x_j - x_k) z_j \overline{w_k}$ trên $\mathbb{C}^3$ ứng với các điểm $x, y, 0$ là nửa xác định dương. Áp dụng bất đẳng thức Cauchy-Schwarz cho $z = (1, -1, 0)$ và $w = (0, 0, 1)$. Vế phải của khẳng định chỉ phụ thuộc vào $x - y$.
:::

::: hint exr:pont-pontryagin
1. Mở rộng một đặc trưng từ $H$ lên $H + \mathbb{Z}x$. Nếu $n \ge 1$ là số nhỏ nhất với $nx \in H$, giá trị tại $x$ là một căn bậc $n$ của $\chi(nx)$; nếu không có số nào như vậy, giá trị nào cũng được. Sau đó dùng bổ đề Zorn. Các hàm $e_x$ tách các điểm của nhóm compact $\hat G$, nên các tổ hợp tuyến tính của chúng trù mật trong $C(\hat G)$. Theo @eq:pont-orthogonal một đặc trưng khác của $\hat G$ sẽ trực giao với tất cả chúng.
2. Hạch $f(x - y)$ liên tục trên $G \times G$. Các không gian riêng ứng với các trị riêng $\ne 0$ có số chiều hữu hạn. Các phép tịnh tiến tác động lên chúng bằng các toán tử unita giao hoán với nhau, và một vectơ riêng chung là một bội của một đặc trưng. Nếu mọi đặc trưng bằng $1$ tại $x$, thì $\tau_x(f * g) = f * g$ với mọi $f$ như vậy và mọi $g$. Cho $g$ tiến đến một khối lượng đơn vị, và chọn $f$ có giá nhỏ quanh $0$.
:::

::: hint exr:pont-weil
1. Với $F \in C_c(G/H)$ lấy $g \ge 0$ trong $C_c(G)$ với $g^\flat > 0$ trên giá của $F$, và chia $g \cdot (F \circ \pi)$ cho $g^\flat \circ \pi$. Phiếm hàm $f^\flat \mapsto \int_G f$ được xác định tốt, vì $\int_G u \cdot (f^\flat \circ \pi) = \int_G f \cdot (u^\flat \circ \pi)$. Chọn $u$ với $u^\flat = 1$ trên ảnh của giá của $f$.
2. Biến đổi của $f^\flat$ trên $\widehat{G/H} \cong H^\perp$ là hạn chế của $\hat f$. Công thức nghịch đảo cho $f^\flat$ tại $0$ là công thức $\int_H f = \int_{H^\perp} \hat f$. Lấy $f \in C_c(G)$ với $\hat f$ khả tích trên $H^\perp$.
:::

::: solution exr:pont-scaling-compute
Các sai số lớn nhất, do phép thử của gói chương trình tính ra, là:

| $N$ | $16$ | $64$ | $256$ | $1024$ |
| --- | --- | --- | --- | --- |
| Hàm Gauss | $2.7 \cdot 10^{-6}$ | dưới $10^{-14}$ | dưới $10^{-14}$ | dưới $10^{-14}$ |
| $e^{-\lvert x \rvert}$ | $0.26167$ | $0.03408$ | $0.00123$ | $0.00029$ |

Có hai sai số. Tổng bỏ qua các điểm với $|x| \ge \frac{\sqrt N}{2}$. Tổng trên mọi điểm $jh$ là $\sum_m \hat f(\xi + m\sqrt N)$ theo công thức tổng Poisson, và ta chỉ muốn $m = 0$. Với hàm Gauss cả hai sai số có cỡ $e^{-\pi N/4}$. Số này là $3.5 \cdot 10^{-6}$ với $N = 16$ và nhỏ hơn $10^{-21}$ với $N = 64$.

Với $e^{-|x|}$ các điểm bị bỏ qua gây ra nhiều nhất khoảng $2 e^{-\sqrt N / 2}$, một số nhỏ khi $N = 1024$. Sai số kia lớn nhất tại $\xi = -\frac{\sqrt N}{2}$. Với $\hat f(\xi) \approx \frac{1}{2\pi^2 \xi^2}$ nó vào khoảng
$$ \frac{1}{2\pi^2 N} \sum_{m \ne 0} \frac{1}{(m - \frac12)^2} = \frac{\pi^2 - 4}{2\pi^2 N} \approx \frac{0.297}{N} , $$
vì $\sum_{m \in \mathbb{Z}} (m - \frac12)^{-2} = \pi^2$.
:::

::: solution exr:pont-lean
Trong Mathlib `AddChar G ℂ` là nhóm các đặc trưng của một nhóm abel hữu hạn $G$, và `AddChar.doubleDualEmb` là ánh xạ $x \mapsto e_x$.

```lean
import Mathlib.Analysis.Fourier.FiniteAbelian.PontryaginDuality

example (G : Type*) [AddCommGroup G] [Finite G] :
    Function.Bijective
      fun x : G => (AddChar.doubleDualEmb x : AddChar (AddChar G ℂ) ℂ) :=
  AddChar.doubleDualEmb_bijective

example (G : Type*) [AddCommGroup G] (x : G) (χ : AddChar G ℂ) :
    (AddChar.doubleDualEmb x : AddChar (AddChar G ℂ) ℂ) χ = χ x :=
  AddChar.doubleDualEmb_apply x χ
```

Mã đã được kiểm tra với Lean 4.36.0 và Mathlib.
:::
