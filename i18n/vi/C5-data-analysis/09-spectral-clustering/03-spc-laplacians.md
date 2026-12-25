---
title: "Ba ma trận Laplace"
source: content/C5-data-analysis/09-spectral-clustering/03-spc-laplacians.md
source_hash: "e3aaf32c"
translator: agent
reviewed_by: ""
---

A1 đã định nghĩa ma trận Laplace $D - A$ của một đồ thị không có trọng số (@def:graph-laplacian). Khi có trọng số, ta đặt $W$ vào chỗ của $A$. Hai dạng chuẩn hóa của nó cho phương pháp của @sec:spc-algorithm và cận của @sec:spc-cheeger.

::: definition def:spc-normalized-laplacian (Các ma trận Laplace chuẩn hóa)
Cho $W$ là một đồ thị tương tự có mọi bậc đều dương. Ma trận Laplace của nó là $L = D - W$. **Ma trận Laplace chuẩn hóa** và **ma trận Laplace bước ngẫu nhiên** của nó là
$$ L_{\mathrm{sym}} = D^{-1/2} L D^{-1/2} = I - D^{-1/2} W D^{-1/2}, \qquad L_{\mathrm{rw}} = D^{-1} L = I - D^{-1} W . $$
:::

::: lean def:spc-normalized-laplacian
:::

$L$ và $L_{\mathrm{sym}}$ đối xứng. Nói chung $L_{\mathrm{rw}}$ thì không. Ma trận $P = D^{-1} W$ có các phần tử không âm, và tổng mỗi hàng của nó bằng 1, nên chuyển vị $P^{\mathsf T}$ của nó là ma trận ngẫu nhiên theo nghĩa của @def:stochastic-matrix. Nó đưa một người bước ngẫu nhiên từ $i$ sang $j$ với xác suất $w_{ij} / d_i$, và $L_{\mathrm{rw}} = I - P$. Khi mọi bậc đều bằng $d$, như trên một đồ thị $d$-chính quy, ta có $L_{\mathrm{sym}} = L_{\mathrm{rw}} = L / d$.

::: proposition prop:spc-quadratic-forms (Các dạng toàn phương)
Với mỗi $f \in \mathbb{R}^n$,
$$ f^{\mathsf T} L f = \frac12 \sum_{i, j = 1}^n w_{ij} (f_i - f_j)^2, \qquad f^{\mathsf T} L_{\mathrm{sym}} f = \frac12 \sum_{i, j = 1}^n w_{ij} \Big( \frac{f_i}{\sqrt{d_i}} - \frac{f_j}{\sqrt{d_j}} \Big)^2 . $$
:::

::: proof
Viết $f^{\mathsf T} L f = \sum_i d_i f_i^2 - \sum_{i, j} w_{ij} f_i f_j$. Vì $d_i = \sum_j w_{ij}$ và $W$ đối xứng, ta có $\sum_i d_i f_i^2 = \sum_{i, j} w_{ij} f_i^2 = \sum_{i, j} w_{ij} f_j^2$. Do đó
$$ f^{\mathsf T} L f = \frac12 \sum_{i, j} w_{ij} \big( f_i^2 - 2 f_i f_j + f_j^2 \big) = \frac12 \sum_{i, j} w_{ij} (f_i - f_j)^2 . $$
Với dạng thứ hai, $f^{\mathsf T} L_{\mathrm{sym}} f = g^{\mathsf T} L g$ với $g = D^{-1/2} f$, và dạng thứ nhất áp dụng cho $g$.
:::

::: lean prop:spc-quadratic-forms
:::

Mỗi cặp xuất hiện hai lần trong tổng kép, nên dạng thứ nhất cũng bằng $\sum_{i < j} w_{ij} (f_i - f_j)^2$. Với một đồ thị không có trọng số, đó là dạng của @prop:laplacian-form. Dạng này nhỏ khi $f$ nhận các giá trị gần nhau tại hai đầu của mỗi cạnh nặng.

## Các phổ

::: theorem thm:spc-laplacians (Tính chất của ba ma trận Laplace)
Cho $W$ là một đồ thị tương tự có mọi bậc đều dương.

1. $L$ và $L_{\mathrm{sym}}$ nửa xác định dương.
2. Với $\lambda \in \mathbb{R}$ và $u \ne 0$, các điều sau tương đương: $L_{\mathrm{rw}} u = \lambda u$; $L_{\mathrm{sym}} (D^{1/2} u) = \lambda D^{1/2} u$; $L u = \lambda D u$. Do đó $L_{\mathrm{rw}}$ có các trị riêng của $L_{\mathrm{sym}}$, tất cả đều thực và không âm.
3. $L \mathbf{1} = 0$, $L_{\mathrm{rw}} \mathbf{1} = 0$ và $L_{\mathrm{sym}} D^{1/2} \mathbf{1} = 0$.
4. Giả sử đồ thị có các thành phần liên thông $A_1, \dots, A_k$. Khi đó 0 là trị riêng của mỗi ma trận trong ba ma trận với bội $k$. Không gian null của $L$ và của $L_{\mathrm{rw}}$ được sinh bởi các vectơ chỉ thị $\mathbf{1}_{A_1}, \dots, \mathbf{1}_{A_k}$, và không gian null của $L_{\mathrm{sym}}$ được sinh bởi $D^{1/2} \mathbf{1}_{A_1}, \dots, D^{1/2} \mathbf{1}_{A_k}$.
:::

::: proof
Phần 1 suy ra từ @prop:spc-quadratic-forms, vì cả hai dạng đều là tổng của các số hạng không âm.

Với phần 2, nhân $L_{\mathrm{rw}} u = \lambda u$ với ma trận khả nghịch $D$ để được $L u = \lambda D u$. Đặt $u = D^{-1/2} v$ và nhân với $D^{-1/2}$ để được $D^{-1/2} L D^{-1/2} v = \lambda v$. Mỗi bước đều đảo ngược được. Do đó $L_{\mathrm{rw}} = D^{-1/2} L_{\mathrm{sym}} D^{1/2}$ đồng dạng với $L_{\mathrm{sym}}$, và nó có cùng các trị riêng, là các số thực không âm theo phần 1.

Với phần 3, hàng $i$ của $L \mathbf{1}$ là $d_i - \sum_j w_{ij} = 0$. Khi đó $L_{\mathrm{rw}} \mathbf{1} = D^{-1} L \mathbf{1} = 0$, và phần 2 với $u = \mathbf{1}$ cho khẳng định thứ ba.

Với phần 4, giả sử $L f = 0$. Khi đó $0 = f^{\mathsf T} L f = \frac12 \sum_{i, j} w_{ij} (f_i - f_j)^2$, nên $f_i = f_j$ mỗi khi $w_{ij} > 0$. Dọc theo một đường đi, giá trị không đổi, nên $f$ là hằng trên mỗi thành phần liên thông, và $f$ là một tổ hợp của các $\mathbf{1}_{A_m}$. Ngược lại, mỗi $\mathbf{1}_{A_m}$ có $(f_i - f_j)^2 = 0$ trên mọi cạnh, và một ma trận nửa xác định dương với $f^{\mathsf T} L f = 0$ thì có $L f = 0$. $k$ vectơ chỉ thị có giá rời nhau, nên chúng độc lập. Vì $L$ đối xứng, bội của 0 bằng số chiều $k$ của không gian null của nó. Phần 2 chuyển không gian null này sang $L_{\mathrm{rw}}$ với cùng các vectơ, và sang $L_{\mathrm{sym}}$ qua $D^{1/2}$. Ma trận $L_{\mathrm{rw}}$ đồng dạng với ma trận đối xứng $L_{\mathrm{sym}}$, nên nó chéo hóa được, và bội của 0 của nó cũng bằng $k$.
:::

::: lean thm:spc-laplacians
:::

Phần 4 là @thm:laplacian-components khi có trọng số. Đó là sự kiện đứng sau toàn bộ chương: không gian null biết các nhóm khi không có cạnh nào nối chúng.

Ta đánh số các trị riêng từ nhỏ nhất, $0 = \lambda_1 \le \lambda_2 \le \dots \le \lambda_n$. Số $\lambda_j$ luôn chỉ trị riêng của một ma trận được nêu tên. Theo phần 2, $D^{1/2} \mathbf{1}$ là một vectơ riêng của $L_{\mathrm{sym}}$ ứng với $\lambda_1 = 0$. Nguyên lý minimax (@thm:man-courant-fischer) cho $\lambda_2(L_{\mathrm{sym}})$ là giá trị nhỏ nhất của $v^{\mathsf T} L_{\mathrm{sym}} v / v^{\mathsf T} v$ trên các $v \ne 0$ trực giao với $D^{1/2} \mathbf{1}$. Đặt $v = D^{1/2} g$. Khi đó
$$ \lambda_2(L_{\mathrm{sym}}) = \min \Big\{ R(g) : g \ne 0, \ g^{\mathsf T} D \mathbf{1} = 0 \Big\}, \qquad R(g) = \frac{g^{\mathsf T} L g}{g^{\mathsf T} D g} = \frac{\sum_{i < j} w_{ij} (g_i - g_j)^2}{\sum_i d_i g_i^2} . $$ {#eq:spc-lambda2}

Ràng buộc $g^{\mathsf T} D \mathbf{1} = \sum_i d_i g_i = 0$ nói rằng $g$ có trung bình 0 khi mỗi đỉnh được tính với bậc của nó. Giá trị nhỏ nhất đạt tại các vectơ riêng của $L_{\mathrm{rw}}$ ứng với $\lambda_2$. Ta gọi $R(g)$ là thương Rayleigh của $g$ đối với đồ thị.

::: proposition prop:spc-spectrum-range (Miền giá trị của các phổ)
Các trị riêng của $L_{\mathrm{sym}}$ và của $L_{\mathrm{rw}}$ nằm trong $[0, 2]$. Các trị riêng của $L$ nằm trong $[0, 2 d_{\max}]$, trong đó $d_{\max}$ là bậc lớn nhất.
:::

::: proof
Với các số thực, $(a - b)^2 \le (a - b)^2 + (a + b)^2 = 2a^2 + 2b^2$. Áp dụng điều này cho mỗi số hạng của dạng thứ nhất trong @prop:spc-quadratic-forms:
$$ g^{\mathsf T} L g \le \frac12 \sum_{i, j} w_{ij} (2 g_i^2 + 2 g_j^2) = 2 \sum_i d_i g_i^2 = 2 g^{\mathsf T} D g . $$
Do đó $R(g) \le 2$ với mỗi $g \ne 0$. Trị riêng lớn nhất của ma trận đối xứng $L_{\mathrm{sym}}$ là giá trị lớn nhất của $v^{\mathsf T} L_{\mathrm{sym}} v / v^{\mathsf T} v = R(D^{-1/2} v)$ (@thm:rayleigh), nên nó không vượt quá 2. Cận dưới là phần 1 của @thm:spc-laplacians, và $L_{\mathrm{rw}}$ có cùng các trị riêng. Với $L$, ta có $g^{\mathsf T} L g \le 2 g^{\mathsf T} D g \le 2 d_{\max} g^{\mathsf T} g$.
:::

::: lean prop:spc-spectrum-range
:::

Cận 2 đạt được khi và chỉ khi một thành phần liên thông nào đó của đồ thị là đồ thị hai phía (@exr:spc-bipartite). Với câu lạc bộ karate, các trị riêng của $L_{\mathrm{sym}}$ bắt đầu bằng $0$, $0.1323$ và $0.2870$, và trị riêng lớn nhất là $1.7146$. Trị riêng lớn nhất $18.1367$ của $L$ nhỏ hơn nhiều so với cận $2 \cdot 17 = 34$. Các trị riêng của $L$ và $L_{\mathrm{sym}}$ khác nhau, vì bậc của các thành viên câu lạc bộ trải từ 1 đến 17.

## Phổ đếm các nhóm

Khi không có cạnh nào nối các nhóm, số trị riêng bằng 0 là số nhóm. Khi vài cạnh nhẹ nối chúng, @sec:spc-perturbation chỉ ra rằng các trị riêng chỉ dịch chuyển một chút. Vì vậy một phổ có $k$ trị riêng nhỏ rồi một bước nhảy gợi ý rằng có $k$ nhóm. @fig:spc-spectrum minh họa điều này trên 150 điểm mô phỏng chia thành ba nhóm.

::: figure fig:spc-spectrum {fig=c5-spc-spectrum width=0.95}
Sáu trị riêng nhỏ nhất của $L_{\mathrm{sym}}$ đối với đồ thị Gauss trên 150 điểm mô phỏng, 50 điểm quanh mỗi điểm $(0, 0)$, $(4, 0)$ và $(2, 3.4)$ với độ lệch chuẩn 0.7 (hạt giống 20261902), cho bốn giá trị của $\sigma$. Với $\sigma = 0.7$, các trị riêng là $0$, $0.0025$, $0.0099$ rồi đến $0.4600$. Với $\sigma = 2$, trị riêng thứ ba là $0.3972$ và trị riêng thứ tư là $0.9049$, nên bước nhảy nhỏ hơn.
:::

Một $\sigma$ nhỏ cho các cạnh yếu giữa các nhóm, và khe sau $\lambda_3$ rõ ràng. Một $\sigma$ lớn nối các nhóm mạnh hơn, và $\lambda_2$ và $\lambda_3$ tăng lên. Chọn $k$ tại chỗ có bước nhảy lớn nhất $\lambda_{k + 1} - \lambda_k$ là quy tắc khe trị riêng. Quy tắc này hiệu quả với các nhóm cách xa nhau, như ở đây, và thất bại với tập chữ số viết tay, vì các trị riêng của nó tăng dần mà không có bước nhảy rõ ràng tại 10 (@sec:spc-algorithm).

::: check chk:spc-laplacians
1. Chứng minh rằng $L_{\mathrm{rw}} = D^{-1/2} L_{\mathrm{sym}} D^{1/2}$.
2. Một đồ thị có ba thành phần liên thông. Số chiều của không gian null của $L_{\mathrm{sym}}$ là bao nhiêu, và @thm:spc-laplacians cho cơ sở nào của nó?
3. Vì sao $\lambda_2(L_{\mathrm{sym}}) > 0$ với một đồ thị liên thông?
:::
