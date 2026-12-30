---
title: "Cách dùng cuốn sách này"
source: content/N23-special-functions-asymptotics-approximation/00-front/01-n23-how-to-use.md
source_hash: "ef3587f3"
translator: agent
reviewed_by: ""
---

Hãy cộng các số $1, \frac14, \frac19, \frac1{16}, \ldots$ cho tới khi đủ mười số. Tổng là 1.5497677. Chuỗi vô hạn có tổng $\frac{\pi^2}{6} = 1.6449341$, nên mười số hạng để lại một sai số gần bằng 0.1. Có một cách ít tốn công để làm tốt hơn. Hãy cộng $\frac1{10} - \frac1{200} + \frac1{6000}$ vào tổng của mười số hạng. Bây giờ sai số là $3.3 \cdot 10^{-7}$. Nếu chỉ lấy thêm số hạng của chuỗi, bạn cần khoảng ba triệu số hạng để có sai số cỡ này. Euler và Maclaurin đã biết ba số hạng hiệu chỉnh này từ đâu ra, và biết cách tìm các số hạng tiếp theo.

Các số hạng tiếp theo mang đến một điều bất ngờ. Lúc đầu các số hạng hiệu chỉnh nhỏ dần, rồi chúng lớn lên mãi, nên chuỗi của chúng phân kỳ. Chuỗi ấy vẫn là một công cụ tốt, nếu bạn dừng ở đúng chỗ. Tích phân $S(x) = \int_0^\infty \frac{e^{-t}}{1 + xt} \, dt$ là một ví dụ ngắn cho điều này. Chuỗi của nó là $1 - x + 2x^2 - 6x^3 + \cdots$, và chuỗi này phân kỳ với mọi $x > 0$. Tại $x = 0.1$, chín số hạng cho tích phân với sai số $1.9 \cdot 10^{-4}$. Mười lăm số hạng cho kết quả kém hơn, còn ba mươi số hạng cho $-65$ thay vì 0.9156. Cuốn sách nói một chuỗi như vậy thuộc về một hàm theo nghĩa nào, và nên dừng ở đâu.

Một tổng cũng có thể che mất điều bạn muốn biết. Có 78 498 số nguyên tố không vượt quá một triệu, và tại đó $\frac{x}{\ln x}$ cho 72 382. Thương của hai số là 1.084, và thương này giảm chậm về 1 khi $x$ tăng. Đó là định lý số nguyên tố. Một số trung bình có trọng trên các số nguyên tố thì dễ tính. Phần khó là đường trở về, từ trung bình về chính các số nguyên tố. Norbert Wiener đã tìm ra điều kiện để có một đường trở về như vậy, trong bài báo năm 1932 của ông. Trọng của phép lấy trung bình có một biến đổi Fourier, và biến đổi này không được có không điểm nào trên đường thẳng thực.

Định lý Wiener, cùng định lý số nguyên tố được suy ra từ nó, là cột mốc của cuốn sách. Cả hai có chứng minh đầy đủ ở Chương 4. Xung quanh chúng là các hàm trả lời những câu hỏi loại này: hàm gamma, các hàm siêu bội, các đa thức trực giao và các hàm Bessel. Hai chương nói về các phép biến đổi, và hai chương cuối nói về xấp xỉ bằng đa thức. @fig:n23-chapter-graph cho thấy con đường.

::: figure fig:n23-chapter-graph {fig=n23-front-chapter-graph width=0.95}
Mười ba chương của cuốn sách này, với tên ngắn, trong các khung của năm phần. Chương 4, được tô nền, chứa cột mốc. Chương này không có mũi tên, vì nó không dùng chương nào khác. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Một chương cũng có thể dùng các chương mà từ đó có một đường đi theo các mũi tên tới nó. Hình chỉ vẽ những mũi tên không thể thay bằng một đường đi khác theo các mũi tên. Thường thì chỉ cần vài mục của chương trước. Chẳng hạn, Chương 9 chỉ cần hai mục của Chương 1.
:::

## Vì sao nên đọc

Nhiều bài toán kết thúc bằng một tích phân, một tổng hoặc một phương trình vi phân mà không hàm sơ cấp nào giải được. Thường thì đáp án đã có tên. Đi cùng cái tên là một chuỗi cho các giá trị nhỏ, một công thức cho các giá trị lớn, một danh sách các không điểm và một cách tính. Khi đó một câu hỏi khó trở thành một câu hỏi ngắn. Các âm của một cái trống tròn được cho bởi các không điểm của các hàm Bessel. Chu kỳ của một con lắc là một bội của một hàm siêu bội theo góc lệch lớn nhất của nó. Nếu một phép tính gần đúng tích phân trên $[-1, 1]$ chỉ được dùng mười điểm, thì các điểm tốt nhất là các không điểm của một đa thức Legendre.

Các phương pháp còn quan trọng hơn danh sách các hàm. Một tích phân lớn cỡ nào nếu một tham số trong đó lớn? Một đa thức bậc 20 có thể tới gần một hàm cho trước đến mức nào? Một tổng có giới hạn không nếu các trung bình của nó có giới hạn? Cuốn sách trả lời bằng chứng minh, kèm theo các cận sai số mà bạn dùng được trong một chương trình.

Khi học xong cuốn sách, bạn có thể:

- chứng minh một đồng nhất thức cho hàm gamma từ phương trình hàm của nó và một tính chất về độ tăng hoặc về tính lồi;
- so sánh một tổng với một tích phân, và đưa ra một cận sai số cùng với dấu của sai số;
- nói khi nào một phương pháp khả tổng là chính quy, và tính giá trị mà phương pháp Abel, Borel hoặc Euler gán cho một chuỗi phân kỳ;
- chứng minh định lý Tauber của Wiener, và suy ra định lý số nguyên tố từ đó;
- viết một khai triển tiệm cận, nói nó có nghĩa gì, và dừng ở số hạng tốt nhất của nó;
- tìm độ lớn của một tích phân có tham số lớn, bằng phương pháp Laplace, phương pháp pha dừng và phương pháp đường dốc nhất;
- biến đổi một hàm siêu bội, và tìm dáng điệu của nó gần 1 và gần vô cùng;
- tìm hệ thức truy hồi, các không điểm và quy tắc Gauss của các đa thức trực giao của một độ đo;
- tính các hàm Bessel và các không điểm của chúng, với đối số nhỏ và với đối số lớn;
- nghịch đảo một biến đổi Laplace, Mellin hoặc Hankel, và đọc độ tăng của một hàm từ các cực điểm của biến đổi của nó;
- xác định một đa thức có phải là xấp xỉ tốt nhất của một hàm hay không, và tính xấp xỉ tốt nhất;
- nói xấp xỉ tốt nhất hội tụ nhanh đến đâu với một hàm có độ trơn cho trước, và đi ngược từ tốc độ về độ trơn.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ nhất cao học đã học xong N4 Phương trình vi phân thường và N8 Giải tích Fourier. Sách cũng dành cho người lớn tự học. Hai cuốn sách về sau dùng trực tiếp cuốn này. N25 nói về phương trình vi phân và sai phân trong miền phức, và N39 nói về xấp xỉ bằng các hàm hữu tỉ.

Về giải tích hàm, bạn chỉ cần vài sự kiện về không gian Hilbert, và bạn không cần lý thuyết số. Các sự kiện về số nguyên tố mà Chương 4 dùng được chứng minh ngay tại đó hoặc trong N5. Bạn cần những phần sau của các cuốn sách trước.

- Từ N4: Mục 2.7 về phép biến đổi Laplace, Mục 5.1 đến 5.3 về hệ tuyến tính và định thức Wronski, và Mục 6.2 đến 6.7 về nghiệm dạng chuỗi với các hàm Legendre, Hermite, Airy và Bessel. Bạn cũng cần Mục 8.3 về không điểm của các nghiệm.
- Từ N5: Mục 2.6 và 2.7 về lôgarit và lũy thừa, Mục 3.7 về định lý Cauchy, Chương 4 về công thức tích phân Cauchy, Mục 5.1 đến 5.3 về chuỗi Laurent, và Chương 6 về thặng dư. Bạn cũng cần Mục 7.2 đến 7.5 về không điểm của các hàm chỉnh hình, Mục 11.7 về định lý Hadamard, và Mục 12.4 đến 12.8 về hàm gamma và hàm zeta.
- Từ N6: Mục 3.6 về các độ đo Lebesgue-Stieltjes, Chương 6 về hội tụ bị trội, Chương 7 về các định lý Tonelli và Fubini, Mục 8.2 đến 8.6 về các không gian $L^p$, và Mục 10.6 về các hàm liên tục tuyệt đối.
- Từ N8: Mục 1.7 về chuỗi Fourier hội tụ tuyệt đối, Mục 2.4 đến 2.6 về các trung bình của một chuỗi Fourier, Mục 3.7 về các đa thức Bernoulli, Chương 5 về phép biến đổi Fourier, và Mục 7.3 và 7.4 về công thức tổng Poisson.
- Từ N3: Mục 5.4 và 5.5 về các hàm liên tục trên không gian compact, Chương 12 về các hàm có biến phân bị chặn, và Mục 14.6 và 14.7 về xấp xỉ bằng đa thức.
- Từ N7: Mục 2.5 về cơ sở trực chuẩn, và Mục 5.2 về định lý Banach-Steinhaus.
- Từ N1: Mục 12.4 đến 12.7 về tích phân suy rộng và hàm gamma, Mục 14.7 về các đa thức Bernstein, và Mục 15.6 về định lý Abel.

Những cuốn sách mà cuốn này dựa vào, trực tiếp hay gián tiếp, còn có N2, A1, A2, G1, F1, F3, và các cuốn của bậc phổ thông. Hãy làm bài kiểm tra @sec:n23-are-you-ready trước. Bài này mất khoảng 60 phút. Mỗi đáp án nêu tên mục dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình vẽ và một câu hỏi mà chương trả lời, trên một ví dụ với con số.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn sách trước mà chương dùng đến.
4. Các mục. Trong đó có các định nghĩa, các định lý với chứng minh đầy đủ, và các ví dụ tính với con số. Một chứng minh dài bắt đầu bằng kế hoạch của nó, nói bằng lời. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Thuật toán. Mỗi chương có các chương trình viết bằng ngôn ngữ Go. Ví dụ là hàm zeta với một cận sai số, một quy tắc Gauss tính từ một ma trận, hệ thức truy hồi Miller cho các hàm Bessel, và phương pháp thay điểm để tìm đa thức tốt nhất. Các chương trình nằm trong thư mục `examples/N23` của mã nguồn cuốn sách, cùng các phép thử kiểm tra những con số trong văn bản.
6. Lean. Lean là một chương trình máy tính kiểm tra từng bước của một chứng minh. Thư viện Mathlib của nó có định lý Bohr-Mollerup, phép nghịch đảo của biến đổi Mellin, và định lý Wiener-Ikehara. Chúng tôi không tìm thấy trong đó định lý Wiener cho $L^1(\mathbb{R})$, bổ đề Watson, biến đổi Hankel hay định lý Jackson. Vì vậy nhiều định lý của cuốn sách này vẫn đang chờ một chứng minh trong Mathlib. Sau nhiều phát biểu của cuốn sách này có một khung mang tên “Trong Lean”. Khung này cho biết tên của phát biểu trong Lean và phát biểu đó theo cách Lean đọc, và bạn có thể bỏ qua nó. Mỗi chương có một bài tập trong Lean. F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
9. Một bản tóm tắt.
10. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, nhiều bài lấy từ các bài báo gốc. Mỗi bài tập có lời giải hoặc gợi ý ở cuối chương của nó.

Một số định lý được phát biểu mà không chứng minh, vì chứng minh của chúng dài hoặc cần những công cụ mà cuốn sách này không có. Hai định lý trong số đó là định lý tích chập Titchmarsh và định lý cộng Graf cho các hàm Bessel. Mỗi lần như vậy, văn bản nói rõ rằng nó không đưa ra chứng minh, và nêu một nguồn. Không kết quả nào có chứng minh đầy đủ lại dựa vào một định lý như vậy.

Khi văn bản nói rằng một điều chưa ai biết, văn bản ghi rõ ngày. Một bản thảo chưa qua phản biện được nêu tên cùng với ngày của nó, và không chứng minh nào của cuốn sách dùng nó.

Mục cuối của mỗi chương có từ “Liên kết” trong tiêu đề. Mục ấy cho thấy chương đó gặp một cuốn sách khác ở chỗ nào. Không mục nào về sau dùng một mục như vậy.

## Cách đọc

Phần lớn các định lý của cuốn sách này so sánh hai đại lượng khi một biến tiến tới một giới hạn. Trước khi đọc một chứng minh, hãy đặt ba câu hỏi.

1. Biến nào thay đổi, và những biến nào cố định? Một công thức cho $x$ lớn và $\nu$ cố định có thể sai nếu $\nu$ tăng cùng với $x$. Từ “đều” cho biết một hằng số là đủ cho những giá trị nào.
2. Phần chính đến từ đâu? Với một tích phân, đó thường là một lân cận nhỏ của một điểm: một đầu mút, một điểm cực đại, hoặc một điểm yên ngựa. Với một biến đổi, đó là một cực điểm. Hãy tìm điểm ấy trước, rồi số hạng đầu của đáp án sẽ theo sau.
3. Cận sai số dùng gì? Một cận với con số có thể đưa vào một chương trình. Một cận với một hằng số không biết chỉ cho tốc độ.

Một vài đối tượng trở lại trong nhiều chương. Hãy thử mỗi định nghĩa mới trên chúng.

- Hàm gamma. Nó là một tích phân, một tích, một nghiệm của $f(x + 1) = x f(x)$, một thừa số trong nhiều khai triển, và là biến đổi Mellin của $e^{-x}$.
- Chuỗi $1 - 2 + 3 - 4 + \cdots$. Chuỗi này phân kỳ, và phương pháp Abel cho nó tổng $\frac14$.
- Tích phân $S(x)$ của trang đầu, với chuỗi phân kỳ của nó. Hãy thử mỗi phát biểu về khai triển tiệm cận trên nó trước.
- Hàm Bessel $J_0$. Nó cho hình dạng của một cái trống tròn ở âm thấp nhất. Nó có một chuỗi lũy thừa dùng tốt ở gần 0, và một khai triển dùng tốt ở xa.
- Các hàm $e^x$ và $\lvert x \rvert$ trên $[-1, 1]$. Hàm thứ nhất dễ xấp xỉ bằng đa thức, còn hàm thứ hai thì không, vì nó có một điểm gãy.

## Ký hiệu

Lôgarit tự nhiên của một số dương là $\ln x$. Với một số phức $z$ ngoài $(-\infty, 0]$, lôgarit chính là $\operatorname{Log} z$, và một lũy thừa là $z^s = e^{s \operatorname{Log} z}$. Hàm $\operatorname{Log} \Gamma$ là lôgarit liên tục của $\Gamma$ trên tập này nhận giá trị thực khi $z > 0$. Nó không phải lúc nào cũng là lôgarit chính của số $\Gamma(z)$. Tích $a (a + 1) \cdots (a + n - 1)$ là $(a)_n$, và số Bernoulli $B_1$ là $-\frac12$.

Biến đổi Fourier là $\hat f(\xi) = \int f(x) e^{-2\pi i x \xi} \, dx$, như trong N8. Biến đổi Laplace của $f$ là $\mathcal{L} f(s) = \int_0^\infty e^{-st} f(t) \, dt$, và biến đổi Mellin là $f^*(s) = \int_0^\infty f(x) x^{s-1} \, dx$. Tích trong $\langle f, g \rangle = \int \overline{f} g \, d\mu$ tuyến tính liên hợp theo $f$, như trong N7 và N8. N4 lấy liên hợp ở vị trí thứ hai. Mọi tích phân đều là tích phân Lebesgue, trừ khi văn bản nói “suy rộng”.

Dấu $\sim$ có hai cách dùng. Giữa hai hàm, $f \sim g$ nói rằng $\frac{f}{g}$ tiến tới 1. Với một chuỗi ở vế phải, $f \sim \sum a_n \varphi_n$ nói rằng chuỗi là một khai triển tiệm cận của $f$. Khi đó sai số sau $N$ số hạng là $O(\varphi_N)$ với mỗi $N$, còn bản thân chuỗi có thể phân kỳ.

Chữ $\psi$ là hàm digamma $\frac{\Gamma'}{\Gamma}$. Trong Chương 4, nó là tổng Chebyshev trên các lũy thừa của số nguyên tố, và văn bản nói rõ điều này. $P_n$ là đa thức Legendre với $P_n(1) = 1$, còn $p_n$ là đa thức trực chuẩn bậc $n$ của một độ đo cho trước. Sai số nhỏ nhất của một đa thức bậc không quá $n$ khi xấp xỉ $f$ là $E_n(f)$. Một tham chiếu như “N5, Mục 12.4” chỉ tới một mục của N5.

## Năm phần

Phần I, Chương 1 đến 4, nói về tổng và giới hạn. Chương 1 tìm những tính chất chọn ra hàm gamma trong mọi hàm có $f(x + 1) = x f(x)$. Chương 2 so sánh một tổng với một tích phân, và rút ra công thức Stirling trong mặt phẳng với một cận sai số. Chương 3 gán một giá trị cho nhiều chuỗi phân kỳ, và hỏi khi nào hai phương pháp phải cho cùng một giá trị. Chương 4 đi ngược từ trung bình về chính đại lượng đó, với định lý Wiener và định lý số nguyên tố.

Phần II, Chương 5 và 6, nói về tiệm cận. Chương 5 nói khai triển tiệm cận là gì, và chứng minh bổ đề Watson. Bổ đề này biến một chuỗi ở gần 0 thành một khai triển ở gần vô cùng. Chương 6 xét các tích phân có tham số lớn. Chương này dời đường lấy tích phân qua một điểm yên ngựa, và tìm dáng điệu của các hàm Airy ở cả hai phía của 0.

Phần III, Chương 7 đến 9, nói về các hàm đặc biệt. Chương 7 có các hàm siêu bội, một họ có ba tham số chứa lôgarit, arcsin và các tích phân eliptic. Chương 8 bắt đầu từ một độ đo và dựng các đa thức trực giao của nó, các không điểm của chúng và những quy tắc tốt nhất để tính gần đúng tích phân. Chương 9 nói về các hàm Bessel: các tích phân, độ lớn, các không điểm của chúng và các sóng trên một hình tròn.

Phần IV, Chương 10 và 11, nói về các phép biến đổi. Chương 10 chứng minh rằng biến đổi Laplace xác định hàm ban đầu, điều mà N4 đã dùng mà không chứng minh. Chương này nghịch đảo phép biến đổi bằng một tích phân trong mặt phẳng và bằng các đạo hàm trên đường thẳng thực. Chương 11 cho thấy các cực điểm của một biến đổi Mellin cho biết dáng điệu của một hàm ở gần 0. Chương kết thúc với biến đổi Hankel.

Phần V, Chương 12 và 13, nói về xấp xỉ. Chương 12 hỏi về xấp xỉ tốt nhất của một hàm bằng một đa thức, hoặc bằng một hàm của một không gian tổng quát hơn. Chương này chứng minh rằng xấp xỉ tốt nhất là duy nhất và chỉ ra cách tính nó. Trong Chương 13, bậc tăng lên. Các định lý Jackson và Bernstein nói rằng tốc độ của xấp xỉ tốt nhất và độ trơn của hàm xác định lẫn nhau.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn. Mỗi lộ trình chứa mọi mục mà các định nghĩa và chứng minh trong các mục của nó dùng đến, và chương trình của @fig:n23-chapter-graph kiểm tra điều này theo từng mục. Một số mục còn phát biểu một kết quả nằm ngoài lộ trình, hoặc nêu tên một kết quả như vậy để so sánh. Ở những chỗ ấy, chỉ cần phát biểu là đủ. Mục đầu tiên của mỗi chương là câu hỏi mở đầu của chương, và mục này ngắn, nên bạn hãy đọc cả nó.

- Cột mốc: Mục 4.2, 4.4, 4.5 và 4.7.
- Số nguyên tố, với hai chứng minh của định lý: Mục 4.2, 4.4, 4.5 và 4.7 đến 4.9.
- Chuỗi phân kỳ: Mục 1.3, 2.2, 2.3, 3.2 đến 3.9, 5.1, 5.2 và 5.8.
- Tích phân có tham số lớn: Mục 1.3, 1.7, 5.1 đến 5.6, 5.8 và 6.2 đến 6.6.
- Hàm đặc biệt: Mục 1.2 đến 1.4, 1.7, 2.2, 2.3, 2.5, 5.2, 5.3, 5.5, 5.6, 6.2, 6.3 và 6.5. Tiếp theo là Chương 7, 8 và 9.
- Các phép biến đổi: Mục 1.2 đến 1.4, 1.7, 1.8, 2.2 đến 2.5, 2.7, 5.2, 5.5, 5.6, 7.2, 8.2, 8.6 và 8.7. Tiếp theo là Mục 9.2, 9.3, 10.1 đến 10.5, 10.8, 10.9 và 11.1 đến 11.8.
- Xấp xỉ: Chương 12 và 13.
- Lộ trình tới N25 Phương trình vi phân và sai phân trong miền phức: Mục 1.2 đến 1.4, 1.7, 2.2, 2.3, 2.5 và 5.1 đến 5.8. Tiếp theo là Mục 6.2, 6.5, 6.6, 7.2 đến 7.5, 7.7 và 9.2 đến 9.4.
- Lộ trình tới N39 Xấp xỉ hữu tỉ: Chương 12, và Mục 13.2 đến 13.7 và 13.9.
- Một khóa học một học kỳ: Mục 1.2 đến 1.4, 1.7, 2.2 đến 2.5, 3.2, 3.4, 4.2, 4.4, 4.5 và 4.7. Tiếp theo là Mục 5.2, 5.3, 5.5, 5.6, 6.2, 6.5, 6.6, 7.2, 8.2 đến 8.4 và 8.7. Cuối cùng là Mục 9.2 đến 9.5, 12.2 đến 12.5, 13.2, 13.3, 13.5 và 13.6.
