---
title: "Lũy thừa của số âm"
source: content/S10-integers-and-rational-numbers/10-powers-order/02-powers-of-negative-numbers.md
source_hash: "5cc2c65e"
translator: agent
reviewed_by: ""
---

[[base-of-power|Cơ số]] của một lũy thừa có thể là số âm. Khi đó $(-2)^{2} = (-2) \times (-2) = 4$ và $(-2)^{3} = (-2) \times (-2) \times (-2) = -8$. Nhân với $-2$ thêm một lần nữa thì được $16$, rồi $-32$. @fig:pwr-negative cho thấy các lũy thừa này trên trục số. Mỗi thừa số $-2$ mới làm khoảng cách tới 0 tăng gấp đôi và đưa số sang phía bên kia. Vì vậy các dấu thay phiên nhau: âm, dương, âm, dương.

::: figure fig:pwr-negative {fig=s10-pwr-negative width=0.95}
Các lũy thừa $(-2)^{1} = -2$, $(-2)^{2} = 4$, $(-2)^{3} = -8$ và $(-2)^{4} = 16$. Mỗi cung nhân với $-2$ và đi qua 0.
:::

::: proposition prop:pwr-sign (Dấu của một lũy thừa của số âm)
Cho $a$ là một số âm và $n \ge 1$ là một số tự nhiên. Nếu $n$ chẵn, thì $a^{n}$ là số dương. Nếu $n$ lẻ, thì $a^{n}$ là số âm. Trong cả hai trường hợp, $\lvert a^{n} \rvert = \lvert a \rvert^{n}$.
:::

::: proof
Lũy thừa $a^{n}$ là một tích của $n$ thừa số, và tất cả chúng đều âm. Ở Chương 5 ta đã thấy một tích là số dương khi số các thừa số âm của nó là số chẵn, và là số âm khi số đó là số lẻ. Ở đây số đó là $n$. Giá trị tuyệt đối của một tích là tích các giá trị tuyệt đối, nên $\lvert a^{n} \rvert$ là tích của $n$ thừa số $\lvert a \rvert$, tức là $\lvert a \rvert^{n}$.
:::

Các lũy thừa của $-1$ là trường hợp đơn giản nhất. Chúng là $-1, 1, -1, 1, \ldots$, nên $(-1)^{n} = 1$ với $n$ chẵn, và $(-1)^{n} = -1$ với $n$ lẻ. Chẳng hạn, $(-1)^{100} = 1$ và $(-1)^{101} = -1$.

::: example ex:pwr-negative (Lũy thừa của số âm và của phân số)
1. $(-3)^{2} = 9$: số mũ 2 là số chẵn.
2. $(-3)^{3} = -27$: số mũ 3 là số lẻ.
3. $(-10)^{4} = 10{,}000$ và $(-10)^{5} = -100{,}000$.
4. $(-\tfrac{1}{2})^{3} = -\tfrac{1}{8}$, và $(-\tfrac{2}{3})^{2} = \tfrac{4}{9}$.
5. $(-0.1)^{2} = 0.01$ và $(-0.1)^{3} = -0.001$.
:::

Với phân số có một quy tắc ngắn gọn. Tích $\tfrac{a}{b} \times \tfrac{a}{b} \times \cdots$ với $n$ thừa số bằng $\tfrac{a \times a \times \cdots}{b \times b \times \cdots}$, theo quy tắc nhân phân số ở Chương 9. Vậy $(\tfrac{a}{b})^{n} = \tfrac{a^{n}}{b^{n}}$. Chẳng hạn, $(\tfrac{2}{3})^{3} = \tfrac{8}{27}$.

::: example ex:pwr-negative-non (Một ví dụ sai)
Leo nói rằng $(-2)^{4} = -16$, vì “cơ số là số âm, nên lũy thừa là số âm”. Nhưng số mũ 4 là số chẵn. Tích $(-2) \times (-2) \times (-2) \times (-2)$ có bốn thừa số âm, nên nó là số dương: $(-2)^{4} = 16$. Một cơ số âm chỉ cho một lũy thừa âm khi số mũ là số lẻ.
:::

## Cách làm: lũy thừa của một phân số âm

::: example ex:pwr-method-negative (Lũy thừa của một phân số âm)
Tìm $(-\tfrac{3}{2})^{5}$.

Bước 1. Xác định dấu. Cơ số là số âm và số mũ 5 là số lẻ, nên lũy thừa là số âm.

Bước 2. Tìm lũy thừa của giá trị tuyệt đối: $(\tfrac{3}{2})^{5} = \tfrac{3^{5}}{2^{5}}$.

Bước 3. Tính: $3^{5} = 243$ và $2^{5} = 32$.

Bước 4. Vậy $(-\tfrac{3}{2})^{5} = -\tfrac{243}{32} = -7\tfrac{19}{32}$.
:::

::: pitfall pit:pwr-square-sign (Một bình phương không bao giờ là số âm)
Bình phương của một số dương là số dương, và bình phương của một số âm cũng là số dương. Bình phương của 0 là 0. Vì vậy không có số hữu tỉ nào có bình phương là số âm. Nếu trong bài làm bạn tìm được $a^{2} = -9$, hãy tìm lỗi sai về dấu.
:::

::: check chk:pwr-powers-of-negative-numbers
1. Tìm $(-5)^{2}$, $(-5)^{3}$ và $(-1)^{7}$.
2. Không tính, hãy xác định dấu của $(-7)^{12}$ và của $(-\tfrac{1}{3})^{9}$.
3. Tìm $(-\tfrac{3}{4})^{2}$ và $(-0.2)^{3}$.
4. Những số nào có bình phương bằng 49?
:::
