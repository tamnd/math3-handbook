---
title: Định lý tồn tại Riemann
source: content/G6-riemann-surfaces/02-branched-coverings/06-brc-existence.md
source_hash: "98d084ad"
translator: agent
reviewed_by: ""
---

Mục 2.3 đọc ra một danh sách hoán vị từ một phủ rẽ nhánh của $\mathbb{P}^1$. Mục này đi theo chiều ngược lại. Mọi danh sách thỏa mãn các điều kiện của @prop:brc-monodromy-product đều đến từ một mặt Riemann compact, và mặt đó là duy nhất. Vậy các phủ rẽ nhánh của $\mathbb{P}^1$ có thể được dựng, và được đếm, bằng lý thuyết nhóm.

## Mặt từ các hoán vị

Cho $B = \{ b_1, \dots, b_m \}$ là một tập con hữu hạn của $\mathbb{P}^1$, và cố định $y_0 \notin B$ cùng các đường đóng chuẩn $\gamma_1, \dots, \gamma_m$ như trong Mục 2.3. Vì $\pi_1(\mathbb{P}^1 \setminus B, y_0)$ là nhóm tự do trên $\gamma_1, \dots, \gamma_{m-1}$, một đồng cấu $\rho$ từ nhóm này vào $S_n$ cũng chính là một danh sách hoán vị $\sigma_1, \dots, \sigma_m$ với $\sigma_1 \cdots \sigma_m = 1$, trong đó $\sigma_i = \rho[\gamma_i]$.

::: theorem thm:brc-existence (Định lý tồn tại Riemann) {lean="none: Mathlib không có định lý tồn tại Riemann, định lý dựng một mặt compact từ các hoán vị"}
Cho $\rho \colon \pi_1(\mathbb{P}^1 \setminus B, y_0) \to S_n$ là một đồng cấu có ảnh bắc cầu trên $\{ 1, \dots, n \}$. Tồn tại một mặt Riemann compact $X$ cùng một phủ rẽ nhánh $f \colon X \to \mathbb{P}^1$ bậc $n$, có tập rẽ nhánh nằm trong $B$, và một cách đánh số $f^{-1}(y_0)$ để đơn đạo của $f$ là $\rho$. Nếu $f' \colon X' \to \mathbb{P}^1$ là một phủ khác như vậy, thì có một ánh xạ song chỉnh hình $\varphi \colon X \to X'$ với $f' \circ \varphi = f$.
:::

::: proof
*Phép phủ.* Không gian $Y_0 = \mathbb{P}^1 \setminus B$ là một mặt mở liên thông, nên nó liên thông đường, liên thông đường địa phương và nửa địa phương đơn liên. Cho $\pi = \pi_1(Y_0, y_0)$ tác động bên phải trên $\{ 1, \dots, n \}$ qua $\rho$, và cho $H$ là nhóm con ổn định của $1$. Tác động này bắc cầu, nên $H$ có chỉ số $n$. Theo phần 1 của @thm:covr-classification, có một phép phủ liên thông đường $p \colon (X_0, x_0) \to (Y_0, y_0)$ với $p_* \pi_1(X_0, x_0) = H$, và nó có $n$ lá. Theo @prop:covr-sheets, ánh xạ $H [\gamma] \mapsto x_0 \cdot [\gamma]$ là một song ánh từ các lớp kề phải của $H$ lên $p^{-1}(y_0)$, và nó biến phép nhân bên phải thành tác động trên thớ. Ánh xạ $H [\gamma] \mapsto 1^{\rho [\gamma]}$ là một song ánh từ các lớp kề phải lên $\{ 1, \dots, n \}$ có cùng tính chất. Đánh số $p^{-1}(y_0)$ bằng ánh xạ hợp, để đơn đạo của $p$ là $\rho$.

*Các bản đồ.* Cho $V \subset Y_0$ là một đĩa được phủ đều trong một bản đồ $w$ của $\mathbb{P}^1$. Trên mỗi lá phía trên $V$, dùng $w \circ p$ làm bản đồ. Hai bản đồ như vậy sai khác nhau một ánh xạ chuyển của $\mathbb{P}^1$, nên chúng tạo thành một tập bản đồ chỉnh hình trên $X_0$, và $p$ là chỉnh hình. Không gian $X_0$ là Hausdorff, vì các điểm trong những thớ khác nhau nằm trong các nghịch ảnh rời nhau của các đĩa rời nhau, còn các điểm trong cùng một thớ nằm trong các lá rời nhau. Nó có một cơ sở đếm được, vì nó được phủ bởi $n$ lá phía trên mỗi đĩa trong một họ đếm được các đĩa.

*Lấp các lỗ thủng.* Cho $b \in B$, với một bản đồ $w$, $w(b) = 0$, và một đĩa thủng $D^\ast = \{ 0 < |w| < \delta \}$ không chứa điểm nào của $B$. Nghịch ảnh của $D^\ast$ là một phép phủ có $n$ lá. Theo sự kiện ở Mục 2.5 về các phép phủ của một đĩa thủng, mỗi thành phần của nó có một tọa độ chỉnh hình $t$ với $w = t^k$ cho $k$ nào đó. Thêm một điểm tại $t = 0$ vào mỗi thành phần, với bản đồ $t$, và làm như vậy với mỗi $b \in B$. Như trong chứng minh của @thm:brc-algebraic-function, kết quả $X$ là một mặt Riemann compact liên thông, và $p$ mở rộng thành một ánh xạ chỉnh hình $f \colon X \to \mathbb{P}^1$, có dạng $t \mapsto t^k$ tại các điểm mới. Các thớ của nó phía trên $Y_0$ có $n$ điểm với bội $1$, nên $\deg f = n$, và nó không có điểm rẽ nhánh nào ở ngoài $B$.

*Tính duy nhất.* Cho $f'$ là một ánh xạ khác như vậy, và $X'_0 = X' \setminus f'^{-1}(B)$. Các tác động trên thớ của $X_0$ và $X'_0$ phía trên $y_0$ đều là $\rho$, nên nhóm con ổn định của các điểm được đánh số $1$ đều là $H$. Theo phần 2 của @thm:covr-classification, có một đồng phôi $\varphi \colon X_0 \to X'_0$ với $p' \circ \varphi = p$. Về mặt địa phương, $\varphi$ là nghịch đảo của một lá của $p'$ hợp với $p$, nên nó chỉnh hình. Tại một điểm mới của $X$ với bản đồ $t$, ánh xạ $\varphi$ biến một đĩa thủng $0 < |t| < r$ lên một thành phần của nghịch ảnh của $D^\ast$ trong $X'_0$, với một bản đồ $t'$. Cả $t^k$ và $t'^{k'}$ đều bằng $w$, và $k = k'$ vì cả hai đều đếm số lá của thành phần này. Vậy $t' \circ \varphi / t$ là một căn bậc $k$ của đơn vị liên tục trên một tập liên thông, do đó là hằng số, và $\varphi$ mở rộng bởi $t \mapsto \zeta t$. Ánh xạ mở rộng có nghịch đảo, được dựng theo cùng cách từ $\varphi^{-1}$.
:::

Theo ngôn ngữ hoán vị, định lý nói rằng: với mỗi danh sách $\sigma_1, \dots, \sigma_m$ trong $S_n$ với $\sigma_1 \cdots \sigma_m = 1$ sinh ra một nhóm bắc cầu, có đúng một phủ rẽ nhánh của $\mathbb{P}^1$ với các đơn đạo địa phương này. Theo phần 1 của @prop:brc-monodromy-product, các bội của nó phía trên $b_i$ là các độ dài chu trình của $\sigma_i$, nên giống của nó suy ra được từ @eq:brc-riemann-hurwitz trước khi dựng mặt. Đánh số lại thớ làm liên hợp mọi $\sigma_i$ với cùng một hoán vị $\tau$. Vậy ta xét các phủ rẽ nhánh bậc $n$ có tập rẽ nhánh nằm trong $B$, sai khác đẳng cấu trên $\mathbb{P}^1$. Chúng tương ứng với các danh sách bắc cầu có tích bằng $1$, sai khác phép liên hợp đồng thời. Đây là dạng của định lý do Hurwitz đưa ra [@hurwitz1891a].

::: example ex:brc-existence-torus (Một hình xuyến với ba lá)
Lấy $n = 3$, bốn điểm $b_1, \dots, b_4$, và $\sigma_1 = \sigma_2 = (1 \, 2)$, $\sigma_3 = (1 \, 2 \, 3)$, $\sigma_4 = (1 \, 3 \, 2)$. Tích bằng $1$, và $(1 \, 2)$ cùng $(1 \, 2 \, 3)$ sinh ra $S_3$, là nhóm bắc cầu. Các kiểu chu trình cho $e = 2, 1$ phía trên $b_1$ và $b_2$, và $e = 3$ phía trên $b_3$ và $b_4$. Vậy $2g - 2 = 3(-2) + 1 + 1 + 2 + 2 = 0$, và định lý cho một hình xuyến với một ánh xạ bậc $3$ vào $\mathbb{P}^1$, rẽ nhánh phía trên bốn điểm đó.
:::

## Nhóm như là đơn đạo

Cho $G$ là một nhóm hữu hạn, với các phần tử $g_1, \dots, g_m$ sinh ra nó và thỏa mãn $g_1 \cdots g_m = 1$. Cho $\pi$ tác động bên phải trên $G$ bởi $x \cdot [\gamma_i] = x g_i$. Tác động này bắc cầu, vì các $g_i$ sinh ra $G$. Định lý cho một phủ rẽ nhánh $f \colon X \to \mathbb{P}^1$ bậc $|G|$ có thớ phía trên $y_0$ là $G$. Phép nhân bên phải với $g_i$ có mọi chu trình đều có độ dài bằng cấp $m_i$ của $g_i$, nên mỗi điểm trong $|G| / m_i$ điểm phía trên $b_i$ có $e = m_i$, và
$$ 2g - 2 = |G| \Big( -2 + \sum_{i=1}^{m} \Big( 1 - \frac{1}{m_i} \Big) \Big) . $$ {#eq:brc-regular-genus}

Mọi điểm của $G$ có cùng một nhóm con ổn định trong $\pi$, đó là hạt nhân của tác động. Vậy với $h \in G$, phần 2 của @thm:covr-classification với các điểm gốc $1$ và $h$ cho một phép biến đổi phủ của $X_0$ trên $\mathbb{P}^1 \setminus B$ biến $1$ thành $h$. Theo @eq:covr-deck-commutes, nó là phép nhân bên trái với $h$ trên thớ. Như trong phần chứng minh tính duy nhất, phép biến đổi này mở rộng thành một tự đẳng cấu của $X$ với $f \circ h = f$. Vậy $G$ tác động trên $X$ bằng các tự đẳng cấu, và nó hoán vị mỗi thớ của $f$ một cách bắc cầu.

Với nhóm cấp $168$ có các phần tử sinh cấp $2$, $3$ và $7$ với tích bằng $1$, @eq:brc-regular-genus cho $2g - 2 = 168 (-2 + \frac{1}{2} + \frac{2}{3} + \frac{6}{7}) = 4$, nên $g = 3$. Một nhóm như vậy tồn tại, và Mục 2.7 sẽ gặp mặt của nó, đường bậc bốn Klein. Các phép thử của gói Go dựng các hoán vị trên $168$ điểm từ các ma trận $2 \times 2$ modulo $7$, và kiểm tra phép đếm này bằng @alg:brc-genus.

Định lý dựng $X$ bằng tôpô. Việc mỗi mặt Riemann compact là mặt của một hàm đại số, như trong Mục 2.5, là dạng đại số của định lý, được chứng minh ở Chương 8.

::: check chk:brc-existence
1. Có một phủ rẽ nhánh của $\mathbb{P}^1$ với các đơn đạo địa phương $(1 \, 2)$, $(1 \, 2)$, $(3 \, 4)$, $(3 \, 4)$ không? Vì sao có hoặc vì sao không?
2. Tìm giống của phép phủ với các đơn đạo địa phương $(1 \, 2 \, 3 \, 4)$, $(1 \, 2 \, 3 \, 4)$, $(1 \, 2 \, 3 \, 4)$, $(1 \, 2 \, 3 \, 4)$.
3. Áp dụng @eq:brc-regular-genus cho một nhóm cyclic cấp $n$ với phần tử sinh $c$, và $g_1 = c$, $g_2 = c^{-1}$. Bạn nhận được mặt nào và ánh xạ nào?
:::
