---
title: "Ba đại số ở bậc thấp"
source: content/A20-kac-moody-algebras/02-kac-moody-by-generators/08-kmal-examples.md
source_hash: "897d6018"
translator: agent
reviewed_by: ""
---

@lem:kmal-vacuum biến định nghĩa thành một phép tính hữu hạn ở mỗi bậc. Ta dùng bổ đề này cho ba ma trận cỡ $2$ và so kết quả với đại số Lie tự do.

Chương trình `examples/A20/kacmoody` tính $\mathfrak{n}_-$ của $\mathfrak{g}(A)$ với một ma trận Cartan suy rộng $A$, mỗi lần một bậc $-\beta$, theo thứ tự của chiều cao. Chương trình làm các việc sau, với các số hữu tỉ chính xác.

1. Bậc $-\alpha_i$ có cơ sở $f_i$, và $[e_j, f_i] = \delta_{ij}\alpha_i^\vee$.
2. Với $\operatorname{ht}\beta \ge 2$, các ứng viên là các móc $[f_i, b]$ với $b$ trong cơ sở đã chọn của bậc $-(\beta - \alpha_i)$. Các ứng viên này sinh ra bậc $-\beta$, vì $\mathfrak{n}_-$ là bao tuyến tính của các móc lồng về bên phải.
3. Mỗi ứng viên được lưu dưới dạng danh sách các ảnh $[e_j, [f_i, b]]$, $j = 1, \dots, n$, trong các bậc thấp hơn $-(\beta - \alpha_j)$. Các ảnh này được tính từ các bậc thấp hơn theo
$$ [e_j, [f_i, b]] = \delta_{ij}[\alpha_i^\vee, b] + [f_i, [e_j, b]]. $$
4. Theo @lem:kmal-vacuum, một tổ hợp của các ứng viên bằng $0$ trong $\mathfrak{g}(A)$ khi và chỉ khi mọi ảnh của nó bằng $0$. Phép khử hàng chọn ra một cơ sở trong các ứng viên, và hạng là $\operatorname{mult}\beta = \operatorname{mult}(-\beta)$.

Chương trình không bao giờ dựng $\tilde{\mathfrak{g}}(A)$ hay $\mathfrak{r}$. Nó cũng cho tọa độ của mọi móc, nên các phép kiểm thử của nó kiểm tra tính phản đối xứng và đồng nhất thức Jacobi trên các phần tử cơ sở có chiều cao nhỏ. Chương trình nhận @lem:kmal-vacuum làm đầu vào; không phép kiểm thử nào chứng minh bổ đề này. Một con số do chương trình cho là một sự kiện về một bậc, được chứng minh bằng một phép tính chính xác hữu hạn. Con số ấy không nói gì về các bậc cao hơn, trừ khi cả một chiều cao đều rỗng.

Với $\mathfrak{sl}_3$, chương trình tìm được các bậc $(1, 0)$, $(0, 1)$ và $(1, 1)$, mỗi bậc có chiều $1$, và không có gì ở chiều cao $3$. Khi đó cũng không có gì xuất hiện ở các chiều cao lớn hơn, vì mỗi bậc được sinh bởi các móc với các bậc thấp hơn một. Điều này khớp với @thm:kmal-finite: $\dim \mathfrak{sl}_3 = 2 \cdot 3 + 2 = 8$.

Với ma trận afin $\begin{pmatrix} 2 & -2 \\ -2 & 2 \end{pmatrix}$, ở mỗi bậc $(p, q)$ có chiều cao không quá $12$, chương trình tìm được chiều $1$ khi $|p - q| \le 1$ và chiều $0$ trong các trường hợp còn lại. Vậy các nghiệm cho tới chiều cao ấy là các bậc $(k, k)$ và $(k, k \pm 1)$, tất cả có bội $1$, như @fig:kmal-grid-affine cho thấy. Chương 5 chứng minh quy luật này ở mọi bậc.

::: figure fig:kmal-grid-affine {fig=a20-kmal-grid-affine width=0.85}
Các bậc dương $(p, q)$ có chiều cao không quá $12$ của $\begin{pmatrix} 2 & -2 \\ -2 & 2 \end{pmatrix}$. Các chấm đặc là các nghiệm, tất cả có bội $1$; chúng nằm trên ba đường thẳng $q = p$ và $q = p \pm 1$. Các chấm rỗng nhỏ là các bậc có chiều $0$ mà ở đó đại số Lie tự do khác không.
:::

Bây giờ lấy $A = \begin{pmatrix} 2 & -3 \\ -3 & 2 \end{pmatrix}$, một ma trận hyperbolic (@def:gcmx-hyperbolic). Phép đổi chỗ hai chỉ số là một tự đẳng cấu của $A$, nên $\operatorname{mult}(p, q) = \operatorname{mult}(q, p)$, và ta liệt kê các bậc có $p \le q$. Đại số Lie tự do trên hai chữ có các số chiều cho bởi công thức Witt (@exr:kmal-free-dims), và các số này thường lớn hơn. Ở bậc $(1, 4)$, đại số tự do có một móc, hệ thức Serre triệt tiêu móc ấy, và bảng cho thấy thêm những trường hợp khác.

| $(p, q)$ | $\operatorname{mult}$ | tự do | $(p, q)$ | $\operatorname{mult}$ | tự do |
| --- | --- | --- | --- | --- | --- |
| $(1,1)$ | 1 | 1 | $(2,4)$ | 1 | 2 |
| $(1,2)$ | 1 | 1 | $(3,3)$ | 3 | 3 |
| $(1,3)$ | 1 | 1 | $(2,5)$ | 1 | 3 |
| $(2,2)$ | 1 | 1 | $(3,4)$ | 4 | 5 |
| $(1,4)$ | 0 | 1 | $(3,5)$ | 4 | 7 |
| $(2,3)$ | 2 | 2 | $(4,4)$ | 6 | 8 |

Mọi bậc $(p, q)$ khác với $p \le q$ và chiều cao từ $2$ tới $8$ đều có chiều $0$. Bậc $(1, 4)$ không phải là nghiệm, theo nhận xét sau @thm:kmal-serre. @fig:kmal-grid-hyperbolic vẽ bảng này.

::: example ex:kmal-hyperbolic-22 (Bậc $(2, 2)$ tính bằng tay)
Đại số Lie tự do có chiều $1$ ở bậc $(2, 2)$, sinh bởi $y = [e_2, [e_1, [e_1, e_2]]] = [e_2, x_2]$. Theo @eq:kmal-string-general với $a_{12} = -3$,
$$ [f_1, y] = [e_2, [f_1, x_2]] = [e_2, -2(-3 + 1)\, x_1] = 4\,[e_2, [e_1, e_2]]. $$
Ta có $[e_2, [e_1, e_2]] = -(\operatorname{ad} e_2)^2 e_1$, và phần tử này khác không theo nhận xét sau @thm:kmal-serre, vì $2 \le -a_{21} = 3$. Vậy $y \neq 0$ và $\operatorname{mult}(2, 2) = 1$.
:::

::: figure fig:kmal-grid-hyperbolic {fig=a20-kmal-grid-hyperbolic width=0.85}
Các bậc dương $(p, q)$ có chiều cao không quá $8$ của $\begin{pmatrix} 2 & -3 \\ -3 & 2 \end{pmatrix}$, với bội ghi tại mỗi nghiệm. Trong phạm vi này, ngoài các nghiệm đơn, các nghiệm nằm trong hình quạt $p/3 \le q \le 3p$, và các bội tăng dần dọc theo đường chéo. Các chấm rỗng nhỏ là các bậc có chiều $0$ mà ở đó đại số Lie tự do khác không.
:::

Các bảng này không cho biết hai đại số có đẳng cấu hay không. Để biết điều đó, Peterson và Kac chứng minh các định lý liên hợp cho các đại số con Cartan và các đại số con Borel của $\mathfrak{g}(A)$, “nhờ đó ma trận Cartan $A$ là một bất biến của $\mathfrak{g}(A)$” [@petersonkac1983]. Ta chỉ phát biểu điều này và không dùng nó; bài báo của hai ông làm việc với một nhóm gắn với $\mathfrak{g}(A)$. Vì các chỉ số của một ma trận không mang thứ tự nào, $\mathfrak{g}(A)$ chỉ xác định $A$ sai khác một phép đánh số lại (@sec:gcmx-matrices).

::: check chk:kmal-examples
Dùng bảng để tìm $\dim \mathfrak{r} \cap \tilde{\mathfrak{g}}_{\alpha}$ với $\alpha = (2, 4)$, $(3, 4)$ và $(4, 4)$ cho ma trận hyperbolic.
:::
