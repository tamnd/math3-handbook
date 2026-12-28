---
title: "Cách dùng cuốn sách này"
source: content/N24-integral-equations/00-front/01-n24-how-to-use.md
source_hash: "66471afd"
translator: agent
reviewed_by: ""
---

Đây là ba hệ có vô hạn phương trình, mỗi phương trình ứng với một $j = 0, 1, 2, \ldots$. Các số $y_j$ được cho trước, và ta tìm các số $x_0, x_1, x_2, \ldots$ có tổng các bình phương hữu hạn. Tổng các bình phương của các $y_j$ cũng hữu hạn.

$$
x_{j+1} - 2 x_j = y_j, \qquad 2 x_{j+1} - x_j = y_j, \qquad 2 x_{j-1} - x_j = y_j \ \text{ với } x_{-1} = 0 .
$$

Ba hệ trông giống nhau, nhưng có ba dáng điệu khác nhau. Hệ thứ nhất có đúng một nghiệm với mỗi vế phải. Hệ thứ hai cũng có nghiệm với mỗi vế phải, nhưng không bao giờ chỉ có một nghiệm, vì bạn có thể cộng vào nghiệm một bội bất kỳ của $1, \frac12, \frac14, \ldots$. Hệ thứ ba có nhiều nhất một nghiệm, và chỉ có nghiệm nếu $y_0 + \frac{y_1}{2} + \frac{y_2}{4} + \cdots = 0$. Vậy số hằng số tự do trừ đi số điều kiện bằng $0$ với hệ thứ nhất, bằng $1$ với hệ thứ hai và bằng $-1$ với hệ thứ ba.

Có một cách để thấy ba số này mà không cần giải gì cả. Cho $z$ đi một vòng quanh đường tròn đơn vị, và vẽ các đường cong $z^{-1} - 2$, $2 z^{-1} - 1$ và $2z - 1$. Đường cong thứ nhất không quấn quanh điểm 0. Đường cong thứ hai quấn quanh điểm 0 một vòng theo chiều âm, còn đường cong thứ ba quấn một vòng theo chiều dương. Số ứng với mỗi hệ là số đối của số vòng quấn.

Đây là một trường hợp của định lý Gohberg-Krein, và định lý này là cột mốc của cuốn sách. Định lý nói rằng một câu hỏi của giải tích, có bao nhiêu nghiệm, có một câu trả lời đọc được từ một hình vẽ. Ba hệ trên là dạng rời rạc của một phương trình tích phân trên nửa đường thẳng. Một phương trình tích phân có hàm ẩn nằm dưới dấu tích phân, như trong $u(x) - \int k(x, y) u(y) \, dy = g(x)$. Cuốn sách bắt đầu với các phương trình mà hiệu nói trên luôn bằng 0, như với một ma trận vuông. Sau đó cuốn sách hỏi điều gì xảy ra nếu nhân $k$ có một điểm kỳ dị, hoặc nếu khoảng lấy tích phân kéo dài vô hạn. @fig:n24-chapter-graph cho thấy con đường.

::: figure fig:n24-chapter-graph {fig=n24-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này, với tên ngắn, trong các khung của năm phần. Phần V đứng bên trái Phần IV để các mũi tên được ngắn. Các Chương 8, 10 và 11, được tô nền, dẫn đến cột mốc. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Một chương cũng có thể dùng các chương mà từ đó có một đường đi theo các mũi tên tới nó. Hình chỉ vẽ những mũi tên không thể thay bằng một đường đi khác theo các mũi tên. Thường thì chỉ cần vài mục của chương trước. Chẳng hạn, cột mốc cần một mục của Chương 8 và ba mục của Chương 10.
:::

## Vì sao nên đọc

Một phương trình vi phân trong một miền đòi hỏi tìm một hàm tại mọi điểm của miền. Khi được viết thành phương trình tích phân, bài toán thường chỉ còn đòi hỏi tìm một mật độ trên biên. Ở Chương 5, một hàm điều hòa trong một hình elip được tìm ra từ 64 số trên biên của hình ấy, với sai số $2 \cdot 10^{-11}$ tại một điểm bên trong. Vì vậy các kỹ sư giải các bài toán về cánh máy bay, ăng ten và vết nứt bằng phương trình tích phân.

Lý do thứ hai là chính lý thuyết này. Bài báo năm 1903 của Fredholm chỉ ra rằng một phương trình tích phân có dáng điệu như một hệ tuyến tính cỡ hữu hạn, và giải tích hàm bắt đầu từ đó. Những phương trình không có dáng điệu như vậy đã cho ta chỉ số, một ví dụ sớm về một số mà cả giải tích lẫn tôpô đều tính được.

Khi học xong cuốn sách, bạn có thể:

- biến một phương trình vi phân có giá trị ban đầu hoặc giá trị biên thành một phương trình tích phân, và nói phương trình đó thuộc loại một hay loại hai;
- viết nhân giải của một phương trình Volterra, và dựa vào một biến đổi Laplace để xác định nghiệm của phương trình có luôn bị chặn hay không;
- tính một định thức Fredholm, và đọc các trị riêng từ các không điểm của định thức;
- nói các giá trị kỳ dị của một nhân giảm nhanh đến đâu, và điều đó có nghĩa gì với một phương trình loại một;
- nghịch đảo phương trình Abel, và tìm một hàm từ các tích phân của hàm đó trên các đường thẳng;
- giải bài toán Dirichlet và bài toán Neumann trong một miền trơn bằng một mật độ trên biên của miền;
- tìm các giá trị biên của một tích phân Cauchy, và giải một phương trình tích phân kỳ dị ở dạng đóng;
- giải một bài toán Riemann-Hilbert vô hướng, và đếm các nghiệm của bài toán từ một số vòng quấn;
- phân tích một ký hiệu thành nhân tử, và giải một phương trình trên nửa đường thẳng;
- chứng minh cả hai định lý giới hạn của Szegő về định thức Toeplitz, và định lý Gohberg-Krein;
- viết một chương trình giải một phương trình tích phân biên, và nói khối lượng tính toán tăng thế nào theo số điểm.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ nhất hoặc năm thứ hai cao học đã học xong N7 Giải tích hàm và N8 Giải tích Fourier. Sách cũng dành cho người lớn tự học. Kỹ sư dùng một chương trình phần tử biên có thể đi theo lộ trình “Một chương trình giải phương trình Laplace” ở dưới để thấy vì sao chương trình ấy chạy đúng. Hai cuốn sách về sau dựa trên cuốn này, một cuốn về phương trình vi phân trong miền phức và một cuốn về bài toán ngược.

Bạn không cần biết gì về phương trình tích phân. Bạn cần những phần sau của các cuốn sách trước.

- Từ N7: Chương 2 và 3 về không gian Hilbert và toán tử bị chặn, Chương 5 về cận đều và nghịch đảo bị chặn, và Chương 8 về phổ. Mục 9.2 đến 9.8 nói về toán tử compact và chỉ số. Mục 10.2 đến 10.7 nói về định lý phổ và giá trị kỳ dị, và Mục 11.2 đến 11.4 nói về đại số Banach.
- Từ N8: Mục 1.3 đến 1.7, 2.4 đến 2.6, 3.2 và 3.3 về chuỗi Fourier, và Mục 5.2, 5.3 và 5.6 về phép biến đổi Fourier. Bạn cũng cần Mục 6.3 và 6.6 về định lý Plancherel và biến đổi Hilbert.
- Từ N5: Mục 3.6 và 3.7 về số vòng quấn, Chương 4 về công thức Cauchy, và Chương 5 đến 7 về thặng dư và nguyên lý acgumen. Mục 8.2 đến 8.4 nói về hàm điều hòa. Mục 11.5 đến 11.7 về hàm nguyên cần cho Chương 2 và 10, và Mục 12.5 về hàm gamma và hàm beta cần cho Chương 1 và 4.
- Từ N2: Mục 3.4 về độ cong, Mục 8.3 và 8.5 về hàm ngược và hàm ẩn, Mục 12.6 về góc và số vòng quấn, và Chương 13 về định lý Green.
- Từ N3: Chương 8 về ánh xạ co, nơi phương trình tích phân đầu tiên được giải. Bạn cũng cần Chương 10 về định lý Arzelà-Ascoli và Chương 14 về xấp xỉ bằng đa thức. Tích phân Lebesgue được dùng ở gần như mọi trang, theo cách N7 dùng nó.
- Từ A2: Mục 9.1 về dạng tam giác của một ma trận.
- Từ N1: Mục 13.5 và 13.6 về công thức hình thang và công thức Simpson, cùng khai triển của sai số. Chỉ Chương 12 cần hai mục này.

Hãy làm bài kiểm tra @sec:n24-are-you-ready trước. Bài này mất khoảng 75 phút. Mỗi đáp án nêu tên mục dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình vẽ và một phương trình, hoặc một ma trận, với con số. Chương sẽ giải thích các con số ấy.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn sách trước mà chương dùng đến.
4. Các mục. Trong đó có các định nghĩa, các định lý với chứng minh đầy đủ, và các ví dụ tính với con số. Một chứng minh dài bắt đầu bằng kế hoạch của nó, nói bằng lời. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc. Mục cuối có từ “Liên kết” trong tiêu đề.
5. Thuật toán. Mỗi chương có các chương trình viết bằng ngôn ngữ Go. Ví dụ là một chương trình giải bài toán Dirichlet, một chương trình tính định thức Fredholm, và một phương pháp đa cực nhanh. Các chương trình nằm trong thư mục `examples/N24` của mã nguồn cuốn sách, cùng các phép thử kiểm tra những con số trong văn bản.
6. Lean. Lean là một chương trình máy tính kiểm tra từng bước của một chứng minh. Thư viện Mathlib của nó có các toán tử compact, định lý luân phiên Fredholm, và các toán tử Fredholm cùng chỉ số của chúng. Chúng tôi không tìm thấy trong đó thế vị lớp, toán tử tích phân kỳ dị trên một đường cong hay toán tử Toeplitz. Vì vậy phần lớn các định lý của cuốn sách này vẫn đang chờ một chứng minh trong Mathlib. Mỗi chương có một bài tập trong Lean. F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
9. Một bản tóm tắt.
10. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, nhiều bài lấy từ các bài báo gốc. Mỗi bài tập có lời giải ở cuối chương của nó.

Một số định lý được phát biểu mà không chứng minh, vì chứng minh của chúng cần những công cụ mà cuốn sách này không có. Hai định lý trong số đó là định lý Lidskii về vết, và định lý của Deift, Its và Krasovsky về các ký hiệu có không điểm và bước nhảy. Văn bản đánh dấu mỗi định lý như vậy bằng cụm từ “được phát biểu” và nêu tên nguồn. Không kết quả nào có chứng minh đầy đủ lại dựa vào một định lý như vậy.

Khi văn bản nói rằng một câu hỏi còn mở, văn bản ghi rõ ngày. Mục “Liên kết” cho thấy chương đó gặp một cuốn sách khác ở chỗ nào, và không mục nào về sau dùng mục này.

## Cách đọc

Hãy đọc với bút chì trong tay, và đừng tin một công thức khi bạn chưa thấy một con số nào từ công thức ấy. Hãy đặt ba câu hỏi với mỗi phương trình.

1. Nhân có điểm kỳ dị ở đâu, và kỳ dị mạnh đến mức nào? Nếu cấp của điểm kỳ dị nhỏ hơn số chiều thì toán tử là compact, và ta dùng được Chương 2. Nếu nhân có dạng như $\frac{1}{x - y}$ trên một đường thẳng thì toán tử không compact, và ta dùng Chương 6 đến 8.
2. Nghiệm nằm trong không gian nào? Phương trình của một cánh mỏng ở Mục 7.1 có vô số nghiệm, và chỉ một nghiệm trong số đó hữu hạn ở mép sau.
3. Phương trình thuộc loại một hay loại hai? Ở loại một, hàm ẩn chỉ nằm dưới dấu tích phân. Khi đó những sai số nhỏ trong dữ kiện có thể trở thành những sai số lớn trong nghiệm.

Một vài đối tượng trở lại trong nhiều chương. Hãy thử mỗi định lý mới trên chúng.

- Nhân $\min(x, y)$ trên $[0, 1]$. Toán tử có nhân này là nghịch đảo của một toán tử vi phân, nên ta biết các trị riêng của nó.
- Nhân Abel $\frac{1}{\sqrt{t - s}}$. Nhân này xuất hiện với một máng trượt, với một hàm xuyên tâm trong mặt phẳng, và với một phương trình có nhớ.
- Một hình elip có các bán trục 2 và 1. Mọi thế vị trên elip này đều tính được, và các chương trình của Chương 5 và 12 dùng elip này.
- Đường tròn đơn vị, nơi toán tử kỳ dị $S$ chỉ đổi dấu một nửa các hệ số Fourier.
- Nhân $\lambda e^{-|x - y|}$ trên nửa đường thẳng. Với nhân này, mỗi bước của Chương 9 đều làm được bằng tay.
- Ký hiệu $\frac52 - z - \frac1z$ và các ma trận ba đường chéo của ký hiệu này.

## Ký hiệu

Trường vô hướng là $\mathbb{C}$ nếu văn bản không nói “thực”. Một phương trình loại hai là $u - \lambda K u = g$, với hàm ẩn $u$, hàm cho trước $g$ và toán tử $(Ku)(x) = \int k(x, y) u(y) \, dy$. Một phương trình loại một là $K u = f$. Giá trị đặc trưng là một số $\lambda$ sao cho $u = \lambda K u$ có một nghiệm $u \ne 0$. Vậy giá trị đặc trưng là nghịch đảo của một trị riêng, và chữ $\mu$ được dành cho trị riêng.

Một số từ và dấu có nghĩa cố định.

- Đường cong đóng $\Gamma$ của Chương 5 đến 8 là một đường cong Jordan có một tham số hóa thuộc lớp $C^2$ với đạo hàm không bao giờ bằng 0. Mục nào cần nhiều hơn thì nói rõ, và Mục 5.9 nói khi nào có các điểm gãy.
- Hàm $\varphi$ trên $\Gamma$ là liên tục Hölder bậc $\alpha$ nếu $|\varphi(t) - \varphi(\tau)| \le c\,|t - \tau|^\alpha$, với $0 < \alpha < 1$. Với $\alpha = 1$, từ được dùng là Lipschitz.
- Một định lý được đánh dấu “được phát biểu” có nguồn và không có chứng minh.
- Hàm $\log$ là lôgarit tự nhiên, mà N2 và N5 cũng viết là $\ln$.

Trong chủ đề này, dấu gây ra nhiều lỗi hơn ý tưởng. Các quy tắc của cuốn sách như sau.

- Đường cong đóng có miền ở bên trái, và pháp tuyến $n$ hướng ra ngoài miền.
- Ký hiệu $\Phi^+$ là giới hạn của một hàm $\Phi$ từ phía trái của đường cong, tức là từ phía trong, còn $\Phi^-$ là giới hạn từ phía phải.
- Trong Chương 5, chữ $\Phi$ là hàm $\frac{1}{2\pi} \log \frac{1}{|x|}$, còn trong Chương 6 đến 8 chữ này là một hàm chỉnh hình ở ngoài $\Gamma$.
- Chữ $S_0$ là toán tử của thế vị lớp đơn, còn $S$ không có chỉ số dưới là toán tử kỳ dị có nhân $\frac{1}{\pi i (\tau - t)}$.
- Chỉ số của một toán tử $A$ là $\dim \ker A - \dim \operatorname{coker} A$. Chữ $\kappa$ là một số vòng quấn, còn trong Chương 5 thì $\kappa(t)$ là một độ cong.
- Biến đổi Fourier của N8 có $e^{-2\pi i x \xi}$. Chương 9 dùng $e^{i \omega x}$, như các sách về chủ đề này, và @rem:whop-transform nói cách đi từ dạng này sang dạng kia.

Các cụm từ “toán tử Hankel” và “ma trận Hankel” luôn được viết đầy đủ, vì tên Hankel cũng thuộc về một phép biến đổi và một hàm. Một tham chiếu như “N7, Mục 9.5” chỉ tới một mục của N7.

## Năm phần

Phần I, Chương 1 đến 3, nói về các phương trình có nhân khả tích. Trong Chương 1, tích phân đi từ 0 đến $t$, nên hiện tại chỉ phụ thuộc vào quá khứ, và luôn có đúng một nghiệm. Chương 2 theo con đường của chính Fredholm, và tìm ra một hàm nguyên có các không điểm là các giá trị đặc trưng. Chương 3 hỏi các giá trị kỳ dị giảm nhanh đến đâu, và vì sao một phương trình loại một nhạy với sai số đến thế.

Phần II, Chương 4 và 5, có hai bài toán cũ. Năm 1823, Abel hỏi về hình dạng của một máng trượt khi biết thời gian trượt xuống, và phương pháp của ông cũng tìm được một hàm từ các tích phân của hàm đó trên các đường thẳng. Chương 5 giải bài toán Dirichlet và bài toán Neumann bằng các mật độ trên biên.

Phần III, Chương 6 đến 8, có các nhân với điểm kỳ dị như của $\frac{1}{\tau - t}$. Chương 6 tìm các giới hạn của một tích phân Cauchy tại đường cong của nó. Chương 7 giải các phương trình với toán tử kỳ dị $S$, và với chúng, số nghiệm và số điều kiện có thể khác nhau. Chương 8 tính hiệu của hai số này từ một số vòng quấn.

Phần IV, Chương 9 đến 11, có các tích chập trên nửa đường thẳng và các ma trận của chúng. Chương 9 giải các phương trình ấy bằng một phép phân tích thành nhân tử. Chương 10 nói về các ma trận Toeplitz và định thức của chúng, với cả hai định lý giới hạn của Szegő. Chương 11 chứng minh định lý Gohberg-Krein, và tìm lại các phép đếm trước đó như những trường hợp của định lý này.

Phần V là Chương 12. Chương này biến lý thuyết thành chương trình, và chứng minh các sai số của chúng giảm nhanh đến đâu. Phương pháp đa cực nhanh trong chương này cộng các thế vị của $N$ điện tích tại mọi vị trí của chúng trong một thời gian tăng như $N$, chứ không như $N^2$.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn. Mỗi lộ trình chứa mọi mục mà các định nghĩa và chứng minh trong các mục của nó dùng đến, và chương trình của @fig:n24-chapter-graph kiểm tra điều này theo từng mục. Một số mục còn nêu tên một kết quả nằm ngoài lộ trình để so sánh. Mục đầu tiên của mỗi chương là câu hỏi mở đầu của chương, và mục này ngắn, nên bạn hãy đọc cả nó.

- Cột mốc: Mục 8.2, 10.2 đến 10.4 và 11.2 đến 11.4.
- Phương trình có nhớ: Mục 1.2 đến 1.9.
- Định thức của nhân: Mục 2.2, 2.4 đến 2.9 và 12.2 đến 12.4.
- Phương trình loại một và bài toán ngược: Mục 1.2 đến 1.4, 1.6, 3.2 đến 3.8 và 4.2 đến 4.9.
- Một chương trình giải phương trình Laplace: Mục 2.2 đến 2.4, 5.2 đến 5.9, 6.2 đến 6.6, 7.2, 7.5, 7.6 và 12.2 đến 12.9.
- Bài toán bước nhảy trong mặt phẳng: Mục 2.3, 6.2 đến 6.8, 7.2 đến 7.5, 7.7 và 8.2 đến 8.9. Đây là lộ trình tới cuốn Phương trình vi phân và sai phân trong miền phức, hiện còn trong kế hoạch.
- Phương trình trên nửa đường thẳng: Mục 1.2, 1.3, 1.7, 1.8, 8.2 và 9.2 đến 9.8.
- Định thức Toeplitz: Mục 2.2, 2.4, 2.5, 2.8, 2.9 và 10.2 đến 10.9.
- Chỉ số: Mục 1.2, 1.3, 1.7, 1.8, 2.2, 2.4, 2.5, 2.8, 2.9, 6.2 đến 6.6, 8.2 đến 8.4 và 8.8. Tiếp theo là Mục 9.2, 10.2 đến 10.4 và 11.2 đến 11.9.
- Một khóa học một học kỳ: Mục 1.2 đến 1.4, 2.2 đến 2.5, 3.2 đến 3.5, 3.7, 5.2 đến 5.6 và 6.2 đến 6.6. Tiếp theo là Mục 7.2 đến 7.4, 8.2 đến 8.5, 10.2 đến 10.5, 11.2 đến 11.5 và 11.7. Khóa học kết thúc với Mục 12.2, 12.3 và 12.5.
