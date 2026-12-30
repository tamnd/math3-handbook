---
title: "Thứ tự trên trục số"
source: content/S10-integers-and-rational-numbers/01-below-zero/03-order-on-the-line.md
source_hash: "26ae95e0"
translator: agent
reviewed_by: ""
---

Sáng Chủ Nhật nhiệt độ là $-2$ °C, và hai ngày sau, vào sáng thứ Ba, nhiệt độ là $-7$ °C. Buổi sáng nào lạnh hơn? Bạn biết câu trả lời nhờ nhiệt kế: $-7$ °C ở xa dưới không độ hơn, nên sáng thứ Ba lạnh hơn. Leo không chắc chắn. Bạn ấy nói: “7 lớn hơn 2, nên $-7$ lớn hơn $-2$.” Ai đúng, và “lớn hơn” có nghĩa là gì với các [[negative-number|số âm]]?

## Bên trái thì nhỏ hơn

Với các số bằng 0 hoặc lớn hơn 0, bạn đã biết rằng một số nhỏ hơn một số khác khi nó nằm bên trái số kia trên trục số. Ta giữ quy tắc này cho mọi số. Trong hai số trên trục số, số bên trái nhỏ hơn số bên phải, và số bên phải lớn hơn. Ta viết $a < b$ cho “$a$ nhỏ hơn $b$” và $b > a$ cho “$b$ lớn hơn $a$”. Hai phát biểu này nói cùng một điều.

Trên nhiệt kế, bên trái trở thành phía dưới. Nhiệt độ thấp hơn là số nhỏ hơn, và nhiệt độ cao hơn là số lớn hơn. @fig:bz-order cho thấy $-7$ và $-2$. Điểm $-7$ nằm bên trái $-2$, nên $-7 < -2$. Leo sai: $-7$ là số nhỏ hơn, và sáng thứ Ba là buổi sáng lạnh hơn.

::: figure fig:bz-order {fig=s10-bz-order width=1}
Các số $-7$ và $-2$ trên trục số. Điểm $-7$ nằm bên trái, nên $-7 < -2$. Các số nhỏ dần khi bạn đi sang trái, và lớn dần khi bạn đi sang phải.
:::

Quy tắc của trục số cho ta ba điều mà bạn dùng thường xuyên.

::: proposition prop:bz-order-rules (Ba quy tắc về thứ tự)
1. Mỗi số âm nhỏ hơn 0, và 0 nhỏ hơn mỗi số dương.
2. Mỗi số âm nhỏ hơn mỗi số dương.
3. Trong hai số âm, số nào xa 0 hơn thì nhỏ hơn.
:::

::: proof
Các số âm nằm bên trái 0 và các số dương nằm bên phải 0. Vì vậy một số âm nằm bên trái 0, và 0 nằm bên trái một số dương. Điều này cho ta quy tắc 1. Một số âm nằm bên trái 0, và 0 nằm bên trái một số dương, nên số âm nằm bên trái số dương. Điều này cho ta quy tắc 2. Với quy tắc 3, lấy hai số âm. Cả hai đều nằm bên trái 0. Số nào xa 0 hơn thì nằm xa hơn về bên trái, nên nó nhỏ hơn.
:::

Quy tắc 3 là chỗ Leo đã sai. Các chữ số của $-7$ cho bạn biết khoảng cách của nó tới 0, là 7 đơn vị. Ở phía âm, khoảng cách tới 0 càng lớn thì số càng nhỏ. Vì vậy thứ tự của các số âm ngược với thứ tự của các chữ số của chúng: $3 < 7$, nhưng $-7 < -3$.

Các quy tắc này cũng dùng được cho phân số và số thập phân. @fig:bz-halves cho thấy năm số trên cùng một trục số. Đọc từ trái sang phải, ta được
$$-5 < -1.5 < -\frac{1}{2} < 0 < 2.$$

::: figure fig:bz-halves {fig=s10-bz-halves width=1}
Các số $-5$, $-1.5$, $-\tfrac{1}{2}$, $0$ và $2$ trên cùng một trục số, từ trái sang phải. Vì vậy $-5 < -1.5 < -\tfrac{1}{2} < 0 < 2$.
:::

::: example ex:bz-compare (So sánh hai số)
1. $-3 < 1$, theo quy tắc 2: một số âm nhỏ hơn một số dương.
2. $0 > -12$, theo quy tắc 1.
3. $-9 < -4$, theo quy tắc 3: $-9$ cách 0 là 9 đơn vị, còn $-4$ chỉ cách 0 là 4 đơn vị.
4. $-0.8 > -1.2$, theo quy tắc 3: $-0.8$ cách 0 chưa tới một đơn vị, còn $-1.2$ cách 0 hơn một đơn vị.
:::

::: example ex:bz-compare-non (Một phản ví dụ)
Có phải $-6 > -6.5$ là sai vì 6 nhỏ hơn 6.5 không? Không, phát biểu này đúng. Số $-6.5$ xa 0 hơn, nên nó nằm xa hơn về bên trái, và $-6.5 < -6$. So sánh các chữ số cho câu trả lời sai với các số âm.
:::

## Sắp xếp các số theo thứ tự

@fig:bz-week cho thấy nhiệt độ lúc 7 giờ sáng của mỗi ngày trong một tuần. Các cột ở trên đường kẻ là nhiệt độ trên không độ, và các cột ở dưới đường kẻ là nhiệt độ dưới không độ. Ngày nào lạnh nhất, và ngày nào ấm nhất?

::: figure fig:bz-week {fig=s10-bz-week width=0.9}
Nhiệt độ lúc 7 giờ sáng của mỗi ngày trong một tuần, tính bằng độ Xen-xi-út: $-3$, $-7$, $2$, $0$, $-1$, $4$ và $-5$, từ thứ Hai đến Chủ Nhật. Các cột của những ngày dưới không độ đi xuống từ đường kẻ của 0.
:::

::: example ex:bz-order-list (Sắp xếp nhiệt độ của một tuần)
Bạn hãy sắp xếp $-3$, $-7$, $2$, $0$, $-1$, $4$, $-5$ theo thứ tự từ nhỏ nhất đến lớn nhất.

Bước 1. Chia danh sách thành ba nhóm. Các số âm là $-3$, $-7$, $-1$, $-5$. Số 0 tự nó là một nhóm. Các số dương là $2$ và $4$.

Bước 2. Sắp xếp các số âm. Số xa 0 nhất đứng đầu: $-7 < -5 < -3 < -1$.

Bước 3. Sắp xếp các số dương như trước đây: $2 < 4$.

Bước 4. Viết các nhóm theo thứ tự số âm, 0, số dương:
$$-7 < -5 < -3 < -1 < 0 < 2 < 4.$$
Buổi sáng lạnh nhất là thứ Ba, với $-7$ °C. Buổi sáng ấm nhất là thứ Bảy, với $4$ °C.
:::

Thứ tự cũng cho bạn biết những số nguyên nào nằm giữa hai số. @fig:bz-between cho thấy các số nguyên nằm giữa $-3$ và $4$. Đó là $-2, -1, 0, 1, 2, 3$, nên có 6 số. Bản thân hai số $-3$ và $4$ không nằm giữa $-3$ và $4$. Để đếm chúng mà không cần hình vẽ, bạn đếm các số nguyên âm nằm giữa, rồi số 0, rồi các số nguyên dương nằm giữa: $2 + 1 + 3 = 6$.

::: figure fig:bz-between {fig=s10-bz-between width=1}
Các số nguyên nằm giữa $-3$ và $4$: sáu chấm $-2$, $-1$, $0$, $1$, $2$ và $3$. Các vòng tròn tại $-3$ và $4$ là hai đầu mút, không nằm giữa.
:::

::: pitfall pit:bz-digits (Đừng so sánh các chữ số)
“$-7 > -2$ vì $7 > 2$” là lỗi hay gặp nhất với số âm. Lỗi này so sánh khoảng cách tới 0, chứ không so sánh các số. Thay vào đó, bạn hãy hỏi: số nào nằm xa hơn về bên trái trên trục số? Nhiệt độ nào lạnh hơn? Nhiệt độ lạnh hơn là số nhỏ hơn.
:::

::: check chk:bz-order-on-the-line
1. Viết $<$ hoặc $>$ vào giữa hai số: $-8$ và $3$; $-8$ và $-3$; $0$ và $-0.5$; $-\tfrac{1}{4}$ và $-\tfrac{3}{4}$.
2. Sắp xếp theo thứ tự từ nhỏ nhất đến lớn nhất: $5$, $-6$, $-1.5$, $0$, $-10$, $2.5$.
3. Viết tất cả các số nguyên nằm giữa $-5$ và $2$. Có bao nhiêu số?
4. Điểm thấp nhất của một nước ở độ cao $-28$ m, và điểm thấp nhất của một nước khác ở độ cao $-105$ m. Điểm nào thấp hơn?
:::
