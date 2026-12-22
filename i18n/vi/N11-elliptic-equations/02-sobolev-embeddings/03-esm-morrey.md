---
title: "Bất đẳng thức Morrey"
source: content/N11-elliptic-equations/02-sobolev-embeddings/03-esm-morrey.md
source_hash: "d6e2b286"
translator: agent
reviewed_by: ""
---

Khi $p > n$, một đỉnh hẹp rất tốn năng lượng. Năng lượng $\int |\nabla u|^p \, dx = \omega_n \varepsilon^{n-p}$ của hình nón có chiều cao $1$ tiến tới $\infty$ khi $\varepsilon \to 0$. Vậy ta chờ đợi rằng $\nabla u \in L^p$ chặn được hiệu các giá trị của $u$ tại hai điểm gần nhau. Để chứng minh, ta so sánh $u(x)$ với một trung bình.

## Một hàm so với trung bình của nó

::: definition def:esm-riesz-potential (Thế vị Riesz)
Cho $f \colon \mathbb{R}^n \to [0, \infty]$ đo được. **Thế vị Riesz** cấp $1$ của $f$ là
$$ I_1 f(x) = \int_{\mathbb{R}^n} \frac{f(y)}{|x - y|^{n-1}} \, dy \in [0, \infty] , \qquad x \in \mathbb{R}^n . $$ {#eq:esm-riesz-potential}
Với một hàm $f$ trên một tập con, ta lấy $f = 0$ ngoài tập con đó.
:::

Với $|x - y|^{\alpha - n}$, $0 < \alpha < n$, ta được thế vị cấp $\alpha$. Nhiều cuốn sách đặt thêm một hằng số nhân ở phía trước. Với $n = 3$ và $\alpha = 2$, đây là thế vị Newton của N9, sai khác nhân tử $\frac{1}{4\pi}$.

::: lemma lem:esm-riesz-potential (Một hàm so với trung bình của nó)
Cho $K \subset \mathbb{R}^n$ mở, bị chặn và lồi, cho $d$ là đường kính của nó, và cho $u \in W^{1,1}(K)$. Khi đó với hầu hết mọi $x \in K$
$$ |u(x) - u_K| \le \frac{d^n}{n |K|} \int_K \frac{|\nabla u(y)|}{|x - y|^{n-1}} \, dy . $$ {#eq:esm-mean-bound}
Nếu $u$ còn thuộc lớp $C^1$ trong $K$ thì điều này đúng với mọi $x \in K$.
:::

::: proof
Kế hoạch: với một hàm lớp $C^1$, đi từ $x$ tới $y$ dọc theo đoạn thẳng rồi lấy trung bình theo $y$. Với $u$ tổng quát, lấy giới hạn.

*Trường hợp $u \in C^1(K) \cap W^{1,1}(K)$.* Đặt $g = |\nabla u|$ trên $K$ và $g = 0$ ở ngoài. Với $x, y \in K$, $x \ne y$, đặt $\xi = \frac{y - x}{|y - x|}$. Đoạn thẳng từ $x$ tới $y$ nằm trong $K$, nên
$$ |u(x) - u(y)| \le \int_0^{|y - x|} g(x + \rho \xi) \, d\rho \le \int_0^\infty g(x + \rho \xi) \, d\rho . $$
Lấy trung bình theo $y \in K$. Tích phân cuối chỉ phụ thuộc vào hướng $\xi$, và $K \subset B_d(x)$, vì $K$ mở. Trong tọa độ cực quanh $x$ (@thm:cvar-polar; với $n = 1$, mặt cầu là $\{-1, 1\}$ với độ đo đếm)
$$ |u(x) - u_K| \le \frac{1}{|K|} \int_0^d t^{n-1} \, dt \int_{S^{n-1}} \int_0^\infty g(x + \rho \xi) \, d\rho \, d\sigma(\xi) = \frac{d^n}{n |K|} \int_{\mathbb{R}^n} \frac{g(y)}{|x - y|^{n-1}} \, dy . $$
Ở bước cuối, ta đã viết $d\rho = \rho^{1-n} \rho^{n-1} \, d\rho$ và chuyển ngược lại từ tọa độ cực.

*Trường hợp tổng quát.* Theo @thm:esb-meyers-serrin, có các hàm $u_j \in C^\infty(K) \cap W^{1,1}(K)$ với $u_j \to u$ trong $W^{1,1}(K)$. Các trung bình hội tụ. Với $f \in L^1(K)$, $f \ge 0$, định lý Tonelli cho
$$ \int_K I_1 f \, dx = \int_K f(y) \int_K \frac{dx}{|x - y|^{n-1}} \, dy \le n \omega_n d \int_K f \, dy , $$ {#eq:esm-potential-l1}
vì $K \subset B_d(y)$ và $\int_{B_d} |z|^{1-n} \, dz = n \omega_n d$. Với $f = \big| |\nabla u_j| - |\nabla u| \big| \le |\nabla u_j - \nabla u|$, ta thấy $I_1 |\nabla u_j| \to I_1 |\nabla u|$ trong $L^1(K)$. Với một dãy con, $u_j$ và $I_1 |\nabla u_j|$ hội tụ hầu khắp nơi trong $K$, và @eq:esm-mean-bound vẫn đúng khi lấy giới hạn.
:::

Với một hình cầu $K$ bán kính $r$, nhân tử là $\frac{(2r)^n}{n \omega_n r^n} = \frac{2^n}{n \omega_n}$. Nó không phụ thuộc vào $r$.

## Tính liên tục Hölder

::: definition def:esm-holder-space (Không gian Hölder)
Cho $U \subset \mathbb{R}^n$ mở, $0 < \gamma \le 1$, và cho $m \ge 0$ là một số nguyên. Với $u \colon U \to \mathbb{R}$, đặt
$$ [u]_\gamma = \sup_{x, y \in U, \, x \ne y} \frac{|u(x) - u(y)|}{|x - y|^\gamma} . $$ {#eq:esm-seminorm}
*Không gian Hölder* $C^{m,\gamma}(\bar U)$ là tập mọi $u \in C^m(U)$ sao cho mọi $\partial^\alpha u$ với $|\alpha| \le m$ đều bị chặn, và $[\partial^\alpha u]_\gamma < \infty$ với $|\alpha| = m$. Chuẩn của nó là
$$ \lVert u \rVert_{C^{m,\gamma}(\bar U)} = \sum_{|\alpha| \le m} \sup_U |\partial^\alpha u| + \sum_{|\alpha| = m} [\partial^\alpha u]_\gamma . $$
:::

Nếu $[u]_\gamma < \infty$ thì $u$ liên tục đều. Vậy nó có đúng một thác triển liên tục lên $\bar U$, và dấu gạch ngang trong ký hiệu là hợp lý.

::: theorem thm:esm-morrey (Bất đẳng thức Morrey)
Cho $n \ge 1$, $n < p < \infty$ và $\gamma = 1 - \frac np$. Mỗi $u \in W^{1,p}(\mathbb{R}^n)$ bằng hầu khắp nơi một hàm liên tục, mà ta cũng gọi là $u$. Với các hằng số $C$ chỉ phụ thuộc vào $n$ và $p$, ta có **bất đẳng thức Morrey**
$$ |u(x) - u(y)| \le C \, |x - y|^\gamma \, \lVert \nabla u \rVert_{L^p(B)} , \qquad B = B_{2|x-y|}(x) , $$ {#eq:esm-morrey}
với mọi $x \ne y$ trong $\mathbb{R}^n$, và $\sup |u| \le C \lVert u \rVert_{W^{1,p}(\mathbb{R}^n)}$. Nói riêng, $u \in C^{0,\gamma}(\mathbb{R}^n)$.
:::

::: proof
Kế hoạch: với một hàm thử, ta áp dụng bổ đề cho một tập lồi chứa cả hai điểm. Bất đẳng thức Hölder chặn thế vị, vì $|z|^{1-n}$ thuộc $L^{p'}$ gần $0$ khi $p > n$. Sau đó ta lấy giới hạn.

*Thế vị.* Cho $R > 0$ và $f \in L^p(B_R(x))$, $f \ge 0$. Theo bất đẳng thức Hölder và @prop:cvar-power-integrable
$$ \int_{B_R(x)} \frac{f(y)}{|x - y|^{n-1}} \, dy \le \lVert f \rVert_{L^p(B_R(x))} \Big( \int_{B_R} |z|^{-(n-1)p'} \, dz \Big)^{1/p'} = \Big( \frac{n \omega_n}{\gamma p'} \Big)^{1/p'} R^\gamma \, \lVert f \rVert_{L^p(B_R(x))} . $$ {#eq:esm-potential-holder}
Ở đây $n - (n-1) p' = p' \big( \frac{n}{p'} - n + 1 \big) = p' \big( 1 - \frac np \big) = \gamma p' > 0$.

*Hai điểm.* Cho $u$ là một hàm thử, $x \ne y$ và $r = |x - y|$. *Thấu kính* $K = B_{2r}(x) \cap B_{2r}(y)$ trong @fig:esm-morrey lồi và chứa $x$ và $y$. Đường kính của nó không vượt quá $4r$. Nó chứa hình cầu bán kính $r$ quanh trung điểm của $x$ và $y$, nên $|K| \ge \omega_n r^n$. Bổ đề cho điểm $x$ và @eq:esm-potential-holder với $R = 2r$ và $f = |\nabla u|$ trên $K$, $f = 0$ ngoài $K$, cho
$$ |u(x) - u_K| \le \frac{(4r)^n}{n \omega_n r^n} \Big( \frac{n \omega_n}{\gamma p'} \Big)^{1/p'} (2r)^\gamma \, \lVert \nabla u \rVert_{L^p(K)} = C r^\gamma \, \lVert \nabla u \rVert_{L^p(K)} . $$
Cận này cũng đúng cho $|u(y) - u_K|$. Cộng hai cận lại ta được @eq:esm-morrey, vì $K \subset B_{2r}(x)$.

*Độ lớn.* Cho $u$ là một hàm thử và $B = B_1(x)$. Khi đó $|u_B| \le |B|^{-1/p} \lVert u \rVert_{L^p(B)}$ theo bất đẳng thức Hölder. Bổ đề cho $K = B$ và @eq:esm-potential-holder với $R = 1$ chặn $|u(x) - u_B|$ bởi $C \lVert \nabla u \rVert_{L^p}$. Vậy $|u(x)| \le C \lVert u \rVert_{W^{1,p}}$ với mọi $x$.

*Lấy giới hạn.* Cho $u \in W^{1,p}(\mathbb{R}^n)$, và lấy các hàm thử $u_j \to u$ trong $W^{1,p}(\mathbb{R}^n)$. Theo cận cuối cùng áp dụng cho $u_j - u_k$, chúng hội tụ đều. Giới hạn liên tục và bằng $u$ hầu khắp nơi. Cả hai bất đẳng thức vẫn đúng khi lấy giới hạn.
:::

::: figure fig:esm-morrey {fig=n11-esm-morrey width=0.7}
Hai điểm $x$ và $y$ cách nhau một khoảng $r$, các hình cầu bán kính $2r$ quanh chúng, và thấu kính $K$ của chúng. Giá trị tại mỗi điểm được so sánh với trung bình trên $K$. Hình cầu nét đứt bán kính $r$ quanh trung điểm nằm trong $K$.
:::

::: example ex:esm-morrey-sharp (Số mũ này là tốt nhất)
Cho $p > n$, $\gamma = 1 - \frac np$ và $\gamma < \beta \le 1$. Chọn $b$ với $\gamma < b < \beta$. Theo @prop:esb-powers với $a = -b$, hàm $|x|^b$ thuộc $W^{1,p}(B_1)$, vì $(1 - b) p < (1 - \gamma) p = n$. Nhưng $\frac{|x|^b - 0}{|x|^\beta} \to \infty$ khi $x \to 0$. Vậy không thể có số mũ $\beta > \gamma$ nào. Với $n = 2$ và $p = 4$, số mũ là $\gamma = \frac12$.
:::

Phép thay đổi tỉ lệ cũng cho số mũ $\gamma$: nếu $|u(x) - u(y)| \le C |x - y|^\gamma \lVert \nabla u \rVert_{L^p}$ đúng với mọi hàm thử thì @eq:esm-scaling cho $u_r$ dẫn tới $r^\gamma = r^{1 - n/p}$. Khi $n = 1$, ta không cần bổ đề. Khi đó áp dụng bất đẳng thức Hölder cho $u(x) - u(y) = \int_y^x u' \, dt$, ta được $\gamma = 1 - \frac1p$ với hằng số $1$.

::: check chk:esm-morrey
Hằng số trong @eq:esm-potential-holder tiến tới $\infty$ khi $p \to n$. Tích phân nào gây ra điều này? Điều này có phải chỉ do cách chứng minh không?
:::
