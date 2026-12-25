---
title: "Lời giải"
source: content/C5-data-analysis/12-matrix-completion/solutions.md
source_hash: "b59a2add"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mcp-opening
1. $115008 - 57646 = 57362$ phần tử bị ẩn. Các phần tử quan sát được của một điểm ảnh như vậy đều bằng 0, nên trung bình cột của nó bằng 0, và các phần tử bị ẩn nhận đúng giá trị 0.
2. $5 (1797 + 64 - 5) = 9280$.
3. Người dùng chọn những bộ phim mà họ chấm điểm, và họ chọn những bộ phim mà họ đoán là sẽ thích. Vì vậy khả năng một phần tử được quan sát phụ thuộc vào giá trị của nó.
:::

::: answer chk:mcp-nuclear
1. $\operatorname{diag}(3, -4)$ có các giá trị kỳ dị 4 và 3, nên chuẩn hạt nhân bằng 7. Ma trận toàn số một là $2 u u^{\mathsf T}$ với $u = (1, 1) / \sqrt2$, nên nó có các giá trị kỳ dị 2 và 0, và chuẩn hạt nhân bằng 2.
2. Ở đây $U_r = V_r = e_1$, và $W$ phải bằng không ngoài phần tử $(2, 2)$. Vậy $e_1 e_1^{\mathsf T} + t \, e_2 e_2^{\mathsf T}$ với $0 < |t| \le 1$ thỏa mãn, chẳng hạn ma trận đơn vị.
3. $Z = x x^{\mathsf T}$ với $x = (1, 2)$, nên $\lVert Z \rVert_* = \lVert x \rVert^2 = 5$. Các nhân tử $U = V = x$ cho $\frac12 (5 + 5) = 5$.
:::

::: answer chk:mcp-svt
1. $\mathcal{D}_1(A) = \operatorname{diag}(2, 0)$ và $H_1(A) = \operatorname{diag}(3, 0)$.
2. Với $\lambda \ge \sigma_1 = \lVert A \rVert_2$.
3. Chứng minh viết $(A - Z) / \lambda$ dưới dạng $U_0 V_0^{\mathsf T} + W$ với $W$ trực giao với cả hai không gian của $Z$. Tập thứ hai cho biết ngay rằng một ma trận như vậy là một dưới gradient. Với tập thứ nhất, ta vẫn còn phải chứng minh $\lVert U_0 V_0^{\mathsf T} + W \rVert_2 \le 1$.
:::

::: answer chk:mcp-problem
1. Phép chiếu là $\frac12 (e_1 + e_2)(e_1 + e_2)^{\mathsf T}$, nên $\lVert P_{\mathcal U} e_1 \rVert^2 = \lVert P_{\mathcal U} e_2 \rVert^2 = \frac12$ và hai giá trị còn lại bằng 0. Độ kết hợp là $\frac41 \cdot \frac12 = 2$.
2. Theo cận hợp, nó không quá $100 \cdot 0.95^{100} \approx 0.59$.
3. Ma trận $x e_1^{\mathsf T}$ với $x = (1, \dots, 1)$ có không gian cột với độ kết hợp 1, nhưng không gian hàng của nó là bao tuyến tính của $e_1$, với độ kết hợp lớn nhất. Mọi phần tử khác không của nó nằm trong cột 1. Nếu không có mẫu nào rơi vào cột 1, nó trông giống như 0, như trong phần 1 của @prop:mcp-unrecoverable. Phép chuyển vị hoán đổi hai không gian, nên cả hai đều cần điều kiện này.
:::

::: answer chk:mcp-soft-impute
1. Bước đi từ $Z = 0$ là $\mathcal{D}_\lambda(P_\Omega(Y))$. Mọi giá trị kỳ dị của $P_\Omega(Y)$ đều không quá $\lambda$, nên bước này cho 0.
2. Chuỗi các số hạng không âm $\lVert Z_{k+1} - Z_k \rVert_F^2$ hội tụ, nên các số hạng của nó dần tới 0.
3. Khi $\lambda \to 0$, số hạng phạt biến mất, và các nghiệm khớp chính xác với các mẫu. Các phần tử bị ẩn chỉ được xác định nhờ hạng thấp. Các chữ số không có hạng thấp, nên phép khớp có chuẩn hạt nhân nhỏ nhất không tái tạo được chúng.
:::

::: answer chk:mcp-als
1. $V_i$ không có hàng nào, nên $u_i = (\lambda I)^{-1} 0 = 0$.
2. Với $Z = U V^{\mathsf T}$, @eq:mcp-variational cho $\lVert U V^{\mathsf T} \rVert_* \le \frac12 (\lVert U \rVert_F^2 + \lVert V \rVert_F^2)$. Nhân với $\lambda$ rồi cộng thêm $\frac12 \lVert P_\Omega(Y - U V^{\mathsf T}) \rVert_F^2$.
3. $(1797 + 64) \cdot 16 = 29776$, khoảng một phần tư số phần tử.
:::

::: answer chk:mcp-beyond
1. Cả hai cặp đều có $L_0 + S_0 = e_1 e_1^{\mathsf T}$, và cả hai đều có một phần hạng thấp và một phần thưa. Ma trận $M$ là như nhau, nên không phương pháp nào phân biệt được chúng.
2. Nó đặt phần tử của $S$ bằng 0.
3. Kỳ vọng có $0.1 \cdot 900 = 90$ phần tử, và thực tế có 86.
:::

## Bài tập

::: solution exr:mcp-two-by-two
$\sigma_1^2 + \sigma_2^2 = \operatorname{tr}(A^{\mathsf T} A) = \lVert A \rVert_F^2$ và $\sigma_1^2 \sigma_2^2 = \det(A^{\mathsf T} A) = (\det A)^2$, nên $\sigma_1 \sigma_2 = |\det A|$. Khi đó $(\sigma_1 + \sigma_2)^2 = \lVert A \rVert_F^2 + 2 |\det A|$. Với ma trận đã cho, $\lVert A \rVert_F^2 = 30$ và $\det A = -2$, nên $\lVert A \rVert_* = \sqrt{34} \approx 5.831$.
:::

::: solution exr:mcp-threshold
$\mathcal{D}_1(A) = \operatorname{diag}(4, 1, 0)$, có hạng 2 và chuẩn hạt nhân 5. $H_1(A) = \operatorname{diag}(5, 2, 0)$, có hạng 2 và chuẩn hạt nhân 7. Giá trị của @eq:mcp-prox là $\frac12 (1 + 1 + 0.25) + 5 = 6.125$ tại $\mathcal{D}_1(A)$ và $\frac12 \cdot 0.25 + 7 = 7.125$ tại $H_1(A)$.
:::

::: solution exr:mcp-degrees
Gọi các cột của $A$ là một cơ sở của không gian cột của $X$. Mỗi cột của $X$ bằng $A$ nhân với một vectơ hệ số, nên $X = A B^{\mathsf T}$, và $r = \operatorname{rank} X \le \operatorname{rank} B \le r$. Nếu $A B^{\mathsf T} = A' B'^{\mathsf T}$, thì cả $A$ lẫn $A'$ đều sinh ra không gian cột của $X$, nên $A' = A R$ với $R$ khả nghịch. Khi đó $A (B^{\mathsf T} - R B'^{\mathsf T}) = 0$, và $A$ có các cột độc lập, nên $B' = B R^{-\mathsf T}$. Chiều ngược lại là hiển nhiên. Các cặp có $(n + p) r$ số và $R$ có $r^2$ số, nên còn lại $r (n + p - r)$. Với $n = p = 200$ và $r = 5$, giá trị này là $5 \cdot 395 = 1975$.
:::

::: solution exr:mcp-unrecoverable
1. $P_\Omega(M) = M$ khi $(1, 1) \in \Omega$ và $P_\Omega(M) = 0$ trong trường hợp ngược lại. Trường hợp thứ hai có xác suất $1 - q$. Khi đó một quy tắc $R$ thấy cùng các mẫu cho $M$ và cho $0$, nên nó trả về cùng một ma trận $R(0)$ cho cả hai, và ma trận này không thể vừa bằng $M$ vừa bằng $0$.
2. $M' = (I + e_i e_i^{\mathsf T}) M$, và $I + e_i e_i^{\mathsf T}$ là ma trận đường chéo khả nghịch, nên $\operatorname{rank} M' = \operatorname{rank} M$. $M' - M = e_i e_i^{\mathsf T} M$ là hàng $i$ của $M$, hàng này khác không, nên $M' \ne M$. Hiệu này nằm trong hàng $i$, nơi $\Omega$ không có vị trí nào, nên $P_\Omega(M' - M) = 0$. Hàng $i$ trống khi cả $n$ vị trí của nó đều nằm ngoài $\Omega$, với xác suất $(1 - q)^n$ theo tính độc lập.
:::

::: solution exr:mcp-als-ridge
Với $V$ cố định,
$$ F(U, V) = \sum_{i=1}^m \Big( \tfrac12 \lVert y_i - V_i u_i \rVert^2 + \tfrac{\lambda}{2} \lVert u_i \rVert^2 \Big) + \tfrac{\lambda}{2} \lVert V \rVert_F^2 , $$
và các hàng $u_i$ xuất hiện trong các số hạng riêng rẽ. Số hạng $i$ là một hàm bậc hai theo $u_i$ với ma trận Hessian $V_i^{\mathsf T} V_i + \lambda I$, ma trận này xác định dương. Vậy nó có một điểm cực tiểu duy nhất, nơi gradient $-V_i^{\mathsf T} (y_i - V_i u_i) + \lambda u_i$ bằng 0. Đó chính là công thức. Đây là hồi quy ridge của @prop:ols-ridge-svd. Để tìm $V$ khi $U$ cố định, dùng $\lVert P_\Omega(Y - U V^{\mathsf T}) \rVert_F = \lVert P_{\Omega'}(Y^{\mathsf T} - V U^{\mathsf T}) \rVert_F$, trong đó $\Omega'$ chứa các vị trí $(j, i)$ với $(i, j) \in \Omega$.
:::

::: solution exr:mcp-trace-subgradient
Mọi giá trị kỳ dị khác không của $U V^{\mathsf T}$ đều bằng 1, nên với mỗi $B$, bất đẳng thức vết cho $\langle U V^{\mathsf T}, B \rangle \le \sum_i \sigma_i(B) = \lVert B \rVert_*$. Ngoài ra $\langle U V^{\mathsf T}, X \rangle = \operatorname{tr}(V U^{\mathsf T} U \Sigma V^{\mathsf T}) = \operatorname{tr} \Sigma = \lVert X \rVert_*$. Vậy $\lVert X \rVert_* + \langle U V^{\mathsf T}, B - X \rangle = \langle U V^{\mathsf T}, B \rangle \le \lVert B \rVert_*$ với mọi $B$.
:::

::: solution exr:mcp-psd-trace
Đặt $A = Q \Lambda Q^{\mathsf T}$ với $Q$ trực giao, và gọi $D$ là ma trận đường chéo với $D_{ii} = 1$ khi $\lambda_i \ge 0$ và bằng $-1$ trong trường hợp ngược lại. Khi đó $A = Q |\Lambda| (Q D)^{\mathsf T}$ là một phân tích giá trị kỳ dị, nên các giá trị kỳ dị là các $|\lambda_i|$ và $\lVert A \rVert_* = \sum_i |\lambda_i|$. Với $A$ nửa xác định dương, tổng này bằng $\sum_i \lambda_i = \operatorname{tr} A$. Với mỗi ma trận vuông $A$, $\pm I$ có chuẩn phổ bằng 1, nên @eq:mcp-dual cho $\pm \operatorname{tr} A = \langle \pm I, A \rangle \le \lVert A \rVert_*$. Với $A$ đối xứng, $|\sum_i \lambda_i| = \sum_i |\lambda_i|$ khi và chỉ khi mọi $\lambda_i$ cùng dấu, tức là khi $A$ hoặc $-A$ nửa xác định dương.
:::

::: solution exr:mcp-norm-chain
Đặt $s = (\sigma_1, \dots, \sigma_r)$, tất cả đều dương. Khi đó $\lVert A \rVert_2 = \max_i \sigma_i$, $\lVert A \rVert_F = \lVert s \rVert$ và $\lVert A \rVert_* = \sum_i \sigma_i$. Ta có $\max_i \sigma_i \le \lVert s \rVert$, và $\lVert s \rVert^2 \le (\sum_i \sigma_i)^2$ vì các số hạng chéo đều dương. Bất đẳng thức Cauchy-Schwarz với vectơ gồm $r$ số một cho $\sum_i \sigma_i \le \sqrt r \lVert s \rVert$, và $\lVert s \rVert^2 \le r \max_i \sigma_i^2$. Đẳng thức trong bất đẳng thức thứ ba xảy ra khi và chỉ khi mọi $\sigma_i$ bằng nhau, tức là với $A = c \, U_r V_r^{\mathsf T}$ với $c > 0$.
:::

::: solution exr:mcp-diagonal-subdifferential
(a) Nếu $\lVert g \rVert_D \le 1$ và $\langle g, x \rangle = \lVert x \rVert$, thì $\lVert x \rVert + \langle g, b - x \rangle = \langle g, b \rangle \le \lVert g \rVert_D \lVert b \rVert \le \lVert b \rVert$. Ngược lại, $b = 0$ và $b = 2x$ cho $\langle g, x \rangle = \lVert x \rVert$. Khi đó $\langle g, b \rangle \le \lVert b \rVert$ với mọi $b$, và với $-b$ ta cũng có $|\langle g, b \rangle| \le \lVert b \rVert$, nên $\lVert g \rVert_D \le 1$. Chuẩn đối ngẫu của chuẩn 1 là chuẩn $\infty$, nên $g$ có $|g_i| \le 1$ và $\sum_i g_i x_i = \sum_i |x_i|$. Điều này đúng khi và chỉ khi $g_i$ là dấu của $x_i$ với $x_i \ne 0$, và $g_i \in [-1, 1]$ với $x_i = 0$.

(b) Chuẩn đối ngẫu của chuẩn hạt nhân là chuẩn phổ. Thật vậy, $\langle G, B \rangle \le \lVert G \rVert_2 \lVert B \rVert_*$ theo @eq:mcp-dual, và $B = x y^{\mathsf T}$ với các vectơ kỳ dị đơn vị đầu tiên $x, y$ của $G$ cho dấu bằng. Vậy theo (a), $G$ là một dưới gradient khi $\lVert G \rVert_2 \le 1$ và $\sum_{i \le r} \sigma_i G_{ii} = \sum_{i \le r} \sigma_i$. Mỗi $|G_{ii}| \le \lVert G \rVert_2 \le 1$ và mỗi $\sigma_i > 0$, nên $G_{ii} = 1$ với $i \le r$. Hàng $i$ của $G$ có chuẩn không quá $\lVert G \rVert_2 \le 1$, và nó có phần tử 1, nên các phần tử khác của nó bằng 0. Điều tương tự đúng cho cột $i$. Vậy $G$ có các khối $I_r$ và $W$, và $\lVert G \rVert_2 = \max(1, \lVert W \rVert_2)$ cho $\lVert W \rVert_2 \le 1$. Ngược lại, một ma trận $G$ như vậy thỏa mãn cả hai điều kiện.

(c) $\lVert \tilde U^{\mathsf T} B \tilde V \rVert_* = \lVert B \rVert_*$ và $\langle G, \tilde U B' \tilde V^{\mathsf T} \rangle = \langle \tilde U^{\mathsf T} G \tilde V, B' \rangle$. Thay $B = \tilde U B' \tilde V^{\mathsf T}$ vào định nghĩa của dưới gradient. Khi đó $G \in \partial \lVert A \rVert_*$ khi và chỉ khi $\tilde U^{\mathsf T} G \tilde V \in \partial \lVert \Sigma \rVert_*$. Theo (b), $G = U_r V_r^{\mathsf T} + \tilde U_2 W \tilde V_2^{\mathsf T}$, trong đó $\tilde U_2$ và $\tilde V_2$ chứa các cột còn lại của $\tilde U$ và $\tilde V$. Các ma trận $\tilde U_2 W \tilde V_2^{\mathsf T}$ với $\lVert W \rVert_2 \le 1$ chính là các ma trận $W'$ với $U_r^{\mathsf T} W' = 0$, $W' V_r = 0$ và $\lVert W' \rVert_2 \le 1$.
:::

::: solution exr:mcp-balanced
Chuỗi bất đẳng thức trong chứng minh của @thm:mcp-variational cho $\lVert Z \rVert_* \le \lVert U \rVert_F \lVert V \rVert_F$ với mỗi phân tích nhân tử, và các nhân tử $U_z \Sigma^{1/2}$ và $V_z \Sigma^{1/2}$, được bổ sung thêm các cột không, cho $\lVert U \rVert_F \lVert V \rVert_F = \lVert Z \rVert_*$.

Giả sử $(U, V)$ cực tiểu hóa @eq:mcp-variational, và gọi $E$ là một ma trận $k \times k$. Với $t$ nhỏ, $I + t E$ khả nghịch, và $U (I + t E)$ và $V (I + t E)^{-\mathsf T}$ là các nhân tử của $Z$. Vì $(I + t E)^{-\mathsf T} = I - t E^{\mathsf T} + O(t^2)$, chi phí $g(t)$ của các nhân tử này thỏa mãn
$$ g'(0) = \langle U, U E \rangle - \langle V, V E^{\mathsf T} \rangle = \operatorname{tr} \big( (U^{\mathsf T} U - V^{\mathsf T} V) E \big) . $$
Cực tiểu tại $t = 0$ cho $g'(0) = 0$ với mọi $E$. Ma trận $D = U^{\mathsf T} U - V^{\mathsf T} V$ đối xứng, và $E = D$ cho $\lVert D \rVert_F^2 = 0$.
:::

::: solution exr:mcp-svt-trace
Viết $a_i = \sigma_i(A)$ và $s_i = \sigma_i(Z)$. Theo bất đẳng thức vết, $\langle A, Z \rangle \le \sum_i a_i s_i$, nên
$$ \tfrac12 \lVert A - Z \rVert_F^2 + \lambda \lVert Z \rVert_* = \tfrac12 \big( \lVert A \rVert_F^2 - 2 \langle A, Z \rangle + \lVert Z \rVert_F^2 \big) + \lambda \sum_i s_i \ge \sum_i \Big( \tfrac12 (a_i - s_i)^2 + \lambda s_i \Big) . $$
Số hạng $i$ đạt nhỏ nhất trên $s_i \ge 0$ tại $s_i = \max(a_i - \lambda, 0) = S_\lambda(a_i)$. Các giá trị này giảm theo $i$, nên chúng là các giá trị kỳ dị của một ma trận, và cận dưới đúng với mọi $Z$. $\mathcal{D}_\lambda(A)$ có các giá trị kỳ dị này và các vectơ kỳ dị của $A$, nên $\langle A, \mathcal{D}_\lambda(A) \rangle = \sum_i a_i S_\lambda(a_i)$, và nó đạt cận dưới. Hàm mục tiêu là tổng của một hàm lồi ngặt và một hàm lồi, nên điểm cực tiểu của nó là duy nhất.
:::

::: solution exr:mcp-soft-impute-rate
Chứng minh của @thm:mcp-soft-impute cho $Q_k(Z) \ge Q_k(Z_{k+1}) + \frac12 \lVert Z - Z_{k+1} \rVert_F^2$ và $Q_k(Z_{k+1}) \ge f(Z_{k+1})$. Ngoài ra $Q_k(Z) = f(Z) + \frac12 \lVert P_{\Omega^\perp}(Z_k - Z) \rVert_F^2 \le f(Z) + \frac12 \lVert Z_k - Z \rVert_F^2$. Tại $Z = Z^*$,
$$ f(Z_{k+1}) - f^* \le \tfrac12 \lVert Z_k - Z^* \rVert_F^2 - \tfrac12 \lVert Z_{k+1} - Z^* \rVert_F^2 . $$
Tổng theo $k = 0, \dots, K - 1$ rút gọn liên tiếp thành $\sum_{k=1}^K (f(Z_k) - f^*) \le \frac12 \lVert Z_0 - Z^* \rVert_F^2$. Theo phần 1, các giá trị $f(Z_k)$ giảm dần, nên tổng này ít nhất bằng $K (f(Z_K) - f^*)$.
:::

::: solution exr:mcp-certificate
$P_{T^\perp}$ là một phép chiếu trực giao, vì $\langle (I - U U^{\mathsf T}) H (I - V V^{\mathsf T}), K \rangle = \langle H, (I - U U^{\mathsf T}) K (I - V V^{\mathsf T}) \rangle$, và không gian null của nó là $T$. Một điểm chấp nhận được của @eq:mcp-nuclear-min có dạng $M + H$ với $P_\Omega(H) = 0$. Gọi $P_{T^\perp}(H) = \tilde U S \tilde V^{\mathsf T}$ là một SVD rút gọn và $W = \tilde U \tilde V^{\mathsf T}$. Các cột của $\tilde U$ trực giao với các cột của $U$, và các cột của $\tilde V$ trực giao với các cột của $V$. Vậy $U^{\mathsf T} W = 0$, $W V = 0$, $\lVert W \rVert_2 \le 1$ và $\langle W, P_{T^\perp}(H) \rangle = \lVert P_{T^\perp}(H) \rVert_*$. Theo @thm:mcp-subdifferential, $G = U V^{\mathsf T} + W$ là một dưới gradient tại $M$.

$\langle \Lambda, H \rangle = \langle P_\Omega(\Lambda), H \rangle = \langle \Lambda, P_\Omega(H) \rangle = 0$, và $G - \Lambda = W - P_{T^\perp}(\Lambda)$ nằm trong ảnh của $P_{T^\perp}$. Vậy
$$ \lVert M + H \rVert_* - \lVert M \rVert_* \ge \langle G - \Lambda, H \rangle = \langle W - P_{T^\perp}(\Lambda), P_{T^\perp}(H) \rangle \ge \big( 1 - \lVert P_{T^\perp}(\Lambda) \rVert_2 \big) \lVert P_{T^\perp}(H) \rVert_* , $$
theo @eq:mcp-dual. Nếu $H \ne 0$, thì $P_{T^\perp}(H) \ne 0$ theo (a), và vế phải dương. Vậy $M$ là nghiệm duy nhất.
:::

::: solution exr:mcp-tangent-bound
$P_{T^\perp}(e_a e_b^{\mathsf T}) = (I - P_{\mathcal U}) e_a \, e_b^{\mathsf T} (I - P_{\mathcal V})$ có bình phương chuẩn bằng $(1 - \alpha)(1 - \beta)$. $P_T$ là phép chiếu trực giao bù, nên $\lVert P_T(e_a e_b^{\mathsf T}) \rVert_F^2 = 1 - (1 - \alpha)(1 - \beta) = \alpha + \beta - \alpha \beta$. Giá trị này không quá $\alpha + \beta$, và độ kết hợp cho $\alpha \le \mu_0 r / n_1$ và $\beta \le \mu_0 r / n_2$.

$P_\Omega(A) = \sum_{a, b} \delta_{ab} A_{ab} e_a e_b^{\mathsf T}$ với các $\delta_{ab}$ độc lập có trung bình $q$, nên $\mathbb{E} P_\Omega = q I$ và $\mathbb{E} P_T P_\Omega P_T = q P_T^2 = q P_T$. Hơn nữa, $P_T P_\Omega P_T$ là tổng của các số hạng độc lập $\delta_{ab} \langle P_T(e_a e_b^{\mathsf T}), \cdot \rangle P_T(e_a e_b^{\mathsf T})$. Mỗi số hạng có chuẩn toán tử $\delta_{ab} \lVert P_T(e_a e_b^{\mathsf T}) \rVert_F^2$. Một bất đẳng thức Bernstein cho tổng các toán tử ngẫu nhiên cần một cận cho mỗi số hạng. Với cận thứ nhất, nó cho thấy $\lVert q^{-1} P_T P_\Omega P_T - P_T \rVert \le \frac12$ với xác suất cao khi $q n_1 n_2$ vượt quá một hằng số nhân với $\mu_0 r (n_1 + n_2) \log n_2$. Điều này kéo theo điều kiện (a) của @exr:mcp-certificate.
:::

::: hint exr:mcp-fractions
Quy tâm mỗi cột theo các phần tử quan sát được của nó, như trong @sec:mcp-soft-impute, và cộng các trung bình trở lại trước khi đo sai số. Các hàm `Mask`, `Centre`, `Grid`, `Path`, `ALS` và `RelErr` của gói `complete` thực hiện từng bước. Soft-impute sẽ cho 0.458, 0.406 và 0.366.
:::

::: hint exr:mcp-phase
Hình chạy soft-impute dọc theo $\lambda_{\max} 0.5^j$ với $j = 1, \dots, 20$, với tối đa 200 bước tại mỗi tham số phạt và $\varepsilon = 10^{-12}$. Dưới tỉ lệ $r (2n - r) / n^2$, số mẫu ít hơn số bậc tự do của @exr:mcp-degrees, và không lần thử nào được kỳ vọng thành công.
:::

::: hint exr:mcp-rpca-border
Dùng `LowRank` với hạt giống 21 và `SparseNoise` với hạt giống 22, và $\lambda = 1 / \sqrt{30}$. Cho phép tối đa 3000 vòng lặp, vì phương pháp chậm lại gần biên.
:::

::: solution exr:mcp-lean-rank
Định lý của Mathlib đúng trên mọi trường sắp thứ tự, nên nó áp dụng được cho $\mathbb{R}$.

```lean
import Mathlib

open Matrix

theorem mcp_rank_gram {m n : Type*} [Fintype m] [Fintype n] (X : Matrix m n ℝ) :
    (Xᵀ * X).rank = X.rank :=
  Matrix.rank_transpose_mul_self X
```
:::
