---
title: Đường tròn và elip
source: content/A1-linear-algebra/13-svd/01-circle-to-ellipse.md
source_hash: "b20ce0d7"
translator: agent
reviewed_by: ""
---

Tác động $A = \begin{bmatrix} 3 & 0 \\ 4 & 5 \end{bmatrix}$ lên các vectơ đơn vị $\mathbf{x} = (\cos t, \sin t)$. Độ dài $\lVert A\mathbf{x} \rVert$ thay đổi theo $t$, và @fig:circle-ellipse (c) vẽ độ dài này. Nó lớn nhất tại $t = \pi/4$ và nhỏ nhất tại $t = 3\pi/4$, và hai phương này vuông góc với nhau. Độ dài lớn nhất là $3\sqrt5 \approx 6.71$, độ dài nhỏ nhất là $\sqrt5 \approx 2.24$.

::: figure fig:circle-ellipse {fig=a1-circle-ellipse width=0.98}
(a) Đường tròn đơn vị cùng $\mathbf{v}_1 = (1, 1)/\sqrt2$ và $\mathbf{v}_2 = (-1, 1)/\sqrt2$. (b) Ảnh của nó qua $A = \begin{bmatrix} 3 & 0 \\ 4 & 5 \end{bmatrix}$, một elip với các bán trục $A\mathbf{v}_1 = \sigma_1\mathbf{u}_1$ và $A\mathbf{v}_2 = \sigma_2\mathbf{u}_2$; đường tròn màu xám là đường tròn đơn vị vẽ theo tỉ lệ của (b). (c) Độ dài $\lVert A\mathbf{x} \rVert$ dọc theo đường tròn: giá trị lớn nhất $\sigma_1 = 3\sqrt5$ đạt tại $\mathbf{v}_1$ và giá trị nhỏ nhất $\sigma_2 = \sqrt5$ đạt tại $\mathbf{v}_2$.
:::

Để tìm các phương này mà không cần hình vẽ, ta bình phương độ dài. Theo quy tắc $(A\mathbf{x}) \cdot \mathbf{y} = \mathbf{x} \cdot (A^{\mathsf T}\mathbf{y})$ của @eq:transpose-dot,
$$ \lVert A\mathbf{x} \rVert^2 = (A\mathbf{x}) \cdot (A\mathbf{x}) = \mathbf{x}^{\mathsf T}A^{\mathsf T}A\mathbf{x} . $$ {#eq:svd-length-squared}
Bình phương độ dài là dạng toàn phương của ma trận $A^{\mathsf T}A$. Ma trận này đối xứng, vì $(A^{\mathsf T}A)^{\mathsf T} = A^{\mathsf T}A$, và nửa xác định dương, vì dạng toàn phương của nó là một bình phương độ dài. Vậy ta áp dụng được Chương 12. Trên các vectơ đơn vị, dạng toàn phương chính là thương Rayleigh, và theo @thm:rayleigh, giá trị lớn nhất của nó là trị riêng lớn nhất của $A^{\mathsf T}A$, đạt tại một vectơ riêng.

Với ma trận của ta,
$$ A^{\mathsf T}A = \begin{bmatrix} 3 & 4 \\ 0 & 5 \end{bmatrix}\begin{bmatrix} 3 & 0 \\ 4 & 5 \end{bmatrix} = \begin{bmatrix} 25 & 20 \\ 20 & 25 \end{bmatrix} , $$
có các trị riêng $45$ và $5$ với các vectơ riêng đơn vị $\mathbf{v}_1 = (1, 1)/\sqrt2$ và $\mathbf{v}_2 = (-1, 1)/\sqrt2$. Độ dài lớn nhất của $A\mathbf{x}$ là $\sqrt{45} = 3\sqrt5$, đạt tại $\mathbf{v}_1$, và độ dài nhỏ nhất là $\sqrt5$, đạt tại $\mathbf{v}_2$. Căn bậc hai của các trị riêng của $A^{\mathsf T}A$ được đặt một tên riêng.

::: definition def:singular-value (Giá trị kỳ dị)
Cho $A$ là ma trận thực cỡ $m \times n$, đặt $p = \min(m, n)$, và gọi $\lambda_1 \ge \lambda_2 \ge \dots \ge \lambda_n \ge 0$ là các trị riêng của $A^{\mathsf T}A$. Các **giá trị kỳ dị** của $A$ là $p$ số
$$ \sigma_i = \sqrt{\lambda_i} , \qquad i = 1, \dots, p , $$
xếp theo thứ tự $\sigma_1 \ge \sigma_2 \ge \dots \ge \sigma_p \ge 0$.
:::

::: lean def:singular-value
:::

Theo định lý phổ và @exr:sym-ata, các trị riêng là số thực và không âm, nên các căn bậc hai tồn tại. Khi $n > m$, ma trận $A^{\mathsf T}A$ cấp $n$ có hạng không quá $m$, nên $n - m$ trị riêng cuối của nó bằng 0, và định nghĩa bỏ chúng đi. @exr:svd-transpose chỉ ra rằng $A$ và $A^{\mathsf T}$ có cùng các giá trị kỳ dị.

::: example ex:svd-first-values
Với một ma trận đường chéo, các giá trị kỳ dị là giá trị tuyệt đối của các phần tử trên đường chéo. Nếu $D = \begin{bmatrix} 2 & 0 \\ 0 & -3 \end{bmatrix}$ thì $D^{\mathsf T}D = \operatorname{diag}(4, 9)$, nên $\sigma_1 = 3$ và $\sigma_2 = 2$. Dấu của $-3$ mất đi khi bình phương, và thứ tự đưa 3 lên trước.

Với cột $\mathbf{a} = (1, 2, 2)$, xem như ma trận cỡ $3 \times 1$, $\mathbf{a}^{\mathsf T}\mathbf{a} = 9$ là một ma trận cỡ $1 \times 1$. Có đúng một giá trị kỳ dị, $\sigma_1 = 3 = \lVert \mathbf{a} \rVert$.
:::

## Ảnh của đường tròn

Trong ví dụ trên, các ảnh $A\mathbf{v}_1 = (3, 9)/\sqrt2$ và $A\mathbf{v}_2 = (-3, 1)/\sqrt2$ vuông góc với nhau, vì $-9 + 9 = 0$. Đây không phải là ngẫu nhiên. Theo @eq:transpose-dot, với hai vectơ riêng bất kỳ $\mathbf{v}_i$, $\mathbf{v}_j$ của $A^{\mathsf T}A$,
$$ (A\mathbf{v}_i) \cdot (A\mathbf{v}_j) = \mathbf{v}_i^{\mathsf T}A^{\mathsf T}A\mathbf{v}_j = \lambda_j\,\mathbf{v}_i \cdot \mathbf{v}_j . $$ {#eq:svd-images-orthogonal}
Với các vectơ riêng trực chuẩn, vế phải bằng $0$ khi $i \neq j$ và bằng $\lambda_i = \sigma_i^2$ khi $i = j$. Vậy các ảnh $A\mathbf{v}_i$ vuông góc với nhau và có độ dài $\sigma_i$. Khi $\sigma_i > 0$, ta viết $A\mathbf{v}_i = \sigma_i\mathbf{u}_i$ với $\mathbf{u}_i$ là một vectơ đơn vị. Trong ví dụ, $\mathbf{u}_1 = (1, 3)/\sqrt{10}$ và $\mathbf{u}_2 = (-3, 1)/\sqrt{10}$.

::: proposition prop:ellipse (Ảnh của mặt cầu đơn vị)
Cho $A$ là ma trận khả nghịch cỡ $n \times n$ với các giá trị kỳ dị $\sigma_1 \ge \dots \ge \sigma_n$. Khi đó có các cơ sở trực chuẩn $\mathbf{v}_1, \dots, \mathbf{v}_n$ và $\mathbf{u}_1, \dots, \mathbf{u}_n$ của $\mathbb{R}^n$ sao cho $A\mathbf{v}_i = \sigma_i\mathbf{u}_i$. Ảnh của mặt cầu đơn vị qua $A$ là ellipsoid
$$ \frac{z_1^2}{\sigma_1^2} + \frac{z_2^2}{\sigma_2^2} + \dots + \frac{z_n^2}{\sigma_n^2} = 1 , $$
trong đó $z_1, \dots, z_n$ là các tọa độ trong cơ sở $\mathbf{u}_1, \dots, \mathbf{u}_n$. Các bán trục của nó là $\sigma_1\mathbf{u}_1, \dots, \sigma_n\mathbf{u}_n$.
:::

::: proof
Theo định lý phổ (@thm:spectral-real), ma trận đối xứng $A^{\mathsf T}A$ có một cơ sở trực chuẩn gồm các vectơ riêng $\mathbf{v}_1, \dots, \mathbf{v}_n$ với các trị riêng $\sigma_1^2 \ge \dots \ge \sigma_n^2$. Nếu có $\sigma_i$ bằng 0 thì $\lVert A\mathbf{v}_i \rVert = 0$ theo @eq:svd-images-orthogonal, và $A$ không khả nghịch. Vậy mọi $\sigma_i > 0$, và theo @eq:svd-images-orthogonal, các vectơ $\mathbf{u}_i = A\mathbf{v}_i/\sigma_i$ là $n$ vectơ trực chuẩn, tức là một cơ sở của $\mathbb{R}^n$.

Theo @prop:orth-parseval, một vectơ đơn vị có dạng $\mathbf{x} = y_1\mathbf{v}_1 + \dots + y_n\mathbf{v}_n$ với $y_1^2 + \dots + y_n^2 = 1$. Ảnh của nó là
$$ A\mathbf{x} = y_1\sigma_1\mathbf{u}_1 + \dots + y_n\sigma_n\mathbf{u}_n , $$
có các tọa độ $z_i = \sigma_iy_i$ trong cơ sở gồm các $\mathbf{u}_i$. Khi đó $\sum z_i^2/\sigma_i^2 = \sum y_i^2 = 1$. Ngược lại, một điểm có tọa độ $z_i$ trên ellipsoid là ảnh của vectơ đơn vị có $y_i = z_i/\sigma_i$.
:::

::: lean prop:ellipse
:::

Mệnh đề đúng trong mọi số chiều. @fig:svd-sphere-3d vẽ nó trong $\mathbb{R}^3$: ba vectơ đơn vị vuông góc với nhau trên mặt cầu biến thành ba trục của một ellipsoid. Với một ma trận không khả nghịch, một số $\sigma_i$ bằng 0, và ellipsoid bị dẹt theo các phương đó: mặt cầu biến thành một hình elip đặc, một đoạn thẳng hoặc một điểm.

::: figure fig:svd-sphere-3d {fig=a1-svd-sphere-3d width=0.95}
Một ma trận $A$ cỡ $3 \times 3$ với các giá trị kỳ dị $2.2$, $1.3$ và $0.5$. (a) Mặt cầu đơn vị cùng các vectơ kỳ dị phải $\mathbf{v}_1, \mathbf{v}_2, \mathbf{v}_3$. (b) Ảnh của nó, một ellipsoid với các bán trục $\sigma_1\mathbf{u}_1, \sigma_2\mathbf{u}_2, \sigma_3\mathbf{u}_3$. Các đường ở mặt sau được vẽ nhạt hơn.
:::

::: pitfall pit:svd-not-eigenvalues
Các giá trị kỳ dị không phải là giá trị tuyệt đối của các trị riêng. Ma trận $A = \begin{bmatrix} 3 & 0 \\ 4 & 5 \end{bmatrix}$ có các trị riêng 3 và 5, nhưng các giá trị kỳ dị là $3\sqrt5 \approx 6.71$ và $\sqrt5 \approx 2.24$. Trị riêng mô tả các phương mà một ma trận vuông giữ nguyên, còn giá trị kỳ dị mô tả các phương mà ma trận kéo giãn nhiều nhất và ít nhất. Với một ma trận đối xứng, các giá trị kỳ dị là giá trị tuyệt đối $\lvert \lambda_i \rvert$ của các trị riêng, như @exr:svd-symmetric chỉ ra.
:::

::: check chk:svd-circle
1. Tìm các giá trị kỳ dị của $\begin{bmatrix} 0 & 2 \\ 3 & 0 \end{bmatrix}$ và các vectơ đơn vị $\mathbf{x}$ tại đó $\lVert A\mathbf{x} \rVert$ lớn nhất.
2. Tìm các giá trị kỳ dị của hàng $\begin{bmatrix} 3 & 4 \end{bmatrix}$.
3. Các giá trị kỳ dị của một ma trận khả nghịch cỡ $2 \times 2$ là 4 và 1. Diện tích ảnh của hình tròn đơn vị bằng bao nhiêu?
:::
