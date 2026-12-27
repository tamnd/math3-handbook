---
title: Chuyển động Brown phẳng và các hàm giải tích
source: content/P6-stochastic-calculus/04-levy-bdg/04-bdg-conformal.md
source_hash: "339556a9"
translator: agent
reviewed_by: ""
---

Đồng nhất $\mathbb{R}^2$ với $\mathbb{C}$. Với một chuyển động Brown $(B^1, B^2)$ trong $\mathbb{R}^2$ và $z_0 \in \mathbb{C}$, quá trình $Z_t = z_0 + B^1_t + i B^2_t$ là một **chuyển động Brown phức** xuất phát từ $z_0$. Phần thực và phần ảo của nó là các chuyển động Brown thực độc lập, nên $\langle \operatorname{Re} Z \rangle_t = \langle \operatorname{Im} Z \rangle_t = t$ và $\langle \operatorname{Re} Z, \operatorname{Im} Z \rangle = 0$. Theo @thm:bdg-levy, một cặp martingale địa phương liên tục có ba móc này là một chuyển động Brown phức.

Cho $f$ là một [[analytic-function|hàm giải tích]] trên $\mathbb{C}$, với $u = \operatorname{Re} f$ và $v = \operatorname{Im} f$. Khi đó $u$ và $v$ điều hòa, và ta có các phương trình Cauchy-Riemann $\partial_1 u = \partial_2 v$, $\partial_2 u = -\partial_1 v$, với $f' = \partial_1 u + i \, \partial_1 v$ và $\lvert f' \rvert^2 = (\partial_1 u)^2 + (\partial_2 u)^2$. Các đẳng thức này biến @thm:bdg-dds thành một phát biểu về $f(Z)$.

::: theorem thm:bdg-conformal (Tính bất biến bảo giác)
Cho $f$ là một hàm giải tích khác hằng trên $\mathbb{C}$, cho $Z$ là một chuyển động Brown phức xuất phát từ $z_0$, và đặt
$$ A_t = \int_0^t \lvert f'(Z_s) \rvert^2 \, ds . $$ {#eq:bdg-conformal-clock}
Khi đó $A_\infty = \infty$ hầu chắc chắn, và có một chuyển động Brown phức $W$ xuất phát từ $f(z_0)$ sao cho hầu chắc chắn $f(Z_t) = W_{A_t}$ với mọi $t \ge 0$.
:::

::: proof
Theo @prop:itof-harmonic và @thm:itof-ito, $X = u(Z)$ và $Y = v(Z)$ là các martingale địa phương liên tục, với
$$ X_t = u(z_0) + \int_0^t \partial_1 u(Z_s) \, dB^1_s + \int_0^t \partial_2 u(Z_s) \, dB^2_s , \qquad Y_t = v(z_0) + \int_0^t \partial_1 v(Z_s) \, dB^1_s + \int_0^t \partial_2 v(Z_s) \, dB^2_s . $$
Theo @prop:itoi-stopping và các phương trình Cauchy-Riemann,
$$ \langle X \rangle_t = \int_0^t \bigl( (\partial_1 u)^2 + (\partial_2 u)^2 \bigr)(Z_s) \, ds = A_t = \langle Y \rangle_t , \qquad \langle X, Y \rangle_t = \int_0^t \bigl( \partial_1 u \, \partial_1 v + \partial_2 u \, \partial_2 v \bigr)(Z_s) \, ds = 0 . $$

Tiếp theo, ta chứng minh $A_\infty = \infty$. Vì $f'$ giải tích và không đồng nhất bằng $0$, có một hình tròn $D$ bán kính $r$ và một số $c > 0$ sao cho $\lvert f' \rvert \ge c$ trên $D$. Gọi $D'$ là hình tròn có cùng tâm và có bán kính $r/2$. Gọi $\rho_1$ là thời điểm đầu tiên ở trong $D'$, $\eta_1$ là thời điểm đầu tiên sau $\rho_1$ ở ngoài $D$, $\rho_2$ là thời điểm đầu tiên sau $\eta_1$ ở trong $D'$, và cứ thế tiếp tục. Các thời điểm này hữu hạn, vì $Z$ ghé qua $D'$ tại những thời điểm lớn tùy ý (@prop:ctm-recurrence). Với $k \ge 2$, điểm $Z_{\rho_k}$ nằm trên đường tròn bán kính $r/2$ quanh tâm của $D$. Theo tính Markov mạnh (@thm:ctm-strong-markov) và tính bất biến quay của @prop:bmc-rotation, các khoảng thời gian $\eta_k - \rho_k$ với $k \ge 2$ độc lập với nhau, và mỗi khoảng có phân phối của thời điểm thoát khỏi $D$ khi xuất phát từ một điểm của đường tròn đó. Chúng dương, nên tổng của chúng bằng vô hạn hầu chắc chắn. Trong những khoảng thời gian này quỹ đạo ở trong $D$, nên $A_\infty \ge c^2 \sum_{k \ge 2} (\eta_k - \rho_k) = \infty$.

Phần 3 của @thm:bdg-dds, áp dụng cho $X - X_0$ và $Y - Y_0$, cho một chuyển động Brown $(W^1, W^2)$ trong $\mathbb{R}^2$ với $X_t - X_0 = W^1_{A_t}$ và $Y_t - Y_0 = W^2_{A_t}$. Đặt $W = f(z_0) + W^1 + i W^2$.
:::

Đây là **tính bất biến bảo giác của chuyển động Brown**: một ánh xạ giải tích biến quỹ đạo của một chuyển động Brown phức thành quỹ đạo của một chuyển động Brown phức khác, chạy theo đồng hồ @eq:bdg-conformal-clock. Đồng hồ này chạy nhanh ở nơi $\lvert f' \rvert$ lớn, tức là nơi $f$ kéo giãn mặt phẳng. Theo ký hiệu phức, công thức Itô là $f(Z_t) = f(z_0) + \int_0^t f'(Z_s) \, dZ_s$, không có số hạng bậc hai, vì $\Delta u = \Delta v = 0$. Với $f$ giải tích trên một tập mở $U$, cùng phép tính đó cho các móc cho đến thời điểm thoát $T$ khỏi $U$, nhưng đồng hồ $A_T$ có thể hữu hạn. Khi đó cách dựng của @exr:bdg-finite-clock cho hai martingale thay cho phần 3 của @thm:bdg-dds, và $f(Z_{t \wedge T}) = W_{A_{t \wedge T}}$ với một chuyển động Brown phức $W$ xuất phát từ $f(z_0)$. @exr:bdg-cauchy-map thực hiện điều này.

::: example ex:bdg-winding (Chuyển động Brown phẳng quấn quanh 0)
Lấy $f = \exp$ và $z_0 = 0$, khi đó $A_t = \int_0^t e^{2 B^1_s} \, ds$ liên tục và tăng ngặt. Theo @thm:bdg-conformal, $e^{Z_t} = W_{A_t}$ với một chuyển động Brown phức $W$ xuất phát từ $1$. Vậy $W_s = e^{Z_{\alpha_s}}$, trong đó $\alpha$ là nghịch đảo liên tục của $A$, và $\theta_s = B^2_{\alpha_s}$ là một argument liên tục của $W_s$: $W_s = \lvert W_s \rvert e^{i \theta_s}$. Khi $s \to \infty$, ta có $\alpha_s \to \infty$, và $B^2$ có $\limsup_t B^2_t = \infty$ và $\liminf_t B^2_t = -\infty$. Vậy $\theta$ nhận mọi giá trị thực: quỹ đạo của $W$ quay quanh $0$ vô hạn lần theo mỗi chiều. Đây là một phát biểu về phân phối của quỹ đạo, nên nó đúng với mọi chuyển động Brown phức xuất phát từ $1$. Ví dụ này cũng cho thấy một lần nữa rằng $W$ không bao giờ chạm $0$ (@prop:ctm-recurrence), vì $e^{Z}$ không bao giờ bằng không. @fig:bdg-conformal vẽ một quỹ đạo và ảnh của nó.
:::

::: figure fig:bdg-conformal {fig=p6-bdg-conformal width=0.95}
(a) Một quỹ đạo của một chuyển động Brown phức $Z$ xuất phát từ $0$ trên $[0, 4]$, với các đường nằm ngang $\operatorname{Im} z = \pm \pi$ (nét đứt). (b) Ảnh $e^{Z}$ của nó, một chuyển động Brown phức đã đổi thời gian, xuất phát từ $1$. Mỗi lần $\operatorname{Im} Z$ tăng thêm $2 \pi$, ảnh quay quanh $0$ một vòng.
:::

Cũng định lý đó cho phép tính điểm mà tại đó một chuyển động Brown phức rời một nửa mặt phẳng.

::: proposition prop:bdg-cauchy-exit (Thoát khỏi nửa mặt phẳng trên)
Cho $Z$ là một chuyển động Brown phức xuất phát từ $i$, và đặt $\sigma = \inf\{t : \operatorname{Im} Z_t = 0\}$. Khi đó $\sigma < \infty$ hầu chắc chắn, và $\operatorname{Re} Z_\sigma$ có [[cauchy-distribution|phân phối Cauchy]] chuẩn tắc, với mật độ $\frac{1}{\pi (1 + x^2)}$.
:::

::: proof
Quá trình $\operatorname{Im} Z$ là một chuyển động Brown thực xuất phát từ $1$, và nó chạm $0$ hầu chắc chắn theo @prop:ctm-recurrence; vậy $\sigma < \infty$. Cho $u \ge 0$ và đặt $g(z) = e^{i u z}$. Trên nửa mặt phẳng trên đóng, $\lvert g(z) \rvert = e^{-u \operatorname{Im} z} \le 1$. Phần thực và phần ảo của $g$ điều hòa, nên theo @prop:itof-harmonic, phần thực và phần ảo của $g(Z_{t \wedge \sigma})$ là các martingale địa phương liên tục, bị chặn bởi $1$, do đó là các martingale (@prop:qvs-supermartingale). Vậy $\mathbb{E} \, g(Z_{t \wedge \sigma}) = g(i) = e^{-u}$. Khi $t \to \infty$, $g(Z_{t \wedge \sigma}) \to g(Z_\sigma) = e^{i u \operatorname{Re} Z_\sigma}$, và hội tụ bị chặn cho $\mathbb{E} \, e^{i u \operatorname{Re} Z_\sigma} = e^{-u}$. Với $u < 0$, lấy liên hợp phức. Vậy $\operatorname{Re} Z_\sigma$ có hàm đặc trưng $e^{-\lvert u \rvert}$ của phân phối Cauchy chuẩn tắc (@prop:chf-table), và @thm:chf-uniqueness kết thúc chứng minh.
:::

Khi xuất phát từ $x_0 + i y_0$ với $y_0 > 0$, phép tịnh tiến và phép co giãn (@thm:brown-invariance) cho điểm thoát $x_0 + y_0 C$, với $C$ có phân phối Cauchy chuẩn tắc. @exr:bdg-cauchy-map rút ra phân phối này theo cách khác, từ chứng minh của @thm:bdg-conformal, với ánh xạ $z \mapsto (z - i)/(z + i)$ từ nửa mặt phẳng lên hình tròn đơn vị.

::: example ex:bdg-cauchy-half (Điểm thoát nằm trong [-1, 1] với xác suất 1/2)
Theo @prop:bdg-cauchy-exit, $\mathbb{P}(\lvert \operatorname{Re} Z_\sigma \rvert \le 1) = \frac{2}{\pi} \arctan 1 = \frac12$ và $\mathbb{P}(\lvert \operatorname{Re} Z_\sigma \rvert \le 3) = \frac{2}{\pi} \arctan 3 = 0.7952$. Bước đi của @alg:bdg-half-plane, với $100000$ lần chạy xuất phát từ $i$ và $\varepsilon = 10^{-9}$, cho $0.4990$ với sai số chuẩn $0.0016$, và $0.7931$ với sai số chuẩn $0.0013$. @fig:bdg-cauchy so sánh các điểm thoát với mật độ Cauchy. Phân phối này không có trung bình: một nửa số điểm thoát nằm ngoài $[-1, 1]$, và khoảng một trong $16$ điểm nằm ngoài $[-10, 10]$.
:::

::: figure fig:bdg-cauchy {fig=p6-bdg-cauchy width=0.75}
Biểu đồ tần suất của các điểm thoát trong $[-5, 5]$ của @ex:bdg-cauchy-half, được chia tỉ lệ sao cho các cột của toàn bộ mẫu có diện tích $1$, và mật độ Cauchy chuẩn tắc (nét đứt).
:::

::: algorithm alg:bdg-half-plane (Bước đi trên các mặt cầu trong nửa mặt phẳng)
Hàm `HalfPlaneExit` chạy một bước đi xuất phát từ $x + i y$. Từ một điểm ở độ cao $y$, quỹ đạo rời hình tròn bán kính $y$ quanh điểm đó tại một điểm phân phối đều trên đường tròn, nhờ tính bất biến quay (@prop:bmc-rotation) và tính Markov mạnh. Bước đi nhảy tới điểm đó, và dừng khi ở dưới độ cao $\varepsilon$.

```go file=examples/P6/maxima/maxima.go region=sphere
for y >= eps {
    a := 2 * math.Pi * s.Uniform() // a uniform point of the circle
    x += y * math.Cos(a)
    y += y * math.Sin(a)
}
```
:::

::: check chk:bdg-conformal
1. Với $f(z) = z^2$ và $Z$ xuất phát từ $1$, đồng hồ $A_t$ là gì? Nó có tăng ngặt không?
2. Khi xuất phát từ $2 + 3i$, xác suất để $Z$ rời nửa mặt phẳng trên tại một điểm của $[-1, 5]$ là bao nhiêu?
:::
