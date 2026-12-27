---
title: Cách dùng cuốn sách này
source: content/A3-groups/00-front/01-a3-how-to-use.md
source_hash: "39722520"
translator: agent
reviewed_by: ""
---

Một hình vuông có tám phép đối xứng: bốn phép quay và bốn phép phản xạ. Thực hiện một phép đối xứng rồi một phép khác, và kết quả lại là một trong tám phép đó. Khối Rubik có hơn $4 \times 10^{19}$ vị trí, và mọi vị trí đều đến từ vị trí ban đầu bằng một dãy các lần xoay. Các số $1, 2, \dots, 12$ trên mặt đồng hồ cộng với nhau theo quy tắc $7 + 8 = 3$. Cả ba đều là nhóm. Cuốn sách này dạy bạn làm việc với nhóm, tách một nhóm hữu hạn thành các mảnh mà bạn gọi được tên, và quyết định những nhóm nào có một cấp cho trước. Chương cuối của sách liệt kê mọi nhóm có nhiều nhất 15 phần tử và chứng minh rằng danh sách đó là đầy đủ. @fig:a3-chapter-graph cho thấy năm phần của cuốn sách và cách chúng phụ thuộc vào nhau.

::: figure fig:a3-chapter-graph {fig=a3-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này trong năm phần, với tiêu đề ngắn. Mọi phần đều dùng Phần I, nên Phần I được vẽ như một dải nằm dưới các phần khác. Một mũi tên từ một phần đến một phần khác nói rằng một chương của phần thứ hai dùng một chương của phần thứ nhất. Phần II được Phần III, IV và V dùng, và Phần V cũng dùng Phần III.
:::

## Vì sao nên đọc

Một nhóm đo tính đối xứng: của một hình, của một tinh thể, của một phương trình, của một trò chơi đố. Cùng một vài ý tưởng giải thích vì sao trò chơi 15 ô có những vị trí mà bạn không thể đạt tới, và vì sao các số nguyên modulo $n$ hành xử như vậy. Chúng cũng giải thích vì sao một đa thức bậc 5 có thể có những nghiệm mà không công thức căn thức nào cho được. Mọi cuốn sách đại số về sau đều bắt đầu từ đây, và các cuốn sách hình học và tôpô nghiên cứu tính đối xứng cũng vậy.

Học xong cuốn sách, bạn có thể:

- làm việc với các nhóm cho dưới dạng phép đối xứng, hoán vị, ma trận, bằng bảng và bằng phần tử sinh và quan hệ, và quyết định hai nhóm nhỏ có đẳng cấu hay không;
- dùng nhóm con và lớp kề, định lý Lagrange, nhóm con chuẩn tắc, nhóm thương và ba định lý đẳng cấu;
- đếm bằng tác động nhóm: quỹ đạo và nhóm con ổn định, phương trình lớp và bổ đề Burnside;
- chứng minh và dùng ba định lý Sylow;
- tính toán với hoán vị, chứng minh rằng nhóm thay phiên $A_n$ là nhóm đơn với $n \ge 5$, và tính cấp của một nhóm hoán vị từ các phần tử sinh của nó, kể cả nhóm của khối Rubik;
- xây dựng nhóm dưới dạng tích trực tiếp và tích nửa trực tiếp, và phân loại các nhóm abel hữu hạn sinh;
- tách một nhóm hữu hạn thành các mảnh đơn, và quyết định nó có giải được hay lũy linh không;
- đọc một trình bày bằng phần tử sinh và quan hệ của một nhóm, và tìm cấp của nhóm từ đó bằng phép liệt kê lớp kề;
- liệt kê 28 nhóm có cấp nhiều nhất 15, và chứng minh rằng danh sách đó là đầy đủ.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ hai đại học đã học xong F1 Chứng minh và A1 Đại số tuyến tính. Sách cũng dành cho người lớn tự học và muốn có phần lý thuyết nhóm mà phần còn lại của toán học dùng đến. Đây là cuốn sách đại số đầu tiên của năm thứ hai. A4 Vành, A5 Lý thuyết Galois, G2 Hình học cổ điển và D8 Tổ hợp cộng tính bắt đầu từ nó.

Bạn cần toàn bộ F1: chứng minh, tập hợp và hàm số, quan hệ tương đương và tập thương, quy nạp, tính chia hết và đồng dư. Bạn cần Chương 2 đến 7 và 10 của A1: ma trận và tích của chúng, không gian con, cơ sở, ánh xạ tuyến tính cùng với hạt nhân và ảnh, định thức, dấu của một hoán vị và ma trận trực giao. Nhiều người đọc cũng đã đọc D1 Toán rời rạc và A2 Đại số tuyến tính nâng cao. Cuốn sách này không cần đến chúng, nhưng có nói chỗ nào chúng gặp nhau. Hãy làm bài kiểm tra @sec:a3-are-you-ready trước. Bài này mất khoảng 40 phút. Mỗi đáp án nêu tên mục của F1 hay A1 dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một bài toán mà chương giải quyết.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn trước mà chương dùng đến.
4. Các mục. Mỗi mục bắt đầu bằng một hình vẽ hay một ví dụ nhỏ có số, rồi đưa ra định nghĩa, định lý với chứng minh đầy đủ, và thêm ví dụ. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Thuật toán. Một số mục đưa ra một thuật toán, cùng một chương trình viết bằng ngôn ngữ Go. Các chương trình nằm trong thư mục `examples/A3` của mã nguồn cuốn sách, cùng các phép thử kiểm tra chúng. Chúng tính toán với hoán vị, tìm nhóm con, đếm quỹ đạo, tìm cấp của một nhóm hoán vị, tính dạng Smith của một ma trận nguyên và liệt kê lớp kề.
6. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
7. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
8. Một bản tóm tắt.
9. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, một số lấy từ các bài báo nghiên cứu và các cuốn sách kinh điển. Mỗi bài tập có lời giải hoặc gợi ý ở cuối chương của nó.

Sau nhiều phát biểu của cuốn sách này có một khung mang tên “Trong Lean”. Khung này cho biết tên của phát biểu trong Lean và phát biểu đó theo cách Lean đọc, và bạn có thể bỏ qua nó. Nhiều định lý của sách cũng được chứng minh trong Lean, một chương trình máy tính kiểm tra từng bước của một chứng minh, trong thư viện Lean của bộ sách. F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6.

## Cách đọc

Chứng minh là nội dung chính của cuốn sách này. Hãy đọc mỗi chứng minh với một cây bút chì. Trước khi đọc một chứng minh, hãy thử tự tìm ý tưởng trong vài phút. Sau khi đọc, hãy gấp sách lại và viết lại chứng minh bằng lời của chính bạn.

Hãy thử mỗi định nghĩa trên các nhóm nhỏ. Các phép đối xứng của một tam giác và của một hình vuông, các số nguyên modulo 12 và các hoán vị của bốn đồ vật cho thấy phần lớn các ý tưởng của cuốn sách. Hãy viết ra bảng của chúng, vẽ hình của chúng, và kiểm tra mỗi định lý mới trên chúng trước khi bạn đọc chứng minh của nó.

Một máy tính có ích để kiểm tra các phép tính với các nhóm lớn, và các chương trình Go của cuốn sách làm được phần lớn các phép tính đó. Hãy làm các trường hợp nhỏ bằng tay trước.

## Ký hiệu

Tích của hai phần tử $g$ và $h$ của một nhóm được viết là $gh$, và phần tử đơn vị là $e$. Với các nhóm số và nhóm ma trận, phần tử đơn vị là $1$ hay $I$, và với các nhóm abel viết theo phép $+$, nó là $0$. Các số nguyên modulo $n$ với phép cộng là nhóm $\mathbb{Z}/n\mathbb{Z}$, viết gọn là $\mathbb{Z}/n$. F1 viết $\mathbb{Z}_n$ cho cùng tập đó. $C_n$ là một nhóm cyclic cấp $n$ viết theo phép nhân. $D_n$ là nhóm gồm $2n$ phép đối xứng của một đa giác đều $n$ cạnh. Một số sách viết $D_{2n}$ cho nhóm này, với cấp ở chỉ số. $S_n$ là nhóm mọi hoán vị của $\{1, \dots, n\}$, và $A_n$ là nhóm con các hoán vị chẵn của nó. $Q_8$ là nhóm quaternion, và $V_4$ là nhóm bốn Klein.

Hoán vị là hàm số, nên một tích các hoán vị tác động từ phải sang trái: $\sigma\tau$ có nghĩa là trước hết $\tau$, rồi đến $\sigma$, như với hàm hợp $f \circ g$ trong F1. Một số sách và chương trình máy tính dùng thứ tự ngược lại, và Chương 1 chỉ ra cách chuyển đổi. Một tham chiếu như “F1, Mục 9.5” chỉ đến một mục của F1.

## Năm phần

Phần I, Chương 1 đến 3, đưa ra ngôn ngữ: nhóm và các ví dụ của nhóm, nhóm con và lớp kề với định lý Lagrange, và đồng cấu, nhóm con chuẩn tắc và nhóm thương với các định lý đẳng cấu. Phần II, Chương 4 đến 6, cho một nhóm tác động lên một tập. Phần này đếm quỹ đạo, chứng minh phương trình lớp và các định lý Sylow, và nghiên cứu nhóm đối xứng, nhóm thay phiên và các trò chơi đố mà chúng mô hình hóa. Phần III, Chương 7 và 8, xây dựng các nhóm mới dưới dạng tích trực tiếp và tích nửa trực tiếp, và phân loại các nhóm abel hữu hạn sinh bằng dạng Smith của một ma trận nguyên. Phần IV, Chương 9 và 10, tách một nhóm thành các mảnh đơn và hỏi nhóm nào giải được và nhóm nào lũy linh. Phần V, Chương 11 và 12, cho nhóm bằng phần tử sinh và quan hệ, và kết thúc bằng phân loại các nhóm có cấp nhiều nhất 15.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn, và mỗi lộ trình dẫn tới một nhóm các cuốn sách về sau.

- Lộ trình lõi, cho một học kỳ: Chương 1 đến 5, Mục 6.1 đến 6.3 và 6.6, Mục 7.1 đến 7.3, và Chương 8.
- Lộ trình tới A4 Vành: Chương 1 đến 3, Mục 7.1 và Chương 8.
- Lộ trình tới A5 Lý thuyết Galois: Chương 1 đến 6, 9 và 10.
- Lộ trình tới G2 Hình học cổ điển: Chương 1 đến 4, Mục 6.1 đến 6.3, và Chương 7.
- Lộ trình tính toán: Chương 1, 2 và 4, Mục 6.7, Mục 8.3 và 8.4, Mục 11.4 và Chương 12, với các chương trình Go.
- Lộ trình đếm: Chương 1, 2 và 4, Mục 6.1 và 6.2, và Mục 8.5.
