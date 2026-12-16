---
title: "Tổng thể, tham số và thống kê"
source: content/S22-statistics/01-studies-experiments/01-sty-population.md
source_hash: "9d6719c7"
translator: agent
reviewed_by: ""
---

Một thị trấn có 40 000 người lớn. Hội đồng thị trấn muốn biết bao nhiêu phần trong số họ đạp xe đi làm. Hội đồng không thể hỏi cả 40 000 người, nên một công ty thăm dò hỏi 500 người lớn, và 85 người trả lời rằng họ đạp xe. Công ty báo cáo rằng khoảng 17% người lớn của thị trấn đạp xe đi làm. Báo cáo này ẩn chứa hai con số: tỉ lệ chưa biết của cả 40 000 người lớn, và tỉ lệ 85 trên 500. Thống kê học giữ cho hai con số này tách biệt.

## Hai loại con số

Ở S13, [[population|tổng thể]] của một câu hỏi là cả nhóm mà câu hỏi nói đến, và mẫu là phần của nhóm mà ta thu thập dữ liệu (@def:smp-population). Một cuộc khảo sát mọi phần tử là một cuộc tổng điều tra. Bây giờ ta đặt tên cho các con số mô tả mỗi nhóm.

::: definition def:sty-parameter (Tham số và thống kê)
Một **tham số** là một con số mô tả cả tổng thể, chẳng hạn trung bình của một biến trên mọi phần tử, hoặc tỉ lệ các phần tử có một tính chất. Một **thống kê** là một con số tính từ dữ liệu của một mẫu.
:::

Trong ví dụ về thị trấn, tỉ lệ người đạp xe trong cả 40 000 người lớn là một tham số. Tỉ lệ $\frac{85}{500} = 0.17$ trong mẫu là một thống kê. Một tham số là cố định, nhưng ta không biết nó. Một thống kê được biết ngay khi ta có dữ liệu, nhưng nó thay đổi khi ta lấy một mẫu khác. Ở S13, sự thay đổi này là [[sampling-variation|sự dao động của mẫu]] (@def:smp-variation).

::: example ex:sty-names (Gọi tên các phần của một nghiên cứu)
(a) Một nhà máy làm 20 000 bóng đèn mỗi ngày. Một người kiểm tra thử 50 bóng đèn của một ngày và thấy tuổi thọ trung bình của chúng là 1180 giờ. Tổng thể là 20 000 bóng đèn của ngày hôm đó. Tham số là tuổi thọ trung bình của cả 20 000 bóng. Mẫu là 50 bóng được thử, và thống kê là 1180 giờ. Ở đây không thể tổng điều tra, vì phép thử làm cháy bóng đèn.

(b) Một trường hỏi 60 trong số 900 học sinh xem họ ngủ bao lâu vào một đêm trước ngày đi học. Tham số là trung vị của 900 thời gian ngủ, và thống kê là trung vị của 60 câu trả lời.
:::

Mục đích của một nghiên cứu là biết tham số. Ta dùng thống kê làm một ước lượng của tham số. Chương 9 cho biết ước lượng có thể cách tham số bao xa khi mẫu được chọn một cách ngẫu nhiên. Chương này hỏi một câu đứng trước: mẫu có được chọn sao cho thống kê là một ước lượng công bằng hay không?

## Tỉ lệ là trung bình

Nhiều nghiên cứu đếm một tính chất, chẳng hạn một người có đạp xe hay không. Khi đó tham số là tỉ lệ các phần tử có tính chất đó. Cho mỗi phần tử giá trị 1 nếu nó có tính chất và 0 nếu không có.

::: proposition prop:sty-proportion-mean (Tỉ lệ là trung bình của các số 0 và 1)
Một nhóm có $n$ phần tử. Đặt $x_i = 1$ nếu phần tử $i$ có một tính chất và $x_i = 0$ nếu không có. Khi đó tỉ lệ các phần tử có tính chất đó là trung bình $\frac{1}{n}\sum_{i=1}^{n} x_i$.
:::

::: proof
Trong tổng $\sum_{i=1}^{n} x_i$, mỗi phần tử có tính chất cộng thêm 1 và mỗi phần tử không có tính chất cộng thêm 0. Vậy tổng là số $a$ các phần tử có tính chất. Trung bình là $\frac{a}{n}$, chính là tỉ lệ.
:::

Mệnh đề đúng cho cả tổng thể và cho một mẫu. Vậy tỉ lệ của tổng thể là một tham số cùng loại với trung bình của tổng thể, và tỉ lệ của mẫu là một thống kê cùng loại với trung bình của mẫu. Với thị trấn, 500 câu trả lời là 85 số một và 415 số không, và trung bình của chúng là $\frac{85}{500} = 0.17$. Vậy một sự kiện về trung bình cũng cho một sự kiện về tỉ lệ.

::: pitfall pit:sty-statistic-is-parameter (Thống kê không phải là tham số)
Một báo cáo nói “17% người lớn đạp xe” nghe như một sự kiện về thị trấn. Thật ra nó là một sự kiện về 500 người. Một mẫu 500 người khác sẽ cho một con số khác, có thể là 15% hoặc 19%. Hãy đọc mọi thống kê như một ước lượng của một tham số, và hỏi mẫu đã được chọn thế nào.
:::

## Tổng điều tra hay lấy mẫu

Vì sao không luôn tổng điều tra? Tổng điều tra một tổng thể lớn tốn nhiều thời gian và tiền bạc, và một số phép đo phá hủy thứ được đo, như các bóng đèn cho thấy. Một cuộc tổng điều tra còn có thể kém chính xác hơn một mẫu tốt, vì nó cần nhiều người giúp, và một số người trong họ mắc lỗi hoặc bỏ sót người. Phần còn lại của chương nói về cách chọn một mẫu tốt.

::: check chk:sty-population
1. Một bệnh viện cân tất cả 312 em bé sinh ra ở đó trong một năm và thấy cân nặng trung bình là 3.4 kg. Nếu câu hỏi là về các em bé sinh ra ở bệnh viện đó trong năm đó, thì 3.4 kg là một tham số hay một thống kê?
2. Một cuộc khảo sát hỏi 1200 trong số 7 triệu người lớn của một nước xem họ có tin tin tức không, và 492 người trả lời có. Gọi tên tổng thể, tham số, mẫu và thống kê, và tính thống kê.
3. Viết câu trả lời của năm người cho câu hỏi “bạn có xe đạp không?” thành các số một và số không sao cho trung bình của chúng là 0.6.
:::
