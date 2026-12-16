---
title: Đôi lời với thầy cô và cha mẹ
source: content/S19-trigonometry/00-front/03-s19-for-teachers.md
source_hash: "9d3c0574"
translator: agent
reviewed_by: ""
---

Cuốn sách này dành cho học sinh năm học thứ mười và thứ mười một, khoảng 15 đến 17 tuổi. Nó đi sau S16 và S17. Học sinh đã chứng minh được các mệnh đề về tam giác đồng dạng và dùng được định lý Pythagore, và các em biết dịch chuyển, kéo giãn và lấy đối xứng đồ thị của một hàm số. Các em chưa gặp một góc là đầu vào của một hàm số.

## Cuốn sách dạy những gì

Cuốn sách bắt đầu trong tam giác vuông và kết thúc với các hàm số trên toàn bộ tập số thực. Chương 1 và 2 định nghĩa sin, côsin và tang của một góc nhọn là các tỉ số giữa các cạnh, và chứng minh rằng các tỉ số đó chỉ phụ thuộc vào góc. Chương 3 và 4 dùng chúng để đo chiều cao và khoảng cách, và để giải mọi tam giác bằng định lý sin và định lý côsin. Chương 5 đến 7 mở rộng các định nghĩa cho mọi góc nhờ đường tròn đơn vị, đưa vào radian, và vẽ các đồ thị dạng sóng. Chương 8 đến 10 chứng minh các đẳng thức lượng giác, với công thức cộng ở vị trí trung tâm. Chương 11 và 12 cho các hàm số chạy theo chiều ngược lại và giải phương trình.

Khi học xong cuốn sách, học sinh giải được mọi tam giác khi biết ba yếu tố xác định nó. Học sinh cũng chứng minh được công thức cộng cho sin và côsin, và tìm được mọi nghiệm của các phương trình lượng giác cơ bản.

## Chứng minh ở trình độ này

Mỗi mệnh đề trong sách đều có chứng minh đầy đủ. Các chứng minh trong bốn chương đầu dùng tam giác đồng dạng, diện tích và định lý Pythagore. Từ Chương 5 trở đi, điểm $(\cos\theta, \sin\theta)$ trên đường tròn đơn vị gánh các chứng minh, và công thức khoảng cách của S16 biến một mệnh đề về góc thành một phép tính. Chứng minh công thức cộng ở Chương 9 là đỉnh cao của cuốn sách. Nó chỉ dùng một ý: phép quay quanh tâm không làm thay đổi độ dài của một dây cung.

Cuốn sách không dùng giải tích. Bất đẳng thức $\sin x < x < \tan x$ với $0 < x < \frac{\pi}{2}$ được chứng minh bằng diện tích ở Chương 6, và phần ghi chú nhắc tới giới hạn $\frac{\sin x}{x} \to 1$ như một chủ đề cho các cuốn sách sau.

## Bốn khó khăn thường gặp

### Độ và radian trên máy tính cầm tay

Máy tính để sai chế độ cho một giá trị sai mà không có cảnh báo nào: ở chế độ radian, bấm $\sin$ rồi 30 cho kết quả khoảng $-0.988$. Học sinh gặp lỗi này một lần ở Chương 1 rồi quên mất. Hãy yêu cầu các em kiểm tra chế độ bằng một giá trị đã biết, chẳng hạn $\sin 30^\circ = \frac{1}{2}$ hoặc $\sin \frac{\pi}{2} = 1$, vào đầu mỗi tiết học. Từ Chương 6 trở đi, một góc không có ký hiệu độ được đo bằng radian.

### Viết $\sin(a + b)$ thành $\sin a + \sin b$

Đây là lỗi của S15 và S17 dưới một dạng mới: học sinh “phá” mọi dấu ngoặc. Một ví dụ là đủ để loại bỏ nó: $\sin(30^\circ + 60^\circ) = \sin 90^\circ = 1$, nhưng $\sin 30^\circ + \sin 60^\circ = \frac{1 + \sqrt{3}}{2} \approx 1.37$. Chương 9 bắt đầu từ ví dụ này. Hãy yêu cầu học sinh thử mọi công thức mới với hai góc mà các em biết giá trị.

### Đọc $\sin^{-1} x$ thành $\frac{1}{\sin x}$

Số mũ trong $\sin^2 x$ nghĩa là bình phương, nên học sinh nghĩ số mũ $-1$ nghĩa là nghịch đảo. Trong cuốn sách này, hàm số ngược được viết là $\arcsin x$, và ký hiệu $\sin^{-1} x$ chỉ xuất hiện ở Chương 11, như nhãn trên các phím của máy tính. Giống như trong S17, hàm số ngược hoàn tác hàm số, còn nghịch đảo là một hàm số mới. Hãy kiểm tra bằng một con số: $\arcsin 1 = \frac{\pi}{2}$, nhưng $\frac{1}{\sin 1} \approx 1.19$.

### Mất nghiệm ngoài chu kỳ đầu tiên, và hai tam giác của trường hợp c.c.g

Máy tính cho một góc với mỗi giá trị của sin. Một phương trình như $\sin x = \frac{1}{2}$ có vô số nghiệm, và hai trong số đó nằm giữa $0$ và $2\pi$. Chương 12 yêu cầu vẽ phác đồ thị và đường thẳng $y = \frac{1}{2}$ trước mọi phép tính, để học sinh thấy trước sẽ có bao nhiêu nghiệm. Lỗi tương tự xuất hiện ở Chương 4: hai cạnh và một góc đối diện với một trong hai cạnh đó có thể cho hai tam giác, vì hai góc nằm giữa $0^\circ$ và $180^\circ$ có cùng giá trị sin. Hãy yêu cầu học sinh vẽ hai tam giác bằng compa trước khi tính.

## Cách dùng cuốn sách trên lớp

Mỗi chương có bốn hoặc năm mục, mỗi mục vừa với hai hoặc ba tiết học. Các câu hỏi “Tự kiểm tra” ở cuối mỗi mục là phần khởi động ngắn cho tiết học sau. Các bài tập một sao và hai sao là bài luyện tập cho mọi học sinh. Các bài ba sao hợp với một nhóm cùng làm việc. Các câu hỏi “Cùng trao đổi” ở cuối mỗi chương dành cho thảo luận theo cặp hoặc cả lớp, và mỗi chương kết thúc bằng một dự án nhỏ mà học sinh có thể trình bày cho người khác.

Chương 3 là nơi tốt để làm việc ngoài lớp học. Một thước đo góc dán vào một cây thước có treo một sợi chỉ là đủ để đo góc nâng, và một tòa nhà của trường hoặc một cái cây cho một chiều cao để kiểm tra lại bằng thước dây.
