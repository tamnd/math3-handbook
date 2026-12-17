---
title: Số thập phân và phần trăm
source: content/S11-expressions-and-equations/08-fractions-brackets/03-decimals-and-percent.md
source_hash: "c82c924b"
translator: agent
reviewed_by: ""
---

Một số thập phân là một phân số có mẫu số 10, 100 hoặc 1000. Vì vậy phương pháp của mục trước cũng dùng được cho số thập phân. Trong $0.4x + 1.5 = 3.1$, mọi số đều có một chữ số sau dấu thập phân. Nhân mọi hạng tử với 10, và mọi số đều trở thành số nguyên, như @fig:fra-times10 cho thấy.

::: figure fig:fra-times10 {fig=s11-fra-times10 width=0.6}
Nhân mỗi hạng tử của $0.4x + 1.5 = 3.1$ với 10. Mỗi dấu thập phân dời sang phải một chữ số, và phương trình trở thành $4x + 15 = 31$.
:::

::: example ex:fra-decimal (Một chữ số thập phân)
Giải $0.4x + 1.5 = 3.1$.

$$
\begin{aligned} 0.4x + 1.5 &= 3.1 && \text{phương trình} \\ 4x + 15 &= 31 && \text{nhân mọi hạng tử với } 10 \\ 4x &= 16 && \text{trừ } 15 \\ x &= 4 && \text{chia cho } 4 \end{aligned}
$$

Thử lại: $0.4 \cdot 4 + 1.5 = 1.6 + 1.5 = 3.1$.
:::

Hãy xét số có nhiều chữ số thập phân nhất trong phương trình. Nếu một số có hai chữ số thập phân, hãy nhân với 100.

::: example ex:fra-decimal-two (Hai chữ số thập phân)
Giải $0.25x - 0.5 = 1$. Số $0.25$ có hai chữ số thập phân, nên nhân mọi hạng tử với 100: $25x - 50 = 100$. Khi đó $25x = 150$ và $x = 6$. Thử lại: $0.25 \cdot 6 - 0.5 = 1.5 - 0.5 = 1$.
:::

Không phải lúc nào bạn cũng cần bỏ các số thập phân. Trong $0.5x = 3$, bạn có thể chia ngay cho $0.5$ và được $x = 6$. Bỏ số thập phân có ích khi có nhiều số thập phân hoặc khi bạn tính không dùng máy tính.

## Phần trăm

Từ “phần trăm” nghĩa là “trên mỗi một trăm”. Vậy $20\%$ của một số $x$ là $\frac{20}{100} \cdot x = 0.2x$. Một phương trình có phần trăm là một phương trình có phân số hoặc số thập phân.

Một chiếc áo khoác được giảm giá $20\%$, và giá sau khi giảm là 64 euro. Giá cũ là bao nhiêu? @fig:fra-percent vẽ giá cũ $x$ thành một thanh gồm năm phần, mỗi phần $20\%$. Đợt giảm giá bỏ đi một phần, và bốn phần còn lại là 64 euro.

::: figure fig:fra-percent {fig=s11-fra-percent width=0.75}
Giá cũ $x$ chia thành năm phần, mỗi phần $20\%$. Đợt giảm giá bỏ đi một phần. Bốn phần còn lại là $80\%$ của $x$, và chúng có giá 64 euro. Vậy một phần là 16 euro và $x = 80$.
:::

::: example ex:fra-sale (Giá khi giảm giá)
Giá cũ là $x$ euro. Giá sau khi giảm là $x - 0.2x = 0.8x$.

$$
\begin{aligned} 0.8x &= 64 && \text{phương trình} \\ 8x &= 640 && \text{nhân với } 10 \\ x &= 80 && \text{chia cho } 8 \end{aligned}
$$

Thử lại: $20\%$ của 80 là 16, và $80 - 16 = 64$.
:::

Giá cũng có thể tăng. Một cửa hàng cộng thêm $15\%$ thuế vào giá $x$, và giá mới là 46 euro. Giá mới là $x + 0.15x = 1.15x$. Từ $1.15x = 46$, nhân với 100: $115x = 4600$, nên $x = 40$. Thử lại: $15\%$ của 40 là 6, và $40 + 6 = 46$.

::: pitfall pit:fra-percent-of-what (Phần trăm của số nào)
Trong đợt giảm giá, $20\%$ là một phần của giá cũ, không phải của giá sau khi giảm. Một số người học cộng $20\%$ của 64 vào 64 và được $64 + 12.8 = 76.8$. Thử lại: $20\%$ của $76.8$ là $15.36$, và $76.8 - 15.36 = 61.44$, không phải 64. Hãy viết phương trình với chữ là giá cũ, và phần trăm là một phần của chữ đó.
:::

::: check chk:fra-decimal
1. Giải $0.6x - 0.2 = 1$.
2. $40\%$ của một số là 26. Tìm số đó.
3. Tiền thuê nhà tăng $25\%$ thành 750 euro. Trước đó tiền thuê nhà là bao nhiêu?
:::
