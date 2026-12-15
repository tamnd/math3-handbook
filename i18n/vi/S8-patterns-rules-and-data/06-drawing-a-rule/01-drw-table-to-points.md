---
title: Từ một bảng đến các điểm
source: content/S8-patterns-rules-and-data/06-drawing-a-rule/01-drw-table-to-points.md
source_hash: "2ceb55f6"
translator: agent
reviewed_by: ""
---

Mỗi cột của một bảng đầu vào và đầu ra có hai số: một đầu vào và đầu ra của nó. Hãy lấy đầu vào làm tọa độ thứ nhất và đầu ra làm tọa độ thứ hai. Khi đó mỗi cột là một điểm. @fig:drw-plot cho thấy bảng của các que, $3n + 1$, và các điểm của nó.

::: figure fig:drw-plot {fig=s8-drw-plot width=1}
Bảng của $3n + 1$ và các điểm của nó. Cột có đầu vào 3 và đầu ra 10 trở thành điểm $(3, 10)$: sang ngang 3 và lên 10. Trục đi lên có bước là 2.
:::

Các đầu ra của bảng lên tới 16. Một lưới mà mỗi ô đi lên ứng với 1 sẽ không vừa trang giấy. Vì vậy Kim dùng một thang đo có bước là 2 trên trục đi lên: mỗi ô đi lên là 2 que. Khi đó điểm $(3, 10)$ ở lên 5 ô. Thang đo theo chiều ngang vẫn có bước là 1.

::: example ex:drw-plot-cards (Đánh dấu một bảng)
Một cửa hàng bán thiệp, mỗi tấm giá 2 nghìn đồng. Bảng có các đầu vào 1, 2, 3, 4 và các đầu ra 2, 4, 6, 8. Các điểm là $(1, 2)$, $(2, 4)$, $(3, 6)$ và $(4, 8)$. Với 0 tấm thiệp thì bạn trả 0, nên gốc tọa độ $(0, 0)$ cũng thuộc quy tắc này.
:::

::: example ex:drw-names (Tên trên các trục)
Hãy viết tên của đầu vào dưới trục nằm ngang, chẳng hạn “số hình vuông”. Hãy viết tên của đầu ra cạnh trục đi lên, chẳng hạn “số que”. Khi đó người đọc biết mỗi điểm có nghĩa là gì.
:::

::: pitfall pit:drw-swap (Đầu vào đi theo chiều ngang)
Ben đánh dấu cột “3 hình vuông, 10 que” ở $(10, 3)$. Đầu vào là tọa độ thứ nhất, nên nó đi theo chiều ngang. Đầu ra đi theo chiều lên. Điểm đúng là $(3, 10)$.
:::

::: pitfall pit:drw-uneven (Các khoảng không đều)
Lan viết 0, 2, 4, 10, 16 trên trục đi lên, với các khoảng bằng nhau. Khi đó ở chỗ này một ô là 2 que, ở chỗ khác một ô là 6 que, và hình vẽ bị sai. Mọi khoảng của một thang đo phải ứng với cùng một số.
:::

::: check chk:drw-table-to-points
1. Viết các điểm của bảng “$\times 2$, rồi $+ 1$” với các đầu vào từ 1 đến 4.
2. Trên một lưới có trục đi lên với bước là 5, điểm $(2, 15)$ ở lên bao nhiêu ô?
3. Đánh dấu bảng các tấm thiệp ở @ex:drw-plot-cards trên giấy kẻ ô vuông.
:::
