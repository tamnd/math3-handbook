---
title: "Chia tiếp qua dấu thập phân"
source: content/S6-decimals-and-percent/06-dividing-decimals/02-ddiv-past-the-point.md
source_hash: "bec0eefa"
translator: agent
reviewed_by: ""
---

Kim có một dải ruy băng dài 7 m. Bạn ấy cắt nó thành 4 đoạn bằng nhau cho 4 món quà. Mỗi đoạn dài bao nhiêu?

## Số dư chưa phải là kết thúc

Ở S3, bạn đã viết $7 \div 4 = 1$ dư 3. Với dải ruy băng, điều này nói: mỗi đoạn dài 1 m, và còn thừa 3 m ruy băng. Nhưng Kim không muốn thừa ruy băng. Bạn ấy có thể cắt cả 3 m đó. Hãy nhìn @fig:ddiv-ribbon.

::: figure fig:ddiv-ribbon {fig=s6-ddiv-ribbon width=1}
Một dải ruy băng dài 7 m đặt trên một cây thước chia theo mét. Nó được cắt thành 4 đoạn bằng nhau, mỗi đoạn 1.75 m.
:::

Ta viết 7 thành 7.00. Điều này không làm thay đổi số: 7 đơn vị là 70 phần mười, và 70 phần mười là 700 phần trăm. Bây giờ phép chia có thể đi tiếp qua dấu thập phân. Hãy nhìn @fig:ddiv-long-7by4.

::: figure fig:ddiv-long-7by4 {fig=s6-ddiv-long-7by4 width=0.4}
Phép chia theo cột $7.00 \div 4 = 1.75$.
:::

- 7 đơn vị chia cho 4 được 1 đơn vị, dư 3 đơn vị.
- 3 đơn vị là 30 phần mười. 30 phần mười chia cho 4 được 7 phần mười, dư 2 phần mười.
- 2 phần mười là 20 phần trăm. 20 phần trăm chia cho 4 được 5 phần trăm, dư 0.

Vậy $7 \div 4 = 1.75$, và mỗi đoạn ruy băng dài 1.75 m. Kiểm tra: $4 \times 1.75 = 7$.

::: pitfall pit:ddiv-remainder-point (Số dư không phải là một số thập phân)
Ben viết $7 \div 4 = 1.3$, vì kết quả là “1 dư 3”. Điều này sai. Số dư 3 có nghĩa là 3 đơn vị chưa được chia. Nó không có nghĩa là 3 phần mười. Kiểm tra: $4 \times 1.3 = 5.2$, không phải 7. Để chia số dư, hãy đổi nó thành phần mười và chia tiếp.
:::

Bạn có thể viết thêm bao nhiêu chữ số 0 sau dấu thập phân cũng được, tùy theo bạn cần. Hãy dừng khi số dư là 0. Ở Chương 7, bạn thấy rằng với một số phép chia, số dư không bao giờ bằng 0.

::: example ex:ddiv-rice (Chia đều 9 cho 8)
Lan chia đều 9 kg gạo vào 8 túi. Hãy viết 9 thành 9.000. Rồi tính $9 \div 8$: 9 đơn vị cho 1 đơn vị, dư 1. 10 phần mười cho 1 phần mười, dư 2. 20 phần trăm cho 2 phần trăm, dư 4. 40 phần nghìn cho 5 phần nghìn, dư 0. Mỗi túi có 1.125 kg.
:::

## Phân số thành số thập phân

Ở S5, Chương 10, bạn đã thấy rằng một phân số là một phép chia: $\frac{3}{4} = 3 \div 4$. Vậy một phép chia biến một phân số thành một số thập phân. Hãy viết 3 thành 3.00. Rồi $3 \div 4 = 0.75$, và $\frac{3}{4} = 0.75$.

@fig:ddiv-three-quarters cho thấy cùng kết quả đó với các hình vuông một trăm ô. Hãy chia đều 3 cái nguyên cho 4. Cắt mỗi cái nguyên thành 4 khối bằng nhau, mỗi khối 25 ô, và đưa cho một phần chia một khối của mỗi cái nguyên. Phần chia đó được 3 khối. Ghép chúng lại trên một hình vuông một trăm ô: chúng lấp đầy 75 ô trong 100 ô.

::: figure fig:ddiv-three-quarters {fig=s6-ddiv-three-quarters width=0.95}
(a) Ba cái nguyên. Mỗi hình vuông một trăm ô được cắt thành 4 khối bằng nhau, mỗi khối 25 ô, và một khối của mỗi cái nguyên được tô màu: phần dành cho một phần chia. (b) 3 khối của phần chia đó được ghép lại trên một hình vuông một trăm ô: 75 phần trăm.
:::

::: proposition prop:ddiv-fraction-division (Một phân số là một phép chia)
Với các số tự nhiên $a$ và $b$, $b$ khác 0, phân số $\frac{a}{b}$ và thương $a \div b$ là cùng một số. Vậy phép chia theo cột $a$ cho $b$, chia tiếp qua dấu thập phân, cho số thập phân của $\frac{a}{b}$.
:::

::: proof (Vì sao lại như vậy)
Hãy chia đều $a$ cái nguyên thành $b$ phần bằng nhau. Cắt mỗi cái nguyên thành $b$ phần bằng nhau, và đưa cho mỗi phần chia một phần của mỗi cái nguyên. Vậy mỗi phần chia là $a$ phần có kích thước $\frac{1}{b}$, tức là $\frac{a}{b}$. Ở @fig:ddiv-three-quarters, 3 cái nguyên được chia đều cho 4. Một phần chia được một khối của mỗi cái nguyên, tức là 3 khối $\frac{1}{4}$, và đó là $\frac{3}{4}$. Ghép lại, 3 khối lấp đầy 75 ô của một hình vuông một trăm ô, nên $\frac{3}{4} = 0.75$. Phép chia theo cột tìm cùng phần chia đó theo phần mười, phần trăm và phần nghìn.
:::

Đây là thêm một số phân số mà phép chia biến thành số thập phân:

$$\frac{1}{2} = 0.5, \qquad \frac{1}{4} = 0.25, \qquad \frac{1}{5} = 0.2, \qquad \frac{3}{8} = 0.375, \qquad \frac{7}{20} = 0.35.$$

Với $\frac{1}{2}$, $\frac{1}{5}$ và $\frac{7}{20}$, còn có cách thứ hai: làm cho mẫu số là 10 hoặc 100, như ở S5, Chương 3. Ví dụ, $\frac{7}{20} = \frac{35}{100} = 0.35$. Phép chia dùng được cho mọi phân số, cả khi không dễ thấy một mẫu số như vậy, chẳng hạn với $\frac{3}{8}$.

::: check chk:ddiv-past-point
1. Hãy tìm $5 \div 4$ và $3 \div 8$.
2. Ben nói rằng $11 \div 2 = 5.1$. Hãy tìm lỗi của bạn ấy và kết quả đúng.
3. Hãy viết $\frac{9}{20}$ và $\frac{5}{8}$ thành số thập phân.
:::
