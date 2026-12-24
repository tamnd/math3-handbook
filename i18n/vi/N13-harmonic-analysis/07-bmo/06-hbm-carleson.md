---
title: "Độ đo Carleson"
source: content/N13-harmonic-analysis/07-bmo/06-hbm-carleson.md
source_hash: "907f77c2"
translator: agent
reviewed_by: ""
---

Cho $u$ là mở rộng Poisson của $f \in L^p(\mathbb{R}^n)$ lên nửa không gian $\{(y, t) : y \in \mathbb{R}^n, \ t > 0\}$. Với những độ đo $\mu$ nào trên nửa không gian thì $\int |u|^p \, d\mu \le C \lVert f \rVert_p^p$? Với $f = 1_B$, ở đó $B$ là một hình cầu bán kính $r$, hàm $u$ không nhỏ tại các điểm $(y, t)$ có bóng $B_t(y)$ nằm trong $B$. Vậy $\mu$ của tập này phải không quá một hằng số nhân với $|B|$. Theo định lý Carleson điều kiện này cũng là đủ.

Với một tập mở $O \subseteq \mathbb{R}^n$ *lều* trên $O$ là $\mathcal{T}(O) = \{ (y, t) : t > 0, \ B_t(y) \subseteq O \}$. Với một hình cầu đây là một hình nón, $\mathcal{T}(B_r(x)) = \{ (y, t) : t > 0, \ |y - x| + t \le r \}$. @fig:hbm-tent cho thấy ở bên trái trường hợp $n = 1$.

::: definition def:hbm-carleson-measure (Độ đo Carleson) {lean="none: Mathlib has no Carleson measures"}
Một độ đo Borel $\mu$ trên nửa không gian là một **độ đo Carleson** với hằng số $A$ nếu
$$ \mu(\mathcal{T}(B)) \le A \, |B| \qquad \text{với mọi hình cầu } B \subset \mathbb{R}^n . $$ {#eq:hbm-carleson-measure}
:::

Độ đo Lebesgue trên mặt phẳng $\{t = t_0\}$ là một độ đo Carleson với $A = 1$. Với $n = 1$ độ dài trên đường thẳng đứng $\{(0, t) : t > 0\}$ cũng là một độ đo như vậy, vì lều trên $(x - r, x + r)$ chứa một phần có độ dài không quá $r$ của nó. Nhưng $\frac1t \, dy \, dt$ không phải là một độ đo như vậy, vì tích phân của nó trên mỗi lều phân kỳ tại $t = 0$.

::: figure fig:hbm-tent {fig=n13-hbm-tent width=0.95}
Trái: một khoảng $B$ và lều trên nó. Một điểm $(y, t)$ của lều có bóng $(y - t, y + t)$ nằm trong $B$. Phải: chứng minh của @thm:hbm-carleson. Các lều nhỏ đứng trên các khoảng được chọn, và các lều trên những khoảng dài gấp bốn lần phủ tập mà trên đó $|F| > \alpha$.
:::

Với một hàm $F$ trên nửa không gian đặt $NF(x) = \sup_{|y - x| < t} |F(y, t)|$, là cận trên đúng trên hình nón có đỉnh $x$. Tập $\{NF > \alpha\}$ là hợp của các hình cầu $B_t(y)$ với $|F(y, t)| > \alpha$, nên nó mở.

::: theorem thm:hbm-carleson (Định lý nhúng Carleson) {lean="none: new; Mathlib has no Carleson measures"}
Cho $\mu$ là một độ đo Borel trên nửa không gian.

1. Cho $\mu$ là một độ đo Carleson với hằng số $A$. Với mỗi hàm Borel $F$, mọi $\alpha > 0$ và mọi $0 < p < \infty$
$$ \mu\{ |F| > \alpha \} \le 4^n A \, |\{ NF > \alpha \}| , \qquad \int |F|^p \, d\mu \le 4^n A \int_{\mathbb{R}^n} (NF)^p \, dx . $$ {#eq:hbm-carleson-general}
2. Cho $\mu$ là một độ đo Carleson với hằng số $A$, và cho $1 < p < \infty$. Có $C$ chỉ phụ thuộc vào $n$ và $p$ sao cho mở rộng Poisson $u$ của mỗi $f \in L^p(\mathbb{R}^n)$ thỏa mãn
$$ \int |u|^p \, d\mu \le C A \, \lVert f \rVert_p^p . $$ {#eq:hbm-carleson}
3. Nếu $1 < p < \infty$ và $\int |u|^p \, d\mu \le A' \lVert f \rVert_p^p$ với mọi $f \in L^p(\mathbb{R}^n)$, thì $\mu$ là một độ đo Carleson với hằng số $A' c_0^{-p}$, ở đó $c_0 = \int_{|z| < 1} P_1(z) \, dz$.
:::

Ý tưởng là một bổ đề phủ cho các lều. Ta phủ các điểm có $|F(y, t)| > \alpha$ bằng các lều trên những hình cầu mà ta biết tổng độ đo.

::: proof
*Phần 1.* Cho $E = \{|F| > \alpha\}$ và $O = \{NF > \alpha\}$. Ta có thể giả sử rằng $|O| < \infty$. Với $(y, t) \in E$ ta có $B_t(y) \subseteq O$, nên $t$ bị chặn trên tập $E$. Gọi $R_1$ là cận trên đúng của các $t$ này, và chọn $(y_1, t_1) \in E$ với $t_1 \ge \frac23 R_1$. Bỏ khỏi $E$ mọi điểm $(y, t)$ mà $B_t(y)$ gặp $B_{t_1}(y_1)$. Trong phần còn lại chọn $(y_2, t_2)$ theo cùng cách đó, và cứ thế tiếp tục, chừng nào còn điểm.

Các hình cầu $B_k = B_{t_k}(y_k)$ rời nhau và nằm trong $O$. Vậy $\sum_k |B_k| \le |O| < \infty$, và $t_k \to 0$ nếu có vô hạn hình. Do đó mỗi $(y, t) \in E$ bị bỏ ở một bước $k$ nào đó, vì $t_k \ge \frac23 t$ chừng nào $(y, t)$ còn lại. Ở bước này $t \le \frac32 t_k$, và $B_t(y)$ gặp $B_k$. Vậy $|y - y_k| + t < (t + t_k) + t \le 4 t_k$, và $(y, t)$ nằm trong lều trên $B_{4 t_k}(y_k)$. Vì vậy $\mu(E) \le \sum_k A \, 4^n |B_k| \le 4^n A \, |O|$. Bất đẳng thức thứ hai có được khi ta nhân bất đẳng thức thứ nhất với $p \alpha^{p-1} d\alpha$ rồi lấy tích phân, theo @eq:hmx-layer-cake. Nửa không gian là hợp đếm được của các lều, nên $\mu$ là $\sigma$-hữu hạn.

*Phần 2.* Theo @eq:hmx-cone-maximal với $\beta = 1$ ta có $Nu \le 2^{n+1} Mf$. Bây giờ dùng phần 1 và @prop:ldiff-maximal-lp.

*Phần 3.* Cho $B$ là một hình cầu và $f = 1_B$. Với $(y, t) \in \mathcal{T}(B)$ ta có $u(y, t) \ge \int_{B_t(y)} P_t(y - z) \, dz = c_0$. Vậy $c_0^p \, \mu(\mathcal{T}(B)) \le A' \, |B|$.
:::

## Gradient của mở rộng Poisson

Các hàm của BMO cho ta các độ đo Carleson. Cho $b \in \mathrm{BMO}(\mathbb{R}^n)$. Theo @eq:hbm-growth với $\delta = 1$ tích phân $u(x, t) = \int P_t(x - z) \, b(z) \, dz$ hội tụ. Với nhân Poisson
$$ |\nabla P_t(w)| \le C \, (|w| + t)^{-n-1} , \qquad \nabla = (\partial_{w_1}, \dots, \partial_{w_n}, \partial_t) , $$ {#eq:hbm-poisson-gradient}
vì mỗi đạo hàm của $t \, (t^2 + |w|^2)^{-(n+1)/2}$ không quá $(n + 2) (t^2 + |w|^2)^{-(n+1)/2}$. Vậy ta có thể lấy đạo hàm dưới dấu tích phân, và $\nabla u$ không thay đổi nếu ta cộng một hằng số vào $b$.

Với $f \in L^2$ ta cần hàm bình phương với cả $n + 1$ đạo hàm. Trong @eq:hlp-g-l2 ta chỉ có $\partial_t$. Biến đổi của $\partial_{x_i} u(\cdot, t)$ là $2 \pi i \xi_i e^{-2\pi t|\xi|} \hat f(\xi)$. Vậy các đạo hàm theo $x$ gộp lại có cùng chuẩn trong $L^2$ như $\partial_t u(\cdot, t)$, và
$$ \int_0^\infty \! \int_{\mathbb{R}^n} |\nabla u|^2 \, t \, dx \, dt = \int |\hat f(\xi)|^2 \int_0^\infty 8 \pi^2 |\xi|^2 e^{-4 \pi t |\xi|} \, t \, dt \, d\xi = \frac12 \lVert f \rVert_2^2 . $$ {#eq:hbm-full-gradient}

::: theorem thm:hbm-bmo-carleson (BMO và độ đo Carleson) {lean="none: new; Mathlib has neither BMO nor Carleson measures"}
Cho $b \in \mathrm{BMO}(\mathbb{R}^n)$ và cho $u$ là mở rộng Poisson của nó. Khi đó $|\nabla u(x, t)|^2 \, t \, dx \, dt$ là một độ đo Carleson với hằng số $C \lVert b \rVert_{\mathrm{BMO}}^2$, ở đó $C$ chỉ phụ thuộc vào $n$.
:::

::: proof
Cho $B = B_r(x_0)$, và cho $Q$ là hình lập phương có tâm $x_0$ và cạnh $4r$. Viết $b = b_Q + f_1 + f_2$ với $f_1 = (b - b_Q) 1_Q$ và $f_2 = (b - b_Q) 1_{\mathbb{R}^n \setminus Q}$, và gọi $u_1$, $u_2$ là các mở rộng Poisson của $f_1$ và $f_2$. Khi đó $\nabla u = \nabla u_1 + \nabla u_2$.

*Phần gần.* Theo @eq:hbm-full-gradient và @cor:hbm-lp-norms với $p = 2$
$$ \int_{\mathcal{T}(B)} |\nabla u_1|^2 \, t \, dx \, dt \le \frac12 \int_Q |b - b_Q|^2 \, dx \le C |Q| \, \lVert b \rVert_{\mathrm{BMO}}^2 = C' |B| \, \lVert b \rVert_{\mathrm{BMO}}^2 . $$

*Phần xa.* Cho $(x, t) \in \mathcal{T}(B)$ và $z \notin Q$. Khi đó $|x - x_0| \le r$ và $|z - x_0| \ge 2r$, nên $|x - z| \ge \frac12 |z - x_0|$. Theo @eq:hbm-poisson-gradient và @lem:hbm-tail với $\delta = 1$
$$ |\nabla u_2(x, t)| \le C \int_{\mathbb{R}^n \setminus Q} \frac{|b(z) - b_Q|}{|z - x_0|^{n+1}} \, dz \le \frac{C'}{r} \, \lVert b \rVert_{\mathrm{BMO}} . $$
Lều nằm trong $B \times (0, r]$, và $\int_0^r t \, dt = \frac12 r^2$. Vậy tích phân của $|\nabla u_2|^2 t$ trên lều không quá $C |B| \, \lVert b \rVert_{\mathrm{BMO}}^2$. Bây giờ dùng $|\nabla u|^2 \le 2 |\nabla u_1|^2 + 2 |\nabla u_2|^2$.
:::

Chiều đảo cũng đúng. Nếu $f(x) (1 + |x|)^{-n-1}$ khả tích, $u$ là mở rộng Poisson của $f$ và $|\nabla u|^2 \, t \, dx \, dt$ là một độ đo Carleson, thì $f \in \mathrm{BMO}$ [@stein1993, Chapter IV].

Với $n = 1$ và $b = \operatorname{sgn}$ ta có $u(x, t) = \frac2\pi \arctan \frac xt$ và $|\nabla u|^2 = \frac{4}{\pi^2 (x^2 + t^2)}$. Trong tọa độ cực ta tìm được rằng tích phân của $|\nabla u|^2 \, t$ trên lều trên khoảng $(-r, r)$ là $\frac{2r}{\pi}$. Nếu không có thừa số $t$ thì nó bằng vô hạn.

::: check chk:hbm-carleson
1. Với những số thực $a$ nào thì $t^a \, dy \, dt$ là một độ đo Carleson?
2. Chứng minh phần 1 của @thm:hbm-carleson dùng việc $|O|$ hữu hạn ở đâu?
3. Cho $f \in L^2(\mathbb{R}^n)$. Có phải $|\nabla u|^2 \, t \, dx \, dt$ luôn là một độ đo Carleson không?
:::
