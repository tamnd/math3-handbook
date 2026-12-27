---
title: Chuẩn và số điều kiện
source: content/A1-linear-algebra/13-svd/04-norms.md
source_hash: "117684af"
translator: agent
reviewed_by: ""
---

Một ma trận lớn đến mức nào? Với một vectơ, câu trả lời là độ dài của nó. Với một ma trận, có hai câu trả lời tự nhiên, và các giá trị kỳ dị cho cả hai.

::: definition def:spectral-norm (Chuẩn phổ)
**Chuẩn phổ** của một ma trận thực $A$ cỡ $m \times n$ là hệ số lớn nhất mà $A$ kéo giãn một vectơ,
$$ \lVert A \rVert = \max_{\mathbf{x} \neq \mathbf{0}} \frac{\lVert A\mathbf{x} \rVert}{\lVert \mathbf{x} \rVert} = \max_{\lVert \mathbf{x} \rVert = 1} \lVert A\mathbf{x} \rVert . $$
:::

::: lean def:spectral-norm
:::

::: definition def:frobenius-norm (Chuẩn Frobenius)
**Chuẩn Frobenius** của $A$ là độ dài của $A$ khi xem nó như một danh sách gồm $mn$ số,
$$ \lVert A \rVert_F = \Big( \sum_{i=1}^{m} \sum_{j=1}^{n} a_{ij}^2 \Big)^{1/2} = \sqrt{\operatorname{tr}(A^{\mathsf T}A)} . $$
:::

::: lean def:frobenius-norm
:::

Hai công thức của $\lVert A \rVert_F$ trùng nhau vì phần tử thứ $j$ trên đường chéo của $A^{\mathsf T}A$ là bình phương độ dài của cột $j$ của $A$. Cả hai chuẩn đều có ba tính chất của độ dài: $\lVert A \rVert \ge 0$, dấu bằng chỉ xảy ra khi $A = 0$, $\lVert cA \rVert = |c|\,\lVert A \rVert$, và bất đẳng thức tam giác $\lVert A + B \rVert \le \lVert A \rVert + \lVert B \rVert$. Với chuẩn Frobenius, đây là bất đẳng thức tam giác trong $\mathbb{R}^{mn}$. Với chuẩn phổ, nó suy ra từ $\lVert (A + B)\mathbf{x} \rVert \le \lVert A\mathbf{x} \rVert + \lVert B\mathbf{x} \rVert$. Chuẩn phổ còn thỏa mãn $\lVert A\mathbf{x} \rVert \le \lVert A \rVert\,\lVert \mathbf{x} \rVert$ và $\lVert AB \rVert \le \lVert A \rVert\,\lVert B \rVert$.

::: theorem thm:norm-sigma (Chuẩn qua các giá trị kỳ dị)
Cho $A$ có các giá trị kỳ dị $\sigma_1 \ge \dots \ge \sigma_p$. Khi đó
$$ \lVert A \rVert = \sigma_1 \qquad\text{và}\qquad \lVert A \rVert_F = \sqrt{\sigma_1^2 + \sigma_2^2 + \dots + \sigma_p^2} . $$ {#eq:norm-sigma}
Cả hai chuẩn không đổi khi nhân $A$ bên trái hoặc bên phải với một ma trận trực giao.
:::

::: proof
Theo @eq:svd-length-squared, $\lVert A\mathbf{x} \rVert^2 = \mathbf{x}^{\mathsf T}A^{\mathsf T}A\mathbf{x}$. Trên các vectơ đơn vị $\mathbf{x}$, đây là thương Rayleigh của ma trận đối xứng $A^{\mathsf T}A$, và theo @thm:rayleigh, giá trị lớn nhất của nó là trị riêng lớn nhất $\lambda_1 = \sigma_1^2$. Vậy $\lVert A \rVert = \sigma_1$. Công thức của $\lVert A \rVert_F$ là nội dung của @exr:svd-norm-sigma. Nhân với các ma trận trực giao không làm thay đổi các giá trị kỳ dị, vì khi $Q$ và $R$ trực giao, $(QAR)^{\mathsf T}(QAR) = R^{\mathsf T}A^{\mathsf T}AR$ có các trị riêng của $A^{\mathsf T}A$.
:::

::: lean thm:norm-sigma
:::

Với ví dụ xuyên suốt $A = \begin{bmatrix} 3 & 0 \\ 4 & 5 \end{bmatrix}$, chuẩn phổ là $\sigma_1 = 3\sqrt5 \approx 6.71$, độ dài của bán trục dài nhất của elip trong @fig:circle-ellipse. Chuẩn Frobenius là $\sqrt{9 + 16 + 25} = \sqrt{50}$, và quả thật $\sigma_1^2 + \sigma_2^2 = 45 + 5 = 50$. Chuẩn phổ luôn không vượt quá chuẩn Frobenius, và chuẩn Frobenius không vượt quá $\sqrt{p}$ lần chuẩn phổ.

::: remark rem:frobenius-cheap
Chuẩn Frobenius tốn $mn$ phép nhân và không cần phân tích nào. Chuẩn phổ cần giá trị kỳ dị lớn nhất. Trong thực hành, người ta thường ước lượng nó bằng vài bước của phương pháp lũy thừa ở @sec:power-method áp dụng cho $A^{\mathsf T}A$, phương pháp chỉ cần các phép nhân với $A$ và $A^{\mathsf T}$.
:::

## Số điều kiện

Chương 2 đã giải hệ $H\mathbf{x} = \mathbf{b}$ với ma trận Hilbert và thấy các chữ số đúng biến mất khi cỡ ma trận tăng. Chương 7 đã cảnh báo rằng định thức nhỏ không có nghĩa là ma trận gần suy biến. Các giá trị kỳ dị giải thích cả hai điều đó.

Giả sử $A$ vuông và khả nghịch, $A\mathbf{x} = \mathbf{b}$, và vế phải thay đổi thành $\mathbf{b} + \delta\mathbf{b}$. Nghiệm thay đổi một lượng $\delta\mathbf{x} = A^{-1}\delta\mathbf{b}$. Theo @eq:svd-inverse, chuẩn phổ của $A^{-1}$ là $1/\sigma_n$, nên $\lVert \delta\mathbf{x} \rVert \le \lVert \delta\mathbf{b} \rVert/\sigma_n$. Ngoài ra $\lVert \mathbf{b} \rVert = \lVert A\mathbf{x} \rVert \le \sigma_1\lVert \mathbf{x} \rVert$. Chia bất đẳng thức thứ nhất cho bất đẳng thức thứ hai,
$$ \frac{\lVert \delta\mathbf{x} \rVert}{\lVert \mathbf{x} \rVert} \le \frac{\sigma_1}{\sigma_n}\,\frac{\lVert \delta\mathbf{b} \rVert}{\lVert \mathbf{b} \rVert} . $$ {#eq:condition-bound}

::: definition def:condition-number (Số điều kiện)
**Số điều kiện** của một ma trận khả nghịch $A$ cấp $n$ là
$$ \kappa(A) = \lVert A \rVert\,\lVert A^{-1} \rVert = \frac{\sigma_1}{\sigma_n} . $$
Với một ma trận vuông suy biến, ta đặt $\kappa(A) = \infty$.
:::

::: lean def:condition-number
:::

Bất đẳng thức @eq:condition-bound nói rằng một sai số tương đối ở $\mathbf{b}$ có thể tăng lên gấp $\kappa(A)$ lần ở nghiệm, và không hơn. Đánh giá này là chặt: dấu bằng xảy ra khi $\mathbf{b}$ hướng theo $\mathbf{u}_1$ và $\delta\mathbf{b}$ hướng theo $\mathbf{u}_n$. Khi đó $\mathbf{x}$ nằm dọc trục dài $\mathbf{v}_1$ và $\delta\mathbf{x}$ nằm dọc trục ngắn $\mathbf{v}_n$, phương mà $A$ co lại nhiều nhất. @fig:condition-ellipse cho thấy hai trường hợp: một ma trận có ảnh của đường tròn gần tròn, và một ma trận có ảnh dài và mảnh.

::: figure fig:condition-ellipse {fig=a1-condition-ellipse width=0.85}
Đường tròn đơn vị và ảnh của nó qua hai ma trận. Bên trái: $\kappa = 3$, elip béo, và một dịch chuyển nhỏ của $\mathbf{b}$ làm $\mathbf{x}$ dịch chuyển một lượng tương tự. Bên phải: $\kappa = 40$, elip mảnh, và một dịch chuyển nhỏ của $\mathbf{b}$ theo bề rộng của elip đến từ một dịch chuyển của $\mathbf{x}$ lớn hơn bốn mươi lần, tính tương đối theo độ lớn của $\mathbf{x}$ và $\mathbf{b}$.
:::

Luôn có $\kappa(A) \ge 1$. Giá trị 1 thuộc về các bội của ma trận trực giao, những ma trận biến đường tròn thành một đường tròn. Ma trận $0.1\,I$ của Chương 7 có $\det = 10^{-100}$ với cỡ 100, nhưng mọi giá trị kỳ dị của nó đều bằng $0.1$ và $\kappa = 1$: nó tốt như ma trận đơn vị. Số điều kiện không thay đổi khi nhân $A$ với một số, vì $\sigma_1$ và $\sigma_n$ thay đổi cùng một hệ số. Định thức thì thay đổi, và đó là lý do nó là một thước đo kém cho độ gần với một ma trận suy biến.

Các giá trị kỳ dị thì đo được khoảng cách đó. Theo @thm:eckart-young với $k = n - 1$, ma trận suy biến gần $A$ nhất theo chuẩn phổ ở khoảng cách $\sigma_n$. Vậy $1/\kappa(A) = \sigma_n/\sigma_1$ là khoảng cách tương đối từ $A$ đến tập các ma trận suy biến.

::: example ex:hilbert-condition
Các ma trận Hilbert $H_n$ với các phần tử $1/(i + j - 1)$ của Chương 2 có các số điều kiện

| $n$ | 3 | 5 | 8 | 10 |
|---|---|---|---|---|
| $\kappa(H_n)$ | $5.2 \times 10^2$ | $4.8 \times 10^5$ | $1.5 \times 10^{10}$ | $1.6 \times 10^{13}$ |

Một số `float64` lưu khoảng 16 chữ số thập phân, và các phần tử của $H_n$ và $\mathbf{b}$ bị làm tròn khi được lưu. Theo @eq:condition-bound, một sai số ở chữ số thứ mười sáu có thể tăng lên $\kappa$ lần, nên ta có thể trông đợi khoảng $16 - \log_{10}\kappa$ chữ số đúng. Với $n = 10$, đó là khoảng 3 chữ số, như @fig:hilbert-digits đã cho thấy. Quy tắc kinh nghiệm là: bạn mất khoảng $\log_{10}\kappa(A)$ chữ số.
:::

Hệ phương trình chuẩn của bài toán bình phương tối thiểu giải với ma trận $A^{\mathsf T}A$. Các giá trị kỳ dị của nó là các $\sigma_i^2$, nên $\kappa(A^{\mathsf T}A) = \kappa(A)^2$, như @sec:conditioning đã thấy qua thực nghiệm, và số chữ số bị mất tăng gấp đôi. Đây là lý do, tính bằng con số, vì sao các chương trình tốt giải bài toán bình phương tối thiểu bằng phân tích QR của Chương 10 hoặc bằng SVD, và vì sao phương pháp của @sec:decomposition không bao giờ lập $A^{\mathsf T}A$.

::: check chk:svd-norms
1. Tìm $\lVert A \rVert$, $\lVert A \rVert_F$ và $\kappa(A)$ với $A = \operatorname{diag}(4, -1, 2)$.
2. Ma trận $Q$ trực giao. Tính $\lVert Q \rVert$ và $\kappa(Q)$.
3. Một hệ có $\kappa(A) = 10^{6}$ và dữ liệu đúng đến 10 chữ số. Bạn có thể tin được bao nhiêu chữ số của nghiệm?
:::
