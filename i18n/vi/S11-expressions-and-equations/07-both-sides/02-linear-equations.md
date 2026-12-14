---
title: Phương trình bậc nhất
source: content/S11-expressions-and-equations/07-both-sides/02-linear-equations.md
source_hash: "0c38bd04"
translator: agent
reviewed_by: ""
---

Hãy nhìn phương trình $5x - 3 = 2x + 9$ trong @fig:bot-form. Mỗi vế là một [[linear-expression|biểu thức bậc nhất]]: một số nhân với $x$, cộng với một số. Vậy bốn số xác định phương trình: hai [[coefficient|hệ số]] của $x$ và hai [[constant-term|hạng tử tự do]].

::: figure fig:bot-form {fig=s11-bot-form width=0.5}
Phương trình $5x - 3 = 2x + 9$ có dạng $ax + b = cx + d$. Các ô cho thấy bốn số $a = 5$, $b = -3$, $c = 2$ và $d = 9$.
:::

Mọi phương trình trong chương này đều có dạng đó. Ta đặt cho nó một cái tên.

::: definition def:bot-linear-equation (Phương trình bậc nhất)
**Phương trình bậc nhất** với ẩn $x$ là phương trình có dạng $ax + b = cx + d$, trong đó $a$, $b$, $c$ và $d$ là các số. Ta cũng gọi một phương trình là bậc nhất khi nó có dạng này sau khi bạn thu gọn từng vế.
:::

::: lean def:bot-linear-equation
:::

Trong tiếng Anh, phương trình bậc nhất gọi là “linear equation”, và chữ “linear” đến từ “line”, nghĩa là đường thẳng. Trong @sec:tables-and-graphs, bạn sẽ thấy mỗi vế của một phương trình bậc nhất cho một đường thẳng trên đồ thị.

::: example ex:bot-linear (Các phương trình bậc nhất)
Mỗi phương trình sau đều là phương trình bậc nhất. Ta viết ra bốn số $a$, $b$, $c$, $d$.

- $3x + 4 = x + 10$: $a = 3$, $b = 4$, $c = 1$, $d = 10$.
- $7 - 2x = x + 1$: viết vế trái thành $-2x + 7$. Khi đó $a = -2$, $b = 7$, $c = 1$, $d = 1$.
- $4x = 20$: $a = 4$, $b = 0$, $c = 0$, $d = 20$. Vế phải có $0 \cdot x$.
- $\frac{x}{2} + 1 = 5$: $a = \frac{1}{2}$, $b = 1$, $c = 0$, $d = 5$.
- $2(x + 3) = x + 8$: [[expand|khai triển]] dấu ngoặc để được $2x + 6 = x + 8$. Khi đó $a = 2$, $b = 6$, $c = 1$, $d = 8$.
:::

Không phải phương trình nào cũng là phương trình bậc nhất. Phương trình $x^2 = 2x$ có bình phương của ẩn, và không bước biến đổi nào trong chương này bỏ được nó. @fig:bot-square-table cho thấy hai vế của nó với một số giá trị.

::: figure fig:bot-square-table {fig=s11-bot-square-table width=0.7}
Hai vế của $x^2 = 2x$ bằng nhau tại $x = 0$ và tại $x = 2$. Phương trình này có hai nghiệm, nên nó không phải là phương trình bậc nhất.
:::

::: example ex:bot-not-linear (Các phương trình không phải bậc nhất)
- $x^2 = 2x$ có bình phương $x^2$. Các nghiệm của nó là $0$ và $2$.
- $\frac{1}{x} = 4$ có ẩn ở mẫu số. Nghiệm của nó là $\frac{1}{4}$, nhưng phương trình không có dạng $ax + b = cx + d$.
- $3x + 4$ hoàn toàn không phải là phương trình. Đó là một biểu thức, không có dấu “$=$”.
:::

## Một nghiệm

Phương pháp cân bằng dùng được cho mọi phương trình bậc nhất có $a \ne c$, tức là có số ẩn ở hai vế khác nhau. Phương pháp cho đúng một nghiệm, và ta có thể viết nghiệm đó bằng bốn số.

::: proposition prop:bot-one-solution (Một nghiệm khi các hệ số khác nhau)
Cho $a$, $b$, $c$, $d$ là các số với $a \ne c$. Khi đó phương trình $ax + b = cx + d$ có đúng một nghiệm, là số $x = \frac{d - b}{a - c}$.
:::

::: proof
Ta làm các bước biến đổi của phương pháp cân bằng với chữ. Lấy $cx$ ra khỏi cả hai vế. Bạn được $(a - c)x + b = d$, vì $ax - cx = (a - c)x$. Lấy $b$ ra khỏi cả hai vế: $(a - c)x = d - b$. Số $a - c$ khác không, nên ta được phép chia cả hai vế cho nó: $x = \frac{d - b}{a - c}$. Mỗi bước biến đổi cho một phương trình tương đương. Vậy phương trình đầu và phương trình cuối có cùng tập nghiệm. Phương trình cuối có đúng một nghiệm, nên phương trình đầu cũng có đúng một nghiệm.
:::

::: lean prop:bot-one-solution
:::

Với $3x + 4 = x + 10$, công thức cho $x = \frac{10 - 4}{3 - 1} = \frac{6}{2} = 3$, khớp với kết quả trên cân đĩa. Bạn không cần học thuộc công thức này. Nó cho thấy phương pháp luôn đi đến kết quả, và đáp số có thể là một phân số hoặc một số âm.

::: example ex:bot-negative (Một nghiệm âm)
Giải phương trình $2x + 9 = 5x + 15$.

Bước 1. Lấy $2x$ ra khỏi cả hai vế: $9 = 3x + 15$.

Bước 2. Lấy 15 ra khỏi cả hai vế: $-6 = 3x$.

Bước 3. Chia cả hai vế cho 3: $x = -2$.

Bước 4. Thử lại: $2 \cdot (-2) + 9 = 5$ và $5 \cdot (-2) + 15 = 5$.
:::

Cân đĩa không biểu diễn được một số âm viên bi, nhưng ký hiệu thì làm được. Từ nay ta tin vào ký hiệu, và dùng cân đĩa như một hình ảnh của quy tắc “làm như nhau ở cả hai vế”.

Nếu $a = c$ thì sao? Khi đó các ẩn ở cả hai vế cùng mất đi một lúc, và bạn được một phương trình không có ẩn, như $5 = 2$ hoặc $4 = 4$. Chương 12 cho thấy một phương trình như vậy cho bạn biết điều gì.

::: pitfall pit:bot-linear-look (Một bình phương biến mất)
Phương trình $x(x + 1) = x^2 + 5$ không phải là phương trình bậc nhất, vì cả hai vế đều có bình phương $x^2$. Đừng vội bỏ qua nó. Khai triển vế trái: $x^2 + x = x^2 + 5$. Lấy $x^2$ ra khỏi cả hai vế: $x = 5$. Đây là một phương trình bậc nhất tương đương, nên nghiệm duy nhất là $5$. Thử lại: $5 \cdot 6 = 30$ và $25 + 5 = 30$.
:::

::: check chk:bot-linear
1. Viết bốn số $a$, $b$, $c$, $d$ của $6 - x = 3x + 2$.
2. Trong các phương trình sau, phương trình nào là phương trình bậc nhất: $2x + 1 = x$, $x^2 + 1 = 10$, $3(x - 1) = 2x$?
3. Dùng công thức của @prop:bot-one-solution cho $4x + 1 = x + 7$. Sau đó thử lại đáp số của bạn.
:::
