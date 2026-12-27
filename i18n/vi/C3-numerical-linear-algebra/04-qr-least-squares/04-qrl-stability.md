---
title: QR Householder ổn định ngược
source: content/C3-numerical-linear-algebra/04-qr-least-squares/04-qrl-stability.md
source_hash: "84e42610"
translator: agent
reviewed_by: ""
---

A2 đã phát biểu rằng QR Householder ổn định ngược (@prop:nla-householder-stable) và để phần chứng minh cho tập này. Chứng minh gồm ba bổ đề, và ta theo [@higham2002], Chương 19.

## Các hằng số mà ta không theo dõi

Các hằng số trong các cận này phụ thuộc vào những chi tiết như cách tính chuẩn, nên ta ẩn chúng đi. Với một số nguyên $k$, đặt
$$ \tilde{\gamma}_k = \frac{c k u}{1 - c k u} , $$ {#eq:qrl-gamma-tilde}
trong đó $c$ là một hằng số nguyên nhỏ mà ta không nêu giá trị, và giá trị này có thể thay đổi từ dòng này sang dòng khác. Các quy tắc của @lem:bks-gamma-rules đúng với $\tilde{\gamma}_k$, với $c$ được tăng lên khi cần; nói riêng $(1 + \tilde{\gamma}_k)(1 + \tilde{\gamma}_j) \le 1 + \tilde{\gamma}_{k + j}$ và $j \tilde{\gamma}_k \le \tilde{\gamma}_{jk}$. Trong toàn bộ mục này, phép phản xạ cho một vectơ $x \in \mathbb{R}^m$ là $P = I - \beta v v^{\mathsf T}$ với $v = x - \alpha e_1$, $\alpha = -\operatorname{sign}(x_1) \lVert x \rVert_2$ và $\beta = 2/(v^{\mathsf T} v)$. Việc chuẩn hóa $v$ để $v_1 = 1$, như `House` làm, thêm một phép làm tròn vào mỗi phần tử và không thay đổi gì ở phần dưới.

## Một phép phản xạ

::: lemma lem:qrl-house-computed (Phép phản xạ được tính) {lean="none: mô hình làm tròn là một giả thiết về phần cứng, như trong A2"}
Cho $\hat{v}$ và $\hat{\beta}$ là vectơ và số được tính cho $x \in \mathbb{R}^m$ theo @eq:bks-model. Khi đó $\hat{v} = v + \Delta v$ với $\lvert \Delta v \rvert \le \tilde{\gamma}_m \lvert v \rvert$ theo từng phần tử, và $\hat{\beta} = \beta (1 + \tilde{\theta}_m)$ với $\lvert \tilde{\theta}_m \rvert \le \tilde{\gamma}_m$.
:::

::: proof
Các phần tử $v_i = x_i$ với $i \ge 2$ là chính xác. Chuẩn $\lVert x \rVert_2$ là một tổng của $m$ bình phương, tiếp theo là một phép lấy căn bậc hai, nên theo @lem:bks-gamma-rules nó được tính với sai số tương đối không quá $\gamma_{m + 2}$. Khi đó $\hat{\alpha} = \alpha (1 + \theta_{m + 2})$. Phần tử $v_1 = x_1 - \alpha$ là tổng của hai số cùng dấu, nên sai số tương đối của mỗi số hạng được chuyển sang tổng: $\hat{v}_1 = v_1 (1 + \theta_{m + 3})$. Cuối cùng $v^{\mathsf T} v = 2 \lVert x \rVert_2 (\lVert x \rVert_2 + \lvert x_1 \rvert)$ theo phép tính của @eq:qrl-beta, nên $\beta = 1/(\lVert x \rVert_2 (\lVert x \rVert_2 + \lvert x_1 \rvert))$. Số này được tạo từ chuẩn đã tính bằng một phép cộng hai số dương, một phép nhân và một phép chia, nên $\hat{\beta} = \beta (1 + \theta_{2m + 8})$, có dạng như đã khẳng định.
:::

Bổ đề tiếp theo là trọng tâm của chứng minh. Nó so sánh kết quả được tính với phép phản xạ chính xác $P$ cho vectơ $x$, chứ không với $\hat{P}$ được tính, vốn không trực giao.

::: lemma lem:qrl-apply-reflection (Áp dụng một phép phản xạ được tính) {lean="none: mô hình làm tròn là một giả thiết về phần cứng, như trong A2"}
Cho $b \in \mathbb{R}^m$, và cho $\hat{y}$ là kết quả của việc tính $b - \hat{\beta} (\hat{v}^{\mathsf T} b) \hat{v}$ theo @eq:bks-model, với $\hat{v}$ và $\hat{\beta}$ như trong @lem:qrl-house-computed. Khi đó
$$ \hat{y} = P b + f , \qquad \lVert f \rVert_2 \le \tilde{\gamma}_m \lVert b \rVert_2 . $$ {#eq:qrl-apply}
Điều này cũng đúng khi $b = x$ và chương trình gán phần tử đầu của $\hat{y}$ bằng $\hat{\alpha}$ và các phần tử còn lại bằng 0, thay vì tính chúng.
:::

::: proof
Theo @prop:bks-dot-order, tích vô hướng được tính là $(\hat{v} + \Delta)^{\mathsf T} b$ với $\lvert \Delta \rvert \le \gamma_m \lvert \hat{v} \rvert$. Với @lem:qrl-house-computed và các quy tắc cho $\tilde{\gamma}$, số được tính $\hat{s} = \operatorname{fl}(\hat{\beta} \, \hat{v}^{\mathsf T} b)$ và vectơ $\hat{s} \hat{v}$ thỏa mãn
$$ \lvert \operatorname{fl}(\hat{s} \hat{v}) - \beta (v^{\mathsf T} b) v \rvert \le \tilde{\gamma}_m \, \beta \, (\lvert v \rvert^{\mathsf T} \lvert b \rvert) \, \lvert v \rvert $$
theo từng phần tử. Chuẩn 2 của vế phải không quá $\tilde{\gamma}_m \beta \lVert v \rVert_2^{2} \lVert b \rVert_2 = 2 \tilde{\gamma}_m \lVert b \rVert_2$, theo bất đẳng thức Cauchy-Schwarz và $\beta \lVert v \rVert_2^{2} = 2$. Phép trừ cuối cùng $b_i - (\cdot)_i$ thêm một sai số tương đối không quá $u$ vào mỗi phần tử, nên nó thêm không quá $u (\lVert P b \rVert_2 + 2 \tilde{\gamma}_m \lVert b \rVert_2)$ vào sai số, và $\lVert P b \rVert_2 = \lVert b \rVert_2$. Tổng cộng không quá $\tilde{\gamma}_m \lVert b \rVert_2$ sau khi tăng $c$.

Với $b = x$, vectơ chính xác $P x$ là $\alpha e_1$. Chương trình lưu $\hat{\alpha} e_1$, và $\lvert \hat{\alpha} - \alpha \rvert \le \gamma_{m + 2} \lvert \alpha \rvert = \gamma_{m + 2} \lVert x \rVert_2$ theo chứng minh của @lem:qrl-house-computed. Vậy $f = (\hat{\alpha} - \alpha) e_1$ thỏa mãn cận này.
:::

## Một dãy các phép phản xạ

::: lemma lem:qrl-sequence (Một dãy các phép phản xạ)
Cho $P_1, \dots, P_r$ là các phép phản xạ chính xác cấp $m$, và cho $b_0 = b$ và $\hat{b}_k = P_k \hat{b}_{k - 1} + f_k$ với $\lVert f_k \rVert_2 \le \tilde{\gamma}_m \lVert \hat{b}_{k - 1} \rVert_2$. Khi đó
$$ \hat{b}_r = P_r \cdots P_1 (b + \Delta b) , \qquad \lVert \Delta b \rVert_2 \le \bigl( (1 + \tilde{\gamma}_m)^{r} - 1 \bigr) \lVert b \rVert_2 \le \tilde{\gamma}_{rm} \lVert b \rVert_2 . $$ {#eq:qrl-sequence}
:::

::: proof
Vì $P_k$ trực giao nên $\lVert \hat{b}_k \rVert_2 \le (1 + \tilde{\gamma}_m) \lVert \hat{b}_{k - 1} \rVert_2$, do đó $\lVert \hat{b}_{k - 1} \rVert_2 \le (1 + \tilde{\gamma}_m)^{k - 1} \lVert b \rVert_2$. Khai triển hệ thức truy hồi cho
$$ \hat{b}_r = P_r \cdots P_1 b + \sum_{k = 1}^{r} P_r \cdots P_{k + 1} f_k = P_r \cdots P_1 \Bigl( b + \sum_{k = 1}^{r} P_1 \cdots P_k f_k \Bigr) , $$
vì mỗi $P_i$ là nghịch đảo của chính nó. Tổng này là $\Delta b$. Chuẩn của nó không quá $\sum_{k} \tilde{\gamma}_m (1 + \tilde{\gamma}_m)^{k - 1} \lVert b \rVert_2 = ((1 + \tilde{\gamma}_m)^{r} - 1) \lVert b \rVert_2$, và $(1 + \tilde{\gamma}_m)^{r} \le 1 + \tilde{\gamma}_{rm}$ theo quy tắc tích cho $\tilde{\gamma}$, áp dụng $r - 1$ lần.
:::

::: lean lem:qrl-sequence
:::

Thừa số trực giao trong @eq:qrl-sequence không phụ thuộc vào $b$. Đây là điều làm cho cận trong định lý có tính theo cột.

## Định lý

::: theorem thm:qrl-householder-stable (QR Householder ổn định ngược) {lean="none: mô hình làm tròn là một giả thiết về phần cứng, như trong A2"}
Cho $A \in \mathbb{R}^{m \times n}$ với $m \ge n$, và cho $\hat{R}$ là thừa số tam giác trên mà @alg:qrl-householder-qr tính theo @eq:bks-model. Tồn tại một ma trận trực giao $Q \in \mathbb{R}^{m \times m}$ với
$$ A + \Delta A = Q \begin{bmatrix} \hat{R} \\ 0 \end{bmatrix} , \qquad \lVert \Delta a_j \rVert_2 \le \tilde{\gamma}_{mn} \lVert a_j \rVert_2 \quad (j = 1, \dots, n) . $$ {#eq:qrl-householder-stable}
Mỗi cột $\hat{q}_j$ mà chương trình tạo từ các phép phản xạ đã lưu thỏa mãn $\lVert \hat{q}_j - Q e_j \rVert_2 \le \tilde{\gamma}_{mn}$. Vậy ma trận cỡ $m \times n$ là $\hat{Q}$, gồm $n$ cột đầu, khác $n$ cột đầu của $Q$ không quá $\sqrt{n} \, \tilde{\gamma}_{mn}$ theo chuẩn Frobenius.
:::

::: proof
Bước $k$ của thuật toán tính $\hat{v}_k$ và $\hat{\beta}_k$ từ cột $k$ của ma trận được tính $\hat{A}^{(k)}$. Cho $P_k$ là phép phản xạ chính xác, cấp $m$, cho cột được tính đó: nó là ma trận đơn vị trên $k - 1$ tọa độ đầu và là $I - \beta v v^{\mathsf T}$ với $v$ và $\beta$ chính xác của vectơ $\hat{A}^{(k)}(k \colon m, k)$. Các ma trận $P_1, \dots, P_n$ phụ thuộc vào các sai số làm tròn, nhưng chúng cố định và chính xác. Đặt $Q = P_1 P_2 \cdots P_n$.

Cột $j$ của $A$ đi qua các bước $1, \dots, n$. Ở bước $k$, phép phản xạ được tính thay đổi nó ở các hàng $k$ tới $m$. Theo @lem:qrl-apply-reflection, cột mới bằng $P_k$ nhân cột cũ cộng một vectơ $f_k$ với $\lVert f_k \rVert_2 \le \tilde{\gamma}_m$ lần chuẩn của cột cũ. Với $k = j$, các phần tử mà chương trình gán, $\hat{\alpha}$ và các số 0, được phần thứ hai của bổ đề đó bao hàm. Với $k > j$, cột không bị thay đổi, và $f_k = 0$, vì $P_k$ không thay đổi các phần tử bằng 0 dưới hàng $j$. Vậy @lem:qrl-sequence áp dụng được với $r = n$, và cột $j$ của ma trận cuối cùng là $\hat{r}_j = Q^{\mathsf T} (a_j + \Delta a_j)$ với $\lVert \Delta a_j \rVert_2 \le \tilde{\gamma}_{nm} \lVert a_j \rVert_2$. Nhân với $Q$ cho @eq:qrl-householder-stable.

Chương trình tạo $\hat{Q}$ bằng cách áp dụng các phép phản xạ đã lưu theo thứ tự $n, \dots, 1$ vào các cột $e_j$ của ma trận đơn vị. Cùng lập luận đó với thứ tự đảo ngược cho $\hat{q}_j = P_1 \cdots P_n (e_j + \Delta e_j) = Q (e_j + \Delta e_j)$ với $\lVert \Delta e_j \rVert_2 \le \tilde{\gamma}_{mn}$. Cận theo chuẩn Frobenius suy ra bằng cách cộng các bình phương trên $n$ cột.
:::

Vậy $\hat{Q}$ trực giao tới độ chính xác làm việc bất kể điều kiện của $A$, và $\hat{Q} \hat{R}$ khác $A$ một lượng cỡ $\sqrt{n} \, \tilde{\gamma}_{mn} \lVert A \rVert_F$. Không phát biểu nào nói rằng $\hat{R}$ gần $R$ chính xác; sai số đó phụ thuộc vào điều kiện của $A$ (@thm:bks-forward-from-backward).

Cận $\tilde{\gamma}_{mn}$ là một trường hợp xấu nhất. Trên 10 ma trận Gauss ngẫu nhiên, từ $30 \times 10$ tới $75 \times 28$, phép kiểm thử `TestHouseholderQR` tìm được nhiều nhất là
$$ \frac{\lVert I - \hat{Q}^{\mathsf T} \hat{Q} \rVert_2}{n u} = 0.68 , \qquad \frac{\lVert A - \hat{Q} \hat{R} \rVert_F}{n u \lVert A \rVert_F} = 0.28 , $$
trong đó $\hat{Q}$ gồm $n$ cột đầu. Các hằng số $c m n$ của cận lớn hơn nhiều, vì các sai số làm tròn có dấu ngẫu nhiên triệt tiêu nhau một phần (@prop:bks-probabilistic).

## QR Givens

Ba bổ đề cũng đúng cho các phép quay (@exr:qrl-rotation-error), nên QR Givens cũng ổn định ngược, với một hằng số tăng theo số phép quay chạm tới một cột [@higham2002, Chapter 19].

::: check chk:qrl-stability
1. Tại sao @lem:qrl-apply-reflection so sánh $\hat{y}$ với $P$ chính xác cho $x$, mà không với ma trận $\hat{P}$ dựng từ $\hat{v}$ và $\hat{\beta}$?
2. Trong chứng minh của @thm:qrl-householder-stable, tại sao $Q$ như nhau với mọi cột $j$?
3. @thm:qrl-householder-stable có nói rằng $\lVert \hat{R} - R \rVert$ nhỏ không?
:::
