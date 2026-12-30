---
title: "Những gì đã biết"
source: content/D15-randomized-algorithms/04-fingerprints-identity-testing/08-fing-known.md
source_hash: "70db037a"
translator: agent
reviewed_by: ""
---

Mục này nêu các kết quả mà không chứng minh. Chúng cho thấy các phương pháp của chương dừng lại ở đâu.

## Bỏ các bit ngẫu nhiên

Mọi thuật toán của chương này dùng các bit ngẫu nhiên ở một chỗ: việc chọn một điểm. Một thuật toán tất định sẽ cần một danh sách ngắn các điểm phát hiện được mọi mạch khác không có một cỡ cho trước. Tính đến ngày 2026-12-29, chưa biết thuật toán tất định nào kiểm tra được đồng nhất thức đa thức cho mọi mạch số học trong thời gian đa thức.

Kabanets và Impagliazzo chỉ ra rằng một thuật toán như vậy sẽ chứng minh các cận dưới mà ngày nay còn ngoài tầm với [@kabanetsimpagliazzo2004]. Nếu bài toán kiểm tra đồng nhất thức đa thức có một thuật toán tất định chạy trong thời gian đa thức thì một trong hai điều sau đúng. Hoặc lớp NEXP không có mạch Boole cỡ đa thức, hoặc vĩnh thức không có mạch số học cỡ đa thức. Tính đến ngày 2026-12-29, chưa cận dưới nào trong hai cận dưới này được chứng minh. Các lớp và các mạch là của D14 Độ phức tạp tính toán, Chương 5 và Chương 6.

Với các cặp ghép, các bit ngẫu nhiên của @alg:fing-mvv là các trọng số. Một bài toán thuộc quasi-NC nếu một máy song song giải nó trong thời gian đa thức theo $\log n$ với $2^{(\log n)^{O(1)}}$ bộ xử lý. Số này lớn hơn mọi đa thức theo $n$, nhưng nhỏ hơn nhiều so với $2^n$. Fenner, Gurjar và Thierauf chứng minh rằng bài toán cặp ghép hoàn hảo trong đồ thị hai phía thuộc quasi-NC [@fennergurjarthierauf2021]. Họ bỏ gần hết các bit ngẫu nhiên khỏi bổ đề cô lập cho mục đích này. Các mạch của họ có độ sâu $O(\log^2 n)$ và cỡ $n^{O(\log n)}$, lớn hơn mọi đa thức. Svensson và Tarnawski mở rộng kết quả này cho cặp ghép hoàn hảo trong mọi đồ thị, với một thuật toán song song tất định chạy trong thời gian $O(\log^3 n)$ trên $n^{O(\log^2 n)}$ bộ xử lý [@svenssontarnawski2017]. Một bản thảo của Chatterjee, Ghosh, Gurjar, Raj và Thierauf (2026) tuyên bố rằng bài toán cặp ghép hoàn hảo trong đồ thị hai phía thuộc NC, cả với phiên bản tìm kiếm [@chatterjee2026bpmnc]. Tính đến ngày 2026-12-29, chưa biết thuật toán NC tất định nào cho cặp ghép hoàn hảo trong đồ thị tổng quát.

## Đếm cặp ghép và tìm cặp ghép tuần tự nhanh

Định thức quyết định có cặp ghép hoàn hảo hay không. Đếm các cặp ghép hoàn hảo là một việc khác. Với một họ đồ thị thì việc này dễ: công thức Kasteleyn cho số cách lát domino của một bàn cờ $m \times n$ dưới dạng một tích, @thm:gmx-kasteleyn trong D3, Chương 10 [@kasteleyn1961]. Một cách lát domino là một cặp ghép hoàn hảo của đồ thị lưới.

Cũng các giá trị ngẫu nhiên ấy cho cỡ của một cặp ghép lớn nhất. Lovász chứng minh rằng hạng của ma trận Tutte trên trường các hàm hữu tỷ là $2\nu(G)$, với $\nu(G)$ là số cạnh của một cặp ghép lớn nhất (@thm:gmx-lovasz-rank trong D3, Chương 10). Các giá trị từ $\mathbb{F}_p$ không thể làm tăng hạng, và một định thức con khác không cỡ $2\nu(G)$ có bậc $2\nu(G)$, nên theo @thm:gmx-schwartz-zippel chúng giữ nguyên hạng với xác suất ít nhất $1 - 2\nu(G)/p$. @exr:fing-lovasz-rank chứng minh trường hợp hai phía với ma trận Edmonds.

Các thuật toán của chương này là song song, chứ không nhanh trên một bộ xử lý. Trên một bộ xử lý, một định thức và một nghịch đảo của một ma trận $n \times n$ có các phần tử khoảng $m$ bit tốn hơn một phép tìm kiếm trực tiếp các đường tăng. Điểm mạnh của @alg:fing-mvv là nó ngắn, và mỗi bước của nó chạy song song. Một bản thảo của OpenAI đề ngày 24 tháng 9 năm 2026 tuyên bố một thuật toán ngẫu nhiên hóa tìm một cặp ghép lớn nhất trong mọi đơn đồ thị có $n$ đỉnh và $m$ cạnh [@openai2026matchtime]. Thời gian được tuyên bố là $(n + m)^{1 + o(1)}$, với xác suất thành công ít nhất $\frac{2}{3}$. Tính đến ngày 2026-12-29, tuyên bố này chưa được phản biện, và không điều gì trong cuốn sách này dựa vào nó.

## Chương này dẫn tới đâu

Dấu vân tay kiểm tra tính bằng nhau bằng một phép tính giá trị ngẫu nhiên. Chương 5 chuyển sang các bước đi ngẫu nhiên trên đồ thị, với thời gian chạm, thời gian phủ và các mạng điện. Ở đó các bit ngẫu nhiên điều khiển một quá trình qua nhiều bước.

::: check chk:fing-known

1. Công trình của Fenner, Gurjar và Thierauf thay thế phần nào của @alg:fing-mvv?
2. Kabanets và Impagliazzo cho một phép kéo theo. Hãy nêu hai kết luận có thể có của nó.
:::
