---
title: "Các mở rộng trộn yếu"
source: content/N16-ergodic-theory/11-multiple-recurrence/06-fmr-weak-mixing-extensions.md
source_hash: "22e9fd21"
translator: agent
reviewed_by: ""
---

Một hệ là trộn yếu khi và chỉ khi $T \times T$ là ergodic đối với $\mu \times \mu$ (@thm:wmx-forms). Khi xét tương đối với một nhân tử, ta chọn hai điểm trên cùng một thớ. Cho $\mathcal{Y}$ là một σ-đại số bất biến. Nó ứng với một nhân tử (@thm:edc-factors), nên độ đo $\lambda = \mu \times_{\mathcal{Y}} \mu$ của @def:edc-relative được xác định. Theo @eq:edc-relative-integral nó chỉ phụ thuộc vào $\mathcal{Y}$, và $T \times T$ bảo toàn nó.

::: definition def:fmr-weakly-mixing-extension (Mở rộng trộn yếu)
Hệ $(X, \mathcal{B}, \mu, T)$ là một **mở rộng trộn yếu** của $\mathcal{Y}$, hay của nhân tử ứng với $\mathcal{Y}$, nếu $T \times T$ là ergodic đối với $\mu \times_{\mathcal{Y}} \mu$.
:::

Vì ở đây $T$ ergodic, có một dạng thứ hai: *mỗi hàm bị chặn $H$ trên $X \times X$ bất biến dưới $T \times T$ hầu khắp nơi đối với $\lambda$ là một hàm của nhân tử*. Điều này có nghĩa là $H(x, x') = h(x)$ hầu khắp nơi với một hàm $h$ đo được theo $\mathcal{Y}$. Nếu $T \times T$ ergodic, thì $H$ là hằng số. Ngược lại, cho $H(x, x') = h(x)$ bất biến. Hình chiếu thứ nhất của $\lambda$ là $\mu$, nên $h \circ T = h$ hầu khắp nơi đối với $\mu$, và $h$ là hằng số. Dạng thứ hai là dạng đúng cho một ánh xạ $T$ không ergodic.

Có hai trường hợp cực đoan. Trên σ-đại số tầm thường, đây là tính trộn yếu. Với $\mathcal{Y} = \mathcal{B}$ độ đo $\lambda$ nằm trên đường chéo, nên $\mathcal{B}$ là một mở rộng trộn yếu của chính nó.

::: example ex:fmr-product (Một phép quay nhân với một phép dịch đồng xu)
Cho $R$ là phép quay của đường tròn theo một số vô tỉ $\alpha$, và cho $\sigma$ là phép dịch trên $\{0, 1\}^{\mathbb{Z}}$ với độ đo của đồng xu cân đối. Đặt $T = R \times \sigma$, và cho $\mathcal{Y}$ là σ-đại số của tọa độ thứ nhất. Theo @exr:fmr-product $T$ là một mở rộng trộn yếu của $\mathcal{Y}$. Cho $A$ là tập các $(x, y)$ với $x \in [0, 0.1)$ và $y_0 = 1$. Với $n \ge 1$ các ký hiệu $y_0, y_n, y_{2n}$ độc lập. Vậy với $c$ trong @eq:fmr-rotation
$$ \mu(A \cap T^{-n}A \cap T^{-2n}A) = \tfrac18 \, c(n\alpha) , \qquad \text{và các trung bình dần tới } \tfrac18 \cdot 0.005 = 0.000625 . $$
Ta có $\mathbb{E}[1_A \mid \mathcal{Y}] = \frac12 1_{[0, 0.1)}(x)$. Nếu đặt hàm này vào chỗ của $1_A$, ta được cùng các số $\frac18 c(n\alpha)$. Lập phương của $\mu(A) = 0.05$ chỉ là $0.000125$.
:::

Ví dụ này cho thấy điều đúng trong trường hợp tổng quát: trong các trung bình, ta có thể thay mỗi hàm bằng kỳ vọng có điều kiện của nó. Trước hết ta cần trường hợp hai hàm, trên các thớ.

::: lemma lem:fmr-fiber-correlations (Tương quan trên các thớ)
Cho $(X, \mathcal{B}, \mu, T)$ là một mở rộng trộn yếu của $\mathcal{Y}$, cho $f$ và $g$ bị chặn, và giả sử $\mathbb{E}[f \mid \mathcal{Y}] = 0$. Khi đó
$$ \frac1N \sum_{n=0}^{N-1} \int \big\lvert \mathbb{E}[g \cdot U^n f \mid \mathcal{Y}] \big\rvert^2 \, d\mu \to 0 . $$ {#eq:fmr-fiber-correlations}
:::

::: proof
Đặt $F(x, x') = f(x) \overline{f(x')}$ và $G(x, x') = g(x) \overline{g(x')}$. Theo @eq:edc-correlation tích phân là $\int G \cdot F \circ (T \times T)^n \, d\lambda$. Vì $T \times T$ ergodic đối với $\lambda$, định lý ergodic trung bình nói rằng các trung bình dần tới $\int G \, d\lambda \int F \, d\lambda$. Theo @eq:edc-relative-integral ta có $\int F \, d\lambda = \int \lvert \mathbb{E}[f \mid \mathcal{Y}] \rvert^2 \, d\mu = 0$.
:::

::: theorem thm:fmr-weak-mixing-extension (Các mở rộng trộn yếu)
Cho $(X, \mathcal{B}, \mu, T)$ là chuẩn, khả nghịch và ergodic, và là một mở rộng trộn yếu của σ-đại số bất biến $\mathcal{Y}$.

1. Với $m \ge 1$ và các hàm bị chặn $f_1, \dots, f_m$
$$ \frac1N \sum_{n=0}^{N-1} \Big( \prod_{j=1}^{m} U^{jn} f_j - \prod_{j=1}^{m} U^{jn} \mathbb{E}[f_j \mid \mathcal{Y}] \Big) \to 0 \quad \text{trong } L^2(\mu) . $$ {#eq:fmr-replace}
2. Nếu $\mathcal{Y}$ là SZ, thì $\mathcal{B}$ là SZ.
:::

::: proof
*Phần 1, một hàm có trung bình bằng không trên các thớ.* Ta xét khẳng định sau với $m \ge 1$: nếu $\mathbb{E}[f_i \mid \mathcal{Y}] = 0$ với một $i \le m$, thì các trung bình của $u_n = \prod_{j \le m} U^{jn} f_j$ dần tới $0$ trong $L^2(\mu)$. Khẳng định cho $m$ kéo theo phần 1 cho $m$. Thật vậy, hiệu trong @eq:fmr-replace là tổng của $m$ tích có cùng dạng, như trong chứng minh của @lem:fmr-telescope. Mỗi tích đó có một thừa số $U^{jn}(f_j - \mathbb{E}[f_j \mid \mathcal{Y}])$. Ta chứng minh khẳng định bằng quy nạp theo $m$. Ta có thể giả sử $\lvert f_j \rvert \le 1$ với mọi $j$.

*Một thừa số.* Với $m = 1$ ta có $\int f_1 \, d\mu = \int \mathbb{E}[f_1 \mid \mathcal{Y}] \, d\mu = 0$. Vì $T$ ergodic, các trung bình của $U^n f_1$ dần tới $0$ theo định lý ergodic trung bình.

*Các sai phân.* Cho $m \ge 2$, và giả sử khẳng định đúng với $m - 1$ thừa số. Cho $h \ge 0$ và đặt $F_j = U^{jh} f_j \cdot \overline{f_j}$. Khi đó $u_{n+h} \overline{u_n} = \prod_j U^{jn} F_j$. Ánh xạ $T^n$ bảo toàn tích phân, nên
$$ \langle u_{n+h}, u_n \rangle = \int F_1 \cdot \prod_{j=2}^{m} U^{(j-1)n} F_j \, d\mu . $$ {#eq:fmr-extension-differences}
Tích này có $m - 1$ thừa số, tại các thời điểm $n, 2n, \dots, (m-1)n$. Theo phần 1 cho $m - 1$ ta có thể thay $F_2, \dots, F_m$ bằng $F'_j = \mathbb{E}[F_j \mid \mathcal{Y}]$: các trung bình theo $n$ chỉ thay đổi một dãy dần tới $0$. Tích mới đo được theo $\mathcal{Y}$. Vậy sau đó ta cũng có thể thay $F_1$ bằng $F'_1 = \mathbb{E}[F_1 \mid \mathcal{Y}]$, và tích phân không đổi. Mọi hàm này có giá trị tuyệt đối không quá $1$. Vậy tích phân mới có giá trị tuyệt đối không quá $\int \lvert F'_i \rvert \, d\mu \le \lVert F'_i \rVert$, với mỗi $n$. Do đó số $\gamma_h$ của @lem:wmx-van-der-corput thỏa mãn
$$ \gamma_h \le b_{ih}^{1/2} \qquad \text{với} \qquad b_l = \int \big\lvert \mathbb{E}[\overline{f_i} \cdot U^l f_i \mid \mathcal{Y}] \big\rvert^2 \, d\mu . $$ {#eq:fmr-gamma}

*Trung bình theo các sai phân.* Theo @lem:fmr-fiber-correlations các trung bình của $b_l$ dần tới $0$. Các số $b_l$ không âm. Bất đẳng thức Cauchy-Schwarz cho
$$ \frac1H \sum_{h=0}^{H-1} b_{ih}^{1/2} \le \Big( \frac1H \sum_{h=0}^{H-1} b_{ih} \Big)^{1/2} \le \Big( i \cdot \frac{1}{iH} \sum_{l=0}^{iH-1} b_l \Big)^{1/2} \to 0 \qquad (H \to \infty) . $$
Vậy @lem:wmx-van-der-corput cho khẳng định với $m$.

*Phần 2.* Cho $\mu(A) > 0$ và đặt $f = \mathbb{E}[1_A \mid \mathcal{Y}]$. Khi đó $0 \le f \le 1$ và $\int f \, d\mu = \mu(A) > 0$. Với $k = 1$ không có gì phải chứng minh. Với $k \ge 2$ dùng phần 1 với $m = k - 1$ và $f_j = 1_A$ với mọi $j$, rồi lấy tích vô hướng với $1_A$. Hiệu giữa trung bình của
$$ \mu\big( A \cap T^{-n}A \cap \dots \cap T^{-(k-1)n}A \big) \qquad \text{và của} \qquad \int 1_A \cdot U^n f \cdots U^{(k-1)n} f \, d\mu $$
dần tới $0$. Tích $U^n f \cdots U^{(k-1)n} f$ đo được theo $\mathcal{Y}$, nên tích phân cuối cùng là $\int f \cdot U^n f \cdots U^{(k-1)n} f \, d\mu$. Theo @eq:fmr-sz-functions giới hạn dưới của các trung bình của nó là dương.
:::

Với $\mathcal{Y}$ tầm thường, phần 1 là @thm:wmx-multiple.

::: check chk:fmr-weak-mixing-extensions
1. Tích lệch $F(x, y) = (x + \alpha, y + x)$ có phải là một mở rộng trộn yếu của tọa độ thứ nhất của nó không?
2. Với $m = 2$, vì sao phần 1 không được suy ra ngay từ @lem:fmr-fiber-correlations?
3. Chứng minh cần $\gamma_h$ dọc theo các bội của $i$. Số $i$ từ đâu ra?
:::
