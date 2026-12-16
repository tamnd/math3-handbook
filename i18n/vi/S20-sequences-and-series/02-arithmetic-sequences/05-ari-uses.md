---
title: "Cấp số cộng quanh ta"
source: content/S20-sequences-and-series/02-arithmetic-sequences/05-ari-uses.md
source_hash: "83f121e6"
translator: agent
reviewed_by: ""
---

Một cấp số cộng xuất hiện mỗi khi một đại lượng thay đổi cùng một lượng ở mỗi bước. Trong mục này, ta mô hình hóa bốn tình huống như vậy. Mỗi lần, ta tìm $a_1$ và $d$, rồi dùng các kết quả của những mục trước.

## Chồng cốc

Các cốc giấy lồng vào nhau. Một chiếc cốc cao 12 cm. Mỗi chiếc cốc thêm vào chồng chỉ làm nó cao thêm 1,5 cm, là phần của chiếc cốc mới nhô lên khỏi chiếc cốc bên dưới (@fig:ari-cups).

::: figure fig:ari-cups {fig=s20-ari-cups width=0.7}
Các chồng gồm 1, 2, 3 và 6 cốc giấy. Một cốc cao 12 cm, và mỗi cốc thêm vào làm cao thêm 1,5 cm. Các chiều cao là 12; 13,5; 15 và 19,5 cm.
:::

::: example ex:ari-cups (Cốc dưới một cái kệ)
Một chồng $n$ cốc cao bao nhiêu? Bao nhiêu cốc vừa dưới một cái kệ cao 45 cm so với mặt bàn?

Các chiều cao lập thành một cấp số cộng với $h_1 = 12$ và $d = 1.5$, nên $h_n = 12 + 1.5(n - 1)$ cm. Chồng cốc vừa khi $12 + 1.5(n - 1) \le 45$, nên $n - 1 \le 22$ và $n \le 23$. Một chồng 23 cốc cao $12 + 33 = 45$ cm và vừa, nhưng 24 cốc thì không.
:::

Cùng mô hình này dùng được cho những chiếc ghế xếp chồng, một chồng đĩa, và các hàng ghế của một nhà hát. Trong mỗi trường hợp, một vật có kích thước cố định, và mỗi vật mới thêm vào một phần cố định.

## Lãi đơn

Ở S9, bạn đã tính [[simple-interest|lãi đơn]]. Một khoản tiền gốc $P$ với lãi suất $r$ % một năm sinh ra cùng một khoản lãi $P \cdot \frac{r}{100}$ mỗi năm. Sau $t$ năm, số tiền là
$$ A_t = P + P \cdot \frac{r}{100} \cdot t. $$
Theo @thm:ari-linear, các số tiền $A_1, A_2, A_3, \dots$ lập thành một cấp số cộng với công sai $d = P \cdot \frac{r}{100}$, tiền lãi của một năm. Với 2000 ở mức 4 %, các số tiền là $2080, 2160, 2240, \dots$, với $d = 80$.

Với lãi kép, các số tiền ở S18 là $2000 \cdot 1.04^t$. Mỗi năm nhân số tiền với $1.04$ thay vì cộng thêm 80. @fig:ari-interest cho thấy hai loại lãi này. Các số tiền theo lãi đơn nằm trên một đường thẳng, còn các số tiền theo lãi kép cong lên trên. Chương 4 nghiên cứu các dãy số có cùng một thừa số ở mỗi bước.

::: figure fig:ari-interest {fig=s20-ari-interest width=0.72}
Khoản 2000 với lãi 4 % một năm trong 15 năm. Với lãi đơn, các số tiền tăng 80 mỗi năm và nằm trên một đường thẳng; sau 15 năm chúng đạt 3200. Với lãi kép, chúng cong lên trên và đạt khoảng 3601,89.
:::

## Các ngày trong tuần

Một tuần có 7 ngày. Vậy trong một tháng bất kỳ, các ngày cùng thứ trong tuần lập thành một cấp số cộng với $d = 7$.

::: example ex:ari-calendar (Ngày 30 là thứ mấy?)
Trong một tháng có 31 ngày, ngày 4 là thứ Sáu. Những ngày nào trong tháng là thứ Sáu? Ngày 30 là thứ mấy?

Các ngày thứ Sáu là $4, 11, 18, 25$, một cột của @fig:ari-calendar và một cấp số cộng với $a_1 = 4$ và $d = 7$. Số hạng tiếp theo, 32, không thuộc tháng này. Ngày 30 cách ngày 4 là $30 - 4 = 26$ ngày, và $26 = 3 \cdot 7 + 5$. Sau 3 tuần trọn vẹn lại là thứ Sáu, và thêm 5 ngày nữa là thứ Tư.
:::

::: figure fig:ari-calendar {fig=s20-ari-calendar width=0.55}
Một tháng bắt đầu vào thứ Ba. Các ngày thứ Sáu 4, 11, 18 và 25 là một cột của tờ lịch, một cấp số cộng với $d = 7$. Ngày 30 là thứ Tư.
:::

## Các số có cùng số dư

Tờ lịch dùng số dư khi chia cho 7. Tổng quát, các số tự nhiên chia cho $m$ dư $r$ là $r, r + m, r + 2m, \dots$: một cấp số cộng với $d = m$. Với @prop:ari-count, ta đếm được chúng.

::: example ex:ari-remainders (Số dư 3)
Trong các số $1, 2, \dots, 1000$, có bao nhiêu số chia cho 7 dư 3?

Đó là $3, 10, 17, \dots$. Số lớn nhất không vượt quá 1000 là $997 = 7 \cdot 142 + 3$. Vậy danh sách là $3, 10, \dots, 997$, với $\frac{997 - 3}{7} + 1 = 142 + 1 = 143$ số hạng.
:::

Một số cấp số cộng gồm các số tự nhiên bắt đầu bằng nhiều số nguyên tố. Dãy $5, 11, 17, 23, 29$ có 5 số nguyên tố liên tiếp với $d = 6$, và $7, 37, 67, 97, 127, 157$ có 6 số nguyên tố với $d = 30$. Nhưng một chuỗi như vậy luôn dừng lại: @exr:ari-primes yêu cầu bạn chứng minh rằng một cấp số cộng gồm các số tự nhiên với $d \ge 1$ không thể chỉ gồm các số nguyên tố. Phần ghi chú kể những gì đã biết về số nguyên tố trong các dãy số này.

::: check chk:ari-uses
1. Những chiếc ghế nhựa cao 80 cm, và mỗi chiếc ghế thêm vào chồng làm cao thêm 6 cm. Một chồng 10 ghế cao bao nhiêu?
2. Cho vay 5000 với lãi đơn 3 % một năm. Viết các số tiền sau 1, 2 và 3 năm, và công sai.
3. Trong một tháng, ngày 2 là thứ Hai. Ngày 23 có phải là thứ Hai không? Ngày 29 là thứ mấy?
4. Từ 1 đến 500 có bao nhiêu số chia cho 6 dư 1?
:::
