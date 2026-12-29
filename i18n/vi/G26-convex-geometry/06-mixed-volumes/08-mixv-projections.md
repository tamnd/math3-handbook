---
title: "Các phép chiếu"
source: content/G26-convex-geometry/06-mixed-volumes/08-mixv-projections.md
source_hash: "8ae9e885"
translator: agent
reviewed_by: ""
---

Với một vectơ đơn vị $u$ và một tập $A$, gọi $A | u^\perp$ là hình chiếu trực giao của $A$ lên $u^\perp$, tức là bóng của $A$ theo hướng $u$. Tổng quát hơn, $A | E$ là hình chiếu lên một không gian con tuyến tính $E$. Mục này tìm diện tích mặt và mọi thể tích nội tại dưới dạng giá trị trung bình của thể tích các bóng.

## Công thức Cauchy

Hình lập phương đơn vị $Q$ trong $\mathbb{R}^3$ có bóng diện tích $1$ theo hướng $e_3$, bóng diện tích $\sqrt{2}$ theo hướng $(1, 1, 0)/\sqrt{2}$, và bóng là một hình lục giác đều diện tích $\sqrt{3}$ theo hướng $(1, 1, 1)/\sqrt{3}$ (@fig:mixv-shadow). Trong mỗi trường hợp, diện tích bằng $|u_1| + |u_2| + |u_3|$. Giá trị trung bình của $|u_i|$ trên mặt cầu là $1/2$, nên bóng trung bình là $3/2$, bằng một phần tư diện tích mặt $6$.

::: figure fig:mixv-shadow {fig=g26-mixv-shadow width=0.95}
Hình lập phương đơn vị và các bóng của nó trực giao với $e_3$, $(1, 1, 0)$ và $(1, 1, 1)$, cùng diện tích của chúng, tất cả vẽ cùng một tỉ lệ. Mũi tên trên hình lập phương là hướng $u$ của ánh sáng cho bóng cuối cùng.
:::

::: theorem thm:mixv-cauchy (Công thức Cauchy) {lean="none: Mathlib không có thể tích hỗn hợp"}
Cho $K$ là một vật thể lồi trong $\mathbb{R}^n$, $n \ge 2$.

1. Với mỗi vectơ đơn vị $u$,
   $$ |K | u^\perp|_{n-1} = n V(K, \dots, K, [0, u]) = \frac{1}{2} \int_{S^{n-1}} |\langle u, v \rangle| \, dS_K(v) . $$ {#eq:mixv-cauchy}
2. Với mỗi vectơ đơn vị $v$, $\int_{S^{n-1}} |\langle u, v \rangle| \, d\sigma(u) = 2\kappa_{n-1}$.
3. Bóng trung bình là
   $$ \frac{1}{n \kappa_n} \int_{S^{n-1}} |K | u^\perp|_{n-1} \, d\sigma(u) = \frac{\kappa_{n-1}}{n \kappa_n} \, S(K) . $$ {#eq:mixv-mean-shadow}
:::

::: proof
Phần 1. Sau một phép quay (@prop:cvar-rotation), cho $u = e_n$. Với $x' \in K | u^\perp$, đường thẳng $x' + \mathbb{R} u$ cắt $K$ theo một đoạn thẳng $\{x' + su : a \le s \le b\}$, và cắt $K + t[0, u]$ theo đoạn thẳng với $a \le s \le b + t$. Theo @thm:fub-tonelli,
$$ \operatorname{vol}(K + t[0, u]) = \operatorname{vol}(K) + t \, |K | u^\perp|_{n-1} . $$
Theo @eq:mixv-binomial, vế trái là $\sum_j \binom{n}{j} t^j V(K[n - j], [0, u][j])$. Các số hạng có $j \ge 2$ chứa hai đoạn thẳng song song, nên chúng bằng $0$ theo @prop:mixv-positive. Các hệ số của $t$ cho đẳng thức thứ nhất. Cho đẳng thức thứ hai, ta có $h_{[0, u]}(v) = \max(0, \langle u, v \rangle) = \frac{1}{2}(\langle u, v \rangle + |\langle u, v \rangle|)$. Lấy tích phân với @eq:mixv-area-measure, và dùng $\int v \, dS_K(v) = 0$ từ phần 3 của @thm:mixv-area-measure.

Phần 2. Đặt $K = B$ trong phần 1. Bóng của $B$ là hình cầu đơn vị của $u^\perp$, và $S_B = \sigma$ theo @prop:mixv-ball-measure. Vậy $\kappa_{n-1} = \frac{1}{2} \int |\langle v, w \rangle| \, d\sigma(w)$.

Phần 3. Hàm $(u, v) \mapsto |\langle u, v \rangle|$ liên tục và không âm. Lấy tích phân phần 1 theo $u$, và dùng @thm:fub-tonelli và phần 2. Kết quả là $\kappa_{n-1} S_K(S^{n-1}) = \kappa_{n-1} S(K)$.
:::

Với $n = 3$, hệ số là $\kappa_2/(3\kappa_3) = 1/4$. Với hình lập phương, @eq:mixv-cauchy có $S_Q$ với khối lượng $1$ tại mỗi điểm $\pm e_i$, và nó cho diện tích $|u_1| + |u_2| + |u_3|$ đã tìm ở trên. Chương trình của @fig:mixv-shadow kiểm tra ba bóng và giá trị trung bình $3/2$ bằng một công thức cầu phương trên mặt cầu. Hàm `MeanShadow` trong `examples/G26/mixed` nhận các mặt tối đa của một đa diện lồi, tính các bóng của nó bằng @eq:mixv-cauchy, và tìm giá trị trung bình của chúng bằng một công thức cầu phương. Với tứ diện đều có cạnh $1$, giá trị trung bình là $\sqrt{3}/4$, chính xác đến ba chữ số thập phân, bằng một phần tư diện tích mặt $\sqrt{3}$ của nó.

## Giá trị trung bình trên các không gian con

Cho $G = O(n)$ và cho $\nu$ là độ đo của @lem:mixv-rotation-measure. Đây là một độ đo xác suất, bất biến trái và bất biến phải. Ảnh của $\nu$ qua $g \mapsto g e_n$ không đổi dưới $O(n)$, nhờ tính bất biến trái. Theo @lem:mixv-invariant-measure, ảnh này là $\sigma/(n\kappa_n)$.

Cố định $j$ với $1 \le j \le n - 1$ và đặt $E_0 = \mathbb{R}^j \times \{0\}$. Các không gian con $g E_0$, $g \in G$, là mọi không gian con có số chiều $j$. Phép chiếu lên $gE_0$ là ma trận $g P_0 g^{-1}$, trong đó $P_0$ là phép chiếu lên $E_0$, nên nó phụ thuộc liên tục vào $g$. Nếu $K \subseteq RB$, thì $d_H(AK, A'K) \le R \lVert A - A' \rVert$ với các ma trận $A$ và $A'$. Theo @prop:mixv-intrinsic, $|K | gE_0|_j = V_j(K | gE_0)$, và $V_j$ liên tục theo phần 5 của @thm:mixv-rules. Vậy $g \mapsto |K | gE_0|_j$ liên tục, và giá trị trung bình
$$ M_j(K) = \int_G |K | gE_0|_j \, d\nu(g) $$
tồn tại. Tính duy nhất trong @lem:mixv-rotation-measure cho thấy $M_j(K)$ không phụ thuộc vào cách chọn độ đo. Tương tự, $u \mapsto V_i(K | u^\perp)$ liên tục trên $S^{n-1}$.

::: lemma lem:mixv-hyperplane-mean (Giá trị trung bình trên các siêu phẳng) {lean="none: Mathlib không có thể tích nội tại"}
Cho $K$ là một vật thể lồi trong $\mathbb{R}^n$, $n \ge 2$, và $0 \le i \le n - 1$. Khi đó
$$ \frac{1}{n \kappa_n} \int_{S^{n-1}} V_i(K | u^\perp) \, d\sigma(u) = \frac{(n - i) \, \kappa_{n-1} \kappa_{n-i}}{n \kappa_n \kappa_{n-1-i}} \, V_i(K) . $$
:::

::: proof
Cho $t \ge 0$. Phép chiếu là tuyến tính, nên $(K + tB) | u^\perp = K | u^\perp + t (B \cap u^\perp)$. Theo @thm:mixv-steiner trong $u^\perp$ và @prop:mixv-intrinsic,
$$ |(K + tB) | u^\perp|_{n-1} = \sum_{i=0}^{n-1} \kappa_{n-1-i} V_i(K | u^\perp) \, t^{n-1-i} . $$
Theo @thm:mixv-steiner, $\operatorname{vol}(L + sB) = \operatorname{vol}(L) + s S(L) + O(s^2)$. Với $L = K + tB$, điều này cho $S(K + tB) = p'(t)$, trong đó $p(t) = \operatorname{vol}(K + tB) = \sum_i \kappa_{n-i} V_i(K) t^{n-i}$. Bây giờ @eq:mixv-mean-shadow cho $K + tB$ có dạng
$$ \frac{1}{n \kappa_n} \sum_{i=0}^{n-1} \kappa_{n-1-i} \, t^{n-1-i} \int V_i(K | u^\perp) \, d\sigma(u) = \frac{\kappa_{n-1}}{n \kappa_n} \sum_{i=0}^{n-1} (n - i) \kappa_{n-i} V_i(K) \, t^{n-1-i} . $$
Cả hai vế là đa thức theo $t \ge 0$, và các hệ số của chúng bằng nhau.
:::

::: theorem thm:mixv-kubota (Công thức Kubota) {lean="none: Mathlib không có thể tích nội tại"}
Cho $K$ là một vật thể lồi trong $\mathbb{R}^n$ và $1 \le j \le n - 1$. Khi đó
$$ V_j(K) = \binom{n}{j} \frac{\kappa_n}{\kappa_j \kappa_{n-j}} \, M_j(K) . $$ {#eq:mixv-kubota}
:::

Công thức này là **công thức Kubota**. Với $j = n - 1$, nó là @eq:mixv-mean-shadow, vì $g E_0 = (g e_n)^\perp$. Với $j = 1$, bóng trên đường thẳng $\mathbb{R} u$ có độ dài $w_K(u)$, nên $M_1(K) = w(K)$, và @eq:mixv-kubota là @eq:mixv-first-intrinsic.

::: proof
Viết $c_{n,j}$ cho hệ số trong @eq:mixv-kubota, và dùng quy nạp theo $n \ge j$. Với $n = j$, mỗi $g$ biến $E_0$ lên chính nó, nên $M_j(K) = \operatorname{vol}(K) = V_j(K)$, và $c_{j,j} = 1$.

Cho $n > j$. Gọi $H$ là tập các $h \in G$ có $h e_n = e_n$. Đây là một nhóm con đóng. Với $h' \in O(n - 1)$, đặt $\varphi(h') = h' \oplus 1$, ánh xạ tác động như $h'$ trên $e_n^\perp = \mathbb{R}^{n-1} \times \{0\}$ và giữ nguyên $e_n$. Khi đó $\varphi$ là một đẳng cấu nhóm và một phép đồng phôi từ $O(n - 1)$ lên $H$. Gọi $\nu'$ là độ đo của @lem:mixv-rotation-measure trên $O(n - 1)$, và gọi $\nu_H(E) = \nu'(\varphi^{-1}(E))$ là ảnh của nó trên $H$. Đây là một độ đo xác suất trên $H$. Nó bất biến trái: với $k \in H$, ta có $\varphi^{-1}(kE) = \varphi^{-1}(k) \varphi^{-1}(E)$, nên $\nu_H(kE) = \nu_H(E)$. Đặt $f(g) = |K | gE_0|_j$. Theo @thm:fub-fubini và tính bất biến phải của $\nu$,
$$ M_j(K) = \int_H \int_G f(gh) \, d\nu(g) \, d\nu_H(h) = \int_G F(g) \, d\nu(g) , \qquad F(g) = \int_H f(gh) \, d\nu_H(h) . $$
Vì $hE_0 \subseteq e_n^\perp$ và $g$ bảo toàn thể tích, ta có $f(gh) = |L_g | hE_0|_j$ với $L_g = (g^{-1} K) | e_n^\perp$. Với $h = \varphi(h')$ và định nghĩa của $\nu_H$, ta có $F(g) = \int_{O(n-1)} |L_g | h'E_0|_j \, d\nu'(h')$. Đây là giá trị trung bình $M_j(L_g)$ trong không gian $e_n^\perp$ có số chiều $n - 1$, với độ đo $\nu'$ định nghĩa nó ở đó. Theo giả thiết quy nạp và tính bất biến của $V_j$ dưới $O(n)$,
$$ F(g) = \frac{V_j(L_g)}{c_{n-1,j}} = \frac{V_j(K | (g e_n)^\perp)}{c_{n-1,j}} . $$
Ảnh của $\nu$ qua $g \mapsto g e_n$ là $\sigma/(n\kappa_n)$, nên @lem:mixv-hyperplane-mean với $i = j$ cho
$$ M_j(K) = \frac{1}{c_{n-1,j}} \cdot \frac{(n - j) \kappa_{n-1} \kappa_{n-j}}{n \kappa_n \kappa_{n-1-j}} \, V_j(K) . $$
Cuối cùng, $c_{n-1,j} \cdot \frac{n \kappa_n \kappa_{n-1-j}}{(n - j) \kappa_{n-1} \kappa_{n-j}} = \binom{n-1}{j} \frac{n}{n - j} \cdot \frac{\kappa_n}{\kappa_j \kappa_{n-j}} = c_{n,j}$.
:::

Chứng minh cho thấy vì sao hai bước ngẫu nhiên cho giá trị trung bình bất biến. Lấy một siêu phẳng ngẫu nhiên $(g e_n)^\perp$, rồi lấy một không gian con ngẫu nhiên $ghE_0$ có số chiều $j$ nằm trong nó. Vì $\nu$ cũng bất biến phải, điều này giống như lấy một phần tử $g$ ngẫu nhiên.

::: check chk:mixv-projections

1. Tìm diện tích bóng của hộp $[0, a] \times [0, b] \times [0, c]$ theo hướng của một vectơ đơn vị $u$, và giá trị trung bình của nó trên mặt cầu.
2. Kiểm tra @eq:mixv-kubota với $j = 1$ và hình lập phương đơn vị trong $\mathbb{R}^3$ bằng @ex:mixv-cube.
3. Với một hình tròn $D$ bán kính $1$ nằm trong một mặt phẳng của $\mathbb{R}^3$, tìm diện tích trung bình của các bóng của nó bằng @eq:mixv-mean-shadow và @prop:mixv-flat.
:::
