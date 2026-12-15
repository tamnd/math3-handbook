---
title: Kể một câu chuyện bằng dữ liệu
source: content/S8-patterns-rules-and-data/09-which-graph/05-wgr-story.md
source_hash: "8928fddb"
translator: agent
reviewed_by: ""
---

Lan muốn biết các bạn của mình đọc sách nhiều như thế nào. Bạn ấy làm theo năm bước.

1. Đặt một câu hỏi: “Tháng này mỗi người trong chúng mình đọc bao nhiêu quyển sách?”
2. Thu thập dữ liệu. Lan hỏi 5 người bạn và ghi bằng các vạch đếm. Kim đọc 4 quyển, Ben 7, Mai 2, Sam 5 và Tom 7.
3. Chọn biểu đồ. Bạn ấy so sánh số lượng của từng người bạn, nên bạn ấy chọn một biểu đồ cột.
4. Vẽ biểu đồ, với một tiêu đề, một cái tên dưới mỗi cột và một thang đo bắt đầu từ 0 với các bước bằng nhau.
5. Nói bằng các câu xem biểu đồ cho thấy điều gì.

Ở bước 5, Lan tìm số trung bình cộng của Chương 8: $4 + 7 + 2 + 5 + 7 = 25$, và $25 \div 5 = 5$. Bạn ấy vẽ một đường nét đứt nằm ngang ở 5 trên biểu đồ cột. Rồi bạn ấy viết: “Trung bình, chúng mình đọc 5 quyển sách. Ben và Tom đọc nhiều hơn số trung bình cộng, còn Kim và Mai đọc ít hơn. Sam đọc 5 quyển, đúng bằng số trung bình cộng.”

::: example ex:wgr-sentences (Những câu nói hay về một biểu đồ)
Một câu nói hay về một biểu đồ đưa ra một con số và một sự so sánh. Chẳng hạn: “Một nửa lớp đi bộ: 12 trong 24 bạn.” Một câu nói kém chỉ đọc một cột, chẳng hạn “12 bạn đi bộ”. Hãy nói điều mà người đọc nên nhìn thấy.
:::

::: pitfall pit:wgr-no-title (Một biểu đồ không có tên)
Ben đưa ra một biểu đồ cột với ba cột và không có tiêu đề, không có tên và không có thang đo. Không ai đọc được nó. Một biểu đồ cần một tiêu đề, một cái tên cho mỗi cột hay mỗi hình quạt, và các số của thang đo, kèm đơn vị, chẳng hạn “cm” hay “bạn”.
:::

::: check chk:wgr-story
1. Sam hỏi: “Độ dài cái bóng của tớ thay đổi thế nào từ 9 giờ đến 15 giờ?” Bạn ấy nên vẽ biểu đồ nào?
2. Chiều cao của 4 cái cây là 12, 15, 9 và 16 cm. Tìm số trung bình cộng của chúng. Đường của số trung bình cộng nằm ở đâu trên một biểu đồ cột?
3. Viết một câu nói hay về biểu đồ hình quạt tròn về một ngày của Kim ở @fig:wgr-day.
:::

## Trò chơi: Tìm mẹo đánh lừa

Dành cho 2 người chơi hoặc 2 đội, với giấy, một cái thước và một thước đo góc.

1. Mỗi người chơi nhận một danh sách dữ liệu nhỏ, chẳng hạn số phiếu của 3 bạn hay các con vật nuôi của 20 bạn.
2. Mỗi người chơi bí mật vẽ một biểu đồ của dữ liệu. Người đó được đưa vào một mẹo: một thang đo không bắt đầu từ 0, các bước không bằng nhau, một hình vẽ lớn lên theo hai chiều, hoặc các hình quạt có góc sai. Người đó cũng có thể vẽ một biểu đồ công bằng, không có mẹo nào.
3. Đổi biểu đồ cho nhau. Bạn có một phút để tìm ra mẹo và nói câu chuyện thật, hoặc để nói “không có mẹo”.
4. Nếu bạn đúng, bạn được một điểm. Nếu bạn sai, người vẽ biểu đồ được một điểm.

@fig:wgr-game cho thấy một biểu đồ có mẹo. Bạn có tìm ra mẹo đó trước khi đọc chú thích không?

::: figure fig:wgr-game {fig=s8-wgr-game width=0.5}
Số ô tô mỗi màu đã chạy qua trường. Các số của thang đo, 0, 5, 10, 50 và 100, đứng cách đều nhau. Vì vậy cột màu xanh lam trông cao chưa tới gấp đôi cột màu đỏ, nhưng 50 ô tô là gấp 5 lần 10 ô tô.
:::
