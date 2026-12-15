---
title: "Các tính chất quyết định"
source: content/S10-integers-and-rational-numbers/05-multiplying-integers/02-the-laws-decide.md
source_hash: "930abf39"
translator: agent
reviewed_by: ""
---

$(-4) \times 3$ bằng bao nhiêu? Theo phép cộng lặp lại, nó sẽ là “cộng $3$ với nhau $-4$ lần”. Nhưng bạn không thể cộng một số $-4$ lần. Phép cộng lặp lại cần một số tự nhiên các số hạng. Vậy khi thừa số thứ nhất là số âm, ta cần một cách khác để quyết định tích bằng bao nhiêu. Các tính chất của phép tính cho ta cách đó.

## Giữ các tính chất

Trong những cuốn sách trước, phép nhân có các tính chất sau với mọi số tự nhiên, phân số và số thập phân:

- tính chất giao hoán, $a \times b = b \times a$;
- tính chất kết hợp, $(a \times b) \times c = a \times (b \times c)$;
- tính chất phân phối, $a \times (b + c) = a \times b + a \times c$;
- quy tắc nhân với 1, $1 \times a = a$.

Nhờ các tính chất này mà các phép tính có dấu ngoặc, phép nhân nhiều chữ số và các mẹo tính nhẩm mới đúng. Ta muốn chúng cũng đúng với các số âm. Vì vậy ta đặt ra một quy ước.

::: remark rem:imu-keep-laws (Quy ước)
Tích của các số âm được chọn sao cho các tính chất giao hoán, kết hợp, phân phối và quy tắc nhân với 1 đúng với mọi số, dương, âm và 0.
:::

Phần còn lại của chương cho thấy quy ước này không để lại sự lựa chọn nào. Mỗi tích chỉ có một giá trị giữ được các tính chất.

## Một số âm nhân với một số dương

Theo tính chất giao hoán, $(-4) \times 3 = 3 \times (-4)$. Vế phải là một phép cộng lặp lại, và nó bằng $-12$. Vậy $(-4) \times 3 = -12$. Tương tự, $(-6) \times 7 = 7 \times (-6) = -42$.

## Số không nhân với một số bất kỳ

Quy tắc $0 \times a = 0$ đúng với các số tự nhiên. Nó có còn đúng khi $a$ là số âm không? Tính chất phân phối nói là có.

::: proposition prop:imu-zero (Số không nhân với một số bất kỳ)
Với mọi số $a$,
$$0 \times a = 0.$$
:::

::: proof
Vì $0 + 0 = 0$, tính chất phân phối cho $0 \times a = (0 + 0) \times a = 0 \times a + 0 \times a$. Gọi số $0 \times a$ là $p$. Khi đó $p = p + p$. Cộng $-p$ vào cả hai vế. Ở vế trái bạn được $p + (-p) = 0$. Ở vế phải bạn được $p + p + (-p) = p$. Vậy $0 = p$, nghĩa là $0 \times a = 0$.
:::

## Âm một nhân với một số

Nhân với $-1$ biến một số thành [[opposite-number|số đối]] của nó. Trên trục số, phép nhân này đưa mỗi số đến điểm đối xứng của nó qua 0, như trong @fig:imu-mirror.

::: figure fig:imu-mirror {fig=s10-imu-mirror width=1}
Nhân với $-1$ cho số đối. Mũi tên phía trên trục đưa 3 đến $(-1) \times 3 = -3$. Mũi tên phía dưới trục đưa $-2$ đến $(-1) \times (-2) = 2$.
:::

::: proposition prop:imu-minus-one (Âm một nhân với một số)
Với mọi số $a$,
$$(-1) \times a = -a.$$
:::

::: proof
Xét tổng $a + (-1) \times a$. Theo quy tắc nhân với 1, $a = 1 \times a$. Theo tính chất phân phối, $1 \times a + (-1) \times a = (1 + (-1)) \times a$. Đó là $0 \times a$, bằng 0 theo @prop:imu-zero. Vậy $(-1) \times a$ là một số cộng với $a$ được 0. Theo Chương 3, chỉ có một số như vậy, và đó là $-a$. Vậy $(-1) \times a = -a$.
:::

Với một số dương $a$, điều này khớp với những gì ta đã biết: $(-1) \times 5 = 5 \times (-1) = -5$. Với một số âm $a$, nó nói một điều mới. Chẳng hạn, $(-1) \times (-5) = -(-5) = 5$. Mục sau xem xét điều này kỹ hơn.

::: example ex:imu-laws (Tích suy ra từ các tính chất)
1. $(-4) \times 3 = 3 \times (-4) = -12$, theo tính chất giao hoán.
2. $(-9) \times 6 = 6 \times (-9) = -54$.
3. $0 \times (-8) = 0$, theo @prop:imu-zero.
4. $(-1) \times 7 = -7$ và $(-1) \times 0.25 = -0.25$, theo @prop:imu-minus-one.
5. $(-2.5) \times 4 = 4 \times (-2.5) = -10$.
:::

::: example ex:imu-laws-non (Một ví dụ sai)
Leo viết $0 \times (-8) = -8$. Bạn ấy nghĩ rằng một tích có thừa số âm thì phải âm. Nhưng không nhóm nào của một thứ gì thì là không có gì, và chứng minh của @prop:imu-zero đúng với mọi số. Vậy $0 \times (-8) = 0$. Số 0 không dương cũng không âm, và một tích có thừa số 0 thì bằng 0.
:::

## Cách làm khi thừa số thứ nhất là số âm

::: example ex:imu-method (Một số âm nhân với một số dương)
Tính $(-15) \times 6$, và kiểm tra đáp số bằng tính chất phân phối.

Bước 1. Dùng tính chất giao hoán: $(-15) \times 6 = 6 \times (-15)$.

Bước 2. Dùng @prop:imu-whole-times-negative: $6 \times (-15) = -(6 \times 15) = -90$.

Bước 3. Kiểm tra. Theo tính chất phân phối, $(-15) \times 6 + 15 \times 6 = ((-15) + 15) \times 6 = 0 \times 6 = 0$. Vậy $(-15) \times 6$ là số đối của $15 \times 6 = 90$. Đó là $-90$, như ở Bước 2.
:::

::: pitfall pit:imu-repeated (Phép cộng lặp lại cần một số tự nhiên)
Đừng đọc $(-4) \times 3$ là “cộng 3 với nhau $-4$ lần”. Phép cộng lặp lại chỉ dùng được khi số các số hạng là một số tự nhiên. Khi thừa số thứ nhất là số âm, hãy đổi chỗ các thừa số bằng tính chất giao hoán, hoặc dùng các quy tắc của mục sau.
:::

::: check chk:imu-the-laws-decide
1. Tính $(-7) \times 8$ và $(-11) \times 3$.
2. Tính $0 \times (-15)$, $(-1) \times 13$ và $(-1) \times (-13)$.
3. Trong chứng minh của @prop:imu-zero, ta đã dùng tính chất nào, và ở đâu?
4. Dùng tính chất phân phối để tính $(-3) \times 4 + (-3) \times 6$ theo hai cách.
:::
