---
title: Cách dùng cuốn sách này
source: content/N3-real-analysis/00-front/01-n3-how-to-use.md
source_hash: "97d82d5e"
translator: agent
reviewed_by: ""
---

Một dãy các hàm liên tục hội tụ tới một giới hạn tại mỗi điểm. Giới hạn đó có liên tục không? Bạn có thể tích phân nó từng số hạng không? Phương trình $y' = f(t, y)$ có nghiệm trên cả một khoảng không, và nghiệm đó có duy nhất không? N1 Giải tích đã trả lời lần lượt từng câu hỏi như vậy, với một lập luận mới cho mỗi câu. Cuốn sách này đưa ra ngôn ngữ chung đứng sau các lập luận đó. Một hàm là một điểm của một không gian các hàm. Khoảng cách giữa hai hàm là khoảng cách lớn nhất giữa hai đồ thị của chúng. Khi đó một giới hạn, một tập đóng, một không gian đầy đủ và một tập compact có cùng một nghĩa cho các số, cho các điểm của mặt phẳng, cho các dãy, cho các xâu chữ cái và cho các hàm. @fig:n3-chapter-graph cho thấy năm phần của cuốn sách và cách chúng phụ thuộc vào nhau.

::: figure fig:n3-chapter-graph {fig=n3-front-chapter-graph width=0.95}
Mười bốn chương của cuốn sách này trong năm phần. Một mũi tên từ một phần đến một phần khác nói rằng một chương của phần thứ hai dùng một chương của phần thứ nhất. Một mũi tên suy ra được từ một chuỗi hai mũi tên thì không được vẽ. Vì vậy Phần III cũng dùng Phần I, còn Phần IV và V cũng dùng Phần I và II. Phần IV và V không dùng nhau.
:::

## Vì sao nên đọc

N1 làm việc với các số thực và với các hàm thực trên các khoảng. Cuốn sách này làm việc trong mọi không gian có cho trước một khoảng cách. Các không gian đó gồm đường thẳng và mặt phẳng, các không gian dãy, các hàm liên tục trên một khoảng, các từ của một mã, và các số p-adic của lý thuyết số. Khi đó cùng một vài định lý giải được các bài toán trông khác nhau. Một định lý điểm bất động cho ta các phép lặp $x_{n+1} = g(x_n)$ của N1, nghiệm của các phương trình vi phân và phương trình tích phân, và các hình fractal của các ánh xạ lặp. Một định lý về tính compact cho biết họ hàm nào có một dãy con hội tụ đều. Một định lý về tính trù mật cho biết đại số hàm nào xấp xỉ được mọi hàm liên tục.

Học xong cuốn sách, bạn có thể:

- làm việc trong mọi không gian mêtric với tập mở và tập đóng, giới hạn, tính đầy đủ, tính compact và tính liên thông;
- chứng minh rằng ba dạng của tính compact là như nhau trong không gian mêtric, và dùng tính compact để có giá trị lớn nhất, tính liên tục đều và phủ hữu hạn;
- xem các hàm liên tục trên một không gian compact như một không gian định chuẩn đầy đủ, và quyết định tập con nào của nó là compact (Arzelà-Ascoli) và đại số con nào là trù mật (Stone-Weierstrass);
- giải phương trình bằng nguyên lý ánh xạ co, và chứng minh định lý Picard-Lindelöf trên cả một khoảng;
- dùng định lý phạm trù Baire, và chỉ ra rằng phần lớn các hàm liên tục không có đạo hàm tại bất kỳ điểm nào;
- lấy đạo hàm các ánh xạ giữa các không gian định chuẩn, và chứng minh định lý hàm ngược và định lý hàm ẩn bằng một ánh xạ co;
- tích phân theo một hàm có biến phân bị chặn, và quyết định hàm bị chặn nào khả tích Riemann (tiêu chuẩn Lebesgue);
- xây dựng một tích phân Lebesgue đầu tiên trên một khoảng từ các hàm bậc thang.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ hai đại học đã học xong N1 Giải tích. Sách cũng dành cho người lớn tự học và muốn có phần giải tích mà phần còn lại của toán học dùng đến. Đây là cuốn sách đầu tiên của năm thứ hai. N4 Phương trình vi phân thường, N5 Giải tích phức và G1 Tô pô bắt đầu từ nó, còn N6 Độ đo và tích phân và N7 Giải tích hàm dùng nó liên tục.

Bạn cần toàn bộ N1, và các chứng minh của F1 Chứng minh: lượng từ, tập hợp và hàm số, quan hệ tương đương, và tập đếm được. Phần lớn người đọc cũng biết N2 Giải tích nhiều biến và A1 Đại số tuyến tính. Chúng có ích, nhưng cuốn sách không cần đến chúng. Một mục có tên N2 hay A1 trong tiêu đề nối hai cuốn sách với nhau, và bạn có thể bỏ qua mục đó. Ngoài các mục đó, văn bản nói bằng lời đơn giản những gì nó dùng. Ví dụ, một không gian vectơ là một tập có một phép cộng và một phép nhân với số thực tuân theo các quy tắc thông thường. Hãy làm bài kiểm tra @sec:n3-are-you-ready trước. Bài này mất khoảng 40 phút. Mỗi đáp án nêu tên mục của N1 hay F1 dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một bài toán mà chương giải quyết.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn trước mà chương dùng đến.
4. Các mục. Mỗi mục đưa ra định nghĩa, định lý với chứng minh đầy đủ, và ví dụ. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Thuật toán. Một số mục đưa ra một thuật toán, cùng một chương trình viết bằng ngôn ngữ Go. Các chương trình nằm trong thư mục `examples/N3` của mã nguồn cuốn sách, cùng các phép thử kiểm tra chúng.
6. Các khung có tên “Trong Lean”. Phần lớn các định lý của cuốn sách cũng được chứng minh trong Lean, một chương trình máy tính kiểm tra từng bước của một chứng minh. Khung này cho biết tên của định lý trong Lean và phát biểu của nó theo cách Lean đọc. Bạn có thể bỏ qua các khung này. F1, Chương 12 dạy cách đọc chúng.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
9. Một bản tóm tắt.
10. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, một số lấy từ các bài báo nghiên cứu và các cuốn sách kinh điển. Mỗi bài tập có lời giải hoặc gợi ý ở cuối chương của nó.

## Cách đọc

Chứng minh là nội dung chính của cuốn sách này. Hãy đọc mỗi chứng minh với một cây bút chì. Trước khi đọc một chứng minh, hãy thử tự tìm ý tưởng trong vài phút. Sau khi đọc, hãy gấp sách lại và viết lại chứng minh bằng lời của chính bạn.

Hãy thử mỗi định nghĩa trên nhiều hơn một không gian. Một mệnh đề đúng trên đường thẳng có thể sai trong một không gian dãy hay một không gian hàm. Với mỗi ý tưởng mới, hãy xem xét đường thẳng, mặt phẳng với khoảng cách taxi, một không gian với mêtric rời rạc, và các hàm liên tục trên $[0, 1]$. Mêtric rời rạc làm cho mọi tập vừa mở vừa đóng. Không gian hàm cho thấy điều gì thay đổi khi số chiều không hữu hạn.

Hãy vẽ hình. Một hình cầu theo khoảng cách taxi là một hình vuông đứng trên một đỉnh. Một hình cầu các hàm là một dải có bề rộng $2r$ quanh một đồ thị. Phần lớn các chứng minh trong cuốn sách này bắt đầu từ một hình vẽ như vậy.

Một máy tính có các chương trình Go của cuốn sách rất có ích để kiểm tra các phép tính và để thấy các phép lặp của một ánh xạ co hội tụ. Hãy làm các trường hợp nhỏ bằng tay trước.

## Ký hiệu

Chữ $d$ là một mêtric, và $(X, d)$ là một không gian mêtric. Hình cầu mở có tâm $x$ và bán kính $r$ là $B(x, r)$, và hình cầu đóng là $\overline{B}(x, r)$. Với một không gian mêtric compact $K$, không gian $C(K)$ gồm các hàm thực liên tục trên $K$. Với một tập $X$, không gian $B(X)$ gồm các hàm thực bị chặn trên $X$. Cả hai đều có chuẩn đều $\|f\|_\infty = \sup_x |f(x)|$. Các không gian dãy là $\ell^1$, $\ell^2$ và $\ell^\infty$. Với các không gian định chuẩn $X$ và $Y$, không gian $L(X, Y)$ gồm các ánh xạ tuyến tính bị chặn từ $X$ vào $Y$, và $Df(x)$ là đạo hàm của một ánh xạ $f$ tại $x$. Biến phân của một hàm $f$ trên $[a, b]$ là $V(f)$, tích phân Riemann-Stieltjes là $\int f \, d\alpha$, và $\omega_f(x)$ là dao động của $f$ tại $x$. Một tham chiếu như “N1, Định lý 6.4” chỉ đến một phát biểu được đánh số trong N1.

## Năm phần

Phần I, Chương 1 đến 3, đưa ra ngôn ngữ của khoảng cách. Phần này bắt đầu từ các ví dụ về không gian mêtric, và định nghĩa tập mở, tập đóng và giới hạn. Sau đó nó xây dựng bổ sung đầy đủ của một không gian mêtric, với các số thực và các số p-adic là các bổ sung đầy đủ của các số hữu tỉ. Phần II, Chương 4 đến 6, chứng minh các sự kiện chính về tập compact, ánh xạ liên tục và tập liên thông. Phần III, Chương 7 đến 10, nghiên cứu các không gian hàm: không gian định chuẩn và hội tụ đều, nguyên lý ánh xạ co, định lý phạm trù Baire, và định lý Arzelà-Ascoli. Phần IV, Chương 11 đến 13, quay lại đạo hàm và tích phân của N1. Phần này lấy đạo hàm các ánh xạ giữa các không gian định chuẩn, tích phân theo các hàm có biến phân bị chặn, và chứng minh tiêu chuẩn Lebesgue cho tích phân Riemann. Phần V, Chương 14, chứng minh định lý Stone-Weierstrass, cột mốc của cuốn sách.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Chương 1 đến 7 là phần lõi, và mọi lộ trình đều bắt đầu từ chúng. Các lộ trình dưới đây thêm các chương cho cuốn sách mà bạn đọc tiếp theo.

- Tới N4 Phương trình vi phân thường: phần lõi, rồi Chương 8, 10 và 11.
- Tới N5 Giải tích phức: phần lõi, rồi Chương 10 và 14.
- Tới G1 Tô pô: phần lõi, rồi Chương 9, 10 và 14.
- Tới N6 Độ đo và tích phân và N7 Giải tích hàm: phần lõi, rồi Chương 8, 9, 12 và 13.
- Một khóa học một học kỳ: Chương 1 đến 8, 10 và 14.
