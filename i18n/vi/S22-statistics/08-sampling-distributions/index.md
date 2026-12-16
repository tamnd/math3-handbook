---
title: "Mẫu dao động: phân phối mẫu"
source: content/S22-statistics/08-sampling-distributions/index.md
source_hash: "3ad8d670"
translator: agent
reviewed_by: ""
---

Trong một trường lớn, 40% học sinh đi bộ đến trường. Ba mươi học sinh của một lớp không biết con số này. Mỗi em hỏi một mẫu ngẫu nhiên gồm 25 học sinh của trường, rồi tìm tỉ lệ học sinh đi bộ trong mẫu. @fig:sdi-opening cho thấy 30 kết quả của một mô phỏng lớp học này.

::: figure fig:sdi-opening {fig=s22-sdi-opening width=1}
Ba mươi tỉ lệ mẫu, mỗi tỉ lệ lấy từ một mẫu ngẫu nhiên gồm 25 học sinh. Đường nét đứt là tỉ lệ 0.4 của cả trường.
:::

Chỉ sáu trong ba mươi mẫu cho đúng 0.40. Các mẫu khác cho những số từ 0.20 đến 0.56. Không học sinh nào làm sai: một mẫu ngẫu nhiên là kết quả của sự ngẫu nhiên, nên con số mà nó cho cũng là kết quả của sự ngẫu nhiên. Nhưng các kết quả không lộn xộn. Phần lớn chúng nằm giữa 0.28 và 0.48, và chúng dồn lại gần giá trị thật. Con số của một mẫu có thể cách sự thật bao xa? Trong chương này, ta trả lời câu hỏi đó bằng xác suất của S21. Câu trả lời là nền tảng của Chương 9 và Chương 10.

::: note {for=teachers}
Mục 1 phân biệt tham số của một tổng thể với thống kê của một mẫu. Mục 2 cho học sinh thấy sự dao động của mẫu qua một mô phỏng bằng đồng xu hoặc bảng tính, và định nghĩa phân phối mẫu. Mục 3 chứng minh rằng phương sai của một tổng các biến ngẫu nhiên độc lập bằng tổng các phương sai, và suy ra sai số chuẩn $\sqrt{p(1 - p)/n}$ của một tỉ lệ mẫu. Mục 4 làm điều tương tự cho trung bình mẫu. Mục 5 phát biểu định lý giới hạn trung tâm không kèm chứng minh và kiểm tra nó bằng các phép tính chính xác. Lỗi hay gặp nhất là nhầm độ lệch chuẩn của số liệu với sai số chuẩn của một thống kê. Mỗi lần, hãy hỏi: “độ phân tán của cái gì?”
:::

## Mục tiêu

Sau chương này, bạn có thể:

1. phân biệt tham số với thống kê, và nói số nào trong một nghiên cứu là loại nào;
2. mô phỏng phân phối mẫu của một tỉ lệ mẫu bằng đồng xu hoặc bảng tính, và mô tả tâm, độ phân tán và hình dạng của nó;
3. chứng minh rằng một tỉ lệ mẫu có giá trị kỳ vọng $p$ và sai số chuẩn $\sqrt{p(1 - p)/n}$, và một trung bình mẫu có giá trị kỳ vọng $\mu$ và sai số chuẩn $\frac{\sigma}{\sqrt{n}}$;
4. dùng luật căn bậc hai để nói sai số thay đổi thế nào theo cỡ mẫu;
5. dùng đường cong chuẩn để tìm xác suất một tỉ lệ mẫu hay một trung bình mẫu rơi vào một khoảng cho trước.

## Bạn cần gì

Từ S13, bạn cần [[population|tổng thể]], [[sample-of-population|mẫu]], [[random-sample|mẫu ngẫu nhiên]] và [[sampling-variation|sự dao động của mẫu]], cùng [[histogram|biểu đồ tần số ghép nhóm]]. Từ S21, bạn cần biến ngẫu nhiên, [[expected-value|giá trị kỳ vọng]], tính tuyến tính của kỳ vọng, phương sai và độ lệch chuẩn của một biến ngẫu nhiên, các biến cố độc lập và phân phối nhị thức. Từ Chương 3, bạn cần trung bình $\mu$ và độ lệch chuẩn $\sigma$ của một dãy số liệu, với số chia $n$. Từ Chương 4, bạn cần đường cong chuẩn và diện tích $\Phi(z)$ ở bên trái $z$. Đặc biệt, diện tích giữa $-1.96$ và 1.96 là 0.95.
