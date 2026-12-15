---
title: "Chia đều một số thập phân"
source: content/S6-decimals-and-percent/06-dividing-decimals/01-ddiv-sharing.md
source_hash: "fab019b6"
translator: agent
reviewed_by: ""
---

Ba bạn nhỏ chia đều 0.6 kg anh đào. Mỗi bạn được bao nhiêu? Đây là một câu hỏi chia đều: $0.6 \div 3$.

## Chia đều các phần mười

Hãy đọc 0.6 là 6 phần mười. Sáu phần mười chia đều cho 3 thì mỗi phần được 2 phần mười, như 6 quả táo chia đều cho 3 thì mỗi phần được 2 quả táo. Hãy nhìn @fig:ddiv-share-tenths.

::: figure fig:ddiv-share-tenths {fig=s6-ddiv-share-tenths width=0.8}
Một dải giấy là một cái nguyên được cắt thành 10 phần mười. Sáu phần mười được tô màu. Chúng tạo thành 3 nhóm bằng nhau, mỗi nhóm 2 phần mười.
:::

Vậy $0.6 \div 3 = 0.2$, và mỗi bạn được 0.2 kg. Hãy kiểm tra bằng một phép nhân: $3 \times 0.2 = 0.6$.

Cũng như vậy, $0.08 \div 4$ là 8 phần trăm chia đều cho 4, tức là 2 phần trăm. Vậy $0.08 \div 4 = 0.02$.

::: proposition prop:ddiv-share-tenths (Chia đều các phần mười)
Nếu số tự nhiên $a$ chia hết cho số tự nhiên $n$, thì $a$ phần mười chia cho $n$ là $a \div n$ phần mười:
$$\frac{a}{10} \div n = \frac{a \div n}{10}.$$
Điều này cũng đúng với phần trăm và phần nghìn.
:::

::: proof (Vì sao lại như vậy)
Các phần mười là các phần bằng nhau của một cái nguyên, như ở @fig:ddiv-share-tenths. Để chia đều $a$ phần mười thành $n$ nhóm bằng nhau, ta chia đều $a$ vật thành $n$ nhóm. Mỗi nhóm được $a \div n$ vật, và các vật đó là các phần mười. Kiểm tra bằng một phép nhân: $n$ nhóm, mỗi nhóm $a \div n$ phần mười, tạo thành $a$ phần mười.
:::

## Khi các đơn vị không chia đều được

Ben chia một sợi dây dài 5.2 m thành 4 đoạn bằng nhau. Mỗi đoạn dài bao nhiêu? Ở đây 5 đơn vị không chia đều được cho 4. Hãy nhìn @fig:ddiv-exchange.

::: figure fig:ddiv-exchange {fig=s6-ddiv-exchange width=1}
Các khối cơ số mười cho $5.2 \div 4$. Một tấm vuông lớn là một đơn vị, và một thanh mảnh là một phần mười. Trên cùng: 5.2 là 5 đơn vị và 2 phần mười. Ở giữa: một trong các đơn vị được cắt thành 10 phần mười, vậy ta có 4 đơn vị và 12 phần mười. Dưới cùng: 4 phần bằng nhau, mỗi phần là 1 đơn vị và 3 phần mười.
:::

1. Chia đều các đơn vị trước. Mỗi phần được 1 đơn vị, và còn lại 1 đơn vị.
2. Cắt đơn vị còn lại thành 10 phần mười. Cùng với 2 phần mười, bây giờ có 12 phần mười.
3. Chia đều 12 phần mười. Mỗi phần được 3 phần mười.

Vậy $5.2 \div 4 = 1.3$, và mỗi đoạn dây dài 1.3 m. Đây là phép đổi mà bạn biết từ S2: 1 chục là 10 đơn vị. Bây giờ 1 đơn vị là 10 phần mười, và 1 phần mười là 10 phần trăm.

## Phép chia theo cột có dấu thập phân

Phép chia theo cột làm các bước này một cách ngắn gọn. Hãy nhìn @fig:ddiv-long-735. Hình cho thấy $7.35 \div 3$.

::: figure fig:ddiv-long-735 {fig=s6-ddiv-long-735 width=0.4}
Phép chia theo cột $7.35 \div 3 = 2.45$. Dấu thập phân ở thương nằm trên dấu thập phân của 7.35.
:::

- 7 đơn vị chia cho 3 được 2 đơn vị, dư 1 đơn vị.
- 1 đơn vị và 3 phần mười là 13 phần mười. 13 phần mười chia cho 3 được 4 phần mười, dư 1 phần mười.
- 1 phần mười và 5 phần trăm là 15 phần trăm. 15 phần trăm chia cho 3 được 5 phần trăm.

Thương là 2 đơn vị, 4 phần mười và 5 phần trăm: $7.35 \div 3 = 2.45$. Mỗi chữ số của thương nằm trên chữ số cùng hàng, vậy dấu thập phân của thương nằm trên dấu thập phân của 7.35.

::: example ex:ddiv-long-zero (Một chữ số 0 ở thương)
Hãy tìm $8.12 \div 4$. 8 đơn vị chia cho 4 được 2 đơn vị. 1 phần mười chia cho 4 được 0 phần mười, dư 1 phần mười. Hãy viết chữ số 0 ở thương. 1 phần mười và 2 phần trăm là 12 phần trăm, và $12 \div 4 = 3$. Vậy $8.12 \div 4 = 2.03$. Kiểm tra: $4 \times 2.03 = 8.12$.
:::

::: pitfall pit:ddiv-lost-zero (Đừng làm mất chữ số 0)
Ở @ex:ddiv-long-zero, một số bạn viết $8.12 \div 4 = 2.3$. Các bạn ấy quên 0 phần mười. Nhưng $4 \times 2.3 = 9.2$, không phải 8.12. Một chữ số 0 giữ một hàng, như trong $816 \div 8 = 102$ ở S4. Một phép ước lượng nhanh cũng tìm ra lỗi: 8.12 khoảng 8, và $8 \div 4 = 2$, vậy kết quả lớn hơn 2 một chút.
:::

::: check chk:ddiv-sharing
1. Hãy tìm $0.9 \div 3$ và $0.12 \div 4$.
2. Hãy tìm $6.4 \div 4$. Nói xem bạn đổi gì.
3. Hãy tìm $9.45 \div 5$ bằng phép chia theo cột. Kiểm tra bằng một phép nhân.
:::
