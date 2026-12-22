---
title: "Quỹ tích cắt"
source: content/../../../../../private/tmp/m3w-g3a-e7f2/g8c5/i18n/vi/G8-riemannian-geometry/07-second-variation/05-svar-cut.md
source_hash: "42e53e9f"
translator: agent
reviewed_by: ""
---

Trong mục này $M$ đầy đủ và liên thông, và $p \in M$. Với một vectơ đơn vị $\xi \in T_pM$, đặt $\gamma_\xi(t) = \exp_p(t\xi)$, và gọi $S_p$ là mặt cầu đơn vị của $T_pM$. Ta hỏi đến đâu thì $\gamma_\xi$ còn ngắn nhất trong mọi đường cong, chứ không chỉ trong các đường cong ở gần.

## Điểm cắt

Nếu $\gamma_\xi$ ngắn nhất từ $p$ đến $\gamma_\xi(t)$, thì nó ngắn nhất đến mỗi điểm trước đó. Theo @thm:rgeo-locally-shortest, nó ngắn nhất với $t$ nhỏ.

::: definition def:svar-cut-point (Điểm cắt và quỹ tích cắt)
*Khoảng cách cắt* theo hướng $\xi$ là
$$ c(\xi) = \sup \{t > 0 : d(p, \gamma_\xi(t)) = t\} \in (0, \infty] . $$ {#eq:svar-cut-distance}
Nếu $c(\xi) < \infty$, thì điểm $\gamma_\xi(c(\xi))$ là **điểm cắt dọc theo một đường trắc địa** $\gamma_\xi$. **Quỹ tích cắt** $\operatorname{Cut}(p)$ của $p$ là tập mọi điểm cắt của nó.
:::

Theo tính liên tục, $d(p, \gamma_\xi(c(\xi))) = c(\xi)$. Vậy đường trắc địa vẫn còn ngắn nhất đến điểm cắt của nó, và sau điểm đó thì không.

::: theorem thm:svar-cut-characterization (Điểm cắt)
Cho $\xi \in S_p$, $\gamma = \gamma_\xi$ và $0 < t_0 < \infty$.

1. Nếu $t_0 = c(\xi)$, thì $\gamma(t_0)$ liên hợp với $p$ dọc theo $\gamma$, hoặc có một đường trắc địa ngắn nhất khác $\gamma$ từ $p$ đến $\gamma(t_0)$. Cả hai có thể cùng đúng.
2. Nếu $\gamma(t_0)$ liên hợp với $p$ dọc theo $\gamma$, hoặc nếu có một đường trắc địa khác $\gamma$ từ $p$ đến $\gamma(t_0)$ có độ dài $t_0$, thì $c(\xi) \le t_0$.
:::

::: proof
1. Cho $t_k \to t_0$ với $t_k > t_0$, và đặt $r_k = d(p, \gamma(t_k)) < t_k$. Theo @thm:hori-hopf-rinow, có $\xi_k \in S_p$ với $\exp_p(r_k \xi_k) = \gamma(t_k)$. Chuyển sang một dãy con với $\xi_k \to \zeta$. Vì $r_k \to d(p, \gamma(t_0)) = t_0$, ta được $\exp_p(t_0 \zeta) = \gamma(t_0)$. Nếu $\zeta \ne \xi$, thì $\gamma_\zeta$ là một đường trắc địa ngắn nhất khác. Nếu $\zeta = \xi$, thì $r_k \xi_k$ và $t_k \xi$ đều tiến đến $t_0 \xi$. Chúng có cùng ảnh qua $\exp_p$, và chúng khác nhau vì $r_k < t_k$. Vậy $\exp_p$ không đơn ánh gần $t_0 \xi$. Theo @thm:bder-inverse-function, đạo hàm của nó tại đó không khả nghịch, và $\gamma(t_0)$ liên hợp với $p$ theo @thm:jac-conjugate-critical.

2. Nếu $\gamma(t_0)$ liên hợp, thì theo @thm:svar-jacobi, $\gamma$ không ngắn nhất đến bất kỳ $t > t_0$ nào. Bây giờ cho $\sigma \ne \gamma$ là một đường trắc địa có độ dài $t_0$ từ $p$ đến $\gamma(t_0)$. Với $t > t_0$, đi dọc theo $\sigma$ rồi dọc theo $\gamma$ đến $\gamma(t)$. Đường cong này có độ dài $t$ và có một chỗ gãy tại $\gamma(t_0)$, vì hai đường trắc địa có chung một vận tốc thì bằng nhau. Theo @cor:rgeo-shortest-is-geodesic, nó không ngắn nhất. Vậy $d(p, \gamma(t)) < t$.
:::

Vậy $c(\xi)$ là thời điểm đầu tiên của một trong hai sự kiện. Nó không quá khoảng cách đến điểm liên hợp đầu tiên. Nếu $K \le 0$, chỉ sự kiện thứ hai có thể xảy ra (@prop:jac-nonpositive). Quan hệ này đối xứng: nếu $q$ là một điểm cắt của $p$, thì $p$ là một điểm cắt của $q$ (@exr:svar-cut-symmetric).

::: example ex:svar-cut-examples (Bốn quỹ tích cắt)
*Mặt cầu $S^n$.* Ở đây $c = \pi$ và $\operatorname{Cut}(p) = \{-p\}$. Cả hai sự kiện đều xảy ra tại đó.

*Xuyến vuông $\mathbb{R}^2/\mathbb{Z}^2$.* Khoảng cách từ $0$ là $d(0, [x]) = \min_{m \in \mathbb{Z}^2} |x - m|$. Vậy $\gamma_\xi$ ngắn nhất chừng nào $t\xi$ không gần một điểm khác của dàn hơn, tức là $t \max(|\xi_1|, |\xi_2|) \le \frac12$. Quỹ tích cắt là ảnh của biên của hình vuông $[-\frac12, \frac12]^2$, gồm hai đường tròn có một điểm chung (@fig:svar-cut-torus). Điểm chung $(\frac12, \frac12)$ là điểm cuối của bốn đường trắc địa ngắn nhất, mỗi điểm khác là điểm cuối của hai đường. Không có điểm liên hợp nào.

*Không gian xạ ảnh phức.* Trong $\mathbb{C}P^n$, các đường trắc địa của @eq:rgeo-cpn có $d([z], \gamma(t)) = \arccos|\cos t|$, và nó bằng $t$ đúng khi $t \le \frac{\pi}{2}$ (@ex:rgeo-cpn). Vậy $c = \frac{\pi}{2}$ theo mọi hướng. Quỹ tích cắt là tập mọi $[w]$ với $\langle z, w \rangle_{\mathbb{C}} = 0$, và đó là một $\mathbb{C}P^{n-1}$. Một đường tròn gồm các đường trắc địa ngắn nhất, với các hướng $e^{is} w$, dẫn đến mỗi điểm $[w]$ của nó. Các điểm này cũng liên hợp (@ex:jac-cpn).

*Mặt paraboloid của @sec:svar-sharp.* Quỹ tích cắt của điểm thấp nhất của nó là rỗng, vì các kinh tuyến ngắn nhất với mọi thời gian.
:::

::: figure fig:svar-cut-torus {fig=g8-svar-cut-torus width=0.95}
(a) Ô vuông của xuyến quanh $p = 0$. Quỹ tích cắt là biên của ô này, trong đó các cạnh đối diện được dán với nhau. Có hai đường trắc địa ngắn nhất dẫn đến điểm $a$, và bốn đường dẫn đến góc $q$. (b) Khoảng cách cắt như một hàm của hướng. Nó đi từ $\frac12$ trên các trục đến $\frac{1}{\sqrt2} = 0.707$ trên các đường chéo.
:::

## Miền cắt

::: lemma lem:svar-cut-continuous (Khoảng cách cắt liên tục)
Hàm $c \colon S_p \to (0, \infty]$ liên tục.
:::

::: proof
Cho $\xi_k \to \xi$. Chỉ cần xét các dãy con mà $c(\xi_k)$ có một giới hạn $T \in [0, \infty]$. Theo @thm:rgeo-locally-shortest, $T \ge \operatorname{inj}(p) > 0$.

*Bất đẳng thức $T \le c(\xi)$.* Với mỗi $t < T$ hữu hạn, ta có $d(p, \exp_p(t\xi_k)) = t$ với $k$ lớn. Qua giới hạn, $d(p, \exp_p(t\xi)) = t$. Vậy $c(\xi) \ge t$.

*Bất đẳng thức $T \ge c(\xi)$.* Giả sử $T < c(\xi)$, và đặt $t_k = c(\xi_k) \to T$. Theo @thm:svar-cut-characterization, ta có thể chuyển sang một dãy con có một trong hai tính chất sau. Hoặc mọi đạo hàm của $\exp_p$ tại $t_k \xi_k$ đều không khả nghịch. Khi đó đạo hàm tại $T\xi$ không khả nghịch, và $c(\xi) \le T$ theo định lý. Hoặc có $\zeta_k \ne \xi_k$ trong $S_p$ với $\exp_p(t_k \zeta_k) = \exp_p(t_k \xi_k)$. Ta có thể giả sử $\zeta_k \to \zeta$. Nếu $\zeta \ne \xi$, thì $\gamma_\zeta$ và $\gamma_\xi$ gặp nhau sau độ dài $T$, và $c(\xi) \le T$. Nếu $\zeta = \xi$, thì $\exp_p$ không đơn ánh gần $T\xi$, nên đạo hàm của nó tại đó không khả nghịch, và lại có $c(\xi) \le T$. Mỗi trường hợp đều là một mâu thuẫn.
:::

::: theorem thm:svar-cut-domain (Miền cắt)
Cho $M$ đầy đủ và liên thông, $p \in M$, và $\Omega_p = \{t\xi : \xi \in S_p, \; 0 \le t < c(\xi)\} \subseteq T_pM$.

1. Tập $\Omega_p$ mở và hình sao quanh $0$, và $\exp_p$ là một vi phôi từ $\Omega_p$ lên $M \setminus \operatorname{Cut}(p)$. Vậy $M \setminus \operatorname{Cut}(p)$ vi phôi với $\mathbb{R}^n$.
2. Tập $\operatorname{Cut}(p)$ đóng và có độ đo $0$.
3. Đa tạp $M$ compact khi và chỉ khi $c(\xi) < \infty$ với mọi $\xi$. Khi đó bao đóng $\bar\Omega_p$ đồng phôi với một hình cầu đóng. Ánh xạ $\exp_p$ biến $\bar\Omega_p$ lên $M$ và biến biên của nó lên $\operatorname{Cut}(p)$.
:::

::: proof
1. Theo @lem:svar-cut-continuous, $\Omega_p$ mở. Theo định nghĩa, nó hình sao.

*Toàn ánh.* Cho $q \in M$ và $r = d(p, q)$. Theo @thm:hori-hopf-rinow, $q = \exp_p(r\xi)$ với một $\xi \in S_p$ nào đó, và $r \le c(\xi)$. Nếu $r < c(\xi)$, thì $q \in \exp_p(\Omega_p)$. Nếu $r = c(\xi)$, thì $q \in \operatorname{Cut}(p)$.

*Đơn ánh, và rời với quỹ tích cắt.* Cho $t\xi \in \Omega_p$ và cho $\exp_p(t\xi) = \exp_p(s\zeta)$ với $s \le c(\zeta)$. Cả hai đường trắc địa đều ngắn nhất, nên $s = t$. Nếu $t > 0$ và $\zeta \ne \xi$, thì $c(\xi) \le t$ theo phần 2 của @thm:svar-cut-characterization, và điều này sai. Vậy $s\zeta = t\xi$. Nói riêng $s < c(\zeta)$, và điểm này không thuộc $\operatorname{Cut}(p)$.

*Vi phôi địa phương.* Với $0 < t < c(\xi)$, điểm $\gamma_\xi(t)$ không liên hợp với $p$, theo cùng định lý đó. Vậy $d\exp_p$ khả nghịch trên $\Omega_p$. Khẳng định cuối cùng là @lem:rgeo-star-shaped.

2. Phần bù của $\operatorname{Cut}(p)$ mở theo phần 1. Trong tọa độ cực của $T_pM$, tập $\{c(\xi)\xi : c(\xi) < \infty\}$ là đồ thị của một hàm liên tục trên một tập con mở của $S_p$, nên nó có độ đo $0$. Ánh xạ trơn $\exp_p$ giữa các không gian cùng số chiều biến nó thành một tập có độ đo $0$.

3. Nếu $M$ compact, thì $c \le \operatorname{diam} M$. Ngược lại, cho $c$ hữu hạn. Nó liên tục trên tập compact $S_p$, nên nó có một giá trị lớn nhất $\rho$. Theo phần 1, hình cầu compact bán kính $\rho$ được ánh xạ lên $M$. Ánh xạ $t\xi \mapsto \frac{t}{c(\xi)} \xi$ là một phép đồng phôi từ $\bar\Omega_p = \{t\xi : t \le c(\xi)\}$ đến hình cầu đơn vị đóng. Phần còn lại là phần 1 và định nghĩa của $\operatorname{Cut}(p)$.
:::

Vậy một đa tạp compact là một hình cầu đóng với các điểm trên mặt cầu biên được dán với nhau, và phép dán này chứa toàn bộ tô pô của $M$. Với xuyến, hình cầu ấy là hình vuông. Vì $\operatorname{Cut}(p)$ có độ đo $0$, một tích phân trên $M$ là một tích phân trên $\Omega_p$ với mật độ của @def:jac-density. Định lý còn cho bán kính đơn ánh: $\operatorname{inj}(p) = \min_\xi c(\xi) = d(p, \operatorname{Cut}(p))$ nếu $\operatorname{Cut}(p) \ne \emptyset$. Trên một hình cầu $B_\rho(0) \subseteq \Omega_p$, ánh xạ $\exp_p$ là một vi phôi lên ảnh của nó. Ngược lại, nếu nó là vi phôi lên ảnh trên $B_\rho(0)$, thì $c \ge \rho$ theo @thm:rgeo-locally-shortest.

## Điểm cắt gần nhất

::: lemma lem:svar-klingenberg (Klingenberg)
Cho $q \in \operatorname{Cut}(p)$ với $d(p, q) = d(p, \operatorname{Cut}(p)) = \ell$, và giả sử $q$ không liên hợp với $p$ dọc theo bất kỳ đường trắc địa ngắn nhất nào từ $p$ đến $q$. Khi đó có đúng hai đường trắc địa ngắn nhất $\gamma_1, \gamma_2 \colon [0, \ell] \to M$ có tốc độ đơn vị từ $p$ đến $q$, và $\gamma_1'(\ell) = -\gamma_2'(\ell)$.
:::

::: proof
*Ý tưởng: nếu hai đường trắc địa ngắn nhất không gặp nhau theo hai hướng ngược nhau, ta có thể dời $q$ sao cho cả hai đều ngắn đi. Khi đó có hai đường trắc địa đến một điểm quá gần.*

Theo @thm:svar-cut-characterization, có ít nhất hai đường như vậy. Cho $\gamma_i = \gamma_{\xi_i}$ là hai đường khác nhau, và giả sử $\gamma_1'(\ell) \ne -\gamma_2'(\ell)$. Đặt $u = -\gamma_1'(\ell) - \gamma_2'(\ell) \in T_qM$. Khi đó $\langle u, \gamma_i'(\ell) \rangle = -1 - \langle \gamma_1'(\ell), \gamma_2'(\ell) \rangle < 0$ với $i = 1, 2$. Vì $q$ không liên hợp dọc theo $\gamma_i$, ánh xạ $\exp_p$ là một vi phôi từ một lân cận $U_i$ của $\ell\xi_i$ lên một lân cận của $q$. Lấy $U_1$ và $U_2$ rời nhau. Với $s \ge 0$ nhỏ, đặt $q(s) = \exp_q(su)$, và gọi $\sigma_i(s) \in U_i$ là vectơ với $\exp_p \sigma_i(s) = q(s)$. Theo bổ đề Gauss, đạo hàm của $|\sigma_i(s)|$ tại $s = 0$ là $\langle \sigma_i'(0), \xi_i \rangle = \langle u, \gamma_i'(\ell) \rangle < 0$. Vậy với $s > 0$ nhỏ, cả hai vectơ $\sigma_1(s) \ne \sigma_2(s)$ đều ngắn hơn $\ell$ và có cùng ảnh. Nhưng $\exp_p$ đơn ánh trên $B_\ell(0) \subseteq \Omega_p$. Đây là một mâu thuẫn. Vậy hai đường trắc địa ngắn nhất bất kỳ từ $p$ đến $q$ có vận tốc ngược nhau tại $q$, và chỉ có hai đường.
:::

Đi từ $p$ đến $q$ dọc theo $\gamma_1$ và trở về dọc theo $\gamma_2$. Đây là một vòng kín trắc địa có độ dài $2\ell$ không có chỗ gãy tại $q$. Tại $p$ nó có thể có một chỗ gãy. Không có chỗ gãy nào nếu $\ell = \operatorname{inj}(M)$. Khi đó $p \in \operatorname{Cut}(q)$ có khoảng cách $\ell \le \operatorname{inj}(q)$ đến $q$, nên nó là một điểm cắt gần nhất của $q$, và bổ đề áp dụng được khi đổi chỗ $p$ và $q$ (@exr:jac-conjugate-symmetric). Vậy cho $\operatorname{inj}(p) = \operatorname{inj}(M)$, và cho $q$ là một điểm cắt gần nhất của $p$. Khi đó $q$ liên hợp với $p$ dọc theo một đường trắc địa ngắn nhất, hoặc $p$ và $q$ là hai điểm đối nhau của một đường trắc địa đóng có độ dài $2\operatorname{inj}(M)$. Chương 9 dùng điều này.

::: check chk:svar-cut
1. Trong $\mathbb{R}^n$ và trong $\mathbb{H}^n$, $c(\xi)$ và $\operatorname{Cut}(p)$ là gì?
2. Trên xuyến $\mathbb{R}^2/\mathbb{Z}^2$, cho $q = (\frac12, 0)$. Hai đường trắc địa nào được cho bởi @lem:svar-klingenberg, và chúng tạo thành vòng kín nào?
3. Tại sao bổ đề Klingenberg không áp dụng được cho $S^n$ và cho $\mathbb{C}P^n$?
:::
