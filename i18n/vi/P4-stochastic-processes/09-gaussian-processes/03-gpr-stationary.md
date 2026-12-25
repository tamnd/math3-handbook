---
title: Quá trình dừng
source: content/P4-stochastic-processes/09-gaussian-processes/03-gpr-stationary.md
source_hash: "c23d2ad2"
translator: agent
reviewed_by: ""
---

Trong mục này, tập $T$ là $\mathbb{R}$, $[0, \infty)$ hoặc $\mathbb{Z}$.

::: definition def:gpr-stationary (Quá trình dừng)
Một quá trình $(X_t)_{t \in T}$ là một **quá trình dừng** nếu với mọi $n$, mọi $t_1, \ldots, t_n \in T$ và mọi $h$ sao cho $t_i + h \in T$ với mỗi $i$, hai vectơ $(X_{t_1 + h}, \ldots, X_{t_n + h})$ và $(X_{t_1}, \ldots, X_{t_n})$ có cùng phân phối. Quá trình như vậy cũng được gọi là dừng ngặt.
:::

::: lean def:gpr-stationary
:::

::: definition def:gpr-weakly-stationary (Quá trình dừng yếu)
Một quá trình thực $(X_t)_{t \in T}$ là một **quá trình dừng yếu** nếu $\mathbb{E}[X_t^2] < \infty$ với mọi $t$, kỳ vọng $\mathbb{E}[X_t]$ không phụ thuộc vào $t$, và $\operatorname{Cov}(X_s, X_t) = r(t - s)$ với một hàm $r$ của hiệu.
:::

::: lean def:gpr-weakly-stationary
:::

Hàm $r$ cũng được gọi là hiệp phương sai của $X$. Nó là hàm chẵn, $r(0)$ là phương sai của mỗi $X_t$, và $|r(h)| \le r(0)$ theo bất đẳng thức Cauchy-Schwarz.

::: proposition prop:gpr-stationary (Hai loại tính dừng) {lean="none: thư viện này chưa phát biểu phần về các quá trình Gauss"}
1. Một quá trình dừng với $\mathbb{E}[X_t^2] < \infty$ là dừng yếu.
2. Một quá trình Gauss dừng yếu là quá trình dừng.
:::

::: proof
1. Phân phối của $X_t$ và phân phối của $(X_s, X_t)$ không đổi dưới một phép tịnh tiến chung, nên kỳ vọng là hằng số và hiệp phương sai chỉ phụ thuộc vào $t - s$.
2. Các vectơ $(X_{t_i + h})_i$ và $(X_{t_i})_i$ là vectơ Gauss. Chúng có cùng vectơ kỳ vọng, và cùng ma trận hiệp phương sai với các phần tử $r(t_j - t_i)$. Vậy chúng có cùng phân phối (@def:lind-gaussian-vector).
:::

Phần 2 cần giả thiết Gauss. Cho các biến $X_t$, $t \in \mathbb{Z}$, độc lập, với phân phối $\mathcal{N}(0, 1)$ khi $t$ chẵn, và nhận các giá trị $\pm 1$ với xác suất $\frac12$ mỗi giá trị khi $t$ lẻ. Kỳ vọng bằng $0$ và $r(h) = \mathbf{1}\{h = 0\}$, nhưng $X_0$ và $X_1$ có phân phối khác nhau.

## Độ đo phổ

Các hàm liên tục $r$ có thể có trên $\mathbb{R}$ được suy ra từ định lý Bochner của P3. Một độ đo $\mu$ trên $\mathbb{R}$ được gọi là đối xứng khi $\mu(-A) = \mu(A)$ với mọi tập Borel $A$.

::: theorem thm:gpr-spectral (Biểu diễn phổ của một hiệp phương sai dừng) {lean="none: định lý Bochner không có trong Mathlib"}
Cho $r \colon \mathbb{R} \to \mathbb{R}$ liên tục. Khi đó $r$ là hiệp phương sai của một quá trình dừng yếu trên $\mathbb{R}$ khi và chỉ khi có một độ đo Borel đối xứng hữu hạn $\mu$ trên $\mathbb{R}$ với
$$ r(t) = \int_{\mathbb{R}} \cos(tx) \, \mu(dx) \qquad (t \in \mathbb{R}) . $$ {#eq:gpr-spectral}
Độ đo $\mu$ là duy nhất, và $\mu(\mathbb{R}) = r(0)$. Nếu thêm vào đó $\int_{\mathbb{R}} |r(t)| \, dt < \infty$, thì $\mu$ có mật độ liên tục bị chặn
$$ f(x) = \frac{1}{2\pi} \int_{\mathbb{R}} e^{-itx} r(t) \, dt = \frac1\pi \int_0^\infty \cos(tx) \, r(t) \, dt . $$ {#eq:gpr-spectral-density}
:::

::: proof
Giả sử có @eq:gpr-spectral. Do $\mu$ đối xứng, tích phân của $\sin(tx)$ bằng $0$, nên $r(t) = \int e^{itx} \mu(dx)$. Khi đó với các số thực $a_j$
$$ \sum_{j, k} a_j a_k \, r(t_j - t_k) = \int_{\mathbb{R}} \Big| \sum_j a_j e^{i t_j x} \Big|^2 \mu(dx) \ge 0 , $$
và $r$ là hàm chẵn. Vậy $K(s, t) = r(t - s)$ là một hàm hiệp phương sai, và @thm:gpr-existence cho một quá trình Gauss quy tâm với hàm hiệp phương sai đó.

Ngược lại, cho $r$ là hiệp phương sai của một quá trình dừng yếu. Nếu $r(0) = 0$ thì $r = 0$, và $\mu = 0$ là lựa chọn duy nhất, vì $\mu(\mathbb{R}) = r(0)$. Cho $r(0) > 0$ và $g = r / r(0)$. Khi đó $g$ liên tục với $g(0) = 1$. Định lý Bochner cần một bất đẳng thức cho các số phức $z_j = a_j + i b_j$. Vì $g$ là hàm chẵn,
$$ \sum_{j, k} g(t_j - t_k) z_j \overline{z_k} = \sum_{j, k} g(t_j - t_k) (a_j a_k + b_j b_k) \ge 0 , $$
bởi vì các số hạng chứa $b_j a_k - a_j b_k$ triệt tiêu nhau theo từng cặp. Theo @prop:chf-bochner, $g$ là hàm đặc trưng của một phân phối $\nu$. Phân phối $\nu(-A)$ có hàm đặc trưng $\overline{g} = g$, nên nó bằng $\nu$ theo @thm:chf-uniqueness. Do đó $\nu$ đối xứng, $g(t) = \int \cos(tx) \, \nu(dx)$, và $\mu = r(0) \nu$ thỏa mãn @eq:gpr-spectral.

Về tính duy nhất, mỗi $\mu$ thỏa mãn @eq:gpr-spectral có tổng khối lượng $r(0)$, và $\mu / r(0)$ là một phân phối với hàm đặc trưng $g$. Mật độ của $\nu$ được cho bởi @prop:chf-density, và dạng thứ hai dùng việc $r$ là hàm chẵn.
:::

::: definition def:gpr-spectral-measure (Độ đo phổ)
Cho $X$ là một quá trình dừng yếu trên $\mathbb{R}$ với hiệp phương sai liên tục $r$. **Độ đo phổ của quá trình dừng** $X$ thuộc loại này là độ đo $\mu$ của @thm:gpr-spectral. Nếu độ đo này có mật độ $f$ thì $f$ là mật độ phổ của $X$.
:::

::: lean def:gpr-spectral-measure
:::

::: example ex:gpr-spectral-pairs (Ba độ đo phổ)
1. Với $r(t) = e^{-\lambda |t|}$ và $\lambda > 0$, mật độ phổ là $\lambda / (\pi (\lambda^2 + x^2))$. Với $\lambda = 1$ đó là mật độ Cauchy (@ex:chf-laplace-cauchy), và phép đổi thang $t \mapsto \lambda t$ cho trường hợp tổng quát.
2. Với $r(t) = e^{-t^2/(2\ell^2)}$, độ đo phổ là $\mathcal{N}(0, 1/\ell^2)$, có hàm đặc trưng là $r$. Độ dài $\ell$ lớn nghĩa là tần số thấp.
3. Với $r(t) = \cos(xt)$ và $x > 0$, độ đo phổ có khối lượng $\frac12$ tại mỗi điểm $x$ và $-x$. Tổng quát hơn, cho $\mu$ có các khối lượng $\frac12 c_k$ tại $\pm x_k$, $k \le n$, với $c_k, x_k > 0$. Với các biến chuẩn tắc độc lập $A_k$, $B_k$, quá trình
$$ X_t = \sum_{k=1}^{n} \sqrt{c_k} \, \big( A_k \cos(x_k t) + B_k \sin(x_k t) \big) $$ {#eq:gpr-finite-spectrum}
là quá trình Gauss, và hiệp phương sai của nó là $\sum_k c_k \cos(x_k (t - s))$.
:::

Trong 3, quá trình là tổng của các sóng độc lập, và sóng với tần số góc $x_k$ đóng góp $c_k$ vào phương sai. Một độ đo phổ tổng quát trải phương sai $r(0)$ ra trên mọi tần số (@fig:gpr-spectral).

::: figure fig:gpr-spectral {fig=p4-gpr-spectral width=1.0 panels=2}
Hai hiệp phương sai với $r(0) = 1$ và các mật độ phổ của chúng. Trong (a), hàm $e^{-|t|}$ có một điểm góc tại $0$, còn $e^{-t^2/2}$ trơn tại đó. Trong (b), hàm thứ nhất có mật độ Cauchy, với nhiều khối lượng ở các tần số cao, còn hàm thứ hai có mật độ chuẩn tắc.
:::

Phần đuôi của $\mu$ quyết định quá trình gồ ghề đến mức nào. Theo @eq:gpr-variogram,
$$ \mathbb{E}\Big[ \Big( \frac{X_{t+h} - X_t}{h} \Big)^2 \Big] = \int_{\mathbb{R}} \frac{2 (1 - \cos(hx))}{h^2} \, \mu(dx) \to \int_{\mathbb{R}} x^2 \, \mu(dx) \qquad (h \to 0) . $$ {#eq:gpr-slope}
Hàm dưới dấu tích phân không vượt quá $x^2$ và hội tụ đến $x^2$. Vậy giới hạn đúng theo định lý hội tụ bị trội nếu vế phải hữu hạn, và theo bổ đề Fatou nếu vế phải vô hạn. Với hiệp phương sai mũ bình phương, giới hạn là $1/\ell^2$. Với $e^{-\lambda |t|}$, giới hạn là vô hạn: các tỉ sai phân không có giới hạn theo trung bình bình phương.

Một hiệp phương sai $r$ có độ đo phổ với mật độ dương trên một khoảng là xác định dương theo nghĩa ngặt. Lý do là một tổng $\sum_j a_j e^{i t_j x}$ với các $t_j$ khác nhau là hàm giải tích theo $x$, và nếu nó bằng $0$ trên một khoảng thì mọi $a_j$ bằng $0$. Vậy các ma trận của hai hiệp phương sai trong @fig:gpr-spectral khả nghịch với các thời điểm khác nhau.

::: pitfall pit:gpr-white-noise (Một hiệp phương sai dừng có thể không có độ đo phổ)
Tính liên tục của $r$ là một giả thiết. Các biến chuẩn tắc độc lập $X_t$, $t \in \mathbb{R}$, tạo thành một quá trình Gauss dừng với $r(t) = \mathbf{1}\{t = 0\}$. Không độ đo $\mu$ nào thỏa mãn @eq:gpr-spectral với hàm $r$ này, vì vế phải liên tục theo $t$.
:::

::: check chk:gpr-stationary
1. Chuyển động Brown trên $[0, \infty)$ có dừng yếu không?
2. Một quá trình dừng yếu có độ đo phổ $3 \delta_0$. Bạn biết gì về các giá trị của nó?
3. Hàm $r(t) = \max(1 - |t|, 0)$ có phải là một hiệp phương sai trên $\mathbb{R}$ không? Hãy tính @eq:gpr-spectral-density.
:::
