---
title: "Ảnh từ Sao Hỏa"
source: content/D5-coding-theory/09-reed-muller/01-rmc-opening.md
source_hash: "f5f528d0"
translator: agent
reviewed_by: ""
---

Mariner 6 và Mariner 7 gửi ảnh Sao Hỏa về năm 1969. Một bức ảnh là một danh sách các số 6 bit, mỗi số cho độ sáng của một điểm ảnh. Một bộ mã hóa biến mỗi số thành một từ 32 bit [@rice2024]. Mariner 9 dùng cùng mã đó năm 1971, như một phần của một mã dài hơn.

Mã này là tuyến tính. Ma trận sinh của nó có sáu hàng: từ $11 \dots 1$ và năm từ được đánh dấu trong @fig:rmc-opening. Trong năm từ này, chữ cái ở vị trí $x$ là một chữ số nhị phân của số $x = 0, 1, \dots, 31$. Để giải thích quy luật này, ta đọc một từ như một hàm và một vị trí như một điểm.

## Từ là hàm

Cho $m \ge 0$. Các điểm của $\mathbb{F}_2^m$ là các vectơ bit $x = (x_1, \dots, x_m)$. Ta gán cho điểm $x$ số
$$ x_1 + 2 x_2 + 4 x_3 + \dots + 2^{m-1} x_m , $$ {#eq:rmc-order}
trong đó các bit được đọc như số nguyên. Cách này xếp $2^m$ điểm theo một thứ tự. Với $m = 3$, thứ tự là $000, 100, 010, 110, 001, 101, 011, 111$, nên các điểm có $x_m = 0$ đứng trước.

Một từ $c$ độ dài $2^m$ có một chữ cái cho mỗi điểm. Vậy nó là một hàm $c \colon \mathbb{F}_2^m \to \mathbb{F}_2$, và ta viết $c(x)$ cho chữ cái tại điểm $x$. Trong logic, các hàm này được gọi là hàm Boole.

Với một tập $S \subseteq \{1, \dots, m\}$, đặt
$$ x_S = \prod_{i \in S} x_i , $$ {#eq:rmc-monomial}
với $x_{\varnothing} = 1$. Đơn thức này có bậc $|S|$. Ta không cần các lũy thừa cao hơn, vì $x_i^2 = x_i$ với $x_i \in \mathbb{F}_2$. Hàm $x_S$ nhận giá trị 1 đúng tại các điểm có $x_i = 1$ với mọi $i \in S$. Các điểm này tạo thành một khối lập phương con có $2^{m - |S|}$ điểm (@fig:rmc-cube): một số tọa độ cố định, còn các tọa độ khác tự do.

::: figure fig:rmc-cube {fig=d5-rmc-cube width=0.95}
Bảy đơn thức bậc nhiều nhất là 2 theo ba biến. Các điểm tô đậm của mỗi khối lập phương là các điểm mà tại đó đơn thức nhận giá trị 1. Một đơn thức bậc $s$ cho một khối lập phương con có số chiều $3 - s$: cả khối lập phương, một mặt hoặc một cạnh.
:::

## Mọi hàm đều là đa thức

::: proposition prop:rmc-polynomials (Các hàm trên $\mathbb{F}_2^m$ là đa thức)
Cho $m \ge 0$. Với mọi hàm $c \colon \mathbb{F}_2^m \to \mathbb{F}_2$, có duy nhất các hệ số $a_S \in \mathbb{F}_2$, mỗi hệ số ứng với một $S \subseteq \{1, \dots, m\}$, sao cho
$$ c(x) = \sum_{S} a_S x_S \quad \text{với mọi } x \in \mathbb{F}_2^m . $$ {#eq:rmc-polynomial}
:::

::: proof
Cho $b \in \mathbb{F}_2^m$. Tích $\prod_{i=1}^{m} (x_i + b_i + 1)$ bằng 1 tại $x = b$ và bằng 0 tại mọi điểm khác. Khai triển tích này, ta được một tổng các đơn thức $x_S$. Mỗi $c$ là tổng của các tích này lấy trên các điểm $b$ có $c(b) = 1$, nên mọi $c$ đều có dạng @eq:rmc-polynomial.

Có $2^m$ tập $S$, nên có $2^{2^m}$ cách chọn các hệ số. Cũng có $2^{2^m}$ hàm. Mỗi hàm đến từ ít nhất một cách chọn, nên nó đến từ đúng một cách chọn.
:::

::: lean prop:rmc-polynomials
:::

Vế phải của @eq:rmc-polynomial là một [[multivariate-polynomial-ring|đa thức theo $m$ biến]] có bậc nhiều nhất là 1 theo mỗi biến. Trong chương này, ta gọi một đa thức như vậy là đa thức rút gọn. Như vậy một từ độ dài $2^m$ có một bậc, là bậc của đa thức rút gọn của nó. Chẳng hạn, từ $00011110$ là $x_3 + x_1 x_2$, có bậc 2.

Sáu mươi tư từ của @fig:rmc-opening là các từ có bậc nhiều nhất là 1 với $m = 5$.

::: check chk:rmc-opening
1. Viết từ $0110$ độ dài 4 thành một đa thức rút gọn theo $x_1$ và $x_2$.
2. Có bao nhiêu hàm $\mathbb{F}_2^5 \to \mathbb{F}_2$, và bao nhiêu trong số đó là từ của @fig:rmc-opening?
3. Đơn thức $x_1 x_3 x_4$ bằng 1 tại bao nhiêu điểm của $\mathbb{F}_2^5$?
:::
