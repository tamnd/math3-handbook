---
title: "Phương pháp của Euclid"
source: content/S10-integers-and-rational-numbers/08-gcd-lcm/04-euclids-method.md
source_hash: "3fdb7613"
translator: agent
reviewed_by: ""
---

Tìm $\gcd(1071, 462)$. Các phân tích ra thừa số nguyên tố không dễ tìm. Euclid đã tìm ra một phương pháp hoàn toàn không cần phân tích ra thừa số. Nó dựa trên một sự kiện về phép trừ.

::: proposition prop:gcl-subtract (Một ước chung chia hết hiệu)
Cho $a$ lớn hơn $b$. Mọi ước chung của $a$ và $b$ đều chia hết $a - b$. Mọi ước chung của $a - b$ và $b$ đều chia hết $a$. Vậy $\gcd(a, b) = \gcd(a - b, b)$.
:::

::: proof
Cho $d$ chia hết $a$ và $b$, tức là $a = d \times m$ và $b = d \times n$. Khi đó $a - b = d \times (m - n)$, nên $d$ chia hết $a - b$. Bây giờ cho $d$ chia hết $a - b$ và $b$. Khi đó $a = (a - b) + b$ là tổng của hai bội của $d$, nên $d$ chia hết $a$. Vậy hai cặp $a, b$ và $a - b, b$ có cùng các ước chung, do đó có cùng ước chung lớn nhất.
:::

Vậy ta có thể thay số lớn hơn bằng hiệu, lặp đi lặp lại. Các số nhỏ dần, nhưng ước chung lớn nhất không thay đổi. Khi hai số bằng nhau, ước chung lớn nhất chính là số đó. Với 18 và 12: $\gcd(18, 12) = \gcd(6, 12) = \gcd(6, 6) = 6$.

@fig:gcl-squares cho thấy cùng các bước đó với một hình chữ nhật 18 nhân 12. Cắt ra hình vuông lớn nhất, cạnh 12. Còn lại một dải 6 nhân 12. Cắt các hình vuông cạnh 6 từ dải đó. Hình vuông cuối cùng có cạnh $\gcd(18, 12) = 6$, và các hình vuông cỡ này lát kín toàn bộ hình chữ nhật.

::: figure fig:gcl-squares {fig=s10-gcl-squares width=0.6}
Phương pháp của Euclid trên một hình chữ nhật 18 nhân 12: cắt ra một hình vuông cạnh 12, rồi hai hình vuông cạnh 6. Hình vuông cuối cùng có cạnh $\gcd(18, 12) = 6$.
:::

## Số dư giúp làm nhanh hơn

Khi một số lớn hơn số kia rất nhiều, bạn phải trừ cùng một số nhiều lần. Phép chia có dư làm tất cả các phép trừ đó trong một bước. Nếu $a = q \times b + r$, thì trừ $b$ khỏi $a$ lặp lại $q$ lần sẽ còn lại $r$. Vậy $\gcd(a, b) = \gcd(b, r)$. Lặp lại cho đến khi số dư bằng 0. Số dư cuối cùng khác 0 là ước chung lớn nhất.

::: example ex:gcl-euclid (Phương pháp của Euclid)
1. $\gcd(84, 126)$: $126 = 1 \times 84 + 42$ và $84 = 2 \times 42 + 0$. Vậy $\gcd(84, 126) = 42$.
2. $\gcd(1071, 462)$: $1071 = 2 \times 462 + 147$, rồi $462 = 3 \times 147 + 21$, rồi $147 = 7 \times 21 + 0$. Vậy $\gcd(1071, 462) = 21$.
3. $\gcd(35, 12)$: $35 = 2 \times 12 + 11$, $12 = 1 \times 11 + 1$, $11 = 11 \times 1 + 0$. Vậy ước chung lớn nhất là 1, và 35 và 12 là nguyên tố cùng nhau.
:::

::: example ex:gcl-euclid-non (Một ví dụ sai)
Leo nghĩ rằng $\gcd(a, b)$ luôn bằng $a - b$. Với 18 và 12, điều này đúng do may mắn: $18 - 12 = 6$. Nhưng với 20 và 8, $20 - 8 = 12$, và 12 không chia hết 8. Hiệu là một bước của phương pháp, không phải là đáp số: $\gcd(20, 8) = \gcd(12, 8) = \gcd(4, 8) = \gcd(4, 4) = 4$.
:::

## Cách làm: dùng số dư

::: example ex:gcl-method-euclid (Rút gọn về dạng tối giản bằng số dư)
Rút gọn $\tfrac{391}{493}$ về dạng tối giản.

Bước 1. Chia số lớn hơn cho số nhỏ hơn: $493 = 1 \times 391 + 102$.

Bước 2. Chia 391 cho số dư 102: $391 = 3 \times 102 + 85$.

Bước 3. Tiếp tục: $102 = 1 \times 85 + 17$, và $85 = 5 \times 17 + 0$.

Bước 4. Số dư cuối cùng khác 0 là 17. Vậy $\gcd(391, 493) = 17$.

Bước 5. Chia: $391 \div 17 = 23$ và $493 \div 17 = 29$. Vậy $\tfrac{391}{493} = \tfrac{23}{29}$.
:::

::: pitfall pit:gcl-last-remainder (Đáp số không phải là 0)
Phương pháp dừng lại khi số dư bằng 0. Nhưng ước chung lớn nhất là số dư của bước trước đó, số dư cuối cùng khác 0. Trong ví dụ trên, ước chung lớn nhất là 17, không phải 0.
:::

::: check chk:gcl-euclids-method
1. Dùng phép trừ để tìm $\gcd(45, 27)$.
2. Dùng số dư để tìm $\gcd(252, 198)$.
3. Dùng phương pháp của Euclid để xét xem 221 và 323 có nguyên tố cùng nhau không.
4. Vì sao ước chung lớn nhất không thay đổi khi bạn thay $a$ bằng $a - b$?
:::
