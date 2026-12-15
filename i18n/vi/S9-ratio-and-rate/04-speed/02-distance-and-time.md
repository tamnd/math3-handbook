---
title: Quãng đường, vận tốc và thời gian
source: content/S9-ratio-and-rate/04-speed/02-distance-and-time.md
source_hash: "967dc5aa"
translator: agent
reviewed_by: ""
---

Một đoàn tàu chạy đều với vận tốc 90 km/h. Trong 3 giờ nó đi được bao xa? Nó cần bao lâu để đi 450 km? Mỗi câu hỏi cho hai trong ba đại lượng quãng đường, vận tốc và thời gian, và hỏi đại lượng thứ ba. Trong mục này bạn tìm cả ba đại lượng từ các nhóm lặp lại.

## Ba sự thật

Hãy nghĩ về một chuyến đi với vận tốc đều như một thanh gồm các ô bằng nhau, mỗi ô cho một giờ. Mỗi ô chứa quãng đường đi trong một giờ, tức là vận tốc. @fig:spd-three-facts (a) cho thấy một chuyến đi 3 giờ với vận tốc 60 km/h: ba ô, mỗi ô 60 km.

::: figure fig:spd-three-facts {fig=s9-spd-three-facts width=1}
(a) Một chuyến đi 3 giờ với vận tốc 60 km/h dưới dạng ba ô bằng nhau, mỗi ô cho một giờ. Cả thanh là $3 \times 60 = 180$ km. (b) Một cách giúp nhớ ba sự thật. Hãy che đại lượng mà bạn muốn tìm, và hai đại lượng còn lại cho thấy cách tìm nó.
:::

Thanh cho thấy ba sự thật cùng một lúc. Cả thanh là quãng đường. Mỗi ô là vận tốc. Số ô là thời gian.

::: proposition prop:spd-three-facts (Quãng đường, vận tốc và thời gian)
Với một chuyến đi có vận tốc đều, trong đó các đơn vị của vận tốc khớp với các đơn vị của quãng đường và thời gian:

$$\text{quãng đường} = \text{vận tốc} \times \text{thời gian}, \qquad \text{thời gian} = \text{quãng đường} \div \text{vận tốc}, \qquad \text{vận tốc} = \text{quãng đường} \div \text{thời gian}.$$
:::

::: proof
Trước hết hãy lấy một số tự nhiên giờ, như 3. Mỗi giờ là một nhóm gồm 1 giờ và vận tốc tính bằng ki-lô-mét, nên 3 giờ cho 3 nhóm vận tốc, tức là $3 \times$ vận tốc (@prop:rat-groups). Với một phần của giờ, hãy dùng sự thật rằng những thời gian bằng nhau cho những quãng đường bằng nhau. Nửa giờ là một trong hai nửa bằng nhau của một giờ, nên quãng đường của nó là một nửa vận tốc. Thời gian 2.5 giờ là 2 giờ và một nửa giờ, nên quãng đường của nó là 2 nhóm vận tốc và một nửa nhóm, tức là $2.5 \times$ vận tốc. Vậy quãng đường là vận tốc nhân với thời gian.

Hai sự thật kia đến từ thanh. Để tìm thời gian, hãy hỏi bao nhiêu ô vận tốc lấp đầy quãng đường. Đây là phép chia theo nghĩa “bao nhiêu nhóm”: thời gian là quãng đường chia cho vận tốc. Để tìm vận tốc, hãy chia đều quãng đường cho các giờ. Đây là phép chia theo nghĩa “mỗi nhóm bao nhiêu”: vận tốc là quãng đường chia cho thời gian. Trong mỗi trường hợp, phép chia làm ngược lại phép nhân của sự thật thứ nhất.
:::

Các đơn vị phải khớp nhau vì 60 km/h là 60 km trong mỗi giờ: nó nhân với một thời gian tính bằng giờ, không phải bằng phút. Nếu thời gian tính bằng phút, hãy đổi nó sang giờ trước.

Hình tam giác ở @fig:spd-three-facts (b) gói ba sự thật vào một hình. Hãy che đại lượng mà bạn muốn tìm. Nếu bạn che quãng đường, bạn thấy vận tốc cạnh thời gian: hãy nhân. Nếu bạn che thời gian hay vận tốc, bạn thấy quãng đường ở trên đại lượng còn lại: hãy chia. Hình tam giác chỉ là một cách để nhớ. Lý do nằm ở thanh gồm các ô. Nếu bạn quên hình tam giác, hãy vẽ vài ô và hỏi: một ô là bao nhiêu, có bao nhiêu ô, cả thanh là bao nhiêu?

::: example ex:spd-three-uses (Đoàn tàu)
Đoàn tàu chạy đều với vận tốc 90 km/h.

- Trong 3 giờ nó đi được $90 \times 3 = 270$ km.
- Để đi 450 km nó cần $450 \div 90 = 5$ giờ, vì 5 ô 90 km lấp đầy 450 km.
- Trong 2.5 giờ nó đi được $90 \times 2.5 = 225$ km: hai ô 90 km và nửa ô 45 km.
- Một đoàn tàu thứ hai đi 150 km trong 2 giờ. Vận tốc của nó là $150 \div 2 = 75$ km/h, nên nó không chạy với vận tốc 90 km/h.
:::

::: example ex:spd-not-steady (Một phản ví dụ: chuyến đi không đều)
Một chiếc xe buýt đi 30 km trong giờ đầu tiên, qua một thị trấn có nhiều điểm dừng. Trong giờ thứ hai nó đi 80 km trên một con đường lớn. Chuyến đi dài 110 km trong 2 giờ. Trong nửa giờ đầu, xe buýt đã đi được bao xa?

Các sự kiện của @prop:spd-three-facts không trả lời được câu hỏi này. Chúng cần một vận tốc đều, để mỗi giờ là một ô có cùng kích thước. Ở đây hai ô là 30 km và 80 km, nên thanh không gồm các ô bằng nhau. Phép chia $110 \div 2 = 55$ km/h cho ra một số, nhưng xe buýt không đi 55 km trong giờ nào cả, và $55 \times 0.5 = 27.5$ km không phải là quãng đường của nửa giờ đầu. Có thể xe buýt đã chờ ở một điểm dừng trong 10 phút của nửa giờ đó. Số 55 km/h là vận tốc trung bình của chuyến đi, mà @sec:average-speed giải thích.
:::

## Giờ và phút

Thời gian thật thường được tính bằng giờ và phút, như 1 giờ 30 phút. Với một vận tốc tính bằng km/h, thời gian phải tính bằng giờ. @fig:spd-time-line cho thấy phút và giờ trên một trục số kép.

::: figure fig:spd-time-line {fig=s9-spd-time-line width=1}
Phút ở trục trên và giờ ở trục dưới. 60 phút là 1 giờ, nên 20 phút là $\tfrac{1}{3}$ giờ, 30 phút là 0.5 giờ và 90 phút là 1.5 giờ.
:::

Để viết số phút thành số giờ, hãy chia số phút cho 60. Vậy 45 phút là $\tfrac{45}{60} = \tfrac{3}{4}$ h, hay 0.75 h. Nhưng 20 phút là $\tfrac{20}{60} = \tfrac{1}{3}$ h, và số thập phân này không dừng: 0.3333 h với các chữ số 3 kéo dài mãi. Hãy giữ một thời gian như thế dưới dạng phân số.

::: example ex:spd-minutes (Thời gian tính bằng phút)
- Một xe buýt đi với vận tốc 45 km/h trong 20 phút. Thời gian là $\tfrac{1}{3}$ h, nên quãng đường là $45 \div 3 = 15$ km.
- Một ô tô đi với vận tốc 80 km/h trong 1 giờ 15 phút. Thời gian là $1 + \tfrac{15}{60} = 1.25$ h, nên quãng đường là $80 \times 1.25 = 100$ km.
:::

Chiều ngược lại, từ giờ sang phút, là nhân với 60. Thời gian 0.4 h là $0.4 \times 60 = 24$ phút. Thời gian 2.25 h là 2 giờ và $0.25 \times 60 = 15$ phút, tức là 2 giờ 15 phút.

::: example ex:spd-how-long (Mất bao lâu?)
Cô của Mai lái xe 75 km đến một cái hồ với vận tốc đều 90 km/h. Chuyến đi mất bao lâu, tính bằng giờ và phút?

Bước 1. Chọn sự thật cần dùng. Bạn biết quãng đường và vận tốc, và bạn muốn tìm thời gian: thời gian $=$ quãng đường $\div$ vận tốc.

Bước 2. Chia, với các đơn vị khớp nhau. Vận tốc tính bằng km/h và quãng đường tính bằng km, nên thời gian tính bằng giờ: $75 \div 90 = \tfrac{75}{90} = \tfrac{5}{6}$ h.

Bước 3. Đổi giờ sang phút. Nhân với 60: $\tfrac{5}{6} \times 60 = 50$ phút.

Bước 4. Kiểm tra bằng sự thật thứ nhất. Trong 50 phút, tức là $\tfrac{5}{6}$ h, ô tô đi được $90 \times \tfrac{5}{6} = 75$ km. Chuyến đi mất 50 phút.
:::

::: pitfall pit:spd-one-thirty (1 giờ 30 phút không phải là 1.30 h)
Một chuyến xe 130 km mất 1 giờ 30 phút. Leo viết 1.30 h và tính ra vận tốc $130 \div 1.3 = 100$ km/h. Nhưng 1.30 h là cùng một số với 1.3 h, và 0.3 h là $0.3 \times 60 = 18$ phút. Vậy 1.3 h là 1 giờ 18 phút. Các chữ số sau dấu chấm đếm phần mười và phần trăm của giờ, không phải số phút. Ba mươi phút là nửa giờ, nên 1 giờ 30 phút là 1.5 h, và vận tốc là $130 \div 1.5 \approx 86.7$ km/h.
:::

::: check chk:spd-distance-time
1. Một con tàu thủy đi đều với vận tốc 24 km/h trong 5 giờ. Nó đi được bao xa?
2. Một người đi xe đạp đi 54 km với vận tốc đều 18 km/h. Cô ấy mất bao lâu?
3. Viết 1 giờ 45 phút và 40 phút theo giờ.
4. Một ô tô đi 210 km trong 2 giờ 30 phút với vận tốc đều. Tìm vận tốc của nó.
5. Một máy tính cầm tay cho biết một chuyến đi mất 3.2 h. Viết thời gian này theo giờ và phút.
:::
