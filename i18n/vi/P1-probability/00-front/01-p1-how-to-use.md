---
title: Cách dùng cuốn sách này
source: content/P1-probability/00-front/01-p1-how-to-use.md
source_hash: "1ab4e35d"
translator: agent
reviewed_by: ""
---

Một cuộc thăm dò hỏi những người được chọn ngẫu nhiên xem họ có ủng hộ một kế hoạch hay không. Cuộc thăm dò phải hỏi bao nhiêu người để tỉ lệ trong mẫu cách tỉ lệ thật không quá 3 điểm, với xác suất ít nhất 95 phần trăm? Bất đẳng thức Chebyshev trả lời 5556 (Mục 10.2), và bất đẳng thức Hoeffding trả lời 2050 (Mục 10.3). Định lý giới hạn trung tâm đưa con số xuống khoảng 1068, cỡ của các cuộc thăm dò thật, nhưng câu trả lời của nó là một giới hạn chứ không phải một cận (Mục 11.7). Từ năm 1875 đến năm 1894, quân đội Phổ đếm số binh sĩ bị ngựa đá chết. Trong 200 quân đoàn-năm, 109 không có ai chết và 65 có một người chết, còn phân phối Poisson với trung bình 0.61 dự đoán 108.67 và 66.29 (Mục 5.5). Cộng các số trên $n$ con xúc xắc, rồi đưa tổng về trung bình 0 và độ phân tán 1. Khoảng cách lớn nhất giữa biểu đồ cột của nó và đường cong chuẩn là 0.148 với một con xúc xắc, 0.033 với hai con, 0.0125 với năm con và 0.0032 với hai mươi con (Chương 11). Cuốn sách này giải thích từng con số đó. Cột mốc của nó là định lý giới hạn trung tâm. Mục 11.5 chứng minh định lý cho các biến có hàm sinh mômen hữu hạn gần 0 (@thm:clt-mgf), và Mục 11.6 phát biểu nó cho mọi phân phối có phương sai hữu hạn (@thm:clt). @fig:p1-chapter-graph cho thấy bốn phần của cuốn sách và cách chúng phụ thuộc vào nhau.

::: figure fig:p1-chapter-graph {fig=p1-front-chapter-graph width=0.95}
Mười ba chương của cuốn sách này trong bốn phần, với tên ngắn. Một mũi tên từ một phần đến một phần khác nói rằng một chương của phần thứ hai dùng một chương của phần thứ nhất. Một mũi tên suy ra được từ một chuỗi các mũi tên thì không được vẽ, nên Phần III cũng dùng Phần I, và Phần IV cũng dùng các Phần I và II. Phần I, được tô màu, là nền của mọi lộ trình đọc.
:::

## Vì sao nên đọc

Trong D1 Toán rời rạc, xác suất là phép đếm: xác suất của một biến cố là số kết quả của nó chia cho số mọi kết quả. Nhiều câu hỏi không vừa với khung này. Tung một đồng xu cho đến khi được mặt ngửa đầu tiên, và số lần tung không có cận trên. Chọn ngẫu nhiên một điểm trong $[0, 1]$, và mỗi điểm riêng lẻ có xác suất 0. Cuốn sách này dựng một khung chung cho tất cả các câu hỏi đó. Đó là khung của Kolmogorov, từ năm 1933: một tập các kết quả, một họ các biến cố đóng với hợp đếm được, và một xác suất cộng được trên đếm được các biến cố rời nhau. Chương 1 dựng khung, và phần còn lại của cuốn sách tính toán trong đó.

Cuốn sách không dựng lý thuyết độ đo, việc mà N6 Độ đo làm. Mục 1.8 cho thấy vì sao họ các biến cố không phải lúc nào cũng là họ mọi tập con: trên $[0, 1)$ có một tập mà không xác suất công bằng nào đo được. Sau đó cuốn sách tính toán với hai loại phân phối. Các phân phối rời rạc dùng tổng, với các chuỗi của N1 Giải tích. Các phân phối có mật độ dùng tích phân, với các tích phân Riemann suy rộng của N1. Một số định lý đúng cho mọi biến ngẫu nhiên, chẳng hạn tính tuyến tính của kỳ vọng, luật mạnh số lớn và sự tồn tại của kỳ vọng có điều kiện. Cuốn sách phát biểu mỗi định lý đó ở dạng tổng quát, chứng minh nó trong các trường hợp riêng, và nói chứng minh tổng quát nằm ở đâu trong N6. Các trường hợp riêng là hai loại phân phối, hoặc, với luật mạnh, các biến có mômen bậc bốn.

Cuốn sách cũng tính toán trên máy. Mỗi chương có các chương trình viết bằng ngôn ngữ Go mô phỏng các mô hình của chương, từ cây kim của Buffon đến một xích Markov. Một mô phỏng cho thấy một định lý đang hoạt động, và một định lý cho bạn biết nên tin một mô phỏng đến mức nào.

Khi đọc xong cuốn sách, bạn có thể:

- mô tả một phép thử ngẫu nhiên bằng một không gian xác suất, và chứng minh từ các tiên đề các quy tắc cho phần bù, hợp và giới hạn của các biến cố;
- tính xác suất có điều kiện bằng công thức xác suất toàn phần và công thức Bayes, quyết định xem các biến cố có độc lập hay không, và dùng các bổ đề của Borel và Cantelli;
- tìm hàm phân phối, hàm khối hoặc mật độ của một biến ngẫu nhiên và của một hàm của nó, và lấy mẫu một phân phối từ hàm phân vị của nó;
- tính kỳ vọng, phương sai và các mômen, và chặn phần đuôi bằng các bất đẳng thức Markov, Chebyshev và Jensen;
- nhận ra các phân phối nhị thức, hình học, siêu bội và Poisson, và các phân phối đều, mũ, chuẩn, gamma và beta, và tính toán với từng phân phối;
- làm việc với phân phối đồng thời, phân phối biên, hiệp phương sai và hệ số tương quan, phân phối của một tổng và phân phối chuẩn hai chiều;
- tính một kỳ vọng có điều kiện và dùng quy tắc tháp, công thức phương sai có điều kiện và đẳng thức Wald;
- dùng hàm sinh xác suất và hàm sinh mômen để tìm phân phối của một tổng và xác suất một quá trình phân nhánh tuyệt chủng;
- chứng minh luật yếu số lớn, dùng các cận của Chernoff và Hoeffding, và phát biểu và dùng luật mạnh;
- chứng minh định lý giới hạn trung tâm cho các biến có hàm sinh mômen, và dùng xấp xỉ chuẩn với một cận cho sai số của nó;
- tìm các lớp, chu kỳ và phân phối dừng của một xích Markov, và tính xác suất chạm và thời gian chạm trung bình;
- viết một mô phỏng, lấy mẫu các phân phối thông dụng bằng biến đổi ngược, bằng phép loại bỏ và bằng phương pháp của Box và Muller, và cho sai số của một ước lượng Monte Carlo.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ nhất đại học đã đọc N1 Giải tích và D1 Toán rời rạc. Nó cũng dành cho các kỹ sư, nhà khoa học và lập trình viên dùng xác suất và muốn biết chứng minh đằng sau các quy tắc. Người đọc đã biết các ý đầu tiên của S21 Đếm và xác suất sẽ gặp lại chúng ở đây, cùng với chứng minh. P2 Thống kê, P3 Lý thuyết xác suất và D12 Thuật toán bắt đầu từ cuốn sách này, và P5 Lý thuyết thông tin, C9 Mật mã học và T20 Thống kê số học cũng sẽ như vậy khi chúng được viết.

Bạn cần N1 và D1. Từ D1, bạn cần phép đếm với hệ số nhị thức và không gian xác suất hữu hạn của Chương 15, mà Chương 1 nhắc lại và Chương 2 phát triển thêm. Chương 12 dùng các đường đi, bậc và đồ thị hai phía của D1, các Chương 9 và 10, và các hệ thức truy hồi tuyến tính của D1, Chương 6. Từ N1, bạn cần chuỗi và hội tụ tuyệt đối, cho kỳ vọng của các phân phối rời rạc, và tích phân suy rộng, cho các phân phối có mật độ. Bạn cũng cần chuỗi lũy thừa cho các hàm sinh, và định lý Taylor, công thức Stirling và giới hạn $(1 + x/n)^n \to e^x$ cho các định lý giới hạn. Một số chương cũng dùng định lý cơ bản của giải tích, hàm lồi, định lý giá trị trung bình và tính liên tục đều. Cuốn sách cũng dùng ngôn ngữ của F1 Chứng minh, mà N1 và D1 cũng dùng. Chương 1 dùng tập hợp, các luật De Morgan và, ở Mục 1.8, quan hệ tương đương. Chương 3 dùng ảnh và nghịch ảnh, và Chương 12 dùng quan hệ tương đương và định lý Bézout.

Mỗi chương bắt đầu bằng một mục “Kiến thức cần có” ghi tên các chương và các phát biểu mà chương dùng. Chương 7 dùng tích phân kép trên các miền đơn giản của N2 Giải tích nhiều biến, và mỗi lần chương nói rõ nó dùng gì. Mục 7.6 phát biểu phép đổi biến trong mặt phẳng của N2, Chương 11, và Mục 13.5 dùng lại nó. Nếu bạn chưa đọc N2, hãy tạm tin các công thức này. Mục 8.5 và Mục 12.2 có các liên kết ngắn tới A1 Đại số tuyến tính, về phép chiếu trực giao và về ma trận. Không chương nào về sau cần đến các liên kết này. Hãy làm bài kiểm tra @sec:p1-are-you-ready trước. Bài này mất khoảng 40 phút. Mỗi đáp án ghi tên mục của N1, D1 hoặc F1 dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

Nhiều người đọc học môn này cùng người khác. Mười hai chương kết thúc phần bài tập bằng một phần có tên “Cùng trao đổi”. Phần này có các câu hỏi để thảo luận với một người bạn hoặc một nhóm. Vì sao chiều cao của người lớn gần với một phân phối chuẩn, còn thu nhập của họ thì không? Một xét nghiệm một bệnh có độ chính xác 95 phần trăm, và một bác sĩ đọc một kết quả dương tính thành mắc bệnh với xác suất 95 phần trăm: bác sĩ đã nhầm điều gì?

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một bài toán mà chương giải quyết, chẳng hạn dữ liệu ngựa đá hoặc diễn biến lâu dài của một bước ngẫu nhiên.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn sách trước mà chương dùng đến.
4. Các mục. Mỗi mục đưa ra các định nghĩa, các định lý với chứng minh đầy đủ, và các ví dụ giải sẵn với số liệu. Một định lý mà cuốn sách phát biểu không chứng minh thì nói rõ điều đó, và ghi tên cuốn sách chứng minh nó. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc, chẳng hạn đọc một mật độ như một xác suất.
5. Thuật toán. Mười hai thuật toán được viết bằng mã giả, từ cây kim của Buffon ở Chương 1 đến bộ sinh RANDU ở Chương 13. Các chương trình nằm trong thư mục `examples/P1` của mã nguồn cuốn sách, trong mô-đun `github.com/tamnd/math3-handbook/examples`. Có mười bốn gói, một gói cho mỗi chương và hai gói cho Chương 13, từ `buffon` đến `randu`. Mỗi gói có các bài kiểm thử so các mô phỏng của nó với các giá trị chính xác hoặc với các cận của các định lý. Các mô phỏng dùng một hạt giống cố định, nên mỗi lần chạy in ra cùng các con số. Các chương trình chỉ dùng thư viện chuẩn của Go.
6. Các khung có tên “Trong Lean”. Nhiều định lý của cuốn sách cũng được chứng minh trong Lean, một chương trình máy tính kiểm tra từng bước của một chứng minh, và phần lớn các mục có một khung như vậy. Thư viện của Lean phát biểu xác suất bằng ngôn ngữ của lý thuyết độ đo, nên các định lý của nó đúng cho mọi biến ngẫu nhiên. Khung ghi tên của định lý trong Lean và phát biểu của nó. Bạn có thể bỏ qua các khung này. Cuốn F1 dạy cách đọc chúng, bắt đầu từ Mục 1.6.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng và các sách khác.
9. Một bản tóm tắt, với một bảng các ký hiệu của chương và mục nơi mỗi ký hiệu được định nghĩa.
10. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, phần lớn lấy từ các bài báo kinh điển, chẳng hạn bài toán thư ký. Các bài tập có đánh dấu (Tính trên máy) yêu cầu bạn viết hoặc chạy một mô phỏng và so nó với lý thuyết. Các bài tập có đánh dấu (Lean) yêu cầu bạn hoàn thành một chứng minh ngắn trong Lean từ một định lý của thư viện của nó.

## Cách đọc

Hãy mô phỏng trước khi chứng minh. Trước khi đọc chứng minh rằng xác suất cây kim của Buffon cắt một đường kẻ là $\frac{2\ell}{\pi d}$, hãy thả một cây kim trên một sàn gỗ ghép một trăm lần, hoặc chạy chương trình `buffon`. Trước khi đọc Chương 11, hãy cộng các số trên mười con xúc xắc một nghìn lần và vẽ biểu đồ cột của các tổng. Một mô phỏng gợi ý điều gì đúng, nhưng vài trăm lần chạy không phân biệt được 0.37 với 0.38. Các định lý của các Chương 10 và 11 cho bạn biết cần bao nhiêu lần chạy.

Hãy viết ra không gian mẫu. Phần lớn các lỗi trong xác suất đến từ một mô hình không được viết ra. Trước khi tính một xác suất có điều kiện, hãy viết các kết quả và xác suất của chúng, hoặc vẽ một cây. Các câu đố của Mục 2.6 làm phần lớn mọi người bất ngờ cho đến khi mô hình được viết ra. Với một mô hình liên tục, hãy nói cái gì là đều, và trên tập nào. Nghịch lý Bertrand ở Mục 7.6 cho ba câu trả lời cho một câu hỏi, vì nó giấu ba mô hình.

Hãy làm trường hợp nhỏ bằng tay. Một định lý về $n$ phép thử độc lập trước hết là một định lý về hai phép thử. Trước khi đọc chứng minh của luật yếu, hãy tính trung bình và phương sai của số mặt ngửa trong bốn lần tung.

Hãy thử mỗi định lý với một phân phối làm nó sai. Luật số lớn cần một trung bình, và trung bình của một biến Cauchy không tồn tại. Định lý giới hạn trung tâm cần một phương sai hữu hạn. Định lý hội tụ của xích Markov cần một xích không tuần hoàn, và một bước ngẫu nhiên trên một vòng bốn trạng thái có chu kỳ 2. Mỗi giả thiết có mặt vì một phân phối nào đó làm định lý sai khi thiếu nó.

## Ký hiệu

Một không gian xác suất là $(\Omega, \mathcal{F}, \mathbb{P})$: một tập các kết quả, một σ-đại số các biến cố và một xác suất. $A^c$ là phần bù của một biến cố $A$, $\mathbf{1}_A$ là hàm chỉ thị của nó, và $\mathbb{P}(A \mid B)$ là xác suất của $A$ khi biết $B$. Với một biến ngẫu nhiên $X$, $F_X(x) = \mathbb{P}(X \le x)$ là hàm phân phối của nó và $F_X^{-1}$ là hàm phân vị của nó. $p_X(x) = \mathbb{P}(X = x)$ là hàm khối của nó khi $X$ rời rạc, và $f_X$ là mật độ của nó khi nó có mật độ. $\mathbb{E}[X]$ là kỳ vọng, $\operatorname{Var}(X)$ là phương sai, $\operatorname{Cov}(X, Y)$ là hiệp phương sai và $\rho(X, Y)$ là hệ số tương quan. $\mathbb{E}[X \mid Y]$ là kỳ vọng có điều kiện của $X$ khi biết $Y$, và nó là một biến ngẫu nhiên.

$X \sim \operatorname{Bin}(n, p)$ nói rằng $X$ có phân phối nhị thức. Các phân phối khác là $\operatorname{Ber}(p)$, $\operatorname{Geom}(p)$ trên $\{1, 2, \ldots\}$, $\operatorname{NegBin}(r, p)$, $\operatorname{Hyp}(N, K, n)$ và $\operatorname{Poisson}(\lambda)$, và $\operatorname{Unif}(a, b)$, $\operatorname{Exp}(\lambda)$ với cường độ $\lambda$, $\mathcal{N}(\mu, \sigma^2)$, $\operatorname{Gamma}(\alpha, \lambda)$, $\operatorname{Beta}(a, b)$ và $\operatorname{Cauchy}$. $\varphi$ và $\Phi$ là mật độ và hàm phân phối của $\mathcal{N}(0, 1)$. $G_X(s) = \mathbb{E}[s^X]$ là hàm sinh xác suất và $M_X(t) = \mathbb{E}[e^{tX}]$ là hàm sinh mômen. Với một dãy $X_1, X_2, \ldots$, $S_n = X_1 + \cdots + X_n$ và $\overline{X}_n = S_n / n$, và “i.i.d.” nghĩa là độc lập và cùng phân phối. $X_n \xrightarrow{\text{h.c.c.}} X$, $X_n \xrightarrow{\mathbb{P}} X$ và $X_n \xrightarrow{d} X$ là sự hội tụ hầu chắc chắn, theo xác suất và theo phân phối.

Với một xích Markov, $P(i, j)$ là xác suất của một bước từ $i$ sang $j$, $P^n(i, j)$ là xác suất của $n$ bước, và $\pi$ là một phân phối dừng, với $\pi P = \pi$. $\mathbb{P}_i$ và $\mathbb{E}_i$ là xác suất và kỳ vọng cho xích xuất phát từ $i$. $H_A$ là thời điểm chạm một tập $A$, $T_i$ là thời điểm quay lại $i$ và $d(i)$ là chu kỳ của $i$. Một tham chiếu như “N1, Mục 12.6” chỉ tới một mục của N1.

## Bốn phần

Phần I, các Chương 1 đến 4, đưa ra không gian xác suất và biến ngẫu nhiên. Chương 1 phát biểu các tiên đề, chứng minh tính liên tục của xác suất, và định nghĩa xác suất đều trên một khoảng, với cây kim của Buffon và tập Vitali. Chương 2 bàn về xác suất có điều kiện, công thức Bayes, tính độc lập và các bổ đề của Borel và Cantelli. Chương 3 định nghĩa biến ngẫu nhiên, phân phối của chúng, hàm phân phối, hàm khối và mật độ, và hàm phân vị. Chương 4 định nghĩa kỳ vọng, trước hết cho các phân phối rời rạc và các phân phối có mật độ, rồi trong trường hợp tổng quát. Chương chứng minh tính tuyến tính và các bất đẳng thức Markov, Chebyshev và Jensen.

Phần II, các Chương 5 đến 9, đưa ra các phân phối. Chương 5 bàn về các phân phối rời rạc kinh điển, với phân phối Poisson là phân phối của các biến cố hiếm. Chương 6 bàn về các phân phối đều, mũ, chuẩn, gamma và beta, các phân phối suy ra từ phân phối chuẩn, và cách lấy mẫu từ chúng. Chương 7 bàn về phân phối đồng thời, tổng, hiệp phương sai, nghịch lý Bertrand và phân phối chuẩn hai chiều. Chương 8 bàn về phân phối có điều kiện và kỳ vọng có điều kiện, với quy tắc tháp, dự đoán tốt nhất và đẳng thức Wald. Chương 9 bàn về hàm sinh xác suất và hàm sinh mômen, sự tuyệt chủng của một quá trình phân nhánh, và định lý nói rằng một hàm sinh mômen xác định phân phối.

Phần III, các Chương 10 và 11, đưa ra các định lý giới hạn. Chương 10 định nghĩa ba kiểu hội tụ. Chương chứng minh luật yếu số lớn và các cận của Chernoff và Hoeffding, và chứng minh luật mạnh cho các biến có mômen bậc bốn. Chương kết thúc bằng phép tích phân Monte Carlo và chứng minh của Bernstein cho định lý Weierstrass bằng các lần tung đồng xu. Chương 11 chứng minh định lý của de Moivre và Laplace. Chương chứng minh định lý giới hạn trung tâm, cột mốc của cuốn sách, cho các biến có hàm sinh mômen, từ một định lý liên tục mà P3 chứng minh. Chương phát biểu định lý cho mọi phân phối có phương sai hữu hạn. Chương áp dụng định lý cho các cuộc thăm dò và các khoảng tin cậy, và chặn sai số bằng định lý của Berry và Esseen, mà chương phát biểu không chứng minh.

Phần IV, các Chương 12 và 13, đưa ra các quá trình và mô phỏng. Chương 12 bàn về xích Markov: các lớp và chu kỳ, thời điểm chạm, hồi quy và định lý Pólya về bước ngẫu nhiên, các phân phối dừng, sự hội tụ và PageRank. Chương 13 dựng các mô phỏng: các bộ sinh số ngẫu nhiên, lấy mẫu bằng biến đổi ngược và bằng phép loại bỏ, sai số Monte Carlo, thuật toán Metropolis, và các phép kiểm định bắt được một bộ sinh tồi như RANDU.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn, và mỗi lộ trình dẫn tới một cuốn sách về sau hoặc tới một mục tiêu.

- Phần cốt lõi, cho mọi người đọc: Phần I, các Chương 1 đến 4. Mục 1.8 về tập Vitali có thể để lại sau, và không mục nào về sau cần đến nó.
- Lộ trình ngắn nhất tới cột mốc: các Chương 1 đến 7, các Mục 9.1, 9.2, 9.4 và 9.5, các Mục 10.1 và 10.2, rồi các Mục 11.1 đến 11.5. Khi thêm các Mục 10.3 đến 10.5, 11.6 và 11.7, đây cũng là một khóa học một học kỳ.
- Hướng tới D12 Thuật toán: các Chương 1 đến 5. D12 dùng kỳ vọng của Chương 4 và tính tuyến tính của nó, cho thời gian chạy của các thuật toán ngẫu nhiên, và bài kiểm tra của nó hỏi về phân phối hình học của Mục 5.2.
- Hướng tới P2 Thống kê: các Chương 1 đến 11, rồi Chương 13 trừ Mục 13.7. P2 trích dẫn các mục của mọi chương trừ Chương 12, và nó không dùng xích Markov.
- Xích Markov sớm: các Chương 1 đến 5, rồi các Mục 12.1 đến 12.7. Mục 12.8 dùng luật mạnh của Mục 10.4.
- Hướng tới P3 Lý thuyết xác suất: toàn bộ cuốn sách. P3 trích dẫn các mục của cả bốn phần, và nó chứng minh đầy đủ các định lý mà cuốn sách này phát biểu ở dạng tổng quát và chứng minh trong các trường hợp riêng.

Chương 9 có thể đọc trước Chương 8, với một ngoại lệ. Các Mục 9.2 và 9.3 dùng đẳng thức Wald của Mục 8.7, cho trung bình của một tổng có số số hạng ngẫu nhiên. Nếu bạn đọc Chương 9 trước, hãy tạm tin đẳng thức đó và kiểm tra chứng minh của nó khi tới Chương 8.
