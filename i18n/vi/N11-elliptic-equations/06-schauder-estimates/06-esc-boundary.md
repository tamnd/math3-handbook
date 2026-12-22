---
title: "Tới tận biên"
source: content/N11-elliptic-equations/06-schauder-estimates/06-esc-boundary.md
source_hash: "2703ed2d"
translator: agent
reviewed_by: ""
---

## Phép phản xạ

Đặt $B_R^+(y) = \{ x \in B_R(y) : x_n > 0 \}$ với một điểm $y$ của mặt phẳng $\{ x_n = 0 \}$, và giả sử $u = 0$ trên mặt đáy phẳng của nửa hình cầu này. Hàm $u$ trơn đến mức nào khi tới tận mặt đáy phẳng? Với các hàm điều hòa, câu trả lời là một phép phản xạ: thác triển lẻ của $u$ là hàm điều hòa trong cả hình cầu. Vì vậy bổ đề về sự giảm đúng trong các nửa hình cầu. Ta chỉ phải xem phép phản xạ làm gì với gradient (@fig:esc-reflection).

::: figure fig:esc-reflection {fig=n11-esc-reflection width=0.9}
Các đường mức của hàm điều hòa $v = x_2 (1 + x_1 + \frac12 x_1^2 - \frac16 x_2^2)$ trong nửa đĩa trên và của phản xạ lẻ của nó trong nửa đĩa dưới. (a) $v$; các mức dương là nét liền và các mức âm là nét đứt. (b) $\partial_1 v$, cũng là hàm lẻ. (c) $\partial_2 v$ là hàm chẵn, nên nó không nhất thiết nhỏ ở mặt đáy phẳng.
:::

Trong hình, $\partial_1 v = 0$ trên mặt đáy phẳng, nhưng $\partial_2 v$ thì không. Vì vậy các hằng số thích hợp để so sánh với $\nabla v$ là các bội của $e_n$. Với $g \in L^2(E)$ nhận giá trị trong $\mathbb{R}^n$, đặt
$$ J_n(g, E) = \min_{m \in \mathbb{R}} \int_E |g - m e_n|^2 \, dx = \sum_{i<n} \int_E g_i^2 \, dx + J(g_n, E) . $$ {#eq:esc-oscillation-flat}
Khi đó $J(g, E) \le J_n(g, E)$, và các quy tắc @eq:esc-oscillation-rules cũng đúng cho $J_n$.

::: lemma lem:esc-half-decay (Sự giảm trong nửa hình cầu)
Cho $A_0$ là một ma trận hằng đối xứng như trong @lem:esc-comparison. Cho $F \in L^2(B_R^+)$ nhận giá trị trong $\mathbb{R}^n$, và cho $w \in H^1(B_R^+)$ có vết $0$ trên mặt đáy phẳng và thỏa mãn $-\operatorname{div}(A_0 \nabla w) = -\operatorname{div} F$ trong $B_R^+$. Khi đó với $0 < r \le R$
$$ J_n(\nabla w, B_r^+) \le C \Big( \frac rR \Big)^{n+2} J_n(\nabla w, B_R^+) + C \, J(F, B_R^+) , $$ {#eq:esc-half-decay}
trong đó $C$ chỉ phụ thuộc vào $n$, $a_0$ và $a_1$.
:::

::: proof
*Toán tử Laplace không có vế phải.* Giả sử $A_0 = I$ và $F = 0$, và gọi hàm đang xét là $v$. Thác triển nó bằng $v(x', -x_n) = -v(x', x_n)$. Vì vết bằng $0$, thác triển này thuộc $H^1(B_R)$. Với $\varphi \in C_c^\infty(B_R)$, đặt $\varphi^*(x) = \varphi(x', x_n) - \varphi(x', -x_n)$. Hàm này bằng $0$ trên mặt đáy phẳng, nên nó thuộc $H_0^1(B_R^+)$, và
$$ \int_{B_R} \nabla v \cdot \nabla \varphi \, dx = \int_{B_R^+} \nabla v \cdot \nabla \varphi^* \, dx = 0 . $$
Vậy $v$ điều hòa trong $B_R$. Với $i < n$, hàm $\partial_i v$ là hàm lẻ theo $x_n$, nên trung bình của nó trên mỗi hình cầu $B_r$ bằng $0$, và $\int_{B_r^+} |\partial_i v|^2 \, dx = \frac12 J(\partial_i v, B_r)$. Hàm $\partial_n v$ là hàm chẵn, nên các trung bình của nó trên $B_r$ và $B_r^+$ bằng nhau, và $J(\partial_n v, B_r^+) = \frac12 J(\partial_n v, B_r)$. Bây giờ @lem:esc-decay cho $\nabla v$ dẫn tới @eq:esc-half-decay với $F = 0$.

*Một ma trận tổng quát, không có vế phải.* Có một ánh xạ tuyến tính $S$ với $S A_0 S^T = I$ biến nửa không gian $\{ x_n > 0 \}$ thành chính nó: lấy $A_0^{-1/2}$ rồi một phép quay. Vậy $S^T e_n = \sigma e_n$ với một $\sigma > 0$. Đặt $v(x) = \tilde v(Sx)$. Khi đó $\tilde v$ điều hòa theo @eq:edq-transformed, và $\nabla v - m e_n = S^T \big( \nabla \tilde v - \frac m\sigma e_n \big)$. Ánh xạ $S$ và nghịch đảo của nó có chuẩn không vượt quá $\frac1\kappa$, với $\kappa \in (0, 1)$ chỉ phụ thuộc vào $a_0$ và $a_1$. Vậy $B_{\kappa r}^+ \subset S(B_r^+) \subset B_{r/\kappa}^+$. Với $r \le \kappa^2 R$, kết quả cho $\tilde v$ trên $B_{r/\kappa}^+ \subset B_{\kappa R}^+$ dẫn tới kết quả cho $v$. Với $r > \kappa^2 R$, kết quả đúng với $C = \kappa^{-2(n+2)}$.

*Có vế phải.* Lặp lại chứng minh của @lem:esc-comparison với $z \in H_0^1(B_R^+)$ và $v = w - z$. Hàm $v$ có vết $0$ trên mặt đáy phẳng.
:::

## Nửa hình cầu

::: lemma lem:esc-half-ball (Ước lượng Schauder trong một nửa hình cầu)
Cho $L$ có các cận $a_0$, $\Lambda$ trên $B_1^+$, và cho $f \in C^{0,\gamma}(\bar B_1^+)$. Cho $u \in C^2(\bar B_1^+)$ thỏa mãn $Lu = f$ trong $B_1^+$ và $u = 0$ trên mặt đáy phẳng. Khi đó $u \in C^{2,\gamma}(\bar B_{1/2}^+)$ và
$$ \lVert u \rVert_{C^{2,\gamma}(\bar B_{1/2}^+)} \le C \big( \sup |u| + \lVert f \rVert_{C^{0,\gamma}(\bar B_1^+)} \big) , $$
trong đó $C$ chỉ phụ thuộc vào $n$, $\gamma$, $a_0$ và $\Lambda$.
:::

::: proof
Ta theo chứng minh của @thm:esc-interior với $\frac12 \le s < t \le \frac78$, $N_t = \sup_{B_t^+} (|u| + |\nabla u| + |D^2 u|)$, và đặt $Q = [f]_\gamma + N_t$. Như ở đó, ta chứng tỏ
$$ [D^2 u]_{\gamma; B_s^+} \le C_1 (t - s)^{-\gamma} \, Q . $$ {#eq:esc-one-pair-half}
Khi đó bước "Hấp thụ" đúng nguyên văn, vì @lem:esc-interpolation đúng trên các nửa hình cầu.

*Các đạo hàm tiếp tuyến ở mặt đáy phẳng.* Cho $k < n$ và đặt $w = \partial_k u$. Khi đó $w = 0$ trên mặt đáy phẳng. Cho $y$ là một điểm của mặt đáy phẳng của $B_s^+$, và đóng băng hệ số tại $y$. Như trong @thm:esc-interior, $w$ thỏa mãn phương trình của @lem:esc-half-decay trong $B_R^+(y)$ với $J(F, B_R^+(y)) \le C R^{n+2\gamma} Q^2$ khi $R \le R_0 = t - s$. Theo @lem:esc-iteration,
$$ J_n \big( \nabla w, B_r^+(y) \big) \le C \, \frac{r^{n+2\gamma}}{R_0^{2\gamma}} \, Q^2 \qquad (r \le R_0) . $$ {#eq:esc-flat-point}

*Các đạo hàm tiếp tuyến tại các điểm khác.* Cho $x_0 \in B_s^+$ có khoảng cách $d$ tới mặt đáy phẳng, cho $y$ là hình chiếu của nó lên mặt này, và cho $r \le \frac12 R_0$. Nếu $d \le r$, thì $B_r(x_0) \cap B_1^+ \subset B_{2r}^+(y)$, và @eq:esc-flat-point chặn $J(\nabla w, B_r(x_0) \cap B_1^+)$ bởi $C r^{n+2\gamma} R_0^{-2\gamma} Q^2$. Nếu $r < d$, đặt $\rho = \min(d, \frac12 R_0)$. Hình cầu $B_\rho(x_0)$ nằm trong nửa hình cầu. Áp dụng lập luận ở phần bên trong cho hình cầu này, ta được
$$ J \big( \nabla w, B_r(x_0) \big) \le C \Big( \frac r\rho \Big)^{n+2\gamma} J \big( \nabla w, B_\rho(x_0) \big) + C r^{n+2\gamma} Q^2 . $$
Nếu $\rho = d$, thì $B_d(x_0) \subset B_{2d}^+(y)$ với $2d \le R_0$, và @eq:esc-flat-point chặn số hạng thứ nhất. Nếu $\rho = \frac12 R_0$, dùng $J \le C R_0^n Q^2$. Trong mọi trường hợp $J(\nabla w, B_r(x_0) \cap B_1^+) \le C r^{n+2\gamma} R_0^{-2\gamma} Q^2$. Tập $U = B_1^+$ lồi, nên @thm:esc-campanato áp dụng được với $V = B_s^+$ và cho @eq:esc-one-pair-half với mọi $\partial_{ik} u$ mà $k < n$.

*Đạo hàm cuối cùng.* Phương trình cho
$$ \partial_{nn} u = -\frac{1}{a_{nn}} \Big( f + \sum_{(i,j) \ne (n,n)} a_{ij} \, \partial_{ij} u - b \cdot \nabla u - cu \Big) , \qquad a_{nn} \ge a_0 . $$ {#eq:esc-last}
Theo @prop:esc-rules, vế phải có nửa chuẩn không vượt quá $C (t - s)^{-\gamma} Q$ trên $B_s^+$.
:::

## Ước lượng toàn cục

Với $n \ge 2$, cho $U$ bị chặn. Biên *thuộc lớp $C^{m,\gamma}$* nếu có thể chọn các hàm $\psi$ trong @def:esb-lipschitz-domain thuộc lớp $C^{m,\gamma}$. Với $n = 1$, mỗi khoảng bị chặn có tính chất này.

::: theorem thm:esc-global (Ước lượng Schauder toàn cục)
Cho $U$ bị chặn với biên thuộc lớp $C^{2,\gamma}$, và cho $L$ có các cận $a_0$, $\Lambda$ trên $U$. Cho $f \in C^{0,\gamma}(\bar U)$ và $G \in C^{2,\gamma}(\bar U)$, và cho $u \in C^2(\bar U)$ thỏa mãn
$$ Lu = f \ \text{ trong } U , \qquad u = G \ \text{ trên } \partial U . $$
Khi đó $u \in C^{2,\gamma}(\bar U)$ và
$$ \lVert u \rVert_{C^{2,\gamma}(\bar U)} \le C \big( \sup_U |u| + \lVert f \rVert_{C^{0,\gamma}(\bar U)} + \lVert G \rVert_{C^{2,\gamma}(\bar U)} \big) , $$ {#eq:esc-global}
trong đó $C$ chỉ phụ thuộc vào $U$, $\gamma$, $a_0$ và $\Lambda$. Nếu $c \ge 0$, có thể bỏ số hạng $\sup_U |u|$.
:::

Trong chứng minh, ta phủ $\bar U$ bằng hai loại tập nhỏ, như trong @fig:esc-cover.

::: figure fig:esc-cover {fig=n11-esc-cover width=0.6}
Phủ trong chứng minh. Ảnh của các nửa hình cầu phủ một lân cận của biên, và các hình cầu nằm trong $U$ phủ phần còn lại. Mỗi tập được vẽ với nửa kích thước, là nơi ước lượng đúng; đường nét đứt quanh một tập của mỗi loại cho thấy kích thước đầy đủ.
:::

::: proof
*Giá trị biên 0.* Hàm $u - G$ là nghiệm của phương trình với vế phải $f - LG$, và vế phải này có chuẩn trong $C^{0,\gamma}(\bar U)$ không vượt quá $\lVert f \rVert + C \lVert G \rVert_{C^{2,\gamma}}$ theo @prop:esc-rules, vì $G$ và $\nabla G$ thuộc $C^{0,\gamma}(\bar U)$ theo @thm:esm-embedding. Vậy có thể giả sử $G = 0$.

*Làm phẳng.* Cho $x_0 \in \partial U$. Ánh xạ $\Phi$ của @eq:edq-flatten và nghịch đảo của nó $\Psi = \Phi^{-1}$ thuộc lớp $C^{2,\gamma}$. Sau một phép tịnh tiến và một phép đổi thang, $\Phi$ xác định trên $\bar B_1$ với $\Phi(0) = x_0$, nó biến $\bar B_1^+$ vào trong $\bar U$, và mặt đáy phẳng đi vào $\partial U$. Đặt $w = u \circ \Phi$, tức là $u = w \circ \Psi$. Theo quy tắc dây chuyền,
$$ \partial_{ij} u = \sum_{k,l} (\partial_{kl} w \circ \Psi) \, \partial_i \Psi_k \, \partial_j \Psi_l + \sum_k (\partial_k w \circ \Psi) \, \partial_{ij} \Psi_k . $$ {#eq:esc-chain}
Vậy $\tilde L w = f \circ \Phi$ với
$$ \tilde a_{kl} = \Big( \sum_{i,j} a_{ij} \, \partial_i \Psi_k \, \partial_j \Psi_l \Big) \circ \Phi , \qquad \tilde b_k = \Big( \sum_i b_i \, \partial_i \Psi_k - \sum_{i,j} a_{ij} \, \partial_{ij} \Psi_k \Big) \circ \Phi , \qquad \tilde c = c \circ \Phi . $$ {#eq:esc-flat-operator}
Ở đây ta thấy vì sao biên phải thuộc lớp $C^{2,\gamma}$: các đạo hàm cấp hai của $\Psi$ nằm trong các hệ số. Theo @prop:esc-rules, $\tilde L$ có các cận $\tilde a_0$, $\tilde \Lambda$ chỉ phụ thuộc vào $U$, $a_0$ và $\Lambda$. Theo @lem:esc-half-ball, $w$ bị chặn trong $C^{2,\gamma}(\bar B_{1/2}^+)$ bởi $C (\sup |u| + \lVert f \rVert_{C^{0,\gamma}})$. Theo @eq:esc-chain, $u$ cũng bị chặn như vậy trên $\Phi(B_{1/2}^+)$.

*Phủ.* Hữu hạn tập $\Phi(B_{1/2})$ phủ tập compact $\partial U$, và cùng với các hình cầu $B_{R/2}(x)$, $B_R(x) \subset U$, chúng phủ $\bar U$. Trên các hình cầu, dùng @eq:esc-interior-scaled. Có một số $\delta > 0$ sao cho hai điểm của $\bar U$ cách nhau ít hơn $\delta$ thì nằm trong cùng một tập của phủ. Với các điểm như vậy, nửa chuẩn của $D^2 u$ bị chặn bởi các ước lượng địa phương. Với $|x - y| \ge \delta$, dùng $|D^2 u(x) - D^2 u(y)| \le 2 \delta^{-\gamma} \sup |D^2 u| \, |x - y|^\gamma$. Điều này chứng minh @eq:esc-global.

*Trường hợp $c \ge 0$.* Theo @prop:emx-bound, $\sup_U |u| \le \sup_{\partial U} |G| + C \sup_U |f|$, với $C$ chỉ phụ thuộc vào $U$, $a_0$ và $\Lambda$.
:::

Không thể bỏ số hạng $\sup |u|$ với mọi $c$. Nếu $\lambda_1$ là trị riêng thứ nhất của $-\Delta$ và $u_1$ là hàm riêng của nó, thì $-\Delta u - \lambda_1 u = 0$ có các nghiệm $t u_1$ với mọi $t$ (@exr:esc-uniqueness-needed). Tổng quát, số hạng này là cần thiết khi và chỉ khi bài toán thuần nhất có một nghiệm khác $0$.

::: check chk:esc-boundary
1. Vì sao chứng minh của @lem:esc-half-ball chỉ xử lý $\partial_k u$ với $k < n$ bằng bổ đề về sự giảm?
2. Giả sử $u = 0$ trên mặt đáy phẳng. Những đạo hàm cấp hai $\partial_{ij} u$ nào bằng $0$ ở đó?
3. Một miền có biên thuộc lớp $C^{1,1}$ nhưng không thuộc lớp $C^2$. Những hệ số nào của $\tilde L$ không liên tục Hölder?
4. Hãy viết ra @eq:esc-global với $n = 1$, $L u = -u''$, và chứng minh trực tiếp.
:::
