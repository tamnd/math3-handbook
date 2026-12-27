---
title: "Tính liên tục Hölder qua các tích phân"
source: content/N11-elliptic-equations/06-schauder-estimates/03-esc-campanato.md
source_hash: "09f43297"
translator: agent
reviewed_by: ""
---

## Tích phân dao độ

Một nghiệm yếu đi kèm với các tích phân, không phải với các giá trị. Vì vậy ta muốn nhìn thấy tính liên tục Hölder trong các tích phân. Với một tập đo được bị chặn $E$ có độ đo dương và $g \in L^2(E)$, nhận giá trị trong $\mathbb{R}$ hoặc $\mathbb{R}^m$, cho $g_E$ là trung bình của $g$ trên $E$ và đặt
$$ J(g, E) = \int_E |g - g_E|^2 \, dx . $$ {#eq:esc-oscillation}
Ta gọi $J(g, E)$ là *tích phân dao độ*. Ba quy tắc làm cho nó dễ dùng:
$$ \begin{gathered} J(g, E) = \min_m \int_E |g - m|^2 \, dx , \qquad J(g, E) \le J(g, E') \ \text{ với } E \subset E' , \\ J(g + h, E) \le 2 J(g, E) + 2 J(h, E) . \end{gathered} $$ {#eq:esc-oscillation-rules}
Giá trị nhỏ nhất được lấy trên các hằng số $m$. Quy tắc thứ nhất đúng vì $\int_E |g - m|^2 \, dx = J(g, E) + |E| \, |g_E - m|^2$. Quy tắc thứ hai được suy ra nếu ta lấy $m = g_{E'}$ trên tập nhỏ hơn. Quy tắc thứ ba là $|p + q|^2 \le 2|p|^2 + 2|q|^2$.

Nếu $g$ liên tục Hölder với nửa chuẩn $M$, thì $|g - g(x)| \le M r^\gamma$ trên $B_r(x)$, và quy tắc thứ nhất cho $J(g, B_r(x)) \le \omega_n M^2 r^{n + 2\gamma}$. Điều bất ngờ là chiều ngược lại. @fig:esc-campanato cho thấy $J$ với một hàm có hai số mũ khác nhau.

::: figure fig:esc-campanato {fig=n11-esc-campanato width=0.95}
Một hàm và dao độ của nó tại hai điểm. (a) Hàm $u(x) = |x|^{1/2} + \frac12 |x - 1|$ cùng các giá trị trung bình của nó trên ba khoảng quanh $0$. (b) Căn của $J(u, B_r(x)) / |B_r|$ theo $r$, trên thang lôgarit ở cả hai trục, với $x = 0$ có hệ số góc $\frac12$ và với $x = 1$ có hệ số góc $1$.
:::

::: theorem thm:esc-campanato (Cách đặc trưng Campanato)
Cho $U \subset \mathbb{R}^n$ là mở và $0 < \gamma \le 1$. Cho $V \subset U$, $R_0 > 0$ và $\kappa > 0$ sao cho các tập $U_r(x) = U \cap B_r(x)$ có $|U_r(x)| \ge \kappa r^n$ với $x \in V$ và $0 < r \le R_0$. Cho $u \in L^2(U)$ và $M \ge 0$ với
$$ J(u, U_r(x)) \le M^2 \, r^{n + 2\gamma} \qquad \text{với mọi } x \in V , \ 0 < r \le R_0 . $$ {#eq:esc-campanato}
Khi đó $u$ bằng hầu khắp nơi trong $V$ một hàm liên tục, mà ta lại gọi là $u$, và
$$ |u(x) - u(y)| \le C M |x - y|^\gamma \ \text{ với } x, y \in V, \ |x - y| \le \tfrac12 R_0 , \qquad \sup_V |u| \le C \big( R_0^{-n/2} \lVert u \rVert_{L^2(U)} + R_0^\gamma M \big) . $$ {#eq:esc-campanato-result}
Hằng số $C$ chỉ phụ thuộc vào $n$, $\gamma$ và $\kappa$.
:::

Ta gọi đây là **cách đặc trưng Campanato** của tính liên tục Hölder. Điều kiện về $\kappa$ đúng với $V = U$ cho mỗi tập lồi bị chặn. Nếu $d$ là đường kính của nó và $r \le d$, thì $U$ chứa tập $\{ x + \frac rd (y - x) : y \in U \}$, tập này nằm trong $B_r(x)$ và có độ đo $\frac{r^n}{d^n} |U|$. Vậy $\kappa = |U| / d^n$ với mọi $r \le d$. Với một hình cầu, số này là $2^{-n} \omega_n$, và với một nửa hình cầu, nó là $2^{-n-1} \omega_n$.

::: proof
Ta ký hiệu $u_r(x)$ là trung bình của $u$ trên $U_r(x)$.

*Các trung bình trên những hình cầu có bán kính giảm một nửa.* Cho $x \in V$ và $0 < r \le R_0$. Trên $U_{r/2}(x)$ ta có $|u_r(x) - u_{r/2}(x)|^2 \le 2 |u - u_r(x)|^2 + 2 |u - u_{r/2}(x)|^2$. Lấy tích phân trên $U_{r/2}(x)$, tập này có độ đo ít nhất là $\kappa (r/2)^n$, và dùng @eq:esc-campanato:
$$ |u_r(x) - u_{r/2}(x)| \le C M r^\gamma . $$
Thay $r$ bằng $r 2^{-k}$. Tổng theo $k \ge 0$ là một chuỗi hình học với công bội $2^{-\gamma}$. Vậy $\bar u(x) = \lim_k u_{r 2^{-k}}(x)$ tồn tại, và $|u_r(x) - \bar u(x)| \le C M r^\gamma$ với mọi $0 < r \le R_0$. Cũng phép tính đó với một $\rho \in [\frac r2, r]$ bất kỳ thay cho $\frac r2$, ta được $|u_r(x) - u_\rho(x)| \le C M r^\gamma$. Với một bán kính xuất phát khác $r'$, mỗi $r 2^{-k}$ có một số $r' 2^{-j}$ trong $[r 2^{-k-1}, r 2^{-k}]$. Vậy giới hạn không phụ thuộc vào cách chọn $r$. Với hầu hết $x \in V$, giới hạn này là $u(x)$, theo @thm:ldiff-lebesgue-differentiation.

*Hai điểm.* Cho $x, y \in V$ và $d = |x - y| \le \frac12 R_0$, $d > 0$. Tập $U_d(x)$ nằm trong $U_{2d}(x)$ và trong $U_{2d}(y)$. Lấy tích phân $|u_{2d}(x) - u_{2d}(y)|^2 \le 2|u - u_{2d}(x)|^2 + 2|u - u_{2d}(y)|^2$ trên $U_d(x)$. Ta được $\kappa d^n \, |u_{2d}(x) - u_{2d}(y)|^2 \le 4 M^2 (2d)^{n + 2\gamma}$. Do đó
$$ |\bar u(x) - \bar u(y)| \le |\bar u(x) - u_{2d}(x)| + |u_{2d}(x) - u_{2d}(y)| + |u_{2d}(y) - \bar u(y)| \le C M d^\gamma . $$

*Cận trên đúng.* $|\bar u(x)| \le |u_{R_0}(x)| + C M R_0^\gamma$, và theo bất đẳng thức Cauchy-Schwarz, $|u_{R_0}(x)| \le (\kappa R_0^n)^{-1/2} \lVert u \rVert_{L^2(U)}$.
:::

## Hai ví dụ

::: example ex:esc-power-log (Một lũy thừa và một lôgarit)
Xét $u = |x|^\gamma$ trên $\mathbb{R}^n$. Bằng phép co giãn $x = ry$ ta có $J(u, B_r) = r^{n + 2\gamma} J(u, B_1)$, đúng như phải có tại $0$. Với $x \ne 0$ và $r < \frac12 |x|$, hàm này trơn trên $B_r(x)$, và ở đó $J$ có cỡ nhỏ hơn là $r^{n+2} |x|^{2\gamma - 2}$. Số mũ của $J$ phụ thuộc vào điểm, và định lý cần số mũ xấu nhất.

Bây giờ xét $u = \log |x|$. Trên $B_r$ ta có $\log |ry| = \log r + \log |y|$, và một hằng số thì không tính đến. Vậy $J(u, B_r) = r^n J(u, B_1)$: đây là điều kiện @eq:esc-campanato với $\gamma = 0$. Quanh các điểm khác điều kiện này cũng đúng, với một hằng số không phụ thuộc vào điểm (@chk:esc-campanato). Nhưng $\log |x|$ không bị chặn. Vậy định lý sai với $\gamma = 0$. Trong chứng minh, chuỗi $\sum 2^{-k\gamma}$ phân kỳ. Một lần nữa, lôgarit nằm ở đầu mút của thang số mũ.
:::

Các hàm thỏa mãn điều kiện này với $\gamma = 0$ quan trọng trong giải tích điều hòa, và N13 nghiên cứu chúng. Với chương này, chúng là một lời cảnh báo.

Điều kiện này không thay đổi khi ta sửa $u$ trên các tập có độ đo không, và nó được giữ khi lấy giới hạn trong $L^2$. Nó không đòi hỏi đạo hàm nào và không đòi hỏi giá trị nào tại một điểm. Vì lý do này, phần lớn các chứng minh về tính liên tục Hölder cho nghiệm của phương trình eliptic, kể cả các chứng minh của Chương 12 cho hệ, kết thúc bằng @thm:esc-campanato.

::: check chk:esc-campanato
1. Hãy tính $J(u, B_r)$ với một hàm tuyến tính $u = p \cdot x$, và tìm số mũ của nó.
2. Hãy chứng tỏ $J(\log |x|, B_r(y)) \le C r^n$ với $C$ không phụ thuộc vào $y$ và $r$. Hãy xét riêng $r < \frac12 |y|$ và $r \ge \frac12 |y|$.
3. Giả sử $J(u, B_r(x)) \le M^2 r^{n+2\gamma}$ với mọi hình cầu trong $\mathbb{R}^n$ với một $\gamma > 1$. $u$ là hàm gì?
4. Vì sao cần điều kiện về $\kappa$? Hãy xét một miền có điểm lùi, tại chính điểm lùi đó.
:::
