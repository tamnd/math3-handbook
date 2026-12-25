---
title: Định lý Eckart-Young-Mirsky
source: content/C5-data-analysis/03-pca/04-eym-milestone.md
source_hash: "db2c116d"
translator: agent
reviewed_by: ""
---

@prop:eym-reconstruction-error nói rằng $k$ thành phần đầu tiên dựng lại dữ liệu với sai số $\lVert X_c - A_k \rVert_F$. A1 đã chứng minh rằng không ma trận hạng $k$ nào làm tốt hơn theo chuẩn Frobenius và theo chuẩn 2 (@thm:eckart-young). Mục này chứng minh điều đó cho mọi chuẩn bất biến unita, chẳng hạn chuẩn hạt nhân. Phép xấp xỉ bằng các thành phần chính không phụ thuộc vào việc chọn chuẩn nào trong số các chuẩn này.

Cho $A$ là một ma trận thực $m \times n$, $\nu = \min(m, n)$, với các giá trị kỳ dị $\sigma_1 \ge \dots \ge \sigma_\nu \ge 0$. Viết $\sigma(A) = (\sigma_1(A), \dots, \sigma_\nu(A))$ khi cần nêu rõ ma trận, và $\sigma_i(A) = 0$ với $i > \nu$. Cho $A_k$ là SVD cắt cụt hạng $k$ của nó (@eq:svdc-ak). Với ma trận thực, unita nghĩa là trực giao. Vậy một chuẩn là [[unitarily-invariant-norm|bất biến unita]] khi $\lVert Q A Z \rVert = \lVert A \rVert$ với mọi $Q$ và $Z$ trực giao (@def:cond-unitarily-invariant). Các chuẩn Schatten và Ky Fan của @def:cond-schatten là các ví dụ.

## Hàm cỡ đối xứng

::: definition def:eym-symmetric-gauge (Hàm cỡ đối xứng)
Một hàm $\Phi : \mathbb{R}^\nu \to \mathbb{R}$ là một **hàm cỡ đối xứng** nếu nó là một chuẩn và $\Phi(Px) = \Phi(x)$ và $\Phi(Dx) = \Phi(x)$ với mọi $x$, mọi ma trận hoán vị $P$ và mọi ma trận chéo $D$ có các phần tử chéo $\pm 1$.
:::

::: lean def:eym-symmetric-gauge
:::

Các chuẩn $p$ của vectơ là các hàm cỡ đối xứng, với $1 \le p \le \infty$. Tổng của $j$ giá trị $\lvert x_i \rvert$ lớn nhất cũng vậy. Chuẩn $\lvert x_1 \rvert + 2 \lvert x_2 \rvert$ trên $\mathbb{R}^2$ không phải là hàm cỡ đối xứng, vì việc đổi chỗ hai phần tử làm thay đổi nó. @fig:eym-gauge vẽ ba quả cầu đơn vị.

::: figure fig:eym-gauge {fig=c5-eym-gauge width=0.55}
Các quả cầu đơn vị $\{ x : \Phi(x) \le 1 \}$ trong mặt phẳng của ba hàm cỡ đối xứng: chuẩn 1 (hình thoi), chuẩn 2 (hình tròn) và chuẩn max (hình vuông). Chúng ứng với các chuẩn hạt nhân, Frobenius và phổ của ma trận $2 \times 2$. Mỗi quả cầu đối xứng qua các trục và qua các đường chéo. Điểm $y = (0.8, 0.6)$ nằm trên đường tròn đơn vị, và hình hộp tô bóng $\lvert x_i \rvert \le \lvert y_i \rvert$ của nó nằm trong hình tròn. Ba giá trị cỡ của $y$ là $1.4$, $1$ và $0.8$.
:::

Mỗi chuẩn ma trận trong danh sách của ta là một hàm cỡ đối xứng của các giá trị kỳ dị. Chuẩn Frobenius là chuẩn 2 của $\sigma(A)$, chuẩn 2 là chuẩn max của $\sigma(A)$, và chuẩn hạt nhân là chuẩn 1. J. von Neumann đã chứng minh rằng điều này đúng với mọi chuẩn bất biến unita [@vonneumann1937]. Với $x \in \mathbb{R}^\nu$, gọi $\operatorname{diag}(x)$ là ma trận $m \times n$ có $x_1, \dots, x_\nu$ trên đường chéo và các số 0 ở những chỗ khác.

::: proposition prop:eym-ui-gauge (Von Neumann) {lean="none: thư viện này chỉ có chiều từ chuẩn sang hàm gauge, cho các ma trận vuông"}
Cho $\lVert \cdot \rVert$ là một chuẩn bất biến unita trên các ma trận thực $m \times n$. Khi đó $\Phi(x) = \lVert \operatorname{diag}(x) \rVert$ là một hàm cỡ đối xứng, và
$$ \lVert A \rVert = \Phi(\sigma(A)) \qquad \text{for every } A . $$ {#eq:eym-ui-gauge}
Ngược lại, với mọi hàm cỡ đối xứng $\Phi$ trên $\mathbb{R}^\nu$, hàm $A \mapsto \Phi(\sigma(A))$ là một chuẩn bất biến unita.
:::

::: proof
Ánh xạ $x \mapsto \operatorname{diag}(x)$ tuyến tính và đơn ánh, nên $\Phi$ là một chuẩn. Cho $P$ là một ma trận hoán vị cấp $\nu$. Gọi $\tilde P$ là ma trận hoán vị cấp $m$ tác động như $P$ trên $\nu$ tọa độ đầu và giữ nguyên các tọa độ còn lại, và $\tilde P'$ là ma trận tương tự cấp $n$. Khi đó $\operatorname{diag}(Px) = \tilde P \operatorname{diag}(x) \tilde P'^{\mathsf T}$, và cả hai thừa số đều trực giao, nên $\Phi(Px) = \Phi(x)$.

Tương tự, cho $D$ là ma trận chéo có các phần tử $\pm 1$, và $\tilde D = \operatorname{diag}(D, I_{m - \nu})$. Khi đó $\operatorname{diag}(Dx) = \tilde D \operatorname{diag}(x)$ với $\tilde D$ trực giao, nên $\Phi(Dx) = \Phi(x)$. Cuối cùng, cho $A = U \operatorname{diag}(\sigma(A)) V^{\mathsf T}$ là một SVD đầy đủ, với $U$ và $V$ trực giao. Khi đó $\lVert A \rVert = \lVert \operatorname{diag}(\sigma(A)) \rVert = \Phi(\sigma(A))$.

Với chiều ngược lại, $\Phi(\sigma(A))$ không đổi khi nhân với các thừa số trực giao, vì chúng không làm thay đổi $\sigma(A)$. Nó dương với $A \ne 0$, và $\sigma(cA) = \lvert c \rvert \sigma(A)$. Bất đẳng thức tam giác là phần khó. Nó suy ra từ bất đẳng thức vết von Neumann @eq:cond-trace-inequality, và @exr:eym-mirsky-gauge đề nghị bạn chứng minh.
:::

Chiều ngược lại cho thấy mỗi hàm cỡ đối xứng cho một chuẩn. Với các chuẩn Ky Fan, C3 đã chứng minh trực tiếp bất đẳng thức tam giác [@fan1951]. Ta cần thêm hai sự kiện. Sự kiện thứ nhất là một hàm cỡ tăng theo các trị tuyệt đối của các phần tử của nó.

::: proposition prop:eym-gauge-monotone (Hàm cỡ đơn điệu)
Cho $\Phi$ là một hàm cỡ đối xứng trên $\mathbb{R}^\nu$. Nếu $\lvert x_i \rvert \le \lvert y_i \rvert$ với $i = 1, \dots, \nu$, thì $\Phi(x) \le \Phi(y)$.
:::

::: proof
Việc đổi dấu không làm thay đổi $\Phi$, nên ta có thể giả sử $0 \le x_i \le y_i$ với mọi $i$. Ta thay đổi từng phần tử một. Cho $x$ và $y$ chỉ khác nhau ở phần tử $i$, với $0 \le x_i \le y_i$; khi $y_i = 0$ chúng bằng nhau. Đặt $t = x_i / y_i \in [0, 1]$, và cho $D_i$ đổi dấu phần tử $i$. Khi đó
$$ x = \frac{1 + t}{2} \, y + \frac{1 - t}{2} \, D_i y , $$
vì phần tử $i$ của vế phải là $\frac{1 + t}{2} y_i - \frac{1 - t}{2} y_i = t y_i$ và các phần tử khác là các phần tử của $y$. Bất đẳng thức tam giác cho $\Phi(x) \le \frac{1 + t}{2} \Phi(y) + \frac{1 - t}{2} \Phi(D_i y) = \Phi(y)$. Trong trường hợp tổng quát, đi từ $y$ đến $x$ qua $\nu$ bước như vậy, mỗi bước một phần tử, và $\Phi$ không tăng ở bước nào.
:::

::: lean prop:eym-gauge-monotone
:::

Hình hộp trong @fig:eym-gauge minh họa mệnh đề: mọi điểm có $\lvert x_i \rvert \le \lvert y_i \rvert$ đều nằm trong quả cầu chuẩn 2 có $y$ trên biên. Chứng minh chỉ dùng tính chất chuẩn và việc đổi dấu. Sự kiện thứ hai là một dạng của bất đẳng thức Weyl.

## Cột mốc

Cho $\operatorname{rank} B \le k$, nên $\sigma_{k+1}(B) = 0$. Bất đẳng thức Weyl @lem:weyl-singular với $X = A - B$, $Y = B$ và $j = k + 1$ cho $\sigma_{i+k}(A) \le \sigma_i(A - B) + \sigma_{k+1}(B)$. Vậy
$$ \sigma_i(A - B) \ge \sigma_{i+k}(A) , \qquad i = 1, \dots, \nu . $$ {#eq:eym-weyl-shift}
Một ma trận hạng $k$ có thể loại bỏ nhiều nhất $k$ giá trị kỳ dị. Giá trị kỳ dị thứ $i$ của phần còn lại ít nhất là $\sigma_{i+k}(A)$.

::: theorem thm:eym-mirsky-approximation (Định lý Eckart-Young-Mirsky) {lean="none: thư viện này chỉ có sai số của ma trận cắt cụt, chưa có việc đó là sai số nhỏ nhất"}
Cho $A$ là một ma trận thực $m \times n$ và $0 \le k < \nu$. Với mọi chuẩn bất biến unita có hàm cỡ $\Phi$ và mọi ma trận $m \times n$ $B$ có $\operatorname{rank} B \le k$,
$$ \lVert A - B \rVert \ge \lVert A - A_k \rVert = \Phi(\sigma_{k+1}, \dots, \sigma_\nu, 0, \dots, 0) . $$ {#eq:eym-mirsky}
:::

::: proof
Ma trận $A - A_k = \sum_{j > k} \sigma_j u_j v_j^{\mathsf T}$ có các giá trị kỳ dị $\sigma_{k+1}, \dots, \sigma_\nu$ và $k$ số 0. Vậy @prop:eym-ui-gauge cho đẳng thức trong @eq:eym-mirsky. Bây giờ cho $\operatorname{rank} B \le k$. Theo @eq:eym-weyl-shift, $\sigma_i(A - B) \ge \sigma_{i+k}(A) \ge 0$ với $i = 1, \dots, \nu$, trong đó $\sigma_{i+k}(A) = 0$ khi $i + k > \nu$. Vậy các phần tử của $\sigma(A - B)$ ít nhất bằng các phần tử của $(\sigma_{k+1}, \dots, \sigma_\nu, 0, \dots, 0)$. Theo @prop:eym-gauge-monotone và @prop:eym-ui-gauge,
$$ \lVert A - B \rVert = \Phi(\sigma(A - B)) \ge \Phi(\sigma_{k+1}, \dots, \sigma_\nu, 0, \dots, 0) = \lVert A - A_k \rVert . $$
:::

Đây là **định lý Eckart-Young-Mirsky**. C. Eckart và G. Young chứng minh trường hợp Frobenius năm 1936 [@eckart1936], và L. Mirsky chứng minh trường hợp tổng quát năm 1960 [@mirsky1960]. Nói bằng lời: xấp xỉ hạng $k$ tốt nhất theo mọi chuẩn bất biến unita là SVD cắt cụt, và sai số của nó là chuẩn của phần đuôi $(\sigma_{k+1}, \dots, \sigma_\nu)$ của các giá trị kỳ dị. Với chuẩn max của $\sigma$, đây là $\sigma_{k+1}$, và với chuẩn 2 của $\sigma$, nó là $(\sigma_{k+1}^2 + \dots + \sigma_\nu^2)^{1/2}$. Đây là hai trường hợp của @thm:eckart-young, mà A1 đã chứng minh bằng những cách khác.

Kết quả nhiễu loạn của Mirsky, @thm:svdc-mirsky, cho cận này trong một dòng. Đặt $E = B - A$, nên $A + E = B$. Khi đó $\lVert A - B \rVert \ge \lVert \Sigma(A) - \Sigma(B) \rVert$. Đường chéo của $\Sigma(A) - \Sigma(B)$ có các phần tử $\sigma_i(A) - \sigma_i(B)$ với $i \le k$ và $\sigma_i(A)$ với $i > k$. Vậy @prop:eym-gauge-monotone và một phép hoán vị cho $\lVert A - B \rVert \ge \Phi(\sigma_{k+1}, \dots, \sigma_\nu, 0, \dots, 0)$. Cả hai chứng minh dựa trên cùng một ý: các giá trị kỳ dị dịch chuyển không quá chuẩn của sự thay đổi.

## Hai hệ quả

::: corollary cor:eym-ky-fan (Các chuẩn Ky Fan) {lean="none: Mathlib không có phân tích giá trị kỳ dị của ma trận chữ nhật, nên không có các chuẩn Ky Fan và định lý Eckart-Young"}
Với $1 \le j \le \nu$ và $0 \le k < \nu$,
$$ \min_{\operatorname{rank} B \le k} \lVert A - B \rVert_{(j)} = \sigma_{k+1} + \sigma_{k+2} + \dots + \sigma_{k+j} , $$
trong đó $\sigma_i = 0$ khi $i > \nu$.
:::

::: proof
Chuẩn Ky Fan $j$ là $\Phi(\sigma(A))$ với $\Phi(x)$ là tổng của $j$ giá trị $\lvert x_i \rvert$ lớn nhất. Hàm $\Phi$ này là một hàm cỡ đối xứng, và @thm:eym-mirsky-approximation áp dụng được. $j$ phần tử lớn nhất của $(\sigma_{k+1}, \dots, \sigma_\nu, 0, \dots, 0)$ là $\sigma_{k+1}, \dots, \sigma_{k+j}$.
:::

::: corollary cor:eym-nuclear (Chuẩn hạt nhân và các chuẩn Schatten) {lean="none: Mathlib không có phân tích giá trị kỳ dị của ma trận chữ nhật, nên không có chuẩn hạt nhân và các chuẩn Schatten"}
Với $0 \le k < \nu$ và $1 \le p < \infty$,
$$ \min_{\operatorname{rank} B \le k} \lVert A - B \rVert_* = \sum_{j > k} \sigma_j , \qquad \min_{\operatorname{rank} B \le k} \lVert A - B \rVert_{S_p} = \Bigl( \sum_{j > k} \sigma_j^p \Bigr)^{1/p} . $$ {#eq:eym-nuclear}
:::

::: proof
Chuẩn Schatten $p$ là chuẩn $p$ của $\sigma(A)$, một hàm cỡ đối xứng, và chuẩn hạt nhân $\lVert A \rVert_*$ là trường hợp $p = 1$. Áp dụng @thm:eym-mirsky-approximation.
:::

## Tính duy nhất theo chuẩn Frobenius

Điểm cực tiểu không nhất thiết duy nhất. Với $A = \operatorname{diag}(2, 1)$ và $k = 1$, mọi $B = \operatorname{diag}(b, 0)$ với $1 \le b \le 3$ đều có $\lVert A - B \rVert_2 = 1$, giá trị nhỏ nhất (@exr:eym-two-norm-unique). Nếu $\sigma_k = \sigma_{k+1}$, bản thân SVD cắt cụt không duy nhất. Theo chuẩn Frobenius, đây là những trường hợp thất bại duy nhất.

::: theorem thm:eym-frobenius-unique (Tính duy nhất theo chuẩn Frobenius) {lean="none: Mathlib không có phân tích giá trị kỳ dị của ma trận chữ nhật, nên không có phép cắt cụt A_k và định lý Eckart-Young"}
Cho $1 \le k < \nu$ và $\sigma_k > \sigma_{k+1}$. Nếu $\operatorname{rank} B \le k$ và $\lVert A - B \rVert_F = \lVert A - A_k \rVert_F$, thì $B = A_k$.
:::

::: proof
Không gian cột của $B$ có số chiều nhiều nhất $k \le m$. Cho $P$ là phép chiếu trực giao hạng $k$ lên một không gian con số chiều $k$ của $\mathbb{R}^m$ chứa nó, nên $PB = B$. Viết $A - B = (I - P) A + (PA - B)$. Vì $(I - P)(PA - B) = 0$, hai số hạng trực giao với nhau theo tích trong vết, và
$$ \lVert A - B \rVert_F^2 = \lVert (I - P) A \rVert_F^2 + \lVert PA - B \rVert_F^2 \ge \lVert A \rVert_F^2 - \lVert PA \rVert_F^2 . $$ {#eq:eym-pythagoras}
Cho $u_1, \dots, u_m$ là các vectơ kỳ dị trái của một SVD đầy đủ, với $\sigma_j = 0$ khi $j > \nu$. Khi đó $\lVert PA \rVert_F^2 = \operatorname{tr}(P A A^{\mathsf T}) = \sum_j \sigma_j^2 w_j$ với $w_j = \lVert P u_j \rVert^2 \in [0, 1]$ và $\sum_j w_j = \operatorname{tr} P = k$. Vậy $\sum_{j \le k} (w_j - 1) = - \sum_{j > k} w_j$, và
$$ \sum_j \sigma_j^2 w_j - \sum_{j \le k} \sigma_j^2 \le \sigma_k^2 \sum_{j \le k} (w_j - 1) + \sigma_{k+1}^2 \sum_{j > k} w_j = (\sigma_{k+1}^2 - \sigma_k^2) \sum_{j > k} w_j \le 0 . $$
Cùng với @eq:eym-pythagoras, điều này cho $\lVert A - B \rVert_F^2 \ge \sum_{j > k} \sigma_j^2 = \lVert A - A_k \rVert_F^2$. Đẳng thức xảy ra theo giả thiết, nên đẳng thức xảy ra ở mọi bước. Vì $\sigma_{k+1}^2 < \sigma_k^2$, điều này buộc $w_j = 0$ với $j > k$, và khi đó $w_j = 1$ với $j \le k$. Vậy $P u_j = u_j$ với $j \le k$, và $P = U_k U_k^{\mathsf T}$. Đẳng thức trong @eq:eym-pythagoras cũng cho $B = PA = U_k U_k^{\mathsf T} A = A_k$.
:::

Chứng minh này cho trường hợp Frobenius của @thm:eym-mirsky-approximation một lần nữa, theo một con đường không dùng bất đẳng thức Weyl. Với các thành phần chính, nó nói điều sau. Nếu $\lambda_k > \lambda_{k+1}$, phép dựng lại từ $k$ thành phần đầu tiên là phép dựng lại tốt nhất duy nhất từ $k$ chiều.

## Kiểm tra trên các chữ số

@fig:eym-tail kiểm tra @thm:eym-mirsky-approximation trên các chữ số đã quy tâm $A = X_c$, một ma trận $1797 \times 64$ với $\lVert A \rVert_F = 1469.37$ và $\sigma_1 = 567.01$. Với mỗi $k$, chương trình lập $A - A_k$, tính các chuẩn của nó từ ma trận, và so sánh chúng với các phần đuôi của các giá trị kỳ dị. Chúng khớp nhau tới $10^{-9}$ tương đối so với $\lVert A \rVert_F$.

::: figure fig:eym-tail {fig=c5-eym-tail width=0.9}
Các sai số của SVD cắt cụt $A_k$ của các chữ số đã quy tâm $A = X_c$ với $k = 0, \dots, 40$. Các chấm là $\lVert A - A_k \rVert_F$ (trên) và $\lVert A - A_k \rVert_2$ (dưới), được tính từ ma trận $A - A_k$. Các đường cong là các phần đuôi $(\sum_{j > k} \sigma_j^2)^{1/2}$ và $\sigma_{k+1}$. Sai số Frobenius là 1355.57, 991.19, 751.79 và 477.71 tại $k = 1, 5, 10$ và 20, và sai số chuẩn 2 là 542.25, 325.82, 226.32 và 138.58.
:::

Tại $k = 13$, con số của @sec:eym-choose cho 80 phần trăm, ba sai số là
$$ \lVert A - A_{13} \rVert_2 = \sigma_{14} = 195.70 , \qquad \lVert A - A_{13} \rVert_F = 652.35 , \qquad \lVert A - A_{13} \rVert_* = 3696.86 . $$
Sai số Frobenius tương đối là $652.35 / 1469.37 = 0.4440$, và $1 - 0.4440^2 = 0.8029$ là tỉ lệ 80.29 phần trăm của @sec:eym-choose. Phép kiểm thử `TestEckartYoungTails` kiểm tra ba chuẩn so với các phần đuôi với $k = 1, 2, 5, 10, 13, 20$ và 29, tới $10^{-10}$ tương đối so với chuẩn của phần đuôi. Sai số theo chuẩn 2 giảm chậm hơn theo chuẩn Frobenius. Hạng 13 loại bỏ các hướng lớn nhất, nhưng mỗi hướng còn lại vẫn mang tới $\sigma_{14}$.

::: check chk:eym-milestone
1. Cho $A = \operatorname{diag}(4, 2, 1)$. Hãy tìm sai số nhỏ nhất của một xấp xỉ hạng 1 theo chuẩn 2, chuẩn Frobenius và chuẩn hạt nhân.
2. Hàm $\Phi(x) = \max(\lvert x_1 \rvert, \lvert x_2 \rvert) + \lvert x_1 + x_2 \rvert$ có phải là một hàm cỡ đối xứng trên $\mathbb{R}^2$ không?
3. Vì sao @thm:eym-frobenius-unique thất bại với $A = I_2$ và $k = 1$?
:::
