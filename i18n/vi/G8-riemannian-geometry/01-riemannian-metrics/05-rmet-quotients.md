---
title: "Thương theo các tác động phủ"
source: content/G8-riemannian-geometry/01-riemannian-metrics/05-rmet-quotients.md
source_hash: "e70a1656"
translator: agent
reviewed_by: ""
---

Nếu các thớ của một phép ngập rời rạc, thì $H_p = T_pM$, và một phép ngập Riemann là một phép đẳng cự địa phương. Đây là trường hợp của các ánh xạ phủ. Hình vuông được dán của @fig:rmet-opening là thương của $\mathbb{R}^2$ theo các phép tịnh tiến $x \mapsto x + 2\pi m$, $m \in \mathbb{Z}^2$.

::: proposition prop:rmet-covering-metric (Mêtric và ánh xạ phủ)
1. Cho $(M, g)$ là một đa tạp Riemann và $\pi \colon \tilde{M} \to M$ là một ánh xạ phủ với $\tilde{M}$ liên thông. Khi đó $\tilde{M}$ có đúng một cấu trúc trơn và đúng một mêtric để $\pi$ là một phép đẳng cự địa phương. Mỗi phép biến đổi phủ là một phép đẳng cự của $\tilde{M}$.
2. Cho $\Gamma$ là một nhóm các phép đẳng cự của một đa tạp Riemann liên thông $(M, g)$, có tác động là một tác động phủ. Khi đó $M/\Gamma$ có đúng một cấu trúc trơn và đúng một mêtric để $q \colon M \to M/\Gamma$ là một phép đẳng cự địa phương.
:::

::: proof
*Phần 1.* Hai điểm của $\tilde{M}$ có ảnh khác nhau có các lân cận rời nhau, là nghịch ảnh của các lân cận như vậy trong $M$. Hai điểm khác nhau có cùng ảnh thì nằm trong hai lá rời nhau. Vậy $\tilde{M}$ là Hausdorff.

Phủ $M$ bằng một số đếm được các miền bản đồ liên thông, được phủ đều $U_1, U_2, \dots$. Tập mở $U_i \cap U_j$ có một số đếm được thành phần, và trên mỗi thành phần đó, mỗi lá trên $U_i$ gặp đúng một lá trên $U_j$. Vậy từ một lá, ta chỉ đến được một số đếm được lá bằng các dãy lá trong đó hai lá liền nhau luôn gặp nhau. Hợp của các lá này mở, và hợp của tất cả các lá còn lại cũng mở. Vì $\tilde{M}$ liên thông nên đây là tất cả các lá, và $\tilde{M}$ đếm được thứ hai.

Các bản đồ phải là $x \circ \pi|_V$ với các lá $V$ trên các miền $U$ của các bản đồ $x$. Các phép đổi bản đồ là các phép đổi bản đồ của $M$. Mêtric phải là $\pi^*g$. Một phép biến đổi phủ $\varphi$ ở địa phương là $(\pi|_{V'})^{-1} \circ \pi|_V$ với hai lá nào đó. Vậy nó trơn, và $\varphi^*\pi^*g = (\pi \circ \varphi)^*g = \pi^*g$.

*Phần 2.* Theo @thm:covr-orbit, $q$ là một ánh xạ phủ, và nó mở. Vậy $M/\Gamma$ đếm được thứ hai. Ta chứng minh rằng nó là Hausdorff. Cho $x, y \in M$ nằm trong các quỹ đạo khác nhau. Có $\epsilon > 0$ sao cho các tập $\gamma V$ đôi một rời nhau với hình cầu $V$ bán kính $\epsilon$ quanh $y$ (@thm:tlie-distance-metrizes). Vậy nhiều nhất một điểm của quỹ đạo của $x$ nằm trong $V$, và $\delta = \inf_\gamma d(\gamma x, y) > 0$. Gọi $B_x$, $B_y$ là các hình cầu bán kính $\frac{\delta}{2}$ quanh $x$ và $y$. Nếu $\gamma B_x$ và $\gamma' B_y$ có một điểm chung, thì $d(\gamma'^{-1}\gamma x, y) < \delta$, điều này sai. Vậy $q(B_x)$ và $q(B_y)$ là các tập mở rời nhau.

Các bản đồ của $M/\Gamma$ phải là $x \circ (q|_V)^{-1}$, trong đó $V$ là miền của một bản đồ $x$ của $M$ và các tập $\gamma V$ đôi một rời nhau. Gần mỗi điểm, một ánh xạ $(q|_{V'})^{-1} \circ q|_V$ là tác động của một $\gamma \in \Gamma$, và tác động này trơn. Vậy các bản đồ này tạo thành một atlas trơn, và $q$ là một vi phôi địa phương. Các thớ của nó là các quỹ đạo của $\Gamma$. Theo @thm:rmet-quotient-metric, có đúng một mêtric mà với nó $q$ là một phép ngập Riemann, tức là một phép đẳng cự địa phương.
:::

## Không gian xạ ảnh và không gian thấu kính

Nhóm $\{ 1, -1 \}$ tác động tự do lên $S^n$ bằng các phép đẳng cự, nên tác động này là một tác động phủ (@lem:covr-finite-free). Vậy $\mathbb{R}P^n$ có một mêtric mà ở địa phương là mêtric của $S^n$. Khoảng cách giữa $[x]$ và $[y]$ là $\arccos |x \cdot y|$, số nhỏ hơn trong hai khoảng cách từ $x$ đến $y$ và đến $-y$. Lý do là một đường cong trong $\mathbb{R}P^n$ nâng được thành một đường cong có cùng độ dài từ $x$ đến $y$ hoặc đến $-y$.

Cho $\zeta = e^{2\pi i/p}$ và cho $q$ nguyên tố cùng nhau với $p$. Phép đẳng cự $(z_1, z_2) \mapsto (\zeta z_1, \zeta^q z_2)$ của $S^3$ sinh ra một nhóm cấp $p$ có tác động là một tác động phủ (@prop:covr-lens). Vậy không gian thấu kính $L(p, q)$ có một mêtric mà ở địa phương là mêtric của $S^3$.

## Xuyến phẳng

Cho $v_1, \dots, v_n$ là một cơ sở của $\mathbb{R}^n$. Tập $\Lambda = \mathbb{Z}v_1 + \dots + \mathbb{Z}v_n$ là một dàn trong $\mathbb{R}^n$. Chỉ có hữu hạn điểm của $\Lambda$ nằm trong một hình cầu cho trước, vì các tọa độ của chúng trong cơ sở này là các số nguyên bị chặn. Vậy $\Lambda$ có một vectơ khác không ngắn nhất. Nếu $\ell$ là độ dài của nó và $V$ là một hình cầu bán kính $\frac{\ell}{2}$, thì các tập $\lambda + V$, $\lambda \in \Lambda$, đôi một rời nhau. Vậy các phép tịnh tiến theo $\Lambda$ là một tác động phủ.

::: definition def:rmet-flat-torus (Xuyến phẳng)
Một **xuyến phẳng** có số chiều $n$ là một thương $\mathbb{R}^n/\Lambda$ theo một dàn $\Lambda$, với mêtric của @prop:rmet-covering-metric.
:::

Ánh xạ tuyến tính biến cơ sở chính tắc thành $v_1, \dots, v_n$ cho một vi phôi từ $\mathbb{R}^n/\mathbb{Z}^n$ đến $\mathbb{R}^n/\Lambda$. Vậy mọi xuyến phẳng có cùng số chiều đều vi phôi với nhau, nhưng độ dài có thể phân biệt chúng. Một đường cong khép kín trong $\mathbb{R}^n/\Lambda$ nâng được thành một đường cong từ một điểm $x$ đến $x + \lambda$ với $\lambda \in \Lambda$. Đường cong khép kín đó co được thành một điểm khi và chỉ khi $\lambda = 0$ (@thm:covr-orbit). Độ dài của nó ít nhất là $|\lambda|$, và dấu bằng xảy ra với đoạn thẳng. Vậy các đường cong khép kín ngắn nhất không co được thành một điểm có độ dài bằng độ dài của vectơ khác không ngắn nhất của $\Lambda$.

::: example ex:rmet-square-hexagon (Xuyến vuông và xuyến lục giác)
Dàn vuông $\mathbb{Z}^2$ có độ dài ngắn nhất là $1$. Dàn lục giác được sinh bởi hai vectơ có cùng độ dài $s$, với góc $\frac{\pi}{3}$ giữa chúng. Ô của nó có diện tích $\frac{\sqrt3}{2} s^2$, bằng $1$ khi $s = \sqrt{2/\sqrt3} = 1.07457$. Vậy hai mặt xuyến có cùng diện tích và không đẳng cự với nhau (@fig:rmet-tori).
:::

::: figure fig:rmet-tori {fig=g8-rmet-tori width=0.95}
Hai dàn có ô diện tích $1$, và các vectơ khác không ngắn nhất của chúng. (a) Dàn vuông có bốn vectơ như vậy, với độ dài $1$. (b) Dàn lục giác có sáu vectơ như vậy, với độ dài $1.07457$.
:::

::: proposition prop:rmet-flat-tori (Khi nào các xuyến phẳng đẳng cự với nhau)
Hai xuyến phẳng $\mathbb{R}^n/\Lambda$ và $\mathbb{R}^n/\Lambda'$ đẳng cự với nhau khi và chỉ khi có một ma trận trực giao $A \in O(n)$ với $A\Lambda = \Lambda'$.
:::

::: proof
Gọi $q, q'$ là hai ánh xạ thương. Nếu $A\Lambda = \Lambda'$ với $A \in O(n)$, thì $q(x) \mapsto q'(Ax)$ là một song ánh xác định tốt. Ở địa phương nó là $q' \circ A \circ q^{-1}$, nên nó là một phép đẳng cự.

Ngược lại, cho $F \colon \mathbb{R}^n/\Lambda \to \mathbb{R}^n/\Lambda'$ là một phép đẳng cự. Vì $\mathbb{R}^n$ đơn liên nên $F \circ q$ có một nâng $\tilde{F} \colon \mathbb{R}^n \to \mathbb{R}^n$ với $q' \circ \tilde{F} = F \circ q$ (@cor:covr-simply-connected-lift). Gọi $\tilde{E}$ là nâng của $F^{-1} \circ q'$ với $\tilde{E}(\tilde{F}(0)) = 0$. Khi đó $\tilde{E} \circ \tilde{F}$ và ánh xạ đồng nhất là các nâng của $q$ trùng nhau tại $0$, nên chúng bằng nhau. Tương tự, $\tilde{F} \circ \tilde{E}$ là ánh xạ đồng nhất. Vậy $\tilde{F}$ là song ánh, và nó là một phép đẳng cự địa phương vì $q$, $q'$ và $F$ đều là các phép đẳng cự địa phương. Do đó nó là một phép đẳng cự của $\mathbb{R}^n$ và bảo toàn khoảng cách.

Đặt $b = \tilde{F}(0)$ và $A(x) = \tilde{F}(x) - b$. Khi đó $A$ bảo toàn khoảng cách và $A(0) = 0$. Từ $2 \, x \cdot y = |x|^2 + |y|^2 - |x - y|^2$ suy ra $A$ bảo toàn tích vô hướng. Vậy các $A(e_i)$ là một cơ sở trực chuẩn, và $A(x) \cdot A(e_i) = x_i$ cho thấy $A$ tuyến tính. Do đó $A \in O(n)$.

Với $\lambda \in \Lambda$ ta có $q'(\tilde{F}(\lambda)) = F(q(\lambda)) = F(q(0)) = q'(\tilde{F}(0))$. Vậy $A\lambda = \tilde{F}(\lambda) - \tilde{F}(0) \in \Lambda'$. Điều tương tự đúng với $\tilde{E}$, có phần tuyến tính là $A^{-1}$. Vậy $A\Lambda = \Lambda'$.
:::

Ma trận $A$ có thể có định thức $-1$, nên một dàn và ảnh qua gương của nó cho các mặt xuyến đẳng cự với nhau.

Với số chiều $2$, một phép tính trả lời được câu hỏi này. Ta gọi một cơ sở $a, b$ của $\Lambda$ là rút gọn nếu
$$ 0 \le 2 \langle a, b \rangle \le |a|^2 \le |b|^2 . $$ {#eq:rmet-reduced}

::: algorithm alg:rmet-lattice (Một cơ sở rút gọn của một dàn trong mặt phẳng)
1. đầu vào: một cơ sở $a, b$ của dàn
2. nếu $|b| < |a|$, đổi chỗ $a$ và $b$
3. gọi $m$ là một số nguyên gần $\frac{\langle a, b \rangle}{|a|^2}$ nhất, và $c = b - ma$
4. nếu $|c| < |b|$, thay $b$ bằng $c$ và quay lại bước 2
5. nếu $\langle a, b \rangle < 0$, thay $b$ bằng $-b$
6. trả về $a, b$
:::

Mỗi lần quay lại bước 2 làm $|a|^2 + |b|^2$ nhỏ đi, và chỉ có hữu hạn vectơ của dàn ngắn hơn một vectơ cho trước, nên vòng lặp kết thúc. Khi đó $|c| \ge |b|$, nên $2|\langle a, b \rangle| \le |a|^2$, và @eq:rmet-reduced đúng. Hàm `Reduce` trong `examples/G8/metrics` biến $(4, 1), (7, 4)$ thành $(-1, 2), (-4, -1)$, với $|a|^2 = 5$, $\langle a, b \rangle = 2$ và $|b|^2 = 17$.

Các số $|a|^2, \langle a, b \rangle, |b|^2$ quyết định lớp đẳng cự của mặt xuyến. Cho $k, l$ là các số nguyên với $l \ne 0$. Theo @eq:rmet-reduced,
$$ |ka + lb|^2 \ge (k^2 - |kl| + l^2) |a|^2 + l^2 (|b|^2 - |a|^2) \ge |b|^2 , $$ {#eq:rmet-lattice-minima}
vì $k^2 - |kl| + l^2 \ge 1$. Vậy $|a|$ là độ dài ngắn nhất của một vectơ khác không. Còn $|b|$ là số $\rho$ nhỏ nhất sao cho các vectơ của dàn có độ dài không quá $\rho$ sinh ra mặt phẳng. Khi đó diện tích của ô, có bình phương $|a|^2|b|^2 - \langle a, b \rangle^2$, xác định $\langle a, b \rangle \ge 0$. Vậy dàn xác định ba số này. Ngược lại, giả sử hai dàn có cùng ba số này. Khi đó ánh xạ tuyến tính từ cơ sở rút gọn này đến cơ sở rút gọn kia là trực giao, và các mặt xuyến đẳng cự với nhau theo @prop:rmet-flat-tori.

::: check chk:rmet-quotients
1. Các mặt xuyến của các dàn sinh bởi $(1, 0), (0, 2)$ và bởi $(1, 0), (1, 2)$ có đẳng cự với nhau không?
2. Tính các số rút gọn của dàn sinh bởi $(2, 0)$ và $(1, 1)$. Đây là mặt xuyến nào?
:::
