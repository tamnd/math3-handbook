---
title: Bài toán đặt không chỉnh và chỉnh hóa
source: content/C3-numerical-linear-algebra/05-singular-value-decomposition/06-svdc-regularization.md
source_hash: "4b2846ae"
translator: agent
reviewed_by: ""
---

Quay lại tín hiệu bị mờ của @sec:svdc-opening. Hàm `Problem` lấy tín hiệu $x$ có một bậc hình hộp trên $(0.2, 0.45)$ và một ụ trơn tại 0.7. Nó lập $b = A x + e$ với ma trận làm mờ @eq:svdc-blur và nhiễu $e$ có chuẩn $10^{-3} \lVert A x \rVert = 3.98 \cdot 10^{-3}$.

## Vì sao nghiệm ngây thơ thất bại

Ma trận không suy biến, nên $A^{-1} b$ tồn tại. Trong SVD $A = U \Sigma V^{\mathsf T}$, nó có dạng
$$ A^{-1} b = \sum_{i = 1}^{n} \frac{u_i^{\mathsf T} b}{\sigma_i} v_i = x + \sum_{i = 1}^{n} \frac{u_i^{\mathsf T} e}{\sigma_i} v_i . $$ {#eq:svdc-naive}
Nhiễu không có hướng ưu tiên, nên các hệ số $u_i^{\mathsf T} e$ của nó đều có độ lớn khoảng $\lVert e \rVert / \sqrt{64} = 5.0 \cdot 10^{-4}$. Khi chia cho $\sigma_i$, vốn giảm xuống dưới $10^{-16}$, chúng nhấn chìm $x$. Một đồ thị của $\lvert u_i^{\mathsf T} b \rvert$ theo $\sigma_i$ cho thấy dữ liệu có thể hỗ trợ được tới đâu (@fig:svdc-picard).

::: figure fig:svdc-picard {fig=c3-svdc-picard width=0.9}
Đồ thị Picard của bài toán làm mờ: $\sigma_i$ (đường đen), $\lvert u_i^{\mathsf T} b \rvert$ (các chấm màu nhấn) và tỉ số của chúng (các vòng tròn), trên thang lôgarit. Đường nét đứt là mức nhiễu $\lVert e \rVert / 8 = 5.0 \cdot 10^{-4}$. Các hệ số đi theo $\sigma_i$ xuống tới mức này rồi ở gần nó, và các tỉ số tăng vượt quá $10^{12}$.
:::

Với $i$ nhỏ, các hệ số $u_i^{\mathsf T} b$ giảm nhanh hơn $\sigma_i$, và các tỉ số giảm, nhỏ nhất tại $i = 17$. Các giá trị $\sigma_i$ cắt mức nhiễu tại $i = 29$. Từ đó trở đi, $u_i^{\mathsf T} b$ phần lớn là nhiễu, với trung vị $4.0 \cdot 10^{-4}$ trên $i > 30$, và các tỉ số tăng như $1/\sigma_i$. Hansen đặt tên cho tính chất của dữ liệu chính xác làm cho phần đầu hoạt động được [@hansen1990].

::: definition def:svdc-picard (Điều kiện Picard rời rạc) {lean="none: một định nghĩa không hình thức, vì sự suy giảm trung bình phía trên mức nhiễu không phải là một điều kiện toán học"}
Cho $A = U \Sigma V^{\mathsf T}$, và cho $b_{\mathrm{ex}} = A x_{\mathrm{ex}}$ là vế phải chính xác. Dữ liệu thỏa **điều kiện Picard rời rạc** nếu các hệ số $\lvert u_i^{\mathsf T} b_{\mathrm{ex}} \rvert$ giảm nhanh hơn các giá trị kỳ dị $\sigma_i$, tính trung bình, chừng nào $\sigma_i$ còn nằm trên mức nhiễu.
:::

Dưới điều kiện này, các số hạng đầu của @eq:svdc-naive mang tín hiệu và các số hạng cuối mang nhiễu. Một phương pháp tốt giữ các số hạng đầu và làm giảm các số hạng còn lại.

## Các bộ lọc

Một nghiệm được lọc có dạng
$$ x_\varphi = \sum_{i = 1}^{n} \varphi_i \, \frac{u_i^{\mathsf T} b}{\sigma_i} \, v_i $$ {#eq:svdc-filtered}
với các hệ số lọc $0 \le \varphi_i \le 1$. SVD cắt cụt hạng $k$ lấy $\varphi_i = 1$ với $i \le k$ và $\varphi_i = 0$ với các chỉ số lớn hơn, nên $x_k$ là nghiệm $A_k^{+} b$ của bài toán với $A_k$ thay cho $A$. Với tín hiệu bị mờ, hạng tốt nhất là $k = 23$, với sai số tương đối $\lVert x_k - x \rVert / \lVert x \rVert = 0.157$. Bộ lọc thứ hai thì trơn.

::: definition def:svdc-tikhonov (Chỉnh hóa Tikhonov)
Cho $A$ là một ma trận thực cỡ $m \times n$, $b \in \mathbb R^{m}$ và $\lambda > 0$. Trong **chỉnh hóa Tikhonov**, nghiệm $x_\lambda$ cực tiểu hóa
$$ \lVert A x - b \rVert_2^{2} + \lambda^{2} \lVert x \rVert_2^{2} . $$ {#eq:svdc-tikhonov}
Số $\lambda$ là tham số chỉnh hóa.
:::

::: lean def:svdc-tikhonov
:::

Tikhonov đề xuất phương pháp này năm 1963 cho các phương trình tích phân [@tikhonov1963]. Trong thống kê, cùng phương pháp này là hồi quy ridge [@hoerl1970].

::: proposition prop:svdc-tikhonov-stacked (Tikhonov dưới dạng bình phương tối thiểu)
Với $\lambda > 0$, $x_\lambda$ là nghiệm bình phương tối thiểu duy nhất của
$$ \min_x \, \Bigl\lVert \begin{pmatrix} A \\ \lambda I \end{pmatrix} x - \begin{pmatrix} b \\ 0 \end{pmatrix} \Bigr\rVert_2 , $$ {#eq:svdc-stacked}
và nó là nghiệm của $(A^{\mathsf T} A + \lambda^{2} I) x = A^{\mathsf T} b$.
:::

::: proof
Bình phương của chuẩn trong @eq:svdc-stacked là $\lVert A x - b \rVert^{2} + \lVert \lambda x \rVert^{2}$, tức là @eq:svdc-tikhonov. Ma trận xếp chồng có các cột độc lập của $\lambda I$, nên nghiệm bình phương tối thiểu là duy nhất và là nghiệm của hệ phương trình chuẩn (@thm:normal-equations). Ma trận Gram của nó là $A^{\mathsf T} A + \lambda^{2} I$, và tích của nó với $(b, 0)$ là $A^{\mathsf T} b$.
:::

::: lean prop:svdc-tikhonov-stacked
:::

Vậy QR Householder của ma trận xếp chồng cỡ $(m + n) \times n$ tính được $x_\lambda$ mà không cần lập ra $A^{\mathsf T} A$ (@exr:svdc-stacked).

::: theorem thm:svdc-filter (Tikhonov là một bộ lọc) {lean="none: phát biểu được viết theo các hệ số của một SVD đầy đủ cùng các vectơ kỳ dị, và Mathlib không có SVD của ma trận chữ nhật"}
Cho $A = U \Sigma V^{\mathsf T}$ là một SVD với các giá trị kỳ dị $\sigma_1, \dots, \sigma_n$, $m \ge n$, và $\lambda > 0$. Khi đó $x_\lambda$ là nghiệm được lọc @eq:svdc-filtered với
$$ \varphi_i = \frac{\sigma_i^{2}}{\sigma_i^{2} + \lambda^{2}} , $$ {#eq:svdc-tik-filter}
trong đó số hạng bằng 0 khi $\sigma_i = 0$. Với $c_i = u_i^{\mathsf T} b$ và $b_\perp$ là phần của $b$ nằm ngoài không gian sinh bởi $u_1, \dots, u_n$,
$$ \lVert x_\lambda \rVert_2^{2} = \sum_{\sigma_i > 0} \Bigl( \frac{\varphi_i c_i}{\sigma_i} \Bigr)^{2} , \qquad \lVert A x_\lambda - b \rVert_2^{2} = \sum_{i = 1}^{n} \bigl( (1 - \varphi_i) c_i \bigr)^{2} + \lVert b_\perp \rVert_2^{2} . $$ {#eq:svdc-lnorms}
:::

::: proof
Viết $x = V y$. Vì $V$ trực giao, $\lVert x \rVert = \lVert y \rVert$, và $U^{\mathsf T}(A x - b)$ có các phần tử $\sigma_i y_i - c_i$ với $i \le n$ và các phần tử của $-U^{\mathsf T} b_\perp$ ở phần còn lại. Vậy @eq:svdc-tikhonov bằng
$$ \sum_{i = 1}^{n} \bigl( (\sigma_i y_i - c_i)^{2} + \lambda^{2} y_i^{2} \bigr) + \lVert b_\perp \rVert^{2} . $$
Mỗi số hạng phụ thuộc vào một $y_i$, và đạo hàm $2 \sigma_i (\sigma_i y_i - c_i) + 2 \lambda^{2} y_i$ của nó triệt tiêu tại $y_i = \sigma_i c_i / (\sigma_i^{2} + \lambda^{2}) = \varphi_i c_i / \sigma_i$. Số hạng này là một hàm bậc hai lồi ngặt, nên đây là cực tiểu của nó. Khi đó $\sigma_i y_i - c_i = -(1 - \varphi_i) c_i$, và điều này cho @eq:svdc-lnorms.
:::

@fig:svdc-filter so sánh hai bộ lọc. Tikhonov giữ các thành phần có $\sigma_i \gg \lambda$ và nhân các thành phần có $\sigma_i \ll \lambda$ với khoảng $\sigma_i^{2} / \lambda^{2}$. Khi đó số hạng nhiễu $\varphi_i (u_i^{\mathsf T} e) / \sigma_i$ vào khoảng $\sigma_i (u_i^{\mathsf T} e) / \lambda^{2}$, một lượng nhỏ.

::: figure fig:svdc-filter {fig=c3-svdc-filter width=0.8}
Các hệ số lọc như các hàm của $\sigma$ với $\lambda = 10^{-3}$. SVD cắt cụt giữ các giá trị $\sigma_i > \lambda$ có dạng bậc thang (đen). Chỉnh hóa Tikhonov có đường cong trơn (màu nhấn), bằng $\tfrac12$ tại $\sigma = \lambda$, trên 0.99 khi $\sigma \ge 10 \lambda$ và dưới 0.01 khi $\sigma \le \lambda / 10$.
:::

## Đường cong L

Nếu $\lambda$ quá nhỏ, nhiễu áp đảo, và tại $\lambda = 10^{-6}$ sai số $\lVert x_\lambda - x \rVert / \lVert x \rVert$ lớn hơn 98. Nếu $\lambda$ quá lớn, tín hiệu bị làm trơn mất. Khi $\lambda$ tăng, chuẩn phần dư tăng và chuẩn nghiệm giảm (@exr:svdc-lcurve). Khi vẽ hai chuẩn này theo nhau trên các thang lôgarit, chúng vạch ra **đường cong L**, được đặt tên theo hình dạng của nó. Hansen đề xuất lấy góc, tức điểm có độ cong lớn nhất, làm tham số [@hansen1992].

::: algorithm alg:svdc-tikhonov (Chỉnh hóa Tikhonov với đường cong L)
1. tính SVD $A = U \Sigma V^{\mathsf T}$ và $c = U^{\mathsf T} b$
2. với $\lambda$ trên một lưới $\lambda_1 < \dots < \lambda_N$, cách đều theo $\log \lambda$:
3. | $\varphi_i \leftarrow \sigma_i^{2} / (\sigma_i^{2} + \lambda^{2})$, và $\rho_j$, $\eta_j \leftarrow$ hai chuẩn của @eq:svdc-lnorms
4. tìm các đạo hàm của $p = \log \rho$ và $q = \log \eta$ theo $\log \lambda$ bằng sai phân
5. $j^{*} \leftarrow$ chỉ số của độ cong lớn nhất $(p' q'' - p'' q') / (p'^{2} + q'^{2})^{3/2}$
6. trả về $\lambda_{j^{*}}$ và $x_{\lambda_{j^{*}}} = \sum_i \varphi_i (c_i / \sigma_i) v_i$
:::

Sau SVD, mỗi $\lambda$ tốn $O(n)$ flop, nên một lưới mịn là rẻ. Các hàm `LCurve` và `Corner` thực hiện các dòng 2 tới 5.

Trong @fig:svdc-lcurve, góc cho sai số tương đối 0.205. Giá trị $\lambda$ tốt nhất trên lưới, $5.37 \cdot 10^{-3}$, cho 0.162, và SVD cắt cụt tốt nhất cho 0.157. Hai giá trị này cần $x$ chính xác, thứ mà một bài toán thực tế không có. Góc là một phương pháp kinh nghiệm, và nó thất bại khi đường cong không có góc rõ ràng.

::: figure fig:svdc-lcurve {fig=c3-svdc-lcurve width=0.85}
Đường cong L của bài toán làm mờ với 601 giá trị $\lambda = 10^{-6 + j/100}$: $\lVert x_\lambda \rVert$ theo $\lVert A x_\lambda - b \rVert$, trên các thang lôgarit. Góc (màu nhấn) nằm tại $\lambda = 9.77 \cdot 10^{-4}$, với phần dư $3.05 \cdot 10^{-3}$, $\lVert x_\lambda \rVert = 4.46$ và sai số tương đối 0.205. Vòng tròn rỗng đánh dấu $\lambda$ có sai số nhỏ nhất.
:::

::: check chk:svdc-regularization
1. Vì sao các hệ số $\lvert u_i^{\mathsf T} b \rvert$ trong @fig:svdc-picard ngừng giảm ở gần $5 \cdot 10^{-4}$?
2. Hệ số Tikhonov bằng bao nhiêu khi $\sigma = 3 \lambda$?
3. Với nhiều giá trị $\lambda$, cách nào rẻ hơn: một SVD, hay một QR của @eq:svdc-stacked cho mỗi $\lambda$?
:::
