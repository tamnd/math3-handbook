---
title: Số chẵn, số lẻ và các số liên tiếp
source: content/S11-expressions-and-equations/02-writing-expressions/04-even-odd-consecutive.md
source_hash: "dcb102a1"
translator: agent
reviewed_by: ""
---

Xếp 10 viên đếm thành từng cặp. Bạn được 5 cặp, và không thừa viên nào. Xếp 11 viên đếm thành từng cặp. Bạn được 5 cặp và thừa một viên. @fig:wri-even-odd vẽ hai hàng đó.

::: figure fig:wri-even-odd {fig=s11-wri-even-odd width=0.7}
Mười viên đếm tạo thành 5 cặp, nên $10 = 2 \cdot 5$. Mười một viên đếm tạo thành 5 cặp và thừa một viên, nên $11 = 2 \cdot 5 + 1$.
:::

Một số là số chẵn khi các viên đếm của nó xếp được thành từng cặp mà không thừa viên nào. Khi đó số đó bằng 2 nhân với số cặp. Một số là số lẻ khi thừa ra một viên. Dùng chữ, ta có thể viết mọi số chẵn và mọi số lẻ cùng một lúc. Trong mục này, các chữ thay cho các số nguyên.

- Một số chẵn có dạng $2n$ với $n$ là một số nguyên. Với $n = 0, 1, 2, 3$, ta được $0, 2, 4, 6$.
- Một số lẻ có dạng $2n + 1$ với $n$ là một số nguyên. Với $n = 0, 1, 2, 3$, ta được $1, 3, 5, 7$.

Chữ $n$ đếm số cặp. Với $n$ âm, các biểu thức này vẫn đúng: $2 \cdot (-3) = -6$ là số chẵn, và $2 \cdot (-3) + 1 = -5$ là số lẻ.

::: example ex:wri-next-even (Các số liền kề của số chẵn và số lẻ)
Bước 1. Số chẵn liền sau $2n$ lớn hơn nó 2 đơn vị, nên đó là $2n + 2$. Với $n = 5$, ta được 10 và 12.

Bước 2. Số lẻ liền sau $2n + 1$ là $2n + 3$. Với $n = 5$, ta được 11 và 13.

Bước 3. Số liền sau số chẵn $2n$ là $2n + 1$, là một số lẻ. Vậy trên trục số, số chẵn và số lẻ xen kẽ nhau.
:::

## Tổng của hai số lẻ

Lấy hai số lẻ, 7 và 5. Mỗi số gồm các cặp và thừa một viên. Ở @fig:wri-odd-sum, hai viên lẻ ghép lại thành một cặp mới. Vậy tổng chỉ gồm các cặp, nên nó là số chẵn. Dùng chữ, ta biến hình vẽ này thành một chứng minh cho mọi số lẻ.

::: figure fig:wri-odd-sum {fig=s11-wri-odd-sum width=0.75}
Số lẻ $7 = 2a + 1$ với $a = 3$ và số lẻ $5 = 2b + 1$ với $b = 2$. Hai viên lẻ tạo thành một cặp mới, nên tổng $12$ gồm $6$ cặp.
:::

::: proposition prop:wri-odd-sum (Tổng của hai số lẻ là số chẵn)
Nếu bạn cộng hai số lẻ thì tổng là một số chẵn.
:::

::: proof
Hai số lẻ có thể khác nhau, nên ta đặt cho chúng hai chữ. Viết số thứ nhất là $2a + 1$ và số thứ hai là $2b + 1$, trong đó $a$ và $b$ là các số nguyên. Tổng là $2a + 1 + 2b + 1$. Các cặp viên đếm cho $2a + 2b$, còn hai viên lẻ tạo thêm một cặp, tức là 2. Vậy tổng là $2a + 2b + 2$, tức là $2(a + b + 1)$. Số $a + b + 1$ là một số nguyên, nên tổng bằng 2 nhân với một số nguyên. Nói cách khác, tổng là một số chẵn.
:::

::: lean prop:wri-odd-sum
:::

::: pitfall pit:wri-one-letter (Một chữ cho hai số)
Một số người học viết cả hai số lẻ là $2n + 1$. Khi đó tổng là $(2n + 1) + (2n + 1) = 4n + 2$. Điều này chỉ cho thấy một số lẻ cộng với chính nó là số chẵn, chẳng hạn $7 + 7$. Nó không nói gì về $7 + 5$. Hãy đặt một chữ mới cho mỗi số có thể thay đổi độc lập.
:::

## Các số nguyên liên tiếp

Các số 4, 5 và 6 nối tiếp nhau trên trục số. Mỗi số lớn hơn số đứng trước nó 1 đơn vị.

::: definition def:wri-consecutive (Các số nguyên liên tiếp) {lean="none: a name for the numbers n, n + 1, n + 2; the book states facts about them in propositions"}
Các số nguyên là **các số nguyên liên tiếp** khi mỗi số lớn hơn số đứng trước nó 1 đơn vị. Nếu số đầu tiên trong ba số nguyên liên tiếp là $n$ thì ba số đó là $n$, $n + 1$ và $n + 2$.
:::

Cộng ba số nguyên liên tiếp: $4 + 5 + 6 = 15$, $10 + 11 + 12 = 33$, $99 + 100 + 101 = 300$. Mỗi tổng là một bội của 3. @fig:wri-consecutive cho thấy lý do với $4 + 5 + 6$. Chuyển ô vuông trên cùng của cột 6 sang cột 4. Khi đó cả ba cột đều có 5 ô vuông, đúng bằng số ở giữa.

::: figure fig:wri-consecutive {fig=s11-wri-consecutive width=0.75}
(a) Ba cột gồm $4$, $5$ và $6$ ô vuông. Ô vuông trên cùng của cột cuối chuyển sang cột đầu. (b) Bây giờ mỗi cột có $5$ ô vuông, nên tổng là $3 \cdot 5 = 15$.
:::

::: proposition prop:wri-three-consecutive (Ba số nguyên liên tiếp)
Tổng của ba số nguyên liên tiếp bằng 3 lần số ở giữa. Vậy tổng đó là một bội của 3.
:::

::: proof
Gọi số nguyên đầu tiên là $n$. Khi đó ba số nguyên là $n$, $n + 1$ và $n + 2$, và tổng của chúng là $n + (n + 1) + (n + 2)$. Chuyển 1 từ số cuối sang số đầu, như @fig:wri-consecutive. Mỗi số trong ba số trở thành $n + 1$, và tổng không thay đổi. Vậy tổng là $3(n + 1)$. Số ở giữa là $n + 1$, nên tổng bằng 3 lần số ở giữa. Vì $n + 1$ là một số nguyên nên tổng là một bội của 3.
:::

::: lean prop:wri-three-consecutive
:::

::: example ex:wri-middle (Năm số nguyên liên tiếp)
Viết năm số nguyên liên tiếp có số ở giữa là $m$, và tìm tổng của chúng.

Bước 1. Các số. Hai số đứng trước $m$ là $m - 2$ và $m - 1$. Hai số đứng sau $m$ là $m + 1$ và $m + 2$.

Bước 2. Ghép cặp các số. Số đầu và số cuối cho $(m - 2) + (m + 2) = 2m$. Số thứ hai và số thứ tư cho $(m - 1) + (m + 1) = 2m$.

Bước 3. Tổng. Tổng là $2m + 2m + m = 5m$, tức là 5 lần số ở giữa. Thử lại: $1 + 2 + 3 + 4 + 5 = 15 = 5 \cdot 3$.
:::

Các số 3, 4 và 6 không phải là các số nguyên liên tiếp, vì 6 không lớn hơn 4 đúng 1 đơn vị. Tổng của chúng là 13, không phải là bội của 3. Mệnh đề không nói gì về những số như vậy. Các số 2, 4 và 6 cũng không phải là các số nguyên liên tiếp. Chúng là các số chẵn liên tiếp, $2n$, $2n + 2$ và $2n + 4$.

::: check chk:wri-consecutive
1. Viết số chẵn liền trước $2n$, và số lẻ liền trước $2n + 1$.
2. Ba số nguyên liên tiếp có tổng là 51. Tìm ba số đó.
3. Viết bốn số nguyên liên tiếp bắt đầu từ $n$. Đếm số bản sao của $n$ và số đơn vị để viết tổng của chúng.
4. Ben viết “$(2n + 1) + (2n + 1) = 4n + 2$, vậy tổng của hai số lẻ là số chẵn.” Chứng minh của bạn ấy thiếu điều gì?
:::
