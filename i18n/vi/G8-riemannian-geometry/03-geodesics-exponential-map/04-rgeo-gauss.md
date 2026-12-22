---
title: "Ngắn nhất trong một thời gian ngắn"
source: content/G8-riemannian-geometry/03-geodesics-exponential-map/04-rgeo-gauss.md
source_hash: "431f98cf"
translator: agent
reviewed_by: ""
---

Tọa độ chuẩn tắc bảo toàn độ dài của mỗi tia từ $p$. Chúng làm thay đổi độ dài theo các hướng khác, nhưng chúng bảo toàn góc vuông giữa một tia và các hướng vuông góc với nó. Đây là bổ đề Gauss, và nó quyết định những đường cong nào là ngắn nhất.

::: theorem thm:rgeo-gauss-lemma (Bổ đề Gauss)
Cho $v \in \mathcal{E}_p$ và $w \in T_pM$, và đặt $A = d(\exp_p)_v \colon T_pM \to T_{\exp_p v}M$. Khi đó
$$ \langle A v, A w \rangle = \langle v, w \rangle . $$ {#eq:rgeo-gauss}
:::

::: proof
Tập $\mathcal{E}_p$ mở và là hình sao, nên $f(s, t) = \exp_p(t(v + sw))$ xác định với $0 \le t \le 1$ và $|s|$ nhỏ. Với $s$ cố định, đó là một đường trắc địa có vận tốc $v + sw$ tại $t = 0$. Tại $(s, t) = (0, 1)$ ta có $\partial_t f = Av$ và $\partial_s f = Aw$. Đặt $h(t) = \langle \partial_t f, \partial_s f \rangle$ tại $s = 0$. Liên thông này là liên thông mêtric, $D_t \partial_t f = 0$, và $D_t \partial_s f = D_s \partial_t f$ theo @eq:lcc-symmetry. Vậy
$$ h'(t) = \langle \partial_t f, D_s \partial_t f \rangle = \tfrac12 \, \partial_s |\partial_t f|^2 = \tfrac12 \, \partial_s |v + sw|^2 \big|_{s = 0} = \langle v, w \rangle . $$
Ở đây ta đã dùng việc tốc độ của một đường trắc địa không đổi. Vì $f(s, 0) = p$, ta có $h(0) = 0$. Do đó $\langle Av, Aw \rangle = h(1) = \langle v, w \rangle$.
:::

Cho $U = \exp_p(B_\rho(0))$ là một hình cầu chuẩn tắc. Trên $U$, định nghĩa $r(\exp_p v) = |v|$, và trên $U \setminus \{p\}$, gọi $\partial_r$ là trường vận tốc của các đường trắc địa có tốc độ đơn vị từ $p$. Tại $\exp_p v$, nó là $A(v/|v|)$. Với một vectơ tiếp xúc $u = Aw$ tại điểm này, $dr(u) = \langle v, w \rangle / |v| = \langle \partial_r, u \rangle$. Vậy
$$ \operatorname{grad} r = \partial_r , \qquad |\partial_r| = 1 . $$ {#eq:rgeo-grad-r}
Các đường trắc địa từ $p$ cắt các mặt cầu trắc địa $r = \text{const}$ theo góc vuông, như trong @fig:rgeo-gauss.

::: figure fig:rgeo-gauss {fig=g8-rgeo-gauss width=1.0}
Các đường tròn trắc địa và các đường trắc địa xuyên tâm. (a) Quanh một điểm của ellipsoid với các bán trục $2$, $1.5$ và $1$, với các bán kính $0.3, 0.6, \dots, 1.5$. (b) Quanh $p = (0, 1)$ trong nửa mặt phẳng, với các bán kính $0.4, 0.8, 1.2$. Đó là các đường tròn Euclid có tâm khác. Trong cả hai hình, hai họ đường gặp nhau theo góc vuông.
:::

::: theorem thm:rgeo-locally-shortest (Các đường trắc địa xuyên tâm là ngắn nhất)
Cho $U = \exp_p(B_\rho(0))$ là một hình cầu chuẩn tắc và $q = \exp_p v$ với $|v| < \rho$.

1. Mỗi đường cong trơn từng khúc từ $p$ đến $q$ trong $M$ có độ dài ít nhất là $|v|$. Đẳng thức chỉ xảy ra với các đường cong $\exp_p(\tau v)$, trong đó $\tau$ đi từ $0$ đến $1$ và không bao giờ giảm. Vậy $d(p, q) = |v|$.
2. Tập $U$ là tập mọi $q' \in M$ với $d(p, q') < \rho$.
:::

::: proof
Với $v = 0$, phần 1 là rõ ràng. Cho $v \ne 0$ và $R = |v|$, và cho $c \colon [0, 1] \to M$ là một đường cong từ $p$ đến $q$. Gọi $b$ là thời điểm đầu tiên mà $c$ ở ngoài $\exp_p(B_R(0))$. Khi đó $c(b)$ nằm trong tập compact $\exp_p(\overline{B_R(0)}) \subset U$ và không nằm trong $\exp_p(B_R(0))$, nên $r(c(b)) = R$. Gọi $a < b$ là thời điểm cuối cùng trước $b$ với $c(a) = p$. Trên $(a, b)$, đường cong nằm trong $U \setminus \{p\}$, và
$$ L(c) \ge \int_a^b |c'| \, dt \ge \int_a^b \langle c', \partial_r \rangle \, dt = \int_a^b (r \circ c)' \, dt = R . $$ {#eq:rgeo-shortest}

Giả sử $L(c) = R$. Khi đó $c$ là hằng trên $[0, a]$ và trên $[b, 1]$, nên $c(b) = q$. Ngoài ra $|c'| = \langle c', \partial_r \rangle$ trên $(a, b)$, nên $c' = \lambda \partial_r$ với $\lambda = |c'| \ge 0$. Viết $c = \exp_p(\tilde{c})$. Khi đó $\tilde{c}' = \lambda \tilde{c}/|\tilde{c}|$, nên hướng $\tilde{c}/|\tilde{c}|$ không đổi. Tại thời điểm $b$, hướng đó là $v/|v|$. Vậy $\tilde{c} = \tau v$ với $\tau = |\tilde{c}|/R$, và $\tau' = \lambda/R \ge 0$.

Với phần 2, các điểm của $U$ có khoảng cách nhỏ hơn $\rho$ theo phần 1. Cho $q' \notin U$. Một đường cong từ $p$ đến $q'$ rời khỏi $\exp_p(B_R(0))$ với mỗi $R < \rho$. Đoạn đầu của chứng minh cho $L(c) \ge R$ với mọi $R$ này, và do đó $d(p, q') \ge \rho$.
:::

Từ nay trở đi, $B_\rho(p)$ là hình cầu của khoảng cách $d$. Phần 2 nói rằng nó là hình cầu chuẩn tắc, khi hình cầu chuẩn tắc này tồn tại.

::: corollary cor:rgeo-shortest-is-geodesic (Đường trắc địa và đường cong ngắn nhất)
1. Cho $\gamma \colon I \to M$ là một đường trắc địa và $t_0 \in I$. Với $t_1 < t_2$ đủ gần $t_0$, đường $\gamma$ là một đường cong ngắn nhất từ $\gamma(t_1)$ đến $\gamma(t_2)$.
2. Một đường cong trơn từng khúc có tốc độ không đổi và là một đường cong ngắn nhất giữa hai đầu mút của nó thì là một đường trắc địa. Nói riêng, nó trơn.
:::

::: proof
Lấy $W$ và $\varepsilon$ từ @lem:rgeo-uniformly-normal cho điểm $\gamma(t_0)$. Với phần 1, cho $t_1 < t_2$ gần $t_0$ đến mức $q = \gamma(t_1) \in W$ và $(t_2 - t_1)|\gamma'| < \varepsilon$. Khi đó $\gamma(t_2) = \exp_q((t_2 - t_1)\gamma'(t_1))$ nằm trong hình cầu chuẩn tắc bán kính $\varepsilon$ quanh $q$, và @thm:rgeo-locally-shortest áp dụng được.

Với phần 2, gọi $c$ là đường cong đó và lấy $W$ cho điểm $c(t_0)$. Với $t_1 \le t_0 \le t_2$ gần $t_0$, cả $c(t_1)$ và $c(t_2)$ đều nằm trong $W$. Phần của $c$ giữa chúng là ngắn nhất, vì nếu không, khi thay phần này bằng một phần ngắn hơn, ta được một đường cong ngắn hơn giữa hai đầu mút ban đầu. Điểm $c(t_2)$ nằm trong một hình cầu chuẩn tắc quanh $c(t_1)$, nên theo định lý, phần này là $\exp(\tau v)$ với $\tau$ không giảm. Tốc độ không đổi, nên $\tau$ là hàm bậc nhất, và $c$ là một đường trắc địa gần $t_0$. Nếu $t_0$ là một đầu mút của khoảng, lấy $t_1 = t_0$ hoặc $t_2 = t_0$.
:::

Hệ quả này không nói rằng một đường cong ngắn nhất tồn tại. Trong $\mathbb{R}^2 \setminus \{0\}$, không có đường cong ngắn nhất nào đi từ $(-1, 0)$ đến $(1, 0)$. Chương 6 cho một điều kiện để đường này tồn tại.

## Bán kính đơn ánh

::: definition def:rgeo-injectivity-radius (Bán kính đơn ánh)
**Bán kính đơn ánh** $\operatorname{inj}(p) \in (0, \infty]$ tại $p$ là supremum của mọi $\rho > 0$ mà $\exp_p$ xác định trên $B_\rho(0)$ và là một vi phôi từ hình cầu này lên ảnh của nó. Bán kính đơn ánh của $M$ là $\operatorname{inj}(M) = \inf_{p} \operatorname{inj}(p)$.
:::

Nếu $d(p, q) < \operatorname{inj}(p)$, thì có đúng một đường trắc địa ngắn nhất từ $p$ đến $q$, sai khác tham số của nó.

::: proposition prop:rgeo-injectivity-compact (Đa tạp compact)
Nếu $M$ compact, thì $\operatorname{inj}(M) > 0$.
:::

::: proof
Với mỗi $p \in M$, lấy $W_p$ và $\varepsilon_p$ từ @lem:rgeo-uniformly-normal. Khi đó $\operatorname{inj}(q) \ge \varepsilon_p$ với mọi $q \in W_p$. Hữu hạn tập trong các tập $W_p$ phủ $M$, và $\operatorname{inj}(M)$ ít nhất bằng số nhỏ nhất trong các $\varepsilon_p$ của chúng.
:::

::: example ex:rgeo-injectivity (Bốn bán kính đơn ánh)
*Mặt cầu đơn vị* có $\operatorname{inj} = \pi$. Cho điểm $q = \exp_p v \ne \pm p$ với $|v| < \pi$. Theo @eq:rgeo-exp-sphere, từ điểm này ta tìm lại được $|v| = \arccos \langle p, q \rangle$ và hướng $v/|v|$, tức là vectơ đơn vị cùng hướng với $q - \langle p, q \rangle p$. Vậy $\exp_p$ đơn ánh với $|v| < \pi$. Đạo hàm của nó có thừa số $1$ dọc theo tia và thừa số $\sin|v|/|v| > 0$ theo hướng vuông góc với tia. Mọi $v$ với $|v| = \pi$ được biến thành $-p$.

*Không gian xạ ảnh* $\mathbb{RP}^n$ có $\operatorname{inj} = \frac{\pi}{2}$. Giả sử $|v|, |w| < \frac{\pi}{2}$ cho cùng một điểm. Khi đó $\exp_p v = \pm \exp_p w$ trên $S^n$. Các tích với $p$ là $\cos|v| > 0$ và $\pm\cos|w|$, nên dấu là $+$ và $v = w$. Nhưng $v$ và $-v$ với $|v| = \frac{\pi}{2}$ cho hai điểm đối tâm của $S^n$, và chúng là một điểm của $\mathbb{RP}^n$.

*Xuyến vuông* $\mathbb{R}^2/\mathbb{Z}^2$ có $\operatorname{inj} = \frac12$. Với $|v|, |w| < \frac12$, hiệu của chúng có $|v - w| < 1$, nên nó chỉ thuộc $\mathbb{Z}^2$ khi $v = w$. Các vectơ $(\pm\frac12, 0)$ cho cùng một điểm.

*Không gian xạ ảnh phức* $\mathbb{CP}^n$ có $\operatorname{inj} = \frac{\pi}{2}$. Ta chứng minh điều này trong @ex:rgeo-cpn.
:::

::: pitfall pit:rgeo-injectivity-zero (Infimum có thể bằng không)
Mỗi $\operatorname{inj}(p)$ đều dương, nhưng $\operatorname{inj}(M)$ có thể bằng $0$ nếu $M$ không compact. Trong đĩa đơn vị mở của $\mathbb{R}^2$, ánh xạ $\exp_p$ chỉ xác định trên $B_\rho(0)$ khi $\rho \le 1 - |p|$. Vậy $\operatorname{inj}(p) = 1 - |p|$. Điều này cũng có thể xảy ra khi mọi đường trắc địa xác định với mọi thời gian, như với mêtric $dr^2 + e^{-2r} d\theta^2$ trên $\mathbb{R} \times S^1$ (@exr:rgeo-cylinder).
:::

::: check chk:rgeo-gauss
1. Trong $\mathbb{R}^n$, bổ đề Gauss là tầm thường. Vì sao?
2. Với $p \in S^2$ và $|v| = 1$, $w \perp v$, tính $|Aw|^2$ trong bổ đề Gauss. Ánh xạ $A$ có phải là một phép đẳng cự không?
3. Tìm bán kính đơn ánh của $\mathbb{R}^2/(\mathbb{Z} \oplus 3\mathbb{Z})$.
:::
