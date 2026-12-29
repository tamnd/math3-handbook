---
title: "Mêtric Hausdorff"
source: content/G26-convex-geometry/02-convex-bodies/04-cbod-metric.md
source_hash: "f30839e4"
translator: agent
reviewed_by: ""
---

## Khoảng cách là một giá trị lớn nhất tính từ các hàm tựa

N3 đo khoảng cách giữa hai tập compact khác rỗng $A$ và $C$ bằng @def:cmap-hausdorff-distance. Với $A_\varepsilon = \{ x : d(x, A) \le \varepsilon \}$, ta có $d_H(A, C) \le \varepsilon$ khi và chỉ khi $A \subseteq C_\varepsilon$ và $C \subseteq A_\varepsilon$ (@fig:cbod-hausdorff). N3 viết $\mathcal{K}(X)$ cho không gian mọi tập con compact khác rỗng của $X$, nên $\mathcal{K}^n$ là một tập con của $\mathcal{K}(\mathbb{R}^n)$. Với một tập compact $A$, mỗi điểm có một điểm gần nhất trong $A$, nên $A_\varepsilon = A + \varepsilon B$.

::: figure fig:cbod-hausdorff {fig=g26-cbod-hausdorff width=0.9}
Một hình tròn $K$ và một tam giác $L$ với $\varepsilon = d_H(K, L)$. Trái: $L$ nằm trong vật thể song song $K + \varepsilon B$, và chạm vào nó tại một đỉnh. Phải: $K$ nằm trong $L + \varepsilon B$.
:::

::: proposition prop:cbod-metric (Khoảng cách tính từ các hàm tựa) {lean="none: Mathlib có khoảng cách Hausdorff của các vật thể lồi dưới tên ConvexBody.hausdorffDist_coe, nhưng không có hàm tựa"}
Với các vật thể lồi $K$ và $L$,
$$ d_H(K, L) = \max_{u \in S^{n-1}} |h_K(u) - h_L(u)| . $$ {#eq:cbod-metric}
:::

::: proof
Cho $\varepsilon \ge 0$. Theo @prop:cbod-support-rules, bao hàm $K \subseteq L + \varepsilon B$ đúng khi và chỉ khi $h_K(x) \le h_L(x) + \varepsilon |x|$ với mọi $x$. Cả hai vế đều thuần nhất dương, nên điều này đúng khi và chỉ khi $h_K(u) - h_L(u) \le \varepsilon$ với mọi vectơ đơn vị $u$. Điều tương tự đúng khi đổi vai trò của $K$ và $L$. Vậy $d_H(K, L) \le \varepsilon$ khi và chỉ khi vế phải của @eq:cbod-metric không vượt quá $\varepsilon$, và hai số này bằng nhau.
:::

Vậy ánh xạ $K \mapsto h_K$, thu hẹp trên mặt cầu, là một phép đẳng cự từ $\mathcal{K}^n$ vào không gian các hàm liên tục trên $S^{n-1}$ với chuẩn max. Theo @prop:cbod-support-rules, nó giữ nguyên các tổng và các tích với $\lambda \ge 0$.

::: pitfall pit:cbod-metric-convex
Công thức không còn đúng với các tập không lồi. Trong $\mathbb{R}$, hai tập $A = \{-1, 1\}$ và $C = \{-1, 0, 1\}$ đều có hàm tựa $|x|$, nhưng $d_H(A, C) = d(0, A) = 1$.
:::

## Tính đầy đủ và các phép toán liên tục

::: proposition prop:cbod-complete (Không gian các vật thể là đầy đủ) {lean="none: Mathlib có mêtric trên ConvexBody nhưng không có tính đầy đủ của nó"}
Không gian $\mathcal{K}^n$ với $d_H$ là một không gian mêtric đầy đủ. Một giới hạn trong $\mathcal{K}(\mathbb{R}^n)$ của các vật thể lồi là một vật thể lồi.
:::

::: proof
Theo @prop:cmap-hausdorff-metric và @thm:cmap-hausdorff-complete, $\mathcal{K}(\mathbb{R}^n)$ là một không gian mêtric đầy đủ. Vậy chỉ cần chứng minh khẳng định thứ hai. Cho $K_j \to K$ với $K_j \in \mathcal{K}^n$, và cho $x, y \in K$ và $0 \le t \le 1$. Có các điểm $x_j, y_j \in K_j$ với $|x - x_j|$ và $|y - y_j|$ không quá $d_H(K, K_j)$. Điểm $z_j = (1 - t)x_j + t y_j$ nằm trong $K_j$, nên $z = (1 - t)x + ty$ thỏa
$$ d(z, K) \le |z - z_j| + d(z_j, K) \le 2 \, d_H(K_j, K) \to 0 . $$
Tập $K$ đóng, nên $z \in K$, và $K$ lồi.
:::

::: proposition prop:cbod-operations (Các phép toán liên tục) {lean="none: Mathlib không có các ước lượng này cho vật thể lồi"}
Cho các vật thể lồi $K, K', L, L'$, một số $\lambda \ge 0$ và một ma trận thực $A$ cỡ $m \times n$ với chuẩn toán tử $\|A\|$. Khi đó:

1. $d_H(K + L, K' + L') \le d_H(K, K') + d_H(L, L')$ và $d_H(\lambda K, \lambda K') = \lambda \, d_H(K, K')$.
2. $d_H(\operatorname{conv}(K \cup L), \operatorname{conv}(K' \cup L')) \le \max(d_H(K, K'), d_H(L, L'))$.
3. $d_H(AK, AK') \le \|A\| \, d_H(K, K')$. Nói riêng, phép chiếu lên các không gian con không làm tăng $d_H$.
:::

::: proof
Phần 1 suy ra từ @eq:cbod-metric, vì hàm tựa của một tổng là tổng các hàm tựa và $h_{\lambda K} = \lambda h_K$. Với phần 2, gọi $\varepsilon$ là vế phải. Khi đó $K \cup L \subseteq (K' \cup L') + \varepsilon B \subseteq \operatorname{conv}(K' \cup L') + \varepsilon B$. Tập cuối là tập lồi, nên nó chứa $\operatorname{conv}(K \cup L)$. Bao hàm kia chứng minh tương tự. Với phần 3, đặt $\varepsilon = d_H(K, K')$. Khi đó $AK \subseteq A(K' + \varepsilon B) = AK' + \varepsilon AB \subseteq AK' + \varepsilon \|A\| B$, và điều tương tự đúng khi đổi vai trò của $K$ và $K'$. Một phép chiếu trực giao có chuẩn không quá $1$.
:::

## Giao

Phép lấy giao không liên tục trên $\mathcal{K}^n$. Giao của hai vật thể có thể rỗng, và nó có thể nhảy.

::: example ex:cbod-crossing-segments (Hai đoạn thẳng cắt nhau)
Trong $\mathbb{R}^2$, cho $K = [-1, 1] \times \{0\}$ và cho $L_t$ là đoạn thẳng từ $(-1, -t)$ đến $(1, t)$. Mỗi điểm $(s, st)$ của $L_t$ cách $K$ một khoảng $|st| \le |t|$, và $(s, 0)$ cách $L_t$ không quá $|t|$. Vậy $d_H(L_t, K) \le |t|$, và $L_t \to K$ khi $t \to 0$. Với $t \ne 0$ ta có $K \cap L_t = \{0\}$, trong khi $K \cap K = K$. Vậy $K \cap L_t$ không dần tới $K \cap K$.
:::

::: proposition prop:cbod-intersection (Giao có điểm trong) {lean="none: Mathlib không có phát biểu này"}
Cho $K_j \to K$ và $L_j \to L$ trong $\mathcal{K}^n$, và giả sử $K \cap L$ có một điểm trong. Khi đó $K_j \cap L_j$ là một vật thể lồi với mọi $j$ đủ lớn, và $K_j \cap L_j \to K \cap L$.
:::

::: proof
Sau một phép tịnh tiến, $2\rho B \subseteq K \cap L$ với một $\rho > 0$ nào đó. Các dãy bị chặn, nên mọi tập đều nằm trong một hình cầu $RB$. Đặt $\delta_j = \max(d_H(K_j, K), d_H(L_j, L))$, và lấy $j$ đủ lớn để $\delta = \delta_j < \rho$.

Bước 1. Theo @eq:cbod-metric, $h_{K_j}(u) \ge h_K(u) - \delta \ge 2\rho - \delta \ge \rho$ với $u$ đơn vị. Theo @prop:cbod-support-rules, $\rho B \subseteq K_j$. Tương tự, $\rho B \subseteq L_j$. Vậy $K_j \cap L_j$ là một vật thể lồi.

Bước 2. Nếu $\delta = 0$, thì $K_j = K$ và $L_j = L$, và bao hàm ở cuối bước này đúng với bán kính $0$. Cho $\delta > 0$, $x \in K \cap L$ và $\lambda = \delta / (\rho + \delta)$. Vì $K \subseteq K_j + \delta B$, ta có thể viết $x = a + b$ với $a \in K_j$ và $|b| \le \delta$. Khi đó
$$ y = (1 - \lambda)x = (1 - \lambda) a + \lambda \Big( \frac{1 - \lambda}{\lambda} \, b \Big) , $$
và vectơ cuối có độ dài không quá $(\rho/\delta) \, \delta = \rho$. Vậy $y$ là một tổ hợp lồi của hai điểm của $K_j$, và $y \in K_j$. Tương tự, $y \in L_j$. Vì $|x - y| = \lambda |x| \le R\delta / \rho$, ta được $K \cap L \subseteq (K_j \cap L_j) + (R \delta_j / \rho) B$.

Bước 3. Cho $\varepsilon > 0$. Nếu $K_j \cap L_j \subseteq (K \cap L) + \varepsilon B$ sai với vô hạn chỉ số $j$, thì với các $j$ này có các điểm $y_j \in K_j \cap L_j$ sao cho $d(y_j, K \cap L) > \varepsilon$. Theo @thm:bolzano-weierstrass-rn, một dãy con hội tụ tới một điểm $y$. Từ $d(y_j, K) \le \delta_j$ ta được $y \in K$, và tương tự $y \in L$. Điều này mâu thuẫn với $d(y_j, K \cap L) > \varepsilon$ đối với các $y_j$ gần $y$. Vậy Bước 2 và Bước 3 cho $d_H(K_j \cap L_j, K \cap L) \to 0$.
:::

::: check chk:cbod-metric

1. Tìm $d_H([0, 1], [0, 2])$ trong $\mathbb{R}$ từ các hàm tựa.
2. Chứng minh rằng $d_H(K + M, L + M) = d_H(K, L)$ với các vật thể lồi $K$, $L$ và $M$.
3. Trong @ex:cbod-crossing-segments, $d_H(L_t, K)$ có bằng $|t|$ không?
:::
