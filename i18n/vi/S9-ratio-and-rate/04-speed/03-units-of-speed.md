---
title: Các đơn vị vận tốc
source: content/S9-ratio-and-rate/04-speed/03-units-of-speed.md
source_hash: "9d39c7ab"
translator: agent
reviewed_by: ""
---

Một con báo săn có thể chạy với vận tốc khoảng 30 m/s trong một thời gian ngắn. Một ô tô trên đường quê đi với vận tốc 72 km/h. Cái nào nhanh hơn? Số 72 lớn hơn 30, nhưng các đơn vị khác nhau. Để so sánh hai vận tốc, hãy viết chúng theo cùng một đơn vị.

## Ba đơn vị thường gặp

Một vận tốc là một quãng đường trong một đơn vị thời gian, nên đơn vị của nó có một đơn vị quãng đường và một đơn vị thời gian. Có ba đơn vị thường gặp.

- Ki-lô-mét trên giờ, km/h, cho ô tô, tàu hỏa và những chuyến đi dài.
- Mét trên giây, m/s, cho người chạy, gió, âm thanh và khoa học.
- Mét trên phút, m/phút, cho người đi bộ và những chuyến đi ngắn.

Con số của một vận tốc thay đổi theo đơn vị, nhưng vận tốc thì không. Ở @sec:how-fast Mai đi bộ 80 m trong mỗi phút. Trong 60 phút bạn ấy đi $60 \times 80 = 4800$ m, tức là 4.8 km. Vậy vận tốc của bạn ấy là 80 m/phút và cũng là 4.8 km/h.

## Từ ki-lô-mét trên giờ sang mét trên giây

::: proposition prop:spd-kmh-ms (36 km/h là 10 m/s)
Vận tốc 36 km/h bằng vận tốc 10 m/s. Nói chung, để đổi một vận tốc từ km/h sang m/s, hãy chia nó cho 3.6. Để đổi một vận tốc từ m/s sang km/h, hãy nhân nó với 3.6.
:::

::: proof
Vận tốc 36 km/h nghĩa là 36 km trong mỗi giờ. Một ki-lô-mét là 1000 m, nên 36 km là $36 \times 1000 = 36{,}000$ m. Một giờ là 60 phút, mỗi phút 60 giây, nên 1 h là $60 \times 60 = 3600$ s. Vậy vận tốc là 36,000 m trong mỗi 3600 s. Với vận tốc đều, những thời gian bằng nhau cho những quãng đường bằng nhau, nên trong một giây quãng đường là $36{,}000 \div 3600 = 10$ m. Đó là 10 m/s.

Các bước này đúng với mọi vận tốc. Vận tốc $v$ km/h là $1000 \times v$ m trong mỗi 3600 s. Trong một giây nó là $1000 \times v \div 3600$ m. Vì $3600 \div 1000 = 3.6$, đây là $v \div 3.6$ m trong mỗi giây. Theo chiều ngược lại, vận tốc $w$ m/s là $w$ m trong mỗi giây, nên nó là $3600 \times w$ m trong một giờ, tức là $3600 \times w \div 1000 = 3.6 \times w$ km trong một giờ.
:::

@fig:spd-convert cho thấy chứng minh dưới dạng một [[ratio-table]]. Cột thứ nhất là 36,000 m trong 3600 s. Chia cả hai số cho 60, và bạn có 600 m trong 60 s, quãng đường của một phút. Lại chia cả hai cho 60, và bạn có 10 m trong 1 s, quãng đường của một giây. Tỉ số của số mét với số giây giữ nguyên ở mọi cột, vì mỗi bước chia cả hai hàng cho cùng một số.

::: figure fig:spd-convert {fig=s9-spd-convert width=1}
Vận tốc 36 km/h dưới dạng một bảng tỉ số của số mét và số giây. Mỗi mũi tên chia cả hai hàng cho 60. Cột cuối cho biết 10 m trong 1 s, vậy 36 km/h là 10 m/s.
:::

Số 3.6 là một hệ số đổi đơn vị: nó đổi con số của một vận tốc từ đơn vị này sang đơn vị khác. Chương 5 nói về đủ loại hệ số đổi đơn vị. @fig:spd-chart cho thấy hệ số 3.6 dưới dạng một trục số kép, mà bạn có thể dùng như một bảng tra.

::: figure fig:spd-chart {fig=s9-spd-chart width=1}
Một bảng tra vận tốc: mét trên giây ở trục trên và ki-lô-mét trên giờ ở trục dưới. Mỗi số ở trục dưới bằng 3.6 lần số ở trên nó. Cặp 10 m/s và 36 km/h được đánh dấu.
:::

::: example ex:spd-units (Vận tốc theo hai đơn vị)
- Con báo săn chạy với vận tốc khoảng 30 m/s. Đó là $30 \times 3.6 = 108$ km/h. Ô tô đi 72 km/h là đi với vận tốc $72 \div 3.6 = 20$ m/s. Vậy con báo săn nhanh hơn.
- Một vận động viên giỏi chạy 100 m trong khoảng 10 giây. Đó là khoảng 10 m/s, và $10 \times 3.6 = 36$ km/h.
- Leo đạp xe với vận tốc 250 m/phút. Trong một giờ bạn ấy đi $60 \times 250 = 15{,}000$ m, tức là 15 km. Vận tốc của bạn ấy là 15 km/h.
- Một cơn gió 54 km/h là $54 \div 3.6 = 15$ m/s.
:::

::: example ex:spd-not-speed (Một tỉ suất không phải là vận tốc)
Một ô tô dùng 1 lít xăng cho mỗi 15 km. Người ta viết điều này là 15 km/L, “15 ki-lô-mét trên lít”. Đơn vị có một dấu gạch chéo, và đó là một tỉ suất, nhưng không phải là một vận tốc. Đơn vị thứ hai của nó là một thể tích, không phải một thời gian. Ô tô đi 15 km cho mỗi lít xăng, với vận tốc bất kỳ. Bạn không thể đổi 15 km/L sang km/h, vì tỉ suất này không nói gì về thời gian. Một đơn vị vận tốc luôn có một đơn vị thời gian sau dấu gạch chéo.
:::

## Đổi một đơn vị vận tốc bất kỳ

Bạn không cần nhớ một hệ số cho mọi cặp đơn vị. Hãy viết vận tốc thành một quãng đường trong một thời gian, đổi từng đơn vị, và chia để được một đơn vị thời gian.

::: example ex:spd-change-units (Một người đi bộ theo m/phút và km/h)
Một người đi bộ với vận tốc 5.4 km/h. Tìm vận tốc theo m/phút và theo m/s.

Bước 1. Viết vận tốc thành một quãng đường trong một thời gian. Người đó đi 5.4 km trong 1 h.

Bước 2. Đổi từng đơn vị. 5.4 km là $5.4 \times 1000 = 5400$ m, và 1 h là 60 phút. Vậy người đó đi 5400 m trong 60 phút.

Bước 3. Chia để được một đơn vị thời gian. Trong một phút người đó đi $5400 \div 60 = 90$ m, nên vận tốc là 90 m/phút. Một phút là 60 s, nên trong một giây người đó đi $90 \div 60 = 1.5$ m, và vận tốc là 1.5 m/s.

Bước 4. Kiểm tra bằng hệ số. $5.4 \div 3.6 = 1.5$, vậy 5.4 km/h là 1.5 m/s.
:::

::: pitfall pit:spd-wrong-way (Nhân ở chỗ phải chia)
Leo đổi 36 km/h sang m/s. Bạn ấy nhớ số 3.6 và tính ra $36 \times 3.6 = 129.6$ m/s. Như thế là nhanh hơn một chiếc xe đua, nên có gì đó sai. Trong một giây bạn không đi được xa, nên con số theo m/s luôn nhỏ hơn con số theo km/h: hãy chia cho 3.6. Hãy kiểm tra mỗi đáp số bằng lẽ thường. Một người đi bộ đi khoảng 1 hay 2 m/s, một người đi xe đạp khoảng 5 m/s và một ô tô trên đường cao tốc khoảng 30 m/s.
:::

::: check chk:spd-units
1. Đổi 90 km/h sang m/s.
2. Đổi 25 m/s sang km/h.
3. Một người bơi với vận tốc 1.2 m/s. Một chiếc thuyền đi với vận tốc 4 km/h. Cái nào nhanh hơn?
4. Đổi 3 km/h sang m/phút.
:::
