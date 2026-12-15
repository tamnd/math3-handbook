---
title: "Bốn cách nhìn một quan hệ"
source: content/S9-ratio-and-rate/09-proportional/05-four-tools.md
source_hash: "f1760475"
translator: agent
reviewed_by: ""
---

Một quan hệ tỉ lệ thuận có thể được kể bằng lời, đặt vào một bảng, vẽ thành một đồ thị hay viết thành một phương trình. Mỗi cách nhìn cho thấy cùng các cặp. Trong một bài toán, bạn chọn cách nhìn làm cho bước bạn cần trở nên ngắn.

## Một quan hệ, bốn cách nhìn

Một người đi xe đạp đi đều 15 km mỗi giờ. @fig:prp-four cho thấy quan hệ này theo bốn cách nhìn.

::: figure fig:prp-four {fig=s9-prp-four width=1}
Một quan hệ theo bốn cách nhìn. Bằng lời: 15 km cho mỗi giờ. Bằng một bảng: các cặp $(1, 15)$, $(2, 30)$, $(3, 45)$ và $(4, 60)$. Bằng một phương trình: $d = 15 \times t$. Bằng một đồ thị: một đường thẳng đi qua gốc tọa độ và $(1, 15)$.
:::

Hệ số $k = 15$ có mặt trong mọi cách nhìn. Trong lời, nó là tỉ suất cho một đơn vị. Trong bảng, nó là giá trị $y \div x$ của mỗi cột. Trong phương trình, nó là số nhân với $x$. Trên đồ thị, nó là độ cao của đường thẳng ở trên $x = 1$.

| từ | để tìm $k$ | điều bạn thấy |
| --- | --- | --- |
| lời | lượng cho một đơn vị | “15 km cho mỗi giờ” |
| bảng | $y \div x$ ở một cột bất kỳ | $30 \div 2 = 15$ |
| phương trình | số đứng trước $x$ | $d = 15 \times t$ |
| đồ thị | độ cao tại $x = 1$, hay $y \div x$ tại một điểm bất kỳ | $(1, 15)$ |

## Cùng các cặp, những hình khác nhau

Một trục số kép và một đồ thị cho thấy cùng các cặp. Trên một trục số kép, mỗi cặp là một vạch trên trục trên ở phía trên một vạch trên trục dưới. Trên một đồ thị, mỗi cặp là một điểm. @fig:prp-same-pairs cho thấy các cặp của người đi xe đạp theo cả hai cách.

::: figure fig:prp-same-pairs {fig=s9-prp-same-pairs width=1}
Các cặp của người đi xe đạp trong hai hình. (a) Một trục số kép với 0, 1, 2 và 4 giờ ở trên 0, 15, 30 và 60 km. (b) Cùng các cặp đó dưới dạng các điểm trên một lưới. Các bước bằng nhau trên trục trên là các bước bằng nhau trên trục dưới, và các bước bằng nhau sang ngang trên đồ thị đi lên những lượng bằng nhau.
:::

Vậy mọi công cụ của tập sách này đều dùng được cho một quan hệ tỉ lệ thuận: một bảng tỉ số, một trục số kép, tỉ suất đơn vị, phương trình và đồ thị. Quy tắc của @prop:dnl-same-ratio cũng chính là quy tắc $y = k \times x$.

## Giải toán với bốn cách nhìn

::: example ex:prp-fuel (Nhiên liệu cho một chuyến đi)
Một chiếc ô tô dùng 6 L nhiên liệu cho mỗi 100 km, với một tỉ suất đều. Nó dùng bao nhiêu nhiên liệu cho 350 km? Với 45 L nó đi được bao xa?

Lượng nhiên liệu tỉ lệ thuận với quãng đường. Theo cách nhìn phương trình: $k = 6 \div 100 = 0.06$ L cho mỗi km, nên lượng nhiên liệu là $f = 0.06 \times d$. Với 350 km, $f = 0.06 \times 350 = 21$ L. Với 45 L, $d = 45 \div 0.06 = 750$ km.

Theo cách nhìn bảng: 100 km và 6 L. Nhân cả hai với 3.5: 350 km và 21 L. Nhân 6 L với 7.5 để được 45 L, nên quãng đường là $7.5 \times 100 = 750$ km.
:::

::: example ex:prp-table-gaps (Điền vào một bảng)
$y$ tỉ lệ thuận với $x$. Hãy điền vào bảng: $x$ là 2, 5, ?, 12 và $y$ là 7, ?, 28, ?.

$k = 7 \div 2 = 3.5$. Với $x = 5$, $y = 3.5 \times 5 = 17.5$. Với $y = 28$, $x = 28 \div 3.5 = 8$. Với $x = 12$, $y = 3.5 \times 12 = 42$.
:::

::: example ex:prp-story (Viết một câu chuyện)
Hãy viết một câu chuyện cho phương trình $y = 2.5 \times x$.

Một câu chuyện: một chai chứa 2.5 L nước trái cây, $x$ là số chai và $y$ là số lít nước trái cây. 4 chai chứa $2.5 \times 4 = 10$ L. Một câu chuyện khác: một ô tô đi 2.5 km mỗi phút.
:::

::: pitfall pit:prp-graph-scale (Hãy đọc thang đo của một đồ thị)
Leo đọc điểm $(2, 30)$ trên một đồ thị và nói rằng $k = 2 \div 30$. Bạn ấy đã chia $x$ cho $y$. Hệ số của $y$ theo $x$ là $y \div x = 30 \div 2 = 15$. Hãy kiểm tra bằng độ lớn: đường thẳng đi lên 15 cho mỗi bước 1 sang ngang, nên $k$ là 15, không phải một số nhỏ.
:::

::: check chk:prp-four
1. Một cửa hàng bán vải với giá 8 cho mỗi mét. Hãy viết phương trình, lập một bảng cho 1, 2, 5 và 10 m, và nói đường thẳng của đồ thị đi qua đâu ở trên 1 m.
2. $y$ tỉ lệ thuận với $x$, và $y = 12$ khi $x = 16$. Hãy điền vào một bảng cho $x = 4$, 8, 20 và 40.
3. Hãy viết một câu chuyện cho $y = 0.5 \times x$.
:::
