---
title: "Các quỹ đạo của nhóm unita"
source: content/G16-symplectic-geometry/05-moment-maps/05-momt-unitary-orbits.md
source_hash: "0423a871"
translator: agent
reviewed_by: ""
---

Với $U(n)$, các quỹ đạo đối phụ hợp là các tập ma trận mà ta đã biết từ đại số tuyến tính. Chúng gồm các không gian xạ ảnh, các đa tạp Grassmann và các đa tạp cờ, tất cả với một công thức cho dạng. Theo @eq:momt-pairing, không gian đối ngẫu $\mathfrak{u}(n)^*$ là không gian các ma trận Hermite cỡ $n \times n$, với $\langle A, \xi\rangle = \frac{i}{2}\operatorname{tr}(A\xi)$.

::: proposition prop:momt-unitary-orbits (Các ma trận có cùng một phổ) {lean="none: Mathlib has no coadjoint orbits"}
Tác động đối phụ hợp của $U(n)$ lên các ma trận Hermite là $g \cdot A = gAg^*$. Các quỹ đạo đối phụ hợp là các tập $\mathcal{O}_\lambda$ gồm mọi ma trận Hermite có các trị riêng $\lambda_1 \ge \dots \ge \lambda_n$, tính cả bội. Mỗi $\mathcal{O}_\lambda$ là một đa tạp con nhúng compact với
$$ T_A\mathcal{O}_\lambda = \{ [\xi, A] : \xi \in \mathfrak{u}(n) \} , \qquad \omega_A\bigl( [\xi, A], [\zeta, A] \bigr) = \tfrac{i}{2}\operatorname{tr}\bigl( A[\xi, \zeta] \bigr) . $$ {#eq:momt-unitary-form}
Nếu các trị riêng khác nhau có các bội $k_1, \dots, k_m$, thì $\dim\mathcal{O}_\lambda = n^2 - \sum_i k_i^2$.
:::

::: proof
Với $g \in U(n)$
$$ \langle g \cdot A, \xi\rangle = \tfrac{i}{2}\operatorname{tr}(Ag^{-1}\xi g) = \tfrac{i}{2}\operatorname{tr}(gAg^{-1}\xi) = \langle gAg^*, \xi\rangle . $$
Theo @thm:spec-complex, một ma trận Hermite có dạng $gDg^*$ với $g$ unita và $D$ chéo, và ta có thể chọn thứ tự của các phần tử. Vậy hai ma trận Hermite nằm trong cùng một quỹ đạo khi và chỉ khi chúng có cùng các trị riêng với cùng các bội. Đạo hàm của $e^{t\xi}Ae^{-t\xi}$ tại $t = 0$ là $[\xi, A]$, và @eq:momt-kks là công thức cho dạng. Quỹ đạo là nhúng và compact theo @lem:momt-orbit. Một ma trận unita giao hoán với ma trận chéo $D$ khi và chỉ khi nó gồm các khối cỡ $k_1, \dots, k_m$. Vậy nhóm con ổn định là $U(k_1) \times \dots \times U(k_m)$. Số chiều của nó là $\sum_i k_i^2$, và $\dim U(n) = n^2$ (@prop:lgp-dimensions).
:::

Một ma trận trong $\mathcal{O}_\lambda$ được xác định bởi các không gian riêng của nó, tức là $m$ không gian con trực giao có các số chiều $k_1, \dots, k_m$. Điều này cho hình học của các quỹ đạo.

::: example ex:momt-orbit-list (Các không gian xạ ảnh, các đa tạp Grassmann, các cờ)

1. Với $\lambda = (1, 0, \dots, 0)$, quỹ đạo là tập các phép chiếu $zz^*$ với $\lvert z\rvert = 1$. Nó là $\mathbb{C}P^{n-1}$, và số chiều của nó là $n^2 - 1 - (n - 1)^2 = 2(n - 1)$.
2. Với $k$ trị riêng $1$ và $n - k$ trị riêng $0$, ma trận là phép chiếu lên một không gian con có số chiều $k$. Quỹ đạo là đa tạp Grassmann của các không gian con này, và số chiều của nó là $n^2 - k^2 - (n - k)^2 = 2k(n - k)$.
3. Với $n$ trị riêng khác nhau, ma trận được cho bởi $n$ đường thẳng trực giao $\ell_1, \dots, \ell_n$ theo thứ tự. Các tổng $\ell_1 \oplus \dots \oplus \ell_j$ là một chuỗi các không gian con, một *cờ*. Quỹ đạo là đa tạp gồm mọi cờ trong $\mathbb{C}^n$, và số chiều của nó là $n^2 - n = n(n - 1)$. Với $\operatorname{diag}(3, 1, 0)$, số chiều là $6$.
:::

Quỹ đạo thứ nhất có hai dạng symplectic, dạng của quỹ đạo và dạng Fubini-Study. Chúng bằng nhau. Song ánh $\mu([z]) = zz^*/\lvert z\rvert^2$ của @prop:momt-projective là một ánh xạ mômen đẳng biến. Theo @prop:momt-poisson-map và @eq:momt-kks
$$ \omega_{\mathrm{FS}}(\xi_{\mathbb{C}P^{n-1}}, \zeta_{\mathbb{C}P^{n-1}}) = \langle\mu, [\xi, \zeta]\rangle = \omega(\xi \cdot \mu, \zeta \cdot \mu) , $$ {#eq:momt-fs-orbit}
và $d\mu$ đưa $\xi_{\mathbb{C}P^{n-1}}$ đến $\xi \cdot \mu$. Các trường của tác động sinh ra các không gian tiếp xúc, nên $\mu^*\omega = \omega_{\mathrm{FS}}$. Đây là lý do của hệ số trong @eq:momt-pairing.

::: example ex:momt-two-by-two (Các mặt cầu của $U(2)$)
Với $n = 2$ và $\lambda_1 > \lambda_2$, mỗi ma trận trong $\mathcal{O}_\lambda$ là $\lambda_2I + (\lambda_1 - \lambda_2)P$ với một phép chiếu $P$ lên một đường thẳng. Ánh xạ $P \mapsto A$ đẳng biến. Ma trận $\lambda_2I$ ghép cặp với mỗi hoán tử cho $0$, nên dạng tại $A$ là $\lambda_1 - \lambda_2$ nhân với dạng tại $P$. Quỹ đạo của $P$ là $\mathbb{C}P^1$ có diện tích $\pi$. Vậy mặt cầu $\mathcal{O}_\lambda$ có diện tích $\pi(\lambda_1 - \lambda_2)$.
:::

Trong @ex:momt-so3, mặt cầu bán kính $r$ có diện tích $4\pi r$. Hai kết quả không mâu thuẫn với nhau. Mỗi kết quả dùng phép đồng nhất riêng của nó giữa một không gian đối ngẫu và một không gian các vectơ hoặc các ma trận, và một hệ số trong phép đồng nhất trở thành một hệ số trong dạng.

## Đường chéo

Cho $T^n$ tác động lên $\mathcal{O}_\lambda$ bởi các ma trận chéo của @ex:momt-torus, nên $t \cdot A = D_tAD_t^{-1}$ với $D_t = \operatorname{diag}(e^{-2\pi it_1}, \dots, e^{-2\pi it_n})$.

::: proposition prop:momt-diagonal (Đường chéo là một ánh xạ mômen) {lean="none: Mathlib has no moment maps"}
Tác động của $T^n$ lên $\mathcal{O}_\lambda$ có ánh xạ mômen đẳng biến
$$ A \mapsto \pi\,(a_{11}, a_{22}, \dots, a_{nn}) . $$ {#eq:momt-diagonal}
Các giá trị của nó nằm trong siêu phẳng mà ở đó tổng các tọa độ là $\pi(\lambda_1 + \dots + \lambda_n)$. Các điểm bất động là các ma trận chéo trong $\mathcal{O}_\lambda$.
:::

::: proof
Phần tử $\tau \in \mathbb{R}^n$ của đại số Lie của $T^n$ tác động như $\xi = -2\pi i\operatorname{diag}(\tau_1, \dots, \tau_n) \in \mathfrak{u}(n)$. Theo @thm:momt-kks, hàm của $\xi$ trên quỹ đạo là
$$ \langle A, \xi\rangle = \tfrac{i}{2}\operatorname{tr}(A\xi) = \pi\sum_j \tau_ja_{jj} . $$
Phần tử $a_{jj}$ không thay đổi dưới $A \mapsto D_tAD_t^{-1}$, nên ánh xạ là bất biến, và đây là tính đẳng biến đối với một xuyến. Vết của $A$ là $\sum_j \lambda_j$. Phần tử $a_{jk}$ đi tới $e^{-2\pi i(t_j - t_k)}a_{jk}$. Vậy $A$ là một điểm bất động khi và chỉ khi $a_{jk} = 0$ với mọi $j \ne k$.
:::

Vậy một câu hỏi về ma trận là một câu hỏi về một ánh xạ mômen: những vectơ nào là đường chéo của các ma trận Hermite có các trị riêng $\lambda_1, \dots, \lambda_n$? Với $n = 2$, mặt cầu $\mathcal{O}_\lambda$ quay quanh một trục, và các đường chéo lấp đầy đoạn thẳng nối $(\lambda_1, \lambda_2)$ và $(\lambda_2, \lambda_1)$. Ta trở lại với $n = 3$ ở cuối @sec:momt-image.

::: check chk:momt-unitary-orbits
1. Tìm số chiều của quỹ đạo của $\operatorname{diag}(2, 2, 1, 1, 0)$ trong $\mathfrak{u}(5)^*$.
2. $T^3$ có bao nhiêu điểm bất động trên quỹ đạo của $\operatorname{diag}(3, 1, 0)$, và bao nhiêu trên quỹ đạo của $\operatorname{diag}(1, 1, 0)$?
:::
