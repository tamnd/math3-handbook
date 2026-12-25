---
title: Các lớp đệ quy
source: content/D2-combinatorics/07-symbolic-method/04-smb-recursive.md
source_hash: "08a4ee40"
translator: agent
reviewed_by: ""
---

Một cây nhị phân hoặc rỗng, hoặc là một gốc với hai cây nhị phân. Lớp này xuất hiện ở cả hai vế của mô tả của chính nó, và từ điển biến mô tả thành một phương trình cho hàm sinh. Mục này giải các phương trình như vậy cho các cây phẳng, cho các đường Motzkin và Schröder, và cho các cách đặt ngoặc Schröder, và đọc ra các hệ số đầu tiên.

## Phương trình cho các lớp

Các cây nhị phân của D1 thỏa mãn $\mathcal{B} = \mathcal{E} + \mathcal{Z} \times \mathcal{B} \times \mathcal{B}$, với các nút là nguyên tử, nên $B(x) = 1 + x B(x)^2$. Đây là @prop:gf-catalan-equation, giờ được đọc ra từ một mô tả. Một cây phẳng (@def:invol-plane-tree) là một gốc với một dãy các cây phẳng, nên với các đỉnh là nguyên tử
$$ \mathcal{P} = \mathcal{Z} \times \operatorname{SEQ}(\mathcal{P}) , \qquad P(x) = \frac{x}{1 - P(x)} . $$ {#eq:smb-plane-trees}
Vậy $P^2 - P + x = 0$, và nghiệm của phương trình bậc hai này có số hạng tự do 0 là $P = (1 - \sqrt{1 - 4x})/2 = x C(x)$. Các cây phẳng có $n$ đỉnh được đếm bởi $C_{n-1}$, như Chương 1 đã tìm được với $n - 1$ cạnh.

Vì sao một phương trình như vậy chỉ có một nghiệm, và vì sao nghiệm đó là chuỗi của lớp? Trong @eq:smb-plane-trees, hệ số của $x^n$ ở vế phải chỉ phụ thuộc vào $p_1, \dots, p_{n-1}$, vì thừa số $x$ nâng mỗi bậc lên một. Vậy phương trình tính $p_1, p_2, \dots$ lần lượt từng số, và nó có đúng một nghiệm với $p_0 = 0$. Lớp thỏa mãn phương trình, nên chuỗi của nó là nghiệm này. Điều tương tự đúng mỗi khi mỗi đối tượng được dựng từ các đối tượng nhỏ hơn của lớp. Một phương trình bậc hai có hai nghiệm, và lập luận này chọn đúng nghiệm cần lấy, nghiệm là một chuỗi lũy thừa với số hạng tự do đúng.

## Đường Motzkin

Một [đường Motzkin]{.idx} độ dài $n$ dùng các bước $U = (1, 1)$, $D = (1, -1)$ và $H = (1, 0)$, đi từ $(0, 0)$ đến $(n, 0)$, và không bao giờ xuống dưới trục hoành. **Số Motzkin** $M_n$ là số đường Motzkin độ dài $n$. @fig:smb-motzkin vẽ chín đường độ dài 4.

::: figure fig:smb-motzkin {fig=d2-smb-motzkin width=1.0}
9 đường Motzkin độ dài 4. Các bước $U$ và $D$ được tô một màu và các bước ngang $H$ một màu khác. Xóa các bước ngang để lại một đường Dyck. Đó là đường rỗng trong một trường hợp và đường nửa độ dài 1 trong sáu trường hợp, và hai trường hợp cuối cho hai đường nửa độ dài 2.
:::

::: proposition prop:smb-motzkin (Số Motzkin) {lean="none: needs the class of Motzkin trees and the square root series"}
Chuỗi $M(x) = \sum_n M_n x^n$ thỏa mãn $M = 1 + x M + x^2 M^2$, nên
$$ M(x) = \frac{1 - x - \sqrt{1 - 2x - 3x^2}}{2x^2} , \qquad M_n = \sum_{k \ge 0} \binom{n}{2k} C_k . $$ {#eq:smb-motzkin}
Các giá trị đầu tiên là $1, 1, 2, 4, 9, 21, 51, 127, 323, 835$.
:::

::: proof
Một đường Motzkin hoặc rỗng, hoặc bắt đầu bằng $H$ theo sau là một đường Motzkin, hoặc bắt đầu bằng $U$. Trong trường hợp cuối, gọi $D$ là bước của lần trở về trục đầu tiên. Đường có dạng $U P_1 D P_2$, với $P_1$ là phần ở giữa, nâng lên một, và $P_2$ là phần còn lại. Cả hai là các đường Motzkin, và mỗi cách chọn $P_1$ và $P_2$ cho một đường. Vậy
$$ \mathcal{M} = \mathcal{E} + \mathcal{Z} \times \mathcal{M} + \mathcal{Z} \times \mathcal{M} \times \mathcal{Z} \times \mathcal{M} , $$
với các bước là nguyên tử, và $M = 1 + xM + x^2 M^2$. Nghiệm của $x^2 M^2 - (1 - x) M + 1 = 0$ là một chuỗi lũy thừa chính là nghiệm trong @eq:smb-motzkin, theo lập luận ở trên.

Với tổng, xóa các bước ngang của một đường Motzkin. Các bước $U$ và $D$ còn lại tạo thành một đường Dyck, vì xóa các bước ngang không làm thay đổi độ cao của các bước khác. Một đường có $2k$ bước như vậy là một cách chọn $2k$ vị trí của chúng trong $n$ bước và một đường Dyck nửa độ dài $k$. Vậy có $\binom{n}{2k} C_k$ đường như vậy.
:::

Cùng phương trình đó đếm các [cây một-hai ngôi]{.idx}, các cây phẳng trong đó mỗi đỉnh có nhiều nhất hai con. Một cây $T$ như vậy là một gốc với không, một hoặc hai cây con, nên $T = x(1 + T + T^2)$, và $T = x M(x)$. Chương 2 đã dùng các số Motzkin cho các định thức Hankel, và Chương 11 tìm tốc độ tăng của chúng, khoảng $3^n$ nhân với một lũy thừa của $n$.

## Đường Schröder và cách đặt ngoặc

Một đường Schröder lớn cỡ $n$ dùng các bước $U = (1, 1)$, $D = (1, -1)$ và bước nằm ngang $F = (2, 0)$, đi từ $(0, 0)$ đến $(2n, 0)$, và không bao giờ xuống dưới trục. **Số Schröder lớn** $r_n$ là số các đường này. Một đường Schröder không có bước $F$ là một đường Dyck, nên $r_n \ge C_n$. @fig:smb-schroeder cho thấy 22 đường cỡ 3.

::: figure fig:smb-schroeder {fig=d2-smb-schroeder width=1.0}
22 đường Schröder lớn cỡ 3, sắp theo số bước nằm ngang: 5 đường không có bước nào, chính là các đường Dyck, 10 đường có một bước, 6 đường có hai và 1 đường có ba. Các bước nằm ngang được tô màu.
:::

::: proposition prop:smb-schroeder (Số Schröder) {lean="none: thư viện này chỉ có phương trình của chuỗi, chưa có các đường đi và các cây"}
1. Chuỗi $R(x) = \sum_n r_n x^n$ thỏa mãn $R = 1 + xR + xR^2$, nên
$$ R(x) = \frac{1 - x - \sqrt{1 - 6x + x^2}}{2x} , $$ {#eq:smb-schroeder}
với các giá trị $1, 2, 6, 22, 90, 394, 1806$.
2. Gọi $s_n$ là số cây phẳng có $n + 1$ lá trong đó mỗi đỉnh không phải lá có ít nhất hai con. Khi đó $r_n = 2 s_n$ với $n \ge 1$.
:::

::: proof
1. Một đường hoặc rỗng, hoặc bắt đầu bằng $F$, hoặc có dạng $U P_1 D P_2$ như với các đường Motzkin. Ở đây một bước $F$ và một cặp $U, D$ đều có kích thước 1, nên $R = 1 + xR + xR^2$, và @eq:smb-schroeder là nghiệm là một chuỗi lũy thừa.

2. Gọi $\mathcal{S}$ là lớp các cây này, với các lá là nguyên tử. Một cây là một lá, hoặc một gốc với một dãy ít nhất hai cây, nên $\mathcal{S} = \mathcal{Z} + \operatorname{SEQ}_{\ge 2}(\mathcal{S})$ và
$$ S = x + \frac{S^2}{1 - S} , \qquad \text{tức là,} \qquad 2S^2 - (1 + x) S + x = 0 . $$
Phương trình này có đúng một nghiệm với số hạng tự do 0, như trên. Đặt $S = x(1 + R)/2$. Khi đó
$$ 2S^2 - (1 + x) S + x = \frac{x}{2} \bigl( x(1 + R)^2 - (1 + x)(1 + R) + 2 \bigr) = \frac{x}{2} \bigl( xR^2 + xR + 1 - R \bigr) = 0 $$
theo phần 1. Vậy $S = x(1 + R)/2$. Hệ số của $x^{n+1}$ cho $s_n = r_n/2$ với $n \ge 1$.
:::

Các cây của phần 2 là các cách đặt ngoặc một từ có $n + 1$ chữ cái, trong đó một cặp ngoặc có thể chứa số số hạng bất kỳ từ hai trở lên. Với ba chữ cái, chúng là $abc$, $(ab)c$ và $a(bc)$, nên $s_2 = 3$. E. Schröder đã đếm chúng năm 1870, và các số $s_n$ là các [số Schröder nhỏ]{.idx} $1, 1, 3, 11, 45, 197, 903, 4279, 20793, 103049$. Số cuối, cho mười chữ cái, có trong một văn bản của Plutarch, như phần ghi chú kể lại.

Gói Go `examples/D2/symbolic` tính $M_n$ và $r_n$ từ các phương trình, bằng cách so sánh các hệ số của $x^n$. Với $R$, điều này cho $r_n = r_{n-1} + \sum_{k=0}^{n-1} r_k r_{n-1-k}$. Các bài kiểm thử của nó so sánh chúng với $n$ nhỏ với một phép tìm kiếm trên mọi đường.

::: check chk:smb-recursive
1. Dùng $M = 1 + xM + x^2 M^2$ để tính $M_5$ từ $M_0, \dots, M_4$.
2. Kiểm tra $M_4 = 9$ bằng tổng trong @eq:smb-motzkin.
3. Liệt kê 11 cách đặt ngoặc của bốn chữ cái $abcd$.
:::
