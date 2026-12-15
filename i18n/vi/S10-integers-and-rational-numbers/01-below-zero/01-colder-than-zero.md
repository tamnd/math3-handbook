---
title: "Lạnh hơn không độ"
source: content/S10-integers-and-rational-numbers/01-below-zero/01-colder-than-zero.md
source_hash: "6bd1732d"
translator: agent
reviewed_by: ""
---

Nước đóng băng ở 0 độ theo thang nhiệt độ Xen-xi-út. Vào một mùa đông lạnh, không khí có thể lạnh hơn thế nhiều. Khi đó bản tin thời tiết nói “4 độ dưới không”, và đỉnh cột chất lỏng trong nhiệt kế nằm dưới vạch 0. Làm thế nào ta viết một nhiệt độ như vậy bằng một số ngắn gọn, để có thể so sánh và tính toán với nó?

## Những thang đo có số 0 ở giữa

Một cái thước kẻ bắt đầu từ 0 và chỉ đi theo một hướng. Thang đo của nhiệt kế thì khác. Số 0 của nó nằm ở giữa, và thang đo đi tiếp theo hai hướng: lên trên là ấm hơn, xuống dưới là lạnh hơn. Một vạch ở trên 0 bốn độ và một vạch ở dưới 0 bốn độ đều “cách 0 bốn độ”, nhưng chúng không phải cùng một nhiệt độ. Vì vậy một số trên thang đo này cần hai thông tin: nó cách 0 bao xa, và nó nằm ở phía nào của 0.

Ta viết một nhiệt độ trên không độ như trước đây: 4 độ trên không là $4$ °C. Ta viết một nhiệt độ dưới không độ với một gạch ngang ngắn ở phía trước: 4 độ dưới không là $-4$ °C. Ta đọc $-4$ là “âm bốn”. Gạch ngang đó là dấu âm. Bạn hãy xem lại @fig:bz-opening. Buổi sáng nhiệt kế chỉ $-4$ °C, và buổi trưa nó chỉ $2$ °C.

Nhiều thang đo khác cũng có số 0 ở giữa. @fig:bz-scales cho thấy hai thang đo như vậy. Trong một tòa nhà, tầng ngang mặt đường thường là tầng 0, và các tầng dưới mặt đất là tầng $-1$ và tầng $-2$. Độ cao trên bản đồ được đo từ mực nước biển. Một con chim ở trên mặt biển 12 m thì ở độ cao $12$ m, và một thợ lặn ở dưới mặt nước 12 m thì ở độ cao $-12$ m.

::: figure fig:bz-scales {fig=s10-bz-scales width=0.95}
Hai thang đo có số 0 ở giữa. (a) Các tầng của một tòa nhà: tầng 0 ngang mặt đường, và tầng $-1$ và tầng $-2$ ở dưới mặt đất. (b) Độ cao trên và dưới mặt biển, tính bằng mét. Con thuyền ở độ cao $0$ m, con chim ở $12$ m, thợ lặn ở $-12$ m và con cá ở $-33$ m.
:::

::: definition def:bz-negative-positive (Số dương và số âm) {lean="none: school language for the numbers on the two sides of 0; Lean has the integers and the rational numbers with their order"}
Một **số dương** là một số nằm cùng phía với 1 so với 0, chẳng hạn $4$, $2.5$ hay $\tfrac{3}{4}$. Một **số âm** là một số nằm ở phía bên kia của 0, chẳng hạn $-4$, $-2.5$ hay $-\tfrac{3}{4}$. Ta viết một số âm với dấu âm ở phía trước. Số 0 không phải số dương cũng không phải số âm.
:::

Các số mà bạn đã dùng trong những cuốn sách trước là các số dương và số 0. Đôi khi ta viết một dấu cộng trước một số dương để nhấn mạnh phía của nó, như $+4$. Hai số $+4$ và $4$ là cùng một số.

::: example ex:bz-readings (Số đo viết thành số)
1. Một tủ đông giữ thức ăn ở 18 độ dưới không. Nhiệt độ của nó là $-18$ °C.
2. Biển Chết nằm dưới mực nước biển khoảng 430 m. Độ cao của nó là khoảng $-430$ m.
3. Một bãi đỗ xe có ba tầng dưới mặt đất. Tầng thấp nhất là tầng $-3$.
4. Vào một ngày hè, không khí ở $31$ °C, mà ta cũng có thể viết là $+31$ °C.
:::

Mỗi số đo trên một thang đo có số 0 ở giữa thuộc một trong ba loại. Nó ở trên mức không, ở dưới mức không, hoặc ở đúng mức không. Vì vậy mỗi số là số dương, số âm hoặc số 0, và nó chỉ thuộc đúng một trong ba loại này.

::: example ex:bz-not-negative (Một phản ví dụ)
Số 0 có phải là số âm không? Không. Nhiệt độ $0$ °C không ở dưới không độ, và cũng không ở trên không độ. Nó ở đúng mức không. Vì vậy 0 không phải số âm và không phải số dương. Viết $-0$ không cho ta một số mới: 0 độ dưới không là cùng một nhiệt độ với 0 độ trên không.
:::

## Chọn số 0 và phía dương

Một thang đo có hai phía cần hai lựa chọn. Trước hết ta chọn mức không. Sau đó ta chọn phía nào là phía dương. Với nhiệt độ và độ cao, người ta thường chọn phía trên là phía dương. Với một tài khoản ngân hàng, số tiền bạn có là số dương và số tiền bạn nợ là số âm. Một khoản nợ 30 là $-30$.

::: example ex:bz-write-signed (Viết một số đo thành số có dấu)
Một chiếc tàu ngầm ở dưới mặt biển 75 m. Bạn hãy viết độ cao của nó thành một số.

Bước 1. Tìm mức không. Độ cao trên biển được đo từ mặt biển, nên mặt biển là $0$ m.

Bước 2. Tìm phía dương. Phía trên là phía dương, nên các độ cao ở trên mặt biển là số dương.

Bước 3. Viết số. Chiếc tàu ngầm cách mức không 75 m về phía âm, nên độ cao của nó là $-75$ m.
:::

Ba bước này dùng được cho mọi thang đo. Nếu chọn mức không khác đi, cùng một vị trí sẽ có một số khác. @sec:signed-changes sẽ quay lại điều này.

::: pitfall pit:bz-drop-sign (Đừng bỏ dấu)
Nhiệt độ $-4$ °C và nhiệt độ $4$ °C có cùng chữ số, nhưng chúng cách nhau 8 độ. Vào một ngày lạnh, sự khác nhau giữa chúng là sự khác nhau giữa mặt đường đóng băng và mặt đường không có băng. Dấu là một phần của số. Bạn hãy viết dấu mỗi lần, và đọc dấu mỗi lần.
:::

::: check chk:bz-colder-than-zero
1. Viết mỗi số đo sau thành một số: 9 độ dưới không; trên mực nước biển 250 m; tầng thứ hai dưới mặt đất; một khoản nợ 45.
2. Trong các số sau, số nào là số dương, số nào là số âm, và số nào không phải cả hai: $7$, $-0.5$, $0$, $-12$, $+3$, $\tfrac{2}{5}$?
3. Một con cá bơi ở dưới mặt hồ 40 m. Đo độ cao từ mặt hồ. Độ cao của con cá là bao nhiêu?
4. Leo nói: "$-3$ °C ấm hơn $3$ °C, vì cả hai số đều có số 3." Leo nói đúng không? Bạn hãy giải thích.
:::
