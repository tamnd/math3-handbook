---
title: "Bảy đường thẳng qua bảy điểm"
source: content/D5-coding-theory/11-assmus-mattson/01-asm-opening.md
source_hash: "0d9ab1b9"
translator: agent
reviewed_by: ""
---

Đến đây ta đã đếm các từ mã có mỗi trọng số. Bây giờ ta hỏi các chữ cái khác không của chúng nằm ở đâu.

::: definition def:asm-support (Giá)
**Giá của một từ mã** $c \in \mathbb{F}_q^n$ là tập $\operatorname{supp}(c) = \{ i : c_i \ne 0 \}$ gồm các vị trí mà tại đó từ mã khác không.
:::

::: lean def:asm-support
:::

Giá có $\operatorname{wt}(c)$ phần tử. Với $q = 2$, một từ được xác định bởi giá của nó, và giá của $x + y$ gồm các vị trí nằm trong đúng một trong hai giá của $x$ và $y$. Với $q > 2$, các từ $c$ và $ac$ với $a \in \mathbb{F}_q$, $a \ne 0$, có cùng giá. Các từ không phải là bội của nhau cũng có thể có cùng giá, chẳng hạn $11$ và $12$ trên $\mathbb{F}_3$.

::: algorithm alg:asm-supports (Các giá của một mã)
1. đầu vào: một ma trận sinh của một mã tuyến tính độ dài $n$
2. với mỗi từ mã $c$: tính $\operatorname{supp}(c)$ và thêm nó vào một tập $S_w$, trong đó $w = \operatorname{wt}(c)$; nếu nó đã có ở đó thì không thay đổi gì
3. đầu ra: các tập $S_0, \dots, S_n$
:::

::: lean alg:asm-supports
:::

Lấy mã Hamming $[7, 4]$ với ma trận kiểm tra @eq:hamming-matrix, có cột $j$ là số $j$ viết trong hệ nhị phân. Mã có các trọng số $0, 3, 4, 7$ với số từ tương ứng là $1, 7, 7, 1$ (@ex:hgol-three-ways). Giá của bảy từ trọng số 3 là
$$ 123, \quad 145, \quad 167, \quad 246, \quad 257, \quad 347, \quad 356 . $$ {#eq:asm-seven}
Ở đây $123$ là cách viết tắt của $\{1, 2, 3\}$. Trong @fig:asm-opening, bảy vị trí là các điểm và bảy giá là các đường thẳng.

::: proposition prop:asm-fano (Bảy điểm và bảy đường thẳng)
Với bảy giá @eq:asm-seven của các từ trọng số 3 của mã Hamming $[7, 4]$:

1. hai giá khác nhau có đúng một vị trí chung;
2. hai vị trí khác nhau cùng nằm trong đúng một giá.
:::

::: proof
Cho $x$ và $y$ là hai từ mã khác nhau có trọng số 3, và giá của chúng có $m$ vị trí chung. Khi đó $x + y$ là một từ mã khác không có trọng số $6 - 2m$. Mã có khoảng cách tối thiểu 3, nên $m \le 1$. Mã không có từ nào trọng số 6, nên $m \ne 0$. Điều này chứng minh phần 1.

Hai vị trí không thể cùng nằm trong hai giá, vì khi đó $m \ge 2$. Mỗi giá chứa 3 cặp vị trí, nên bảy giá chứa $7 \cdot 3 = 21$ cặp khác nhau. Có $\binom{7}{2} = 21$ cặp vị trí, nên cặp nào cũng xuất hiện.
:::

::: lean prop:asm-fano
:::

Trong một mặt phẳng xạ ảnh, hai điểm nằm trên một đường thẳng và hai đường thẳng gặp nhau tại một điểm. Ngoài ra, có bốn điểm nào đó mà không ba điểm nào trong số đó thẳng hàng. Ở đây các điểm $1, 2, 4, 7$ có tính chất cuối này. Vậy bảy đường thẳng tạo thành một mặt phẳng xạ ảnh, đó là mặt phẳng cấp 2.

Bảy từ trọng số 4 cũng có một quy luật. Mã chứa $1111111$, nên giá của chúng là phần bù của các đường thẳng. Qua mỗi cặp vị trí, ta tìm được hai giá như vậy, chẳng hạn $1247$ và $1256$ qua $1, 2$. Chứng minh ở trên đã dùng một trọng số vắng mặt và một phép đếm chính xác. Với các mã dài hơn, ta cần một phương pháp tốt hơn.

::: check chk:asm-opening
1. Tìm điểm thứ ba của đường thẳng qua 3 và 6, và điểm chung của các đường thẳng 145 và 246.
2. Cho $x, y \in \mathbb{F}_2^n$ có các giá kích thước 8 và 8, với 4 vị trí chung. Trọng số của $x + y$ là bao nhiêu?
3. Trong $\mathbb{F}_3^3$, có bao nhiêu từ có giá $\{1, 2, 3\}$? Có bao nhiêu từ trong số đó là bội của $111$?
:::
