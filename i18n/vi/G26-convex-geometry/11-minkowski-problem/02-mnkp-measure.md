---
title: "Độ đo diện tích mặt"
source: content/G26-convex-geometry/11-minkowski-problem/02-mnkp-measure.md
source_hash: "37104d1f"
translator: agent
reviewed_by: ""
---

## Độ đo này và các tính chất đầu tiên

Cho $n \ge 2$ và cho $K$ là một vật thể lồi trong $\mathbb{R}^n$. Chương 6 gán cho $K$ độ đo $S_K = S(K, \dots, K, \cdot)$ trên $S^{n-1}$, độ đo diện tích hỗn hợp của $n - 1$ bản sao của $K$ (@def:mixv-area-measure). Theo phần 1 của @thm:mixv-area-measure, trong các độ đo Borel hữu hạn trên mặt cầu, chỉ có $S_K$ thỏa mãn
$$ n V(K[n-1], L) = \int_{S^{n-1}} h_L \, dS_K \quad \text{với mọi vật thể lồi } L , $$ {#eq:mnkp-defining}
và ta gọi $S_K$ là **độ đo diện tích mặt** của $K$. Với một đa diện lồi $P$ có điểm trong, phần 2 của cùng định lý đó cho
$$ S_P = \sum_{u \in U(P)} |F(P, u)|_{n-1} \, \delta_u , $$
tức là tại pháp tuyến của mỗi mặt tối đa có một khối lượng điểm, bằng diện tích của mặt đó. Với hình cầu đơn vị, $S_B = \sigma$, độ đo mặt của mặt cầu (@prop:mixv-ball-measure). Trong mặt phẳng, $S_K$ chuyển độ dài của biên sang các pháp tuyến: một đa giác có khối lượng $|e|$ tại pháp tuyến ngoài của mỗi cạnh $e$, như trong Mục 11.1.

Mệnh đề sau tập hợp các tính chất của $S_K$ mà bài toán Minkowski cần đến. Với một ánh xạ trực giao $g$ và một độ đo $\mu$ trên $S^{n-1}$, độ đo ảnh $g_* \mu$ là $A \mapsto \mu(g^{-1} A)$, nên $\int f \, d(g_* \mu) = \int f \circ g \, d\mu$. Với $v \in \mathbb{R}^n$ và một số thực $t$, ta viết $t_+ = \max(t, 0)$, còn $K | v^\perp$ là hình chiếu trực giao của $K$ lên $v^\perp$.

::: proposition prop:mnkp-area-measure (Các tính chất của độ đo diện tích mặt) {lean="none: Mathlib không có thể tích hỗn hợp và không có độ đo diện tích mặt"}
Cho $n \ge 2$ và cho $K$ là một vật thể lồi trong $\mathbb{R}^n$.

1. Tổng khối lượng là $S_K(S^{n-1}) = S(K)$, và $\operatorname{vol}(K) = \frac1n \int h_K \, dS_K$.
2. Trọng tâm bằng $0$: $\int_{S^{n-1}} u \, dS_K(u) = 0$.
3. Với mỗi vectơ đơn vị $v$,
   $$ \int_{S^{n-1}} |\langle u, v \rangle| \, dS_K(u) = 2 |K | v^\perp|_{n-1}, \qquad \int_{S^{n-1}} \langle u, v \rangle_+ \, dS_K(u) = |K | v^\perp|_{n-1} . $$ {#eq:mnkp-shadow}
4. $S_{K + x} = S_K$ với $x \in \mathbb{R}^n$, $S_{\lambda K} = \lambda^{n-1} S_K$ với $\lambda \ge 0$, và $S_{gK} = g_* S_K$ với mỗi ánh xạ trực giao $g$.
5. Nếu $K$ có điểm trong, thì $S_K(\{u : \langle u, v \rangle > 0\}) > 0$ với mỗi vectơ đơn vị $v$.
6. Nếu $\dim K = n - 1$ và $K \subseteq v^\perp + x$ với $|v| = 1$, thì $S_K = |K|_{n-1} (\delta_v + \delta_{-v})$. Nếu $\dim K \le n - 2$, thì $S_K = 0$.
7. Vậy $K$ có điểm trong khi và chỉ khi $S_K$ không tập trung trên một mặt cầu con lớn $S^{n-1} \cap v^\perp$ nào.
:::

Ta nói độ đo $\mu$ tập trung trên một tập $E$ nếu $\mu(S^{n-1} \setminus E) = 0$.

::: proof
*Phần 1.* Theo phần 3 của @thm:mixv-area-measure, khối lượng bằng $nV(K[n-1], B)$, và số này là $S(K)$ theo @def:isym-surface-area. Đặt $L = K$ trong @eq:mnkp-defining; khi đó $nV(K, \dots, K) = n \operatorname{vol}(K)$ theo @thm:mixv-rules.

*Phần 2.* Đây là phần 3 của @thm:mixv-area-measure.

*Phần 3.* Công thức thứ nhất là @eq:mixv-cauchy. Vì $t_+ = \frac12 (|t| + t)$, công thức thứ hai suy ra từ công thức thứ nhất và phần 2.

*Phần 4.* Theo @thm:mixv-rules (phần 3), $nV((K + x)[n-1], L) = nV(K[n-1], L)$ với mọi vật thể $L$. Vậy $S_K$ thỏa mãn @eq:mnkp-defining cho vật thể $K + x$, và tính duy nhất trong @thm:mixv-area-measure cho $S_{K + x} = S_K$. Theo phần 2 của @thm:mixv-rules, $V(\lambda K[n-1], L) = \lambda^{n-1} V(K[n-1], L)$, nên $\lambda^{n-1} S_K$ thỏa mãn @eq:mnkp-defining cho $\lambda K$. Với một ánh xạ trực giao $g$, ta có $h_{g^{-1} L}(u) = \sup_{x \in L} \langle g^{-1} x, u \rangle = h_L(g u)$. Theo phần 4 của @thm:mixv-rules, trong đó $|\det g| = 1$,
$$ n V(gK[n-1], L) = n V(K[n-1], g^{-1} L) = \int h_L(g u) \, dS_K(u) = \int h_L \, d(g_* S_K) , $$
và tính duy nhất cho $S_{gK} = g_* S_K$.

*Phần 5.* Gọi $x$ là một điểm trong, và chọn $r > 0$ sao cho $x + rB \subseteq K$. Khi đó $K | v^\perp$ chứa một hình cầu bán kính $r$ trong $v^\perp$, nên $|K | v^\perp|_{n-1} > 0$. Theo @eq:mnkp-shadow, $\int \langle u, v \rangle_+ \, dS_K(u) > 0$. Hàm dưới dấu tích phân bằng $0$ ở ngoài nửa mở $\{\langle u, v \rangle > 0\}$, nên nửa này có độ đo dương.

*Phần 6.* Khẳng định thứ nhất là @prop:mixv-flat. Nếu $\dim K \le n - 2$, thì $S(K) = 0$ theo @def:isym-surface-area, nên độ đo $S_K$ có khối lượng $0$ theo phần 1.

*Phần 7.* Nếu $K$ có điểm trong và $v$ là một vectơ đơn vị, thì theo phần 5, tập $\{\langle u, v \rangle > 0\}$ nằm ngoài $v^\perp$ và có khối lượng dương. Nếu $\dim K = n - 1$, thì $S_K$ tập trung trên $\{v, -v\}$, và tập này nằm trong $w^\perp$ với mỗi vectơ đơn vị $w \perp v$. Nếu $\dim K \le n - 2$, thì $S_K = 0$ tập trung trên mọi tập.
:::

Phần 2 và phần 7 là hai điều kiện cần của bài toán Minkowski. Khi trọng tâm bằng $0$, một độ đo không tập trung trên một mặt cầu con lớn nào thì cũng không tập trung trên một nửa mặt cầu đóng nào. Thật vậy, nếu $\mu$ tập trung trên $\{\langle u, v \rangle \ge 0\}$, thì $0 = \int \langle u, v \rangle \, d\mu \ge 0$ buộc $\langle u, v \rangle = 0$ hầu khắp nơi theo $\mu$, nên $\mu$ tập trung trên $v^\perp$. Với một tập hữu hạn các pháp tuyến $u_i$ có khối lượng $a_i > 0$, hai điều kiện này nói rằng $\sum_i a_i u_i = 0$ và các $u_i$ không cùng nằm trong một nửa mặt cầu đóng.

## Các độ đo như những giới hạn

Độ đo của một vật thể cong là giới hạn của các độ đo của các đa diện lồi. Theo phần 5 của @thm:mixv-area-measure, nếu $K_k \to K$ theo mêtric Hausdorff, thì $S_{K_k} \to S_K$ yếu: $\int f \, dS_{K_k} \to \int f \, dS_K$ với mọi hàm liên tục $f$ trên mặt cầu (@def:rmk-weak-convergence).

Vậy các đa diện lồi hội tụ tới một vật thể cho ta độ đo của vật thể đó. Lấy các đa diện lồi $P_k \to K$ mà ta viết được độ đo của chúng, rồi tìm một độ đo $\mu$ thỏa mãn $\int f \, dS_{P_k} \to \int f \, d\mu$ với mọi hàm liên tục $f$. Khi đó $\int f \, dS_K = \int f \, d\mu$ với mọi $f$, và một độ đo Borel hữu hạn trên mặt cầu được xác định bởi các tích phân của các hàm liên tục theo nó (@thm:rmk-riesz, @thm:rmk-regular). Vậy $S_K = \mu$. @exr:mnkp-three-bodies dùng các lăng trụ theo cách này cho một hình trụ, và hỏi thêm về một hộp và một nửa hình cầu. Mục 11.8 cho mật độ trong trường hợp vật thể trơn: đó là nghịch đảo của độ cong Gauss.

::: pitfall pit:mnkp-area-not-additive (Độ đo này không cộng tính)
Với hai vật thể $K$ và $L$, độ đo $S_{K + L}$ nói chung không bằng $S_K + S_L$. Theo phần 4 của @thm:mixv-area-measure, $S_{K + L}$ là tổng của $2^{n-1}$ độ đo diện tích hỗn hợp, và chỉ trong mặt phẳng, khi $n - 1 = 1$, nó mới rút về $S_K + S_L$. Trong $\mathbb{R}^3$, một hình vuông $Q$ trong mặt phẳng $x_3 = 0$ có $S_Q = |Q|(\delta_{e_3} + \delta_{-e_3})$ và một đoạn thẳng $I$ dọc theo $e_3$ có $S_I = 0$, nhưng hộp $Q + I$ còn thêm bốn mặt tối đa nữa. @exr:mnkp-plane-sum xét trường hợp mặt phẳng.
:::

## Điều mà độ đo không thấy

Độ đo $S_K$ không đổi qua các phép tịnh tiến. Phần 4 còn cho biết: qua các phép quay, nó thay đổi theo đúng cách của vật thể. Vậy nhiều nhất nó chỉ có thể xác định vật thể sai khác một phép tịnh tiến, và Mục 11.3 chứng minh rằng nó làm được điều đó cho các vật thể có điểm trong. Với các vật thể dẹt, nó xác định được rất ít: theo phần 6, một hình vuông và một hình tròn có cùng diện tích trong một mặt phẳng của $\mathbb{R}^3$ có cùng độ đo. Hình tròn bán kính $1$ có $S_D = \pi(\delta_{e_3} + \delta_{-e_3})$, và hình vuông cạnh $\sqrt\pi$ trong cùng mặt phẳng đó cũng vậy.

::: check chk:mnkp-measure

1. Tìm $S_P$ cho hình vuông đơn vị $[0, 1]^2$ và kiểm tra các phần từ 1 đến 3 cho nó với $v = (1, 1)/\sqrt2$.
2. Cho $K$ là một vật thể lồi trong $\mathbb{R}^3$ có $S_K(\{u_3 > 0\}) = 0$. Bạn nói được gì về $K$?
3. Dùng phần 4 để tìm $S_{2B + e_1}$ trong $\mathbb{R}^3$.
:::
