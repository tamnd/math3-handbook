---
title: Vẽ một biểu đồ cột
source: content/S3-multiplying-and-dividing/10-bar-graphs/04-draw-a-bar-graph.md
source_hash: "16e64026"
translator: agent
reviewed_by: ""
---

Trong tháng Sáu, lớp 3C ghi thời tiết của mỗi ngày vào một bảng kiểm đếm: 14 ngày nắng, 9 ngày mưa và 7 ngày nhiều mây. Cả lớp vẽ một biểu đồ cột từ bảng kiểm đếm, như trong @fig:bgr-weather.

::: figure fig:bgr-weather {fig=s3-bgr-weather width=0.65}
Thời tiết trong tháng Sáu: nắng 14, mưa 9, nhiều mây 7, với thang chia bước 2.
:::

::: proposition prop:bgr-draw (Các bước vẽ một biểu đồ cột)
Viết một tiêu đề. Kẻ một đường ngang ở dưới cùng và một đường đi lên ở bên cạnh. Chọn một thang chia vượt quá số đếm lớn nhất, với các bước dài bằng nhau, và viết các số. Vẽ một cột cho mỗi số đếm, tất cả rộng bằng nhau và có khoảng cách giữa các cột, rồi viết một cái tên dưới mỗi cột.
:::

::: proof (Vì sao lại như vậy)
Mỗi bước làm một việc. Tiêu đề cho biết biểu đồ biểu diễn điều gì. Thang chia phải vượt quá số đếm lớn nhất, nếu không cột của số đó sẽ không vừa. Các bước bằng nhau làm cho độ cao khớp với số đếm, và các cột cùng một độ rộng để mắt chỉ so sánh độ cao của chúng.
:::

::: example ex:bgr-choose-scale (Chọn thang chia)
Số đếm lớn nhất là 14. Thang chia bước 1 cần 14 bước, và biểu đồ trở nên cao. Thang chia bước 2 chỉ cần 7 bước để lên tới 14. Cả lớp chọn bước 2. Khi đó 9 và 7 kết thúc ở chính giữa hai vạch.
:::

::: pitfall pit:bgr-uneven (Các bước dài như nhau)
Ben viết 0, 2, 4, 10, 20 lên thang chia của bạn ấy, với khoảng cách giữa chúng như nhau. Khi đó cột của 20 không dài gấp năm lần cột của 4, và biểu đồ không biểu diễn đúng các số đếm. Mỗi bước phải cộng thêm cùng một số.
:::

## Trò chơi: Gieo và vẽ

Một trò chơi cho hai người, với một con xúc xắc, giấy kẻ ô vuông và hai cái bút chì. Mỗi người đoán xem trong 20 lần gieo, con xúc xắc ra số nào nhiều lần nhất. Sau đó gieo xúc xắc 20 lần, và lập một bảng kiểm đếm các số. Vẽ một biểu đồ cột từ bảng kiểm đếm. Người có số với cột cao nhất thắng. Nếu hai cột cao bằng nhau, hãy chơi lại. @fig:bgr-game cho thấy một biểu đồ sau 20 lần gieo.

::: figure fig:bgr-game {fig=s3-bgr-game width=0.7}
Gieo và vẽ sau 20 lần gieo: các số từ 1 đến 6 ra 3, 4, 2, 5, 3 và 3 lần.
:::

::: check chk:bgr-draw
1. Vẽ một biểu đồ cột về các con vật nuôi này: 5 con chó, 3 con mèo, 6 con cá.
2. Số đếm lớn nhất là 30. Thang chia nào tốt hơn: bước 1, bước 2 hay bước 10? Vì sao?
3. Trong @fig:bgr-game, số nào ra nhiều lần nhất? Các số đếm cộng lại có bằng 20 không?
:::
