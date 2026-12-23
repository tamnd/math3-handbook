---
title: "Dạng bình phương khả tích"
source: content/G6-riemann-surfaces/04-hodge-decomposition/03-hodg-l2.md
source_hash: "782b72e7"
translator: agent
reviewed_by: ""
---

Cho $X$ là một mặt Riemann, compact hoặc không. Ký hiệu $A^1_c(X)$ là không gian vectơ phức các $1$-dạng trơn có giá compact trên $X$. Không gian này có tích trong $\langle \omega, \eta \rangle = \int_X \omega \wedge \star \bar\eta$ của @def:sdf-inner-product, tuyến tính theo biến thứ nhất, và có chuẩn $\| \omega \|$. Trong một bản đồ, với $\omega = P \, dx + Q \, dy$ và $\eta = R \, dx + S \, dy$, ta có $\omega \wedge \star \bar\eta = (P \bar R + Q \bar S) \, dx \wedge dy$ (@eq:sdf-pointwise). Không gian này không đầy đủ, nên một dãy các dạng có năng lượng dần tới cận dưới đúng có thể không có giới hạn trong đó. Ta thêm vào các giới hạn.

## Bổ sung đầy đủ

::: definition def:hodg-square-integrable (1-dạng bình phương khả tích) {lean="none: Mathlib không có không gian các 1-dạng bình phương khả tích trên một mặt"}
Không gian $L^2(X)$ là bổ sung đầy đủ của $A^1_c(X)$ theo mêtric $\| \omega - \eta \|$ (@def:cmpl-completion). Các phần tử của nó là các **1-dạng bình phương khả tích** trên $X$.
:::

Theo @thm:cmpl-completion-exists, bổ sung đầy đủ tồn tại và duy nhất. Một phần tử $\xi$ của nó là giới hạn của các dạng $\omega_n \in A^1_c(X)$. Hai dãy Cauchy có cùng giới hạn khi khoảng cách giữa chúng dần tới $0$. Các phép toán của không gian vectơ và tích trong chuyển qua giới hạn: với $\xi = \lim \omega_n$ và $\zeta = \lim \eta_n$, ta đặt

$$ \xi + \zeta = \lim (\omega_n + \eta_n) , \qquad c \, \xi = \lim c \, \omega_n , \qquad \langle \xi, \zeta \rangle = \lim \langle \omega_n, \eta_n \rangle . $$

Giới hạn cuối tồn tại và không phụ thuộc vào các dãy, vì theo bất đẳng thức Cauchy-Schwarz (@thm:cip-cauchy-schwarz)

$$ | \langle \omega_n, \eta_n \rangle - \langle \omega_m, \eta_m \rangle | \le \| \omega_n - \omega_m \| \, \| \eta_n \| + \| \omega_m \| \, \| \eta_n - \eta_m \| . $$ {#eq:hodg-pairing-limit}

Các quy tắc của một tích trong chuyển qua giới hạn, và $\langle \xi, \xi \rangle = \lim \| \omega_n \|^2$ chỉ bằng $0$ khi $\xi = 0$. Vậy $L^2(X)$ là một không gian tích trong đầy đủ trên $\mathbb{C}$, và $A^1_c(X)$ trù mật trong nó. Đặc biệt, một phần tử $\xi$ thỏa $\langle \xi, \varphi \rangle = 0$ với mọi $\varphi \in A^1_c(X)$ thì bằng $0$. Toán tử sao bảo toàn chuẩn, nên nó mở rộng lên $L^2(X)$, với $\star \star = -1$ và $\langle \star \xi, \star \zeta \rangle = \langle \xi, \zeta \rangle$.

Cho đến lúc này, một phần tử của $L^2(X)$ chỉ là một lớp các dãy Cauchy. Nó không có giá trị tại từng điểm, và nó không nhất thiết đến từ một dạng trơn. Trên xuyến vuông, cho $h_n(x)$ là các hàm trơn chu kỳ $1$ với giá trị trong $[0, 1]$. Cho chúng hội tụ về $1$ trên $(0, \frac{1}{2})$ và về $0$ trên $(\frac{1}{2}, 1)$, sao cho với $m > n$ thì $h_n \ne h_m$ chỉ trên các khoảng có tổng độ dài không quá $4/n$. Khi đó $\| h_n \, dx - h_m \, dx \|^2 \le 4/n$, và giới hạn là một dạng có hệ số bậc thang, không phải một dạng liên tục.

## Dạng trơn như những phần tử

Trên một mặt compact, mọi dạng trơn đều là một phần tử của $L^2(X)$. Trên một mặt $X$ tổng quát, các dạng có chuẩn hữu hạn là những phần tử như vậy. Cho $\omega$ là một $1$-dạng trơn. Trong một bản đồ, $2$-dạng $\omega \wedge \star \bar\omega$ bằng $(|P|^2 + |Q|^2) \, dx \wedge dy$, nên nó $\ge 0$. Đặt

$$ \| \omega \|^2 = \sup_\chi \int_X \chi \; \omega \wedge \star \bar\omega \in [0, \infty] , $$ {#eq:hodg-norm}

với cận trên lấy theo mọi hàm trơn $\chi \colon X \to [0, 1]$ có giá compact. Với $\omega \in A^1_c(X)$, đây chính là chuẩn cũ.

::: lemma lem:hodg-embed (Dạng trơn có chuẩn hữu hạn) {lean="none: phát biểu dùng không gian các 1-dạng bình phương khả tích trên một mặt, mà Mathlib không có"}
Cho $\omega$ là một $1$-dạng trơn trên $X$ với $\| \omega \| < \infty$. Có đúng một $\xi \in L^2(X)$ thỏa

$$ \langle \xi, \varphi \rangle = \int_X \omega \wedge \star \bar\varphi \qquad \text{với mọi } \varphi \in A^1_c(X) . $$ {#eq:hodg-represents}

Phần tử này có chuẩn $\| \xi \| = \| \omega \|$. Ánh xạ $\omega \mapsto \xi$ là tuyến tính và đơn ánh.
:::

::: proof
Tính duy nhất đúng vì $A^1_c(X)$ trù mật. Để chứng minh sự tồn tại, lấy các tập compact $K_1 \subseteq K_2 \subseteq \cdots$ có hợp bằng $X$ và $K_n \subseteq \operatorname{int} K_{n+1}$ (@lem:pou-compact-exhaustion), và các hàm trơn $\chi_n \colon X \to [0, 1]$ với $\chi_n = 1$ trên $K_n$ và giá nằm trong $\operatorname{int} K_{n+1}$ (@prop:pou-cutoff). Đặt $I(\chi) = \int_X \chi \, \omega \wedge \star \bar\omega$. Khi đó $\chi_n \le \chi_{n+1}$, nên các số $I(\chi_n)$ tăng, và chúng không vượt quá $\| \omega \|^2$. Mỗi hàm $\chi$ trong @eq:hodg-norm có giá nằm trong một $K_n$ nào đó, nên $I(\chi) \le I(\chi_n)$ và $I(\chi_n) \to \| \omega \|^2$.

Với $m > n \ge 2$, hàm $\chi_m - \chi_n$ bằng $0$ trên $K_n$ và ở ngoài $K_{m+1}$. Vậy $(\chi_m - \chi_n)^2 \le \chi_{m+1} - \chi_{n-1}$ tại mọi điểm, và

$$ \| \chi_m \omega - \chi_n \omega \|^2 \le I(\chi_{m+1}) - I(\chi_{n-1}) \to 0 . $$

Vậy $(\chi_n \omega)$ là một dãy Cauchy. Gọi $\xi$ là giới hạn của nó. Với $\varphi \in A^1_c(X)$, ta có $\chi_n = 1$ trên giá của $\varphi$ với mọi $n$ đủ lớn, nên $\langle \xi, \varphi \rangle = \lim \langle \chi_n \omega, \varphi \rangle = \int_X \omega \wedge \star \bar\varphi$. Vì $\chi_{n-1} \le \chi_n^2 \le \chi_n$ nên chuẩn $\| \chi_n \omega \|^2 = I(\chi_n^2)$ dần tới $\| \omega \|^2$.

Theo @eq:hodg-represents, ánh xạ này là tuyến tính. Nếu $\omega(p) \ne 0$, lấy một hàm bướu $\psi$ tại $p$. Khi đó $\langle \xi, \psi \omega \rangle = I(\psi) > 0$, nên $\xi \ne 0$.
:::

Ta cũng viết $\omega$ cho phần tử $\xi$. Tổng quát hơn, cho $U \subseteq X$ là một tập mở và $\omega$ là một dạng trơn trên $U$. Ta nói $\xi \in L^2(X)$ *là dạng $\omega$ trên $U$*, hay $\xi$ trơn trên $U$, nếu @eq:hodg-represents đúng với mọi $\varphi \in A^1_c(X)$ có giá nằm trong $U$. Theo bước cuối của chứng minh trên, khi đó $\omega$ là duy nhất. Vậy nếu $\xi$ trơn trên mỗi tập của một phủ mở thì các dạng địa phương trùng nhau trên các phần giao, và một phân hoạch đơn vị cho thấy $\xi$ trơn trên hợp của chúng.

## Phép chiếu trực giao

Công cụ trung tâm đúng trong mọi không gian tích trong đầy đủ (@fig:hodg-projection). Một không gian con $K$ là đóng nếu nó chứa giới hạn của mọi dãy hội tụ trong $K$, và $K^\perp$ là tập mọi $z$ thỏa $\langle z, k \rangle = 0$ với mọi $k \in K$.

::: theorem thm:hodg-projection (Định lý hình chiếu)
Cho $V$ là một không gian tích trong đầy đủ trên $\mathbb{R}$ hoặc $\mathbb{C}$, và cho $K$ là một không gian con đóng.

1. Với mỗi $x \in V$, có đúng một $k \in K$ thỏa $\| x - k \| \le \| x - k' \|$ với mọi $k' \in K$.
2. Phần tử $k$ này là phần tử duy nhất của $K$ thỏa $x - k \in K^\perp$. Do đó $V = K \oplus K^\perp$.
:::

::: proof
1. Đặt $\delta = \inf_{k' \in K} \| x - k' \|$, và chọn $k_n \in K$ với $\| x - k_n \| \to \delta$. Trong một không gian tích trong, khai triển cả hai bình phương ở vế trái cho ta đẳng thức hình bình hành
$$ \| u + v \|^2 + \| u - v \|^2 = 2 \| u \|^2 + 2 \| v \|^2 . $$ {#eq:hodg-parallelogram}
Áp dụng luật này cho $u = x - k_n$ và $v = x - k_m$. Khi đó $u + v = 2 (x - \frac{1}{2}(k_n + k_m))$ với $\frac{1}{2} (k_n + k_m) \in K$, nên $\| u + v \|^2 \ge 4 \delta^2$ và
$$ \| k_n - k_m \|^2 \le 2 \| x - k_n \|^2 + 2 \| x - k_m \|^2 - 4 \delta^2 \to 0 . $$ {#eq:hodg-minimizing}
Vậy $(k_n)$ là một dãy Cauchy. Vì $V$ đầy đủ nên dãy này có giới hạn $k$, và $k \in K$ vì $K$ đóng. Chuẩn là liên tục, nên $\| x - k \| = \delta$. Nếu $k'$ là một điểm thứ hai có khoảng cách $\delta$, cùng ước lượng đó cho $k$ và $k'$ cho ta $\| k - k' \|^2 \le 0$.
2. Đặt $z = x - k$, lấy $k' \in K$ với $k' \ne 0$, và đặt $c = \langle z, k' \rangle / \| k' \|^2$. Khi đó
$$ \delta^2 \le \| z - c k' \|^2 = \| z \|^2 - \frac{| \langle z, k' \rangle |^2}{\| k' \|^2} = \delta^2 - \frac{| \langle z, k' \rangle |^2}{\| k' \|^2} , $$
nên $\langle z, k' \rangle = 0$. Như vậy $x = k + z$ với $z \in K^\perp$. Nếu cũng có $x = k_1 + z_1$ với cùng tính chất đó thì $k - k_1 = z_1 - z$ nằm trong $K$ và trong $K^\perp$. Vậy nó trực giao với chính nó, và nó bằng $0$.
:::

::: lean thm:hodg-projection
:::

::: figure fig:hodg-projection {fig=g6-hodg-projection width=0.9}
Chứng minh của định lý hình chiếu. (a) Điểm $k$ của $K$ gần $x$ nhất là chân đường vuông góc, và $k'$ là một điểm khác của $K$. (b) Hai điểm $k_n$ và $k_m$ của $K$ gần như gần nhất. Hình bình hành có các cạnh $x - k_n$ và $x - k_m$ có các đường chéo $2(x - b)$ và $k_n - k_m$, trong đó $b$ là trung điểm của $k_n$ và $k_m$. Vì $\| x - b \| \ge \delta$ nên đường chéo thứ hai ngắn.
:::

Tính đầy đủ được dùng một lần, cho giới hạn của $(k_n)$, đó là bước mà lập luận của Riemann còn thiếu.

## Hai không gian con trực giao

Ký hiệu $C^\infty_c(X)$ là tập các hàm trơn $f \colon X \to \mathbb{C}$ có giá compact.

::: definition def:hodg-exact-closure (Các không gian E và E⋆) {lean="none: định nghĩa dùng không gian các 1-dạng bình phương khả tích trên một mặt, mà Mathlib không có"}
Không gian $E \subseteq L^2(X)$ là bao đóng của $\{ df : f \in C^\infty_c(X) \}$, và $E^\star$ là bao đóng của $\{ \star df : f \in C^\infty_c(X) \}$.
:::

Cả hai đều là không gian con đóng, và $\star E = E^\star$, $\star E^\star = E$. Các công thức tiếp theo cho biết một dạng trơn trực giao với chúng nghĩa là gì.

::: proposition prop:hodg-orthogonal (Tính trực giao) {lean="none: phát biểu dùng bao đóng của các không gian dạng khớp trong các 1-dạng bình phương khả tích trên một mặt, mà Mathlib không có"}
1. Hai không gian $E$ và $E^\star$ trực giao với nhau.
2. Cho $\omega$ là một $1$-dạng trơn trên một tập mở $U \subseteq X$, và cho $f \in C^\infty_c(U)$. Khi đó
$$ \int_U \omega \wedge \star \overline{df} = - \int_U \bar f \, d \star \omega , \qquad \int_U \omega \wedge \star \overline{\star df} = - \int_U \bar f \, d\omega . $$ {#eq:hodg-by-parts}
3. Một $1$-dạng trơn $\omega$ trên $U$ là điều hòa khi và chỉ khi cả hai tích phân trong @eq:hodg-by-parts bằng $0$ với mọi $f \in C^\infty_c(U)$.
:::

::: proof
*Phần 2.* Theo công thức trong một bản đồ, tích $\omega \wedge \star \eta$ đối xứng theo $\omega$ và $\eta$. Vậy biểu thức dưới dấu tích phân thứ nhất là $d\bar f \wedge \star \omega = d(\bar f \star \omega) - \bar f \, d \star \omega$. Biểu thức thứ hai là $- \omega \wedge d\bar f = d\bar f \wedge \omega = d(\bar f \omega) - \bar f \, d\omega$, vì $\star \star = -1$. Các dạng $\bar f \star \omega$ và $\bar f \omega$ có giá compact trong $U$, nên theo định lý Stokes (@thm:stk-stokes) các tích phân của $d(\bar f \star \omega)$ và $d(\bar f \omega)$ bằng $0$.

*Phần 1.* Với $g, f \in C^\infty_c(X)$, công thức thứ hai với $\omega = dg$ cho $\langle dg, \star df \rangle = - \int_X \bar f \, d(dg) = 0$. Theo @eq:hodg-pairing-limit, điều này chuyển qua các bao đóng.

*Phần 3.* Nếu $\omega$ là điều hòa thì cả hai vế phải đều bằng $0$. Ngược lại, giả sử $d\omega = h \, dx \wedge dy$ gần một điểm $p$ với $h(p) \ne 0$. Với một hàm bướu $\psi$ tại $p$ có giá nhỏ và $f = \psi h$, ta có $\int \bar f \, d\omega = \int \psi |h|^2 \, dx \, dy > 0$. Lập luận tương tự cũng đúng cho $d \star \omega$.
:::

Tổng $E \oplus E^\star$ là đóng. Thật vậy, nếu $e_n + e_n^\star$ hội tụ thì $\| e_n - e_m \|^2 + \| e_n^\star - e_m^\star \|^2 = \| (e_n + e_n^\star) - (e_m + e_m^\star) \|^2 \to 0$, nên cả hai phần đều hội tụ. Đặt $\mathcal{H}(X) = (E \oplus E^\star)^\perp$. Theo @thm:hodg-projection (@fig:hodg-three-spaces),

$$ L^2(X) = E \oplus E^\star \oplus \mathcal{H}(X) . $$ {#eq:hodg-three-spaces}

Theo @prop:hodg-orthogonal, một dạng trơn có chuẩn hữu hạn thuộc $\mathcal{H}(X)$ khi và chỉ khi nó điều hòa: nếu $\omega$ trực giao với mọi $df$ và $\star df$ thì nó cũng trực giao với các bao đóng. Nhưng một phần tử của $\mathcal{H}(X)$ là một giới hạn trong một không gian trừu tượng, và chưa có gì nói rằng nó là một dạng.

::: figure fig:hodg-three-spaces {fig=g6-hodg-three-spaces width=0.62}
Phép tách @eq:hodg-three-spaces, vẽ thành ba trục trực giao. Một dạng bình phương khả tích $\omega$ là tổng các hình chiếu $e$, $e^\star$ và $h$ của nó. Một dạng đóng nằm trong mặt phẳng của $E$ và $\mathcal{H}(X)$. Thực ra $E$ và $E^\star$ có số chiều vô hạn, và trên một mặt compact, $\mathcal{H}(X)$ có số chiều $2g$.
:::

::: check chk:hodg-l2
1. Trong các dạng $dx$, $dz/z$, $dz/z^2$ và $e^{-|z|^2} dz$, dạng nào có chuẩn hữu hạn trên $\{ |z| > 1 \}$?
2. Trên xuyến vuông, hãy tìm các phần trong $E$, $E^\star$ và $\mathcal{H}(X)$ của $\omega = (1 + \cos 2 \pi x + \cos 2 \pi y) \, dx$.
3. Chứng minh của @thm:hodg-projection dùng việc $K$ là một không gian con ở đâu, và dùng việc $K$ đóng ở đâu?
:::
