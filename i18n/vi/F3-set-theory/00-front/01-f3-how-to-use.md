---
title: Cách dùng cuốn sách này
source: content/F3-set-theory/00-front/01-f3-how-to-use.md
source_hash: "a76f350a"
translator: agent
reviewed_by: ""
---

Trong F1 bạn đã dùng tập hợp làm ngôn ngữ của toán học: một hàm là một tập các cặp, một quan hệ là một tập con của một tích, và các số thực tạo thành một tập. F1 thừa nhận các tập hợp mà không chứng minh, và nó đã gặp những dấu hiệu rắc rối đầu tiên trong nghịch lý Russell và trong định lý Cantor rằng không tập nào lớn bằng tập lũy thừa của nó. Cuốn sách này lấy chính các tập hợp làm đối tượng nghiên cứu. Nó bắt đầu từ một danh sách ngắn các tiên đề, các tiên đề của lý thuyết tập hợp Zermelo-Fraenkel với tiên đề chọn (ZFC), và dựng tất cả các số của F1 bên trong chúng. Sau đó nó đo cái vô hạn bằng hai loại số. Số thứ tự đếm các bước của một quá trình tiếp diễn vượt qua mọi số tự nhiên, và bản số đo cỡ của một tập. Cuốn sách kết thúc ở số học của các bản số vô hạn: $\kappa \cdot \kappa = \kappa$ với mỗi bản số vô hạn $\kappa$, và định lý König, cho thấy continuum $2^{\aleph_0}$ không phải là $\aleph_\omega$. @fig:f3-chapter-graph cho thấy bốn phần của cuốn sách và cách chúng phụ thuộc vào nhau.

::: figure fig:f3-chapter-graph {fig=f3-front-chapter-graph width=0.95}
Mười một chương của cuốn sách này trong bốn phần, với tên ngắn. Mọi phần đều dùng Phần I, nên Phần I được vẽ thành một dải nằm dưới các phần khác. Một mũi tên từ một phần đến một phần khác nói rằng một chương của phần thứ hai dùng một chương của phần thứ nhất. Mỗi phần dùng tất cả các phần đứng trước nó.
:::

## Vì sao nên đọc

Lý thuyết tập hợp là nền móng mà phần còn lại của toán học đứng trên đó. Một nhà giải tích lấy một iđêan tối đại là đang dùng tiên đề chọn. Một nhà đại số lấy một cơ sở của một không gian vectơ vô hạn chiều cũng vậy, và một nhà tôpô lấy tích của vô hạn không gian compact cũng vậy. Trong mỗi trường hợp, chứng minh dùng dạng của tiên đề chọn gọi là bổ đề Zorn, mà Chương 7 chứng minh. Khi một chứng minh tiếp tục “và cứ thế” vượt qua các số tự nhiên, nó dùng đệ quy siêu hạn của Chương 4. Một thư viện toán học hình thức như Mathlib định nghĩa số thứ tự và bản số như cuốn sách này, và mục cuối của mỗi chương cho thấy chúng. Các cuốn sách sau này về phương pháp forcing, lý thuyết mô hình và nền tảng toán học bắt đầu từ đây.

Khi đọc xong cuốn sách, bạn có thể:

- phát biểu các tiên đề của ZFC, giải thích vì sao có mỗi tiên đề, và dựng cặp, hàm và các hệ số $\mathbb{N}$, $\mathbb{Z}$, $\mathbb{Q}$ và $\mathbb{R}$ dưới dạng tập hợp;
- chứng minh rằng mỗi tập được sắp thứ tự tốt đẳng cấu với đúng một số thứ tự, và phân biệt số thứ tự kế tiếp với số thứ tự giới hạn;
- chứng minh các mệnh đề bằng quy nạp siêu hạn, và định nghĩa hàm bằng đệ quy siêu hạn;
- cộng, nhân và nâng số thứ tự lên lũy thừa, viết một số thứ tự nhỏ hơn $\varepsilon_0$ ở dạng chuẩn Cantor, và chứng minh định lý Goodstein;
- định nghĩa bản số là các số thứ tự đầu, và chứng minh $\kappa \cdot \kappa = \kappa$ với mỗi bản số vô hạn $\kappa$;
- chứng minh rằng tiên đề chọn, định lý sắp thứ tự tốt và bổ đề Zorn tương đương với nhau, và dùng bổ đề Zorn trong đại số và giải tích;
- tính độ đồng cuối, phân biệt bản số chính quy với bản số kỳ dị, chứng minh định lý König và suy ra $2^{\aleph_0} \ne \aleph_\omega$;
- làm việc với bộ lọc và siêu lọc trên một tập, và với các tập đóng không bị chặn và tập dừng, và chứng minh bổ đề Fodor;
- mô tả phân cấp tích lũy $V_\alpha$ và hạng của một tập, và chứng minh nguyên lý phản chiếu;
- đọc và viết các phát biểu của cuốn sách này trong Lean với các kiểu `Set`, `Ordinal`, `Cardinal` và `ZFSet` của Mathlib.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ hai đại học đã học xong F1 Chứng minh. Nó cũng dành cho người lớn tự học muốn biết các tập vô hạn của toán học được làm từ gì. F9 Phương pháp forcing và các cuốn sau về lý thuyết tập hợp bắt đầu từ nó, và nhiều cuốn khác dẫn Chương 7 của nó cho bổ đề Zorn.

Bạn cần toàn bộ F1. Cuốn sách này dùng sáu chương của F1 nhiều nhất. Đó là Chương 4 về tập hợp, Chương 5 và 6 về hàm và quan hệ, Chương 7 về quy nạp và đệ quy, Chương 10 về lực lượng, và Chương 11 về hệ Peano. Các mục Lean dùng Chương 12. Nhiều bạn đọc cũng đã đọc F2 Logic, A2 Đại số tuyến tính nâng cao và F4 Toán học hình thức. Cuốn sách này không cần chúng, nhưng nó nói chỗ chúng gặp nhau. Hãy làm bài kiểm tra @sec:f3-are-you-ready trước. Bài mất khoảng 40 phút. Mỗi đáp án nêu tên mục của F1 dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có các phần giống nhau.

1. Một hình vẽ và một bài toán mà chương giải quyết.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của F1 mà chương dùng.
4. Các mục. Mỗi mục bắt đầu bằng một ví dụ nhỏ mà bạn có thể kiểm tra bằng tay hay bằng một chương trình: một tập có ba phần tử được vẽ thành cây, một thứ tự tốt trên năm điểm, một số thứ tự nhỏ hơn $\omega^2$. Sau đó nó đưa ra định nghĩa, định lý với chứng minh đầy đủ, và thêm ví dụ. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc. Một khung mang tên “Trong Lean” cho biết tên trong Lean của phát biểu ở phía trên nó và phát biểu đó theo cách Lean đọc, và bạn có thể bỏ qua khung này. Lean là một chương trình máy tính kiểm tra từng bước của một chứng minh, và F1 dạy cách đọc nó, bắt đầu từ Mục 1.6.
5. Thuật toán. Một số mục đưa ra một thuật toán, với một chương trình bằng ngôn ngữ Go. Các chương trình nằm trong thư mục `examples/F3` của mã nguồn cuốn sách, cùng với các bài kiểm thử kiểm tra chúng. Chúng mã hóa các tập hữu hạn di truyền bằng số tự nhiên, kiểm tra thứ tự tốt và tính toán với số thứ tự ở dạng chuẩn Cantor. Chúng cũng chạy các dãy Goodstein, liệt kê các cặp bằng hàm ghép cặp của Chương 6 và kiểm tra bộ lọc và tập đóng không bị chặn trên các trường hợp nhỏ.
6. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, với đáp án ở cuối chương.
7. Một mục về Lean ở cuối chương. Nó cho thấy Mathlib phát biểu các kết quả của chương như thế nào, và phần văn giải thích từng dòng. Bạn có thể đọc nó mà không chạy Lean, và có thể bỏ qua nó mà không mất gì cho phần còn lại của cuốn sách. Mỗi đoạn mã đã được kiểm tra bằng Lean 4 và Mathlib.
8. Ghi chú: lịch sử của các ý tưởng, nơi chúng dẫn tới trong toán học về sau, và các sách khác.
9. Một bản tóm tắt.
10. Bài tập trên một thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hay kết hợp hai mục. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, một số lấy từ các bài báo nghiên cứu và các cuốn sách kinh điển. Mọi bài tập đều có lời giải hay gợi ý ở cuối chương của nó.

## Cách đọc

Chứng minh là nội dung chính của cuốn sách này. Nhiều chứng minh là chứng minh bằng quy nạp siêu hạn, và nhiều chứng minh dựng một đối tượng theo từng giai đoạn, mỗi giai đoạn ứng với một số thứ tự. Hãy đọc mỗi chứng minh với một cây bút chì. Trước khi đọc một chứng minh, hãy tự tìm ý tưởng trong vài phút. Sau khi đọc, hãy gấp sách lại và viết lại chứng minh theo cách của bạn.

Hãy thử mỗi định nghĩa trên các trường hợp nhỏ. Các tập hữu hạn $0 = \emptyset$, $1 = \{0\}$, $2 = \{0, 1\}$ và các số thứ tự vô hạn đầu tiên $\omega$, $\omega + 1$, $\omega \cdot 2$ và $\omega^2$ cho thấy phần lớn các ý tưởng của cuốn sách. Hãy vẽ chúng thành cây hay thành hàng điểm, và kiểm tra mỗi định lý mới trên chúng trước khi đọc chứng minh. Các chương trình Go của cuốn sách kiểm tra các trường hợp lớn hơn.

Hãy tách bạch hai câu hỏi: các tiên đề chứng minh được gì, và điều gì đúng với các tập mà bạn hình dung. Một số mệnh đề, như giả thuyết continuum, không thể quyết định được từ các tiên đề của ZFC. Cuốn sách nói chỗ một mệnh đề như vậy xuất hiện, và F9 Phương pháp forcing chứng minh rằng không thể quyết định được nó.

## Ký hiệu

Tập hợp được viết là $a$, $b$, $x$, $y$, $A$ và $B$. Các lớp, như lớp $\mathbf{V}$ của mọi tập và lớp $\mathbf{Ord}$ của mọi số thứ tự, được viết bằng chữ đậm. Các dấu $\in$ và $=$ là những ký hiệu duy nhất của ngôn ngữ lý thuyết tập hợp. Các dấu $\subseteq$, $\emptyset$, $\{x, y\}$, $\bigcup x$ và $\mathcal{P}(x)$ là các ký hiệu viết tắt, và Chương 1 định nghĩa chúng.

Số thứ tự là $\alpha$, $\beta$, $\gamma$ và $\delta$, với $\lambda$ cho một số thứ tự giới hạn. Số thứ tự vô hạn nhỏ nhất là $\omega$, và Chương 2 chỉ ra rằng nó là tập $\mathbb{N}$ của F1. Số kế tiếp của một số thứ tự $\alpha$ là $\alpha + 1 = \alpha \cup \{\alpha\}$. Bản số là $\kappa$, $\lambda$ và $\mu$, và văn bản nói rõ khi nào $\lambda$ là một bản số chứ không phải một số thứ tự giới hạn. Bản số kế tiếp của $\kappa$ là $\kappa^+$. $|A|$ là bản số của $A$, và các dấu $A \preceq B$ và $A \approx B$ của F1 giữ nguyên nghĩa. Số học số thứ tự và số học bản số dùng cùng các dấu. Từ Chương 6 trở đi, mỗi công thức có cả hai loại nói rõ nó dùng phép số học nào, và lũy thừa số thứ tự được viết $\omega^\alpha$ còn lũy thừa bản số được viết $\kappa^\lambda$.

$\operatorname{cf} \alpha$ là độ đồng cuối của $\alpha$. Các aleph $\aleph_\alpha$ là các bản số vô hạn theo thứ tự, và $\omega_\alpha$ là $\aleph_\alpha$ khi được xem như một số thứ tự. Các số beth là $\beth_\alpha$, và $\mathfrak{c} = 2^{\aleph_0}$ là bản số của $\mathbb{R}$. $V_\alpha$ là một tầng của phân cấp tích lũy và $\operatorname{rank}(x)$ là hạng của tập $x$. Mathlib viết `#α` cho bản số của một kiểu, và `ℵ_ o`, `ω_ o`, `ℶ_ o` và `𝔠` cho các aleph, các số thứ tự đầu, các số beth và continuum; các mục Lean nói rõ điều này. Một tham chiếu như “F1, Mục 10.6” chỉ tới một mục của F1.

## Bốn phần

Phần I, Chương 1 và 2, đưa ra các tiên đề. Nó bắt đầu từ các nghịch lý của lý thuyết tập hợp ngây thơ và phát biểu từng tiên đề của ZFC, cùng với các tập mà mỗi tiên đề tạo ra. Sau đó nó dựng cặp có thứ tự, hàm và các số tự nhiên dưới dạng tập hợp. Phần II, Chương 3 đến 5, nghiên cứu số thứ tự: các thứ tự tốt và kiểu thứ tự của chúng, quy nạp và đệ quy siêu hạn, và số học số thứ tự với dạng chuẩn Cantor và định lý Goodstein. Phần III, Chương 6 đến 8, nghiên cứu bản số: các aleph, đẳng thức $\kappa \cdot \kappa = \kappa$, tiên đề chọn với các dạng tương đương của nó, độ đồng cuối và định lý König. Phần IV, Chương 9 đến 11, đi xa hơn bản số. Nó nghiên cứu bộ lọc, tập đóng không bị chặn và tập dừng, rồi phân cấp tích lũy với hạng của một tập và nguyên lý phản chiếu, và cuối cùng là các tập hợp của Lean và Mathlib.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn, và mỗi lộ trình dẫn tới một nhóm các cuốn sách về sau.

- Lộ trình cốt lõi, cho một học kỳ: Chương 1 đến 3, Mục 4.1 đến 4.4 và 5.1 đến 5.5, Chương 6 và 7, và Mục 8.1 đến 8.4.
- Lộ trình tới cột mốc, $\kappa \cdot \kappa = \kappa$ và định lý König. Mục 1.1 đến 1.6 và 2.4 đến 2.6, và Chương 3. Sau đó Mục 4.1 đến 4.4, 6.1 đến 6.4, 7.1 đến 7.4 và 8.1 đến 8.4.
- Lộ trình cho giải tích và đại số, với tiên đề chọn và bổ đề Zorn. Mục 1.6, Mục 3.1 đến 3.4 và 4.1 đến 4.3, Chương 7, và Mục 9.1 đến 9.3.
- Lộ trình tới F9 Phương pháp forcing: Chương 1 đến 4, Mục 5.1 đến 5.5, Chương 6 đến 8, Mục 9.1 đến 9.7, và Chương 10. Chương về Lean của F9 còn dùng Mục 11.5.
- Lộ trình Lean: Mục 1.8, 2.8, 3.8, 5.8, 6.8, 7.7 và 8.7, và Chương 11, sau F1, Chương 12.
