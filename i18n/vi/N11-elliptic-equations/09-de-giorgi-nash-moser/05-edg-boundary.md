---
title: "Tới biên"
source: content/N11-elliptic-equations/09-de-giorgi-nash-moser/05-edg-boundary.md
source_hash: "5068cb1c"
translator: agent
reviewed_by: ""
---

## Một phần bù không mỏng

Gần một điểm biên, một nghiệm có thể không nhận giá trị biên của nó. Cái gai của @ex:pgn-spine là một ví dụ cho toán tử Laplace. Chứng minh của @sec:edg-oscillation cho thấy ta cần gì. Ở đó một nửa hình cầu phải không có giá trị lớn. Nếu $u = 0$ trên $\partial U$ và ta thác triển $u$ bằng $0$, thì phần bù của $U$ không có giá trị lớn. Vậy chỉ cần phần bù có kích thước không quá nhỏ.

Ta nói rằng tập mở bị chặn $U$ *có phần bù dày* nếu có $\theta > 0$ và $r_0 \in (0, 1]$ với
$$ |B_r(x) \setminus U| \ge \theta \, r^n \qquad \text{với mọi } x \in \partial U \text{ và } 0 < r \le r_0 . $$ {#eq:edg-density}
Mọi miền Lipschitz đều có tính chất này, và mọi miền lồi cũng vậy (@fig:edg-density).

::: figure fig:edg-density {fig=n11-edg-density width=0.9}
Ba điểm biên $x$ của một miền $U$, được tô màu. (a) Tại một góc, phần bù chiếm một phần cố định của mỗi hình cầu nhỏ. (b) Tại đỉnh của một điểm lùi hướng ra ngoài $U$, phần bù chiếm gần như cả hình cầu. (c) Nếu điểm lùi hướng vào trong $U$, thì tỉ lệ của phần bù trong hình cầu tiến tới $0$, và @eq:edg-density không đúng.
:::

::: lemma lem:edg-boundary-levels (Các bất đẳng thức mức qua biên)
Cho $U$ bị chặn, $f \in L^{q/2}(U)$ và $F \in L^q(U; \mathbb{R}^n)$, cả hai được thác triển bằng $0$. Cho $u, g \in H^1(U)$, cho $g$ liên tục trên $\bar U$, $u - g \in H_0^1(U)$ và $-\operatorname{div}(A \nabla u) \le f - \operatorname{div} F$ trong $U$. Cho $B_r$ là một hình cầu và $k_0 \ge g$ trên $\bar U \cap B_r$. Khi đó hàm
$$ w = (u - k_0)_+ \ \text{ trong } B_r \cap U , \qquad w = 0 \ \text{ trong } B_r \setminus U , $$
thuộc $H^1(B_r)$ và thỏa mãn các bất đẳng thức mức @eq:edg-levels trong $B_r$ với số $N_r$.
:::

::: proof
Cho $\eta \in C_c^\infty(B_r)$. Trước hết ta chứng tỏ rằng $\eta (u - k_0)_+ \in H_0^1(U)$. Lấy $\varphi_j \in C_c^\infty(U)$ với $\varphi_j \to u - g$ trong $H^1(U)$, và đặt $w_j = (\varphi_j + g - k_0)_+$. Trong $B_r$ ta có $w_j = 0$ ở mọi chỗ mà $\varphi_j = 0$, vì ở đó $g \le k_0$. Vậy $\eta w_j$ bằng $0$ ngoài một tập con compact của $U$, và nó thuộc $H_0^1(U)$ theo phần 2 của @prop:esb-local-approximation. Dãy này bị chặn trong $H^1(U)$ và tiến tới $\eta (u - k_0)_+$ trong $L^2(U)$. Một dãy bị chặn trong không gian con đóng $H_0^1(U)$ có một dãy con với giới hạn yếu trong $H_0^1(U)$ (@thm:wtop-reflexive-ball), và giới hạn này là $\eta (u - k_0)_+$.

Thác triển bằng $0$ của một hàm trong $H_0^1(U)$ thuộc $H^1(\mathbb{R}^n)$. Vậy $\eta w \in H^1(\mathbb{R}^n)$ với mỗi $\eta$, và $\nabla w$ bằng $\nabla u$ trên $\{ u > k_0 \} \cap U$ và bằng $0$ ở những chỗ khác. Hàm này thuộc $L^2(B_r)$, nên $w \in H^1(B_r)$. Với $k \ge 0$, cùng lập luận đó với $k_0 + k$ cho thấy $v = \eta^2 (w - k)_+$ thuộc $H_0^1(U)$. Vậy $v$ được phép dùng trong @eq:edg-subsolution, và chứng minh của @lem:edg-caccioppoli đúng nguyên từng chữ.
:::

::: theorem thm:edg-boundary (Tính liên tục Hölder trên bao đóng)
Cho $U$ có phần bù dày, và cho $0 < \sigma \le 1$. Cho $g \in H^1(U)$ liên tục trên $\bar U$ với $|g(x) - g(y)| \le L |x - y|^\sigma$. Cho $q > n$, $f \in L^{q/2}(U)$, $F \in L^q(U; \mathbb{R}^n)$, và gọi $u \in H^1(U)$ là nghiệm yếu của $-\operatorname{div}(A \nabla u) = f - \operatorname{div} F$ trong $U$ với $u - g \in H_0^1(U)$. Khi đó $u$ liên tục trên $\bar U$, $u = g$ trên $\partial U$, và
$$ |u(x) - u(y)| \le C S \, |x - y|^\gamma \quad \text{trên } \bar U , \qquad S = \lVert u \rVert + \max_{\bar U} |g| + L + \lVert f \rVert_{L^{q/2}(U)} + \lVert F \rVert_{L^q(U)} . $$ {#eq:edg-boundary}
Các số $\gamma \in (0, 1)$ và $C$ chỉ phụ thuộc vào $n$, $q$, $a_0$, $a_1$, $\sigma$, $\theta$ và $r_0$.
:::

::: proof
*Cận.* Với một hình cầu bán kính $1$ và $k_0 = \max |g|$, @lem:edg-boundary-levels và @thm:edg-bounded cho $w \le C (\lVert u \rVert + N_1)$ trong hình cầu bán kính $\frac12$. Điều tương tự đúng với $-u$. Vậy $|u| \le CS$ trong $U$.

*Tại biên.* Cho $x_0 \in \partial U$, cho mọi hình cầu đều có tâm $x_0$, và cho $r \le r_0$. Đặt $M(r) = \sup_{B_r \cap U} u$ và $k_0 = \sup_{\bar U \cap B_r} g$, nên $g(x_0) \le k_0 \le g(x_0) + L r^\sigma$. Trước hết giả sử $h = M(r) - k_0 > 0$. Hàm $\frac wh$, với $w$ của @lem:edg-boundary-levels, không vượt quá $1$, bằng $0$ trên $B_{r/2} \setminus U$, và thỏa mãn các bất đẳng thức mức với số $\frac{N_r}{h}$. Do @eq:edg-density, ta áp dụng được @lem:edg-oscillation. Bổ đề cho một $\eta$ với $M(\frac r4) - k_0 \le (1 - \eta) h$ nếu $N_r \le \eta h$. Nếu $N_r > \eta h$, thì $M(\frac r4) - k_0 \le h < \frac1\eta N_r$. Trong mọi trường hợp, kể cả khi $h \le 0$,
$$ M(\tfrac r4) \le k_0 + (1 - \eta) \big( M(r) - k_0 \big)_+ + \tfrac1\eta N_r . $$
Đặt $\omega(r) = (M(r) - g(x_0))_+$. Ta trừ đi $g(x_0)$ và dùng cả hai cận cho $k_0$:
$$ \omega(\tfrac r4) \le (1 - \eta) \, \omega(r) + L r^\sigma + \tfrac1\eta N_r , \qquad N_r \le S r^\delta . $$
@lem:edg-decay với $\min(\sigma, \delta)$ cho $\omega(r) \le C S r^\gamma$. Điều tương tự đúng với $-u$ và $-g$, và ta được
$$ |u(x) - g(x_0)| \le C S \, |x - x_0|^\gamma \qquad \text{với hầu hết } x \in U \text{ mà } |x - x_0| < r_0 . $$ {#eq:edg-boundary-decay}

*Kết hợp cả hai.* Ta có thể lấy cùng một $\gamma$ ở đây và trong @thm:edg-holder, với $\gamma \le \delta$. Cho $x, y \in U$, đặt $t = |x - y|$, gọi $d$ là khoảng cách từ $x$ tới $\partial U$, và giả sử khoảng cách từ $y$ tới $\partial U$ không vượt quá $d$. Do cận của $|u|$, ta có thể giả sử $t \le \frac{r_0}{8}$.

Nếu $t \ge \frac d2$, chọn các điểm biên $x_0$ và $y_0$ gần $x$ và $y$ nhất. Chúng cách nhau không quá $5t$. Theo @eq:edg-boundary-decay
$$ |u(x) - u(y)| \le |u(x) - g(x_0)| + |g(x_0) - g(y_0)| + |g(y_0) - u(y)| \le C S \, t^\gamma . $$
Nếu $t < \frac d2$, dùng @eq:edg-holder trong $B_d(x) \subset U$. Với $d < \frac{r_0}{2}$, lấy $m = g(x_0)$. Theo @eq:edg-boundary-decay, $m_2(u - m, B_d(x)) \le C S d^\gamma$, và $N_d \le S d^\delta$. Vậy $|u(x) - u(y)| \le C (\frac td)^\gamma \, S d^\gamma = C S t^\gamma$. Với $d \ge \frac{r_0}{2}$, lấy $m = 0$ và một hình cầu bán kính $\min(d, 1)$. Vậy $u$ liên tục đều trong $U$. Nó thác triển lên $\bar U$, và theo @eq:edg-boundary-decay, thác triển đó bằng $g$ trên $\partial U$.
:::

Điều kiện @eq:edg-density là đủ, nhưng không cần. Trong mặt phẳng, lấy đĩa bỏ đi đoạn thẳng từ $0$ tới $e_1$. Gần các điểm trong của đoạn thẳng, phần bù có độ đo $0$. Nhưng @exr:pgn-exterior-cone cho thấy mọi điểm của đoạn thẳng đều chính quy đối với toán tử Laplace. @sec:edg-green trở lại câu hỏi này.

## Các hàm riêng

N9 để ngỏ một câu hỏi: các hàm riêng của $-\Delta$ có liên tục tới biên không? Với $U$ trơn, Chương 4 đã cho câu trả lời. Bây giờ ta không cần độ trơn nào.

::: proposition prop:edg-eigenfunctions (Các hàm riêng bị chặn)
Cho $U$ bị chặn, cho $V \colon U \to \mathbb{R}$ đo được với $|V| \le \Lambda$, và cho $u \in H_0^1(U)$ là một nghiệm yếu của $-\operatorname{div}(A \nabla u) = V u$. Khi đó
$$ \sup_U |u| \le C \Lambda^{n/4} \, \lVert u \rVert , $$ {#eq:edg-eigenfunctions}
trong đó $C$ chỉ phụ thuộc vào $n$ và $a_0$. Nếu $U$ có phần bù dày, thì $u$ liên tục Hölder trên $\bar U$ và $u = 0$ trên $\partial U$.
:::

::: proof
Với $k > 0$, đặt $w_k = (u - k)_+$ và $S_k = \{ u > k \}$. Hàm thử $w_k$ cho
$$ a_0 \lVert \nabla w_k \rVert^2 \le \Lambda \int_{S_k} (w_k + k) \, w_k \, dx \le \Lambda \big( \lVert w_k \rVert^2 + k |S_k|^{1/2} \lVert w_k \rVert \big) . $$
Theo @lem:edg-volume với $s = 2$, ta có $\lVert w_k \rVert^2 \le C_1 \Lambda |S_k|^{2/n} \big( \lVert w_k \rVert^2 + k |S_k|^{1/2} \lVert w_k \rVert \big)$. Nếu $C_1 \Lambda |S_k|^{2/n} \le \frac12$, thì số hạng thứ nhất ở vế phải được chuyển sang vế trái, và
$$ \lVert w_k \rVert \le 2 C_1 \Lambda \, k \, |S_k|^{\frac12 + \frac2n} . $$ {#eq:edg-level-measure}
Đặt $k_j = k (2 - 2^{-j})$ và $y_j = |S_{k_j}|$. Trên $S_{k_{j+1}}$ ta có $w_{k_j} > 2^{-j-1} k$. Vậy @eq:edg-level-measure cho $y_{j+1} \le C \Lambda^2 \, 4^j \, y_j^{1 + 4/n}$. Theo @lem:edg-fast-convergence, $y_j \to 0$, nếu $y_0 \le c \Lambda^{-n/2}$ với một số $c$ nhỏ chỉ phụ thuộc vào $n$ và $a_0$. Điều này cũng cho $C_1 \Lambda |S_{k_j}|^{2/n} \le \frac12$ với mọi $j$. Bây giờ $y_0 = |S_k| \le k^{-2} \lVert u \rVert^2$, nên $k = c^{-1/2} \Lambda^{n/4} \lVert u \rVert$ là đủ lớn, và $u \le 2k$. Điều tương tự đúng với $-u$. Với khẳng định cuối cùng, dùng @thm:edg-boundary với $f = Vu$ và $g = 0$.
:::

::: example ex:edg-corner (Một hàm riêng tại một góc hướng vào trong)
Cho $U$ là đĩa đơn vị bỏ đi một góc phần tư đóng. Gần tâm, hàm riêng thứ nhất có dáng điệu như $r^{2/3} \sin \frac{2\theta}{3}$, hàm góc của @prop:edq-corner. Nó liên tục Hölder trên $\bar U$ với số mũ $\frac23$, và nó không phải là hàm Lipschitz. Vì thế ta không thể đòi hỏi nhiều hơn trong @prop:edg-eigenfunctions, ngay cả khi $A = I$.
:::

::: check chk:edg-boundary
1. Hãy tìm một $\theta$ trong @eq:edg-density cho một hình vuông và cho một đĩa trong mặt phẳng.
2. Cho $U$ là một hình cầu trong $\mathbb{R}^3$ bỏ đi tâm của nó. @eq:edg-density không đúng ở đâu? Điều gì xảy ra ở đó?
3. Chứng minh của @lem:edg-boundary-levels dùng $k_0 \ge g$ ở đâu?
4. Hai vế của @eq:edg-eigenfunctions thay đổi thế nào nếu ta chuyển từ $u(x)$ sang $u(2x)$?
:::
