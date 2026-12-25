---
title: "Những đường nào cắt nhau"
source: content/G7-algebraic-varieties/11-cubic-surfaces/07-cubs-configuration.md
source_hash: "f9c06fa8"
translator: agent
reviewed_by: ""
---

## Ký hiệu Schläfli

Cho $S$ là một mặt bậc ba trơn, viết dưới dạng $\mathbb{P}^2$ được nổ tại sáu điểm như trong @thm:cubs-six-points. Các đường thẳng của nó là $a_i$ và $b_i$ với $1 \le i \le 6$, và $c_{ij} = c_{ji}$ với $1 \le i < j \le 6$. Ký hiệu này là của Schläfli. Bảng trong @fig:cubs-incidence cho thấy những đường nào cắt nhau.

::: proposition prop:cubs-meeting (Những đường nào cắt nhau) {lean="none: thư viện này chỉ có các tích của 27 lớp, chưa có các đường thẳng trên một mặt bậc ba"}
Hai đường thẳng khác nhau của $S$ cắt nhau đúng trong các trường hợp sau.

- Hai đường $a_i$ và $b_j$ cắt nhau khi $i \ne j$.
- Hai đường $a_i$ và $c_{jk}$ cắt nhau khi $i \in \{j, k\}$, và hai đường $b_i$ và $c_{jk}$ cũng vậy.
- Hai đường $c_{ij}$ và $c_{kl}$ cắt nhau nếu $i, j, k, l$ là bốn số khác nhau.
:::

::: proof
Theo @thm:blw-classes ta phải tính các tích của các lớp. Các lớp là
$$ a_i = (0; -e_i) , \qquad b_j = (2; e - e_j) , \qquad c_{ij} = (1; e_i + e_j) , $$ {#eq:cubs-classes}
trong đó $e_1, \dots, e_6$ là cơ sở chính tắc của $\mathbb{Z}^6$ và $e$ là tổng các vectơ của cơ sở này. Tích @eq:blw-form cho $a_i \cdot a_j = 0$, và $a_i \cdot b_j$ là thành phần của $e - e_j$ ở vị trí $i$. Tương tự, $a_i \cdot c_{jk}$ là thành phần của $e_j + e_k$ ở vị trí $i$. Với $i \ne j$ ta có $b_i \cdot b_j = 4 - 4 = 0$. Cuối cùng, $b_i \cdot c_{jk}$ bằng $2 - 2 = 0$ nếu $i \notin \{j, k\}$, và bằng $2 - 1 = 1$ nếu không. Và $c_{ij} \cdot c_{kl} = 1 - |\{i, j\} \cap \{k, l\}|$. Hai đường thẳng cắt nhau khi và chỉ khi tích này bằng $1$.
:::

::: figure fig:cubs-incidence {fig=g7-cubs-incidence width=0.72}
Bảng của $27$ đường thẳng. Một ô được tô nếu đường thẳng của hàng và đường thẳng của cột cắt nhau. Mỗi hàng có mười ô được tô. Bảng này như nhau với mọi mặt bậc ba trơn.
:::

Vậy mọi mặt bậc ba trơn có cùng một bảng cho biết những đường nào cắt nhau. Ta gọi nó là *cấu hình* của $27$ đường thẳng. Ngoài con số $27$, nó còn chứa nhiều con số khác.

::: proposition prop:cubs-numbers (Các con số của cấu hình) {lean="none: thư viện này chỉ có các số đếm 45 và 216 cho một bảng 27 ký hiệu, chưa có cho các đường thẳng trên một mặt bậc ba"}
Một mặt bậc ba trơn có $45$ mặt phẳng tiếp xúc tại ba điểm và $216$ cặp đường thẳng chéo nhau. Các đường thẳng của nó chứa $72$ tập gồm sáu đường thẳng đôi một chéo nhau.
:::

::: proof
Mỗi đường thẳng nằm trong $5$ mặt phẳng tiếp xúc tại ba điểm, và mỗi mặt phẳng này chứa $3$ đường thẳng. Vậy có $27 \cdot 5/3 = 45$ mặt phẳng. Mỗi đường thẳng chéo với $16$ đường khác, nên có $27 \cdot 16/2 = 216$ cặp. Con số $72$ là một phần của chứng minh của @thm:cubs-group.
:::

Một *bộ sáu* là một tập gồm sáu đường thẳng của $S$ đôi một chéo nhau. Các đường thẳng $a_1, \dots, a_6$ là một ví dụ, và $b_1, \dots, b_6$ là một ví dụ khác.

## Các phép đối xứng

Một *phép đối xứng* của cấu hình là một hoán vị của $27$ đường thẳng chuyển các đường cắt nhau thành các đường cắt nhau, và các đường chéo nhau thành các đường chéo nhau. Một hoán vị của các số $1, \dots, 6$ cho một phép đối xứng. Một phép đối xứng khó thấy hơn trộn lẫn ba loại đường thẳng. Với một lớp $v = (d; m_1, \dots, m_6)$, đặt $t = d - m_1 - m_2 - m_3$ và
$$ s(v) = (d + t; \, m_1 + t, \, m_2 + t, \, m_3 + t, \, m_4, \, m_5, \, m_6) . $$ {#eq:cubs-reflection}

::: theorem thm:cubs-group (Các phép đối xứng của 27 đường thẳng) {lean="none: thư viện này chỉ có phần 1 và một trường hợp của tính duy nhất, chưa có sự tồn tại và cấp của nhóm"}
1. Ánh xạ $s$ cho một phép đối xứng đổi chỗ hai đường thẳng của mỗi cặp trong sáu cặp
$$ a_1, c_{23} \qquad a_2, c_{13} \qquad a_3, c_{12} \qquad b_4, c_{56} \qquad b_5, c_{46} \qquad b_6, c_{45} $$ {#eq:cubs-exchange}
và cố định $15$ đường thẳng còn lại.
2. Với hai bộ sáu có thứ tự bất kỳ, có đúng một phép đối xứng chuyển bộ thứ nhất thành bộ thứ hai theo đúng thứ tự.
3. Nhóm các phép đối xứng có $51840$ phần tử. Có $72$ bộ sáu.
:::

::: proof
*Phần 1.* Đặt $r = (1; 1, 1, 1, 0, 0, 0)$. Khi đó $r \cdot r = 1 - 3 = -2$ và $s(v) = v + (v \cdot r) \, r$. Vậy
$$ s(v) \cdot s(v') = v \cdot v' + 2(v \cdot r)(v' \cdot r) - 2(v \cdot r)(v' \cdot r) = v \cdot v' . $$
Với các lớp @eq:cubs-classes số $t$ bằng $1$ với $a_1, a_2, a_3$ và với $c_{45}, c_{46}, c_{56}$. Nó bằng $-1$ với $b_4, b_5, b_6$ và với $c_{12}, c_{13}, c_{23}$. Với các đường thẳng khác nó bằng $0$. Điều này cho các cặp @eq:cubs-exchange. Vậy $s$ hoán vị các đường thẳng và bảo toàn các tích.

*Phần 2, nhiều nhất là một phép đối xứng.* Chỉ cần chứng tỏ rằng một phép đối xứng cố định $a_1, \dots, a_6$ là phép đồng nhất. Theo @prop:cubs-meeting $b_j$ là đường thẳng duy nhất cắt mọi $a_i$ với $i \ne j$ và không cắt $a_j$. Và $c_{ij}$ là đường thẳng duy nhất cắt $a_i$ và $a_j$ nhưng không cắt đường $a_k$ nào khác. Vậy phép đối xứng này cũng cố định các đường thẳng ấy.

*Phần 2, ít nhất một phép đối xứng.* Gọi $N$ là nhóm sinh bởi $s$ và các hoán vị của các số. Ta chứng tỏ rằng $N$ chuyển mỗi bộ sáu có thứ tự thành $(a_6, a_5, a_4, a_3, a_2, a_1)$. Ta chuyển lần lượt từng đường thẳng. Ở mỗi bước ta dùng các phần tử của $N$ cố định các đường thẳng của những bước trước.

- *Đường thẳng thứ nhất.* Các hoán vị của các số nối mọi $a_i$ với nhau, mọi $b_i$ với nhau và mọi $c_{ij}$ với nhau. Ánh xạ $s$ nối ba loại này. Vậy cả $27$ đường thẳng đều có thể chuyển thành $a_6$.
- *Đường thẳng thứ hai.* Có $16$ đường thẳng chéo với $a_6$: các đường $a_1, \dots, a_5$, rồi $b_6$, và mười đường $c_{ij}$ với $i, j \le 5$. Các hoán vị của $1, \dots, 5$ và $s$ cố định $a_6$. Chúng nối các đường thẳng này với nhau, vì $s$ đổi chỗ $a_1$ với $c_{23}$ và $b_6$ với $c_{45}$.
- *Đường thẳng thứ ba.* Có $10$ đường thẳng chéo với $a_6$ và $a_5$: các đường $a_1, \dots, a_4$ và sáu đường $c_{ij}$ với $i, j \le 4$. Các hoán vị của $1, \dots, 4$ và $s$ nối chúng với nhau.
- *Đường thẳng thứ tư.* Có $6$ đường thẳng chéo với $a_6$, $a_5$ và $a_4$: các đường $a_1, a_2, a_3, c_{12}, c_{13}, c_{23}$. Các hoán vị của $1, 2, 3$ và $s$ nối chúng với nhau.
- *Hai đường thẳng cuối.* Các đường thẳng chéo với $a_6, \dots, a_3$ là $a_1$, $a_2$ và $c_{12}$, và $c_{12}$ cắt hai đường kia. Vậy hai đường thẳng cuối là $a_1$ và $a_2$ theo một trong $2$ thứ tự. Phép đổi chỗ $1$ và $2$ nối hai thứ tự này.

*Phần 3.* Số lựa chọn ở mỗi bước không phụ thuộc vào các đường thẳng mà ta đã chọn trước đó, vì $N$ nối mọi lựa chọn với nhau. Vậy số các bộ sáu có thứ tự là
$$ 27 \cdot 16 \cdot 10 \cdot 6 \cdot 2 = 51840 . $$ {#eq:cubs-order}
Theo phần 2 đây là số các phép đối xứng. Mỗi bộ sáu có $6! = 720$ thứ tự, và $51840/720 = 72$.
:::

Theo chứng minh này, các hoán vị của các số và $s$ sinh ra cả nhóm. Trong A9 nhóm này lại xuất hiện, với tư cách nhóm Weyl của hệ nghiệm $E_6$. Ánh xạ $s$ có một ý nghĩa hình học: nó đến từ ánh xạ bậc hai của @prop:mrat-cremona với các điểm $p_1, p_2, p_3$.

Mỗi bộ sáu có thứ tự cũng đến từ hình học: nó gồm các đường thẳng $a_1, \dots, a_6$ của một ánh xạ thích hợp như trong @thm:cubs-six-points (phần 1 của @exr:cubs-monodromy). Vậy với mỗi bộ sáu có một cấu xạ $S \to \mathbb{P}^2$ co các đường thẳng của nó thành điểm.

## Bộ sáu kép

Theo phần 2 của định lý, điều gì đúng với bộ sáu $a_1, \dots, a_6$ cũng đúng với mỗi bộ sáu. Với mỗi $j$ có đúng một đường thẳng $b_j$ cắt mọi $a_i$ với $i \ne j$ nhưng không cắt $a_j$. Các đường thẳng $b_1, \dots, b_6$ lại là một bộ sáu, và cùng quy tắc ấy đưa từ chúng trở về $a_1, \dots, a_6$.

::: definition def:cubs-double-six (Bộ sáu kép)
Một **bộ sáu kép** là một cặp bộ sáu $\{l_1, \dots, l_6\}$, $\{l_1', \dots, l_6'\}$ sao cho $l_i$ cắt $l_j'$ khi và chỉ khi $i \ne j$.
:::

::: lean def:cubs-double-six
:::

Mỗi bộ sáu thuộc về đúng một bộ sáu kép. Vậy có $72/2 = 36$ bộ sáu kép (@fig:cubs-double-six).

::: figure fig:cubs-double-six {fig=g7-cubs-double-six width=0.9}
Một bộ sáu kép, vẽ thành hai hàng, mỗi hàng sáu đường thẳng. Mỗi đường của hàng trên cắt năm đường của hàng dưới, tức là mọi đường trừ đường đứng ngay dưới nó.
:::

::: example ex:cubs-double-six (Một bộ sáu kép thứ hai)
Phép đối xứng $s$ chuyển bộ sáu kép gồm các $a_i$ và $b_i$ thành hai hàng
$$ \begin{array}{cccccc} c_{23} & c_{13} & c_{12} & a_4 & a_5 & a_6 \\ b_1 & b_2 & b_3 & c_{56} & c_{46} & c_{45} \end{array} $$ {#eq:cubs-second-six}
Chẳng hạn $c_{23}$ cắt $b_2$, $b_3$ và ba đường thẳng $c_{56}$, $c_{46}$, $c_{45}$, nhưng không cắt $b_1$.
:::

::: check chk:cubs-configuration
1. Tìm mọi đường thẳng cắt cả $a_1$ và $a_2$.
2. Đường thẳng $c_{12}$ cắt $c_{34}$. Đường thẳng thứ ba trong mặt phẳng của chúng là đường nào?
3. Có bao nhiêu phép đối xứng cố định đường thẳng $a_6$?
:::
