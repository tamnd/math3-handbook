---
title: Cách dùng cuốn sách này
source: content/F2-logic/00-front/01-f2-how-to-use.md
source_hash: "8d669974"
translator: agent
reviewed_by: ""
---

Trong F1, bạn đã dùng logic để chứng minh các định lý về số, tập hợp và hàm số. Cuốn sách này lấy chính logic làm đối tượng nghiên cứu. Một công thức là một xâu ký hiệu, một chứng minh là một cây mà một chương trình có thể kiểm tra, và một cấu trúc là một tập hợp cùng các hàm và quan hệ trên nó. Với ba đối tượng này, ta có thể đặt câu hỏi về toán học như một tổng thể. Có phải mọi hệ quả đúng của một tập tiên đề cũng chứng minh được từ chúng? Một tập tiên đề có thể mô tả các số tự nhiên và không gì khác hay không? Có chương trình nào quyết định được một câu có phải là định lý hay không? Cuốn sách trả lời câu hỏi thứ nhất bằng định lý đầy đủ của Gödel: một lý thuyết bậc nhất là phi mâu thuẫn khi và chỉ khi nó có một mô hình. Định lý compact và các định lý Löwenheim-Skolem suy ra từ đó, và chúng trả lời câu hỏi thứ hai là “không”. Chương cuối phát biểu các định lý bất toàn, trả lời câu hỏi thứ ba cho số học, và chỉ ra con đường tới chứng minh của chúng trong F5. @fig:f2-chapter-graph cho thấy bốn phần của cuốn sách và cách chúng phụ thuộc vào nhau.

::: figure fig:f2-chapter-graph {fig=f2-front-chapter-graph width=0.95}
Mười một chương của cuốn sách này trong bốn phần, với tên ngắn. Mọi phần đều dùng Phần I, nên Phần I được vẽ thành một dải nằm dưới các phần khác. Một mũi tên từ một phần đến một phần khác nói rằng một chương của phần thứ hai dùng một chương của phần thứ nhất. Mỗi phần dùng tất cả các phần đứng trước nó.
:::

## Vì sao nên đọc

Logic là ngôn ngữ mà toàn bộ toán học được viết bằng, và cuốn sách này nghiên cứu ngôn ngữ đó bằng các phương pháp của toán học. Các kết quả cho bạn biết một chứng minh làm được gì và không làm được gì. Một máy tính kiểm tra chứng minh, như Lean, tuân theo các quy tắc thuộc loại mà Chương 3 và 6 viết ra. Một chương trình quyết định xem một mạch điện có đúng hay không giải bài toán thỏa được của Chương 2. Một định lý về mọi trường có đặc số 0 thường suy ra từ các sự kiện về các trường hữu hạn, nhờ định lý compact của Chương 8. Các cuốn sách sau về tính toán được, lý thuyết kiểu, lý thuyết mô hình và lý thuyết tập hợp bắt đầu từ đây.

Học xong cuốn sách, bạn có thể:

- đọc và viết các công thức mệnh đề và công thức bậc nhất như những đối tượng, chứng minh các sự kiện về mọi công thức bằng quy nạp theo cách dựng chúng, và định nghĩa hàm trên chúng bằng đệ quy;
- đưa một công thức về dạng chuẩn hội hay dạng chuẩn tuyển, quyết định tính thỏa được bằng thuật toán DPLL, và tính toán trong một đại số Boole;
- viết các phép suy dẫn trong hệ suy diễn tự nhiên, và chứng minh hệ đó đúng đắn và đầy đủ cho logic mệnh đề;
- định nghĩa cấu trúc, quan hệ thỏa và mô hình, và quyết định các trường hợp nhỏ bằng cách tính giá trị trên các cấu trúc hữu hạn;
- chứng minh định lý đầy đủ của Gödel bằng phương pháp Henkin, và suy ra từ đó định lý compact và các định lý Löwenheim-Skolem;
- dùng tính compact và siêu tích để dựng các mô hình không chuẩn, và quyết định xem một lớp cấu trúc có mô tả được bằng các câu bậc nhất hay không;
- chứng minh một lý thuyết là đầy đủ bằng tiêu chuẩn Vaught, bằng một trò chơi Ehrenfeucht-Fraïssé hay bằng phép khử lượng từ;
- phân biệt hệ Peano của F1 với số học Peano bậc nhất, và mô tả thứ tự của một mô hình không chuẩn của số học;
- mã hóa công thức bằng số, chứng minh bổ đề đường chéo và định lý Tarski, và phát biểu hai định lý bất toàn cùng con đường tới chứng minh của chúng.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ hai đại học đã học xong F1 Chứng minh. Sách cũng dành cho người lớn tự học và muốn biết một chứng minh là gì và nó vươn tới được đâu. F5 Tính toán được, F7 Lý thuyết kiểu, F8 Lý thuyết mô hình, F9 Phương pháp forcing và F10 Lý thuyết topos bắt đầu từ cuốn này.

Bạn cần toàn bộ F1. Cuốn sách này dùng nhiều nhất năm chương của F1: Chương 1 và 2 về các phép nối và lượng từ, Chương 7 về quy nạp và đệ quy, Chương 10 về tập đếm được, và Chương 11 về hệ Peano. Nhiều bạn đọc cũng đã đọc D1 Toán rời rạc, A1 Đại số tuyến tính và F4 Toán học hình thức. Cuốn sách này không cần chúng, nhưng có nói chỗ chúng gặp nó. Hãy làm bài kiểm tra @sec:f2-are-you-ready trước. Bài này mất khoảng 40 phút. Mỗi đáp án nêu tên mục của F1 dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một bài toán mà chương giải quyết.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của F1 mà chương dùng đến.
4. Các mục. Mỗi mục bắt đầu bằng một ví dụ nhỏ mà bạn có thể kiểm tra bằng tay hay bằng một chương trình: một bảng chân trị, một phép suy dẫn ba dòng, một cấu trúc có bốn phần tử. Rồi mục đưa ra định nghĩa, định lý với chứng minh đầy đủ, và thêm ví dụ. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Thuật toán. Một số mục đưa ra một thuật toán, cùng một chương trình viết bằng ngôn ngữ Go. Các chương trình nằm trong thư mục `examples/F2` của mã nguồn cuốn sách, cùng các phép thử kiểm tra chúng. Chúng phân tích cú pháp công thức và tính bảng chân trị, quyết định tính thỏa được bằng DPLL, kiểm tra phép suy dẫn, tính giá trị công thức bậc nhất trên các cấu trúc hữu hạn, dựng mô hình hạng thức, chơi trò chơi Ehrenfeucht-Fraïssé, tính toán trong số học và tính số Gödel.
6. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
7. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
8. Một bản tóm tắt.
9. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, một số lấy từ các bài báo nghiên cứu và các cuốn sách kinh điển. Mỗi bài tập có lời giải hoặc gợi ý ở cuối chương của nó.

Sau nhiều phát biểu của cuốn sách này có một khung mang tên “Trong Lean”. Khung này cho biết tên của phát biểu trong Lean và phát biểu đó theo cách Lean đọc, và bạn có thể bỏ qua nó. Nhiều định lý của sách cũng được chứng minh trong Lean, một chương trình máy tính kiểm tra từng bước của một chứng minh, trong thư viện Lean của bộ sách. F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6. Mục 3.9 và 6.8 của cuốn sách này so sánh các quy tắc của nó với các quy tắc của Lean.

## Cách đọc

Chứng minh là nội dung chính của cuốn sách này, và nhiều chứng minh trong đó là chứng minh quy nạp theo công thức hay theo phép suy dẫn. Hãy đọc mỗi chứng minh với một cây bút chì. Trước khi đọc một chứng minh, hãy thử tự tìm ý tưởng trong vài phút. Sau khi đọc, hãy gấp sách lại và viết lại chứng minh bằng lời của chính bạn.

Hãy giữ hai tầng tách biệt. Một công thức như $p \to q$ là một đối tượng mà cuốn sách nghiên cứu. Một phát biểu như “nếu $\Gamma \vdash \varphi$ thì $\Gamma \models \varphi$” là một khẳng định mà cuốn sách đưa ra về các đối tượng đó, và chứng minh của nó dùng logic của F1. Nhiều lỗi trong logic đến từ việc trộn lẫn hai tầng này.

Hãy thử mỗi định nghĩa trên các trường hợp nhỏ. Một công thức có hai biến, một phép suy dẫn ba dòng và một cấu trúc có ba hay bốn phần tử cho thấy phần lớn các ý tưởng của cuốn sách. Hãy viết chúng ra và kiểm tra mỗi định lý mới trên chúng trước khi đọc chứng minh của nó. Các chương trình Go của sách kiểm tra các trường hợp lớn hơn.

## Ký hiệu

Các ký hiệu $\neg$, $\wedge$, $\vee$, $\to$, $\leftrightarrow$ và $\bot$ thuộc về các công thức mà cuốn sách nghiên cứu. F1 viết $\Rightarrow$ và $\Leftrightarrow$ cho “kéo theo” và “khi và chỉ khi” giữa các phát biểu. Cuốn sách này giữ $\Rightarrow$ và $\Leftrightarrow$ cho các phát biểu của chính nó về công thức, và Chương 1 vẽ hai tầng này trong một hình. Các biến mệnh đề là $p$, $q$, $r$ và $p_0$, $p_1$, $p_2$. Các công thức là $\varphi$, $\psi$ và $\chi$, và các tập công thức là $\Gamma$ và $\Delta$. Một phép gán chân trị $v$ nhận các giá trị 0 và 1, ở chỗ F1 viết F và T. $\Gamma \models \varphi$ nói rằng $\varphi$ là một hệ quả của $\Gamma$, và $\Gamma \vdash \varphi$ nói rằng $\varphi$ suy dẫn được từ $\Gamma$.

Một cấu trúc được viết là $\mathfrak{A}$ hay $\mathfrak{B}$, và tập nền của nó là $A$ hay $B$. Nhiều sách và thư viện Lean viết $M$ và $N$. $\mathfrak{A} \models \varphi[s]$ nói rằng $\mathfrak{A}$ thỏa $\varphi$ dưới phép gán $s$, và $\mathrm{Th}(\mathfrak{A})$ là tập các câu đúng trong $\mathfrak{A}$. $\mathfrak{A} \cong \mathfrak{B}$ là đẳng cấu, $\mathfrak{A} \equiv \mathfrak{B}$ là tương đương sơ cấp, và $\mathfrak{A} \preccurlyeq \mathfrak{B}$ nói rằng $\mathfrak{A}$ là một cấu trúc con sơ cấp của $\mathfrak{B}$. $\varphi(t/x)$ là kết quả của việc đặt hạng thức $t$ vào chỗ các lần xuất hiện tự do của $x$ trong $\varphi$. Trong số học, $S$ là ký hiệu hàm kế tiếp, $\bar{n}$ là số hạng số gồm $n$ lần $S$ áp dụng vào $0$, và $\ulcorner \varphi \urcorner$ là số Gödel của $\varphi$. Một tham chiếu như “F1, Mục 7.5” chỉ đến một mục của F1.

## Bốn phần

Phần I, Chương 1 đến 4, nghiên cứu logic mệnh đề. Phần này định nghĩa công thức và phép gán chân trị, chứng minh định lý đọc duy nhất và dùng quy nạp theo công thức. Nó đưa ra các dạng chuẩn, đại số Boole và bài toán thỏa được với thuật toán DPLL. Nó dựng hệ suy diễn tự nhiên, và chứng minh rằng hệ này suy dẫn được đúng các hệ quả. Phần II, Chương 5 và 6, thêm các lượng từ: ngôn ngữ bậc nhất, cấu trúc, định nghĩa của Tarski về quan hệ thỏa, và suy diễn tự nhiên với các quy tắc cho $\forall$, $\exists$ và $=$. Phần III, Chương 7 và 8, chứng minh định lý đầy đủ của Gödel bằng phương pháp Henkin, và suy ra định lý compact, siêu tích và các định lý Löwenheim-Skolem. Phần IV, Chương 9 đến 11, nghiên cứu các lý thuyết: tập định nghĩa được, lý thuyết đầy đủ và lý thuyết phạm trù, phép khử lượng từ, số học Peano với các mô hình không chuẩn của nó, và phát biểu của các định lý bất toàn.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn, và mỗi lộ trình dẫn tới một nhóm các cuốn sách sau.

- Lộ trình cốt lõi, cho một học kỳ: Chương 1, 3, 5 và 7, cùng Mục 4.1 đến 4.5, 6.1 đến 6.6, 8.1, 8.2 và 8.4 đến 8.6.
- Lộ trình tới F5 Tính toán được: Chương 1, 3, 5 và 11, cùng Mục 6.1 đến 6.5, 7.1, 7.7 và 10.1 đến 10.3.
- Lộ trình tới F7 Lý thuyết kiểu: Chương 1 và 3, Mục 4.1, và Mục 6.1 đến 6.5 và 6.8.
- Lộ trình lý thuyết mô hình, tới F8 Lý thuyết mô hình: Chương 1, và Mục 2.1, 2.3 đến 2.6, 3.1 đến 3.6 và 4.1 đến 4.6. Tiếp theo là Chương 5, Mục 6.1 đến 6.6, Chương 7, 8 và 9, và Mục 10.2 đến 10.6.
- Lộ trình tính toán: Chương 1, Mục 2.1, 2.2, 2.7 và 2.8, Mục 3.8, 5.6 và 6.7, Mục 9.4 và Mục 11.1, cùng các chương trình Go.
