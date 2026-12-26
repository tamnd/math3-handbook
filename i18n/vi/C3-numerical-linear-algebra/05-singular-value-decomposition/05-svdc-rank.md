---
title: Hạng số và xấp xỉ hạng thấp
source: content/C3-numerical-linear-algebra/05-singular-value-decomposition/05-svdc-rank.md
source_hash: "08d0ba11"
translator: agent
reviewed_by: ""
---

Mục mở đầu đã tìm ra ba hạng hợp lý cho cùng một ma trận. SVD biến điều này thành một định nghĩa có dung sai.

::: definition def:svdc-numerical-rank (Hạng số)
Cho $A$ là một ma trận thực cỡ $m \times n$ với các giá trị kỳ dị $\sigma_1 \ge \sigma_2 \ge \dots$, và cho $\tau \ge 0$. **Hạng số** của $A$ ứng với dung sai $\tau$ là số $\operatorname{rank}_\tau(A)$ các giá trị kỳ dị thỏa $\sigma_i > \tau$.
:::

Với $\tau = 0$ đây chính là hạng. Theo định lý Eckart và Young (@thm:eckart-young), ma trận gần nhất có hạng không quá $k$ theo chuẩn 2 nằm ở khoảng cách $\sigma_{k + 1}$. Vậy $\operatorname{rank}_\tau(A)$ là hạng nhỏ nhất của một ma trận $B$ thỏa $\lVert A - B \rVert_2 \le \tau$. @exr:svdc-distance chứng minh trường hợp $k = n - 1$.

Dung sai nên khớp với độ bất định trong $A$. Nếu các phần tử đến từ một phép tính với độ chính xác kép, thì $\tau = \max(m, n)\, \varepsilon_{\mathrm{mach}} \sigma_1$ là lựa chọn thông thường. Nếu chúng được đo với vài chữ số, thì $\tau$ là độ lớn của sai số đo.

Một hạng số chỉ hữu ích nếu nó ổn định, và @thm:svdc-perturbation cho biết khi nào nó ổn định. Giả sử $\lVert E \rVert_2 \le \eta$ và
$$ \sigma_k(A) > \tau + \eta , \qquad \sigma_{k + 1}(A) < \tau - \eta . $$ {#eq:svdc-rank-gap}
Khi đó $\sigma_k(A + E) > \tau$ và $\sigma_{k + 1}(A + E) < \tau$, nên $\operatorname{rank}_\tau(A + E) = k$ với mọi $E$ như vậy. Hạng được xác định tốt khi các giá trị kỳ dị có một khoảng trống quanh $\tau$ rộng hơn độ bất định. Trong @fig:svdc-opening không có khoảng trống như vậy: mọi dung sai giữa $10^{-14}$ và $10^{-2}$ đều cắt dãy ở đâu đó. Khi đó hạng số phụ thuộc vào $\tau$.

## SVD cắt cụt

Viết SVD thành tổng của $n$ ma trận hạng một, và giữ lại $k$ ma trận đầu:
$$ A_k = \sum_{i = 1}^{k} \sigma_i u_i v_i^{\mathsf T} = U_k \Sigma_k V_k^{\mathsf T} . $$ {#eq:svdc-ak}
Đây là **SVD cắt cụt** hạng $k$. Nó là **xấp xỉ hạng thấp** tiêu chuẩn của $A$. Nó cần $k(m + n + 1)$ số thay cho $mn$, và nó nhân với một vectơ trong $O(k(m + n))$ flop.

::: proposition prop:svdc-truncated-error (Sai số của SVD cắt cụt) {lean="none: the optimality part is the Eckart-Young theorem, which needs the minimax characterization of the singular values, and Mathlib has no SVD of a rectangular matrix"}
Với $0 \le k < \min(m, n)$,
$$ \lVert A - A_k \rVert_2 = \sigma_{k + 1} , \qquad \lVert A - A_k \rVert_F = \Bigl( \sum_{j > k} \sigma_j^{2} \Bigr)^{1/2} , $$ {#eq:svdc-ak-error}
và không ma trận nào có hạng không quá $k$ gần $A$ hơn theo chuẩn nào trong hai chuẩn này.
:::

::: proof
Hiệu $A - A_k = \sum_{j > k} \sigma_j u_j v_j^{\mathsf T}$ có các $u_j$ và $v_j$ trực chuẩn, nên tổng này là một SVD của nó, với các giá trị kỳ dị $\sigma_{k + 1} \ge \sigma_{k + 2} \ge \dots$. Theo @thm:norm-sigma, chuẩn 2 của nó là giá trị lớn nhất, $\sigma_{k + 1}$, và chuẩn Frobenius của nó là căn của tổng các bình phương. Việc không ma trận nào có hạng không quá $k$ làm tốt hơn chính là @thm:eckart-young.
:::

@fig:svdc-image cho thấy SVD cắt cụt của một bức ảnh gồm một đĩa tròn, một thanh chéo và một hình vuông. Bức ảnh có hạng 25, và các giá trị kỳ dị của nó lúc đầu giảm nhanh: $\sigma_2 / \sigma_1 = 0.39$, $\sigma_6 / \sigma_1 = 0.14$ và $\sigma_{21} / \sigma_1 = 0.027$. Hạng 5 cho thấy đĩa tròn và hình vuông, nhưng thanh chéo, vốn khác xa tích của một biên dạng cột và một biên dạng hàng, bị nhòe, với các gợn sóng xung quanh. Hạng 20 thì gần với bức ảnh.

::: figure fig:svdc-image {fig=c3-svdc-image width=0.95}
Một bức ảnh cỡ $48 \times 48$ do chương trình vẽ, gồm một đĩa tròn, một thanh chéo và một hình vuông trên một nền có bóng, cùng SVD cắt cụt của nó với các hạng 1, 5 và 20. Các sai số tương đối $\lVert A - A_k \rVert_F / \lVert A \rVert_F$ là 0.50, 0.23 và 0.039, mỗi sai số bằng căn của tổng phần đuôi trong @eq:svdc-ak-error chia cho $\lVert A \rVert_F$.
:::

## SVD ngẫu nhiên

Với một ma trận lớn, SVD đầy đủ tốn $O(mn^{2})$ flop, quá nhiều khi chỉ cần $k$ số hạng đầu. A2 (@sec:nla-randomized) đã tìm không gian cột của $A$ từ một vài mẫu ngẫu nhiên $A \omega$. Sau đó SVD của một ma trận nhỏ hoàn tất công việc. Đây là **SVD ngẫu nhiên** [@halko2011].

::: algorithm alg:svdc-randomized (SVD ngẫu nhiên)
1. rút một ma trận $\Omega$ cỡ $n \times \ell$ với các phần tử chuẩn tắc độc lập, $\ell = k + p$
2. $Q \leftarrow$ một cơ sở trực chuẩn của các cột của $A \Omega$
3. lặp lại $q$ lần: $Q \leftarrow$ một cơ sở trực chuẩn của $A \, (\text{một cơ sở trực chuẩn của } A^{\mathsf T} Q)$
4. $C \leftarrow Q^{\mathsf T} A$, một ma trận cỡ $\ell \times n$
5. tính SVD $C = \tilde U \Sigma V^{\mathsf T}$ bằng @alg:svdc-bidiagonalize và @alg:svdc-golub-reinsch
6. trả về $k$ cột đầu của $Q \tilde U$ và của $V$, và $\sigma_1, \dots, \sigma_k$
:::

Các phép nhân với $A$ tốn $O(mn\ell)$ flop cho mỗi lượt. Dòng 3 chạy $q$ bước lũy thừa, thay $A$ bởi $(A A^{\mathsf T})^{q} A$ với các giá trị kỳ dị $\sigma_j^{2q + 1}$. Các cơ sở trực chuẩn lấy ở giữa giữ cho các hướng nhỏ không bị mất vì làm tròn. Kết quả là SVD cắt cụt của $Q Q^{\mathsf T} A$, nên sai số của nó theo chuẩn 2 không quá $\lVert A - Q Q^{\mathsf T} A \rVert_2 + \sigma_{k + 1}(Q Q^{\mathsf T} A) \le \lVert A - Q Q^{\mathsf T} A \rVert_2 + \sigma_{k + 1}$, và số hạng đầu là số hạng mà lựa chọn ngẫu nhiên kiểm soát.

::: proposition prop:svdc-randomized (Halko, Martinsson và Tropp) {lean="none: the mean over a Gaussian random matrix needs the moments of Gaussian matrices and of their pseudoinverses, which Mathlib does not have"}
Cho $k \ge 2$ và $p \ge 2$ với $k + p \le \min(m, n)$, và cho $Q$ lấy từ các dòng 1 và 2 của @alg:svdc-randomized. Khi đó trung bình theo $\Omega$ thỏa
$$ \mathbb{E} \, \lVert A - Q Q^{\mathsf T} A \rVert_F \le \Bigl( 1 + \frac{k}{p - 1} \Bigr)^{1/2} \Bigl( \sum_{j > k} \sigma_j^{2} \Bigr)^{1/2} . $$ {#eq:svdc-hmt}
:::

Đây là Định lý 10.5 của [@halko2011]. Phiên bản theo chuẩn phổ của nó là @eq:nla-halko của A2. Sai số tốt nhất với hạng $k$ theo chuẩn Frobenius là thừa số thứ hai, nên với $p = k + 1$ sai số trung bình không quá $\sqrt 2$ lần sai số tốt nhất. Phép thử `TestRandomized` lấy ma trận của A2, cỡ $200 \times 150$ với $\sigma_j = 0.85^{j - 1}$, và $k = 10$, $p = 5$. Kết quả hạng 10 có sai số phổ $1.18 \sigma_{11}$ khi không có bước lũy thừa và $1.001 \sigma_{11}$ khi có một bước.

::: check chk:svdc-rank
1. $\operatorname{rank}_\tau(A)$ bằng bao nhiêu với $\sigma(A) = (5, 2, 10^{-3}, 10^{-9})$ và $\tau = 10^{-6}$? Nó có thay đổi không nếu $A$ bị nhiễu bởi $E$ với $\lVert E \rVert_2 = 10^{-7}$?
2. SVD cắt cụt hạng 10 của một ma trận cỡ $1000 \times 800$ cần bao nhiêu số?
3. Với ma trận của @fig:svdc-image, $\lVert A - A_5 \rVert_2$ bằng bao nhiêu theo các giá trị kỳ dị?
:::
