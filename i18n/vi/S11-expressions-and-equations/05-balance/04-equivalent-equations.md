---
title: Phương trình tương đương
source: content/S11-expressions-and-equations/05-balance/04-equivalent-equations.md
source_hash: "f2883f9d"
translator: agent
reviewed_by: ""
---

Chiếc cân đã giải $x + 2 = 5$ trong một phép biến đổi: bớt 2 quả cân ở cả hai đĩa, và còn lại $x = 3$. Hai phương trình trông khác nhau, nhưng chúng đặt ra cùng một câu hỏi. @fig:bal-same-set thử cả hai phương trình với các số từ $0$ đến $6$. Chúng cùng đúng ở một cột và cùng sai ở tất cả các cột còn lại.

::: figure fig:bal-same-set {fig=s11-bal-same-set width=0.75}
Các phương trình $x + 2 = 5$ và $x = 3$ từ $x = 0$ đến $6$. Cả hai đều đúng tại $x = 3$ và sai tại mọi số khác trong bảng.
:::

Bảng này kiểm tra bảy số. Một phép biến đổi khi giải phải giữ nguyên các nghiệm với mọi số, và điều đó cần một chứng minh.

## Cùng một tập nghiệm

::: definition def:bal-equivalent-equations (Phương trình tương đương)
Hai phương trình là **phương trình tương đương** nếu chúng có cùng một tập nghiệm.
:::

::: lean def:bal-equivalent-equations
:::

Như vậy $x + 2 = 5$ và $x = 3$ tương đương, vì cả hai đều có tập nghiệm $\{3\}$. Các phương trình $2x + 3 = 9$, $2x = 6$ và $x = 3$ cũng tương đương. Một lời giải là một chuỗi các phương trình tương đương. Chuỗi kết thúc ở một phương trình như $x = 3$, mà bạn đọc được ngay tập nghiệm của nó.

Hãy so sánh điều này với [[equivalent-expressions|biểu thức tương đương]]. Hai biểu thức tương đương khi chúng có cùng giá trị với mọi số. Hai phương trình tương đương khi chúng đúng với cùng những số.

Các phương trình $x = 2$ và $x^2 = 4$ không tương đương. Số $-2$ thỏa mãn $x^2 = 4$, vì $(-2)^2 = 4$, nhưng nó không thỏa mãn $x = 2$. Hai tập nghiệm $\{2\}$ và $\{-2, 2\}$ khác nhau.

## Hai phép biến đổi giữ nguyên các nghiệm

Trong định lý dưới đây, $A$ và $B$ là hai vế của một phương trình. Chúng là các biểu thức chứa ẩn $x$.

::: theorem thm:bal-moves (Những phép biến đổi giữ nguyên tập nghiệm)
Cho $A = B$ là một phương trình, và cho $c$ là một số.

(a) Phương trình $A + c = B + c$ có cùng tập nghiệm với $A = B$.

(b) Nếu $c \ne 0$ thì phương trình $c \cdot A = c \cdot B$ có cùng tập nghiệm với $A = B$.
:::

::: lean thm:bal-moves
:::

Bớt đi $c$ tức là cộng thêm $-c$, nên phần (a) cũng bao gồm việc bớt cùng một số ở cả hai vế. Chia cho $c$ tức là nhân với $\frac{1}{c}$, nên phần (b) cũng bao gồm việc chia cả hai vế cho một số khác $0$.

::: proof
Với mỗi phần, ta chứng tỏ rằng mọi nghiệm của phương trình thứ nhất đều thỏa mãn phương trình thứ hai, và mọi nghiệm của phương trình thứ hai đều thỏa mãn phương trình thứ nhất.

(a) Giả sử một số thỏa mãn $A = B$. Với số đó, $A$ và $B$ có cùng giá trị. Nếu bạn cộng $c$ vào hai giá trị bằng nhau, bạn được hai giá trị bằng nhau, nên $A + c = B + c$ đúng. Bây giờ giả sử một số thỏa mãn $A + c = B + c$. Cộng $-c$ vào cả hai vế. Khi đó $A + c - c = B + c - c$ đúng, và câu đó nói rằng $A = B$. Vậy hai tập nghiệm như nhau.

(b) Giả sử một số thỏa mãn $A = B$. Khi đó $A$ và $B$ có cùng giá trị, và $c$ lần hai giá trị bằng nhau thì bằng nhau. Vì vậy $c \cdot A = c \cdot B$ đúng. Bây giờ giả sử một số thỏa mãn $c \cdot A = c \cdot B$. Vì $c \ne 0$ nên số $\frac{1}{c}$ tồn tại. Nhân cả hai vế với số đó. Khi đó $\frac{1}{c} \cdot c \cdot A = \frac{1}{c} \cdot c \cdot B$ đúng, và câu đó nói rằng $A = B$. Vậy hai tập nghiệm như nhau.
:::

Chiều ngược lại là phần quan trọng của chứng minh. Một phép biến đổi chỉ đi được theo chiều xuôi có thể thêm nghiệm. Khi đó phương trình cuối cùng có một đáp số không thỏa mãn phương trình ban đầu.

## Vì sao số đó phải khác $0$

Nhân cả hai vế của $x = 3$ với $0$. Bạn được $0 \cdot x = 0 \cdot 3$, tức là $0x = 0$. Mọi số đều thỏa mãn phương trình này. @fig:bal-times-zero so sánh hai phương trình: phép nhân với $0$ biến tập nghiệm $\{3\}$ thành tập hợp tất cả các số.

::: figure fig:bal-times-zero {fig=s11-bal-times-zero width=0.75}
Phương trình $x = 3$ đúng ở một cột. Sau khi nhân cả hai vế với $0$, phương trình $0x = 0$ đúng ở mọi cột.
:::

Chứng minh cho thấy phép biến đổi hỏng ở đâu. Để quay lại từ $0x = 0$ về $x = 3$, ta phải nhân với $\frac{1}{0}$, và không có số nào như vậy. Chiều xuôi giữ được các nghiệm, nhưng chiều ngược thì mất. Trên cân đĩa, nhân cả hai đĩa với $0$ làm cả hai đĩa trống rỗng. Một chiếc cân trống thì thăng bằng với mọi khối lượng của hộp.

::: example ex:bal-solve (Lời giải là một chuỗi phương trình tương đương)
Giải $5x - 4 = 11$.

Bước 1. Cộng $4$ vào cả hai vế: $5x - 4 + 4 = 11 + 4$, nên $5x = 15$.

Bước 2. Nhân cả hai vế với $\frac{1}{5}$: $x = 3$.

Mỗi bước là một phép biến đổi của định lý, nên cả ba phương trình có cùng một tập nghiệm. Phương trình cuối cùng có tập nghiệm $\{3\}$, nên phương trình đầu tiên cũng vậy. Thử lại: $5 \cdot 3 - 4 = 11$.
:::

::: pitfall pit:bal-divide-by-x (Đừng chia cho một biểu thức có thể bằng $0$)
Một người học chia cả hai vế của $x^2 = 3x$ cho $x$ và được $x = 3$. Nhưng $x = 0$ cũng thỏa mãn $x^2 = 3x$, vì $0 = 0$. Phép biến đổi đã chia cho $x$, và với $x = 0$ đó là phép chia cho $0$. Định lý chỉ cho phép một số $c$ khác $0$. Tập nghiệm của $x^2 = 3x$ là $\{0, 3\}$.
:::

::: check chk:bal-equivalent
1. $x + 6 = 10$ và $x = 4$ có phải là hai phương trình tương đương không? Hãy nêu tên phép biến đổi.
2. $3x = 12$ và $x = 4$ có phải là hai phương trình tương đương không? Hãy nêu tên phép biến đổi.
3. $x = 5$ và $0 \cdot x = 0 \cdot 5$ có phải là hai phương trình tương đương không?
4. Giải $4x + 7 = 31$ bằng một chuỗi phương trình tương đương.
:::
