---
title: Dạng ax = b
source: content/S11-expressions-and-equations/12-how-many-solutions/02-the-form-ax-equals-b.md
source_hash: "df01b818"
translator: agent
reviewed_by: ""
---

Mỗi phương trình bậc nhất trong chương này đều kết thúc ở một phương trình ngắn, với ẩn ở một vế và một số ở vế kia. Hãy nhìn ba phương trình như vậy: $3x = 12$, $0x = 5$ và $0x = 0$. @fig:how-axb vẽ chúng thành các cái cân. Ở cân thứ nhất, ba cái hộp cân bằng với mười hai đơn vị. Ở hai cân sau, đĩa bên trái không có cái hộp nào, vì $0x$ bằng $0$ với mọi $x$.

::: figure fig:how-axb {fig=s11-how-axb width=0.9}
Ba phương trình dạng $ax = b$. (a) $3x = 12$ thăng bằng khi mỗi hộp nặng $4$. (b) $0x = 5$ có đĩa trái trống và $5$ đơn vị ở bên phải, nên cân nghiêng về bên phải với mọi $x$. (c) $0x = 0$ có hai đĩa trống, nên cân thăng bằng với mọi $x$.
:::

Số $a$ đứng trước $x$ quyết định trường hợp. Nếu $a$ khác $0$, bạn có thể chia cho nó. Nếu $a$ bằng $0$, vế trái bằng $0$ với mọi số, và chỉ còn phải xem $b$.

## Định lý

Trong định lý, $a$ và $b$ là những số đã cho, còn $x$ là ẩn.

::: theorem thm:how-ax-b (Ba trường hợp của ax = b)
Cho $a$ và $b$ là hai số.

(a) Nếu $a \ne 0$, phương trình $ax = b$ có đúng một nghiệm, $x = \frac{b}{a}$.

(b) Nếu $a = 0$ và $b \ne 0$, phương trình $ax = b$ vô nghiệm.

(c) Nếu $a = 0$ và $b = 0$, mọi số đều là nghiệm của $ax = b$.
:::

::: proof
(a) Giả sử $a \ne 0$. Chia cả hai vế của $ax = b$ cho $a$. Đây là một phép biến đổi của Chương 5 với một số khác $0$, nên nó giữ nguyên tập nghiệm. Phương trình mới là $x = \frac{b}{a}$, và nghiệm duy nhất của nó là $\frac{b}{a}$. Vậy $ax = b$ có đúng một nghiệm này. Thử lại: $a \cdot \frac{b}{a} = b$.

(b) Giả sử $a = 0$ và $b \ne 0$. Với mọi số $x$, vế trái là $0 \cdot x = 0$. Vế phải là $b$, khác $0$. Vậy hai vế khác nhau với mọi số, và không có số nào là nghiệm.

(c) Giả sử $a = 0$ và $b = 0$. Với mọi số $x$, vế trái là $0 \cdot x = 0$, và vế phải là $0$. Vậy câu đó đúng với mọi số, và phương trình là một hằng đẳng thức.
:::

::: lean thm:how-ax-b
:::

Ba phần trên bao gồm mọi cặp số $a$ và $b$: hoặc $a \ne 0$, hoặc $a = 0$, và khi đó hoặc $b \ne 0$ hoặc $b = 0$. @fig:how-decide sắp xếp hai câu hỏi theo thứ tự.

::: figure fig:how-decide {fig=s11-how-decide width=0.7}
Hai câu hỏi quyết định tập nghiệm của $ax = b$. Trước hết hỏi xem $a \ne 0$ hay không. Nếu không, hỏi xem $b = 0$ hay không.
:::

::: example ex:how-three-cases (Áp dụng định lý cho ba phương trình)
Bước 1. $-4x = 10$. Ở đây $a = -4 \ne 0$, nên nghiệm duy nhất là $x = \frac{10}{-4} = -\frac{5}{2}$.

Bước 2. $0x = -7$. Ở đây $a = 0$ và $b = -7 \ne 0$, nên phương trình vô nghiệm.

Bước 3. $0x = 0$. Ở đây $a = 0$ và $b = 0$, nên mọi số đều là nghiệm.
:::

::: pitfall pit:how-divide-by-a (Đừng chia cho a khi a = 0)
Từ $0x = 5$, một số bạn viết $x = \frac{5}{0}$. Nhưng $\frac{5}{0}$ không phải là một số. Bạn chỉ được chia cho $a$ trong trường hợp (a). Khi $a = 0$, hãy xem $b$ và dùng trường hợp (b) hoặc trường hợp (c).
:::

## Mọi phương trình bậc nhất đều đưa được về dạng này

Một phương trình bậc nhất có một [[linear-expression|biểu thức bậc nhất]] ở mỗi vế. Với các phép biến đổi của Chương 5, bạn có thể đưa nó về dạng $ax = b$:

- phá ngoặc và thu gọn các hạng tử đồng dạng ở mỗi vế;
- bớt hạng tử chứa $x$ ở vế phải khỏi cả hai vế;
- bớt số ở vế trái khỏi cả hai vế.

Mỗi phép biến đổi giữ nguyên tập nghiệm. Vậy phương trình $ax = b$ ở cuối có cùng các nghiệm với phương trình ban đầu, và định lý cho bạn biết có bao nhiêu nghiệm.

::: example ex:how-reduce (Ba phương trình đưa về ax = b)
Giải $5x - 2(x - 4) = x + 2$.

$$
\begin{aligned} 5x - 2(x - 4) &= x + 2 && \text{phương trình} \\ 3x + 8 &= x + 2 && \text{Bước 1: phá ngoặc và thu gọn} \\ 2x + 8 &= 2 && \text{Bước 2: bớt } x \text{ ở cả hai vế} \\ 2x &= -6 && \text{Bước 3: bớt } 8 \text{ ở cả hai vế} \end{aligned}
$$

Bước 4: dùng định lý. Ở đây $a = 2$ và $b = -6$, nên nghiệm duy nhất là $x = -3$. Thử lại: $5 \cdot (-3) - 2 \cdot (-7) = -1$ và $-3 + 2 = -1$.

Cũng các bước đó đưa $3(x + 2) - x = 2x + 1$ về $0x = -5$, phương trình này vô nghiệm. Chúng đưa $4(x - 1) + 2 = 2(2x - 1)$ về $0x = 0$, đây là một hằng đẳng thức. @fig:how-reduce liệt kê ba kết quả.
:::

::: figure fig:how-reduce {fig=s11-how-reduce width=0.85}
Ba phương trình bậc nhất và dạng $ax = b$ mà các phép biến đổi cho ra. Hai số $a$ và $b$ quyết định các nghiệm.
:::

::: example ex:how-not-linear (Không phải ví dụ: một phương trình không đưa được về ax = b)
Phương trình $x^2 = 4$ không phải là phương trình bậc nhất, vì nó có bình phương của $x$. Không phép biến đổi nào của Chương 5 đưa được nó về dạng $ax = b$, và định lý không áp dụng được. Nó có hai nghiệm, $-2$ và $2$, còn một phương trình bậc nhất không bao giờ có đúng hai nghiệm.
:::

Câu cuối suy ra từ định lý. Một phương trình bậc nhất đưa được về $ax = b$, và $ax = b$ có một nghiệm, vô nghiệm, hoặc mọi số đều là nghiệm. Vậy nó không bao giờ có hai hay ba nghiệm.

::: pitfall pit:how-collect-first (Thu gọn trước khi kết luận)
Trong $3x + 2 = x + 2x + 2$, hai vế trông khác nhau. Nhưng hãy thu gọn các hạng tử đồng dạng ở vế phải: $x + 2x = 3x$. Khi đó phương trình là $3x + 2 = 3x + 2$, một hằng đẳng thức. Hãy đưa phương trình về dạng $ax = b$ trước khi kết luận nó có bao nhiêu nghiệm.
:::

::: check chk:how-form
1. Cho biết tập nghiệm của $7x = 0$, của $0x = 7$ và của $0x = 0$.
2. Đưa $2(3x - 1) = 6x + 4$ về dạng $ax = b$ và cho biết tập nghiệm của nó.
3. Đưa $4x - (x - 5) = 3x + 5$ về dạng $ax = b$ và cho biết tập nghiệm của nó.
4. Một phương trình bậc nhất có thể có đúng hai nghiệm $1$ và $2$ không? Hãy nêu lý do.
:::
