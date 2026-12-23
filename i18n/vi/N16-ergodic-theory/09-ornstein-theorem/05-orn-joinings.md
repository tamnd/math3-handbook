---
title: "Phép nối"
source: content/N16-ergodic-theory/09-ornstein-theorem/05-orn-joinings.md
source_hash: "d589ea6b"
translator: agent
reviewed_by: ""
---

Ý tưởng của $\bar d$, hai quá trình chạy song song với nhau, dùng được cho hai hệ bất kỳ. Nó biến việc tìm một ánh xạ nhân tử thành việc tìm một điểm trong một không gian compact.

::: definition def:orn-joining (Phép nối)
Cho $(X, \mathcal{B}, \mu, T)$ và $(Y, \mathcal{C}, \nu, S)$ là các hệ. Một **phép nối các hệ** là một độ đo xác suất $\lambda$ trên $X \times Y$ bất biến dưới $T \times S$, với $\lambda(B \times Y) = \mu(B)$ và $\lambda(X \times C) = \nu(C)$ với mọi $B \in \mathcal{B}$ và $C \in \mathcal{C}$. Ta viết $J(\mu, \nu)$ cho tập các phép nối và $J_e(\mu, \nu)$ cho tập các phép nối ergodic đối với $T \times S$.
:::

Vậy một phép nối là một phép ghép cặp tương thích với thời gian. Có hai trường hợp cực đoan, ở bên trái và bên phải của @fig:orn-joining.

*Độc lập.* Tích $\mu \times \nu$ là một phép nối. Một điểm của $X$ không nói gì về điểm của $Y$.

*Trên một đồ thị.* Cho $\varphi$ là một ánh xạ nhân tử từ $X$ tới $Y$. Độ đo $\lambda_\varphi = (\mathrm{id} \times \varphi)_*\mu$ là một phép nối, và $\lambda_\varphi(B \times C) = \mu(B \cap \varphi^{-1}C)$. Ở đây điểm của $X$ xác định điểm của $Y$. Ngược lại, cho $\lambda$ là một phép nối và $\varphi$ là một ánh xạ đo được với $y = \varphi(x)$ cho $\lambda$-hầu mọi $(x, y)$. Khi đó $\varphi$ là một ánh xạ nhân tử và $\lambda = \lambda_\varphi$ (@exr:orn-graph). Nếu ta cũng có $x = \psi(y)$ hầu chắc chắn, thì $\varphi$ là một đẳng cấu với ánh xạ ngược $\psi$.

Vậy ta tìm một đẳng cấu dưới dạng một phép nối nằm trên một đồ thị khi nhìn từ cả hai phía.

::: figure fig:orn-joining {fig=n16-orn-joining width=0.95 panels=3}
Ba phép nối của phép dịch của $(\frac12, \frac12)$ với chính nó. Mỗi trục cho thấy số có các chữ số nhị phân $x_0, x_1, \dots$ hoặc $y_0, y_1, \dots$. Trái: tích. Phải: đồ thị của ánh xạ đồng nhất. Giữa: tại mỗi vị trí ta có $x_i = y_i$ với xác suất $0.9$, độc lập với nhau. Các ô vuông có khối lượng nhỏ hơn một phần nghìn khối lượng lớn nhất được để trắng.
:::

## Không gian các phép nối

Từ đây các hệ là các phép dịch trên $X = A^{\mathbb{Z}}$ và $Y = B^{\mathbb{Z}}$ với các bảng chữ cái hữu hạn và các độ đo bất biến $\mu$ và $\nu$. Khi đó một phép nối là một độ đo bất biến của phép dịch trên $(A \times B)^{\mathbb{Z}}$. Tập $J(\mu, \nu)$ chứa $\mu \times \nu$, và nó lồi. Các điều kiện về ảnh là các phương trình cho độ đo của các tập trụ, và các tập trụ vừa mở vừa đóng. Vậy $J(\mu, \nu)$ đóng trong không gian mêtric compact của @prop:uqe-set, và nó là một không gian mêtric compact.

::: proposition prop:orn-ergodic-joinings (Các phép nối ergodic)
Cho $\mu$ và $\nu$ là các độ đo ergodic của các phép dịch trên $A^{\mathbb{Z}}$ và $B^{\mathbb{Z}}$.

1. Các phép nối ergodic là các điểm cực biên của $J(\mu, \nu)$.
2. Tập $J_e(\mu, \nu)$ là giao của đếm được tập con mở của $J(\mu, \nu)$.
3. Nếu $\nu$ trộn yếu, thì $\mu \times \nu$ là một phép nối ergodic.
:::

::: proof
*Phần 1.* Một phép nối ergodic là một điểm cực biên của tập mọi độ đo bất biến, theo @thm:uqe-extreme. Vậy nó là một điểm cực biên của tập nhỏ hơn $J(\mu, \nu)$. Bây giờ cho $\lambda$ là một phép nối không ergodic, và cho $E$ là một tập bất biến với $0 < \lambda(E) < 1$. Khi đó $\lambda = \lambda(E)\lambda_1 + (1 - \lambda(E))\lambda_2$, trong đó $\lambda_1$ và $\lambda_2$ là các độ đo bất biến $\lambda(\,\cdot \mid E)$ và $\lambda(\,\cdot \mid E^c)$. Các ảnh của chúng trên $A^{\mathbb{Z}}$ là bất biến và có trung bình là $\mu$ với cùng các trọng số đó. Vì $\mu$ ergodic, nó là điểm cực biên, và cả hai ảnh bằng $\mu$. Tương tự, cả hai ảnh trên $B^{\mathbb{Z}}$ bằng $\nu$. Vậy $\lambda_1 \ne \lambda_2$ là các phép nối, và $\lambda$ không là điểm cực biên.

*Phần 2.* Cho $C_1, C_2, \dots$ là các tập trụ của $(A \times B)^{\mathbb{Z}}$. Với một phép nối $\lambda$ đặt
$$ I_{j,n}(\lambda) = \int \Big( \frac1n \sum_{k=0}^{n-1} 1_{C_j} \circ \sigma^k - \lambda(C_j) \Big)^2 d\lambda = \frac{1}{n^2} \sum_{k, l = 0}^{n-1} \lambda(\sigma^{-k}C_j \cap \sigma^{-l}C_j) - \lambda(C_j)^2 . $$
Đây là một hàm liên tục của $\lambda$. Theo @thm:bkh-von-neumann, khi $n \to \infty$ nó dần tới $\lVert P 1_{C_j} - \lambda(C_j) \rVert^2$, trong đó $P$ là phép chiếu của $L^2(\lambda)$ lên các hàm bất biến. Nếu $\lambda$ ergodic, các giới hạn này bằng $0$. Nếu mọi giới hạn bằng $0$, thì $Pf = \int f \, d\lambda$ với mọi $f$ trong không gian sinh bởi các $1_{C_j}$. Không gian này trù mật trong $L^2(\lambda)$, nên mỗi hàm bất biến là hằng và $\lambda$ ergodic. Ngược lại, trung bình của $kn$ số hạng là trung bình của $k$ hàm $\frac1n \sum_{m<n} 1_{C_j} \circ \sigma^{m + in}$ với $0 \le i < k$. Theo bất đẳng thức tam giác ta có $I_{j,kn}(\lambda) \le I_{j,n}(\lambda)$, và cho $k \to \infty$ ta thấy giới hạn không quá $I_{j,n}(\lambda)$ với mỗi $n$. Vậy giới hạn bằng $0$ nếu các số này tới gần $0$ tùy ý. Do đó $J_e(\mu, \nu)$ là giao trên $j, m \ge 1$ của các tập mở $\bigcup_{n \ge 1} \{ \lambda : I_{j,n}(\lambda) < \frac1m \}$.

*Phần 3.* Đây là bước từ (1) tới (4) trong @thm:wmx-forms.
:::

Các phép dịch Bernoulli là trộn theo @thm:wmx-mixing-examples, nên chúng trộn yếu. Vì thế phần 3 đúng cho $\nu = q^{\mathbb{Z}}$ với bất kỳ phân phối $q$ nào.

## Entropy trên không gian này

Khi các quá trình hội tụ yếu, entropy của giới hạn có thể lớn hơn giới hạn của các entropy (@exr:kse-not-continuous). Nó không thể nhỏ hơn.

::: lemma lem:orn-usc (Entropy nửa liên tục trên)
Cho $C$ là một bảng chữ cái hữu hạn, và cho $\lambda_j \to \lambda$ yếu, với các độ đo bất biến của phép dịch trên $C^{\mathbb{Z}}$. Khi đó $\limsup_j h_{\lambda_j}(\sigma) \le h_\lambda(\sigma)$.
:::

::: proof
Gọi $\xi$ là phân hoạch theo ký hiệu tại $0$. Theo @thm:kse-kolmogorov-sinai và phần 1 của @prop:kse-rate, $h_\lambda(\sigma)$ là cận dưới đúng của các số $\frac1n H_\lambda(\xi_0^{n-1})$ với $n \ge 1$. Với $n$ cố định, số $H_\lambda(\xi_0^{n-1})$ là một hàm liên tục của độ đo của hữu hạn tập trụ, nên nó liên tục theo $\lambda$. Do đó $\limsup_j h_{\lambda_j}(\sigma) \le \frac1n H_\lambda(\xi_0^{n-1})$ với mỗi $n$. Lấy cận dưới đúng theo $n$.
:::

Vậy các phép nối với $h_\lambda(\sigma) \ge c$ tạo thành một tập đóng với mỗi $c$. Một phép nối có entropy ít nhất bằng entropy của mỗi bên, vì mỗi bên là một nhân tử, và không quá $h_\mu(\sigma) + h_\nu(\sigma)$. Phép nối tích đạt cận trên này. Một phép nối trên một đồ thị có entropy $h_\mu(\sigma)$, giá trị nhỏ nhất có thể.

::: check chk:orn-joinings
1. Cho $X$ và $Y$ là các hệ mà mỗi hệ có một điểm. Tập $J(\mu, \nu)$ là gì?
2. Cho $T$ là một hệ ergodic trên một không gian chuẩn không có nguyên tử. Hãy nêu vô hạn phép nối của $T$ với chính nó.
3. Tính entropy của phép nối ở giữa trong @fig:orn-joining theo bit.
:::
