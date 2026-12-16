---
title: "Cách dùng cuốn sách này"
source: content/S18-exponentials-and-logarithms/00-front/01-s18-how-to-use.md
source_hash: "a4b209c7"
translator: agent
reviewed_by: ""
---

Gấp đôi một tờ giấy, và nó dày hai lớp. Gấp thêm một lần nữa, và nó có bốn lớp. Sau mười lần gấp, nó có 1024 lớp. Mỗi lần gấp nhân độ dày với 2, và một đại lượng được nhân lên hết lần này đến lần khác sẽ lớn nhanh hơn bạn nghĩ. Tiền gửi ngân hàng, một đám vi khuẩn và các nguyên tử trong một hòn đá phóng xạ đều thay đổi theo cách này. Toán học của chúng là toán học của cuốn sách này.

## Hai câu hỏi

Cuốn sách trả lời hai câu hỏi, và câu hỏi này làm ngược lại câu hỏi kia. Câu hỏi thứ nhất là: $2^x$ là gì? Với một số tự nhiên $x$, bạn đã biết câu trả lời từ S15. Ở đây ta cho một nghĩa với $2^{1/2}$, với $2^{-0.7}$ và với $2^{\sqrt{2}}$, để $y = 2^x$ là một hàm số trên mọi số thực. Câu hỏi thứ hai đi ngược lại: lũy thừa nào của 2 bằng 10? Câu trả lời là một lôgarit, viết là $\log_2 10$. @fig:s18-front-curves cho thấy hai hàm số này.

::: figure fig:s18-front-curves {fig=s18-front-curves width=0.95}
Hai câu hỏi của cuốn sách. (a) Đồ thị của $y = 2^x$. Một bước bằng 1 sang phải làm chiều cao tăng gấp đôi. (b) Đồ thị của $y = \log_2 x$ là ảnh đối xứng của đồ thị của $y = 2^x$ qua đường thẳng $y = x$. Điểm $(10, \log_2 10)$ trả lời câu hỏi “lũy thừa nào của 2 bằng 10?”.
:::

## Con đường qua cuốn sách

Mười một chương tạo thành bốn nhóm. Hãy đọc chúng theo thứ tự này, vì mỗi chương dùng các chương trước nó.

1. Lũy thừa. Chương 1 nhân đôi và chia đôi, và so sánh sự tăng bằng phép cộng với sự tăng bằng phép nhân. Chương 2 định nghĩa căn và số mũ phân số, và Chương 3 định nghĩa lũy thừa với số mũ thực bất kỳ.
2. Tăng trưởng. Chương 4 vẽ các hàm số mũ $y = a \cdot b^x$. Chương 5 dùng chúng cho tiền gửi sinh lãi, và Chương 6 tìm ra số $e$, con số xuất hiện khi tiền lãi được cộng vào ngày càng thường xuyên.
3. Lôgarit. Chương 7 định nghĩa lôgarit, Chương 8 chứng minh các quy tắc của nó, và Chương 9 dùng các quy tắc đó để giải những phương trình như $3 \cdot 2^x = 50$.
4. Ứng dụng. Chương 10 tìm thời gian nhân đôi và chu kỳ bán rã. Chương 11 nói về những thang đo nhân lên: đêxiben, độ pH và độ lớn của các trận động đất.

## Một chương gồm những gì

Mỗi chương bắt đầu bằng một câu hỏi và một hình vẽ, và chương sẽ trả lời câu hỏi đó. Tiếp theo là một ghi chú cho giáo viên, các mục tiêu, và danh sách những gì bạn cần từ các cuốn sách trước. Mỗi mục dạy một ý, với các ví dụ, định nghĩa, mệnh đề và chứng minh của chúng. Một khung “Lỗi hay gặp” chỉ ra một lỗi mà nhiều học sinh mắc phải. Ở cuối mỗi mục, hãy thử làm các câu hỏi trong “Tự kiểm tra” trước khi đọc tiếp. Các ghi chú ở cuối chương kể lịch sử của các ý tưởng, và các ý tưởng đó đi tới đâu trong những cuốn sách sau.

Các bài tập có sao. Một sao ★ là một bài tập thường gặp, hai sao ★★ là một bài tập cần suy nghĩ một chút, và ba sao ★★★ là một bài toán cần một ý tưởng. Lời giải của các bài ★ và ★★ ở cuối sách, và các bài ★★★ có gợi ý. Phần bài tập kết thúc bằng “Cùng trao đổi”: những câu hỏi để bàn với một người bạn hay trong lớp, và một dự án nhỏ.

## Chứng minh

Trong cuốn sách này, mỗi mệnh đề đều đi kèm một chứng minh. Một vài quy tắc của cuốn sách trông như mẹo, chẳng hạn “lôgarit biến một tích thành một tổng”. Các chứng minh cho thấy chúng không phải là mẹo: mỗi quy tắc là một quy tắc về số mũ của S15, được đọc theo một cách mới. Khi giải một bài tập, hãy viết cả các lý do của bạn.

## Máy tính cầm tay

Bạn cần một máy tính cầm tay có các phím $x^y$, $\log$ và $\ln$. Hãy dùng nó để kiểm tra đáp số và để tính với số liệu thật. Đừng dùng nó thay cho một lý do. Phần lớn đáp số trong cuốn sách này là chính xác, chẳng hạn $\log_2 10 = 1 + \log_2 5$, còn máy tính chỉ cho một số thập phân, chẳng hạn $3.3219$.

## Trước khi bắt đầu

Hãy làm bài kiểm tra “Bạn đã sẵn sàng chưa?” ở những trang tiếp theo. Bài này cho bạn biết bạn cần đọc lại những phần nào của các cuốn sách trước. Ở cuối sách có @sec:s18-milestone-check, với đáp án trong @sec:s18-answers. Nếu bạn vượt qua bài kiểm tra này, bạn đã sẵn sàng cho S20 Dãy số và chuỗi.
