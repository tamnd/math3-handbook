---
title: Bất phương trình kép
source: content/S11-expressions-and-equations/10-inequalities/04-double-inequalities.md
source_hash: "66c9eba1"
translator: agent
reviewed_by: ""
---

Một bưu điện nhận bưu kiện theo từng nhóm khối lượng. Một bưu kiện nặng hơn $2$ ki-lô-gam và nhiều nhất là $5$ ki-lô-gam có giá $9$ euro. Với khối lượng $m$ ki-lô-gam, quy tắc này có hai điều kiện: $m > 2$ và $m \le 5$. Ta viết cả hai điều kiện trong một câu: $2 < m \le 5$. Một bưu kiện $2$ ki-lô-gam không thuộc nhóm này, còn một bưu kiện $5$ ki-lô-gam thì thuộc nhóm này.

::: definition def:ine-double (Bất phương trình kép)
**Bất phương trình kép** là một câu có dạng $a < x < b$, trong đó $x$ nằm giữa hai số. Nó có nghĩa là $a < x$ và $x < b$ cùng đúng. Mỗi dấu trong hai dấu cũng có thể là $\le$. Một số là nghiệm nếu nó làm cả hai phần đều đúng.
:::

::: lean def:ine-double
:::

Tập nghiệm của một bất phương trình kép là tập hợp các số nằm trên hai tia cùng một lúc. @fig:ine-double cho thấy $-2 < x \le 3$. Tia thứ nhất chứa các số lớn hơn $-2$. Tia thứ hai chứa các số không vượt quá $3$. Các số nằm trên cả hai tia tạo thành một đoạn.

::: figure fig:ine-double {fig=s11-ine-double width=0.7}
Tia $x > -2$, tia $x \le 3$, và đoạn $-2 < x \le 3$ gồm các số nằm trên cả hai tia. Chấm tại $-2$ là chấm rỗng và chấm tại $3$ là chấm đặc.
:::

::: example ex:ine-integers (Các số nguyên trong một đoạn)
Tìm các số nguyên $x$ thỏa mãn $-2 < x \le 3$.

Bước 1. Số $-2$ không phải là nghiệm, vì $-2 < -2$ sai.

Bước 2. Số $3$ là nghiệm, vì $3 \le 3$ đúng.

Bước 3. Các số nguyên đó là $-1$, $0$, $1$, $2$ và $3$. Có năm số.
:::

Có những câu trông giống bất phương trình kép nhưng không dùng được. Câu $5 < x < 2$ đòi một số lớn hơn $5$ và nhỏ hơn $2$. Không có số nào như vậy, nên tập nghiệm của nó là tập rỗng. Câu $3 > x < 7$ không phải là bất phương trình kép, vì $x$ không nằm giữa hai số. Hãy viết bất phương trình kép với hai dấu cùng chiều, và số nhỏ hơn ở bên trái.

## Giải một bất phương trình kép

Để giải một bất phương trình kép, hãy làm mỗi bước biến đổi với cả ba phần. Các quy tắc của @prop:ine-moves đúng với từng phần trong hai phần, nên chúng đúng với cả câu.

::: example ex:ine-double-solve-1 (Giải $1 \le 2x + 3 < 9$)
Bước 1. Trừ $3$ ở cả ba phần: $-2 \le 2x < 6$.

Bước 2. Chia cả ba phần cho $2$: $-1 \le x < 3$.

Bước 3. Vẽ đoạn từ $-1$ đến $3$. Chấm tại $-1$ là chấm đặc và chấm tại $3$ là chấm rỗng. @fig:ine-double-solve cho thấy ba dòng.

Bước 4. Thử lại. Với $x = 0$: $2 \cdot 0 + 3 = 3$, và $1 \le 3 < 9$ đúng. Với $x = 3$: $2 \cdot 3 + 3 = 9$, và $9 < 9$ sai.
:::

::: figure fig:ine-double-solve {fig=s11-ine-double-solve width=0.75}
Ba dòng trong lời giải của $1 \le 2x + 3 < 9$. Mỗi bước biến đổi giữ nguyên tập nghiệm. Dòng cuối cho thấy tập nghiệm: đoạn $-1 \le x < 3$.
:::

::: example ex:ine-double-solve-2 (Giải $-5 < 1 - 2x \le 3$)
Bước 1. Trừ $1$ ở cả ba phần: $-6 < -2x \le 2$.

Bước 2. Chia cả ba phần cho $-2$ và đảo cả hai dấu: $3 > x \ge -1$.

Bước 3. Viết lại với số nhỏ hơn ở bên trái: $-1 \le x < 3$.

Bước 4. Thử lại với $x = 0$: $1 - 2 \cdot 0 = 1$, và $-5 < 1 \le 3$ đúng.
:::

::: pitfall pit:ine-two-parts (Biến đổi chỉ hai phần)
Với $1 \le 2x + 3 < 9$, một người học chỉ trừ $3$ ở phần giữa và phần bên phải: $1 \le 2x < 6$. Đây không phải là cùng một câu. Mỗi bước biến đổi phải thay đổi cả ba phần. Một cách thử tốt: các số ở đầu mút của đáp số phải làm biểu thức ở giữa bằng các số ở đầu mút của đề bài. Với $x = -1$ thì $2x + 3 = 1$, và với $x = 3$ thì $2x + 3 = 9$.
:::

::: check chk:ine-double
1. Vẽ tập nghiệm của $0 \le x < 4$.
2. Giải $-3 < x - 2 \le 1$.
3. Giải $-1 \le 3x + 2 \le 11$ và liệt kê các số nguyên trong tập nghiệm.
4. $4 < x < 1$ có nghiệm không?
:::
