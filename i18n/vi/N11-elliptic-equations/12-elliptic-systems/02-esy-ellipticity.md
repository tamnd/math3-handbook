---
title: "Hai loại điều kiện eliptic"
source: content/N11-elliptic-equations/12-elliptic-systems/02-esy-ellipticity.md
source_hash: "9ce0cbab"
translator: agent
reviewed_by: ""
---

## Mọi ma trận, hay chỉ các ma trận hạng 1

Với một phương trình, điều kiện $A \xi \cdot \xi \ge a_0 |\xi|^2$ có hai vai trò. Nó làm cho năng lượng cưỡng bức, và nó nói rằng phần cấp hai không triệt tiêu theo hướng $\xi$ nào. Với hệ, hai vai trò này tách rời nhau.

::: definition def:esy-legendre (Các điều kiện Legendre và Legendre-Hadamard)
Cho $a_0 > 0$, và cho $A$ như trong @eq:esy-coefficients.

1. **Điều kiện Legendre** với hằng số $a_0$ là
$$ A(x) \xi : \xi \ge a_0 |\xi|^2 \qquad \text{với mọi ma trận } \xi \in \mathbb{R}^{N \times n} \text{ và hầu khắp } x \in U . $$ {#eq:esy-legendre}
2. **Điều kiện Legendre-Hadamard** với hằng số $a_0$ là
$$ A(x) (p \otimes q) : (p \otimes q) \ge a_0 |p|^2 |q|^2 \qquad \text{với mọi } p \in \mathbb{R}^N , \ q \in \mathbb{R}^n \text{ và hầu khắp } x \in U . $$ {#eq:esy-hadamard}
:::

Điều kiện thứ hai chỉ xét các ma trận hạng $1$. Vậy điều kiện thứ nhất kéo theo điều kiện thứ hai, và khi $N = 1$ hoặc $n = 1$ thì hai điều kiện là một. Vì sao các ma trận hạng $1$ lại đặc biệt? Chúng là gradient của các sóng $u(x) = p \, g(q \cdot x)$ truyền theo một hướng. Như ta sẽ thấy, qua tích phân Fourier, mọi hàm đều được ghép từ những sóng như vậy.

::: proposition prop:esy-separate (Một ví dụ tách hai điều kiện)
Cho $n = N = 2$ và $t \in \mathbb{R}$, và gọi $A_t$ là ánh xạ hằng đối xứng có dạng toàn phương $A_t \xi : \xi = |\xi|^2 + t \det \xi$.

1. $A_t$ thỏa mãn điều kiện Legendre khi và chỉ khi $|t| < 2$. Hằng số tốt nhất là $1 - \frac{|t|}{2}$.
2. $A_t$ thỏa mãn điều kiện Legendre-Hadamard với $a_0 = 1$ cho mọi $t$.
3. Với mọi $u \in H_0^1(U; \mathbb{R}^2)$ ta có $\int_U \det \nabla u \, dx = 0$, và do đó $\int_U A_t \nabla u : \nabla u \, dx = \int_U |\nabla u|^2 \, dx$.
:::

Chứng minh là nội dung của @exr:esy-separate-proof. Phần 2 đúng vì một ma trận hạng $1$ có định thức bằng $0$. @fig:esy-ellipticity cho thấy dạng toàn phương này trên các ma trận đường chéo.

::: figure fig:esy-ellipticity {fig=n11-esy-ellipticity width=0.9}
Dạng $|\xi|^2 + t \det \xi = x^2 + y^2 + t \, xy$ trên các ma trận có hai phần tử đường chéo $x$ và $y$, còn các phần tử khác bằng $0$. Hai đường đậm là các ma trận hạng $1$. (a) Với $t = 1$, mọi đường mức là elip. (b) Với $t = 3$, dạng này âm trong miền tô màu. Các đường của ma trận hạng $1$ nằm ngoài miền đó.
:::

Phần 3 nói rằng năng lượng không nhìn thấy định thức nếu các giá trị biên bằng $0$. Với $t = 3$, hàm dưới dấu tích phân âm tại một số ma trận, vậy mà tích phân vẫn ít nhất là $\int |\nabla u|^2$.

::: example ex:esy-determinant (Ba hệ thật ra là một)
Ta viết rõ $A_t$. Các phần tử của $A_t \xi$ là
$$ (A_t \xi)_1^1 = \xi_1^1 + \tfrac t2 \xi_2^2 , \quad (A_t \xi)_2^1 = \xi_2^1 - \tfrac t2 \xi_1^2 , \quad (A_t \xi)_1^2 = \xi_1^2 - \tfrac t2 \xi_2^1 , \quad (A_t \xi)_2^2 = \xi_2^2 + \tfrac t2 \xi_1^1 . $$
Với $u$ trơn, phương trình thứ nhất là $-\Delta u^1 - \frac t2 (\partial_1 \partial_2 u^2 - \partial_2 \partial_1 u^2) = -\Delta u^1$. Vậy hệ là $-\Delta u = f$ với mọi $t$. Các phương trình vi phân không xác định các hệ số của một hệ.

Với $t = 1$, giá trị nhỏ nhất của dạng trên các ma trận đơn vị là $\frac12$. Với $t = 3$, giá trị đó là $-\frac12$, đạt được tại $\xi = \frac{1}{\sqrt2} \operatorname{diag}(1, -1)$. Nếu chỉ dùng điều kiện Legendre, ta không thấy được rằng $t = 3$ cũng tốt như $t = 0$.
:::

## Bất đẳng thức Gårding

Nếu dạng cưỡng bức trên $H_0^1(U; \mathbb{R}^N)$, thì định lý Lax-Milgram cho nghiệm. Khi có điều kiện Legendre, ta không phải chứng minh gì thêm. Khi chỉ có điều kiện Legendre-Hadamard, đó là một định lý, và các hệ số phải liên tục.

::: theorem thm:esy-garding (Bất đẳng thức Gårding)
Cho $U \subset \mathbb{R}^n$ là một tập mở bị chặn. Giả sử các hệ số của $A$ liên tục trên $\bar U$ với $|A \xi| \le a_1 |\xi|$, và điều kiện Legendre-Hadamard đúng với $a_0$. Khi đó tồn tại một hằng số $C$ sao cho
$$ \int_U A \nabla u : \nabla u \, dx \ge \frac{a_0}{2} \int_U |\nabla u|^2 \, dx - C \int_U |u|^2 \, dx \qquad \text{với mọi } u \in H_0^1(U; \mathbb{R}^N) . $$ {#eq:esy-garding}
Hằng số này chỉ phụ thuộc vào $n$, $N$, $a_0$, $a_1$ và môđun liên tục của $A$. Nếu $A$ là hằng, thì trên mọi tập mở $U$
$$ \int_U A \nabla u : \nabla u \, dx \ge a_0 \int_U |\nabla u|^2 \, dx \qquad \text{với mọi } u \in H_0^1(U; \mathbb{R}^N) . $$ {#eq:esy-garding-constant}
:::

Đây là **bất đẳng thức Gårding**. Môđun liên tục của $A$ là hàm $\delta \mapsto \sup \{ |A(x) - A(y)| : x, y \in \bar U, \ |x - y| \le \delta \}$, trong đó $|A(x) - A(y)|$ là chuẩn của ánh xạ tuyến tính.

*Kế hoạch.* Với hệ số hằng, phép biến đổi Fourier biến $\nabla u$ thành $2\pi i \, \hat u(\xi) \otimes \xi$. Ma trận này có hạng $1$, nên @eq:esy-hadamard là đủ. Trên một hình cầu nhỏ, một $A$ liên tục gần như là hằng. Ta cắt $u$ thành các mảnh trên những hình cầu nhỏ, và mỗi lần cắt chỉ mất một bội của $\int |u|^2$.

::: proof
Hai vế liên tục theo $u \in H_0^1(U; \mathbb{R}^N)$. Vậy ta có thể giả sử $u \in C_c^\infty(U; \mathbb{R}^N)$, và thác triển $u$ bằng $0$ ra $\mathbb{R}^n$.

*Bước 1: hệ số hằng.* Ta có $\widehat{\partial_j u^\beta}(\xi) = 2\pi i \, \xi_j \hat u^\beta(\xi)$. Với $\xi \in \mathbb{R}^n$, gọi $M(\xi)$ là ma trận thực $N \times N$ có các phần tử $\sum_{i,j} A_{ij}^{\alpha\beta} \xi_i \xi_j$. Khi đó $M(\xi) p \cdot p = A(p \otimes \xi) : (p \otimes \xi) \ge a_0 |\xi|^2 |p|^2$ với $p \in \mathbb{R}^N$. Theo @thm:plch-plancherel
$$ \int A \nabla u : \nabla u \, dx = 4\pi^2 \int \sum_{\alpha, \beta} M(\xi)^{\alpha\beta} \, \hat u^\beta(\xi) \, \overline{\hat u^\alpha(\xi)} \, d\xi . $$
Vế trái là số thực, nên ta có thể lấy phần thực dưới dấu tích phân. Với $\hat u(\xi) = p + iq$, $p, q \in \mathbb{R}^N$, phần thực này là $M p \cdot p + M q \cdot q \ge a_0 |\xi|^2 |\hat u|^2$. Lại theo định lý Plancherel, $4\pi^2 \int |\xi|^2 |\hat u|^2 \, d\xi = \int |\nabla u|^2 \, dx$. Đây là @eq:esy-garding-constant.

*Bước 2: giá nhỏ.* Vì $A$ liên tục đều, tồn tại $\delta > 0$ sao cho $|A(x) - A(y)| \le \frac{a_0}{4}$ với mọi $x, y \in \bar U$ mà $|x - y| \le 2\delta$. Cho $v \in H_0^1(U; \mathbb{R}^N)$ bằng $0$ ở ngoài một hình cầu $B$ bán kính $\delta$ chứa một điểm $x_0$ của $U$. Áp dụng Bước 1 cho ánh xạ hằng $A(x_0)$, ta được
$$ \int A \nabla v : \nabla v \, dx \ge \int A(x_0) \nabla v : \nabla v \, dx - \frac{a_0}{4} \int |\nabla v|^2 \, dx \ge \frac{3a_0}{4} \int |\nabla v|^2 \, dx . $$

*Bước 3: một phân hoạch.* Lấy các điểm $x_k$ của lưới $\frac{\delta}{\sqrt n} \mathbb{Z}^n$. Mọi điểm của $\mathbb{R}^n$ cách một trong các điểm đó không quá $\frac\delta2$. Lấy $\eta \in C_c^\infty(B_\delta(0))$ không âm với $\eta > 0$ trên $\bar B_{\delta/2}(0)$, và đặt
$$ \zeta_k(x) = \eta(x - x_k) \Big( \sum_l \eta(x - x_l)^2 \Big)^{-1/2} , \qquad \text{khi đó} \quad \sum_k \zeta_k^2 = 1 , \quad \sum_k |\nabla \zeta_k|^2 \le C . $$
Tại mỗi điểm chỉ có một số bị chặn các số hạng khác $0$, và $C$ chỉ phụ thuộc vào $n$ và $\delta$. Lấy đạo hàm của $\sum_k \zeta_k^2 = 1$, ta được $2 \sum_k \zeta_k \nabla \zeta_k = 0$. Vậy trong $\nabla(\zeta_k u) = \zeta_k \nabla u + u \otimes \nabla \zeta_k$, các số hạng hỗn hợp triệt tiêu khi lấy tổng:
$$ \sum_k |\nabla (\zeta_k u)|^2 = |\nabla u|^2 + |u|^2 \sum_k |\nabla \zeta_k|^2 \ge |\nabla u|^2 . $$ {#eq:esy-partition}
*Bước 4: tổng.* Đặt $G_k = \nabla (\zeta_k u)$ và $Q_k = u \otimes \nabla \zeta_k$. Khi đó $\zeta_k \nabla u = G_k - Q_k$, và
$$ \int A \nabla u : \nabla u \, dx = \sum_k \int A (G_k - Q_k) : (G_k - Q_k) \, dx \ge \sum_k \int \Big( A G_k : G_k - 2 a_1 |G_k| |Q_k| - a_1 |Q_k|^2 \Big) dx . $$
Theo Bước 2 với $v = \zeta_k u$, và vì $2 a_1 |G_k| |Q_k| \le \frac{a_0}{4} |G_k|^2 + \frac{4 a_1^2}{a_0} |Q_k|^2$, vế phải ít nhất là $\frac{a_0}{2} \sum_k \int |G_k|^2 \, dx - C \sum_k \int |Q_k|^2 \, dx$. Theo @eq:esy-partition và $\sum_k |Q_k|^2 \le C |u|^2$, đại lượng này ít nhất bằng vế phải của @eq:esy-garding.
:::

Với hệ số biến thiên, không thể bỏ số hạng cuối. Trong mặt phẳng, lấy $A_{t(x)}$ của @prop:esy-separate với $t(x) = k \, \tau(x)$. Nếu $\tau$ liên tục và không phải là hằng trên một hình cầu nào đó trong $U$, thì $\int \tau \det \nabla u \, dx \ne 0$ với một $u \in C_c^\infty(U; \mathbb{R}^2)$ nào đó, và khi $k$ có dấu thích hợp và đủ lớn, năng lượng của $u$ này âm. Điều kiện @eq:esy-hadamard cũng là điều kiện cần: @exr:esy-plancherel suy ra nó từ @eq:esy-garding-constant.

::: corollary cor:esy-existence (Sự tồn tại với giá trị biên bằng 0)
Cho $U$ bị chặn với đường kính $d$, cho $f \in L^2(U; \mathbb{R}^N)$ và $F \in L^2(U; \mathbb{R}^{N \times n})$. Giả sử $A$ thỏa mãn điều kiện Legendre với $a_0$, hoặc $A$ là hằng và thỏa mãn điều kiện Legendre-Hadamard với $a_0$. Khi đó $-\operatorname{div}(A \nabla u) = f - \operatorname{div} F$ có đúng một nghiệm yếu $u \in H_0^1(U; \mathbb{R}^N)$, và
$$ \lVert \nabla u \rVert \le \frac{1}{a_0} \Big( \lVert F \rVert + \frac d\pi \lVert f \rVert \Big) . $$ {#eq:esy-existence}
:::

::: proof
Trong cả hai trường hợp, dạng $a(u, v) = \int A \nabla u : \nabla v \, dx$ thỏa mãn $a(u, u) \ge a_0 \lVert \nabla u \rVert^2$, theo @eq:esy-legendre hoặc theo @eq:esy-garding-constant. Theo @prop:psv-poincare, $\lVert u \rVert \le \frac d\pi \lVert \nabla u \rVert$, nên dạng này cưỡng bức trên $H_0^1(U; \mathbb{R}^N)$, và @thm:hilb-lax-milgram áp dụng được. Lấy $u$ làm hàm thử, ta được $a_0 \lVert \nabla u \rVert^2 \le \lVert F \rVert \lVert \nabla u \rVert + \lVert f \rVert \frac d\pi \lVert \nabla u \rVert$.
:::

Với $A$ liên tục và điều kiện Legendre-Hadamard, bất đẳng thức Gårding cho kết quả tương tự với $-\operatorname{div}(A \nabla u) + mu$ khi $m > C$. Khi $m = 0$, định lý luân phiên @thm:ewk-fredholm đúng, với cùng chứng minh.

::: check chk:esy-ellipticity
1. Với những $t$ nào thì $|\xi|^2 + t \, \xi_1^1 \xi_2^2$ thỏa mãn điều kiện Legendre-Hadamard trong mặt phẳng? So sánh với $|\xi|^2 + t \det \xi$.
2. Trong Bước 3, vì sao chọn $\sum_k \zeta_k^2 = 1$ tốt hơn chọn $\sum_k \zeta_k = 1$?
3. @eq:esy-garding-constant có đúng với mọi $u \in H^1(U; \mathbb{R}^N)$ không? Thử $A_3$ của @prop:esy-separate với một hàm tuyến tính.
:::
