---
title: Cấp của một phần tử khả nghịch
source: content/T1-elementary-number-theory/02-primitive-roots/01-ord-order.md
source_hash: "e9b9fea2"
translator: agent
reviewed_by: ""
---

Định lý Euler cho một số mũ đưa mọi phần tử khả nghịch về 1. Với một phần tử khả nghịch riêng lẻ, một số mũ nhỏ hơn thường cũng làm được điều đó. Modulo 11, $3^5 \equiv 1$ dù $\varphi(11) = 10$, và modulo 12 mọi phần tử khả nghịch đều có $a^2 \equiv 1$.

::: definition def:ord-order (Cấp modulo n)
Cho $n \geq 2$ và $\gcd(a, n) = 1$. **Cấp nhân** của $a$ modulo $n$ là số nguyên nhỏ nhất $k \geq 1$ với $a^k \equiv 1 \pmod n$. Ta viết nó là $\operatorname{ord}_n(a)$, và ta thường nói cấp của $a$.
:::

::: lean def:ord-order
:::

Cấp tồn tại, vì $a^{\varphi(n)} \equiv 1$ theo @prop:euler-theorem, nên có một số mũ $k \geq 1$ thỏa mãn. Chỉ các phần tử khả nghịch mới có cấp: nếu $a^k \equiv 1$ với $k \geq 1$, thì $a \cdot a^{k-1} \equiv 1$, nên $a$ là khả nghịch. Các cấp modulo 11 là

$$
\begin{array}{c|cccccccccc} a & 1 & 2 & 3 & 4 & 5 & 6 & 7 & 8 & 9 & 10 \\ \hline \operatorname{ord}_{11}(a) & 1 & 10 & 5 & 5 & 5 & 10 & 10 & 10 & 5 & 2 \end{array}
$$

Mọi cấp ở đây đều chia hết 10. Đây không phải là ngẫu nhiên, và kết quả tiếp theo cho biết tại sao.

::: proposition prop:ord-divides (Các số mũ cho 1)
Cho $\gcd(a, n) = 1$ và $d = \operatorname{ord}_n(a)$. Khi đó $a^m \equiv 1 \pmod n$ khi và chỉ khi $d \mid m$. Tổng quát hơn, $a^i \equiv a^j$ khi và chỉ khi $i \equiv j \pmod d$. Đặc biệt $d$ chia hết $\varphi(n)$.
:::

::: proof
Chia $m$ cho $d$: $m = qd + r$ với $0 \leq r < d$. Khi đó $a^m = (a^d)^q a^r \equiv a^r$. Nếu $a^m \equiv 1$, thì $a^r \equiv 1$, và $r = 0$, vì $d$ là số mũ dương nhỏ nhất cho 1. Vậy $d \mid m$. Ngược lại, nếu $m = qd$, thì $a^m = (a^d)^q \equiv 1$. Với khẳng định thứ hai, cho $i \geq j$ và nhân $a^i \equiv a^j$ với nghịch đảo của $a^j$: điều này xảy ra khi và chỉ khi $a^{i-j} \equiv 1$, tức là khi và chỉ khi $d \mid i - j$. Định lý Euler và khẳng định thứ nhất cho $d \mid \varphi(n)$.
:::

::: lean prop:ord-divides
:::

Vậy các lũy thừa $1, a, a^2, \dots, a^{d-1}$ là $d$ phần tử khả nghịch khác nhau, và sau chúng danh sách lặp lại với chu kỳ $d$. Trên một mặt đồng hồ của các phần tử khả nghịch, các lũy thừa của $a$ tạo thành một chu trình khép kín có độ dài $d$, như trong @fig:ord-opening. Mệnh đề cũng làm cho các lũy thừa lớn trở nên dễ. Modulo 11, $3^{1000} \equiv 1$, vì $5 \mid 1000$.

@fig:ord-orders-table cho thấy các cấp với mọi môđun đến 20. Trong một số hàng xuất hiện một cấp bằng $\varphi(n)$, và trong các hàng của 8, 12, 15, 16 và 20 thì không. @sec:ord-which-n giải thích quy luật này.

::: figure fig:ord-orders-table {fig=t1-ord-orders-table width=0.95}
Các cấp modulo $n$ với $n = 2, \dots, 20$. Ô ở hàng $n$ và cột $a$ chứa $\operatorname{ord}_n(a)$, hoặc một dấu chấm khi $a$ không khả nghịch. Các ô màu xanh có cấp $\varphi(n)$. Các hàng của 8, 12, 15, 16 và 20 (màu cam) không có ô màu xanh nào.
:::

Cấp thay đổi thế nào khi ta lấy một lũy thừa của $a$? Một lũy thừa của một phần tử khả nghịch cấp $d$ có cấp chia hết $d$. Giá trị chính xác phụ thuộc vào một ước chung lớn nhất.

::: proposition prop:ord-order-of-power (Cấp của một lũy thừa)
Cho $\gcd(a, n) = 1$, $d = \operatorname{ord}_n(a)$ và $k \geq 1$. Khi đó
$$
\operatorname{ord}_n(a^k) = \frac{d}{\gcd(k, d)}.
$$
Đặc biệt $a^k$ có cấp $d$ khi và chỉ khi $\gcd(k, d) = 1$.
:::

::: proof
Cho $g = \gcd(k, d)$. Theo @prop:ord-divides, $(a^k)^m \equiv 1$ khi và chỉ khi $d \mid km$. Chia cho $g$: điều này xảy ra khi và chỉ khi $d/g$ chia hết $(k/g) m$. Vì $\gcd(d/g, k/g) = 1$, điều này xảy ra khi và chỉ khi $d/g \mid m$, theo bổ đề Euclid. Vậy số $m \geq 1$ nhỏ nhất như vậy là $d/g$.
:::

::: lean prop:ord-order-of-power
:::

Modulo 11, 2 có cấp 10. Vậy $4 = 2^2$ có cấp $10/2 = 5$, $10 \equiv 2^5$ có cấp $10/5 = 2$, và $8 = 2^3$ có cấp 10, như bảng cho thấy. Trong các lũy thừa $a, a^2, \dots, a^d$, có đúng $\varphi(d)$ lũy thừa có cấp đầy đủ $d$, mỗi lũy thừa ứng với một $k \leq d$ nguyên tố cùng nhau với $d$.

Hai sự kiện về cấp dưới định lý phần dư Trung Hoa sẽ có ích. Cho $\gcd(m, n) = 1$. Khi đó $a^e \equiv 1 \pmod{mn}$ khi và chỉ khi $a^e \equiv 1$ modulo $m$ và modulo $n$. Vậy theo @prop:ord-divides,
$$
\operatorname{ord}_{mn}(a) = \operatorname{lcm}\bigl(\operatorname{ord}_m(a), \operatorname{ord}_n(a)\bigr).
$$
Ví dụ $\operatorname{ord}_{77}(2) = \operatorname{lcm}(3, 10) = 30$, vì 2 có cấp 3 modulo 7 và cấp 10 modulo 11.

::: check chk:ord-order
1. Hãy tìm $\operatorname{ord}_{13}(3)$ và $\operatorname{ord}_{13}(2)$.
2. Cấp của 2 modulo 7 là 3. Với những $m$ nào thì $2^m \equiv 1 \pmod 7$? Hãy tìm $2^{100} \bmod 7$.
3. Nếu $\operatorname{ord}_n(a) = 12$, cấp của $a^8$ là bao nhiêu? Của $a^5$ thì sao?
:::
