---
title: "Lời giải"
source: content/G8-riemannian-geometry/06-hopf-rinow-theorem/solutions.md
source_hash: "09d2dfa3"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hori-opening
1. Đó là các cặp $p, q$ mà đoạn thẳng giữa chúng chứa $0$, tức là $q = -sp$ với $s > 0$. Với mọi cặp khác, đoạn thẳng nằm trong $M$.
2. Không có đường cong ngắn nhất, và $d(p, q) = 2|p|$, theo cùng lập luận đó.
3. Không. Nếu đoạn thẳng từ $p$ đến $q$ gặp đĩa mở $|x| < 1$, thì khoảng cách là độ dài của một đường cong trong $\{|x| \ge 1\}$ có chứa một cung của đường tròn. Không đường cong nào trong $M$ có độ dài này. Nếu đoạn thẳng chỉ tiếp xúc với đường tròn, thì chính đoạn thẳng thiếu một điểm, và cũng không có đường cong ngắn nhất.
:::

::: answer chk:hori-complete
1. Với mêtric của mặt phẳng, nó không đầy đủ, vì các tia từ $0$ dừng lại tại thời điểm $1$. Với mêtric của $\mathbb{H}^2$, nó đầy đủ, vì $\mathbb{H}^2$ đầy đủ.
2. Chỉ với $a = 1$, và khi đó ta được mặt phẳng bỏ đi gốc tọa độ. Với $a \ne 1$, góc của phép vận chuyển quanh các đường tròn là $2\pi a$. Với $a \notin \mathbb{Z}$, phép vận chuyển này không phải là ánh xạ đồng nhất, nhưng trong một tập con mở của mặt phẳng thì nó là ánh xạ đồng nhất. Với $a = 2, 3, \dots$, ánh xạ $(r, \theta) \mapsto (r, a\theta)$ trong tọa độ cực là một phép đẳng cự địa phương vào mặt phẳng. Theo @thm:rgeo-isometry-rigidity, mỗi phép đẳng cự địa phương khác chỉ khác nó một phép dời hình. Ánh xạ này không đơn ánh.
3. Không, nếu $\dim M \ge 1$. Nếu phần còn lại đầy đủ, nó sẽ đẳng cự với một tập con mở thực sự của thành phần của $M$ đã chứa điểm đó. Điều này mâu thuẫn với @prop:hori-extension.
:::

::: answer chk:hori-theorem
1. Trong định nghĩa của $A$, vốn là một phần của $[\delta, r]$, và trong bước từ $s$ đến $s + \delta' < r$.
2. Mọi $t$ với $0 \le t < 1$: khoảng cách từ $(-1 + t, 0)$ đến $q$ là $2 - t$. Tại $t = 1$, đường trắc địa dừng lại.
3. Không. Định lý nói về các đa tạp liên thông. Với các điểm trong các thành phần khác nhau, không có đường cong nào và không có khoảng cách nào.
:::

::: answer chk:hori-consequences
1. Có: các ánh xạ $x \mapsto \lambda A x$ với $\lambda > 0$ và $A \in O(n)$ là các phép đẳng cự, và chúng tác động bắc cầu. Vậy nó đầy đủ theo @prop:hori-homogeneous. (Nó đẳng cự với $\mathbb{R} \times S^{n-1}$ qua $x \mapsto (\log|x|, x/|x|)$.)
2. Tất cả, vì mỗi mêtric trên một đa tạp compact đều đầy đủ.
3. Ta có $\rho(x, y) = y$, và chẳng hạn $f = 2/y$.
:::

::: answer chk:hori-length-spaces
1. Có. Một đoạn thẳng từ $x$ đến $y$ có độ dài $|x_1 - y_1| + |x_2 - y_2|$. Các đường cong ngắn nhất không duy nhất: một đường đi dọc theo hai cạnh của một hình chữ nhật có cùng độ dài với đường chéo của nó.
2. Không. Một đường cong liên tục trong $\mathbb{Q}$ là hằng, nên không có đường cong nào giữa hai điểm khác nhau.
3. Trong chứng minh rằng hình cầu bán kính $R$ compact. Một tập con đóng của một không gian đầy đủ là đầy đủ, và chỉ một không gian đầy đủ có các phủ hữu hạn mới compact.
:::

::: answer chk:hori-coverings
1. Ở chỗ đó, ta chỉ biết rằng các đường trắc địa của $N$ từ một điểm $F(x)$ xác định với mọi thời gian.
2. Có. Chẳng hạn, cho $M$ là hợp rời của hai đường tròn có độ dài $1$ và $2$, và $N$ là đường tròn có độ dài $1$. Trên mỗi thành phần, $F$ là một ánh xạ phủ, với một lá trên thành phần thứ nhất và hai lá trên thành phần thứ hai.
3. Không: phép nhúng đĩa mở vào mặt phẳng là một phép đẳng cự địa phương.
:::

::: answer chk:hori-closed
1. Có. Nó là một mặt đóng trong $\mathbb{R}^3$, nên nó đầy đủ, và nó không compact. Theo @prop:hori-ray, có một tia từ mỗi điểm.
2. Các vòng kín không ở lại trong một tập compact, nên định lý Ascoli không cho giới hạn nào. Cũng không có $\delta > 0$ nào dùng được cho mọi điểm.
3. Không nói gì. Lớp này tầm thường, và các vòng kín ngắn nhất trong đó là hằng.
:::

::: answer chk:hori-myers-steenrod
1. Ánh xạ $\varphi$ là một phép đẳng cự của đa tạp Riemann $\mathbb{R}^n$. Vậy $\varphi(x) = Ax + b$ với $A \in O(n)$.
2. Giả sử $y \notin \varphi(M)$. Tập $\varphi(M)$ compact, nên $y$ có một khoảng cách $\eta > 0$ đến nó. Đặt $y_0 = y$ và $y_{k+1} = \varphi(y_k)$. Với $k > j$, ta có $d(y_j, y_k) = d(y_0, y_{k-j}) \ge \eta$. Vậy $(y_k)$ không có dãy con nào có giới hạn, và điều này mâu thuẫn với việc $M$ compact.
3. Các ánh xạ $\iota \circ \varphi_k$ không nhất thiết bị chặn. Các phép tịnh tiến theo $k e_1$ không có dãy con nào có giới hạn.
:::

::: answer chk:hori-computing
1. Nó dời các điểm dọc theo đường trắc địa đóng. Vòng kín, xem như một tập, không thay đổi.
2. Các điểm ở lại trong chỏm cầu đóng phía trên vĩ tuyến này, vì chỏm cầu chứa đường trắc địa ngắn nhất giữa hai điểm gần nhau của nó. Theo @prop:hori-shorten, các giới hạn là các đường trắc địa đóng hoặc là hằng. Chỏm cầu không chứa đường tròn lớn nào, nên các giới hạn là hằng, và các độ dài tiến đến $0$.
3. Cận dưới là $\sqrt5 = 2.236$, vì $g \ge dx^2 + dy^2$. Vòng kín đi một lần dọc theo $y = 0$ và hai lần dọc theo $x = 0$ nằm trong lớp này và có độ dài $3$, vì $h = 0$ trên các đường này.
:::

## Bài tập

::: solution exr:hori-ball
Không gian $B$ không đầy đủ. (b) Tập $B$ đóng trong $B$ và bị chặn, nhưng nó không compact. (c) Các điểm $(1 - \frac1k) e_1$ tạo thành một dãy Cauchy không có giới hạn trong $B$. (d) Đường trắc địa $t \mapsto te_1$ dừng lại tại thời điểm $1$.
:::

::: solution exr:hori-closed-subset
Đồ thị $N$ là một đa tạp liên thông có số chiều $1$, với tham số $x > 0$. Với một đa tạp liên thông không compact có số chiều $1$, các đường trắc địa có tốc độ đơn vị là các đường cong có độ dài cung làm tham số. Vậy $N$ đầy đủ khi và chỉ khi độ dài của nó vô hạn theo cả hai hướng. Khi $x \to \infty$, độ dài ít nhất là hiệu của các giá trị của $x$. Khi $x \to 0$, hàm $\sin(1/x)$ luân phiên nhận các giá trị $1$ và $-1$ vô số lần, và giữa hai điểm như vậy, độ dài ít nhất là $2$. Vậy $N$ đầy đủ, và đẳng cự với $\mathbb{R}$. Các điểm $(\frac{1}{k\pi}, 0)$ của $N$ hội tụ đến $(0, 0) \notin N$, nên $N$ không đóng.
:::

::: solution exr:hori-lattice
Như trong @ex:hori-torus-classes, vòng kín ngắn nhất trong lớp của $w \in \Lambda$ có độ dài $|w|$. Các độ dài là $1$, $\frac{\sqrt5}{2} = 1.118$ và, với tổng $(\frac32, 1)$, $\frac{\sqrt{13}}{2} = 1.803$. Các vectơ của $\Lambda$ là $(m + \frac{k}{2}, k)$ với $m, k \in \mathbb{Z}$. Với $k = 0$ và $m \ne 0$, độ dài ít nhất là $1$. Với $k \ne 0$, độ dài lớn hơn $1$, vì $|k| \ge 1$ và $m + \frac{k}{2} \ne 0$ khi $|k| = 1$. Vậy độ dài nhỏ nhất là $1$.
:::

::: solution exr:hori-two-planes
Gọi $h$ là mêtric của $\mathbb{H}^2$ trên mô hình đĩa, vốn vi phôi với $\mathbb{R}^2$. Với $r > 0$, mêtric $r^2 h$ có cùng các đường trắc địa với $h$, sai khác một phép đổi tham số với hệ số hằng, nên nó đầy đủ. Độ cong của nó là $-\frac{1}{r^2}$. Một phép đẳng cự bảo toàn $K$. Vậy không có hai mêtric nào trong số này đẳng cự với nhau, và không mêtric nào đẳng cự với mêtric phẳng.
:::

::: solution exr:hori-bounded-distance
Nếu $M$ compact, thì hàm liên tục $d$ trên $M \times M$ bị chặn. Nếu $d$ bị chặn và $M$ đầy đủ, thì $M$ là một tập con đóng và bị chặn của $M$. Theo phần (b) của @thm:hori-hopf-rinow, nó compact.
:::

::: solution exr:hori-divergent
Cho $M$ đầy đủ. Giả sử $c \colon [0, \infty) \to M$ có độ dài hữu hạn $\ell$. Khi đó $d(c(0), c(t)) \le \ell$ với mọi $t$. Vậy $c$ nằm mãi trong $\bar{B}_\ell(c(0))$, vốn compact, nên nó không có tính chất rời khỏi mọi tập compact.

Cho $M$ không đầy đủ. Có một đường trắc địa $\gamma$ có tốc độ đơn vị mà khoảng lớn nhất của nó có một đầu mút phải $b < \infty$, và ta có thể giả sử $0$ nằm trong khoảng này. Ta khẳng định rằng $\gamma$ trên $[0, b)$ rời khỏi mọi tập compact. Nếu không, có một tập compact $K$ và các thời điểm $t_k \to b$ với $\gamma(t_k) \in K$. Sau khi chuyển sang một dãy con, $\gamma(t_k) \to x \in K$. Như trong bước từ (c) đến (d) của chứng minh của @thm:hori-hopf-rinow, @lem:rgeo-uniformly-normal tại $x$ cho thấy rằng $\gamma$ xác định sau $b$, mâu thuẫn. Vậy $c(t) = \gamma(\frac{bt}{1 + t})$, $t \ge 0$, là một đường cong trơn rời khỏi mọi tập compact, và nó có độ dài $b$.
:::

::: solution exr:hori-product
Theo @exr:rgeo-product, các đường trắc địa của $M \times N$ là các cặp $(\gamma, \sigma)$ gồm các đường trắc địa của $M$ và $N$. Nếu cả hai nhân tử đều đầy đủ, thì mỗi cặp xác định với mọi thời gian. Cho tích đầy đủ, cho $\gamma$ là một đường trắc địa của $M$, và cho $\sigma$ là hằng. Đường trắc địa $(\gamma, \sigma)$ mở rộng được ra $\mathbb{R}$, và thành phần thứ nhất của nó mở rộng $\gamma$. Vậy $M$ đầy đủ, và $N$ cũng vậy theo cùng cách đó.
:::

::: solution exr:hori-larger
Mỗi thành phần của $M$ đầy đủ đối với $g'$, nên ta có thể xem $M$ là liên thông. Độ dài của mỗi đường cong đối với $g$ ít nhất bằng độ dài của nó đối với $g'$, nên $d \ge d'$. Một dãy Cauchy đối với $d$ là một dãy Cauchy đối với $d'$. Vậy nó hội tụ đến một điểm trong tôpô của $M$. Khoảng cách $d$ cho cùng tôpô đó, nên dãy này hội tụ đối với $d$. Theo @thm:hori-hopf-rinow, $g$ đầy đủ.
:::

::: solution exr:hori-killing
Cho $c$ là một đường cong tích phân. Dòng địa phương $\varphi_s$ của $X$ gồm các phép đẳng cự, và $d\varphi_s$ biến $X_{c(t)}$ thành $X_{c(t + s)}$. Vậy $|X|$ không đổi dọc theo $c$, với giá trị $a$. Giả sử khoảng lớn nhất của $c$ có một đầu mút phải $b < \infty$. Với $0 \le t < b$, độ dài của $c$ trên $[0, t]$ là $at \le ab$. Vậy $c$ trên $[0, b)$ nằm mãi trong hình cầu đóng bán kính $ab$ quanh $c(0)$ trong thành phần của nó. Hình cầu này compact theo @thm:hori-hopf-rinow. Nhưng theo @prop:vff-escape, $c$ rời khỏi mọi tập compact, mâu thuẫn. Với đầu mút trái, dùng $-X$.
:::

::: solution exr:hori-isotropic
*Tính đầy đủ.* Cho $\gamma$ là một đường trắc địa có tốc độ đơn vị trên khoảng lớn nhất $(a, b)$ của nó, và giả sử $b < \infty$. Chọn $t_0 \in (a, b)$ với $b - t_0 < t_0 - a$. Vì $M$ đẳng hướng nên có một phép đẳng cự $\varphi$ với $\varphi(\gamma(t_0)) = \gamma(t_0)$ và $d\varphi(\gamma'(t_0)) = -\gamma'(t_0)$. Đường cong $t \mapsto \varphi(\gamma(2t_0 - t))$ là một đường trắc địa. Tại $t_0$, nó có cùng điểm và cùng vận tốc với $\gamma$, nên nó trùng với $\gamma$. Nó xác định khi $t < 2t_0 - a$, và $2t_0 - a > b$. Đây là một mâu thuẫn. Với đầu mút trái, đảo chiều $\gamma$.

*Tính thuần nhất.* Cho $p \ne q$. Theo @thm:hori-hopf-rinow, có một đường trắc địa $\gamma \colon [0, r] \to M$ có tốc độ đơn vị từ $p$ đến $q$. Phép đẳng cự $\varphi$ cố định $\gamma(\frac{r}{2})$ và đảo chiều $\gamma$ tại đó thỏa mãn $\varphi(\gamma(t)) = \gamma(r - t)$. Vậy $\varphi(p) = q$.
:::

::: solution exr:hori-no-conjugate
Vì $M$ đầy đủ nên $\exp_p$ xác định trên $T_pM$. Theo @thm:jac-conjugate-critical, đạo hàm của nó khả nghịch tại mỗi $v \ne 0$, vì $\exp_p v$ không liên hợp với $p$ dọc theo $t \mapsto \exp_p(tv)$. Tại $0$, đạo hàm này là ánh xạ đồng nhất. Vậy $h = \exp_p^* g$ là một mêtric Riemann trên $T_pM$, và $\exp_p$ là một phép đẳng cự địa phương từ $(T_pM, h)$ đến $M$. Các đường cong $t \mapsto tv$ được biến thành đường trắc địa, nên chúng là các đường trắc địa của $h$. Chúng xác định với mọi thời gian, và chúng là tất cả các đường trắc địa của $h$ qua $0$. Theo @thm:hori-hopf-rinow, (a) suy ra (d), nên $(T_pM, h)$ đầy đủ.

Theo @thm:hori-covering, $\exp_p \colon T_pM \to M$ là một ánh xạ phủ. Vì $M$ đơn liên và $T_pM$ liên thông nên nó là một phép đồng phôi (@cor:covr-simply-connected-lift). Một vi phôi địa phương song ánh là một vi phôi.

Cho $|v| = 1$, $t > 0$ và $q = \exp_p(tv)$. Có một đường trắc địa ngắn nhất từ $p$ đến $q$, nên $q = \exp_p w$ với $|w| = d(p, q)$. Vì $\exp_p$ đơn ánh nên $w = tv$ và $d(p, q) = t$. Với $0 \le s \le t$, bất đẳng thức tam giác cho $d(\gamma(s), \gamma(t)) \ge t - s$ với $\gamma(t) = \exp_p(tv)$, và độ dài của $\gamma$ cho bất đẳng thức ngược lại. Vậy $\gamma$ là một tia.
:::

::: solution exr:hori-line
Tập $K$ khác rỗng, vì $M$ liên thông còn $M \setminus K$ thì không. Chọn $p_k \in U$ và $q_k \in V$ có khoảng cách đến $K$ tiến đến $\infty$. Một đường trắc địa ngắn nhất từ $p_k$ đến $q_k$ gặp $K$, vì $U$ và $V$ là hai thành phần khác nhau của $M \setminus K$. Gọi $\gamma_k \colon [-a_k, b_k] \to M$ là đường trắc địa này với tốc độ đơn vị và $\gamma_k(0) \in K$. Khi đó $a_k \ge d(p_k, K) \to \infty$, và $b_k \to \infty$ theo cùng cách đó.

Các vectơ đơn vị tại các điểm của $K$ tạo thành một tập compact. Vậy sau khi chuyển sang một dãy con, $\gamma_k'(0) \to v$, một vectơ đơn vị tại một điểm của $K$. Đặt $\gamma(t) = \gamma_v(t)$ với $t \in \mathbb{R}$. Theo @thm:rgeo-geodesic-flow, điểm $\gamma_w(t)$ là một hàm liên tục của $w$ và $t$, nên $\gamma_k(t) \to \gamma(t)$ với mỗi $t$. Với $s, t \in \mathbb{R}$ và $k$ lớn, ta có $d(\gamma_k(s), \gamma_k(t)) = |s - t|$. Qua giới hạn, $d(\gamma(s), \gamma(t)) = |s - t|$, nên $\gamma$ là một đường thẳng trắc địa.
:::

::: solution exr:hori-deck
*Một lớp.* Một đường cong từ $z$ đến $\tau(z)$ trong $\tilde{M}$ cho một vòng kín trong $M$. Mọi vòng kín này, với mọi $z$, nằm trong cùng một lớp $\mathcal{C}$. Thật vậy, cho $c_0$ đi từ $z$ đến $\tau(z)$ và $c_1$ đi từ $w$ đến $\tau(w)$, và cho $\alpha$ là một đường cong từ $z$ đến $w$. Vì $\tilde{M}$ đơn liên nên hình vuông có các cạnh $c_0$, $c_1$, $\alpha$ và $\tau \circ \alpha$ có thể được lấp đầy bởi một ánh xạ $H(s, t)$. Vì $\pi \circ \tau = \pi$ nên các ánh xạ $\pi \circ H(s, \cdot)$ là các vòng kín.

Ngược lại, cho $H$ là một đồng luân của các vòng kín trong $M$ bắt đầu với vòng kín $\pi \circ c_0$, và nâng nó thành $\tilde{H}$ với $\tilde{H}(0, \cdot) = c_0$. Các đường cong $s \mapsto \tilde{H}(s, 1)$ và $s \mapsto \tau(\tilde{H}(s, 0))$ là các nâng của cùng một đường cong với cùng điểm xuất phát, nên chúng bằng nhau. Do đó mỗi vòng kín của $\mathcal{C}$ có một nâng từ một $z$ nào đó đến $\tau(z)$. Nếu $\mathcal{C}$ tầm thường, thì một vòng kín hằng sẽ có một nâng như vậy, và $\tau$ sẽ cố định một điểm. Nhưng khi đó $\tau = 1$.

1. Theo @thm:hori-closed-geodesic, $\mathcal{C}$ chứa một vòng kín có độ dài nhỏ nhất $\ell > 0$. Nó có một nâng từ một $z_0$ nào đó đến $\tau(z_0)$, nên $d(z_0, \tau(z_0)) \le \ell$. Với mỗi $z$, khoảng cách $d(z, \tau(z))$ là infimum của độ dài các đường cong có vòng kín tương ứng nằm trong $\mathcal{C}$, nên nó ít nhất là $\ell$.
2. Vòng kín $\pi \circ \gamma$ trên $[0, \ell]$ nằm trong $\mathcal{C}$ và có độ dài $\ell$. Vậy theo định lý, nó là một đường trắc địa đóng: $\pi(\gamma(t + \ell)) = \pi(\gamma(t))$ với mọi $t$. Các đường cong $t \mapsto \gamma(t + \ell)$ và $t \mapsto \tau(\gamma(t))$ là các nâng của cùng một đường cong, và tại $t = 0$ cả hai đều có giá trị $\tau(z)$. Vậy chúng bằng nhau.
:::

::: solution exr:hori-unit-balls
Không. Cho $(x_k)$ là một dãy Cauchy. Có một $m$ với $d(x_m, x_k) \le 1$ với mọi $k \ge m$. Các điểm này nằm trong tập compact $\bar{B}_1(x_m)$, nên một dãy con hội tụ, và khi đó cả dãy hội tụ. Theo @thm:hori-hopf-rinow, $M$ đầy đủ.
:::

::: solution exr:hori-every-metric
(i) suy ra (ii) và (iii): một đa tạp compact đầy đủ với mỗi mêtric, và hàm liên tục $d$ trên $M \times M$ bị chặn.

(ii) suy ra (i). Mỗi đa tạp có một mêtric, nên theo phần 2 của @thm:hori-nomizu-ozeki, $M$ có một mêtric với khoảng cách bị chặn. Theo (ii), mêtric này đầy đủ. Theo @exr:hori-bounded-distance, $M$ compact.

(iii) suy ra (i). Theo phần 1 của cùng định lý đó, $M$ có một mêtric đầy đủ. Theo (iii), khoảng cách của nó bị chặn, nên $M$ compact.
:::

::: solution exr:hori-ambrose
1. Phép chiếu $\mathbb{R}^2 \to \mathbb{R}^2/\mathbb{Z}^2$ là một phép đẳng cự địa phương, và phép thu hẹp của nó trên một tập mở cũng vậy. Mỗi điểm của mặt xuyến là ảnh của một $x$ nào đó với $|x_1|, |x_2| \le \frac12$, và $|x| \le \frac{1}{\sqrt2} < 1$. Vậy $F$ là toàn ánh. Điểm duy nhất của $\mathbb{Z}^2$ trong $D$ là $0$, nên có một điểm nằm trên ảnh của $(0, 0)$. Trên ảnh của $(\frac12, \frac12)$ có bốn điểm $(\pm\frac12, \pm\frac12)$, và mọi điểm khác của lớp này có chuẩn lớn hơn $1$. Với một ánh xạ phủ trên một không gian liên thông, mọi thớ có cùng số điểm. Vậy $F$ không phải là một ánh xạ phủ.
2. Đạo hàm $dF_x$ đơn ánh, và $\dim M = \dim N$, nên $F$ là một vi phôi địa phương. Gọi $g$ và $h$ là các mêtric của $M$ và $N$, và đặt $g' = F^* h$. Đây là một mêtric Riemann trên $M$ với $g'(v, v) = |dF v|^2 \ge g(v, v)$. Theo @exr:hori-larger, $g'$ đầy đủ. Ánh xạ $F \colon (M, g') \to N$ là một phép đẳng cự địa phương, nên @thm:hori-covering cho cả hai khẳng định.
:::

::: solution exr:hori-bump
1. Các độ dài là $1$, $1$ và $1.4679$. Hai vòng kín đầu tiên là các đường thẳng $y = 0$ và $x = 0$. Vòng kín thứ ba đi vòng quanh chỗ nhô lên, chẳng hạn qua điểm $(-0.21, 0.21)$.
2. Các ánh xạ $(x, y) \mapsto (\pm x, \pm y)$ không làm thay đổi $h$, nên chúng là các phép đẳng cự của mặt xuyến. Chúng biến lớp $(1, 1)$ thành các lớp $(\pm 1, \pm 1)$. Vậy bốn lớp này có cùng độ dài ngắn nhất.
3. Đi từ $(0, 0)$ dọc theo $y = 0$ đến $(1, 0)$, rồi dọc theo $x = 1$ đến $(1, 1)$. Vòng kín này nằm trong lớp $(1, 1)$. Trên cả hai đường, độ cao là $0$, nên độ dài là $2$.
:::

::: solution exr:hori-lean
Giả thiết `h` nói rằng $X$ là một không gian riêng theo nghĩa của Mathlib. Phần còn lại có sẵn trong thư viện: một không gian riêng là đầy đủ, và các tập đóng và bị chặn của nó là compact.

```lean
example {X : Type*} [MetricSpace X]
    (h : ∀ (x : X) (r : ℝ), IsCompact (Metric.closedBall x r)) :
    (∀ s : Set X, IsClosed s → Bornology.IsBounded s → IsCompact s) ∧ CompleteSpace X := by
  haveI : ProperSpace X := ⟨h⟩
  exact ⟨fun _ hc hb => Metric.isCompact_of_isClosed_isBounded hc hb, inferInstance⟩
```
:::
