---
title: Chia hàng trăm, hàng chục và hàng đơn vị
source: content/S4-big-numbers/06-long-division/01-ldiv-share.md
source_hash: "05df1910"
translator: agent
reviewed_by: ""
---

Ở S3 bạn đã chia đều một vài vật để đếm cho một vài bạn, mỗi lần một vật. Bạn cũng đã học các phép chia trong bảng, như $36 \div 6 = 6$. Nhưng chia 936 vật để đếm lần lượt từng cái một thì sẽ mất rất nhiều thời gian. Các khối cơ số mười nhanh hơn: ta chia mỗi lần một trăm, rồi mỗi lần một chục, rồi mỗi lần một đơn vị.

## Chia từ hàng lớn nhất

Kim chia đều 936 vào 6 khay. Bạn ấy bắt đầu từ hàng lớn nhất, hàng trăm. @fig:s4-ldiv-share cho thấy ba bước.

- *Hàng trăm.* Có 9 trăm. Mỗi khay trong 6 khay nhận được 1 trăm, và còn lại 3 trăm. Viết bằng số: $9 \div 6 = 1 \text{ r } 3$.
- *Đổi rồi chia hàng chục.* 3 trăm còn lại là 30 chục. Cùng với 3 chục của 936 ta có 33 chục. Mỗi khay nhận được 5 chục, và còn lại 3 chục: $33 \div 6 = 5 \text{ r } 3$.
- *Đổi rồi chia hàng đơn vị.* 3 chục còn lại là 30 đơn vị. Cùng với 6 đơn vị của 936 ta có 36 đơn vị. Mỗi khay nhận được 6 đơn vị, và không còn lại gì: $36 \div 6 = 6$.

Mỗi khay có 1 trăm, 5 chục và 6 đơn vị. Vậy $936 \div 6 = 156$.

::: figure fig:s4-ldiv-share {fig=s4-ldiv-share width=1}
Chia đều 936 vào 6 khay, mỗi lần một hàng. 3 trăm còn lại trở thành 30 chục, và 3 chục còn lại trở thành 30 đơn vị.
:::

Mỗi bước dùng một phép tính trong bảng: $6 \times 1 = 6$, $6 \times 5 = 30$ và $6 \times 6 = 36$. Bạn không cần một bảng nhân 6 kéo dài đến 936.

::: proposition prop:ldiv-share (Chia từ hàng lớn nhất)
Để chia một số lớn cho một số có một chữ số, hãy chia hàng lớn nhất trước. Đổi phần còn lại ở một hàng thành số gấp mười lần ở hàng tiếp theo, rồi chia chúng cùng với chữ số của hàng đó. Phần mỗi khay nhận được là kết quả của phép chia, và phần còn lại sau hàng đơn vị là số dư.
:::

::: proof (Vì sao lại như vậy)
Mỗi lần đổi đều giữ nguyên số lượng: 1 trăm là 10 chục, và 1 chục là 10 đơn vị. Vì vậy ta không làm mất khối nào và không thêm khối nào, như bạn thấy trong @fig:s4-ldiv-share. Ở mỗi bước, khay nào cũng nhận được cùng một số khối. Cuối cùng tất cả các khay có cùng một số lượng, và phần còn lại quá nhỏ để chia thêm cho mỗi khay một khối nữa.
:::

::: example ex:ldiv-168 (Quá ít trăm)
Chia đều 168 vào 7 khay. Có 1 trăm, và 1 trăm thì quá ít cho 7 khay. Vậy hãy đổi nó thành 10 chục. Cùng với 6 chục ta có 16 chục, như trong @fig:s4-ldiv-168 (a). Mỗi khay nhận được 2 chục, vì $7 \times 2 = 14$, và còn lại 2 chục. Đó là 20 đơn vị, và cùng với 8 đơn vị ta có 28 đơn vị. Mỗi khay nhận được 4 đơn vị, vì $7 \times 4 = 28$. Vậy $168 \div 7 = 24$.
:::

::: figure fig:s4-ldiv-168 {fig=s4-ldiv-168 width=1}
$168 \div 7$ bằng các khối. (a) Kim đổi 1 trăm thành 10 chục, nên có 16 chục. (b) Mỗi khay trong 7 khay nhận được 2 chục và 4 đơn vị.
:::

::: example ex:ldiv-757 (Cuối cùng vẫn còn lại một ít)
Chia đều 757 vào 4 khay. 7 trăm cho mỗi khay 1 trăm, và còn lại 3 trăm. Đó là 30 chục, và cùng với 5 chục ta có 35 chục. Mỗi khay nhận được 8 chục, vì $4 \times 8 = 32$, và còn lại 3 chục. Đó là 30 đơn vị, và cùng với 7 đơn vị ta có 37 đơn vị. Mỗi khay nhận được 9 đơn vị, vì $4 \times 9 = 36$, và còn lại 1 đơn vị. Vậy $757 \div 4 = 189 \text{ r } 1$.
:::

::: pitfall pit:ldiv-keep-the-rest (Hãy đổi phần còn lại)
Ben chia đều 936 cho 6. Bạn ấy cho mỗi khay 1 trăm. Rồi bạn ấy để 3 trăm còn lại sang một bên, và chỉ chia 3 chục của 936. Nhưng 3 chục thì quá ít cho 6 khay, và đáp số của bạn ấy nhỏ hơn rất nhiều so với đáp số đúng. Không có gì làm 3 trăm đó biến mất: hãy đổi chúng thành chục, rồi chia chúng cùng với các chục khác.
:::

::: check chk:ldiv-share
1. Chia đều 484 cho 4 bằng các khối. Mỗi khay nhận được bao nhiêu?
2. Chia đều 375 cho 3. Hãy nói bạn đổi gì ở mỗi bước.
3. Kim chia đều 512 cho 4. Sau hàng trăm, còn lại 1 trăm. Bạn ấy làm gì với nó? Hãy tìm phần của mỗi khay.
:::
