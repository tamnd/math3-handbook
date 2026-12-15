---
title: Biểu đồ nào cho câu chuyện nào?
source: content/S8-patterns-rules-and-data/09-which-graph/03-wgr-choose.md
source_hash: "eef7ee05"
translator: agent
reviewed_by: ""
---

Mỗi loại biểu đồ trả lời một câu hỏi riêng. @fig:wgr-four cho thấy bốn loại mà bạn đã biết, và câu hỏi mà mỗi loại trả lời tốt nhất.

::: figure fig:wgr-four {fig=s8-wgr-four width=1}
Bốn loại biểu đồ. (a) Một biểu đồ cột về các loại quả yêu thích. (b) Một biểu đồ đoạn thẳng về nhiệt độ từ 8 giờ đến 16 giờ. (c) Một biểu đồ hình quạt tròn về cách 24 bạn đến trường. (d) Các điểm trên lưới ô vuông cho quy tắc $2n + 1$.
:::

| Câu chuyện | Biểu đồ |
| --- | --- |
| Cái nào nhiều nhất? Nhiều hơn bao nhiêu? | biểu đồ cột hoặc biểu đồ tranh |
| Nó thay đổi theo thời gian như thế nào? | biểu đồ đoạn thẳng |
| Nó là phần nào của tổng thể? | biểu đồ hình quạt tròn |
| Một số suy ra từ một số khác như thế nào? | các điểm trên lưới ô vuông |

Một biểu đồ cột so sánh số lượng của những thứ thuộc các loại khác nhau, chẳng hạn các loại quả hay các cách đến trường. Một biểu đồ đoạn thẳng nối các lần đo của một thứ ở những thời điểm khác nhau, nên bạn thấy nó tăng lên và giảm xuống (@sec:lgraph-change). Một biểu đồ hình quạt tròn so sánh mỗi phần với tổng thể. Các điểm trên lưới ô vuông cho thấy một quy tắc, như ở @sec:drw-table-to-points.

::: example ex:wgr-choose (Chọn một biểu đồ)
Sam đo chiều cao của một cây đậu mỗi tuần trong 6 tuần. Câu chuyện là cái cây lớn lên theo thời gian như thế nào, nên bạn ấy vẽ một biểu đồ đoạn thẳng. Lan đếm số ô tô mỗi màu trong bãi đỗ xe. Bạn ấy muốn biết màu nào phổ biến nhất, nên bạn ấy vẽ một biểu đồ cột. Kim muốn cho thấy bạn ấy tiêu phần nào trong số tiền của mình vào sách, nên bạn ấy vẽ một biểu đồ hình quạt tròn.
:::

Đôi khi có hai biểu đồ cùng hợp. Dữ liệu của lớp Mai hợp với cả biểu đồ cột và biểu đồ hình quạt tròn, như bạn đã thấy ở @fig:wgr-opening. Khi đó hãy chọn biểu đồ cho câu hỏi mà bạn muốn trả lời.

::: pitfall pit:wgr-no-whole (Một biểu đồ hình quạt tròn không có tổng thể)
Ben vẽ một biểu đồ hình quạt tròn về nhiệt độ lúc 8, 10, 12, 14 và 16 giờ. Nhưng các nhiệt độ không phải là các phần của một tổng thể: bạn không thể cộng chúng lại để được một thứ gì có ích. Điều này cũng đúng khi mỗi bạn được chọn hai loại quả, vì khi đó các phần cộng lại nhiều hơn cả lớp. Một biểu đồ hình quạt tròn cần các phần làm thành một tổng thể.
:::

::: check chk:wgr-choose
Biểu đồ nào hợp nhất với mỗi câu chuyện?

1. Số bàn thắng của 5 đội bóng đá trong mùa giải này.
2. Độ dài tóc của Kim mỗi tháng trong một năm.
3. Một trường học tiêu tiền như thế nào: cho sách, cho thức ăn, cho sưởi ấm và cho những việc khác.
4. Giá của 1 đến 10 vé xe buýt, mỗi vé 3 nghìn đồng.
:::
