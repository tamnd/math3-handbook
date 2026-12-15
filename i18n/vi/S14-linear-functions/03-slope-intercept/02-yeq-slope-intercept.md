---
title: Dạng hệ số góc và tung độ gốc
source: content/S14-linear-functions/03-slope-intercept/02-yeq-slope-intercept.md
source_hash: "b91404ac"
translator: agent
reviewed_by: ""
---

Phương trình $y = -\tfrac{1}{2}x + 2$ cho ta biết ngay hai điều về đường thẳng của nó. Đường thẳng cắt trục thẳng đứng tại 2, và nó xuống thấp $\tfrac{1}{2}$ đơn vị với mỗi đơn vị sang phải. Với hai điều này, ta có thể vẽ đường thẳng mà không cần bảng. Và khi thấy một đường thẳng trên một lưới, ta có thể đọc hai điều này và viết phương trình của nó. Mục này cho thấy hai điều đó luôn khớp với nhau theo cách này.

## Dạng y = mx + b

::: definition def:yeq-form (Dạng hệ số góc và tung độ gốc) {lean="none: the school name for writing a line as the graph of x to m times x plus b, with the slope m and the y-intercept b"}
Một phương trình $y = mx + b$, trong đó $m$ và $b$ là các số, ở **dạng hệ số góc và tung độ gốc**. Đường thẳng của nó có hệ số góc $m$ và tung độ gốc $b$.
:::

Tên gọi cho biết hai số đó là gì. Số đứng trước $x$ là hệ số góc, và số được cộng vào ở cuối là tung độ gốc. Đây là một số phương trình ở dạng hệ số góc và tung độ gốc, cùng với hai số của chúng.

1. $y = 4x - 1$: hệ số góc là 4 và tung độ gốc là $-1$.
2. $y = -x + 7$: hệ số góc là $-1$ và tung độ gốc là 7.
3. $y = \tfrac{2}{3}x$: hệ số góc là $\tfrac{2}{3}$ và tung độ gốc là 0.
4. $y = 5$: hệ số góc là 0 và tung độ gốc là 5. Ta có thể đọc nó là $y = 0x + 5$.

Phương trình $y = 3 - 2x$ không được viết ở dạng hệ số góc và tung độ gốc, nhưng ta có thể đưa nó về dạng đó: $y = -2x + 3$. Phương trình $x = 4$ không thể đưa về dạng đó. Đường thẳng của nó thẳng đứng, và Mục 3 sẽ xét nó.

## Mọi đường thẳng không thẳng đứng có một phương trình như vậy

Chương 2 đã chỉ ra rằng mọi phương trình $y = mx + b$ cho một đường thẳng. Giờ ta đi theo chiều ngược lại, từ một đường thẳng đến một phương trình.

::: theorem thm:yeq-unique (Phương trình của một đường thẳng)
Cho $L$ là một đường thẳng không thẳng đứng. Cho $m$ là hệ số góc của nó, và cho $b$ là tung độ gốc của nó. Khi đó $L$ là đồ thị của $y = mx + b$. Không có phương trình nào khác ở dạng hệ số góc và tung độ gốc có đồ thị là $L$.
:::

::: proof
Đường thẳng $L$ không thẳng đứng, nên nó cắt trục thẳng đứng tại đúng một điểm $A = (0, b)$. Vậy tung độ gốc $b$ tồn tại. Đường thẳng $L$ cũng có một hệ số góc $m$, theo Chương 2.

Cho $B = (1, m + b)$. Hệ số góc từ $A$ đến $B$ là $\frac{(m + b) - b}{1 - 0} = m$. Theo phép thử cho một điểm trên một đường thẳng ở Chương 2, $B$ nằm trên $L$. Vậy $L$ là đường thẳng qua $A$ và $B$. Theo định lý chính của Chương 2, đồ thị của $y = mx + b$ cũng là đường thẳng qua $A$ và $B$. Qua hai điểm khác nhau chỉ có một đường thẳng. Vậy $L$ là đồ thị của $y = mx + b$.

Bây giờ giả sử $L$ cũng là đồ thị của $y = m'x + b'$. Theo @prop:yeq-y-intercept, tung độ gốc của đồ thị này là $b'$, và theo Chương 2, hệ số góc của nó là $m'$. Nhưng đường thẳng $L$ có một tung độ gốc và một hệ số góc. Vậy $b' = b$ và $m' = m$, và hai phương trình là như nhau.
:::

Vậy mỗi đường thẳng không thẳng đứng có một “tên” $y = mx + b$, và hai tên khác nhau cho hai đường thẳng khác nhau. Đó là lý do ta có thể nói về “phương trình” của một đường thẳng.

## Từ một phương trình đến một đường thẳng

Để vẽ $y = mx + b$, hãy bắt đầu tại tung độ gốc và đi theo hệ số góc, như trong Chương 2.

::: example ex:yeq-draw (Vẽ một đường thẳng từ phương trình của nó)
Vẽ đường thẳng $y = \tfrac{3}{4}x - 2$, như trong @fig:yeq-draw.

Bước 1. Đọc hai số. Tung độ gốc là $-2$, và hệ số góc là $\tfrac{3}{4}$.

Bước 2. Đánh dấu điểm $(0, -2)$ trên trục thẳng đứng.

Bước 3. Hệ số góc $\tfrac{3}{4}$ nghĩa là độ sang 4 đi với độ lên 3. Đi 4 sang phải và 3 lên trên, đến $(4, 1)$. Đi tiếp lần nữa, đến $(8, 4)$.

Bước 4. Vẽ đường thẳng qua các điểm. Kiểm tra một điểm trong phương trình: $\tfrac{3}{4} \times 4 - 2 = 3 - 2 = 1$.
:::

::: figure fig:yeq-draw {fig=s14-yeq-draw width=0.6}
Đường thẳng $y = \tfrac{3}{4}x - 2$. Bắt đầu tại tung độ gốc $-2$, rồi đi 4 sang phải và 3 lên trên, hai lần.
:::

## Từ một đường thẳng đến một phương trình

Để viết phương trình của một đường thẳng từ đồ thị của nó, hãy đọc tung độ gốc, và tìm hệ số góc từ hai điểm của đường thẳng nằm ở góc các ô lưới.

::: example ex:yeq-read (Đọc một phương trình từ đồ thị)
@fig:yeq-read cho thấy một đường thẳng. Viết phương trình của nó.

Bước 1. Đường thẳng cắt trục thẳng đứng tại $(0, 3)$. Vậy $b = 3$.

Bước 2. Tìm một điểm thứ hai của đường thẳng nằm ở góc một ô lưới. Đường thẳng đi qua $(2, -2)$.

Bước 3. Hệ số góc từ $(0, 3)$ đến $(2, -2)$ là $\frac{(-2) - 3}{2 - 0} = -\tfrac{5}{2}$.

Bước 4. Phương trình là $y = -\tfrac{5}{2}x + 3$.

Bước 5. Kiểm tra bằng một điểm thứ ba. Đường thẳng đi qua $(4, -7)$, và $-\tfrac{5}{2} \times 4 + 3 = -10 + 3 = -7$.
:::

::: figure fig:yeq-read {fig=s14-yeq-read width=0.5}
Một đường thẳng qua $(0, 3)$, $(2, -2)$ và $(4, -7)$. Tung độ gốc của nó là 3, và hệ số góc của nó là $-\tfrac{5}{2}$.
:::

Khi đường thẳng không cắt trục thẳng đứng tại một góc ô lưới, ta không đọc được $b$ chính xác từ hình vẽ. Khi đó ta dùng hai điểm ở góc ô lưới để tìm hệ số góc, rồi tính $b$. Chương 4 làm việc này trong trường hợp tổng quát.

::: example ex:yeq-not-form (Một phản ví dụ)
Phương trình $y = x^{2} + 1$ có hình dạng “một cái gì đó cộng 1”, nhưng nó không ở dạng hệ số góc và tung độ gốc. Vế phải của nó không phải là một số nhân với $x$ cộng một số. Đồ thị của nó không phải là một đường thẳng: hệ số góc từ $(0, 1)$ đến $(1, 2)$ là 1, và hệ số góc từ $(0, 1)$ đến $(2, 5)$ là 2. Phương trình $y = \tfrac{2}{x}$ cũng không ở dạng hệ số góc và tung độ gốc, vì $x$ nằm ở mẫu số.
:::

::: pitfall pit:yeq-sign-of-b (Dấu của b)
Mai đọc tung độ gốc của $y = 3x - 4$ là 4. Nhưng $3x - 4 = 3x + (-4)$, nên $b = -4$, và đường thẳng cắt trục thẳng đứng ở phía dưới gốc tọa độ. Dấu trừ thuộc về con số. Tương tự, hệ số góc của $y = -x + 2$ là $-1$, không phải 1 và không phải 0.
:::

::: check chk:yeq-form
1. Cho biết hệ số góc và tung độ gốc của $y = -3x + 5$, $y = x - 8$, $y = 6 - \tfrac{1}{2}x$ và $y = -2$.
2. Vẽ đường thẳng $y = -\tfrac{2}{3}x + 1$ bằng tung độ gốc và hệ số góc.
3. Một đường thẳng đi qua $(0, -1)$ và $(3, 5)$. Viết phương trình của nó.
4. Viết phương trình của đường thẳng có hệ số góc 0 đi qua $(4, -6)$.
:::
