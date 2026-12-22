---
title: Lời giải
source: content/C5-data-analysis/03-pca/solutions.md
source_hash: "6fe2de3a"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:eym-opening
1. Các cột đã quy tâm của ba điểm ảnh này bằng 0, nên cột $l$ của $S$ bằng 0 với mỗi điểm ảnh. Khi đó $S e_l = 0$, và ba vectơ đơn vị $e_l$ của các điểm ảnh này là các vectơ riêng ứng với trị riêng 0.
2. Dữ liệu đã quy tâm được nhân với 2, nên $S$ được nhân với 4. Các trị riêng được nhân với 4, còn các vectơ riêng giữ nguyên. Vậy các hướng chính và các tỉ lệ phương sai không thay đổi.
3. Không. Theo @thm:best-subspace, hai hướng chính đầu tiên giữ nhiều phương sai nhất trong mọi mặt phẳng, và trong dạng @eq:eym-trace-max giá trị lớn nhất của $\operatorname{tr}(W^{\mathsf T} S W)$ là $\lambda_1 + \lambda_2$.
:::

::: answer chk:eym-svd
1. $\lambda_j = \sigma_j^2 / (n - 1)$ cho $36 / 9 = 4$, $9 / 9 = 1$ và 0. Tỉ lệ của thành phần thứ nhất là $4 / 5 = 0.8$.
2. SVD phải còn đúng: $X_c = U \Sigma V^{\mathsf T}$ đòi hỏi $u_j = X_c v_j / \sigma_j$. Nếu $v_j$ đổi dấu mà $u_j$ thì không, số hạng $\sigma_j u_j v_j^{\mathsf T}$ đổi dấu, và tích không còn là $X_c$ nữa.
3. Nó chéo hóa ma trận Gram $G = X_c X_c^{\mathsf T}$, cấp 50, thay cho $S$ cấp 10000.
:::

::: answer chk:eym-choose
1. Tổng các trị riêng là vết. Mỗi phần tử trên đường chéo của một ma trận tương quan là tương quan của một biến với chính nó, tức là 1. Vậy vết bằng $p$.
2. Trung bình của các trị riêng là $4.5729 / 4 = 1.1432$. Chỉ có $\lambda_1 = 4.2282$ lớn hơn nó, nên quy tắc Kaiser giữ lại một thành phần.
3. Trị riêng lớn nhất của một ma trận hiệp phương sai mẫu là phương sai mẫu lớn nhất trên mọi hướng đơn vị. Vậy nó ít nhất bằng phương sai mẫu của mỗi cột. Mỗi phương sai này có trung bình là phương sai thật, nên trung bình của trị riêng lớn nhất ít nhất cũng lớn bằng vậy, và trong thực tế thì lớn hơn.
:::

::: answer chk:eym-milestone
1. Các giá trị kỳ dị là 4, 2 và 1, và ma trận tốt nhất là $\operatorname{diag}(4, 0, 0)$. Các sai số là 2 theo chuẩn 2, $\sqrt{2^2 + 1^2} = \sqrt 5$ theo chuẩn Frobenius và $2 + 1 = 3$ theo chuẩn hạt nhân.
2. Không. Nó là một chuẩn và việc đổi chỗ các phần tử không làm nó thay đổi, nhưng việc đổi dấu thì có: $\Phi(1, -1) = 1$ và $\Phi(1, 1) = 3$.
3. Ở đây $\sigma_1 = \sigma_2 = 1$, nên điều kiện $\sigma_k > \sigma_{k+1}$ không thỏa. Với mọi vectơ đơn vị $u$, ma trận $u u^{\mathsf T}$ có hạng 1, và $I - u u^{\mathsf T}$ có chuẩn Frobenius bằng 1, sai số nhỏ nhất. Vậy có vô số xấp xỉ tốt nhất.
:::

::: answer chk:eym-stability
1. Một vectơ tải chỉ được xác định sai khác dấu, nên $v_j$ và $-v_j$ mô tả cùng một thành phần. Góc giữa các đường thẳng không phụ thuộc vào các dấu này.
2. Vì $0.1 \le g / 2$, dạng thứ hai cho $\sin \theta_{\max} \le 2 \cdot 0.1 / 1 = 0.2$.
3. Không gian sinh bởi hai vectơ riêng đầu tiên của $S$. Nó ổn định theo @thm:eym-direction-stability với $k = 2$, vì khe $\lambda_2(\Sigma) - \lambda_3(\Sigma)$ dương. Từng hướng riêng lẻ $v_1$ và $v_2$ thì không ổn định.
:::

::: answer chk:eym-mds
1. Các trung bình hàng và trung bình chung đều bằng $\frac12$, nên @eq:eym-double-centre cho $b_{11} = b_{22} = \frac14$ và $b_{12} = -\frac14$. Trị riêng $\frac12$ có vectơ riêng $(1, -1) / \sqrt 2$, và co giãn cổ điển cho các điểm $\frac12$ và $-\frac12$, cách nhau 1.
2. Vì $J \mathbf{1} = 0$, ta được $B \mathbf{1} = -\frac12 J D J \mathbf{1} = 0$.
3. Theo chứng minh của @thm:eym-torgerson, $B = (JY)(JY)^{\mathsf T}$ với $Y$ cỡ $100 \times 5$. Vậy $\operatorname{rank} B \le 5$.
:::

::: answer chk:eym-beyond
1. Các phần tử của $h_j$ là tương quan của biến $j$ với hai điểm thành phần chính đầu tiên. Với đủ $p$ thành phần, các điểm cho đúng $Z = U \Sigma V^{\mathsf T}$, và các bình phương tương quan của biến $j$ với mọi điểm có tổng bằng phương sai 1 của nó. Vậy hai bình phương đầu tiên có tổng nhiều nhất là 1.
2. $\hat \sigma^2 = (1 + 1 + 1) / 3 = 1$. Với $R = I$, các cột của $\hat W$ có bình phương độ dài $6 - 1 = 5$ và $3 - 1 = 2$. Với các $R$ khác, các cột thay đổi, còn tổng các bình phương độ dài vẫn bằng 7.
3. Các thành phần chính cực tiểu hóa tổng bình phương các phần dư. Một phần dư cỡ 10 thêm 100 vào tổng, còn một phần dư cỡ 1 thêm 1. Vậy một điểm ở xa nặng ký ngang với nhiều điểm ở gần, và mặt phẳng tốt nhất xoay về phía nó.
:::

## Lời giải

::: solution exr:eym-iris-share
Tổng phương sai là $4.2282 + 0.2427 + 0.0782 + 0.0238 = 4.5729$. Các tỉ lệ là 92.46, 5.31, 1.71 và 0.52 phần trăm. Một thành phần giữ 92.46 phần trăm và hai thành phần giữ 97.77 phần trăm, nên hai thành phần giữ được 95 phần trăm.
:::

::: solution exr:eym-rank-one
Ma trận đối xứng, có các trị riêng 4 và 2 với các vectơ riêng $(1, 1) / \sqrt 2$ và $(1, -1) / \sqrt 2$. Cả hai trị riêng đều dương, nên $A = U \Sigma U^{\mathsf T}$ là một SVD với $\Sigma = \operatorname{diag}(4, 2)$ và $U = V$ là ma trận của các vectơ riêng này. Khi đó
$$ A_1 = 4 \cdot \frac12 \begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix} = \begin{pmatrix} 2 & 2 \\ 2 & 2 \end{pmatrix} , \qquad A - A_1 = \begin{pmatrix} 1 & -1 \\ -1 & 1 \end{pmatrix} . $$
Ma trận $A - A_1$ có một giá trị kỳ dị khác không duy nhất $\sigma_2 = 2$. Vậy cả hai sai số đều bằng 2.
:::

::: solution exr:eym-double-centre
Các bình phương khoảng cách cho
$$ D = \begin{pmatrix} 0 & 1 & 9 \\ 1 & 0 & 4 \\ 9 & 4 & 0 \end{pmatrix} , \qquad r = \bigl( \tfrac{10}{3}, \tfrac53, \tfrac{13}{3} \bigr) , \qquad m = \tfrac{28}{9} . $$
Khi đó @eq:eym-double-centre cho
$$ B = \frac19 \begin{pmatrix} 16 & 4 & -20 \\ 4 & 1 & -5 \\ -20 & -5 & 25 \end{pmatrix} = y y^{\mathsf T} , \qquad y = \bigl( -\tfrac43, -\tfrac13, \tfrac53 \bigr) . $$
Vậy $B$ có hạng 1. Trị riêng của nó là $\lVert y \rVert^2 = \frac{42}{9} = \frac{14}{3}$ với vectơ riêng $y / \lVert y \rVert$. Co giãn cổ điển cho $Y_1 = y$ sai khác dấu: các điểm $-\frac43$, $-\frac13$ và $\frac53$. Đây là các điểm đã cho, dịch đi trung bình $\frac43$ của chúng.
:::

::: solution exr:eym-ky-fan-small
Với $n - 1 = 149$, các giá trị kỳ dị là $\sqrt{149 \cdot 4.2282} = 25.10$, $6.01$, $3.41$ và $1.88$. Theo @thm:eym-mirsky-approximation và các hệ quả của nó, các sai số nhỏ nhất là $\sigma_2 = 6.01$ theo chuẩn 2 và $(\sigma_2^2 + \sigma_3^2 + \sigma_4^2)^{1/2} = 7.17$ theo chuẩn Frobenius. Chúng là $\sigma_2 + \sigma_3 + \sigma_4 = 11.31$ theo chuẩn hạt nhân và $\sigma_2 + \sigma_3 = 9.43$ theo chuẩn Ky Fan 2. Ma trận $A_1 = \sigma_1 u_1 v_1^{\mathsf T} = X_c v_1 v_1^{\mathsf T}$, bản dựng lại của các bông hoa đã quy tâm từ thành phần thứ nhất, đạt được cả bốn. Phép kiểm thử `TestIrisEigenvalues` kiểm tra các giá trị này.
:::

::: solution exr:eym-gauge-monotone
Ta chứng tỏ bằng quy nạp theo $\nu$ rằng $x$ là một tổ hợp lồi của các vectơ $D y$. Với $\nu = 1$, đặt $t = x_1 / y_1$ nếu $y_1 > 0$ và $t = 1$ nếu $y_1 = 0$. Khi đó $x_1 = \frac{1 + t}{2} y_1 + \frac{1 - t}{2} (-y_1)$.

Cho bước quy nạp, viết $x = (x', x_\nu)$ và $y = (y', y_\nu)$ với $x', y' \in \mathbb{R}^{\nu - 1}$. Theo giả thiết quy nạp, $x' = \sum_{D'} c_{D'} D' y'$ với $c_{D'} \ge 0$ và $\sum c_{D'} = 1$. Theo trường hợp $\nu = 1$, $x_\nu = a y_\nu + (1 - a)(-y_\nu)$ với $0 \le a \le 1$. Khi đó
$$ x = \sum_{D'} c_{D'} \Bigl( a \begin{pmatrix} D' y' \\ y_\nu \end{pmatrix} + (1 - a) \begin{pmatrix} D' y' \\ -y_\nu \end{pmatrix} \Bigr) , $$
là một tổ hợp lồi của các vectơ $D y$ với các trọng số $c_{D'} a$ và $c_{D'} (1 - a)$.

Một chuẩn là hàm lồi, và $\Phi(D y) = \Phi(y)$ với mọi $D$. Vậy $\Phi(x) \le \sum_D c_D \Phi(D y) = \Phi(y)$.
:::

::: solution exr:eym-ui-gauge
1. Ở đây $\nu = 2$ và $\operatorname{diag}(x)$ là ma trận $2 \times 3$ với các hàng $(x_1, 0, 0)$ và $(0, x_2, 0)$. Lấy
$$ \tilde P = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} , \qquad \tilde P' = \begin{pmatrix} 0 & 1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 1 \end{pmatrix} . $$
Thừa số $\tilde P$ đổi chỗ các hàng và $\tilde P'^{\mathsf T}$ đổi chỗ hai cột đầu tiên. Vậy $\tilde P \operatorname{diag}(x) \tilde P'^{\mathsf T}$ có các hàng $(x_2, 0, 0)$ và $(0, x_1, 0)$, tức là $\operatorname{diag}(Px)$.
2. Các giá trị kỳ dị của $\operatorname{diag}(1, 0)$ và của $\operatorname{diag}(0, 1)$ đều là $(1, 0)$, nên $N$ bằng $\Phi(1, 0) = 1$ với cả hai. Các giá trị kỳ dị của tổng $I$ của chúng là $(1, 1)$, và $N(I) = 3$. Vì $3 > 1 + 1$, bất đẳng thức tam giác không thỏa.
:::

::: solution exr:eym-gram-trick
Từ SVD rút gọn, $G = U \Sigma V^{\mathsf T} V \Sigma U^{\mathsf T} = U \Sigma^2 U^{\mathsf T}$, vì $V^{\mathsf T} V = I_r$. Vậy $G u_j = \sigma_j^2 u_j$ với $j \le r$, và $G$ bằng 0 trên phần bù trực giao của các cột của $U$. Tiếp theo, $X_c^{\mathsf T} u_j = V \Sigma U^{\mathsf T} u_j = \sigma_j v_j$, cho ta công thức thứ nhất của @eq:eym-gram-trick. Cuối cùng, $X_c v_j = U \Sigma V^{\mathsf T} v_j = \sigma_j u_j$.

Việc lập $G$ tốn khoảng $n^2 p = 2 \cdot 10^8$ phép toán, và các trị riêng của nó tốn cỡ $n^3 = 10^6$. Việc lập $S$ tốn khoảng $n p^2 = 4 \cdot 10^{10}$, và các trị riêng của nó tốn cỡ $p^3 = 8 \cdot 10^{12}$. Vậy con đường qua $G$ nhanh hơn khoảng $4 \cdot 10^4$ lần.
:::

::: solution exr:eym-two-norm-unique
$A - B = \operatorname{diag}(2 - b, 1)$ có chuẩn 2 bằng $\max(\lvert 2 - b \rvert, 1)$. Giá trị này bằng $\sigma_2 = 1$, sai số nhỏ nhất theo @thm:eym-mirsky-approximation, khi và chỉ khi $1 \le b \le 3$. Sai số Frobenius $\sqrt{(2 - b)^2 + 1}$ chỉ nhỏ nhất khi $b = 2$, tức là khi $B = A_1$. @thm:eym-frobenius-unique chỉ khẳng định tính duy nhất theo chuẩn Frobenius, và ở đó $\sigma_1 = 2 > \sigma_2 = 1$ cho một $B = A_1$ tốt nhất duy nhất. Theo chuẩn 2, xấp xỉ tốt nhất không nhất thiết duy nhất.
:::

::: solution exr:eym-standardize
Mỗi cột của $Z$ có phương sai 1, nên mỗi phần tử trên đường chéo của $R$ bằng 1, và các trị riêng của $R$ có tổng bằng $\operatorname{tr} R = p$. Trung bình của chúng là 1, và quy tắc Kaiser giữ lại các thành phần lớn hơn trung bình. Với dữ liệu chim cánh cụt, $2.754 + 0.773 + 0.365 + 0.108 = 4.000 = p$.

Trên ma trận hiệp phương sai, ngưỡng là trung bình $\operatorname{tr}(S) / p$. Với khối lượng tính bằng g, các trị riêng xấp xỉ $6.43 \cdot 10^5$, 51.54, 16.04 và 2.34, với trung bình 160840.63. Quy tắc Kaiser giữ lại một thành phần. Thành phần này giữ 99.99 phần trăm phương sai, và vectơ tải của nó gần như là trục khối lượng. Với khối lượng tính bằng kg, các trị riêng là 213.44, 16.12, 2.37 và 0.15, với trung bình 58.02. Quy tắc Kaiser lại giữ một thành phần, với 91.97 phần trăm phương sai, nhưng giờ chiều dài vây có vectơ tải lớn nhất.

Vậy số thành phần vẫn như cũ, nhưng thành phần đó đo một biến khác. Một phép đổi đơn vị nhân một phương sai với một hằng số và có thể quyết định biến nào áp đảo. Đó là lý do các biến có đơn vị khác nhau được chuẩn hóa trước. Phép kiểm thử `TestPenguinUnits` kiểm tra các số thành phần, các tỉ lệ và các vectơ tải này.
:::

::: solution exr:eym-schatten-direct
Theo @eq:eym-weyl-shift, $\sigma_i(A - B) \ge \sigma_{i+k}(A) \ge 0$, với $\sigma_{i+k}(A) = 0$ khi $i + k > \nu$. Vì $t \mapsto t^p$ tăng trên $[0, \infty)$,
$$ \lVert A - B \rVert_{S_p}^p = \sum_{i=1}^{\nu} \sigma_i(A - B)^p \ge \sum_{i=1}^{\nu - k} \sigma_{i+k}(A)^p = \sum_{j > k} \sigma_j^p . $$
Với chuẩn 2, $\lVert A - B \rVert_2 = \sigma_1(A - B) \ge \sigma_{k+1}(A)$, trường hợp $i = 1$. Trong cả hai trường hợp, $A_k$ đạt được cận. Các lập luận này thay thế @prop:eym-gauge-monotone, vì bước đơn điệu được làm theo từng số hạng. Chúng cũng thay thế @prop:eym-ui-gauge, vì C3 đã viết các chuẩn này dưới dạng hàm của các giá trị kỳ dị.
:::

::: solution exr:eym-frobenius-unique
1. Ở đây $\sigma_1 = \sigma_2 = 1$ và $\sigma_3 = 0$, nên sai số nhỏ nhất với hạng 1 là 1. Với một vectơ đơn vị $w$ trong không gian sinh bởi $e_1$ và $e_2$, ta có $A w = w$, nên $B = w w^{\mathsf T}$ có hạng 1. Khi đó $A - B$ là phép chiếu trực giao lên đường thẳng trong mặt phẳng này vuông góc với $w$, có chuẩn Frobenius bằng 1. Vậy mỗi $B$ như vậy là một xấp xỉ tốt nhất, và chúng đều khác nhau.
2. Cho $P$ là phép chiếu trực giao lên không gian cột của $B$, nên $PB = B$. Như trong @eq:eym-pythagoras, $\lVert A - B \rVert_F^2 = \lVert (I - P) A \rVert_F^2 + \lVert PA - B \rVert_F^2$. Ma trận $PA$ có các cột nằm trong không gian cột của $B$, nên hạng của nó nhiều nhất là $k$, và $\lVert A - PA \rVert_F \le \lVert A - B \rVert_F$. Nếu $B$ là một xấp xỉ tốt nhất thì đẳng thức xảy ra, nên $\lVert PA - B \rVert_F = 0$ và $B = PA$.
:::

::: solution exr:eym-torgerson
1. Ta có $B \mathbf{1} = 0$. Các vectơ riêng $q_1, \dots, q_r$ ứng với các trị riêng khác không, nên chúng trực giao với $\mathbf{1}$, một vectơ riêng ứng với trị riêng 0. Vậy $\mathbf{1}^{\mathsf T} Q_r = 0$ và $\mathbf{1}^{\mathsf T} Y = \mathbf{1}^{\mathsf T} Q_r \Lambda_r^{1/2} = 0$.
2. Khoảng cách giữa các điểm khác nhau là dương. Ba điểm bất kỳ trong bốn điểm tạo thành hai cặp kề nhau và một cặp đối diện, với các cạnh 1, 1 và 2. Vì $2 \le 1 + 1$, bất đẳng thức tam giác đúng, nên đây là một mêtric. Với các điểm xếp theo thứ tự của chu trình,
$$ D = \begin{pmatrix} 0 & 1 & 4 & 1 \\ 1 & 0 & 1 & 4 \\ 4 & 1 & 0 & 1 \\ 1 & 4 & 1 & 0 \end{pmatrix} . $$
Mọi trung bình hàng và trung bình chung đều bằng $\frac32$, nên $b_{ij} = -\frac12 (d_{ij} - \frac32)$. Vậy $B$ là ma trận vòng có hàng đầu tiên $(\frac34, \frac14, -\frac54, \frac14)$. Các vectơ riêng của nó là $(1, \omega, \omega^2, \omega^3)$ với $\omega = 1, \mathrm{i}, -1, -\mathrm{i}$. Các trị riêng là $\frac34 + \frac14 \omega - \frac54 \omega^2 + \frac14 \omega^3$, tức là 0, 2, $-1$ và 2. Trị riêng $-1$ âm, nên theo @thm:eym-torgerson không có các điểm nào trong bất kỳ $\mathbb{R}^k$ nào có các khoảng cách này.
:::

::: solution exr:eym-direction-stability
Đặt $\varepsilon = \lVert S - \Sigma \rVert_2$. Theo @cor:man-weyl, $\lvert \lambda_k(S) - \lambda_k(\Sigma) \rvert \le \varepsilon$, nên $\lambda_k(S) \ge \lambda_k(\Sigma) - \varepsilon$. Khi đó $\delta = \lambda_k(S) - \lambda_{k+1}(\Sigma) \ge g - \varepsilon \ge g / 2$ khi $\varepsilon \le g / 2$. Khẳng định thứ nhất cho $\lVert \sin \Theta(\Gamma_k, V_k) \rVert_2 \le \varepsilon / \delta \le 2 \varepsilon / g$.

Với $\Sigma = \operatorname{diag}(1, 0)$, khe là $g = 1$, và hướng thứ nhất là $e_1$. Đặt $S = \operatorname{diag}(\frac12, \frac12 + \varepsilon)$. Khi đó $S - \Sigma = \operatorname{diag}(-\frac12, \frac12 + \varepsilon)$ có chuẩn 2 bằng $\frac12 + \varepsilon$. Trị riêng lớn nhất của $S$ là $\frac12 + \varepsilon$ với vectơ riêng $e_2$, nên $\sin \theta = 1$. Vậy với mọi $\varepsilon > 0$, hướng thứ nhất xoay một góc vuông, và không có cận nào nhỏ hơn 1 còn đúng khi $\lVert S - \Sigma \rVert_2 > g / 2$.
:::

::: solution exr:eym-mirsky-gauge
Hàm $\Phi^D$ là chuẩn đối ngẫu của $\Phi$ (@def:cond-dual-norm), nên nó là một chuẩn. Cho $Q$ là một ma trận hoán vị hoặc một ma trận chéo có các phần tử $\pm 1$. Khi đó $Q$ trực giao, và $\Phi(Q^{\mathsf T} x) = \Phi(x)$, nên
$$ \Phi^D(Q y) = \max_{\Phi(x) \le 1} (Q^{\mathsf T} x)^{\mathsf T} y = \max_{\Phi(x') \le 1} x'^{\mathsf T} y = \Phi^D(y) . $$
Vậy $\Phi^D$ là một hàm cỡ đối xứng. Công thức $\Phi(x) = \max \{ x^{\mathsf T} y : \Phi^D(y) \le 1 \}$ nói rằng đối ngẫu của $\Phi^D$ là $\Phi$, đó chính là @prop:cond-dual-dual. Theo định nghĩa của $\Phi^D$, $x^{\mathsf T} y \le \Phi(x) \Phi^D(y)$ với mọi $x$ và $y$.

Cho $\Phi^D(\sigma(B)) \le 1$. Theo @eq:cond-trace-inequality,
$$ \operatorname{tr}(B^{\mathsf T} A) \le \sum_i \sigma_i(A) \sigma_i(B) \le \Phi(\sigma(A)) \, \Phi^D(\sigma(B)) \le \Phi(\sigma(A)) . $$
Để có đẳng thức, chọn $y$ với $\Phi^D(y) \le 1$ và $\sigma(A)^{\mathsf T} y = \Phi(\sigma(A))$, vectơ như vậy tồn tại theo @prop:cond-dual-dual. Cho $A = U \operatorname{diag}(\sigma(A)) V^{\mathsf T}$ là một SVD đầy đủ, và $B = U \operatorname{diag}(y) V^{\mathsf T}$. Các giá trị kỳ dị của $B$ là các $\lvert y_i \rvert$ theo thứ tự giảm dần, nên $\Phi^D(\sigma(B)) = \Phi^D(y) \le 1$ nhờ tính đối xứng của $\Phi^D$. Và $\operatorname{tr}(B^{\mathsf T} A) = \sum_i y_i \sigma_i(A) = \Phi(\sigma(A))$. Điều này chứng minh công thức.

Bây giờ $\operatorname{tr}(B^{\mathsf T} (A + A')) = \operatorname{tr}(B^{\mathsf T} A) + \operatorname{tr}(B^{\mathsf T} A')$. Lấy giá trị lớn nhất theo $B$ ở vế trái, và chặn mỗi số hạng ở vế phải bằng giá trị lớn nhất của riêng nó. Ta được $\Phi(\sigma(A + A')) \le \Phi(\sigma(A)) + \Phi(\sigma(A'))$.
:::

::: solution exr:eym-ppca
Đặt $C = W W^{\mathsf T} + \sigma^2 I$. Vi phân của $\log \det C$ là $\operatorname{tr}(C^{-1} \, dC)$, và vi phân của $\operatorname{tr}(C^{-1} S_n)$ là $-\operatorname{tr}(C^{-1} \, dC \, C^{-1} S_n)$. Với $dC = dW \, W^{\mathsf T} + W \, dW^{\mathsf T}$, ta được
$$ d \ell = -n \operatorname{tr} \bigl( W^{\mathsf T} (C^{-1} - C^{-1} S_n C^{-1}) \, dW \bigr) . $$
Tại một điểm dừng, $C^{-1} W = C^{-1} S_n C^{-1} W$. Nhân với $C$ để được $W = S_n C^{-1} W$.

Cho $W = U L R^{\mathsf T}$ với $U$ cỡ $p \times q$ có các cột trực chuẩn, $L = \operatorname{diag}(l_1, \dots, l_q)$ và $R$ trực giao. Khi đó $C U = U (L^2 + \sigma^2 I)$, nên $C^{-1} U = U (L^2 + \sigma^2 I)^{-1}$. Phương trình trở thành $S_n U (L^2 + \sigma^2 I)^{-1} L R^{\mathsf T} = U L R^{\mathsf T}$. Nhân với $R$ và so sánh cột $j$. Với $l_j > 0$, điều này cho $S_n u_j = (l_j^2 + \sigma^2) u_j$. Vậy $u_j$ là một vectơ riêng của $S_n$ ứng với một trị riêng $\lambda$, và $l_j^2 = \lambda - \sigma^2$.

Để tìm giá trị lớn nhất, cho $c_1 \ge \dots \ge c_p$ là các trị riêng của $C$. Chúng là $\sigma^2 + l_i^2$ với $i \le q$, theo một thứ tự nào đó, và $\sigma^2$ với $i > q$. Áp dụng @eq:cond-trace-inequality cho $S_n$ và ma trận nửa xác định dương $c_p^{-1} I - C^{-1}$, có các trị riêng $c_p^{-1} - c_i^{-1}$ theo thứ tự giảm dần. Ta được $\operatorname{tr}(C^{-1} S_n) \ge \sum_i \lambda_i / c_i$, với đẳng thức khi $C$ có các vectơ riêng $v_i$ theo cùng thứ tự. Vậy
$$ -\frac{2 \ell}{n} - p \log 2 \pi \ge \sum_{i \le q} \Bigl( \log c_i + \frac{\lambda_i}{c_i} \Bigr) + \sum_{i > q} \Bigl( \log \sigma^2 + \frac{\lambda_i}{\sigma^2} \Bigr) . $$
Hàm $c \mapsto \log c + \lambda / c$ đạt giá trị nhỏ nhất tại $c = \lambda$. Với $c_i \ge \sigma^2$, lựa chọn tốt nhất là $c_i = \max(\lambda_i, \sigma^2)$ với $i \le q$.

Gọi vế phải với lựa chọn này là $h(\sigma^2)$. Với $s = \sigma^2 \le \lambda_q$, $h(s) = \sum_{i \le q} (\log \lambda_i + 1) + (p - q) \log s + \sum_{i > q} \lambda_i / s$. Đạo hàm của nó chỉ bằng không tại $s = \hat \sigma^2 = \frac{1}{p - q} \sum_{i > q} \lambda_i$, và $\hat \sigma^2 \le \lambda_{q+1} < \lambda_q$. Với $s > \lambda_q$, mỗi số hạng của $h$ phụ thuộc vào $s$ có dạng $\log s + \lambda_i / s$ với $\lambda_i < s$, và đạo hàm $(s - \lambda_i) / s^2$ của nó dương. Vậy $h$ nhỏ nhất tại $\hat \sigma^2$, với $c_i = \lambda_i$ khi $i \le q$.

Vậy giá trị lớn nhất đạt được khi lấy $q$ trị riêng lớn nhất, với $l_i^2 = \lambda_i - \hat \sigma^2$, và các cột của $U$ sinh ra cùng không gian với $v_1, \dots, v_q$. Điều này cho $\hat W = V_q (\Lambda_q - \hat \sigma^2 I)^{1/2} R$ với một $R$ trực giao. Điều kiện $\lambda_q > \lambda_{q+1}$ làm cho không gian con này duy nhất.
:::

::: solution exr:eym-digits-tails
1. Các con số là 13, 21 và 29 thành phần, với 80.29 phần trăm phương sai tại $k = 13$.
2. Với mỗi $k$, ba chuẩn của $X_c - A_k$ khớp với $\sigma_{k+1}$, $(\sum_{j > k} \sigma_j^2)^{1/2}$ và $\sum_{j > k} \sigma_j$ với sai lệch trong phạm vi $10^{-9}$ so với $\lVert X_c \rVert_F$. Phép kiểm thử `TestEckartYoungTails` kiểm tra điều này cho bảy giá trị của $k$.
3. Với $\sigma_1 = 567.01$, $\lVert X_c \rVert_F = 1469.37$ và $\lVert X_c \rVert_* = 8175.50$, các sai số tương đối tại $k = 13$ là $195.70 / 567.01 = 0.3451$ theo chuẩn 2, $652.35 / 1469.37 = 0.4440$ theo chuẩn Frobenius và $3696.86 / 8175.50 = 0.4522$ theo chuẩn hạt nhân. Sai số theo chuẩn Ky Fan 2 là $\sigma_{14} + \sigma_{15} = 373.68$, theo @cor:eym-ky-fan.
:::

::: solution exr:eym-cities-chord
1. $B$ có 10 trị riêng dương, 9 trị riêng âm và trị riêng 0 ứng với $\mathbf{1}$. Vậy các khoảng cách theo đường tròn lớn không phải là khoảng cách giữa các điểm của bất kỳ $\mathbb{R}^k$ nào.
2. Khoảng cách dây cung là độ dài đoạn thẳng nối hai điểm của mặt cầu trong $\mathbb{R}^3$. Vậy theo @thm:eym-torgerson, $B$ nửa xác định dương với hạng nhiều nhất là 3, và phép tính tìm ra ba trị riêng dương và 17 trị riêng bằng 0 sai khác sai số làm tròn. Các điểm $Y_3$ cho lại các khoảng cách dây cung với sai lệch $10^{-9}$ km.
3. Hai trị riêng lớn nhất giữ 75.07 phần trăm tổng các trị riêng dương, và ba trị riêng lớn nhất giữ 95.42 phần trăm.
:::

::: solution exr:eym-lean-trace
```lean
import Mathlib.Analysis.Matrix.Spectrum

theorem eym_trace_eq_sum_eigenvalues {n : Type*} [Fintype n] [DecidableEq n]
    (S : Matrix n n ℝ) (hS : S.IsHermitian) :
    S.trace = ∑ i, hS.eigenvalues i := by
  simpa using hS.trace_eq_sum_eigenvalues
```
Bổ đề `Matrix.IsHermitian.trace_eq_sum_eigenvalues` phát biểu $\operatorname{tr} S = \sum_i \lambda_i$ với mỗi $\lambda_i$ thực được ép kiểu sang các vô hướng. Trên $\mathbb{R}$, phép ép kiểu là ánh xạ đồng nhất, và `simpa` loại bỏ nó.
:::
