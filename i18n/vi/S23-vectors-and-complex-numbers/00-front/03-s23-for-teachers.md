---
title: Đôi lời gửi thầy cô
source: content/S23-vectors-and-complex-numbers/00-front/03-s23-for-teachers.md
source_hash: "8ff6980c"
translator: agent
reviewed_by: ""
---

Cuốn sách này dành cho học sinh hai năm cuối bậc phổ thông. Sách dựa vào phần lượng giác của S19 và phần dãy số và quy nạp của S20, và chuẩn bị cho S24 *Tiền giải tích* cùng những môn học đầu tiên ở đại học về đại số tuyến tính, hình học và giải tích. Học sinh tự đọc phần lý thuyết. Các chứng minh được trình bày đầy đủ, và bài tập đi từ áp dụng trực tiếp đến những bài toán khó.

## Sách dạy những gì

Cuốn sách xây dựng hai ý tưởng. Vectơ là một đại lượng có độ lớn và hướng, và ta cộng các vectơ bằng cách đặt các mũi tên nối đuôi nhau. Số phức là một điểm của mặt phẳng, và ta cộng số phức như cộng vectơ, ngoài ra còn nhân được chúng. Các chương 1 đến 5 xây dựng vectơ từ các phép dời trong mặt phẳng, rồi cho vectơ tọa độ, tích vô hướng, và phương trình của đường thẳng và mặt phẳng. Các chương 6 đến 11 xây dựng số phức từ phương trình $i^2 = -1$, đặt số phức vào mặt phẳng, và chỉ ra rằng một phép nhân vừa quay vừa co giãn. Công thức de Moivre và các căn của đơn vị suy ra từ hình ảnh này.

Hai kết quả mang nhiều trọng lượng nhất. Kết quả thứ nhất là công thức $\mathbf{u} \cdot \mathbf{v} = \lVert \mathbf{u} \rVert \, \lVert \mathbf{v} \rVert \cos\theta$ ở Chương 3. Công thức này nối đại số của tọa độ với hình học của độ dài và góc, và sách chứng minh nó từ định lý côsin. Kết quả thứ hai là quy tắc ở Chương 8: các môđun nhân với nhau và các acgumen cộng với nhau. Sách chứng minh quy tắc này từ các công thức cộng của S19. Chương 11 phát biểu định lý cơ bản của đại số và trình bày lập luận về số vòng quấn bằng hình vẽ. Chứng minh đầy đủ của định lý cần những tính chất của hàm số liên tục mà các cuốn sách sau chứng minh, và phần lý thuyết có ghi rõ chỗ nào cần đến chúng.

## Bốn khó khăn thường gặp

### Nhầm vectơ với điểm

Học sinh viết $A = (1, 2)$ và $\overrightarrow{AB} = (3, -4)$, rồi cộng các điểm như thể chúng là vectơ, hoặc nói rằng một vectơ “bắt đầu ở $A$”. Sách giữ hai khái niệm này tách biệt: một điểm có một vị trí, còn một vectơ là một phép dời mà ta có thể thực hiện từ bất kỳ điểm nào. Vectơ vị trí $\overrightarrow{OA}$ gắn một điểm với một vectơ, và sách luôn ghi gốc tọa độ $O$ trong ký hiệu đó. Thầy cô hãy yêu cầu học sinh nói rõ mỗi ký hiệu là một điểm hay một vectơ.

### Coi tích vô hướng là một vectơ

Tích vô hướng của hai vectơ là một số. Học sinh gặp tích vô hướng sau tổng và tích của vectơ với một số thường viết $\mathbf{u} \cdot \mathbf{v} = (u_1 v_1, u_2 v_2)$, hoặc tính $(\mathbf{u} \cdot \mathbf{v})\,\mathbf{w}$ và $\mathbf{u}\,(\mathbf{v} \cdot \mathbf{w})$ như thể hai biểu thức này bằng nhau. Chương 3 bắt đầu từ công trong vật lý, nơi kết quả là một số không có hướng. Một thói quen có ích là nói to loại của mỗi biểu thức: vectơ, hay số.

### Tính $\sqrt{-4} \cdot \sqrt{-9}$ thành $\sqrt{36}$

Quy tắc $\sqrt{a}\sqrt{b} = \sqrt{ab}$ đúng khi $a, b \ge 0$ và sai với các số âm: $\sqrt{-4} \cdot \sqrt{-9} = 2i \cdot 3i = -6$. Học sinh đã học quy tắc này như một luật của đại số thì áp dụng nó ở mọi nơi. Chương 6 định nghĩa $\sqrt{-a}$ là $i\sqrt{a}$ với $a > 0$ và có một khung “Lỗi hay gặp” về lỗi này. Thầy cô hãy yêu cầu học sinh trước hết viết mỗi căn bậc hai của một số âm thành một bội của $i$.

### Khoảng giá trị của acgumen

Acgumen chính trong sách này nằm trong $(-\pi, \pi]$, giống như trong Mathlib và trong hầu hết máy tính cầm tay. Một số sách giáo khoa dùng $[0, 2\pi)$, và học sinh đã học khoảng kia sẽ cho đáp án khác. Lỗi thứ hai là lấy góc $\arctan\frac{b}{a}$ ở sai góc phần tư: acgumen của $-1 - i$ là $-\frac{3\pi}{4}$, chứ không phải $\frac{\pi}{4}$. Lỗi thứ ba là tin rằng $\arg(zw) = \arg z + \arg w$ luôn đúng với acgumen chính. Chương 8 có một khung “Lỗi hay gặp” và bài tập cho cả ba lỗi. Thầy cô hãy yêu cầu học sinh vẽ điểm trước khi gọi tên acgumen của nó.

## Cách dùng sách trong một khóa học

- Có thể dạy hai nửa của sách theo thứ tự nào cũng được, hoặc dạy song song, vì Chương 6 không dùng các chương 1 đến 5. Chương 7 cần cả hai nửa.
- Trong một khóa học ngắn, có thể rút gọn Chương 5 về không gian và Chương 11 về định lý cơ bản. Bài kiểm tra cuối sách chỉ có một câu về mỗi chương này.
- Các bài tập bốn sao và các dự án “Cùng thảo luận” hợp với học sinh khá giỏi và các câu lạc bộ toán. Nhiều bài trong số đó lấy từ Coxeter và Greitzer [@coxeter1967] và từ Andreescu và Andrica [@andreescu2005].
- Các khung “Trong Lean” ghi tên của mỗi định lý trong thư viện Lean của bộ sách. Học sinh biết một chút lập trình có thể đọc các phát biểu, và không cần đọc các chứng minh.

## Các nguồn tham khảo

Cách tiếp cận vectơ qua tọa độ theo Gelfand, Glagoleva và Kirillov [@gelfand1990]. Phần trình bày về số phức, và nhiều bài toán, theo Andreescu và Andrica [@andreescu2005]. Rusczyk [@rusczyk2009] trình bày cùng các chủ đề cho học sinh giỏi, với nhiều bài toán hơn. Stillwell [@stillwell2010] và Crowe [@crowe1967] kể lại lịch sử: số phức ra đời từ phương trình bậc ba như thế nào, và vectơ phát triển từ số phức ra sao trong thế kỷ mười chín.
