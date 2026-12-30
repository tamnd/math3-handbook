---
title: "Cách dùng cuốn sách này"
source: content/F8-model-theory/00-front/01-f8-how-to-use.md
source_hash: "c11cad79"
translator: agent
reviewed_by: ""
---

Hãy viết ra các tiên đề của một không gian vectơ khác không trên $\mathbb{Q}$. Có bao nhiêu không gian đếm được như vậy, nếu ta coi các không gian đẳng cấu là một? Một không gian được xác định bởi số chiều của nó, và số chiều có thể là 1, 2, 3 và cứ thế, hoặc vô hạn đếm được. Vậy có vô hạn không gian. Bây giờ hãy hỏi về các không gian có nhiều phần tử bằng $\mathbb{R}$. Một cơ sở của một không gian như vậy cũng có nhiều phần tử bằng $\mathbb{R}$, nên có đúng một không gian.

Hãy đặt hai câu hỏi ấy cho các thứ tự tuyến tính trù mật không có điểm đầu mút. Hai câu trả lời đổi chỗ cho nhau. Cantor đã chứng minh rằng $(\mathbb{Q}, <)$ là thứ tự đếm được duy nhất. Trong số các thứ tự có nhiều phần tử bằng $\mathbb{R}$, có vô hạn thứ tự đôi một không đẳng cấu. Với một tập không có cấu trúc nào, cả hai câu trả lời đều là 1. Trong các ví dụ này, câu trả lời giống nhau với mọi cỡ không đếm được: hoặc mỗi cỡ như vậy có một mô hình, hoặc mỗi cỡ có nhiều mô hình. Năm 1954, Łoś hỏi điều này có luôn đúng hay không. Một danh sách tiên đề có thể có một mô hình ở một cỡ không đếm được và hai mô hình ở cỡ tiếp theo hay không?

Năm 1965, Morley chứng minh rằng không thể như vậy, nếu ngôn ngữ đếm được và các tiên đề quyết định mỗi câu. Không có gì trong câu hỏi nhắc tới một số chiều. Vậy mà chứng minh cho thấy rằng mỗi lý thuyết có một mô hình ở một cỡ không đếm được đều giấu một số chiều. Trong mỗi mô hình của nó có một tập giống như một đường thẳng. Các điểm của đường thẳng ấy có thể độc lập, và một cơ sở của nó xác định mô hình, như một cơ sở xác định một không gian vectơ. Định lý này là cột mốc của cuốn sách. @fig:f8-chapter-graph cho thấy mười ba chương và con đường tới đó.

::: figure fig:f8-chapter-graph {fig=f8-front-chapter-graph width=0.95}
Mười ba chương của cuốn sách này, với tên ngắn, trong các khung của năm phần. Chương 11, được tô nền, chứa cột mốc. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Một chương cũng có thể dùng các chương mà từ đó có một đường đi theo các mũi tên tới nó. Hình chỉ vẽ các mũi tên mà không dãy mũi tên nào khác cho được. Một chương thường chỉ cần vài mục của một chương trước, và các lộ trình đọc dưới đây có tính đến điều này.
:::

## Vì sao nên đọc

Một khóa học logic nhìn vào một công thức và hỏi nó có đúng hay không, hoặc nó có một chứng minh hay không. Cuốn sách này nhìn vào mọi mô hình của một lý thuyết cùng một lúc. Nó hỏi các mô hình có thể có những phần tử nào, một công thức có thể cắt ra những tập nào trong chúng, và có bao nhiêu mô hình. Các câu hỏi này thuộc về logic, nhưng câu trả lời thường là các định lý của đại số, hình học và tổ hợp.

Đây là ba ví dụ. Hãy lấy một câu về phép cộng và phép nhân. Nếu câu này đúng trong $\mathbb{C}$, thì nó đúng trong mỗi trường đóng đại số có đặc số $p$, với mọi số nguyên tố $p$ trừ một số hữu hạn. Chương 5 chứng minh điều đó, và dùng các trường hữu hạn để chứng minh một định lý về các ánh xạ của $\mathbb{C}^n$. Một đa thức nhiều biến với hệ số thực mà không nhận giá trị âm tại điểm nào là một tổng các bình phương của các thương của các đa thức. Đó là bài toán thứ mười bảy của Hilbert, và ở Chương 6 một lập luận ngắn với các mô hình giải được nó. Ví dụ thứ ba nói về các đồ thị hữu hạn. Trong ít nhất 99.8 phần trăm các đồ thị trên các đỉnh từ 1 đến 50, hai đỉnh bất kỳ có một đỉnh kề chung. Chương 9 chứng minh rằng mỗi câu bậc nhất về đồ thị đúng trong hầu hết các đồ thị hữu hạn lớn hoặc trong hầu như không đồ thị nào, và một đồ thị vô hạn quyết định trường hợp nào xảy ra.

Khi học xong cuốn sách, bạn có thể:

- dùng tính compact để đi từ các mảnh hữu hạn tới một đối tượng vô hạn, và để tìm một mô hình có một phần tử mà bạn muốn;
- chứng minh tính chất khử lượng từ của một lý thuyết bằng một tiêu chuẩn, và đọc từ đó những tập nào là định nghĩa được;
- chuyển một phát biểu giữa $\mathbb{C}$ và các trường có đặc số lớn, và giữa $\mathbb{R}$ và mọi trường đóng thực;
- dùng một thuật toán để quyết định một câu về các số thực, hoặc về các số nguyên với phép cộng, có đúng hay không;
- mô tả các phần tử mà một mô hình có thể có bằng kiểu của chúng, thực hiện các kiểu trong một mô hình lớn, và bỏ qua chúng trong một mô hình nhỏ;
- đếm các mô hình đếm được của một lý thuyết trong các ví dụ chuẩn, và giải thích vì sao số đó không bao giờ là hai;
- dựng một cấu trúc vô hạn từ các mảnh hữu hạn của nó;
- tính hạng Morley của một tập định nghĩa được, và chứng minh rằng một trường vô hạn trong đó mỗi công thức có một hạng là trường đóng đại số;
- chứng minh định lý Morley với mọi bước của nó;
- nhận ra một công thức ổn định, và giải thích tính độc lập trên một mô hình nghĩa là gì;
- cắt một tập định nghĩa được trong một cấu trúc o-cực tiểu thành các ô, và tìm số chiều cùng đặc trưng Euler của nó.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ nhất cao học đã học xong F2 Logic, F3 Lý thuyết tập hợp và A5 Lý thuyết Galois. Người lớn tự học ở nhà cũng dùng được sách, vì mỗi bài tập có lời giải hoặc gợi ý. Hai cuốn sách sau bắt đầu từ cuốn này: F18 Tính o-cực tiểu và hình học Diophantus, và F19 Tính ổn định và tân ổn định.

Bạn cần những phần sau của các cuốn sách trước.

- Từ F2: ngôn ngữ, cấu trúc và chân lý ở Chương 5, và tính compact, siêu tích và cấu trúc con sơ cấp ở Chương 8. Chương 9 của F2 có các lý thuyết đầy đủ, tiêu chuẩn Vaught và phép khử lượng từ đầu tiên. Chương 7 và 9 của cuốn sách này còn dùng các đại số Boole ở Mục 2.3 đến 2.5 của F2. Chương 8 dùng cách dựng một mô hình từ các nhân chứng ở Chương 7 của F2, và Chương 10 dùng bổ đề König ở Mục 4.6 của F2. Mục 4.6 của cuốn sách này cần số học Presburger ở Mục 10.6 của F2, và Mục 8.9 cần số học Peano và các định lý bất toàn ở Chương 10 và 11 của F2.
- Từ F3: tổng, tích và lũy thừa của các bản số ở Chương 6, và bổ đề Zorn ở Mục 7.3. Độ đồng cuối nằm ở Mục 8.1 đến 8.3, siêu lọc ở Mục 9.1 đến 9.3, và đệ quy trên các số thứ tự ở Mục 4.3.
- Từ A5: các mở rộng và bậc của chúng ở Chương 1, đa thức đối xứng ở Mục 2.7, trường hữu hạn ở Chương 5, và bao đóng đại số cùng bậc siêu việt ở Chương 11. Chương 6 và 10 còn dùng lý thuyết Galois ở Chương 4 và 6 của A5, và Mục 10.9 dùng Mục 8.4 của A5.
- Từ các cuốn sách mà ba cuốn này cần: trường có thứ tự, giới hạn và định lý giá trị trung gian ở N1, cơ sở của không gian vectơ ở A2, và các vành đa thức cùng iđêan ở A4. Từ A3, bạn cần các định lý Sylow và các nhóm Abel hữu hạn sinh.

Bạn không cần tôpô, xác suất hay hình học đại số. Cuốn sách không chứng minh lại định lý đầy đủ, định lý compact hay định lý Łoś. Nó nhắc lại các định lý ấy nói gì và nêu tên mục của F2 chứng minh chúng. Hãy làm bài kiểm tra @sec:f8-are-you-ready trước. Bài này mất khoảng 60 phút. Mỗi đáp án nêu tên mục dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một câu hỏi nhỏ và cụ thể: hai thứ tự, một đồ thị, một đa thức hay một bảng. Câu hỏi trở lại khi đã có định lý trả lời nó.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn sách trước mà chương dùng đến.
4. Các mục. Mỗi khái niệm mới được chỉ ra ngay trên cùng vài ví dụ. Sau đó là các định lý với chứng minh đầy đủ, và thêm ví dụ. Một chứng minh dài bắt đầu bằng kế hoạch của nó, nói bằng lời. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Thuật toán. Các Chương 4, 5, 6, 8, 9 và 13 có các chương trình viết bằng ngôn ngữ Go. Chúng quyết định các câu, chiếu các tập, đếm các kiểu, dựng các đồ thị và đếm các ô. Chúng nằm trong thư mục `examples/F8` của mã nguồn cuốn sách, cùng các phép thử kiểm tra các số của chúng.
6. Lean. Lean là một chương trình máy tính kiểm tra từng bước của một chứng minh. Thư viện Mathlib của nó có ngôn ngữ bậc nhất, siêu tích, tính compact và tiêu chuẩn Vaught. Vào cuối năm 2026, nó chưa có hạng Morley và chưa có lý thuyết về sự rẽ nhánh. Phần ghi chú của nhiều chương nêu tên các phần của Mathlib ứng với chương đó. Sau một số phát biểu của cuốn sách này có một khung mang tên “Trong Lean”. Khung này cho biết tên của phát biểu trong Lean và phát biểu đó theo cách Lean đọc, và bạn có thể bỏ qua nó. Mỗi chương có nhiều nhất một bài tập trong Lean, và bạn có thể bỏ qua bài đó. F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
9. Một bản tóm tắt.
10. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, và phần lớn dẫn bạn đi qua một chứng minh. Mỗi bài tập có lời giải hoặc gợi ý ở cuối chương của nó.

Một số định lý được phát biểu mà không chứng minh, vì chứng minh của chúng cần cả một cuốn sách riêng. Định lý Shelah cho các ngôn ngữ không đếm được ở Mục 11.9 và định lý Wilkie về hàm mũ ở Mục 13.8 là các ví dụ. Văn bản đánh dấu từng định lý như vậy và nói nơi tìm chứng minh của nó, và không chứng minh nào của cuốn sách này dùng chúng.

Một số câu hỏi cũ của môn học này có những công trình mới trong khi cuốn sách được viết. Ở đây, một kết quả mới chỉ có dưới dạng bản thảo được gọi là một tuyên bố. Văn bản cho ngày tháng và đường liên kết của nó, và nói rằng chưa có người phản biện nào kiểm tra nó. Không định lý nào của cuốn sách này là một tuyên bố như vậy, và không chứng minh nào dùng một tuyên bố như vậy.

## Cách đọc

Hãy cầm bút chì, và thử mỗi khái niệm mới trên các ví dụ dưới đây trước khi đọc định lý đầu tiên về nó.

Ba thói quen sẽ có ích.

Thứ nhất, hãy hỏi những công thức nào được phép dùng. Một tập mà bạn nhìn thấy không phải lúc nào cũng là một tập mà một công thức định nghĩa được. Trong $(\mathbb{R}, <)$ không công thức nào định nghĩa tập các số nguyên. Trong trường $\mathbb{C}$ không công thức nào định nghĩa $\mathbb{R}$, còn trong trường $\mathbb{R}$ thì thứ tự định nghĩa được bằng câu “hiệu là một bình phương”.

Thứ hai, hãy hỏi một phần tử nằm ở đâu. Một mô tả như “lớn hơn mỗi số nguyên” có thể không có nghiệm trong một mô hình và có nghiệm trong một mô hình lớn hơn. Trước khi dùng một phần tử, hãy nói mô hình nào có nó.

Thứ ba, hãy đọc các giả thiết về lý thuyết và về ngôn ngữ. Một số định lý cần một ngôn ngữ đếm được, một số cần một lý thuyết đầy đủ, và một số cần các mô hình vô hạn. Mỗi phát biểu nói nó dùng những giả thiết nào trong số này, và các bài tập cho thấy điều gì hỏng khi thiếu chúng.

Một vài cấu trúc trở lại trong nhiều chương. Hãy thử mỗi định lý mới trên chúng.

- Một tập vô hạn hoàn toàn không có cấu trúc, nơi một công thức chỉ thấy những phần tử nào bằng nhau.
- Một không gian vectơ vô hạn trên một trường, nơi số chiều là số chiều của đại số tuyến tính.
- Thứ tự của các số hữu tỉ, nơi mỗi kiểu là một nhát cắt.
- Một trường đóng đại số, nơi các công thức nói về các phương trình đa thức.
- Trường các số thực với thứ tự của nó, từ Chương 6 trở đi.
- Đồ thị ngẫu nhiên, từ Chương 8 trở đi, chứa mỗi đồ thị hữu hạn.

## Ký hiệu

$\mathcal{L}$ là một ngôn ngữ, và $|\mathcal{L}|$ là số công thức của nó, ít nhất là $\aleph_0$. Các cấu trúc là $\mathfrak{M}$ và $\mathfrak{N}$, và miền của chúng là $M$ và $N$. F2 dùng các chữ $\mathfrak{A}$ và $A$ cho chúng. Trong cuốn sách này, $A$ và $B$ là các tập tham số, còn $a$, $b$, $c$ là các phần tử hoặc các bộ hữu hạn các phần tử. $T$ là một lý thuyết, tức là một tập câu.

$\mathfrak{M} \equiv \mathfrak{N}$ nói rằng cùng những câu đúng trong hai cấu trúc, và $\mathfrak{M} \preccurlyeq \mathfrak{N}$ nói rằng $\mathfrak{M}$ là một cấu trúc con sơ cấp của $\mathfrak{N}$. Tập mà $\varphi$ định nghĩa trong $\mathfrak{M}$ là $\varphi(\mathfrak{M})$. “Định nghĩa được” nghĩa là định nghĩa được với tham số. Nếu các tham số phải lấy từ một tập $A$, văn bản nói “trên $A$”.

$\operatorname{tp}(a/A)$ là kiểu của $a$ trên $A$, tức là tập mọi công thức với tham số lấy từ $A$ mà $a$ thỏa mãn. $S_n(A)$ là tập mọi kiểu đầy đủ trên $A$ theo $n$ biến. $\operatorname{acl}(A)$ là bao đóng đại số của $A$ trong một cấu trúc và $\operatorname{dcl}(A)$ là bao đóng định nghĩa được. $\operatorname{MR}$ là hạng Morley.

Các lý thuyết có tên ngắn là $\operatorname{DLO}$ cho các thứ tự tuyến tính trù mật không có điểm đầu mút, $\operatorname{ACF}$ cho các trường đóng đại số, $\operatorname{ACF}_p$ cho các trường đóng đại số có đặc số $p$, và $\operatorname{RCF}$ cho các trường đóng thực. “Đếm được” nghĩa là hữu hạn hoặc có cỡ $\aleph_0$. Một tham chiếu như “F2, Mục 8.3” chỉ tới một mục của F2.

## Năm phần

Phần I, Chương 1 đến 3, có các công cụ. Chương 1 so sánh các cấu trúc có cỡ khác nhau, và phát biểu cột mốc. Chương 2 tìm các mô hình bằng tính compact và nghiên cứu những lý thuyết nào có các tiên đề dạng đơn giản. Chương 3 dựng các mô hình dưới dạng siêu tích, trong đó có một trường giống như một trường hữu hạn có cỡ vô hạn.

Phần II, Chương 4 đến 6, tìm xem các công thức định nghĩa được gì. Chương 4 có tiêu chuẩn cho tính chất khử lượng từ và một thuật toán cho các số nguyên với phép cộng. Chương 5 bàn về các trường đóng đại số, và Chương 6 làm điều tương tự cho các số thực và chứng minh định lý Tarski.

Phần III, Chương 7 đến 9, nói về các kiểu và các mô hình đếm được. Chương 7 mô tả các phần tử có thể có bằng các kiểu và dựng các mô hình thực hiện nhiều kiểu. Chương 8 bỏ qua các kiểu, và đếm các mô hình đếm được. Chương 9 dựng các cấu trúc từ các mảnh hữu hạn và chứng minh luật 0-1 cho các đồ thị hữu hạn.

Phần IV, Chương 10 và 11, là con đường tới cột mốc. Chương 10 đo các tập định nghĩa được bằng một hạng và tìm ra các tập giống như một đường thẳng. Chương 11 chứng minh định lý Morley.

Phần V, Chương 12 và 13, bước vào hai thế giới nơi các công thức hành xử tốt. Chương 12 cấm các công thức sắp thứ tự một tập vô hạn, và tìm ra một khái niệm độc lập. Chương 13 cho phép một thứ tự, nhưng đòi mỗi tập con định nghĩa được của đường thẳng là một hợp hữu hạn của các điểm và các khoảng. Các cuốn sách dự kiến F18 và F19 đi tiếp từ đó.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn. Mỗi lộ trình chứa mọi mục mà các kết quả chính trong các mục của nó dùng đến, và chương trình của @fig:f8-chapter-graph kiểm tra điều này theo từng mục. Một số ví dụ, nhận xét và kết quả phụ nhắc tới một mục nằm ngoài lộ trình. Bạn có thể bỏ qua chúng.

- Lộ trình ngắn nhất tới cột mốc: Mục 1.1 đến 1.8, 2.1, 2.2, 2.8, 2.9, 4.1 đến 4.3 và 4.5. Tiếp theo là Mục 5.1 đến 5.3, 5.5, 7.1 đến 7.3, 7.5, 7.6, 8.1 đến 8.4, 10.1 đến 10.6 và 11.1 đến 11.8.
- Trường và đại số: Mục 1.1 đến 1.4, 1.6 đến 1.9, 3.1 đến 3.3, 3.5, 3.7 và 4.1 đến 4.3. Tiếp theo là Chương 5 và 6.
- Đồ thị và tổ hợp: Mục 1.1 đến 1.7, 2.1, 2.2, 2.8, 2.9, 3.1 đến 3.3, 3.5 và 3.7. Tiếp theo là Mục 4.1 đến 4.3, 4.5, 5.1 đến 5.3, 7.1 đến 7.6, 7.9 và 8.1 đến 8.6. Cuối cùng là Chương 9 và Mục 12.1 đến 12.3 và 12.9.
- Lộ trình tới F18 Tính o-cực tiểu và hình học Diophantus: Mục 1.1 đến 1.4, 1.6 đến 1.9, 4.1 đến 4.3 và 4.5. Tiếp theo là Mục 5.1 đến 5.4, 6.1 đến 6.7 và 6.9, và Chương 13.
- Lộ trình tới F19 Tính ổn định và tân ổn định: Chương 1, và Mục 2.1, 2.2, 2.8, 2.9, 4.1 đến 4.3 và 4.5. Tiếp theo là Mục 5.1 đến 5.3, 5.5, 7.1 đến 7.7, 7.9, 8.1 đến 8.8 và 9.1 đến 9.6. Cuối cùng là Mục 10.1 đến 10.7 và 11.1 đến 11.8, và Chương 12.
- Một khóa học một học kỳ: lộ trình ngắn nhất tới cột mốc. Hãy thêm Mục 3.1 đến 3.3, 3.5, 3.7, 4.6, 5.4, 5.6, 5.8 và 5.9.
