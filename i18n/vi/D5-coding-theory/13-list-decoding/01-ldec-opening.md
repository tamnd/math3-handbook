---
title: "Nhiều lỗi hơn một nửa khoảng cách"
source: content/D5-coding-theory/13-list-decoding/01-ldec-opening.md
source_hash: "3b820a9d"
translator: agent
reviewed_by: ""
---

Mã $\operatorname{RS}_{32}[32, 4]$ có khoảng cách tối thiểu 29, nên bán kính giải mã duy nhất của nó là 14. Với 15 lỗi, một từ có thể gần một từ mã sai hơn là gần từ mã đã gửi. Nhưng một từ mã sai đến gần như vậy thường xuyên đến mức nào? Chọn ngẫu nhiên một từ $y$ độ dài 32 trên $\mathbb{F}_{32}$. Số trung bình các từ mã cách $y$ không quá 20 là
$$ \frac{32^4}{32^{32}} \sum_{j=12}^{32} \binom{32}{j} 31^{32-j} \approx 1.1 \cdot 10^{-4} , $$
trong đó $j$ đếm các chữ cái trùng khớp. Vậy một danh sách gồm mọi từ mã trong khoảng cách 20 thường chỉ có một phần tử. Nếu nó có nhiều hơn, bên nhận cần thêm thông tin khác, chẳng hạn một tổng kiểm tra nằm trong thông điệp.

::: definition def:ldec-radius (Bán kính giải mã)
Cho $C \subseteq A^n$ là một mã. Giả sử một bộ giải mã ánh xạ mỗi từ $y \in A^n$ tới một tập hữu hạn các từ mã, trong đó tập rỗng là một thất bại. **Bán kính giải mã** của nó là số $e \le n$ lớn nhất có tính chất sau: với mọi $c \in C$ và mọi $y$ với $d(y, c) \le e$, câu trả lời cho $y$ chứa $c$.
:::

::: lean def:ldec-radius
:::

Phép giải mã khoảng cách giới hạn với bán kính $t < n$ có bán kính giải mã $t$. Một bộ giải mã mà mỗi câu trả lời có nhiều nhất một phần tử thì không thể vượt quá bán kính giải mã duy nhất.

::: definition def:ldec-list-decodable (Giải mã danh sách)
Phép **giải mã danh sách** một mã $C$ với bán kính $e$ ánh xạ một từ $y$ tới danh sách mọi từ mã trong quả cầu $B(y, e)$. Cho $0 \le \rho \le 1$, và cho $L \ge 1$ là một số nguyên. Một mã $C \subseteq A^n$ là một **mã giải mã được theo danh sách** $(\rho, L)$ nếu
$$ |C \cap B(y, \lfloor \rho n \rfloor)| \le L \qquad \text{với mọi } y \in A^n . $$ {#eq:ldec-list-decodable}
:::

::: lean def:ldec-list-decodable
:::

Với $L = 1$, đây là phép giải mã duy nhất khi có tới $\lfloor \rho n \rfloor$ lỗi. Mọi mã đều giải mã được theo danh sách $(1, |C|)$, nên định nghĩa này chỉ hữu ích khi $L$ nhỏ.

Khi $L$ nhỏ, $\rho$ có thể lớn đến đâu? Các mục 13.2 và 13.3 trả lời câu hỏi này. Ta tính danh sách như thế nào? Các mục 13.4 đến 13.7 trả lời câu hỏi đó cho mã Reed-Solomon, với một tham số $r \ge 1$ là bội. Bảng sau cho các số liệu của $\operatorname{RS}_{32}[32, 4]$, được tính bằng @alg:ldec-parameters.

| Bội $r$ | Số chữ cái phải trùng khớp | Bán kính | Số phương trình |
| --- | --- | --- | --- |
| 1 | 13 | 19 | 32 |
| 2 | 12 | 20 | 96 |
| 3 | 11 | 21 | 192 |
| 4 đến 16 | 11 | 21 | 320 đến 4352 |
| 17 | 10 | 22 | 4896 |

Số $n - \sqrt{n(k - 1)} = 32 - \sqrt{96} \approx 22.2$ là giới hạn của phương pháp này (@fig:ldec-opening).

::: check chk:ldec-opening
1. Bán kính giải mã của bộ giải mã luôn trả về tập rỗng là bao nhiêu? Có thể áp dụng @def:ldec-radius cho nó không?
2. Cho $C$ có khoảng cách tối thiểu $d \ge 2$. Với những $e$ nào thì phép giải mã danh sách với bán kính $e$ luôn trả về nhiều nhất một từ mã?
3. Bên nhận được một danh sách gồm ba từ mã. Nêu hai cách chọn một từ mã trong số đó.
:::
