---
title: "Độ đo phổ của một hàm"
source: content/N16-ergodic-theory/07-spectral-theory/03-kpm-herglotz.md
source_hash: "02251494"
translator: agent
reviewed_by: ""
---

Một độ đo $\sigma$ trên $\mathbb{T}$ có các hệ số Fourier $\hat\sigma(n) = \int e^{2\pi i n x} \, d\sigma(x)$ với $n \in \mathbb{Z}$. Những danh sách số nào là danh sách các hệ số của một độ đo? Có một điều kiện. Với các số phức $c_0, \dots, c_{N-1}$ ta có
$$ \sum_{j,k=0}^{N-1} c_j \overline{c_k} \, \hat\sigma(j - k) = \int_{\mathbb{T}} \Big\lvert \sum_{j=0}^{N-1} c_j e_j \Big\rvert^2 d\sigma \ge 0 . $$ {#eq:kpm-square}
Ta gọi một danh sách $(a(n))_{n \in \mathbb{Z}}$ các số phức là *xác định dương* nếu $\sum_{j,k<N} c_j \overline{c_k} \, a(j - k)$ là số thực và không nhỏ hơn $0$ với mỗi $N$ và mọi $c_0, \dots, c_{N-1}$. Điều kiện này là đủ.

::: theorem thm:kpm-herglotz (Herglotz)
Cho $(a(n))_{n \in \mathbb{Z}}$ là một dãy xác định dương. Khi đó có đúng một độ đo $\sigma$ trên $\mathbb{T}$ sao cho $\hat\sigma(n) = a(n)$ với mọi $n \in \mathbb{Z}$. Khối lượng toàn phần của nó là $a(0)$.
:::

::: proof
*Các mật độ.* Với $N \ge 1$, lấy $c_j = e^{-2\pi i j x}$ trong điều kiện này rồi chia cho $N$. Có $N - \lvert n \rvert$ cặp $(j, k)$ với $j - k = n$, nên
$$ g_N(x) = \sum_{\lvert n \rvert < N} \Big( 1 - \frac{\lvert n \rvert}{N} \Big) a(n) e^{-2\pi i n x} \ge 0 . $$ {#eq:kpm-fejer}
Độ đo $g_N m$ có các hệ số $( 1 - \frac{\lvert n \rvert}{N} ) a(n)$ với $\lvert n \rvert < N$, nên khối lượng của nó là $a(0)$.

*Một giới hạn.* Đặt $L_N(\varphi) = \int \varphi g_N \, dm$ với $\varphi \in C(\mathbb{T})$. Khi đó $\lvert L_N(\varphi) \rvert \le a(0) \lVert \varphi \rVert_\infty$, nên các phiếm hàm $L_N$ bị chặn trong không gian đối ngẫu của $C(\mathbb{T})$. Không gian $C(\mathbb{T})$ khả li (@cor:sw-separable). Theo @prop:wtop-sequential có $N_1 < N_2 < \cdots$ và một phiếm hàm $L$ sao cho $L_{N_i}(\varphi) \to L(\varphi)$ với mỗi $\varphi$. Nếu $\varphi \ge 0$, thì $L(\varphi) \ge 0$. Theo @thm:rmk-riesz có một độ đo $\sigma$ với $L(\varphi) = \int \varphi \, d\sigma$. Với $\varphi = e_n$ ta được $\hat\sigma(n) = a(n)$.

*Tính duy nhất.* Nếu hai độ đo có cùng các hệ số thì chúng cho cùng một tích phân với mỗi đa thức lượng giác. Các đa thức này trù mật đều trong $C(\mathbb{T})$ (@cor:sw-trigonometric), nên hai độ đo bằng nhau theo tính duy nhất trong @thm:rmk-riesz.
:::

## Độ đo của một hàm

Cho $U$ là một phép đẳng cự tuyến tính của một không gian Hilbert $H$, chẳng hạn toán tử của một hệ, khả nghịch hay không. Với $f \in H$ và $n \ge 0$ đặt $a(n) = \langle U^n f, f \rangle$ và $a(-n) = \overline{a(n)}$. Vì $U$ bảo toàn các tích trong, ta có $\langle U^j f, U^k f \rangle = a(j - k)$ với mọi $j, k \ge 0$. Vậy ta có
$$ \sum_{j,k<N} c_j \overline{c_k} \, a(j - k) = \Big\lVert \sum_{j<N} c_j U^j f \Big\rVert^2 \ge 0 , $$ {#eq:kpm-positive}
và danh sách này xác định dương. Nếu $U$ là unita, thì $\langle U^n f, f \rangle = a(n)$ cũng đúng với $n$ âm.

::: definition def:kpm-spectral-measure (Độ đo phổ của một hàm)
**Độ đo phổ của một hàm** $f \in L^2(\mu)$ là độ đo $\sigma_f$ trên $\mathbb{T}$ sao cho $\hat\sigma_f(n) = \langle U^n f, f \rangle$ với mọi $n \ge 0$. Với một vectơ $f$ của một không gian Hilbert có một phép đẳng cự $U$, ta định nghĩa $\sigma_f$ theo cùng cách đó.
:::

Khối lượng của $\sigma_f$ là $\lVert f \rVert^2$ (@exr:kpm-mass). Nếu $Uf = e^{2\pi i a}f$, thì $\sigma_f = \lVert f \rVert^2 \delta_a$.

::: example ex:kpm-first-measures (Bốn hệ)
1. Cho $T$ là phép quay theo $\alpha$ và $f = \sum_k c_k e_k$. Khi đó $\langle U^n f, f \rangle = \sum_k \lvert c_k \rvert^2 e^{2\pi i n k\alpha}$, và $\sigma_f = \sum_k \lvert c_k \rvert^2 \delta_{k\alpha}$. Với $\alpha = \frac14$ chỉ có bốn điểm xuất hiện. Điểm $\frac j4$ có khối lượng $\sum_{k \equiv j \bmod 4} \lvert c_k \rvert^2$.
2. Cho $T$ là ánh xạ nhân đôi và $f = e_k$ với $k \ne 0$. Khi đó với $n \ge 1$ hàm $U^n f = e_{2^n k}$ trực giao với $f$, nên $\sigma_f = m$.
3. Cho $T$ là một phép dịch Bernoulli và $f(x) = u(x_0)$ với $\int f \, d\mu = 0$. Với $n \ge 1$ các hàm $U^n f$ và $f$ độc lập, nên $\sigma_f = \lVert f \rVert^2 m$.
4. Cho $T$ là ánh xạ con mèo với ma trận $A$ và $f = e_k$ với $k \ne 0$. Theo chứng minh của @thm:wmx-toral ta có $(A^{\mathsf T})^n k \ne k$ với $n \ge 1$, nên ta lại có $\sigma_f = m$.
:::

::: example ex:kpm-markov (Một phép dịch Markov)
Lấy ma trận với các hàng $(0.9, 0.1)$ và $(0.5, 0.5)$, và $\pi = (\frac56, \frac16)$ trong @ex:mps-markov. Đặt $f = 1_{[1]} - \frac16$. Trong @ex:wmx-markov ta đã tìm được $P^n = \Pi + 0.4^n(1 - \Pi)$, nên $\hat\sigma_f(n) = \pi_1 (P^n)_{11} - \pi_1^2 = \frac{5}{36} \, 0.4^{\lvert n \rvert}$. Tổng của các số này hữu hạn, nên $\sigma_f$ có mật độ liên tục
$$ \sum_{n \in \mathbb{Z}} \tfrac{5}{36} \, 0.4^{\lvert n \rvert} e^{-2\pi i n x} = \tfrac{5}{36} \cdot \frac{0.84}{1.16 - 0.8 \cos 2\pi x} . $$ {#eq:kpm-markov-density}
Đây là tổng của hai chuỗi hình học. Mật độ nằm giữa $0.0595$ tại $x = \frac12$ và $0.3241$ tại $x = 0$ (@fig:kpm-spectral-measure). Các tần số thấp có trọng số lớn hơn, vì phép dịch có xu hướng ở lại trạng thái của nó. Trên phép dịch Bernoulli với các trọng số $(\frac56, \frac16)$, cùng hàm này có mật độ hằng $\frac{5}{36}$.
:::

::: figure fig:kpm-spectral-measure {fig=n16-kpm-spectral-measure width=0.95}
Hàm $1_{[1]} - \frac16$ trên phép dịch Markov. Trái: các hệ số $\frac{5}{36} \, 0.4^n$. Phải: mật độ của độ đo phổ của nó. Đường đứt nét là trung bình $\frac{5}{36}$ của mật độ.
:::

::: check chk:kpm-herglotz
1. Độ đo nào có các hệ số $a(n) = 1$ với mọi $n$?
2. Vì sao không thể có độ đo nào với $\hat\sigma(0) = 1$ và $\hat\sigma(1) = 2$?
3. Tìm $\sigma_f$ cho ánh xạ nhân đôi và $f = e_1 + e_2$.
:::
