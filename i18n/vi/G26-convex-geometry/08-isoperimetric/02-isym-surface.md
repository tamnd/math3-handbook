---
title: "Diện tích mặt"
source: content/G26-convex-geometry/08-isoperimetric/02-isym-surface.md
source_hash: "a7e5f448"
translator: agent
reviewed_by: ""
---

Trong chương này, $\operatorname{vol}$ là độ đo Lebesgue trên $\mathbb{R}^n$, $B$ là hình cầu đơn vị đóng, $\kappa_n = \operatorname{vol}(B)$, và $|A|_{n-1}$ là thể tích $(n-1)$ chiều của một tập $A$ nằm trong một siêu phẳng, như ở Chương 6. Chương 6 định nghĩa diện tích mặt của một vật thể lồi bằng một thể tích hỗn hợp. Mục này chứng minh rằng số đó là giới hạn của diện tích mặt của các đa diện lồi, là dung lượng Minkowski, và, sai khác một hằng số, là độ đo Hausdorff của biên.

## Định nghĩa

::: definition def:isym-surface-area (Diện tích mặt của vật thể lồi) {lean="none: Mathlib không có thể tích hỗn hợp và không có diện tích mặt của vật thể lồi"}
Cho $n \ge 2$ và cho $K$ là một vật thể lồi trong $\mathbb{R}^n$. **Diện tích mặt của vật thể lồi** $K$ là
$$ S(K) = n V(K[n-1], B) = n W_1(K) . $$
Đây là số $S(K)$ của @def:mixv-quermassintegral, nên sách dùng một số chứ không phải hai. Nếu $\dim K = n - 1$, thì $S(K) = 2 |K|_{n-1}$ theo @prop:mixv-flat, vì cả hai mặt của vật thể dẹt đều được tính. Nếu $\dim K \le n - 2$, thì $S(K) = 0$.
:::

Khẳng định cuối suy ra từ @prop:mixv-positive. Thể tích hỗn hợp $V(K, \dots, K, B)$ chỉ dương nếu $K$ chứa $n - 1$ đoạn thẳng có các hướng độc lập tuyến tính, và một vật thể có số chiều không quá $n - 2$ không chứa các đoạn thẳng như vậy. Trong mặt phẳng, $S(K)$ là chu vi: theo @eq:mixv-ball-measure và @eq:cbod-perimeter, $S(K) = 2V(K, B) = \pi w(K) = \operatorname{per}(K)$. Một đoạn thẳng có độ dài $a$ trong mặt phẳng có $S = 2a$, và hình vuông đơn vị có $S = 4$.

## Độ đo Hausdorff trên một siêu phẳng

Ta so sánh $S(K)$ với độ đo Hausdorff $\mathcal{H}^{n-1}$ của @def:haus-measure. Theo phần 2 của @prop:haus-lebesgue-line, $\mathcal{H}^{m} = c_m m_m$ trên các tập Borel của $\mathbb{R}^m$, với hằng số $c_m = \mathcal{H}^m((0, 1]^m)$. Tập sách N6 viết $\kappa_m$ cho hằng số này. Ta viết $c_m$, vì ở đây $\kappa_m$ là thể tích của hình cầu đơn vị. Ta không cần giá trị của $c_m$, và $c_1 = 1$ theo phần 1 của @prop:haus-lebesgue-line.

::: lemma lem:isym-hyperplane (Độ đo Hausdorff trên một siêu phẳng) {lean="none: Mathlib có hausdorffMeasure_pi_real, đẳng thức giữa độ đo Hausdorff và thể tích trên các hàm từ một kiểu hữu hạn vào tập số thực với khoảng cách theo tọa độ lớn nhất, và không có dạng cho một siêu phẳng"}
Cho $E$ là một siêu phẳng afin trong $\mathbb{R}^n$, $n \ge 2$, và cho $A \subseteq E$ là một tập Borel. Khi đó $\mathcal{H}^{n-1}(A) = c_{n-1} |A|_{n-1}$.
:::

::: proof
Chọn một phép đẳng cự $\varphi$ từ $\mathbb{R}^{n-1}$ lên $E$. Khi đó $|A|_{n-1} = m_{n-1}(\varphi^{-1}(A))$, và $\varphi^{-1}(A)$ là một tập Borel. Trong @def:haus-measure, giá trị của $A$ không đổi nếu ta phủ $A$ bằng các tập con của $E$ thay cho các tập con của $\mathbb{R}^n$, vì đường kính của $U \cap E$ không quá đường kính của $U$. Vậy @prop:haus-lipschitz cho phép đẳng cự $\varphi$ cho $\mathcal{H}^{n-1}(A) = \mathcal{H}^{n-1}(\varphi^{-1}(A))$, và phần 2 của @prop:haus-lebesgue-line trong $\mathbb{R}^{n-1}$ cho giá trị $c_{n-1} m_{n-1}(\varphi^{-1}(A))$.
:::

Nói riêng, mỗi tập con của một không gian con afin có số chiều không quá $n - 2$ có độ đo $\mathcal{H}^{n-1}$ bằng $0$. Thật vậy, tập đó nằm trong một siêu phẳng $E$, trong một tập Borel có độ đo $0$ ở đó.

## Bốn cách nhìn diện tích mặt

Điểm $p_C(z)$ của một tập lồi đóng $C$ gần $z$ nhất là duy nhất theo @prop:cvxh-nearest. Để chứng minh kết quả dưới đây, ta cần thêm hai tính chất của nó.

::: lemma lem:isym-nearest (Ánh xạ điểm gần nhất) {lean="none: Mathlib chỉ có phép chiếu trực giao lên một tập lồi đóng qua exists_norm_eq_iInf_of_complete_convex, và không có bổ đề này"}
Cho $C \subseteq D$ là các vật thể lồi trong $\mathbb{R}^n$.

1. $|p_C(x) - p_C(y)| \le |x - y|$ với mọi $x, y \in \mathbb{R}^n$.
2. $\partial C \subseteq p_C(\partial D)$.
:::

::: proof

1. Đặt $p = p_C(x)$ và $q = p_C(y)$. Theo @prop:cvxh-nearest, $\langle x - p, q - p \rangle \le 0$ và $\langle y - q, p - q \rangle \le 0$. Tổng của hai số này là $\langle (x - y) - (p - q), q - p \rangle = |p - q|^2 - \langle x - y, p - q \rangle$. Vậy $|p - q|^2 \le \langle x - y, p - q \rangle \le |x - y| \, |p - q|$.
2. Cho $y \in \partial C$. Theo phần 1 của @thm:cvxh-support, có một vectơ đơn vị $u$ với $\langle z - y, u \rangle \le 0$ với mọi $z \in C$. Với $t \ge 0$ và $z \in C$ ta được $\langle (y + tu) - y, z - y \rangle = t \langle u, z - y \rangle \le 0$, nên $p_C(y + tu) = y$ theo @prop:cvxh-nearest. Tập các $t \ge 0$ có $y + tu \in D$ là tập compact và chứa $0$, vì $y \in C \subseteq D$. Gọi $t^*$ là phần tử lớn nhất của nó. Khi đó $y + t^* u \in D$, và $y + tu \notin D$ với $t > t^*$. Vậy $y + t^* u \in \partial D$, và ảnh của nó là $y$.
:::

::: proposition prop:isym-surface-area (Diện tích mặt của vật thể lồi) {lean="none: Mathlib không có thể tích hỗn hợp và không có diện tích mặt của vật thể lồi"}
Cho $n \ge 2$, và cho $K$ và $L$ là các vật thể lồi trong $\mathbb{R}^n$.

1. Nếu $K_k \to K$ theo $d_H$, thì $S(K_k) \to S(K)$. Với một đa diện lồi $P$ có điểm trong, $S(P)$ là tổng các diện tích $|F|_{n-1}$ của các mặt tối đa $F$ của $P$.
2. $S(K) = \lim_{s \downarrow 0} \big( \operatorname{vol}(K + sB) - \operatorname{vol}(K) \big)/s = \mathcal{M}(K)$, dung lượng Minkowski của @def:brmk-content.
3. Nếu $K$ có điểm trong, thì $\mathcal{H}^{n-1}(\partial K) = c_{n-1} S(K)$. Nếu $\dim K = n - 1$, thì $\partial K = K$ và $\mathcal{H}^{n-1}(K) = c_{n-1} |K|_{n-1} = c_{n-1} S(K)/2$. Nếu $\dim K \le n - 2$, thì $\mathcal{H}^{n-1}(K) = S(K) = 0$.
4. Nếu $K \subseteq L$, thì $S(K) \le S(L)$.
5. $S(gK + x) = S(K)$ với mỗi $g \in O(n)$ và $x \in \mathbb{R}^n$, và $S(\lambda K) = \lambda^{n-1} S(K)$ với $\lambda \ge 0$.
:::

::: proof
Phần 5 suy ra từ các phần 2, 3 và 4 của @thm:mixv-rules, vì $gB = B$ và $|\det g| = 1$. Phần 1 suy ra từ phần 5 của @thm:mixv-rules, và công thức cho $P$ là @lem:mixv-first-variation với $Q = B$, vì $h_B(u) = 1$ với các vectơ đơn vị $u$.

Phần 2. Theo @thm:mixv-steiner, $\operatorname{vol}(K + sB) - \operatorname{vol}(K) = \sum_{j=1}^n \binom{n}{j} W_j(K) s^j$. Chia cho $s$ và cho $s \downarrow 0$: thương dần tới $n W_1(K) = S(K)$. Giới hạn tồn tại, nên nó là giới hạn dưới trong @def:brmk-content. Đây là dung lượng ngoài. Với một vật thể dẹt, $\operatorname{vol}(K) = 0$, và giới hạn $2|K|_{n-1}$ tính cả hai mặt.

Phần 4. Theo các phần 1 và 6 của @thm:mixv-rules, ta có thể thay lần lượt từng bản sao của $K$ trong $V(K, \dots, K, B)$ bằng $L$, và giá trị không giảm ở mỗi bước.

Phần 3, đa diện lồi. Cho $P$ là một đa diện lồi có điểm trong. Theo phần 1 của @thm:pltp-facets, $P$ là tập các $x$ có $\langle x, u_F \rangle \le h_P(u_F)$ với mọi mặt tối đa $F$. Một điểm của $P$ tại đó mọi bất đẳng thức trong hữu hạn bất đẳng thức này đều ngặt là một điểm trong. Vậy mỗi $x \in \partial P$ nằm trong một mặt tối đa. Ngược lại, một điểm $x \in F$ không phải là điểm trong, vì $x + \varepsilon u_F \notin P$ với $\varepsilon > 0$. Vậy $\partial P$ là hợp của các mặt tối đa. Hai mặt tối đa khác nhau nằm trong hai siêu phẳng khác nhau, nên giao của chúng nằm trong một không gian con afin có số chiều không quá $n - 2$ và có độ đo $\mathcal{H}^{n-1}$ bằng $0$. Theo @thm:haus-properties, $\mathcal{H}^{n-1}$ là một độ đo trên các tập Borel. Vậy @lem:isym-hyperplane và phần 1 cho
$$ \mathcal{H}^{n-1}(\partial P) = \sum_F \mathcal{H}^{n-1}(F) = c_{n-1} \sum_F |F|_{n-1} = c_{n-1} S(P) . $$

Phần 3, tính đơn điệu. Cho $C \subseteq D$ là các vật thể lồi. Theo @lem:isym-nearest và @prop:haus-lipschitz với hằng số $1$,
$$ \mathcal{H}^{n-1}(\partial C) \le \mathcal{H}^{n-1}(p_C(\partial D)) \le \mathcal{H}^{n-1}(\partial D) . $$

Phần 3, vật thể có điểm trong. Cả hai vế không đổi qua các phép tịnh tiến, theo phần 5 và @prop:haus-scaling. Vậy cho $0$ là một điểm trong của $K$. Cho $\varepsilon > 0$. Phần 2 của @thm:cbod-polytopes cho một đa diện lồi $P$ với $P \subseteq K \subseteq (1 + \varepsilon) P$. Khi đó $P$ có điểm trong, và $\partial ((1 + \varepsilon) P) = (1 + \varepsilon) \partial P$. Bước về tính đơn điệu và @prop:haus-scaling cho
$$ c_{n-1} S(P) \le \mathcal{H}^{n-1}(\partial K) \le (1 + \varepsilon)^{n-1} c_{n-1} S(P) . $$
Các phần 4 và 5 cho $S(P) \le S(K) \le (1 + \varepsilon)^{n-1} S(P)$. Vậy $\mathcal{H}^{n-1}(\partial K)$ và $c_{n-1} S(K)$ đều nằm giữa $c_{n-1} S(P)$ và $(1 + \varepsilon)^{n-1} c_{n-1} S(P)$. Thương của chúng nằm giữa $(1 + \varepsilon)^{-(n-1)}$ và $(1 + \varepsilon)^{n-1}$ với mỗi $\varepsilon > 0$, nên nó bằng $1$.

Phần 3, vật thể dẹt. Nếu $\dim K \le n - 1$, thì $K$ không có điểm trong, nên $\partial K = K$, và $K$ nằm trong một siêu phẳng $E$. Nếu $\dim K = n - 1$, @lem:isym-hyperplane cho $\mathcal{H}^{n-1}(K) = c_{n-1} |K|_{n-1}$, và @def:isym-surface-area cho $S(K) = 2|K|_{n-1}$. Nếu $\dim K \le n - 2$, thì $\mathcal{H}^{n-1}(K) = 0$ theo nhận xét sau @lem:isym-hyperplane, và $S(K) = 0$.
:::

Vậy với một vật thể có điểm trong, ba số trùng nhau: giới hạn của tổng diện tích các mặt tối đa của các đa diện lồi dần tới $K$, dung lượng Minkowski, và $\mathcal{H}^{n-1}(\partial K)/c_{n-1}$. Với một vật thể dẹt, độ đo Hausdorff tính vật thể một lần, còn $S(K)$ và dung lượng Minkowski tính nó hai lần. Chẳng hạn, hình vuông $[0, 1]^2 \times \{0\}$ trong $\mathbb{R}^3$ có $S = 2$, và hình lập phương đơn vị có $S = 6$.

## Các tập không lồi

Phần 4 không đúng với các tập không lồi. Cho $k \ge 1$ và $0 < \delta < 1$, và cho $A$ là cái lược trong hình vuông đơn vị $Q = [0, 1]^2$ gồm dải $[0, 1] \times [0, \delta]$ và $k$ răng $[\frac{2i}{2k}, \frac{2i+1}{2k}] \times [0, 1]$, $i = 0, \dots, k - 1$. Khi đó $A \subseteq Q$ là một đa giác. Biên của nó chứa $2k$ đoạn thẳng đứng $\{\frac{j}{2k}\} \times [\delta, 1]$, $j = 0, \dots, 2k - 1$, mỗi đoạn có độ dài $1 - \delta$. Các đoạn này rời nhau, nên @lem:isym-hyperplane với $c_1 = 1$ cho
$$ \mathcal{H}^1(\partial A) \ge 2k (1 - \delta) , $$
trong khi $\mathcal{H}^1(\partial Q) = 4$. Với $k = 3$ và $\delta = 0.1$, biên của $A$ dài hơn $5.4$. Trong mặt phẳng, biên của một đa giác không bao giờ ngắn hơn biên của bao lồi của nó (@exr:isym-nonconvex). Vậy trong các đa giác có cùng một bao lồi cho trước, chính bao lồi có biên ngắn nhất.

::: check chk:isym-surface

1. Tìm $S(K)$ của đoạn thẳng $[0, e_1]$ trong $\mathbb{R}^2$ và trong $\mathbb{R}^3$.
2. Tìm $\operatorname{vol}(K + sB)$ của hình vuông $K = [0, 1]^2 \times \{0\}$ trong $\mathbb{R}^3$, và đọc ra $S(K)$.
3. Vì sao $\partial P$ là hợp của các mặt tối đa chỉ khi đa diện lồi $P$ có điểm trong?
:::
