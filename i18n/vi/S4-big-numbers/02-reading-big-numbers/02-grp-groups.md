---
title: Các nhóm ba chữ số
source: content/S4-big-numbers/02-reading-big-numbers/02-grp-groups.md
source_hash: "d3c6f0d2"
translator: agent
reviewed_by: ""
---

Một dãy dài các chữ số như 245368107 rất khó đọc. Bây giờ hãy nhìn $245\,368\,107$. Các khoảng trống nhỏ cắt dãy đó thành các nhóm ba chữ số.

## Lớp đơn vị, lớp nghìn, lớp triệu

Ta chia các hàng của một số thành từng nhóm ba, tính từ bên phải. Mỗi nhóm ba hàng là một **lớp**. Mỗi lớp có một hàng trăm, một hàng chục và một hàng đơn vị, và mỗi lớp có một tên.

- Lớp đơn vị gồm hàng đơn vị, hàng chục và hàng trăm.
- Lớp nghìn gồm hàng nghìn, hàng chục nghìn và hàng trăm nghìn.
- Lớp triệu gồm hàng triệu, hàng chục triệu và hàng trăm triệu.

@fig:s4-grp-periods vẽ bảng của $245\,368\,107$ với ba lớp của nó. Trong mỗi lớp, các hàng lại là H, T và O: trăm, chục và đơn vị. Tên của lớp cho bạn biết chúng đếm cái gì.

::: figure fig:s4-grp-periods {fig=s4-grp-periods width=1}
Bảng giá trị theo hàng của $245\,368\,107$. Chín hàng làm thành ba lớp: lớp triệu, lớp nghìn và lớp đơn vị. Trong mỗi lớp, các hàng là trăm (H), chục (T) và đơn vị (O).
:::

Vậy chữ số 8 trong $245\,368\,107$ ở hàng đơn vị của lớp nghìn. Nó đếm 8 nghìn, và nó có giá trị 8000. Chữ số 4 ở hàng chục của lớp triệu. Nó đếm 4 chục triệu, và nó có giá trị $40\,000\,000$.

## Vì sao lại là nhóm ba?

Hãy nhìn lại @fig:s4-grp-places. Ba bước nhảy sang trái là nhân với $10 \times 10 \times 10 = 1000$. Vậy mỗi lớp có giá trị bằng 1000 lần lớp ở bên phải nó.

::: proposition prop:grp-thousand (Mỗi lớp gấp một nghìn lần lớp ở bên phải nó)
Một đơn vị của lớp nghìn là 1000 đơn vị. Một đơn vị của lớp triệu là 1000 nghìn. Cũng như vậy, mỗi lớp đếm những thứ lớn gấp 1000 lần những thứ mà lớp ở bên phải nó đếm.
:::

::: proof (Vì sao lại như vậy)
Mỗi hàng có giá trị bằng 10 lần hàng ở bên phải nó. Một lớp có ba hàng, nên để đi từ hàng đơn vị của một lớp đến hàng đơn vị của lớp tiếp theo, bạn nhảy ba hàng sang trái, như trong @fig:s4-grp-places. Mỗi bước nhảy là nhân với 10, nên ba bước nhảy là nhân với $10 \times 10 \times 10 = 1000$.
:::

Vậy 1000 đơn vị làm thành một nghìn, và 1000 nghìn làm thành một triệu. Và 1000 triệu làm thành một tỉ, $1\,000\,000\,000$, chữ số 1 với chín chữ số 0. Lớp tỉ là lớp tiếp theo ở bên trái. Trong cuốn sách này ta dừng ở lớp triệu.

## Cắt từ bên phải

Để đặt các khoảng trống vào một số dài, hãy bắt đầu từ đầu bên phải. Đếm ba chữ số và đặt một khoảng trống. Đếm thêm ba chữ số và đặt một khoảng trống. Cứ thế cho đến khi còn lại ít hơn ba chữ số. @fig:s4-grp-split vẽ các chỗ cắt của 3040500.

::: figure fig:s4-grp-split {fig=s4-grp-split width=1}
Cắt 3040500 thành các lớp từ bên phải. (a) Đếm ba chữ số từ bên phải: 500 là lớp đơn vị. (b) Đếm thêm ba chữ số: 040 là lớp nghìn. (c) Chữ số còn lại, 3, là lớp triệu.
:::

Lớp ở bên trái có thể có một, hai hoặc ba chữ số. Mọi lớp khác đều có ba chữ số, kể cả khi một số chữ số là 0.

::: example ex:grp-cut (Đặt các khoảng trống)
Viết 7500000, 64012 và 900800 với các khoảng trống giữa các lớp.

*Đáp án.* Lần nào cũng cắt từ bên phải. 7500000 có bảy chữ số: $7\,500\,000$. 64012 có năm chữ số: $64\,012$. 900800 có sáu chữ số: $900\,800$. Lớp ở bên trái lần lượt có một, hai và ba chữ số.
:::

::: pitfall pit:grp-from-left (Đừng cắt từ bên trái)
Ben cắt 3040500 từ bên trái: 304 0500. Bây giờ nhóm cuối có bốn chữ số, và chữ số 3 trông như 3 trăm. Luôn cắt từ bên phải, vì hàng đơn vị ở bên phải. Khi đó mọi lớp, trừ lớp ở bên trái, đều có ba chữ số.
:::

Trong nhiều cuốn sách, một dấu phẩy đánh dấu các lớp: 3,040,500. Trong cuốn sách này ta dùng một khoảng trống nhỏ, như nhiều sách khoa học vẫn làm.

::: check chk:grp-groups
1. Viết 1250000 và 80706 với các khoảng trống giữa các lớp.
2. Trong $9\,876\,543$, chữ số nào ở hàng trăm của lớp nghìn?
3. Bao nhiêu nghìn làm thành một triệu?
:::
