---
title: Phép toán ngược
source: content/S11-expressions-and-equations/06-undo-it/01-inverse-operations.md
source_hash: "496d2ef4"
translator: agent
reviewed_by: ""
---

Bước tới 7 bước, rồi lùi lại 7 bước. Bạn đứng đúng chỗ ban đầu. Các số cũng như vậy. Cộng 7 vào 4, bạn được 11. Lấy 11 trừ 7, bạn trở lại 4. Nhân 6 với 3, bạn được 18. Chia 18 cho 3, bạn trở lại 6. @fig:und-pairs cho thấy hai chuyến đi rồi về.

::: figure fig:und-pairs {fig=s11-und-pairs width=0.6}
Hai chuyến đi rồi về. (a) Cộng 7 đưa 4 đến 11, và trừ 7 đưa 11 về lại 4. (b) Nhân với 3 đưa 6 đến 18, và chia cho 3 đưa 18 về lại 6.
:::

::: definition def:und-inverse (Phép toán ngược) {lean="none: a word for a pair of operations; the facts are in the proposition below"}
Phép toán làm ngược lại một phép toán khác gọi là **phép toán ngược** của nó. Cộng một số và trừ đi chính số đó là hai **phép toán ngược** nhau. Nhân với một số khác $0$ và chia cho chính số đó là hai phép toán ngược nhau.
:::

Phép toán ngược đi được cả hai chiều. Trừ 7 làm ngược lại phép cộng 7, và cộng 7 làm ngược lại phép trừ 7. Tương tự, chia cho 3 làm ngược lại phép nhân với 3, và nhân với 3 làm ngược lại phép chia cho 3.

::: proposition prop:und-undo (Hai phép toán ngược nhau triệt tiêu nhau)
Cho $x$ và $a$ là hai số. Khi đó

$$
(x + a) - a = x \quad \text{và} \quad (x - a) + a = x.
$$

Nếu $a \ne 0$ thì ta còn có

$$
(x \cdot a) \div a = x \quad \text{và} \quad (x \div a) \cdot a = x.
$$
:::

::: proof
Trừ đi $a$ là cộng với $-a$. Vậy $(x + a) - a = x + (a + (-a)) = x + 0 = x$. Tương tự, $(x - a) + a = x + ((-a) + a) = x + 0 = x$. Chia cho $a$ là nhân với $\frac{1}{a}$, và số này tồn tại vì $a \ne 0$. Vậy $(x \cdot a) \div a = x \cdot (a \cdot \frac{1}{a}) = x \cdot 1 = x$. Tương tự, $(x \div a) \cdot a = x \cdot (\frac{1}{a} \cdot a) = x \cdot 1 = x$.
:::

::: lean prop:und-undo
:::

## Phương trình một bước

Một [[equation|phương trình]] như $x + 7 = 12$ cho biết người ta đã làm một bước với [[unknown|ẩn]]: cộng 7. Để tìm $x$, ta làm ngược lại bước đó. Ta làm phép toán ngược, trừ 7, ở cả hai vế. Chương 5 đã chứng minh rằng bước biến đổi này giữ nguyên [[solution-set]] (@thm:bal-moves). Vậy phương trình mới là một trong các [[equivalent-equations]] của phương trình ban đầu, và nó có cùng nghiệm.

::: example ex:und-add (Làm ngược phép cộng)
Giải phương trình $x + 7 = 12$.

$$
\begin{aligned} x + 7 &= 12 && \text{phương trình đã cho} \\ x + 7 - 7 &= 12 - 7 && \text{trừ 7 ở cả hai vế} \\ x &= 5 && \text{tính cả hai vế} \end{aligned}
$$

Thử lại: $5 + 7 = 12$. Nghiệm là $5$. Hãy che phần bên phải rồi làm lại các bước trên giấy.
:::

Trên trục số, $x + 7 = 12$ nói rằng nhảy 7 đơn vị sang phải từ $x$ thì đến 12. @fig:und-jump cho thấy bước nhảy đó, và bước nhảy quay về.

::: figure fig:und-jump {fig=s11-und-jump width=0.7}
Nhảy 7 đơn vị sang phải từ $x$ thì đến 12. Bước nhảy nét đứt 7 đơn vị sang trái từ 12 thì đến $x = 5$.
:::

::: example ex:und-subtract (Làm ngược phép trừ)
Giải phương trình $x - 4 = 9$.

$$
\begin{aligned} x - 4 &= 9 && \text{phương trình đã cho} \\ x - 4 + 4 &= 9 + 4 && \text{cộng 4 vào cả hai vế} \\ x &= 13 && \text{tính cả hai vế} \end{aligned}
$$

Thử lại: $13 - 4 = 9$.
:::

Phương trình $4x = 28$ nói rằng $x$ đã được nhân với 4. Phép toán ngược là chia cho 4. @fig:und-bar-times cho thấy lý do: bốn phần bằng nhau tạo thành 28, nên một phần là một phần tư của 28.

::: figure fig:und-bar-times {fig=s11-und-bar-times width=0.6}
(a) Bốn phần bằng nhau $x$ tạo thành một thanh dài 28. (b) Chia thanh 28 thành 4 phần bằng nhau: mỗi phần là 7.
:::

::: example ex:und-multiply (Làm ngược phép nhân)
Giải phương trình $4x = 28$.

$$
\begin{aligned} 4x &= 28 && \text{phương trình đã cho} \\ 4x \div 4 &= 28 \div 4 && \text{chia cả hai vế cho 4} \\ x &= 7 && \text{tính cả hai vế} \end{aligned}
$$

Thử lại: $4 \cdot 7 = 28$.
:::

::: example ex:und-divide (Làm ngược phép chia)
Giải phương trình $\frac{x}{5} = 3$.

$$
\begin{aligned} \frac{x}{5} &= 3 && \text{phương trình đã cho} \\ \frac{x}{5} \cdot 5 &= 3 \cdot 5 && \text{nhân cả hai vế với 5} \\ x &= 15 && \text{tính cả hai vế} \end{aligned}
$$

Thử lại: $15 \div 5 = 3$.
:::

## Phép nhân với 0 không có phép toán ngược

Nhân một số bất kỳ với 0, bạn được 0. Vậy $1 \cdot 0$, $2 \cdot 0$, $3 \cdot 0$ và $4 \cdot 0$ đều bằng 0. @fig:und-zero cho thấy bốn mũi tên cùng gặp nhau ở 0.

::: figure fig:und-zero {fig=s11-und-zero width=0.45}
Các số 1, 2, 3 và 4 đều đi đến 0 khi bạn nhân với 0. Từ 0 không có một đường duy nhất để quay về.
:::

::: example ex:und-zero (Không phải ví dụ: nhân với 0)
Không có phép toán nào làm ngược lại phép nhân với 0. Nếu một phép toán đưa 0 về lại số ban đầu, nó sẽ phải cho ra 1, 2, 3 và 4 cùng một lúc. Đó là lý do ta không bao giờ chia cho 0, và vì sao cả hai bước biến đổi ở Chương 5 cần một số khác 0 khi nhân.
:::

::: pitfall pit:und-same-sign (Làm ngược bằng phép toán ngược, không lặp lại cùng một bước)
Để giải $x - 4 = 9$, có người học lại trừ 4 lần nữa và viết $x = 5$. Nhưng trừ 4 không làm ngược lại phép trừ 4: tổng cộng nó trừ đi 8. Phép toán ngược của “trừ 4” là “cộng 4”, nên $x = 13$. Thử lại sẽ tìm ra lỗi: $5 - 4 = 1$, không phải $9$.
:::

::: check chk:und-inverse
1. Gọi tên phép toán ngược của mỗi bước: cộng 9, trừ 2, nhân với 6, chia cho 10.
2. Giải $x + 15 = 40$ và $x - 8 = 3$.
3. Giải $6x = 54$ và $\frac{x}{7} = 4$.
4. Vì sao “nhân với 0” không có phép toán ngược?
:::
