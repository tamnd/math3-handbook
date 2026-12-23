---
title: "Ba số hạng"
source: content/N16-ergodic-theory/11-multiple-recurrence/04-fmr-roth.md
source_hash: "75fd8ca3"
translator: agent
reviewed_by: ""
---

Với ba số hạng, các trung bình không nhìn thấy cả hệ. Chúng chỉ nhìn thấy nhân tử Kronecker, tức là phần do các hàm riêng sinh ra. Trên nhân tử này mỗi quỹ đạo hoàn toàn bị chặn, nên @thm:fmr-compact áp dụng được.

::: theorem thm:fmr-roth (Sự quay lại bội ba)
Cho $(X, \mathcal{B}, \mu, T)$ là ergodic. Ánh xạ không nhất thiết phải khả nghịch, và không gian không nhất thiết phải chuẩn. Cho $\mathcal{K}$ là σ-đại số của nhân tử Kronecker.

1. Với các hàm đo được bị chặn $f$ và $g$
$$ \frac1N \sum_{n=0}^{N-1} \Big( U^n f \cdot U^{2n} g - U^n \mathbb{E}[f \mid \mathcal{K}] \cdot U^{2n} \mathbb{E}[g \mid \mathcal{K}] \Big) \to 0 \quad \text{trong } L^2(\mu) . $$ {#eq:fmr-characteristic}
2. Nếu $\mu(A) > 0$, thì @eq:fmr-positive đúng với $k = 3$.
:::

::: proof
*Phần 1, quy về trường hợp riêng.* Ta viết $f' = \mathbb{E}[f \mid \mathcal{K}]$ và $g' = \mathbb{E}[g \mid \mathcal{K}]$. Các hàm này bị chặn, và
$$ U^n f \, U^{2n} g - U^n f' \, U^{2n} g' = U^n(f - f') \, U^{2n} g + U^n f' \, U^{2n}(g - g') . $$
Kỳ vọng có điều kiện là phép chiếu trực giao lên $L^2(X, \mathcal{K}, \mu)$ (@thm:cexp-l2-projection). Không gian này là $H_d$ (@lem:kpm-algebra), và $H_c$ là phần bù trực giao của nó. Vậy $f - f'$ và $g - g'$ thuộc $H_c$. Ta chỉ cần chứng minh: nếu $f$ và $g$ bị chặn và một trong hai hàm thuộc $H_c$, thì các trung bình của $u_n = U^n f \cdot U^{2n} g$ dần tới $0$ trong $L^2(\mu)$.

*Các sai phân.* Cho $h \ge 0$. Mọi thừa số của $u_{n+h} \overline{u_n}$ đều chứa $U^n$, và $T^n$ bảo toàn tích phân. Vậy
$$ \langle u_{n+h}, u_n \rangle = \int \big( U^h f \cdot \overline{f} \big) \cdot U^n \big( U^{2h} g \cdot \overline{g} \big) \, d\mu . $$ {#eq:fmr-roth-differences}
Vì $T$ ergodic, định lý ergodic trung bình (@thm:bkh-von-neumann) nói rằng các trung bình theo $n$ dần tới tích của hai tích phân. Tích này là $\langle U^h f, f \rangle \, \langle U^{2h} g, g \rangle$. Vậy số $\gamma_h$ của @lem:wmx-van-der-corput là giá trị tuyệt đối của nó.

*Trung bình theo các sai phân.* Cho $f \in H_c$. Khi đó $\gamma_h \le \lVert g \rVert^2 \, \lvert \langle U^h f, f \rangle \rvert$. Theo @prop:kpm-splitting các số $\langle U^h f, f \rangle$ dần tới $0$ theo mật độ, nên các trung bình của giá trị tuyệt đối của chúng dần tới $0$ (@lem:wmx-density-one). Bây giờ thay vào đó cho $g \in H_c$, và đặt $b_m = \lvert \langle U^m g, g \rangle \rvert$. Khi đó $\gamma_h \le \lVert f \rVert^2 \, b_{2h}$. Các số $b_m$ không âm, nên
$$ \frac1H \sum_{h=0}^{H-1} b_{2h} \le 2 \cdot \frac{1}{2H} \sum_{m=0}^{2H-1} b_m \to 0 . $$ {#eq:fmr-double-times}
Trong cả hai trường hợp @lem:wmx-van-der-corput cho điều phải chứng minh.

*Phần 2.* Đặt $f = \mathbb{E}[1_A \mid \mathcal{K}]$. Khi đó $0 \le f \le 1$ và $\int f \, d\mu = \mu(A) > 0$. Ta lấy tích vô hướng của @eq:fmr-characteristic cho cặp $1_A, 1_A$ với hàm $1_A$. Hiệu giữa trung bình của $\mu(A \cap T^{-n}A \cap T^{-2n}A)$ và trung bình của $\int 1_A \, U^n f \, U^{2n} f \, d\mu$ dần tới $0$. Hàm $U^n f \, U^{2n} f$ đo được theo $\mathcal{K}$, vì $T^{-1}\mathcal{K} \subseteq \mathcal{K}$. Vậy tích phân cuối cùng là $\int f \, U^n f \, U^{2n} f \, d\mu$. Ta có $f \in H_d$, nên quỹ đạo của $f$ hoàn toàn bị chặn. Theo @thm:fmr-compact giới hạn dưới của các trung bình là dương.
:::

::: corollary cor:fmr-roth-integers (Định lý Roth)
Cho $E \subseteq \mathbb{Z}$ với $d^*(E) > 0$. Khi đó $E$ chứa ba số $a, a + n, a + 2n$ với $n \ge 1$.
:::

::: proof
Phần 2 của @thm:fmr-roth đúng với các hệ ergodic. Theo @prop:fmr-ergodic-reduction nó đúng với mọi hệ. Ta đã thấy sau @eq:fmr-positive rằng như thế là đủ.
:::

Chứng minh của định lý Roth đã hoàn tất. Bạn đọc chỉ quan tâm tới ba số hạng có thể đọc tiếp từ @sec:fmr-after.

## Giới hạn là một diện tích

::: example ex:fmr-area (Diện tích cho một khoảng)
Lấy một phép quay vô tỉ của đường tròn và $A = [0, 0.1)$. Theo @eq:fmr-rotation-mean các trung bình dần tới $\int_0^1 c(t) \, dt$. Đây là diện tích của tập các cặp $(x, t)$ với $x$, $x + t$ và $x + 2t$ thuộc $A$. Vậy giới hạn đếm tất cả các cấp số cộng ba số hạng trong $A$. Tập này là một hình bình hành với các đỉnh $(0, 0)$, $(0, 0.05)$, $(0.1, 0)$ và $(0.1, -0.05)$, như trong @fig:fmr-kronecker. Diện tích của nó là $0.1 \cdot 0.05 = 0.005$.
:::

::: figure fig:fmr-kronecker {fig=n16-fmr-kronecker width=0.95 panels=2}
Các cặp $(x, t)$ của @ex:fmr-area. Trái: hình bình hành. Với mỗi $t$ bề rộng của hàng là $c(t)$. Phải: dãy $200$ giá trị đầu tiên của $t = n\alpha$ modulo $1$ với $\alpha = \sqrt2 - 1$, và bề rộng $c(t)$ của mỗi giá trị đó.
:::

## Vì sao như thế chưa đủ cho bốn số hạng

::: example ex:fmr-four-terms (Bốn số hạng nhìn thấy nhiều hơn nhân tử Kronecker)
Cho $\alpha$ là số vô tỉ và $F(x, y) = (x + \alpha, y + x)$ trên xuyến. Theo quy nạp
$$ F^n(x, y) = \Big( x + n\alpha, \; y + nx + \frac{n(n-1)}{2} \alpha \Big) . $$ {#eq:fmr-skew-powers}
Đặt $f(x, y) = e^{2\pi i y}$. Theo @ex:kpm-skew $f \in H_c$, nên $\mathbb{E}[f \mid \mathcal{K}] = 0$. Với $(x, y)$ cố định, tọa độ thứ hai $q(n)$ của $F^n(x, y)$ là một đa thức bậc $2$ theo $n$, trước khi ta rút gọn modulo $1$. Vậy các sai phân cấp ba của nó bằng $0$, tức là $q(0) - 3q(n) + 3q(2n) - q(3n) = 0$. Do đó với mọi $n$
$$ f \cdot U^n \big( \overline{f}^{\,3} \big) \cdot U^{2n} \big( f^3 \big) \cdot U^{3n} \overline{f} = 1 . $$ {#eq:fmr-four-terms}
Các trung bình của tích này là $1$. Nhưng cả bốn hàm $f$, $\overline{f}^{\,3}$, $f^3$ và $\overline{f}$ đều có hình chiếu $0$ lên nhân tử Kronecker. Vậy @eq:fmr-characteristic không có dạng tương tự cho ba hàm và các thời điểm $n, 2n, 3n$.
:::

Host và Kra đã tìm ra một nhân tử lớn hơn có vai trò của $\mathcal{K}$ cho mỗi độ dài (@sec:fmr-after). Chứng minh của Furstenberg đi theo một con đường khác. Nó chứng tỏ rằng tính chất @eq:fmr-positive đi lên từ mỗi nhân tử tới một nhân tử lớn hơn, cho đến khi nó đạt tới cả hệ.

::: check chk:fmr-roth
1. Chứng minh của phần 1 dùng tính ergodic của $T$ ở đâu?
2. Cho $T$ trộn yếu. Khi đó $\mathcal{K}$ là gì, và phần 1 nói gì?
3. Kiểm tra $q(0) - 3q(n) + 3q(2n) - q(3n) = 0$ với $q(n) = n(n-1)$.
:::
