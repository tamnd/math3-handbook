---
title: "Những hình tròn lớn hơn"
source: content/S7-shapes-area-and-volume/09-area-of-a-circle/05-disc-bigger.md
source_hash: "3d5d2571"
translator: agent
reviewed_by: ""
---


Một chiếc pizza 30 cm có diện tích lớn hơn hai chiếc pizza 20 cm. Trong mục này, bạn thấy vì sao. Bạn tìm hiểu điều gì xảy ra với diện tích khi bán kính dài gấp 2 hoặc gấp 3 lần.

## Gấp đôi bán kính

Hãy nhìn @fig:disc-double. Nó cho thấy các hình tròn có bán kính 1 cm, 2 cm và 3 cm trên lưới ô vuông 1 cm. Mỗi hình tròn nằm trong một hình vuông bao quanh nó.

::: figure fig:disc-double {fig=s7-disc-double width=0.75}
Các hình tròn có bán kính 1 cm, 2 cm và 3 cm trên lưới ô vuông 1 cm. Các hình vuông bao quanh chúng chứa 4, 16 và 36 ô vuông nhỏ.
:::

Khi bán kính gấp đôi từ 1 cm lên 2 cm, hình vuông bao quanh hình tròn tăng từ 4 ô vuông nhỏ lên 16 ô, vì nó dài gấp đôi và rộng gấp đôi. Hình tròn cũng tăng theo cùng cách đó: diện tích của nó đi từ $3.14\ \text{cm}^2$ lên $3.14 \times 2 \times 2 = 12.56\ \text{cm}^2$, tức gấp 4 lần. Khi bán kính dài gấp 3 lần, diện tích là $3.14 \times 3 \times 3 = 28.26\ \text{cm}^2$, tức gấp 9 lần.

::: proposition prop:disc-scale (Bán kính lớn hơn, diện tích lớn hơn)
Nếu bán kính của một hình tròn được nhân với một số $k$ thì diện tích được nhân với $k \times k$. Gấp đôi bán kính cho diện tích gấp 4 lần, và gấp 3 lần bán kính cho diện tích gấp 9 lần.
:::

::: proof (Vì sao lại như vậy)
Hình tròn bán kính $r$ có diện tích $3.14 \times r \times r$. Hình tròn bán kính $k \times r$ có diện tích $3.14 \times (k \times r) \times (k \times r)$. Ta có thể nhân các thừa số theo thứ tự bất kỳ, nên số này bằng $k \times k \times (3.14 \times r \times r)$. Đó là $k \times k$ lần diện tích của hình tròn thứ nhất.
:::

Bây giờ chuyện các chiếc pizza đã rõ. Chiếc pizza lớn có bán kính 15 cm, gấp 1.5 lần bán kính của một chiếc nhỏ. Vậy diện tích của nó gấp $1.5 \times 1.5 = 2.25$ lần. Như thế là nhiều hơn 2 chiếc pizza nhỏ.

## Chu vi hình tròn và diện tích

Chu vi của một hình tròn là $2 \times 3.14 \times r$ (Chương 8), và diện tích của nó là $3.14 \times r \times r$. Cả hai đều tăng khi bán kính tăng, nhưng không tăng theo cùng một cách. Bảng sau cho thấy một vài hình tròn.

| bán kính | chu vi hình tròn | diện tích |
|---|---|---|
| 1 cm | 6.28 cm | 3.14 cm$^2$ |
| 2 cm | 12.56 cm | 12.56 cm$^2$ |
| 3 cm | 18.84 cm | 28.26 cm$^2$ |
| 4 cm | 25.12 cm | 50.24 cm$^2$ |
| 10 cm | 62.8 cm | 314 cm$^2$ |

Khi bán kính gấp đôi từ 2 cm lên 4 cm, chu vi hình tròn gấp đôi, từ 12.56 cm lên 25.12 cm. Diện tích tăng gấp 4 lần, từ $12.56\ \text{cm}^2$ lên $50.24\ \text{cm}^2$. Chu vi hình tròn là một độ dài, nên nó tăng như bán kính. Diện tích tăng như một hình vuông bán kính.

::: pitfall pit:disc-units (Độ dài và diện tích không phải là cùng một loại)
Với bán kính 2 cm, bảng cho thấy 12.56 hai lần. Điều này không có nghĩa là chu vi hình tròn và diện tích bằng nhau. Một số là 12.56 cm, một độ dài, còn số kia là $12.56\ \text{cm}^2$, một diện tích. Nếu bạn đo bằng mi-li-mét, hai số đó không còn bằng nhau nữa.
:::

## Diện tích lớn nhất cho một hàng rào

Ben có 62.8 m hàng rào để làm một cái chuồng cho đàn dê của bạn ấy. Hình nào cho đàn dê nhiều cỏ nhất? Hãy nhìn @fig:disc-same-fence.

::: figure fig:disc-same-fence {fig=s7-disc-same-fence width=0.85}
Ba cái chuồng, mỗi cái có hàng rào dài 62.8 m, được vẽ theo cùng một tỉ lệ. (a) Một hình chữ nhật 21.4 m nhân 10 m. (b) Một hình vuông cạnh 15.7 m. (c) Một hình tròn có bán kính 10 m.
:::

::: example ex:disc-fence (Ba cái chuồng)
(a) Một hình chữ nhật 21.4 m nhân 10 m có hàng rào dài $2 \times (21.4 + 10) = 62.8$ m. Diện tích của nó là $214\ \text{m}^2$. (b) Một hình vuông có cạnh $62.8 \div 4 = 15.7$ m có diện tích $15.7 \times 15.7 = 246.49\ \text{m}^2$. (c) Một hình tròn có chu vi hình tròn 62.8 m có bán kính 10 m, vì $2 \times 3.14 \times 10 = 62.8$. Diện tích của nó là $314\ \text{m}^2$, lớn nhất trong ba hình.
:::

Ở Chương 6, bạn đã thấy rằng hình vuông có diện tích lớn nhất trong mọi hình chữ nhật có cùng chu vi. Hình tròn còn làm tốt hơn nữa: trong mọi hình có cùng độ dài đường bao quanh, nó có diện tích lớn nhất. Phép chứng minh cần nhiều toán học hơn những gì cuốn sách này có. Bạn có thể thử điều đó bằng một vòng dây trên giấy kẻ ô vuông: hình càng tròn thì càng phủ nhiều ô vuông.

::: check chk:disc-bigger
1. Một hình tròn có diện tích $20\ \text{cm}^2$. Một hình tròn có bán kính gấp 3 lần bán kính của nó có diện tích bao nhiêu?
2. Một tấm thảm tròn có bán kính 1 m. Một tấm thảm thứ hai có bán kính 2 m. Tấm thảm thứ hai cần lượng vải gấp bao nhiêu lần?
3. Một hình tròn có chu vi hình tròn 31.4 cm. Tìm bán kính và diện tích của nó. Một hình vuông có cùng chu vi. Tìm diện tích của hình vuông.
:::
