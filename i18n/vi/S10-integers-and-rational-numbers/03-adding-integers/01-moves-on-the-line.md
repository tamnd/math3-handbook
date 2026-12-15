---
title: "Di chuyển trên trục số"
source: content/S10-integers-and-rational-numbers/03-adding-integers/01-moves-on-the-line.md
source_hash: "93c294a1"
translator: agent
reviewed_by: ""
---

Một thang máy ở tầng 2. Nó đi xuống 5 tầng. Bây giờ nó ở đâu? Một thợ lặn ở độ cao $-1$ m và bơi sâu xuống thêm 4 m. Bây giờ cô ấy ở đâu? Trong những cuốn sách trước, một tổng như $2 + 3$ có nghĩa là “bắt đầu tại 2 và đi 3 đơn vị sang phải”. Bây giờ các lần di chuyển cũng có thể đi sang trái. Một tổng có nghĩa là gì khi một trong các số của nó là số âm?

## Bắt đầu, di chuyển, kết thúc

Ở Chương 1 bạn đã gặp mức thay đổi có dấu: thay đổi đi lên là số dương, và thay đổi đi xuống là số âm. Một tổng ghép một điểm bắt đầu với một mức thay đổi. Ta đọc $a + b$ là “bắt đầu tại $a$ và di chuyển một đoạn $b$”. Trên một trục số nằm ngang, phía trên trở thành bên phải và phía dưới trở thành bên trái.

1. Nếu $b$ là số dương, di chuyển $b$ đơn vị sang phải.
2. Nếu $b$ là số âm, di chuyển $\lvert b \rvert$ đơn vị sang trái.
3. Nếu $b$ là 0, không di chuyển.

Tổng $a + b$ là số tại chỗ lần di chuyển kết thúc. Với hai số bằng 0 hoặc lớn hơn 0, đây chính là phép cộng mà bạn đã biết. @fig:iad-moves cho thấy bốn tổng.

::: figure fig:iad-moves {fig=s10-iad-moves width=1}
Bốn tổng như bốn lần di chuyển. Chấm tô đầy là điểm bắt đầu và vòng tròn là điểm kết thúc. Lần di chuyển sang phải vẽ nét liền, và lần di chuyển sang trái vẽ nét đứt. (a) $2 + 3 = 5$. (b) $2 + (-5) = -3$. (c) $-3 + 5 = 2$. (d) $-1 + (-4) = -5$.
:::

Ta đặt một số âm trong dấu ngoặc khi nó đứng sau dấu của một phép tính, như trong $2 + (-5)$. Dấu ngoặc giữ cho hai dấu tách rời nhau. Một số âm ở đầu tổng không cần dấu ngoặc, như trong $-3 + 5$.

::: example ex:iad-moves (Tổng như những lần di chuyển)
1. Thang máy: $2 + (-5)$. Bắt đầu tại 2 và di chuyển 5 đơn vị sang trái. Bạn đi qua 0 sau 2 đơn vị, và đi tiếp 3 đơn vị nữa. Vậy $2 + (-5) = -3$. Thang máy ở tầng $-3$.
2. Thợ lặn: $-1 + (-4)$. Bắt đầu tại $-1$ và di chuyển 4 đơn vị sang trái. Vậy $-1 + (-4) = -5$. Cô ấy ở độ cao $-5$ m.
3. Buổi sáng của @fig:iad-opening: $-7 + 4$. Bắt đầu tại $-7$ và di chuyển 4 đơn vị sang phải. Vậy $-7 + 4 = -3$.
4. $-2.5 + 1.5$. Bắt đầu tại $-2.5$ và di chuyển 1.5 đơn vị sang phải. Vậy $-2.5 + 1.5 = -1$.
:::

::: example ex:iad-moves-non (Một phản ví dụ)
Leo nói: “$2 + (-5)$ bằng 7, vì mình thấy một số 2, một số 5 và một dấu cộng.” Nhưng số 5 là một lần di chuyển sang trái, chứ không phải sang phải. Di chuyển 5 đơn vị sang trái từ 2 thì dừng ở $-3$, chứ không phải ở 7. Dấu của số thứ hai quyết định hướng của lần di chuyển.
:::

## Lớn hơn hay nhỏ hơn

Hình ảnh một lần di chuyển cho ta một quy tắc cho biết ngay một tổng lớn hơn hay nhỏ hơn điểm bắt đầu của nó.

::: proposition prop:iad-direction (Cộng một số dương hoặc một số âm)
Với mỗi số $a$:

1. nếu $b$ là số dương, thì $a + b > a$;
2. nếu $b$ là số âm, thì $a + b < a$;
3. $a + 0 = a$.
:::

::: proof
Tổng $a + b$ là điểm kết thúc của lần di chuyển $b$ từ $a$. Nếu $b$ là số dương, lần di chuyển đi sang phải, và điểm bên phải là số lớn hơn, nên $a + b > a$. Nếu $b$ là số âm, lần di chuyển đi sang trái, và điểm bên trái là số nhỏ hơn, nên $a + b < a$. Nếu $b = 0$, không có lần di chuyển nào, nên điểm kết thúc là chính $a$.
:::

Như vậy cộng một số âm làm cho một số nhỏ đi. Trong những cuốn sách trước, phép cộng luôn làm cho một số lớn hơn hoặc giữ nguyên nó. Điều đó đúng chỉ vì mọi số mà bạn cộng thêm đều bằng 0 hoặc lớn hơn 0.

::: example ex:iad-move-method (Cộng bằng một lần di chuyển)
Tìm $4 + (-9)$.

Bước 1. Đặt một chấm tại số thứ nhất, 4.

Bước 2. Đọc số thứ hai. Nó là số âm, nên lần di chuyển đi sang trái. Độ lớn của nó là $\lvert -9 \rvert = 9$ đơn vị.

Bước 3. Di chuyển theo hai phần nếu bạn đi qua 0. Từ 4 tới 0 là 4 đơn vị. Còn lại $9 - 4 = 5$ đơn vị phải đi, nên đi tiếp 5 đơn vị qua khỏi 0.

Bước 4. Đọc điểm kết thúc. Lần di chuyển dừng ở $-5$. Vậy $4 + (-9) = -5$.
:::

::: pitfall pit:iad-first-sign (Hướng đi đến từ số thứ hai)
Số thứ nhất của một tổng cho bạn biết bắt đầu ở đâu, và số thứ hai cho bạn biết đi tới đâu. Leo thấy $-3 + 5$ và di chuyển sang trái, “vì có dấu trừ”. Nhưng dấu đó thuộc về điểm bắt đầu, $-3$. Lần di chuyển là $+5$, sang phải, nên $-3 + 5 = 2$.
:::

::: check chk:iad-moves-on-the-line
1. Vẽ các lần di chuyển trên một trục số để tìm $3 + (-7)$, $-4 + 6$ và $-2 + (-3)$.
2. Không cần tính, hãy cho biết mỗi tổng lớn hơn hay nhỏ hơn số thứ nhất của nó: $8 + (-1)$, $-5 + 2$, $-5 + (-2)$.
3. Một thợ lặn ở độ cao $-6$ m. Cô ấy bơi lên 4 m. Viết một tổng cho độ cao mới của cô ấy, và tìm tổng đó.
4. Tìm $-1.5 + 3$ và $0.5 + (-2)$.
:::
