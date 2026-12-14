---
title: Dấu ngoặc trước tiên
source: content/S11-expressions-and-equations/08-fractions-brackets/01-brackets-first.md
source_hash: "b17d10aa"
translator: agent
reviewed_by: ""
---

Hãy nghĩ một số. Trừ đi 2 rồi nhân với 3. Một người bạn nghĩ cùng số đó, cộng thêm 1 rồi nhân với 2. Hai bạn được cùng một kết quả. Gọi số đó là $x$, ta có phương trình

$$
3(x - 2) = 2(x + 1).
$$

Chữ nằm trong dấu ngoặc, nên ta chưa thể chuyển một hạng tử hay chia ngay. Trước hết ta [[expand|khai triển]] các dấu ngoặc bằng [[distributive-law|tính chất phân phối]]. @fig:fra-expand-tiles vẽ hai vế bằng [[algebra-tile|thẻ đại số]]: ba hàng $x - 2$ cho ba thẻ dài và sáu thẻ đơn vị âm, còn hai hàng $x + 1$ cho hai thẻ dài và hai thẻ đơn vị.

::: figure fig:fra-expand-tiles {fig=s11-fra-expand-tiles width=0.75}
Mỗi hàng là một bản của dấu ngoặc. Ba bản $x - 2$ chứa $3x$ và sáu thẻ $-1$, nên $3(x - 2) = 3x - 6$. Hai bản $x + 1$ chứa $2x$ và hai thẻ $1$, nên $2(x + 1) = 2x + 2$.
:::

Sau khi khai triển, phương trình không còn dấu ngoặc, và bạn giải nó theo các bước của Chương 7.

::: example ex:fra-brackets (Khai triển rồi giải)
Giải $3(x - 2) = 2(x + 1)$.

$$
\begin{aligned} 3(x - 2) &= 2(x + 1) && \text{phương trình} \\ 3x - 6 &= 2x + 2 && \text{khai triển hai dấu ngoặc} \\ x - 6 &= 2 && \text{trừ } 2x \text{ ở hai vế} \\ x &= 8 && \text{cộng } 6 \text{ vào hai vế} \end{aligned}
$$

Thử lại trong phương trình ban đầu: $3(8 - 2) = 3 \cdot 6 = 18$ và $2(8 + 1) = 2 \cdot 9 = 18$. Hai vế đều bằng 18, nên $x = 8$ là [[solution|nghiệm]]. Hãy che vế phải của mỗi dòng và làm lại các bước trên giấy.
:::

Mỗi bước cho một phương trình có cùng các nghiệm với phương trình trước nó. Khai triển đổi một biểu thức thành một biểu thức tương đương, nên không làm thay đổi các nghiệm. Một [[table-of-values|bảng giá trị]] cho thấy cùng đáp số theo một cách khác. @fig:fra-brackets-table liệt kê giá trị của hai vế với một vài số. Chúng chỉ bằng nhau tại một chỗ.

::: figure fig:fra-brackets-table {fig=s11-fra-brackets-table width=0.7}
Giá trị của $3(x - 2)$ và $2(x + 1)$ với $x = 5$ đến $10$. Hàng thứ nhất tăng thêm 3 mỗi bước, hàng thứ hai tăng thêm 2, nên hàng thứ nhất đuổi kịp hàng thứ hai. Chúng chỉ bằng nhau tại $x = 8$.
:::

## Dấu trừ trước dấu ngoặc

Dấu trừ đứng trước dấu ngoặc nhân mọi hạng tử trong ngoặc với $-1$. Vậy $-(x - 3) = -x + 3$, và $-2(x - 3) = -2x + 6$.

::: example ex:fra-minus-bracket (Dấu trừ trước dấu ngoặc)
Giải $5 - 2(x - 3) = x + 2$.

$$
\begin{aligned} 5 - 2(x - 3) &= x + 2 && \text{phương trình} \\ 5 - 2x + 6 &= x + 2 && \text{khai triển: } -2 \cdot (-3) = 6 \\ 11 - 2x &= x + 2 && \text{thu gọn các hạng tử đồng dạng} \\ 9 &= 3x && \text{cộng } 2x \text{ và trừ } 2 \\ x &= 3 && \text{chia hai vế cho } 3 \end{aligned}
$$

Thử lại: $5 - 2(3 - 3) = 5 - 0 = 5$ và $3 + 2 = 5$.
:::

::: pitfall pit:fra-minus-bracket (Dấu trừ đi tới mọi hạng tử)
Trong $5 - 2(x - 3)$, thừa số là $-2$, không phải $2$. Nếu bạn viết $5 - 2x - 6$, bạn được phương trình $-1 - 2x = x + 2$ và đáp số sai $x = -1$. Phép thử lại cho thấy lỗi: $5 - 2(-1 - 3) = 5 + 8 = 13$, nhưng $-1 + 2 = 1$. Hãy nhân từng hạng tử trong ngoặc với $-2$, nhân cả dấu.
:::

## Khi nào không cần khai triển

Khai triển không phải là bước đầu duy nhất. Nếu một vế là một số nhân với một dấu ngoặc và vế kia là một số, bạn có thể chia trước.

::: example ex:fra-divide-first (Chia trước)
Trong $4(x + 1) = 20$, bạn có thể khai triển để được $4x + 4 = 20$, rồi $4x = 16$ và $x = 4$. Bạn cũng có thể chia ngay hai vế cho 4: $x + 1 = 5$, nên $x = 4$. Hai cách cho cùng một đáp số. Cách thứ hai ngắn hơn vì 20 là bội của 4.
:::

Cách này không dùng được cho $3(x - 2) = 2(x + 1)$: không có phép chia nào bỏ được cả hai dấu ngoặc cùng lúc. Ở đó bạn khai triển trước.

::: check chk:fra-brackets
1. Giải $4(x - 3) = 2(x + 1)$ và thử lại đáp số.
2. Giải $7 - (x - 2) = 3$.
3. Giải $6(x + 2) = 30$ theo hai cách: khai triển trước, và chia trước.
:::
