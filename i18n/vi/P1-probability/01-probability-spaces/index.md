---
title: Không gian xác suất
source: content/P1-probability/01-probability-spaces/index.md
source_hash: "71f27b6a"
translator: agent
reviewed_by: ""
---

Gieo hai con xúc xắc, một con màu đỏ và một con màu xanh. Xác suất để tổng hai số bằng 7 là bao nhiêu? Bạn đã biết câu trả lời từ trường phổ thông và từ môn toán rời rạc: có 36 cặp đồng khả năng, sáu cặp trong số đó có tổng bằng 7, nên xác suất là $\frac{6}{36} = \frac16$. @fig:ps-sample-space vẽ 36 cặp thành một lưới, và sáu cặp có tổng bằng 7 thành một đường chéo.

::: figure fig:ps-sample-space {fig=p1-sample-space width=0.75}
Không gian mẫu của hai con xúc xắc dưới dạng một lưới gồm 36 kết cục. Đường chéo được tô là biến cố $A$ “tổng bằng 7”, gồm 6 kết cục. Cột được đóng khung là biến cố $B$ “con thứ nhất ra mặt 6”. Hai biến cố gặp nhau tại một kết cục, $(6, 1)$.
:::

Trong môn học đó, xác suất là phép đếm: xác suất của một tập kết cục bằng số phần tử của nó chia cho số phần tử của toàn bộ tập. Bây giờ hãy đặt hai câu hỏi khác. Tung một đồng xu cân đối mãi mãi, không bao giờ dừng. Xác suất để bạn không bao giờ thấy mặt ngửa là bao nhiêu? Ném một mũi phi tiêu vào một tấm bảng hình vuông sao cho không có phần nào của bảng được ưu tiên. Xác suất để mũi phi tiêu rơi vào một hình tròn cho trước là bao nhiêu? Phép đếm không trả lời được câu hỏi nào trong hai câu này. Ở câu thứ nhất có vô hạn kết cục, và mỗi dãy vô hạn lần tung có xác suất 0. Ở câu thứ hai, xác suất của một miền là diện tích của nó, và diện tích không phải là một số đếm.

Chương này xây dựng một khung chung cho cả ba câu hỏi. Đó là khung của Andrey Kolmogorov, từ năm 1933 [@kolmogorov1933], và toàn bộ lý thuyết xác suất hiện đại dùng nó. Một không gian xác suất có ba thành phần. Thành phần thứ nhất là một tập $\Omega$ các kết cục, thành phần thứ hai là một họ $\mathcal{F}$ các tập con của $\Omega$ mà ta gọi là biến cố. Thành phần thứ ba là một hàm $\mathbb{P}$ gán cho mỗi biến cố một số giữa 0 và 1. Ba tiên đề gắn các thành phần đó với nhau. Tiên đề quan trọng nhất nói rằng xác suất của hợp của một họ đếm được các biến cố rời nhau bằng tổng các xác suất của chúng.

Từ các tiên đề, ta chứng minh các quy tắc mà bạn đã dùng với xúc xắc: quy tắc cho phần bù, quy tắc cho hợp của hai biến cố, và một cận cho hợp của nhiều biến cố. Sau đó ta chứng minh một quy tắc mới mà phép đếm chưa bao giờ cần đến: xác suất liên tục dọc theo các họ biến cố tăng và giảm. Ta xây dựng hai họ ví dụ lớn: các xác suất trên một tập đếm được và xác suất đều trên một khoảng. Cuối chương, ta thấy vì sao $\mathcal{F}$ không phải lúc nào cũng có thể là họ mọi tập con: trên $[0, 1)$ có một tập kỳ lạ đến mức không xác suất công bằng nào đo được nó.

## Mục tiêu

Sau chương này, bạn có thể:

- mô tả một phép thử ngẫu nhiên bằng không gian mẫu của nó, và viết các biến cố bằng ngôn ngữ tập hợp;
- giải thích vì sao đồng xu tung vô hạn lần và mũi phi tiêu cần nhiều hơn phép đếm;
- phát biểu định nghĩa σ-đại số và không gian xác suất, và kiểm tra chúng trên các ví dụ nhỏ;
- chứng minh các quy tắc cho phần bù, hiệu và hợp, và dùng cận hợp;
- chứng minh rằng xác suất liên tục từ dưới và từ trên, và dùng điều này để tính giới hạn của các xác suất;
- xây dựng một xác suất trên một tập đếm được từ các trọng số, và tính toán với nó;
- tính toán với xác suất đều trên một khoảng, và dùng nó để mô hình hóa bài toán cây kim của Buffon;
- giải thích vì sao xác suất đều không thể được định nghĩa trên mọi tập con của $[0, 1)$.

## Kiến thức cần có

Từ môn toán rời rạc, bạn cần không gian xác suất hữu hạn: một tập hữu hạn các kết cục với các trọng số có tổng bằng 1. Từ môn chứng minh, bạn cần tập hợp, hợp, giao và phần bù, luật De Morgan cho các họ tập (@prop:sets-de-morgan-families), hàm, và quan hệ tương đương. Từ môn giải tích, bạn cần chuỗi số hạng không âm (@prop:ser-nonneg-bounded), sự sắp xếp lại các chuỗi hội tụ tuyệt đối (@prop:ser-rearrange-absolute), giới hạn của dãy, khoảng, cận trên đúng, và sự kiện rằng tập số thực không đếm được (@thm:reals-uncountable). Một tập là đếm được nếu nó hữu hạn hoặc các phần tử của nó có thể liệt kê thành một dãy $x_1, x_2, x_3, \ldots$.
