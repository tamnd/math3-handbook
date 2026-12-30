---
title: Phép chia nhiều chữ số trên giấy
source: content/S4-big-numbers/06-long-division/02-ldiv-written.md
source_hash: "f6a879bd"
translator: agent
reviewed_by: ""
---

Các khối cho thấy vì sao cách chia đều này đúng, nhưng chúng tốn chỗ và tốn thời gian. Bây giờ ta viết cũng những bước đó lên giấy. Mỗi dòng trên giấy là một bước với các khối.

## Tên của các số

Trong $936 \div 6 = 156$, số mà ta đem chia, 936, là **số bị chia**. Số mà ta chia cho, 6, là **số chia**. Kết quả, 156, là **thương**. Khi cuối cùng còn lại một phần, phần đó là số dư, như ở S3.

Ta viết cách làm như trong @fig:s4-ldiv-layout. Số chia đứng bên trái một dấu móc. Số bị chia đứng dưới một gạch ngang, và thương được viết ở trên gạch ngang, mỗi chữ số đặt trên một hàng. Cách chia trên giấy này được gọi là **phép chia nhiều chữ số**.

::: figure fig:s4-ldiv-layout {fig=s4-ldiv-layout width=0.75}
Phép chia nhiều chữ số 936 cho 6. Số chia 6 ở bên trái, số bị chia 936 ở dưới gạch ngang, và thương 156 ở trên. Các dòng dưới 936 là các bước của cách chia đều.
:::

## Bốn bước, lặp đi lặp lại

Đây là $936 \div 6$ trên giấy. Hãy so sánh mỗi bước với các khối trong @fig:s4-ldiv-share.

1. *Chia.* 9 trăm chia đều cho 6 thì mỗi phần được 1 trăm. Viết 1 ở trên chữ số 9.
2. *Nhân.* $1 \times 6 = 6$. Viết 6 dưới chữ số 9. Đó là các trăm mà ta đã chia đi.
3. *Trừ.* $9 - 6 = 3$. Đó là 3 trăm còn lại.
4. *Hạ.* Viết chữ số tiếp theo, 3, bên cạnh số 3. Bây giờ ta có 33 chục, như với các khối.

Rồi bốn bước lại lặp lại. Chia: 33 chục chia đều cho 6 thì mỗi phần được 5 chục, nên viết 5 ở trên chữ số 3 của 936. Nhân: $5 \times 6 = 30$. Trừ: $33 - 30 = 3$. Hạ 6: ta có 36 đơn vị. Chia thêm một lần nữa: $36 \div 6 = 6$, nên viết 6 ở trên chữ số 6. Nhân: $6 \times 6 = 36$. Trừ: $36 - 36 = 0$. Không còn chữ số nào để hạ, nên ta dừng lại. Thương là 156, và số dư là 0.

@fig:s4-ldiv-cycle cho thấy bốn bước thành một vòng.

::: figure fig:s4-ldiv-cycle {fig=s4-ldiv-cycle width=1}
Bốn bước của một phép chia nhiều chữ số: chia, nhân, trừ, và hạ chữ số tiếp theo. Rồi lại chia. Khi không còn chữ số nào, hãy dừng lại.
:::

::: proposition prop:ldiv-steps (Bốn bước)
Chia, nhân, trừ và hạ chữ số tiếp theo, rồi làm lại bốn bước này cho đến khi không còn chữ số nào. Các chữ số ở trên tạo thành thương. Số còn lại cuối cùng là số dư, và nó nhỏ hơn số chia.
:::

::: proof (Vì sao lại như vậy)
Mỗi vòng bốn bước là một dòng của @fig:s4-ldiv-share. Chia là chia đều một hàng. Nhân là đếm các khối mà ta đã chia đi. Trừ là tìm các khối còn lại. Hạ chữ số tiếp theo là đổi phần còn lại thành mười lần số đó ở hàng tiếp theo, rồi thêm các khối của hàng đó. Vậy trên giấy ta làm đúng những gì các khối làm, và kết quả là như nhau.
:::

## Thêm hai phép chia

::: example ex:ldiv-168-paper (Không có chữ số nào trên hàng đầu tiên)
Tính $168 \div 7$ trên giấy. Hãy nhìn @fig:s4-ldiv-steps (a). 1 trăm thì quá ít cho 7, nên ta không viết chữ số nào trên chữ số 1. Thay vào đó ta bắt đầu với 16 chục. Chia: $16 \div 7 = 2 \text{ r } 2$, vì $7 \times 2 = 14$ và $7 \times 3 = 21$ thì quá lớn. Viết 2 ở trên chữ số 6. Nhân: 14. Trừ: $16 - 14 = 2$. Hạ 8: 28. Chia: $28 \div 7 = 4$. Nhân: 28. Trừ: 0. Vậy $168 \div 7 = 24$.
:::

::: figure fig:s4-ldiv-steps {fig=s4-ldiv-steps width=0.85}
Hai phép chia nhiều chữ số. (a) $168 \div 7 = 24$: không có chữ số nào đặt trên chữ số 1. (b) $757 \div 4 = 189 \text{ r } 1$: số 1 ở dưới cùng là số dư.
:::

::: example ex:ldiv-757-paper (Cuối cùng có số dư)
Tính $757 \div 4$ trên giấy, như trong @fig:s4-ldiv-steps (b). Chia: $7 \div 4 = 1 \text{ r } 3$; nhân: 4; trừ: 3; hạ 5: 35. Chia: $35 \div 4 = 8 \text{ r } 3$; nhân: 32; trừ: 3; hạ 7: 37. Chia: $37 \div 4 = 9 \text{ r } 1$; nhân: 36; trừ: 1. Không còn chữ số nào, nên 1 là số dư: $757 \div 4 = 189 \text{ r } 1$.
:::

::: pitfall pit:ldiv-rest-too-big (Số còn lại phải nhỏ hơn số chia)
Lan tính $757 \div 4$. Với 35 chục, bạn ấy viết 7, vì $4 \times 7 = 28$. Rồi $35 - 28 = 7$. Nhưng 7 chục thì đủ để cho mỗi khay trong 4 khay thêm một chục nữa. Khi số sau phép trừ bằng số chia hoặc lớn hơn số chia, chữ số ở trên là quá nhỏ. Ở đây chữ số đó phải là 8.
:::

::: check chk:ldiv-written
1. Tính $846 \div 6$ bằng phép chia nhiều chữ số. Hãy gọi tên số bị chia, số chia và thương.
2. Tính $952 \div 7$.
3. Tính $695 \div 4$. Số dư là bao nhiêu?
:::
