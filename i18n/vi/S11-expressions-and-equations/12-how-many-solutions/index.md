---
title: Vô nghiệm, một nghiệm, mọi số đều là nghiệm
source: content/S11-expressions-and-equations/12-how-many-solutions/index.md
source_hash: "73d8cbcc"
translator: agent
reviewed_by: ""
---

Ba tấm thẻ, mỗi thẻ giấu một số. Thẻ A nói: “Nhân đôi số của tôi rồi cộng 3, bạn được 5.” Thẻ B nói: “Nhân đôi số của tôi rồi cộng 3. Bạn được cùng kết quả như khi nhân đôi nó rồi cộng 5.” Thẻ C nói: “Cộng 3 vào số của tôi rồi nhân đôi kết quả. Bạn được cùng kết quả như khi nhân đôi nó rồi cộng 6.” Mỗi thẻ giấu số nào? @fig:how-opening đặt ba câu đố lên ba cái cân đĩa. Cân thứ nhất thăng bằng với đúng một khối lượng của cái hộp. Cân thứ hai không bao giờ thăng bằng. Cân thứ ba thăng bằng với mọi khối lượng.

::: figure fig:how-opening {fig=s11-how-opening width=0.9}
Ba phương trình dưới dạng cân đĩa. (a) $2x + 3 = 5$ thăng bằng khi $x = 1$. (b) $2x + 3 = 2x + 5$ luôn nghiêng về bên phải, vì đĩa bên phải có nhiều hơn hai đơn vị. (c) $2(x + 3) = 2x + 6$ có những thứ như nhau ở cả hai đĩa, nên thăng bằng với mọi $x$.
:::

Vậy thẻ A giấu số 1. Thẻ B không giấu số nào cả, còn thẻ C có thể giấu bất kỳ số nào. Trong chương này, bạn học cách phân biệt ba trường hợp đó với mọi phương trình bậc nhất, trước khi giải và sau khi giải. Bạn cũng học xem những bước giải nào có thể làm mất một nghiệm hoặc thêm một nghiệm mới.

::: note {for=teachers}
Chương này tập hợp ba loại phương trình bậc nhất: có một nghiệm, vô nghiệm và mọi số đều là nghiệm. Chương chứng minh rằng $ax = b$ có đúng ba trường hợp này, và chỉ ra những bước làm thay đổi tập nghiệm. Mục cuối đưa một chữ vào ngay trong câu hỏi. Hãy để ý bốn lỗi hay gặp. Người học được $0 = 2$ ở cuối lời giải và viết $x = 0$ hoặc “em làm sai rồi”. Người học được $0 = 0$ và viết $x = 0$. Người học chia hai vế cho $x$ và làm mất nghiệm $0$. Người học bình phương hai vế và giữ lại một đáp số không thỏa mãn phương trình ban đầu. Hãy yêu cầu người học nói tập nghiệm bằng lời ở cuối mỗi lời giải. Wu [@wu2020] giải thích cẩn thận giải một phương trình nghĩa là gì.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- cho biết một phương trình bậc nhất có một nghiệm, vô nghiệm hay mọi số đều là nghiệm;
- chứng minh một phương trình là một hằng đẳng thức bằng cách chỉ ra hai vế của nó là hai biểu thức tương đương;
- đưa một phương trình bậc nhất về dạng $ax = b$ và đọc tập nghiệm từ $a$ và $b$;
- tìm những bước làm mất nghiệm hoặc thêm nghiệm, và thử lại đáp số để phát hiện chúng;
- với một phương trình có tham số, tìm các giá trị của tham số ứng với mỗi trường hợp.

## Trước khi bắt đầu

Bạn cần các từ [[equation|phương trình]], [[solution|nghiệm]] và [[solution-set|tập nghiệm]], cùng với tập rỗng $\{\ \}$ từ Chương 5. Bạn cần [[equivalent-expressions|biểu thức tương đương]] từ Chương 4 và [[equivalent-equations|phương trình tương đương]] với hai phép biến đổi giữ nguyên tập nghiệm. Bạn cần biết [[expand|khai triển]] dấu ngoặc, thu gọn các [[like-terms|hạng tử đồng dạng]], và giải một [[linear-equation|phương trình bậc nhất]] có ẩn ở cả hai vế.
