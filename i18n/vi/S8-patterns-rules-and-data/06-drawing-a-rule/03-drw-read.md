---
title: Đọc đồ thị của một quy tắc
source: content/S8-patterns-rules-and-data/06-drawing-a-rule/03-drw-read.md
source_hash: "c797a99f"
translator: agent
reviewed_by: ""
---

Chiếc taxi của Lan ở Chương 4 có giá 3 nghìn đồng lúc lên xe và 2 nghìn đồng cho mỗi ki-lô-mét. Quy tắc của nó là $2k + 3$. Lan đánh dấu giá cước cho 0 đến 8 km và kẻ đường thẳng đi qua các điểm. @fig:drw-read cho thấy đồ thị của bạn ấy. Một hình vẽ của một quy tắc như thế này là đồ thị của quy tắc đó.

::: figure fig:drw-read {fig=s8-drw-read width=0.9}
Đồ thị giá cước taxi, $2k + 3$. Đọc xuôi (đường dẫn liền): 6 km giá 15. Đọc ngược (đường dẫn đứt): giá cước 11 là một chuyến đi 4 km.
:::

Để đọc đồ thị theo chiều xuôi, hãy bắt đầu ở đầu vào trên trục nằm ngang. Đi thẳng lên tới đường thẳng của quy tắc, rồi đi thẳng sang ngang tới trục đi lên. Đọc đầu ra ở đó. Với 6 km, giá cước là 15. Kiểm tra bằng quy tắc: $2 \times 6 + 3 = 15$.

Để đọc đồ thị theo chiều ngược, hãy bắt đầu ở đầu ra trên trục đi lên. Đi thẳng sang ngang tới đường thẳng của quy tắc, rồi đi thẳng xuống. Giá cước 11 cho 4 km. Đây chính là cỗ máy chạy ngược ở Chương 4, được làm bằng hình vẽ.

::: example ex:drw-read-half (Giữa các điểm)
Taxi đo quãng đường theo từng phần mười ki-lô-mét. Một chuyến đi 2.5 km nằm chính giữa 2 và 3 km trên đồ thị, và giá cước của nó nằm chính giữa 7 và 9: là 8. Kiểm tra: $2 \times 2.5 + 3 = 8$.
:::

::: example ex:drw-read-far (Xa hơn bảng)
Đường thẳng của đồ thị có thể kéo dài qua điểm cuối cùng. Lan đặt thước lên các điểm và kéo dài đường thẳng. Ở 10 km, bạn ấy đọc được 23. Quy tắc cũng cho như vậy: $2 \times 10 + 3 = 23$.
:::

::: pitfall pit:drw-read-scale (Hãy đọc thang đo)
Trục đi lên có bước là 2. Ben đếm ô và nói rằng 6 km giá 7.5, vì điểm đó ở lên 7.5 ô. Hãy đọc số trên thang đo, chứ không đọc số ô.
:::

::: check chk:drw-read
1. Dùng @fig:drw-read để tìm giá cước cho 3 km và cho 7 km. Kiểm tra bằng quy tắc.
2. Chuyến đi nào giá 13?
3. Vì sao đường thẳng của giá cước taxi không bắt đầu ở gốc tọa độ?
:::
