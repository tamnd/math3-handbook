---
title: "Độ đo diện tích hỗn hợp"
source: content/G26-convex-geometry/06-mixed-volumes/06-mixv-area.md
source_hash: "0448954b"
translator: agent
reviewed_by: ""
---

Trong @prop:mixv-facet-formula, đa diện lồi cuối cùng $Q$ chỉ tham gia qua các số $h_Q(u)$ tại hữu hạn vectơ đơn vị $u$. Vậy $nV(P_1, \dots, P_{n-1}, Q)$ là tích phân của $h_Q$ theo một độ đo có hữu hạn khối lượng điểm. Mục này chứng minh rằng mọi danh sách $n - 1$ vật thể lồi đều có một độ đo như vậy, và độ đo đó phụ thuộc liên tục vào các vật thể.

## Một độ đo cho mỗi danh sách vật thể

::: example ex:mixv-triangle-measure (Độ đo của một tam giác)
Cho $n = 2$ và $T = \operatorname{conv}\{0, (2, 0), (0, 1)\}$. Các cạnh của $T$ có các pháp tuyến ngoài đơn vị $(0, -1)$, $(-1, 0)$ và $(1, 2)/\sqrt{5}$, và các độ dài $2$, $1$ và $\sqrt{5}$. Trong mặt phẳng, $v(F)$ là độ dài của $F$, nên @eq:mixv-facet-formula nói rằng $2V(T, Q) = \int h_Q \, d\mu$ với mọi đa giác $Q$, trong đó
$$ \mu = 2 \delta_{(0, -1)} + \delta_{(-1, 0)} + \sqrt{5} \, \delta_{(1, 2)/\sqrt{5}} . $$
Với $Q = T$, các giá trị của $h_T$ là $0$, $0$ và $2/\sqrt{5}$, và tích phân bằng $2 = 2\operatorname{vol}(T)$. Với đoạn thẳng $Q = [0, (1, 0)]$, các giá trị là $0$, $0$ và $1/\sqrt{5}$, và tích phân bằng $1$. Tổng đan dấu cho cùng một số: $T + Q$ có diện tích $1 + 1$, nên $2V(T, Q) = 2 - 1 - 0 = 1$. Cuối cùng $\int u \, d\mu(u) = (0, -2) + (-1, 0) + (1, 2) = 0$, như @prop:mixv-closed khẳng định.
:::

::: theorem thm:mixv-area-measure (Độ đo diện tích hỗn hợp) {lean="none: Mathlib không có thể tích hỗn hợp"}
Cho $K_1, \dots, K_{n-1}$ là các vật thể lồi trong $\mathbb{R}^n$, $n \ge 2$.

1. Có đúng một độ đo Borel hữu hạn $S(K_1, \dots, K_{n-1}, \cdot)$ trên $S^{n-1}$ sao cho mọi vật thể lồi $L$ thỏa mãn
   $$ n V(K_1, \dots, K_{n-1}, L) = \int_{S^{n-1}} h_L(u) \, dS(K_1, \dots, K_{n-1}, u) . $$ {#eq:mixv-area-measure}
2. Với các đa diện lồi $P_1, \dots, P_{n-1}$,
   $$ S(P_1, \dots, P_{n-1}, \cdot) = \sum_{u \in U(P_1 + \dots + P_{n-1})} v(F(P_1, u), \dots, F(P_{n-1}, u)) \, \delta_u . $$ {#eq:mixv-polytope-measure}
3. Tổng khối lượng bằng $nV(K_1, \dots, K_{n-1}, B)$, và $\int u \, dS(K_1, \dots, K_{n-1}, u) = 0$.
4. Độ đo không đổi khi ta hoán vị $K_1, \dots, K_{n-1}$. Nó tuyến tính theo mỗi vật thể: $S(\alpha K_1 + \beta K_1', K_2, \dots) = \alpha S(K_1, K_2, \dots) + \beta S(K_1', K_2, \dots)$ với $\alpha, \beta \ge 0$.
5. Nếu $K_i^{(k)} \to K_i$ với mỗi $i$, thì $S(K_1^{(k)}, \dots, K_{n-1}^{(k)}, \cdot)$ hội tụ yếu tới $S(K_1, \dots, K_{n-1}, \cdot)$.
:::

::: definition def:mixv-area-measure (Độ đo diện tích hỗn hợp) {lean="none: Mathlib không có thể tích hỗn hợp"}
Độ đo $S(K_1, \dots, K_{n-1}, \cdot)$ của @thm:mixv-area-measure là **độ đo diện tích hỗn hợp** của $K_1, \dots, K_{n-1}$. Với một vật thể, ta viết $S_K = S(K, \dots, K, \cdot)$.
:::

Với $n = 2$ chỉ có một vật thể, và $S(K, \cdot) = S_K$. Chương 11 nghiên cứu $S_K$ và bài toán tìm $K$ từ $S_K$.

Kế hoạch chứng minh gồm bốn bước.

1. Định nghĩa một phiếm hàm $T$ trên các hiệu của hàm tựa bằng các thể tích hỗn hợp.
2. Chứng minh rằng $T$ tuyến tính, dương và bị chặn bởi $T(1)$.
3. Các hiệu này trù mật trong $C(S^{n-1})$, nên $T$ mở rộng thành một phiếm hàm dương trên $C(S^{n-1})$.
4. Định lý Riesz cho độ đo, và tính trù mật cho các phần còn lại.

::: proof
Viết $\bar K = (K_1, \dots, K_{n-1})$ và $V(\bar K, L) = V(K_1, \dots, K_{n-1}, L)$.

*Bước 1.* Gọi $D$ là tập các hàm $h_L - h_M$ trên $S^{n-1}$, với $L$ và $M$ là các vật thể lồi. Theo @prop:cbod-support-rules, $h_L + h_{L'} = h_{L + L'}$ và $\lambda h_L = h_{\lambda L}$ với $\lambda \ge 0$. Ngoài ra $-(h_L - h_M) = h_M - h_L$, nên $D$ là một không gian vectơ. Nó chứa $1 = h_B$. Nếu $h_L - h_M = h_{L'} - h_{M'}$, thì $h_{L + M'} = h_{L' + M}$, nên $L + M' = L' + M$ theo tính duy nhất trong @thm:cbod-support. Khi đó phần 1 và phần 2 của @thm:mixv-rules cho $V(\bar K, L) + V(\bar K, M') = V(\bar K, L') + V(\bar K, M)$. Do đó
$$ T(h_L - h_M) = n V(\bar K, L) - n V(\bar K, M) $$
được định nghĩa tốt trên $D$, và chính các quy tắc đó cho thấy $T$ tuyến tính.

*Bước 2.* Cho $h_L - h_M \ge 0$ trên $S^{n-1}$. Cả hai hàm đều thuần nhất dương, nên $h_M \le h_L$ trên $\mathbb{R}^n$, và $M \subseteq L$ theo phần 4 của @prop:cbod-support-rules. Phần 6 của @thm:mixv-rules cho $T(h_L - h_M) \ge 0$. Cho $f \in D$ và $c = \lVert f \rVert_\infty$. Các hàm $c \pm f$ nằm trong $D$ và không âm, nên $|T f| \le c \, T(1)$, với $T(1) = nV(\bar K, B)$.

*Bước 3.* Các thu hẹp lên $S^{n-1}$ của các đa thức theo $x_1, \dots, x_n$ lập thành một đại số con của $C(S^{n-1})$. Đại số con này chứa $1$ và các hàm tọa độ, nên nó tách các điểm và không triệt tiêu tại điểm nào. Theo @thm:sw-stone-weierstrass, nó trù mật. Với một đa thức $p$, hàm $x \mapsto |x| p(x/|x|)$ trơn ở ngoài $0$, nên theo @prop:cbod-differences, thu hẹp của $p$ lên $S^{n-1}$ thuộc $D$. Do đó $D$ trù mật trong $C(S^{n-1})$.

Cho $f \in C(S^{n-1})$, và cho $f_k \in D$ với $\lVert f - f_k \rVert_\infty \to 0$. Theo Bước 2, $|T f_k - T f_l| \le T(1) \lVert f_k - f_l \rVert_\infty$, nên $T f_k$ là một dãy Cauchy. Giới hạn $\bar T f$ của nó không phụ thuộc vào dãy, $\bar T$ tuyến tính, và $|\bar T f| \le T(1) \lVert f \rVert_\infty$. Nếu $f \ge 0$, thì $f_k + \lVert f - f_k \rVert_\infty$ nằm trong $D$ và không âm. Vậy $T f_k + T(1) \lVert f - f_k \rVert_\infty \ge 0$, và khi qua giới hạn, $\bar T f \ge 0$.

*Bước 4.* Mặt cầu là một không gian mêtric compact, nên $C_c(S^{n-1}) = C(S^{n-1})$. Theo @thm:rmk-riesz, có một độ đo Radon $S$ thỏa mãn $\bar T f = \int f \, dS$ với mọi $f \in C(S^{n-1})$. Với $f = h_L$, đây là @eq:mixv-area-measure. Khối lượng của nó là $\bar T(1) = nV(\bar K, B)$.

Tính duy nhất: cho $\mu$ là một độ đo Borel hữu hạn thỏa mãn @eq:mixv-area-measure. Mỗi tập mở của $S^{n-1}$ là một hợp đếm được của các tập compact, nên $\mu$ là một độ đo Radon theo @thm:rmk-regular. Các tích phân theo $\mu$ và theo $S$ bằng nhau trên $D$. Vì $|\int f \, d\mu - \int g \, d\mu| \le \mu(S^{n-1}) \lVert f - g \rVert_\infty$, chúng bằng nhau trên $C(S^{n-1})$, và tính duy nhất trong @thm:rmk-riesz cho $\mu = S$.

Phần 2: gọi $\mu$ là tổng trong @eq:mixv-polytope-measure. Theo @prop:mixv-facet-formula, $\int h_Q \, d\mu = nV(P_1, \dots, P_{n-1}, Q)$ với mọi đa diện lồi $Q$. Với một vật thể $L$, @thm:cbod-polytopes cho các đa diện lồi $Q_k \to L$. Khi đó $h_{Q_k} \to h_L$ đều trên $S^{n-1}$ theo @prop:cbod-metric, và các thể tích hỗn hợp hội tụ theo phần 5 của @thm:mixv-rules. Vậy $\mu$ có tính chất của phần 1, và $\mu = S(P_1, \dots, P_{n-1}, \cdot)$.

Phần 3: khối lượng đã được tìm ở Bước 4. Với $x \in \mathbb{R}^n$, vật thể $\{x\}$ có $h_{\{x\}}(u) = \langle x, u \rangle$. Theo phần 3 và phần 2 của @thm:mixv-rules, $V(\bar K, \{x\}) = V(\bar K, 0 \cdot \{0\}) = 0$. Vậy $\langle x, \int u \, dS(\bar K, u) \rangle = 0$ với mọi $x$.

Phần 4: theo phần 1 và phần 2 của @thm:mixv-rules, các độ đo ở vế phải thỏa mãn @eq:mixv-area-measure cho các vật thể ở vế trái. Tính duy nhất trong phần 1 cho các đẳng thức.

Phần 5: viết $S_k$ và $S$ cho các độ đo. Với $f \in D$, $\int f \, dS_k \to \int f \, dS$ theo phần 5 của @thm:mixv-rules. Các khối lượng $S_k(S^{n-1}) = nV(K_1^{(k)}, \dots, K_{n-1}^{(k)}, B)$ hội tụ, nên chúng không quá một số $M$ nào đó. Cho $f \in C(S^{n-1})$, $\varepsilon > 0$, và $g \in D$ với $\lVert f - g \rVert_\infty < \varepsilon$. Khi đó
$$ \Big| \int f \, dS_k - \int f \, dS \Big| \le \big( M + S(S^{n-1}) \big) \varepsilon + \Big| \int g \, dS_k - \int g \, dS \Big| , $$
và số hạng cuối dần tới $0$. Mỗi hàm liên tục trên $S^{n-1}$ đều bị chặn, nên đây là hội tụ yếu theo nghĩa của @def:rmk-weak-convergence.
:::

Phần 3 lại cho ta @prop:mixv-closed: với một đa diện lồi $P$ có điểm trong, @eq:mixv-polytope-measure cho $S_P = \sum_{u \in U(P)} |F(P, u)|_{n-1} \, \delta_u$.

## Độ đo của hình cầu

Hình cầu cần thêm một sự kiện: một độ đo trên mặt cầu không đổi dưới các phép quay là một bội của $\sigma$. Ở đây $O(n)$ là nhóm các ánh xạ tuyến tính $g$ của $\mathbb{R}^n$ có $|gx| = |x|$ với mọi $x$. Xem như một tập ma trận, nó đóng và bị chặn, nên nó là một nhóm compact. Với $g \in O(n)$ và $E \subseteq O(n)$, ta viết $gE$ và $Eg$ cho các tập gồm các tích $gk$ và $kg$ với $k \in E$. Phép nhân với $g$ là một phép đồng phôi của $O(n)$, nên $gE$ và $Eg$ là các tập Borel khi $E$ là tập Borel. N6 phát biểu sự tồn tại của độ đo Haar mà không chứng minh, nên ta xây dựng độ đo trên $O(n)$ mà ta cần.

::: lemma lem:mixv-rotation-measure (Độ đo bất biến trên các phép quay) {lean="none: Mathlib có haarMeasure, nhưng không có cách xây dựng này"}
Cho $n \ge 1$ và $G = O(n)$. Có đúng một độ đo xác suất Borel $\nu$ trên $G$ thỏa mãn $\nu(gE) = \nu(E)$ với mọi $g \in G$ và mọi tập Borel $E \subseteq G$. Độ đo này cũng thỏa mãn $\nu(Eg) = \nu(E)$.
:::

::: proof
*Sự tồn tại.* Đồng nhất các ma trận thực $n \times n$ với $\mathbb{R}^{n^2}$, có chuẩn Euclid $|X|_F$, căn bậc hai của tổng bình phương các phần tử. Gọi $D$ là hình cầu đơn vị đóng của chuẩn này, và đặt $\gamma(A) = \operatorname{vol}(A \cap D) / \operatorname{vol}(D)$ với mỗi tập Borel $A \subseteq \mathbb{R}^{n^2}$. Khi đó $\gamma$ là một độ đo xác suất Borel.

Cho $g \in G$. Ánh xạ $X \mapsto gX$ tác động lên từng cột, nên nó là một ánh xạ tuyến tính của $\mathbb{R}^{n^2}$ có định thức $(\det g)^n = \pm 1$. Nó bảo toàn $|X|_F$, vì $|gx| = |x|$ với mỗi cột $x$, nên nó biến $D$ lên $D$. Theo @thm:cvar-linear, $\gamma(gA) = \operatorname{vol}(g(A \cap D)) / \operatorname{vol}(D) = \gamma(A)$ với mỗi tập Borel $A$.

Gọi $Z$ là tập các $X$ có $\det X = 0$. Với $k = 1, \dots, n$, gọi $Z_k$ là tập các $X$ mà $k - 1$ cột đầu độc lập và $k$ cột đầu phụ thuộc. Với $k = 1$, điều kiện thứ nhất luôn đúng, vì không có cột nào. Mỗi $Z_k$ là một tập Borel, vì $m$ cột đầu độc lập khi và chỉ khi định thức Gram của chúng khác $0$, và định thức này là một hàm liên tục của $X$. Nếu các cột của $X$ phụ thuộc, gọi $k$ là số nhỏ nhất sao cho $k$ cột đầu phụ thuộc. Khi đó $X \in Z_k$. Vậy $Z$ là hợp của $Z_1, \dots, Z_n$.

Cố định $k$ và mọi cột trừ cột $k$. Nếu $k - 1$ cột đầu phụ thuộc, thì không có cột $k$ nào cho một điểm của $Z_k$. Nếu không, cột $k$ phải nằm trong bao tuyến tính của $k - 1$ cột đầu, một không gian con tuyến tính có số chiều $k - 1 < n$. Không gian con này nằm trong một siêu phẳng, và một phép quay mang siêu phẳng đó lên $\{x_n = 0\}$, nên nó là một tập có độ đo không của $\mathbb{R}^n$ theo @thm:cvar-linear. Bây giờ @thm:fub-tonelli, với cột $k$ là một thừa số và các cột còn lại là thừa số thứ hai, cho $\operatorname{vol}(Z_k) = 0$. Do đó $\operatorname{vol}(Z) = 0$ và $\gamma(Z) = 0$.

Với $X \notin Z$, các cột lập thành một cơ sở. Quá trình Gram-Schmidt cho $X = Q(X) R(X)$ với $Q(X) \in G$ và $R(X)$ là ma trận tam giác trên có đường chéo dương. Phân tích này là duy nhất. Thật vậy, nếu $QR = Q'R'$, thì $Q'^{-1} Q = R' R^{-1}$ là ma trận trực giao và tam giác trên có đường chéo dương. Các cột của nó trực chuẩn, và quy nạp theo $j$ cho thấy cột $j$ là $e_j$. Vậy $Q = Q'$ và $R = R'$. Các công thức của quá trình này cho thấy $Q$ liên tục trên tập mở $\mathbb{R}^{n^2} \setminus Z$. Đặt $Q(X) = I$ với $X \in Z$. Khi đó $Q$ là một ánh xạ Borel.

Với $X \notin Z$ ta có $gX \notin Z$ và $gX = (g Q(X)) R(X)$, nên $Q(gX) = g Q(X)$ theo tính duy nhất. Đặt $\nu(E) = \gamma(Q^{-1}(E))$ với mỗi tập Borel $E \subseteq G$. Đây là một độ đo xác suất Borel trên $G$. Với $X \notin Z$, ta có $Q(X) \in gE$ khi và chỉ khi $Q(g^{-1} X) = g^{-1} Q(X) \in E$, nghĩa là $X \in g Q^{-1}(E)$. Vậy $Q^{-1}(gE)$ và $g Q^{-1}(E)$ chỉ khác nhau bên trong $Z$, và $\nu(gE) = \gamma(g Q^{-1}(E)) = \gamma(Q^{-1}(E)) = \nu(E)$.

*Một phép so sánh.* Cho $\mu$ và $\lambda$ là các độ đo xác suất Borel trên $G$ với $\mu(gE) = \mu(E)$ và $\lambda(Eg) = \lambda(E)$ với mọi $g$ và $E$. Ta chứng minh $\mu = \lambda$. Cố định $f \in C(G)$. Ánh xạ $(g, h) \mapsto f(gh)$ liên tục và bị chặn trên $G \times G$. Vì $G$ là một không gian mêtric compact, các tập Borel của $G \times G$ được sinh bởi các tích của các tập Borel, và @thm:fub-fubini áp dụng được. Ảnh của $\mu$ qua $h \mapsto gh$ là $\mu$, nên $\int f(gh) \, d\mu(h) = \int f \, d\mu$ với mỗi $g$. Tương tự, $\int f(gh) \, d\lambda(g) = \int f \, d\lambda$ với mỗi $h$. Vậy
$$ \int f \, d\mu = \int_G \int_G f(gh) \, d\mu(h) \, d\lambda(g) = \int_G \int_G f(gh) \, d\lambda(g) \, d\mu(h) = \int f \, d\lambda . $$
Cả hai độ đo đều là độ đo Radon theo @thm:rmk-regular, nên $\mu = \lambda$ theo tính duy nhất trong @thm:rmk-riesz.

*Tính bất biến phải.* Với một tập Borel $E$, gọi $E^{-1}$ là tập các nghịch đảo của các phần tử của nó, và đặt $\tilde\nu(E) = \nu(E^{-1})$. Phép lấy nghịch đảo là một phép đồng phôi của $G$, nên $\tilde\nu$ là một độ đo xác suất Borel. Nó thỏa mãn $\tilde\nu(Eg) = \nu(g^{-1} E^{-1}) = \nu(E^{-1}) = \tilde\nu(E)$. Phép so sánh với $\mu = \nu$ và $\lambda = \tilde\nu$ cho $\nu = \tilde\nu$. Vậy $\nu(Eg) = \tilde\nu(Eg) = \tilde\nu(E) = \nu(E)$.

*Tính duy nhất.* Cho $\mu$ là một độ đo xác suất Borel trên $G$ thỏa mãn $\mu(gE) = \mu(E)$ với mọi $g$ và $E$. Phép so sánh với $\lambda = \nu$ cho $\mu = \nu$.
:::

::: lemma lem:mixv-invariant-measure (Các độ đo bất biến trên mặt cầu) {lean="none: Mathlib không có phát biểu này"}
Cho $n \ge 2$, và cho $\mu$ là một độ đo Borel hữu hạn trên $S^{n-1}$ thỏa mãn $\mu(gA) = \mu(A)$ với mọi $g \in O(n)$ và mọi tập Borel $A$. Khi đó $\mu = \dfrac{\mu(S^{n-1})}{n \kappa_n} \, \sigma$.
:::

::: proof
Gọi $\nu$ là độ đo của @lem:mixv-rotation-measure trên $G = O(n)$. Cố định $f \in C(S^{n-1})$. Với mỗi $g \in G$, tính bất biến của $\mu$ cho $\int f(g^{-1} u) \, d\mu(u) = \int f \, d\mu$.

Ánh xạ $(g, u) \mapsto f(g^{-1} u)$ liên tục và bị chặn trên $G \times S^{n-1}$. Cả hai thừa số đều là không gian mêtric compact, nên các tập Borel của tích được sinh bởi các tích của các tập Borel, và @thm:fub-fubini áp dụng được:
$$ \int f \, d\mu = \int_{S^{n-1}} F \, d\mu , \qquad F(u) = \int_G f(g^{-1} u) \, d\nu(g) . $$
Hàm $F$ là hằng. Thật vậy, với $k \in G$ ta có $F(ku) = \int f((k^{-1} g)^{-1} u) \, d\nu(g) = F(u)$, vì $\nu$ không đổi qua $g \mapsto k^{-1} g$. Mỗi vectơ đơn vị bằng $k e_1$ với một $k \in G$ nào đó: hãy bổ sung nó thành một cơ sở trực chuẩn. Vậy $\int f \, d\mu = F(e_1) \mu(S^{n-1})$.

Theo @thm:cvar-polar, độ đo $\sigma$ thỏa mãn cùng giả thiết, và $\sigma(S^{n-1}) = n\kappa_n$ theo @prop:cvar-sphere-area. Mệnh đề đó viết $\omega_n$ cho thể tích $\kappa_n$ của $B$, còn Chương 2 viết $\omega_n$ cho $n\kappa_n$. Vậy $\int f \, d\mu = \frac{\mu(S^{n-1})}{n \kappa_n} \int f \, d\sigma$ với mọi $f \in C(S^{n-1})$. Cả hai độ đo đều là độ đo Radon theo @thm:rmk-regular, và tính duy nhất trong @thm:rmk-riesz cho khẳng định.
:::

::: proposition prop:mixv-ball-measure (Độ đo của hình cầu) {lean="none: Mathlib không có thể tích hỗn hợp"}
Ta có $S_B = \sigma$. Do đó, với mọi vật thể lồi $L$,
$$ n V(B, \dots, B, L) = \int_{S^{n-1}} h_L \, d\sigma = \frac{n \kappa_n}{2} \, w(L) . $$ {#eq:mixv-ball-measure}
:::

::: proof
Cho $g \in O(n)$ và cho $L$ là một vật thể lồi. Vì $\langle gx, u \rangle = \langle x, g^{-1} u \rangle$, ta có $h_{gL}(u) = h_L(g^{-1} u)$. Phần 4 của @thm:mixv-rules và $gB = B$ cho $nV(B, \dots, B, gL) = nV(B, \dots, B, L)$. Đặt $\mu(A) = S_B(gA)$. Khi đó
$$ \int h_L \, d\mu = \int h_L(g^{-1} u) \, dS_B(u) = \int h_{gL} \, dS_B = nV(B, \dots, B, L) , $$
nên $\mu = S_B$ theo tính duy nhất trong @thm:mixv-area-measure. Theo @lem:mixv-invariant-measure, $S_B$ là một bội của $\sigma$. Khối lượng của nó là $nV(B, \dots, B) = n \operatorname{vol}(B) = n \kappa_n$ theo phần 3 của @prop:mixv-alternating, và đây cũng là khối lượng của $\sigma$. Vậy $S_B = \sigma$. Đẳng thức cuối trong @eq:mixv-ball-measure là @eq:cbod-mean-width với $\omega_n = n\kappa_n$.
:::

Với $n = 2$ và tam giác $T$ của @ex:mixv-triangle-measure, @eq:mixv-ball-measure nói rằng $\pi w(T) = 2V(B, T) = 2V(T, B) = \int h_B \, d\mu = 2 + 1 + \sqrt{5}$. Vậy bề rộng trung bình của $T$ bằng chu vi của nó chia cho $\pi$, như trong @sec:cbod-width.

::: check chk:mixv-area

1. Tìm $S_Q$ cho hình vuông $Q = [0, 1]^2$, và kiểm tra phần 3 của @thm:mixv-area-measure.
2. Dùng độ đo $\mu$ của @ex:mixv-triangle-measure để tìm $2V(T, [0, (0, 1)])$. Kiểm tra số này bằng một tổng đan dấu.
3. Cho $n = 2$ và $K = [0, (1, 0)]$. Tìm $S_K$, và giải thích vì sao $2V(K, L)$ là bề rộng của $L$ theo hướng $(0, 1)$.
:::
