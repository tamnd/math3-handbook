---
title: "Giá trị tuyệt đối"
source: content/S10-integers-and-rational-numbers/02-opposites-absolute-value/02-absolute-value.md
source_hash: "59be0c60"
translator: agent
reviewed_by: ""
---

Một con chim bay ở trên mặt biển 12 m, và một thợ lặn bơi ở dưới mặt nước 12 m. Độ cao của họ là $12$ m và $-12$ m. Nhưng nếu bạn hỏi “mỗi người cách mặt nước bao xa?”, thì câu trả lời là 12 m cho cả hai. Một người lái xe taxi đi 5 km về phía đông hay 5 km về phía tây đều lấy cùng một giá tiền. Nhiều khi ta chỉ cần khoảng cách tới 0, chứ không cần phía. Số nào cho ta khoảng cách này?

## Khoảng cách tới 0

Một khoảng cách không bao giờ là số âm. Nó đếm số đơn vị giữa hai điểm, và nó không quan tâm tới hướng. Khoảng cách của một số tới 0 có tên gọi riêng.

::: definition def:opp-absolute-value (Giá trị tuyệt đối) {lean="none: school language for the absolute value as a distance on the line; Lean has abs"}
**Giá trị tuyệt đối** của một số là khoảng cách của nó tới 0 trên trục số. Ta viết giá trị tuyệt đối của một số $a$ là $\lvert a \rvert$, với một gạch đứng ở mỗi bên.
:::

@fig:opp-distance cho thấy ba giá trị tuyệt đối. Số $-5$ cách 0 là 5 đơn vị, nên $\lvert -5 \rvert = 5$. Số $5$ cũng cách 0 là 5 đơn vị, nên $\lvert 5 \rvert = 5$. Số $-2.5$ cách 0 là 2.5 đơn vị, nên $\lvert -2.5 \rvert = 2.5$.

::: figure fig:opp-distance {fig=s10-opp-distance width=1}
Giá trị tuyệt đối là khoảng cách tới 0. Hai số $-5$ và $5$ đều cách 0 là 5 đơn vị, nên $\lvert -5 \rvert = \lvert 5 \rvert = 5$. Số $-2.5$ cách 0 là 2.5 đơn vị, nên $\lvert -2.5 \rvert = 2.5$.
:::

::: example ex:opp-abs (Giá trị tuyệt đối)
1. $\lvert 7 \rvert = 7$ và $\lvert -7 \rvert = 7$.
2. $\lvert -0.3 \rvert = 0.3$.
3. $\lvert -\tfrac{5}{6} \rvert = \tfrac{5}{6}$.
4. $\lvert 0 \rvert = 0$, vì 0 cách chính nó một khoảng bằng 0.
5. Thợ lặn ở độ cao $-12$ m cách mặt nước $\lvert -12 \rvert = 12$ m.
:::

::: example ex:opp-abs-non (Một phản ví dụ)
Có phải $\lvert -5 \rvert = -5$ không? Không. Một khoảng cách không thể là số âm. Số $-5$ cách 0 là 5 đơn vị, nên $\lvert -5 \rvert = 5$. Hai gạch đứng không chép lại số; chúng hỏi khoảng cách của số đó tới 0.
:::

## Các quy tắc của giá trị tuyệt đối

Hình ảnh trục số cho ta ngay ba quy tắc.

::: proposition prop:opp-abs-rules (Các quy tắc của giá trị tuyệt đối)
1. Với mỗi số $a$, $\lvert a \rvert \ge 0$, và $\lvert a \rvert = 0$ chỉ khi $a = 0$.
2. Một số và số đối của nó có cùng giá trị tuyệt đối: $\lvert -a \rvert = \lvert a \rvert$.
3. Nếu $a$ là số dương hoặc 0, thì $\lvert a \rvert = a$. Nếu $a$ là số âm, thì $\lvert a \rvert = -a$, số đối của $a$.
:::

::: proof
1. Một khoảng cách đếm số đơn vị, nên nó bằng 0 hoặc lớn hơn 0. Điểm duy nhất cách 0 một khoảng bằng 0 là chính 0.
2. Theo định nghĩa của số đối, số đối $-a$ cách 0 cùng một khoảng với $a$. Vì vậy hai giá trị tuyệt đối bằng nhau.
3. Một số $a$ là số dương hoặc 0 thì nằm bên phải 0 và cách 0 là $a$ đơn vị, nên khoảng cách của nó tới 0 là $a$. Một số âm $a$ nằm bên trái 0. Số đối $-a$ của nó là số dương và, theo quy tắc 2, cách 0 cùng một khoảng. Vì vậy $\lvert a \rvert = \lvert -a \rvert = -a$.
:::

Thoạt nhìn quy tắc 3 có vẻ lạ: làm sao $\lvert a \rvert = -a$ lại là số dương được? Bạn hãy nhớ lại lỗi hay gặp ở @sec:opposites. Khi $a$ là số âm, $-a$ là số dương. Ví dụ, nếu $a = -6$, thì $-a = 6$, và $\lvert -6 \rvert = 6$.

::: example ex:opp-abs-method (Làm việc với gạch đứng và gạch ngang)
Tìm $-\lvert -9 \rvert$.

Bước 1. Làm ở bên trong hai gạch đứng trước. Số $-9$ cách 0 là 9 đơn vị, nên $\lvert -9 \rvert = 9$.

Bước 2. Áp dụng gạch ngang ở phía trước hai gạch đứng. Nó có nghĩa là số đối. Số đối của $9$ là $-9$.

Bước 3. Viết đáp số. $-\lvert -9 \rvert = -9$. Hai gạch đứng làm cho số trở thành số dương, rồi gạch ngang lại làm cho nó trở thành số âm.
:::

Cũng như vậy, $\lvert -(-4) \rvert = \lvert 4 \rvert = 4$, và $-\lvert 4 \rvert = -4$. Bạn hãy làm ở bên trong trước, như với dấu ngoặc.

::: pitfall pit:opp-remove-sign (Hai gạch đứng không phải cục tẩy)
“Giá trị tuyệt đối bỏ dấu trừ đi” là một cách nói ngắn gọn quy tắc 3, nhưng nó dẫn tới sai lầm. Nó cho $-\lvert -4 \rvert = 4$, và điều này sai: gạch ngang ở bên ngoài hai gạch đứng không nằm bên trong, nên hai gạch đứng không đụng tới nó. Bạn hãy nghĩ tới khoảng cách: $\lvert -4 \rvert$ là 4, và số đối của nó là $-4$.
:::

::: check chk:opp-absolute-value
1. Tìm $\lvert -11 \rvert$, $\lvert 0.75 \rvert$, $\lvert -\tfrac{1}{8} \rvert$ và $\lvert 0 \rvert$.
2. Tìm $-\lvert -3 \rvert$ và $\lvert -(-3) \rvert$.
3. Một thang máy ở tầng $-4$. Nó cách tầng 0 bao nhiêu tầng?
4. Có số nào có giá trị tuyệt đối bằng $-2$ không? Giải thích.
:::
