---
title: Xác suất có điều kiện và tính độc lập
source: content/P1-probability/02-conditional-probability/index.md
source_hash: "42bfc245"
translator: agent
reviewed_by: ""
---

Một thị trấn xét nghiệm sàng lọc một bệnh cho 1000 người. Cứ một trăm người thì có hai người mắc bệnh. Xét nghiệm phát hiện bệnh ở 95 phần trăm số người mắc bệnh, và cho kết quả dương tính giả ở 5 phần trăm số người không mắc bệnh. Xét nghiệm của bạn cho kết quả dương tính. Khả năng bạn mắc bệnh là bao nhiêu? Nhiều người trả lời là 95 phần trăm. Câu trả lời đúng là khoảng 28 phần trăm.

@fig:cp-natural-frequencies cho thấy lý do. Trong 1000 người, 20 người mắc bệnh, và xét nghiệm phát hiện 19 người trong số đó. Trong 980 người khỏe, 5 phần trăm, tức là 49 người, có kết quả dương tính giả. Vậy có 68 người có kết quả dương tính, và chỉ 19 người trong số họ bị bệnh. Trong nhóm người có kết quả dương tính, tỉ lệ người bị bệnh là $19/68 \approx 0.28$.

::: figure fig:cp-natural-frequencies {fig=p1-bayes-natural-frequencies width=1}
Một xét nghiệm sàng lọc trên 1000 người, biểu diễn bằng số đếm. Mỗi ô vuông là một người. 20 người bị bệnh được tô màu nhấn, và những người có kết quả dương tính có viền đậm. Trong 68 người dương tính, chỉ 19 người bị bệnh.
:::

Con số 95 phần trăm trả lời một câu hỏi khác: trong số người bị bệnh, bao nhiêu người có kết quả dương tính? Hai câu hỏi trông giống nhau, nhưng chúng chia cho hai nhóm khác nhau. Câu thứ nhất chia cho 68 người có kết quả dương tính. Câu thứ hai chia cho 20 người bị bệnh. Một xác suất được tính bên trong một nhóm là một xác suất có điều kiện. Chương này nói về cách tính toán với nó và cách giữ cho hai câu hỏi đó tách bạch.

Ý tưởng thứ hai của chương là tính độc lập. Hai biến cố độc lập khi việc biết một biến cố đã xảy ra không làm thay đổi xác suất của biến cố kia. Các lần tung một đồng xu là ví dụ mẫu mực. Nhờ tính độc lập, ta xây dựng được mô hình cho vô hạn lần tung, và ta có thể đặt câu hỏi về cả dãy vô hạn: mặt ngửa có bao giờ xuất hiện không, một loạt mười mặt ngửa liên tiếp có xuất hiện vô hạn lần không? Các bổ đề của Borel và Cantelli trả lời những câu hỏi như vậy. Cuối chương, ta dùng các công cụ này cho ba câu đố nổi tiếng, và ta thấy mỗi câu đố chỉ có câu trả lời sau khi ta viết ra mô hình của nó.

## Mục tiêu

Sau chương này, bạn có thể:

- tính một xác suất có điều kiện từ định nghĩa, và chứng minh rằng việc lấy điều kiện theo một biến cố cho một độ đo xác suất mới;
- dùng quy tắc nhân, công thức xác suất toàn phần và công thức Bayes, với một sơ đồ cây hoặc với các số đếm;
- xác định xem hai biến cố, hay một họ biến cố, có độc lập không, và đưa ra các biến cố độc lập từng đôi nhưng không độc lập toàn phần;
- mô hình hóa vô hạn phép thử độc lập và tính toán với chúng;
- phát biểu và chứng minh hai bổ đề của Borel và Cantelli, và dùng chúng để xác định xem có vô hạn biến cố của một dãy xảy ra hay không;
- viết một mô hình trung thực cho một câu đố như bài toán ba cánh cửa, và tìm câu trả lời từ mô hình đó.

## Kiến thức cần có

Bạn cần Chương 1: không gian xác suất $(\Omega, \mathcal{F}, \mathbb{P})$, các tiên đề, các quy tắc cho phần bù và hợp, cận hợp và tính liên tục của xác suất. D1, Chương 15 đã gặp xác suất có điều kiện và tính độc lập trên một không gian hữu hạn; chương này không đòi hỏi chương đó, nhưng các ví dụ ở đó có ích. Từ N1, bạn cần chuỗi số hạng không âm và tổng của chúng (N1, Chương 4), cùng bất đẳng thức $1 - x \le e^{-x}$, mà ta sẽ chứng minh ở chỗ dùng đến nó.
