---
title: Vẽ một quy tắc
source: content/S8-patterns-rules-and-data/06-drawing-a-rule/index.md
source_hash: "53bc0709"
translator: agent
reviewed_by: ""
---

Kim có bảng của các hàng hình vuông xếp bằng que: 1 hình vuông cần 4 que, 2 hình vuông cần 7 que, 3 hình vuông cần 10 que, và cứ thế. Bạn ấy biến mỗi cột của bảng thành một điểm trên lưới ô vuông. Điểm ứng với 1 hình vuông là $(1, 4)$, và điểm ứng với 2 hình vuông là $(2, 7)$. @fig:drw-opening cho thấy hình vẽ của bạn ấy. “Nhìn này,” Ben nói, “các điểm đều nằm trên một đường thẳng. Tớ đặt được một cái thước lên chúng.”

::: figure fig:drw-opening {fig=s8-drw-opening width=1}
Bên trái: các hàng 1, 2 và 3 hình vuông xếp bằng que. Bên phải: các điểm $(1, 4)$, $(2, 7)$, $(3, 10)$, $(4, 13)$ và $(5, 16)$ của bảng. Một cái thước nằm dọc theo tất cả các điểm đó.
:::

Ở Chương 4, bạn đã viết một quy tắc thành một bảng, và ở Chương 5, bạn đã đánh dấu các điểm. Trong chương này, bạn ghép hai việc đó lại: bạn vẽ một quy tắc thành các điểm trên lưới ô vuông. Bạn thấy vì sao các điểm của nhiều quy tắc nằm trên một đường thẳng, và bạn dùng đường thẳng đó để đọc các giá trị mới. Bạn so sánh hai quy tắc trên cùng một lưới, và bạn quyết định khi nào thì nối các điểm.

## Mục tiêu

Trong chương này, bạn học cách:

- biến mỗi cột của một bảng đầu vào và đầu ra thành một điểm, và đánh dấu điểm đó;
- chọn một thang đo cho trục đi lên;
- hiểu vì sao các điểm của một quy tắc “$\times d$, rồi $+ c$” nằm trên một đường thẳng;
- đọc các giá trị từ đồ thị của một quy tắc, theo chiều xuôi và chiều ngược;
- so sánh hai quy tắc trên cùng một lưới;
- quyết định khi nào thì nối các điểm của một quy tắc bằng một đường thẳng.

## Trước khi bắt đầu

Bạn điền được một bảng đầu vào và đầu ra, và tìm được quy tắc của một bảng (@sec:iro-tables, @sec:iro-find-rule). Bạn đánh dấu được một điểm từ tọa độ của nó (@sec:pog-across-up). Bạn chọn và đọc được thang đo của một biểu đồ đoạn thẳng (@sec:lgraph-scale).

::: note {for=parents}
Chương này vẽ một quy tắc thành một đồ thị. Bảng, quy tắc và hình vẽ là ba cách nhìn của cùng một thứ, và việc chuyển qua lại giữa chúng là trái tim của đại số ở những năm sau. Điều chính là một quy tắc “nhân với $d$, rồi cộng $c$” cho các điểm nằm trên một đường thẳng, vì mỗi bước sang ngang đều đi lên cùng một lượng. Các lỗi hay gặp là đặt đầu ra theo chiều ngang và đầu vào theo chiều lên, dùng một thang đo có các khoảng không đều, và nối những điểm lẽ ra phải để rời. Cách giúp trẻ: hãy lấy một bảng trong cuộc sống hằng ngày, chẳng hạn giá vé xe buýt, và cùng trẻ đánh dấu nó trên giấy kẻ ô vuông.
:::
