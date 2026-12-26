---
title: Ước lượng số điều kiện
source: content/C3-numerical-linear-algebra/03-lu-cholesky/06-luc-estimate.md
source_hash: "6823a752"
translator: agent
reviewed_by: ""
---

Cận của @thm:dls-wilkinson chỉ trở thành một cận sai số cho $\hat{x}$ thông qua số điều kiện, $\kappa_1(A) = \lVert A \rVert_1 \lVert A^{-1} \rVert_1$. Chuẩn $\lVert A \rVert_1$ là tổng cột lớn nhất của $\lvert A \rvert$ (@sec:cond-matrix-norms) và tốn $n^{2}$ phép toán. Chuẩn của nghịch đảo khó hơn. Tính $A^{-1}$ từ các nhân tử tốn khoảng $\frac{4}{3} n^{3}$ flop, gấp đôi phép phân tích, chỉ để biết một số mà chỉ bậc độ lớn của nó là quan trọng.

::: definition def:luc-condition-estimator (Bộ ước lượng số điều kiện) {lean="none: một định nghĩa không hình thức, vì nằm trong một hệ số vừa phải trong thực hành không phải là một điều kiện toán học"}
Một **bộ ước lượng số điều kiện** là một thuật toán tính, từ một phép phân tích của $A$ và $O(n^{2})$ phép toán thêm, một số $\gamma$ với $\gamma \le \lVert A^{-1} \rVert$ mà trong thực tế sai khác $\lVert A^{-1} \rVert$ không quá một thừa số vừa phải. Ước lượng của $\kappa(A)$ khi đó là $\lVert A \rVert \gamma$.
:::

Các bộ ước lượng đang được dùng cho một cận dưới. Một cận dưới thường chính xác là đủ tốt: một ước lượng lớn chứng minh rằng ma trận có điều kiện xấu.

## Phương pháp của Hager

W. Hager nhận thấy chuẩn 1 hợp với nhiệm vụ này [@hager1984]. Cho $B$ là một ma trận cấp $n$, trong cách dùng của ta $B = A^{-1}$, và xét hàm
$$ f(x) = \lVert B x \rVert_1 \quad \text{trên quả cầu} \quad \lVert x \rVert_1 \le 1 . $$
Hàm $f$ lồi, và giá trị lớn nhất của nó trên quả cầu là $\lVert B \rVert_1$. Quả cầu là bao lồi của $2n$ vectơ $\pm e_j$, và một hàm lồi trên một đa diện đạt giá trị lớn nhất tại một đỉnh. Ở đây $f(\pm e_j) = \lVert B e_j \rVert_1$ là tổng các giá trị tuyệt đối của cột $j$. Vậy nhiệm vụ là cực đại hóa một hàm lồi trên một đa diện. Hager leo lên theo gradient của nó. Đặt $y = B x$, gọi $\xi$ là vectơ các dấu của $y$, với $\xi_i = 1$ khi $y_i = 0$, và đặt $z = B^{\mathsf T} \xi$. Khi đó $\lVert \xi \rVert_\infty = 1$, nên với mọi $x'$
$$ f(x') \ge \xi^{\mathsf T} B x' = z^{\mathsf T} x' , \qquad f(x) = \xi^{\mathsf T} B x = z^{\mathsf T} x . $$ {#eq:luc-hager-linear}
Hàm tuyến tính $z^{\mathsf T} x'$ nằm dưới $f$ và chạm nó tại $x$. Giá trị lớn nhất của nó trên quả cầu là $\lVert z \rVert_\infty$, tại một đỉnh $e_j$ hoặc $-e_j$.

Phương pháp chỉ cần các tích với $B$ và với $B^{\mathsf T}$, và nó trả về một ước lượng $\gamma$ của $\lVert B \rVert_1$.

::: algorithm alg:luc-hager (Ước lượng chuẩn 1 của Hager)
1. $x \leftarrow (1/n, \dots, 1/n)$
2. lặp lại
3. | $y \leftarrow B x$, $\gamma \leftarrow \lVert y \rVert_1$, $\xi \leftarrow \operatorname{sign}(y)$, $z \leftarrow B^{\mathsf T} \xi$
4. | nếu $\lVert z \rVert_\infty \le z^{\mathsf T} x$, dừng và trả về $\gamma$
5. | $x \leftarrow e_j$, trong đó $\lvert z_j \rvert = \lVert z \rVert_\infty$
:::

Với $B = A^{-1}$, một tích $B x$ là một phép giải với các nhân tử của $A$ và $B^{\mathsf T} \xi$ là một phép giải với các nhân tử chuyển vị, nên mỗi bước tốn khoảng $4 n^{2}$ flop. Hàm `Hager` của gói `lu` dừng sau nhiều nhất năm bước.

::: theorem thm:luc-hager (Phương pháp của Hager) {lean="none: phát biểu nói về các bước của một thuật toán mà bài cho bằng mã giả, và Mathlib không mô hình hóa nó"}
Trong số học chính xác, @alg:luc-hager có các tính chất sau.

1. Mọi ước lượng đều thỏa $\gamma \le \lVert B \rVert_1$.
2. Ước lượng tăng ngặt từ bước này sang bước kế tiếp, và phương pháp dừng sau nhiều nhất $n + 1$ bước.
3. Nếu nó dừng tại $x$ và không phần tử nào của $B x$ bằng 0, thì $x$ là một cực đại địa phương của $f$ trên quả cầu.
:::

::: proof
1. Mỗi $x$ của thuật toán có $\lVert x \rVert_1 = 1$, nên $\gamma = \lVert B x \rVert_1 \le \lVert B \rVert_1$.
2. Giả sử phương pháp không dừng tại $x$, tức là $\lvert z_j \rvert > z^{\mathsf T} x = f(x)$, và chuyển tới $e_j$. Áp dụng @eq:luc-hager-linear cho $x' = \pm e_j$, với dấu của $z_j$: $f(e_j) = f(\pm e_j) \ge \lvert z_j \rvert > f(x)$. Vậy các giá trị của $f$ tăng ngặt. Sau bước đầu tiên, mỗi $x$ là một trong $n$ vectơ $e_j$, và không vectơ nào có thể quay lại, vì giá trị của nó sẽ phải lớn hơn chính nó. Vậy có nhiều nhất $n$ bước sau bước đầu tiên.
3. Nếu không phần tử nào của $y = B x$ bằng 0, các dấu của $B x'$ bằng các dấu của $y$ với mọi $x'$ gần $x$, và khi đó $f(x') = \xi^{\mathsf T} B x' = z^{\mathsf T} x'$. Theo phép kiểm tra dừng, $z^{\mathsf T} x' \le \lVert z \rVert_\infty \lVert x' \rVert_1 \le z^{\mathsf T} x = f(x)$ với mọi $x'$ như vậy trong quả cầu.
:::

Một cực đại địa phương không nhất thiết là cực đại toàn cục, và phần 3 không nói gì khi $B x$ có một phần tử bằng không. Vậy ước lượng có thể quá nhỏ. N. Higham đã cải tiến phương pháp cho LAPACK. Ông dừng khi vectơ các dấu lặp lại. Ông cũng so sánh kết quả với $\lVert B v \rVert_1 / \lVert v \rVert_1$ cho thêm một vectơ $v$ có các phần tử đổi dấu xen kẽ và độ lớn tăng dần, điều này phòng ngừa các trường hợp xấu đã biết [@higham1988].

@fig:luc-hager cho thấy phương pháp trên ma trận $B = \begin{pmatrix} 1 & 2 \\ -3 & 1 \end{pmatrix}$, với $\lVert B \rVert_1 = 4$. Từ $x = (\frac12, \frac12)$, ta được $y = (\frac32, -1)$, $\gamma = \frac52$, $\xi = (1, -1)$ và $z = (4, 1)$. Vì $\lVert z \rVert_\infty = 4 > z^{\mathsf T} x = \frac52$, phương pháp chuyển tới $e_1$. Ở đó $y = (1, -3)$, $\gamma = 4$, $\xi = (1, -1)$ và lại $z = (4, 1)$, và $z^{\mathsf T} e_1 = 4 = \lVert z \rVert_\infty$, nên nó dừng với chuẩn chính xác.

::: figure fig:luc-hager {fig=c3-luc-hager width=0.8}
Phương pháp của Hager trên $B = \begin{pmatrix} 1 & 2 \\ -3 & 1 \end{pmatrix}$. Quả cầu đơn vị của chuẩn 1 là hình vuông có các đỉnh $\pm e_1$ và $\pm e_2$. Các đường xám là các đường mức $f(x) = \lVert B x \rVert_1 = 1, 2, 3$. Phương pháp bắt đầu tại $(\frac12, \frac12)$, nơi $f = \frac52$, và chuyển tới đỉnh $e_1$ (màu nhấn), nơi $f = 4 = \lVert B \rVert_1$. Các đỉnh $\pm e_2$ có $f = 3$.
:::

## Ước lượng tốt tới mức nào?

Phép kiểm thử `TestHager` áp dụng phương pháp cho nghịch đảo của ma trận Hilbert $H_n$ từ các nhân tử của $H_n$, và so sánh với $\lVert H_n^{-1} \rVert_1$ được tính trong số học hữu tỉ. Với $n \le 8$, ước lượng khớp với chuẩn chính xác tới sáu chữ số, và với $n = 9$, 10, 11 và 12, các tỉ số là 0.999997, 0.999897, 0.9975 và 0.931. Mọi lần chạy đều dừng sau hai bước. Các mất mát khi $n$ lớn đến từ các nhân tử, vì $\kappa_1(H_{12}) \approx 4 \cdot 10^{16}$. Sự chính xác khi $n$ nhỏ đến từ các dấu kiểu bàn cờ của $H_n^{-1}$ (@exr:luc-hager-sign).

Với 200 ma trận ngẫu nhiên cấp 20 có các phần tử chuẩn tắc tiêu chuẩn, ước lượng của $\lVert A^{-1} \rVert_1$ chính xác trong 166 trường hợp. Tỉ số trung bình giữa ước lượng và chuẩn là 0.970, tỉ số nhỏ nhất là 0.206, và không ước lượng nào vượt quá chuẩn. Một ước lượng sai khác không quá một thừa số 5 là đủ tốt để quyết định nên tin bao nhiêu chữ số của $\hat{x}$.

::: check chk:luc-estimate
1. Chạy @alg:luc-hager bằng tay trên $B = \begin{pmatrix} 2 & 0 \\ 0 & 1 \end{pmatrix}$.
2. Vì sao phương pháp dùng chuẩn 1 mà không dùng chuẩn 2?
3. Một ước lượng $\kappa_1(A) = 10^{12}$ nói gì về một nghiệm được tính trong độ chính xác kép?
:::
