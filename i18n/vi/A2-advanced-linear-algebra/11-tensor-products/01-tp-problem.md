---
title: Biến ánh xạ song tuyến tính thành ánh xạ tuyến tính
source: content/A2-advanced-linear-algebra/11-tensor-products/01-tp-problem.md
source_hash: "22767790"
translator: agent
reviewed_by: ""
---

Lấy $v \in F^2$ và $w \in F^3$, cùng với ma trận
$$ M = \begin{bmatrix} 1 & 0 & 2 \\ 0 & 1 & -1 \end{bmatrix}. $$
Số $\beta(v, w) = v^{\mathsf T} M w = v_1 w_1 + 2 v_1 w_3 + v_2 w_2 - v_2 w_3$ phụ thuộc vào sáu số, là các tọa độ của $v$ và $w$. Nó không phải là một hàm tuyến tính của sáu số này: $\beta(2v, 2w) = 4\beta(v, w)$. Nhưng nếu bạn cố định $w$ thì nó là một hàm tuyến tính của $v$, và nếu bạn cố định $v$ thì nó là một hàm tuyến tính của $w$. Mỗi số hạng là một tọa độ của $v$ nhân với một tọa độ của $w$.

::: definition def:tp-bilinear (Ánh xạ song tuyến tính)
Cho $V$, $W$ và $U$ là các không gian vectơ trên $F$. Một ánh xạ $\beta : V \times W \to U$ là một **ánh xạ song tuyến tính** nếu nó tuyến tính theo từng biến khi biến kia được cố định:
$$ \beta(v + v', w) = \beta(v, w) + \beta(v', w), \qquad \beta(cv, w) = c\,\beta(v, w), $$
$$ \beta(v, w + w') = \beta(v, w) + \beta(v, w'), \qquad \beta(v, cw) = c\,\beta(v, w), $$
với mọi $v, v' \in V$, $w, w' \in W$ và $c \in F$.
:::

::: lean def:tp-bilinear
:::

Khi $U = F$ và $W = V$, đây là một dạng song tuyến tính, chủ đề của Chương 10. Ở đây hai không gian có thể khác nhau và các giá trị có thể nằm trong một không gian $U$ bất kỳ.

::: example ex:tp-bilinear-maps (Các phép nhân đều song tuyến tính)
Mỗi ánh xạ sau đây đều song tuyến tính. Việc kiểm tra dùng các luật phân phối và các quy tắc về vô hướng của A1.

1. Tích vô hướng $F^n \times F^n \to F$, $(v, w) \mapsto v^{\mathsf T} w$.
2. Tích ngoài $F^m \times F^n \to F^{m \times n}$, $(v, w) \mapsto v w^{\mathsf T}$, có giá trị là ma trận $m \times n$ với các phần tử $v_i w_j$.
3. Tích của các ma trận $F^{m \times n} \times F^{n \times p} \to F^{m \times p}$, $(A, B) \mapsto AB$.
4. Tích của các đa thức $P_a \times P_b \to P_{a+b}$, trong đó $P_d$ là không gian các đa thức bậc không quá $d$.
5. Tích có hướng $\mathbb{R}^3 \times \mathbb{R}^3 \to \mathbb{R}^3$.
:::

Một ánh xạ song tuyến tính không phải là một ánh xạ tuyến tính trên không gian $V \times W$ gồm các cặp. Cặp $(v, w)$ là tổng $(v, 0) + (0, w)$, và $\beta(v, 0) = \beta(0, w) = 0$, nên một ánh xạ tuyến tính sẽ cho $\beta(v, w) = 0$. Hai khái niệm chỉ trùng nhau với ánh xạ không. Dù vậy, một ánh xạ song tuyến tính vẫn được mô tả bằng một bảng hữu hạn các giá trị, giống như một ánh xạ tuyến tính.

::: proposition prop:tp-bilinear-basis (Một ánh xạ song tuyến tính được xác định bởi các giá trị của nó trên các cặp vectơ cơ sở)
Cho $e_1, \dots, e_m$ là một cơ sở của $V$ và $f_1, \dots, f_n$ là một cơ sở của $W$. Với $mn$ vectơ $u_{ij}$ bất kỳ trong $U$, có đúng một ánh xạ song tuyến tính $\beta : V \times W \to U$ với $\beta(e_i, f_j) = u_{ij}$ với mọi $i$ và $j$. Đó là
$$ \beta(v, w) = \sum_{i=1}^{m} \sum_{j=1}^{n} v_i w_j\, u_{ij}, \qquad v = \sum_i v_i e_i, \quad w = \sum_j w_j f_j. $$ {#eq:tp-bilinear-coordinates}
:::

::: proof
Nếu $\beta$ song tuyến tính, hãy khai triển $v$ ở vị trí thứ nhất rồi $w$ ở vị trí thứ hai: $\beta(v, w) = \sum_i v_i \beta(e_i, w) = \sum_i \sum_j v_i w_j \beta(e_i, f_j)$. Vậy các giá trị $\beta(e_i, f_j)$ xác định $\beta$. Ngược lại, vế phải của @eq:tp-bilinear-coordinates là song tuyến tính, vì các tọa độ $v_i$ tuyến tính theo $v$ và các $w_j$ tuyến tính theo $w$, và nó nhận giá trị $u_{ij}$ tại $(e_i, f_j)$.
:::

::: lean prop:tp-bilinear-basis
:::

Vậy các ánh xạ song tuyến tính $V \times W \to U$ lập thành một không gian vectơ có số chiều $mn \dim U$, bằng số chiều của không gian các ánh xạ tuyến tính từ một không gian $mn$ chiều vào $U$. Các ánh xạ song tuyến tính $V \times W \to F$ chính là các bảng gồm $mn$ số: với ánh xạ $\beta$ ở trên, $u_{ij}$ là phần tử $M_{ij}$. Điều này gợi ra bài toán của chương.

*Bài toán.* Tìm một không gian $T$ có số chiều $mn$ và một ánh xạ song tuyến tính $\otimes : V \times W \to T$ có tính chất sau: mọi ánh xạ song tuyến tính $\beta : V \times W \to U$ là hợp của $\otimes$ với một ánh xạ tuyến tính trên $T$.

Với $V = F^m$ và $W = F^n$, tích ngoài của @ex:tp-bilinear-maps là một ứng viên, với $T$ là không gian các ma trận $m \times n$. Một ánh xạ song tuyến tính $\beta$ có các giá trị $u_{ij}$ trên các cặp vectơ cơ sở cho ánh xạ tuyến tính $L(X) = \sum_{i, j} X_{ij} u_{ij}$ trên các ma trận, và $L(v w^{\mathsf T}) = \sum v_i w_j u_{ij} = \beta(v, w)$. Vậy $\beta = L \circ \otimes$. Mục tiếp theo biến điều này thành một định nghĩa không phụ thuộc vào cơ sở.

Ảnh của tích ngoài không phải là một không gian con. Đó là tập các ma trận $v w^{\mathsf T}$, tức là các ma trận có hạng không quá 1, và tổng của hai ma trận như vậy có thể có hạng 2:
$$ e_1 e_1^{\mathsf T} + e_2 e_2^{\mathsf T} = \begin{bmatrix} 1 & 0 \\ 0 & 0 \end{bmatrix} + \begin{bmatrix} 0 & 0 \\ 0 & 1 \end{bmatrix} = I. $$
Vậy không gian $T$ được sinh bởi các giá trị $v \otimes w$, nhưng phần lớn các phần tử của nó không có dạng này. @fig:tp-rank-one-cone vẽ điều này cho các ma trận đối xứng $2 \times 2$. Các ma trận có hạng không quá 1 lập thành một mặt nón, và tổng của hai điểm trên mặt nón nằm bên trong nó.

::: figure fig:tp-rank-one-cone {fig=a2-tp-rank-one-cone width=0.5}
Các ma trận đối xứng thực $\begin{bmatrix} a & b \\ b & c \end{bmatrix}$ được xem là các điểm $\bigl(\tfrac{a - c}{2}, b, \tfrac{a + c}{2}\bigr)$ của không gian. Những ma trận có hạng không quá 1 với $a, c \ge 0$, tức là các ma trận $v v^{\mathsf T}$, lấp đầy mặt nón $ac = b^2$. Các điểm $P = e_1 e_1^{\mathsf T}$ và $Q = e_2 e_2^{\mathsf T}$ nằm trên mặt nón, nhưng $P + Q = I$ nằm bên trong nó và có hạng 2.
:::

::: check chk:tp-problem
1. Ánh xạ $(v, w) \mapsto v_1 w_2 - v_2 w_1$ trên $F^2 \times F^2$ có song tuyến tính không? Còn $(v, w) \mapsto v_1 v_2$ thì sao?
2. Hãy cho các giá trị $\beta(e_i, f_j)$ của ánh xạ $\beta(v, w) = v^{\mathsf T} M w$ ở đầu mục.
3. Không gian các ánh xạ song tuyến tính $F^2 \times F^3 \to F^4$ có số chiều bằng bao nhiêu?
:::
