---
title: Dạng bậc cao
source: content/N2-multivariable-calculus/16-differential-forms/03-df-k-forms.md
source_hash: "620c310e"
translator: agent
reviewed_by: ""
---

Một 1-dạng đo một vectơ. Một dạng bậc 2 đo một cặp vectơ $\mathbf{u}$, $\mathbf{v}$, hay hình bình hành nhỏ mà chúng căng. Trong mặt phẳng, phép đo tự nhiên là diện tích có dấu của A1:
$$ (dx \wedge dy)(\mathbf{u}, \mathbf{v}) = \det \begin{pmatrix} u_1 & v_1 \\ u_2 & v_2 \end{pmatrix} = u_1 v_2 - u_2 v_1 . $$ {#eq:df-dx-dy}
Theo @thm:det-volume, giá trị tuyệt đối của nó là diện tích của hình bình hành. Dấu là $+$ khi phép quay từ $\mathbf{u}$ sang $\mathbf{v}$ ngược chiều kim đồng hồ, và là $-$ khi nó cùng chiều kim đồng hồ (@fig:df-wedge-area). Vậy $(dx \wedge dy)(\mathbf{v}, \mathbf{u}) = -(dx \wedge dy)(\mathbf{u}, \mathbf{v})$, và $(dx \wedge dy)(\mathbf{u}, \mathbf{u}) = 0$.

::: figure fig:df-wedge-area {fig=n2-wedge-area width=0.85}
(a) Các vectơ $\mathbf{u} = (2, 0.5)$ và $\mathbf{v} = (0.7, 1.5)$ căng một hình bình hành có diện tích $2.65$. Phép quay từ $\mathbf{u}$ sang $\mathbf{v}$ ngược chiều kim đồng hồ, và $(dx \wedge dy)(\mathbf{u}, \mathbf{v}) = 2.65$. (b) Theo thứ tự kia, phép quay cùng chiều kim đồng hồ, và $(dx \wedge dy)(\mathbf{v}, \mathbf{u}) = -2.65$.
:::

## Dạng bậc k

Với một danh sách chỉ số $I = (i_1, \dots, i_k)$ thỏa $1 \le i_1 < i_2 < \dots < i_k \le n$ và các vectơ $\mathbf{v}_1, \dots, \mathbf{v}_k$ trong $\mathbb{R}^n$, đặt
$$ dx_I(\mathbf{v}_1, \dots, \mathbf{v}_k) = \det \begin{pmatrix} (\mathbf{v}_1)_{i_1} & \cdots & (\mathbf{v}_k)_{i_1} \\ \vdots & & \vdots \\ (\mathbf{v}_1)_{i_k} & \cdots & (\mathbf{v}_k)_{i_k} \end{pmatrix} . $$ {#eq:df-dx-list}
Ma trận này giữ lại các hàng $i_1, \dots, i_k$ của ma trận $n \times k$ có các cột $\mathbf{v}_1, \dots, \mathbf{v}_k$. Vậy $dx_I$ đo thể tích có dấu của hình chiếu của hình hộp dựng trên $\mathbf{v}_1, \dots, \mathbf{v}_k$ lên không gian tọa độ của $x_{i_1}, \dots, x_{i_k}$.

::: definition def:k-form (Dạng vi phân bậc k)
Cho $k \ge 1$. Một **dạng vi phân** bậc $k$, hay một $k$-dạng, trên $U$ là một biểu thức
$$ \omega = \sum_{I} a_I \, dx_I , $$
trong đó tổng chạy trên các danh sách tăng $I$ có độ dài $k$ và các hệ số $a_I$ là các hàm trên $U$. Tại một điểm $\mathbf{x}$, nó biến $k$ vectơ thành số $\omega(\mathbf{x})(\mathbf{v}_1, \dots, \mathbf{v}_k) = \sum_I a_I(\mathbf{x}) \, dx_I(\mathbf{v}_1, \dots, \mathbf{v}_k)$. Một $0$-dạng là một hàm trên $U$.
:::

::: lean def:k-form
:::

Có $\binom{n}{k}$ danh sách tăng có độ dài $k$, nên một $k$-dạng trên $\mathbb{R}^n$ có $\binom{n}{k}$ hệ số, và với $k > n$ thì $k$-dạng duy nhất là 0. Theo các quy tắc của định thức (@def:determinant), $\omega(\mathbf{x})$ tuyến tính theo từng vectơ, nó đổi dấu khi hai vectơ đổi chỗ cho nhau, và nó bằng 0 khi hai vectơ bằng nhau. Dạng $dx_1 \wedge \dots \wedge dx_n$ bậc $n$ cho định thức của $n$ vectơ, tức thể tích có dấu của hình hộp của chúng.

## Tích ngoài

Ký hiệu $\wedge$ trong $dx \wedge dy$ là một phép nhân các dạng. Với các chỉ số $j_1, \dots, j_k$ theo thứ tự bất kỳ, cho $dx_{j_1} \wedge \dots \wedge dx_{j_k}$ được xác định bởi @eq:df-dx-list với các hàng $j_1, \dots, j_k$ theo đúng thứ tự này. Nếu hai chỉ số bằng nhau, ma trận có hai hàng bằng nhau và dạng bằng 0. Nếu không, sắp xếp các hàng theo thứ tự tăng; mỗi lần đổi chỗ hai hàng làm đổi dấu. Vậy $dx_{j_1} \wedge \dots \wedge dx_{j_k} = \pm dx_I$, trong đó $I$ là danh sách đã sắp xếp.

::: definition def:wedge-product (Tích ngoài) {lean="none: Mathlib chỉ có tích ngoài cho các ánh xạ thay phiên không có tôpô, nhưng không có tích ngoài cho các ánh xạ thay phiên liên tục"}
Cho $\alpha = \sum_I a_I \, dx_I$ là một $k$-dạng và $\beta = \sum_J b_J \, dx_J$ là một $l$-dạng trên $U$. **Tích ngoài** của chúng là $(k + l)$-dạng
$$ \alpha \wedge \beta = \sum_{I} \sum_{J} a_I b_J \; dx_{i_1} \wedge \dots \wedge dx_{i_k} \wedge dx_{j_1} \wedge \dots \wedge dx_{j_l} . $$ {#eq:df-wedge}
Với một hàm $f$, $f \wedge \beta = f \beta$.
:::

::: proposition prop:df-wedge-rules (Các quy tắc của tích ngoài) {lean="none: phát biểu dùng tích ngoài của các dạng vi phân, mà thư viện này chưa định nghĩa"}
Cho $\alpha$ là một $k$-dạng, $\beta$ là một $l$-dạng và $\gamma$ là một $m$-dạng trên $U$.

1. Tích tuyến tính theo từng thừa số, và $(\alpha \wedge \beta) \wedge \gamma = \alpha \wedge (\beta \wedge \gamma)$.
2. $\beta \wedge \alpha = (-1)^{kl} \, \alpha \wedge \beta$. Đặc biệt, $\beta \wedge \alpha = -\alpha \wedge \beta$ và $\alpha \wedge \alpha = 0$ với các 1-dạng.
3. Với các 1-dạng $\alpha_1, \dots, \alpha_k$ và các vectơ $\mathbf{v}_1, \dots, \mathbf{v}_k$ tại một điểm, $(\alpha_1 \wedge \dots \wedge \alpha_k)(\mathbf{v}_1, \dots, \mathbf{v}_k) = \det \big( \alpha_l(\mathbf{v}_m) \big)_{l, m = 1}^{k}$.
:::

::: proof
1. Tính tuyến tính suy ra từ @eq:df-wedge. Cả hai vế của luật kết hợp đều là tổng của các số hạng $a_I b_J c_K$ nhân với tích của ba danh sách $dx$ xếp thành một hàng.
2. Do tính tuyến tính, chỉ cần xét $\alpha = dx_I$ và $\beta = dx_J$. Để chuyển $l$ thừa số của $dx_J$ lên trước $k$ thừa số của $dx_I$, ta chuyển mỗi thừa số đó qua $k$ thừa số. Đó là $kl$ lần đổi chỗ hai thừa số kề nhau, và mỗi lần đổi dấu. Với $k = l = 1$, ta được $\alpha \wedge \alpha = -\alpha \wedge \alpha$, nên $\alpha \wedge \alpha = 0$.
3. Cả hai vế đều tuyến tính theo từng $\alpha_l$: vế trái theo phần 1, và vế phải vì định thức tuyến tính theo từng hàng. Mỗi $\alpha_l$ là tổng các bội của $dx_1, \dots, dx_n$. Vậy chỉ cần xét $\alpha_l = dx_{j_l}$, và khi đó $\alpha_l(\mathbf{v}_m) = (\mathbf{v}_m)_{j_l}$ và cả hai vế là định thức trong @eq:df-dx-list với các hàng $j_1, \dots, j_k$.
:::

## Dạng trong không gian

Trong $\mathbb{R}^3$, ta viết các 2-dạng theo thứ tự vòng quanh $dy \wedge dz$, $dz \wedge dx$, $dx \wedge dy$. Với trường $\mathbf{F} = (P, Q, R)$ và các vectơ $\mathbf{u}$, $\mathbf{v}$, @eq:df-dx-list cho
$$ \big( P \, dy \wedge dz + Q \, dz \wedge dx + R \, dx \wedge dy \big)(\mathbf{u}, \mathbf{v}) = \mathbf{F} \cdot (\mathbf{u} \times \mathbf{v}) , $$ {#eq:df-two-form-flux}
vì ba định thức $2 \times 2$ là các tọa độ của tích có hướng. Vậy 2-dạng này, dạng thông lượng của $\mathbf{F}$, đo thông lượng của $\mathbf{F}$ qua hình bình hành nhỏ dựng trên $\mathbf{u}$ và $\mathbf{v}$. Tương tự, $f \, dx \wedge dy \wedge dz$ cho $f \det(\mathbf{u}, \mathbf{v}, \mathbf{w})$, tức $f$ nhân với một thể tích có dấu. Trong không gian, các hàm tương ứng với các 0-dạng và các 3-dạng, còn các trường vectơ tương ứng với các 1-dạng và các 2-dạng.

::: example ex:df-wedge-3d (Tích ngoài trong không gian)
Cho $\alpha = a_1 \, dx + a_2 \, dy + a_3 \, dz$ và $\beta = b_1 \, dx + b_2 \, dy + b_3 \, dz$ với các hệ số hằng. Khai triển bằng @prop:df-wedge-rules: các số hạng $dx \wedge dx$, $dy \wedge dy$ và $dz \wedge dz$ bằng 0, và $dy \wedge dx = -dx \wedge dy$. Khi đó
$$ \alpha \wedge \beta = (a_2 b_3 - a_3 b_2) \, dy \wedge dz + (a_3 b_1 - a_1 b_3) \, dz \wedge dx + (a_1 b_2 - a_2 b_1) \, dx \wedge dy . $$
Các hệ số là các tọa độ của $\mathbf{a} \times \mathbf{b}$. Thêm một thừa số $\gamma = c_1 \, dx + c_2 \, dy + c_3 \, dz$ cho $\alpha \wedge \beta \wedge \gamma = (\mathbf{a} \times \mathbf{b}) \cdot \mathbf{c} \; dx \wedge dy \wedge dz = \det(\mathbf{a}, \mathbf{b}, \mathbf{c}) \, dx \wedge dy \wedge dz$.
:::

::: check chk:df-k-forms
1. Tính $(dx \wedge dz)(\mathbf{u}, \mathbf{v})$ với $\mathbf{u} = (1, 2, 3)$ và $\mathbf{v} = (0, 1, -1)$.
2. Viết $(dx + 2 \, dy) \wedge (3 \, dx - dy)$ thành một bội của $dx \wedge dy$.
3. Một 3-dạng trên $\mathbb{R}^5$ có bao nhiêu hệ số?
:::
