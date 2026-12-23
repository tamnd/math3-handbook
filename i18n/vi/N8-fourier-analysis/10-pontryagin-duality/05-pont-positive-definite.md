---
title: "Hàm xác định dương"
source: content/N8-fourier-analysis/10-pontryagin-duality/05-pont-positive-definite.md
source_hash: "d4abb9c4"
translator: agent
reviewed_by: ""
---

Trong @ex:pont-decay các biến đổi là dương, nên $f$ là một tổng hoặc một tích phân của các đặc trưng với các trọng số dương. Mục này mô tả các hàm như vậy mà không dùng biến đổi.

::: definition def:pont-positive-definite (Hàm xác định dương)
Cho $G$ là một nhóm abel. Một hàm $\varphi \colon G \to \mathbb{C}$ là một **hàm xác định dương** nếu
$$ \sum_{j, k = 1}^{m} \varphi(x_j - x_k) \, z_j \, \overline{z_k} \ge 0 \qquad \text{với mọi } m \ge 1 , \; x_1, \dots, x_m \in G , \; z_1, \dots, z_m \in \mathbb{C} . $$ {#eq:pont-positive-definite}
:::

::: lean def:pont-positive-definite
:::

Với $m = 1$ điều này cho $\varphi(0) \ge 0$. Các ma trận ứng với các điểm $x, 0$ là Hermite với định thức ít nhất là $0$, nên
$$ \varphi(-x) = \overline{\varphi(x)} , \qquad |\varphi(x)| \le \varphi(0) . $$ {#eq:pont-positive-bound}
Mọi đặc trưng là xác định dương, vì tổng này là $\big| \sum_j z_j \chi(x_j) \big|^2$. Các tổng và các bội dương của những hàm xác định dương là xác định dương, và các giới hạn điểm cũng vậy. Với $f \in C_c(G)$ hàm $f * f^*$ là xác định dương, vì
$$ \sum_{j, k} (f * f^*)(x_j - x_k) \, z_j \overline{z_k} = \int_G \Big| \sum_j z_j f(x_j + y) \Big|^2 dy . $$ {#eq:pont-square}

::: proposition prop:pont-positive-measure (Biến đổi của các độ đo dương) {lean="none: Mathlib has no Fourier-Stieltjes transform of measures on a group"}
Cho $G$ là một nhóm LCA và $\nu$ một độ đo Radon dương hữu hạn trên $\hat G$. Khi đó
$$ \varphi(x) = \int_{\hat G} \chi(x) \, d\nu(\chi) $$ {#eq:pont-measure}
là một hàm xác định dương liên tục trên $G$ với $\varphi(0) = \nu(\hat G)$.
:::

::: proof
Tổng trong @eq:pont-positive-definite là $\int_{\hat G} \big| \sum_j z_j \chi(x_j) \big|^2 d\nu(\chi) \ge 0$. Với tính liên tục tại $x$, cho $\varepsilon > 0$, và chọn một tập compact $C \subseteq \hat G$ với $\nu(\hat G \setminus C) < \varepsilon$. Hàm $(\chi, y) \mapsto \chi(y)$ liên tục trên $\hat G \times G$ theo @thm:fsp-evaluation. Theo bổ đề ống $x$ có một lân cận $U$ với $|\chi(y) - \chi(x)| < \varepsilon$ với $\chi \in C$ và $y \in U$. Do đó $|\varphi(y) - \varphi(x)| \le \varepsilon \nu(\hat G) + 2\varepsilon$ trên $U$.
:::

::: example ex:pont-positive (Các hàm trên đường thẳng)
1. Hàm $\cos 2\pi a x$ là xác định dương, từ độ đo $\frac12(\delta_a + \delta_{-a})$. Hàm $e^{-|x|}$ cũng vậy, từ mật độ $\frac{2}{1 + 4\pi^2\xi^2}$ của @ex:pont-decay, theo công thức nghịch đảo.
2. Hàm lều $\max(0, 1 - |x|)$ là $f * f^*$ với $f = 1$ trên $[0, 1]$ và $0$ ở những chỗ khác, nên nó xác định dương theo phép tính @eq:pont-square. Biến đổi của nó là $\big( \frac{\sin \pi \xi}{\pi \xi} \big)^2 \ge 0$.
3. Hàm $\varphi$ với $\varphi(x) = 1$ khi $|x| \le 1$ và $0$ ở những chỗ khác không xác định dương. Với các điểm $0, 1, 2$ ma trận là $\begin{pmatrix} 1 & 1 & 0 \\ 1 & 1 & 1 \\ 0 & 1 & 1 \end{pmatrix}$, với định thức $-1$.
:::

@fig:pont-positive-definite so sánh các mục 2 và 3.

::: figure fig:pont-positive-definite {fig=n8-pont-positive-definite width=0.95}
Trên: hàm lều $\max(0, 1 - |x|)$ và biến đổi $\big( \frac{\sin \pi\xi}{\pi\xi} \big)^2$ của nó, không âm ở mọi nơi. Dưới: hàm hộp có nửa bề rộng $1$ và biến đổi $\frac{\sin 2\pi\xi}{\pi\xi}$ của nó. Các phần nằm dưới số không được tô. Giá trị nhỏ nhất là $-0.4345$.
:::

## Định lý Bochner

Với $G = \mathbb{Z}$ chiều ngược lại của @prop:pont-positive-measure là định lý Herglotz (@thm:ltwo-herglotz). Ở đó $c_n = \int_{\mathbb{T}} e^{-in\theta} d\mu(\theta)$, nên $\nu$ là ảnh của $\mu$ qua $\theta \mapsto -\theta$. Với $\mathbb{R}^n$ chiều ngược lại là của Bochner [@bochner1932].

::: theorem thm:pont-bochner (Định lý Bochner) {lean="none: Mathlib has no Bochner theorem"}
Cho $\varphi$ là một hàm liên tục trên $\mathbb{R}^n$. Khi đó $\varphi$ là xác định dương khi và chỉ khi có một độ đo Borel dương hữu hạn $\nu$ trên $\mathbb{R}^n$ với
$$ \varphi(x) = \int_{\mathbb{R}^n} e^{2\pi i x \cdot \xi} \, d\nu(\xi) \qquad \text{với mọi } x \in \mathbb{R}^n . $$ {#eq:pont-bochner}
Độ đo này là duy nhất, và $\nu(\mathbb{R}^n) = \varphi(0)$.
:::

::: proof
Ta nhân $\varphi$ với một hàm Gauss, nghịch đảo, lấy một giới hạn yếu-sao, và kiểm tra rằng không khối lượng nào bị mất. Các tích phân không ghi cận lấy trên $\mathbb{R}^n$, và $\mathcal{S}$, $C_0$, $C_c$ là các không gian hàm trên $\mathbb{R}^n$. Một chiều là @prop:pont-positive-measure. Cho $\varphi$ liên tục và xác định dương. Nếu $\varphi(0) = 0$, thì $\varphi = 0$, nên ta có thể giả sử $\varphi(0) = 1$. Với $\varepsilon > 0$ cho $\varphi_\varepsilon(x) = \varphi(x) e^{-\pi \varepsilon |x|^2}$. Hàm này liên tục và khả tích.

Bước 1: $\varphi_\varepsilon$ là xác định dương. Theo @thm:ftr-gaussian, $e^{-\pi\varepsilon|x|^2} = \int g(\xi) e^{2\pi i x \cdot \xi} \, d\xi$ với một hàm $g > 0$. Vậy tổng trong @eq:pont-positive-definite cho $\varphi_\varepsilon$ là tích phân theo $\xi$ của $g(\xi)$ nhân với tổng cho $\varphi$ với các số $z_j e^{2\pi i x_j \cdot \xi}$. Các tổng này ít nhất là $0$.

Bước 2: $\hat \varphi_\varepsilon \ge 0$. Cho $Q = [0, R]^n$. Tích phân hai lớp
$$ \frac{1}{R^n} \int_Q \int_Q \varphi_\varepsilon(x - y) \, e^{-2\pi i (x - y) \cdot \xi} \, dx \, dy = \int \varphi_\varepsilon(t) \, e^{-2\pi i t \cdot \xi} \prod_{j=1}^n \max\Big( 0, 1 - \frac{|t_j|}{R} \Big) \, dt $$
là giới hạn của các tổng Riemann $\sum_{j,k} \varphi_\varepsilon(x_j - x_k) z_j \overline{z_k}$ với $z_j = c \, e^{-2\pi i x_j \cdot \xi}$, nên nó ít nhất là $0$. Khi $R \to \infty$ vế phải dần tới $\hat \varphi_\varepsilon(\xi)$ theo định lý hội tụ bị trội.

Bước 3: $\hat\varphi_\varepsilon$ khả tích, với $\int \hat\varphi_\varepsilon = 1$. Theo công thức nhân (@thm:ftr-multiplication) và @thm:ftr-gaussian, với $\delta > 0$,
$$ \int \hat\varphi_\varepsilon(\xi) \, e^{-\pi \delta |\xi|^2} \, d\xi = \int \varphi_\varepsilon(x) \, \delta^{-n/2} e^{-\pi |x|^2 / \delta} \, dx \le 1 , $$
vì $|\varphi_\varepsilon| \le 1$. Cho $\delta \to 0$. Theo định lý hội tụ đơn điệu $\int \hat\varphi_\varepsilon \le 1$. Vậy công thức nghịch đảo (@thm:ftr-inversion) áp dụng được cho hàm liên tục $\varphi_\varepsilon$, và
$$ \varphi_\varepsilon(x) = \int e^{2\pi i x \cdot \xi} \, d\nu_\varepsilon(\xi) , \qquad d\nu_\varepsilon = \hat\varphi_\varepsilon(\xi) \, d\xi . $$ {#eq:pont-regularized}
Tại $x = 0$ điều này cho $\nu_\varepsilon(\mathbb{R}^n) = 1$.

Bước 4: một giới hạn của các độ đo. Các phiếm hàm $g \mapsto \int g \, d\nu_{1/j}$, $j \ge 1$, nằm trong hình cầu đơn vị của đối ngẫu của $C_0$, vốn compact theo tôpô yếu-sao (@thm:wtop-alaoglu). Theo @thm:tcpt-fip bao đóng của các tập $\{\nu_{1/i} : i \ge j\}$ có một điểm chung $\Lambda$. Vậy với hữu hạn hàm $g \in C_0$ có những $j$ lớn tùy ý sao cho mỗi $\Lambda g$ gần $\int g \, d\nu_{1/j}$ bao nhiêu tùy ý. Nói riêng, $\Lambda g \ge 0$ với $g \ge 0$. Theo định lý Riesz (@thm:rmk-riesz) có một độ đo dương $\nu$ với $\Lambda g = \int g \, d\nu$ với $g \in C_c$. Ta có $\nu(\mathbb{R}^n) \le 1$, nên công thức này đúng trên $C_0$.

Bước 5: $\nu$ biểu diễn $\varphi$. Cho $f \in \mathcal{S}$ và $\check f(\xi) = \int f(x) e^{2\pi i x \cdot \xi} \, dx$, một hàm trong $C_0$. Theo @eq:pont-regularized và định lý Fubini $\int f \varphi_{1/j} = \int \check f \, d\nu_{1/j}$. Vế trái dần tới $\int f \varphi$, và vế phải đến gần $\int \check f \, d\nu$ tùy ý với những $j$ lớn tùy ý. Do đó
$$ \int f(x) \varphi(x) \, dx = \int \check f \, d\nu = \int f(x) \, \psi(x) \, dx , \qquad \psi(x) = \int e^{2\pi i x \cdot \xi} \, d\nu(\xi) . $$ {#eq:pont-test}
Điều này đúng với mọi $f \in \mathcal{S}$, nên $\varphi = \psi$ hầu khắp nơi.

Bước 6: không khối lượng nào thoát đi. Bước 4 chỉ cho $\nu(\mathbb{R}^n) \le 1$. Nhưng $\varphi$ liên tục, và $\psi$ cũng vậy theo @prop:pont-positive-measure. Vậy $\varphi = \psi$ khắp nơi, và tại $x = 0$ ta được $\nu(\mathbb{R}^n) = \psi(0) = \varphi(0) = 1$.

Nếu hai độ đo biểu diễn $\varphi$, thì @eq:pont-test chứng tỏ rằng chúng cho cùng một tích phân đối với $\check f$ với mọi $f \in \mathcal{S}$. Các hàm này là toàn bộ $\mathcal{S}$, và chúng trù mật trong $C_0$. Vậy hai độ đo trùng nhau theo @thm:rmk-riesz.
:::

Tính liên tục là cần thiết. Cho $\varphi(0) = 1$ và $\varphi(x) = 0$ với $x \ne 0$. Với các điểm khác nhau ma trận trong @eq:pont-positive-definite là ma trận đơn vị, nên $\varphi$ là xác định dương. Nó không liên tục, nên theo @prop:pont-positive-measure không độ đo nào biểu diễn nó.

Định lý đúng cho mọi nhóm LCA $G$. Một hàm liên tục là xác định dương khi và chỉ khi nó có dạng @eq:pont-measure với một độ đo Radon dương hữu hạn $\nu$ trên $\hat G$, và $\nu$ là duy nhất. Weil chứng minh điều này trong [@weil1940], còn chúng tôi thì không.

## Một phép thử trên một nhóm hữu hạn

Trên $\mathbb{Z}/N\mathbb{Z}$ định lý trở thành một phép tính. Đặt $Z(l) = \sum_j z_j e^{2\pi i jl/N}$. Công thức nghịch đảo @eq:fagr-inversion cho
$$ \sum_{j, k} f(j - k) \, z_j \overline{z_k} = \frac1N \sum_{l=0}^{N-1} \hat f(l) \, |Z(l)|^2 , \qquad \hat f(l) = \sum_j f(j) e^{-2\pi i jl/N} . $$ {#eq:pont-finite-positive}
Vì $z \mapsto Z$ là một song ánh của $\mathbb{C}^N$, $f$ là xác định dương khi và chỉ khi $\hat f(l) \ge 0$ với mọi $l$.

::: algorithm alg:pont-positive (Thử tính xác định dương trên $\mathbb{Z}/N\mathbb{Z}$)
1. đầu vào: các giá trị $f(0), \dots, f(N - 1)$ và một dung sai $\eta \ge 0$.
2. Với $l = 0, \dots, N - 1$ tính $\hat f(l)$. Nếu $|\operatorname{Im} \hat f(l)| > \eta$ hoặc $\operatorname{Re} \hat f(l) < -\eta$, trả về sai.
3. đầu ra: đúng.
:::

```go file=examples/N8/lca/lca.go region=positive
for l := range f {
    c := at(f, l)
    if math.Abs(imag(c)) > tol || real(c) < -tol {
        return false
    }
}
return true
```

Với $f(j) = e^{-|j|}$ trên $\mathbb{Z}/64\mathbb{Z}$, trong đó $|j|$ là khoảng cách đến $0$, giá trị nhỏ nhất của $\hat f$ là $0.4621$, và phép thử trả về đúng. Với hàm hộp $f(j) = 1$ khi $|j| \le 8$ và $0$ ở những chỗ khác giá trị nhỏ nhất là $-3.5300$, và phép thử trả về sai.

::: check chk:pont-positive-definite
1. Chứng tỏ rằng một hàm xác định dương với $\varphi(0) = 0$ bằng không khắp nơi.
2. Hàm $\sin 2\pi x$ có xác định dương trên $\mathbb{R}$ không?
3. Độ đo nào thuộc về hàm xác định dương $\varphi = 1$ trên $\mathbb{R}$?
:::
