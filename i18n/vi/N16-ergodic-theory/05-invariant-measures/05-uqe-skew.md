---
title: "Từ ergodic tới ergodic duy nhất"
source: content/N16-ergodic-theory/05-invariant-measures/05-uqe-skew.md
source_hash: "703a8118"
translator: agent
reviewed_by: ""
---

Định lý tiếp theo lấp khoảng trống giữa hầu mọi điểm và mỗi điểm. Ánh xạ trong định lý là ánh xạ của @ex:uqe-squares nếu $c(x) = 2x + \alpha$.

::: theorem thm:uqe-furstenberg (Định lý Furstenberg về các tích lệch)
Cho $X$ là một không gian mêtric compact, cho $T : X \to X$ liên tục và ergodic duy nhất với độ đo bất biến $\nu$, và cho $c : X \to \mathbb{T}^d$ liên tục. Nếu tích lệch $F(x, y) = (Tx, y + c(x))$ của $X \times \mathbb{T}^d$ là ergodic đối với $\nu \times m$, thì $F$ là ergodic duy nhất.
:::

::: proof
Đặt $\lambda = \nu \times m$, và gọi $E$ là tập các điểm điển hình của $\lambda$ đối với $F$. Đó là một tập Borel, vì chỉ cần xét một họ đếm được các hàm. Theo @thm:uqe-generic $\lambda(E) = 1$.

*Tập $E$ là một hợp của các thớ trọn vẹn.* Với $t \in \mathbb{T}^d$ đặt $V_t(x, y) = (x, y + t)$. Khi đó $V_t F = F V_t$, và $V_t$ bảo toàn $\lambda$. Nếu $q \in E$ và $f$ liên tục, thì $A_N f(V_t q) = A_N (f \circ V_t)(q)$ dần tới $\int f \circ V_t \, d\lambda = \int f \, d\lambda$. Vậy $V_t q \in E$. Do đó $E = E_0 \times \mathbb{T}^d$ với $E_0 = \{ x : (x, 0) \in E \}$. Đây là một tập Borel, và $\nu(E_0) = 1$.

*Mỗi độ đo bất biến đều nhìn thấy $E$.* Cho $\rho \in M(X \times \mathbb{T}^d, F)$, và đặt $\pi(x, y) = x$. Vì $\pi F = T \pi$, độ đo ảnh $\pi_*\rho$ nằm trong $M(X, T)$. Vậy $\pi_*\rho = \nu$, và $\rho(E) = \rho(\pi^{-1}E_0) = \nu(E_0) = 1$.

*Kết luận.* Với $f$ liên tục, các trung bình $A_N f$ hội tụ tới $\int f \, d\lambda$ trên $E$, nên hội tụ hầu khắp nơi đối với $\rho$. Chúng bị chặn, và $\int A_N f \, d\rho = \int f \, d\rho$ với mỗi $N$. Theo định lý hội tụ bị trội $\int f \, d\rho = \int f \, d\lambda$. Vậy $\rho = \lambda$.
:::

Cùng chứng minh đó đúng cho các ánh xạ $(x, y) \mapsto (Tx, y \, c(x))$ với $y$ trong một nhóm mêtric compact khác và độ đo Haar của nhóm ấy. Ở đó $V_t(x, y) = (x, ty)$, và $F$ bảo toàn $\lambda$ vì độ đo Haar cũng bất biến dưới các phép tịnh tiến phải.

Cả hai giả thiết đều cần thiết. Nếu $T$ bảo toàn hai độ đo khác nhau $\nu, \nu'$, thì $F$ bảo toàn $\nu \times m$ và $\nu' \times m$. Còn $F(x, y) = (x + \alpha, y)$ bảo toàn $m \times \delta_t$ với mỗi $t$.

## Một tháp các phép quay

Ánh xạ tiếp theo được xây dựng cho các đa thức bậc $d$.

::: proposition prop:uqe-tower (Một tích lệch cho mỗi bậc)
Cho $d \ge 1$ và cho $\alpha$ là số vô tỉ. Ánh xạ $F_d(x_1, \dots, x_d) = (x_1 + \alpha, x_2 + x_1, \dots, x_d + x_{d-1})$ của $\mathbb{T}^d$ là ergodic duy nhất, và độ đo bất biến của nó là độ đo Lebesgue $m$.
:::

::: proof
*Tính ergodic.* Cho $f \in L^2(\mathbb{T}^d, m)$ với $f \circ F_d = f$ và các hệ số Fourier $c_k$. Ta có $e_k \circ F_d = e^{2\pi i k_1 \alpha} e_{Bk}$ với $Bk = (k_1 + k_2, \dots, k_{d-1} + k_d, k_d)$. Ma trận này có định thức $1$, nên $B$ là đơn ánh trên $\mathbb{Z}^d$. Ta so sánh các hệ số và được $c_{Bk} = e^{2\pi i k_1 \alpha} c_k$. Vậy $\lvert c_{Bk} \rvert = \lvert c_k \rvert$. Nếu các vectơ $k, Bk, B^2k, \dots$ đều khác nhau, thì $c_k = 0$, vì $\sum_k \lvert c_k \rvert^2$ hữu hạn. Nếu hai trong số chúng bằng nhau, thì $B^q k = k$ với một $q \ge 1$ nào đó. Viết $B = I + D$, nên $D^d = 0$. Giả sử $Dk \ne 0$, và cho $r \ge 1$ là số lớn nhất có $D^r k \ne 0$. Ta áp dụng $D^{r-1}$ cho $0 = B^q k - k = q \, Dk + \binom q2 D^2 k + \dots$ và được $q \, D^r k = 0$, mâu thuẫn. Vậy $Dk = 0$, tức là $k = (k_1, 0, \dots, 0)$. Khi đó $Bk = k$ và $c_k = e^{2\pi i k_1 \alpha} c_k$. Vì $\alpha$ là số vô tỉ, $c_k = 0$ trừ khi $k = 0$. Vậy $f$ là hằng số hầu khắp nơi, và $F_d$ là ergodic đối với $m$ theo @thm:mps-ergodic-forms.

*Tính ergodic duy nhất.* Ta dùng quy nạp theo $d$. Với $d = 1$ ánh xạ là phép quay $R_\alpha$, và ta áp dụng @thm:erg-rotation. Với $d \ge 2$ ánh xạ $F_d$ là tích lệch của $F_{d-1}$ với $c(x_1, \dots, x_{d-1}) = x_{d-1}$. Ánh xạ $F_{d-1}$ là ergodic duy nhất theo giả thiết quy nạp, và $F_d$ là ergodic. Vậy @thm:uqe-furstenberg áp dụng được.
:::

::: example ex:uqe-squares-again (Ánh xạ cho các số chính phương)
Cho $F(x, y) = (x + \alpha, y + 2x + \alpha)$ với $\alpha$ vô tỉ. Bây giờ $e_{(k, l)} \circ F = e^{2\pi i (k + l)\alpha} e_{(k + 2l, \, l)}$. Các vectơ $(k + 2jl, l)$ với $j \ge 0$ đều khác nhau nếu $l \ne 0$. Vậy lập luận trên lại dùng được, và $F$ là ergodic duy nhất. Mỗi quỹ đạo phân bố đều trong xuyến, kể cả quỹ đạo của $(0, 0)$ (@fig:uqe-skew).
:::

::: figure fig:uqe-skew {fig=n16-uqe-skew width=0.95}
Hình vẽ lấy $1500$ điểm đầu tiên của quỹ đạo của $(0, 0)$ dưới $F(x, y) = (x + \alpha, y + 2x + \alpha)$. Trái: $\alpha = \sqrt2$. Phải: $\alpha = \frac{7}{20}$, khi đó quỹ đạo chỉ có $20$ điểm.
:::

::: check chk:uqe-skew
1. Cho $T$ là ánh xạ của một không gian chỉ có một điểm. Khi đó @thm:uqe-furstenberg nói gì?
2. Trong chứng minh, ta dùng việc $T$ ergodic duy nhất ở chỗ nào?
3. Ánh xạ $(x, y) \mapsto (x + \sqrt2, y + \sqrt3)$ có thuộc loại này không? Nó có ergodic duy nhất không?
:::
