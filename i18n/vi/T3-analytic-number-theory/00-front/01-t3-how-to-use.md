---
title: "Cách dùng cuốn sách này"
source: content/T3-analytic-number-theory/00-front/01-t3-how-to-use.md
source_hash: "a45157dd"
translator: agent
reviewed_by: ""
---

Có 78 498 số nguyên tố nhỏ hơn một triệu. Hãy chia mỗi số đó cho 7 và xếp chúng theo số dư. Riêng số nguyên tố 7 có số dư 0. Các số nguyên tố còn lại rơi vào sáu lớp, với số lượng 13 063, 13 065, 13 105, 13 069, 13 105 và 13 090. Không quy tắc nào về số nguyên tố nhắc đến số 7. Vậy mà sáu lớp bằng nhau với sai khác không quá 42 số nguyên tố.

Bây giờ hãy chia cho 997. Có 996 lớp, và nếu chia đều thì mỗi lớp được khoảng 79 số nguyên tố. Lớp của 951 chỉ được 60, còn lớp của 979 được 95. Vậy các phần vẫn có cùng cỡ, nhưng các sai số lớn nhất giờ đã bằng khoảng một phần tư của mỗi phần. Với số chia lớn hơn, tình hình xấu đi. Chẳng hạn, chưa có chứng minh nào cho thấy mọi số chia $q$ gần căn bậc ba của cận đều cho kết quả tốt.

Cuốn sách này chứng minh rằng hầu hết chúng cho kết quả tốt. Hãy lấy mọi số chia $q$ cho tới gần căn bậc hai của $x$, với mỗi $q$ lấy lớp nguyên tố cùng nhau với $q$ có sai số lớn nhất, và cộng các sai số này lại. Tổng nhỏ hơn nhiều so với số các số nguyên tố không vượt quá $x$. Đó là định lý Bombieri và Vinogradov, cột mốc của cuốn sách này. Nhiều chứng minh về số nguyên tố tưởng như cần giả thuyết Riemann tổng quát thật ra chỉ cần định lý này. @fig:t3-chapter-graph cho thấy mười hai chương của cuốn sách trong bốn phần và cách chúng phụ thuộc vào nhau.

::: figure fig:t3-chapter-graph {fig=t3-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này, với tên ngắn, trong các khung của bốn phần. Chương 11, có ô tô màu, chứa cột mốc. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Một chương cũng dùng các chương mà từ đó có một đường đi theo các mũi tên tới nó. Chứng minh của cột mốc dùng các mục của mỗi chương trong các Chương 1 đến 10, nhưng chỉ vài mục của mỗi chương, và các lộ trình đọc dưới đây có tính đến điều này. Hình chỉ vẽ những mũi tên không được cho bởi một đường đi khác theo các mũi tên.
:::

## Vì sao nên đọc

Các số nguyên tố được định nghĩa bằng phép nhân, còn phần lớn các câu hỏi về chúng là về độ lớn: có bao nhiêu số nguyên tố không vượt quá $x$, chúng cách nhau bao xa, chúng được chia cho các lớp modulo $q$ thế nào? Đại số không trả lời những câu hỏi như vậy. Dirichlet đưa các số nguyên tố vào một hàm của một biến thực. Riemann cho biến đó là số phức, và ông đọc được số các số nguyên tố từ các không điểm và cực điểm của hàm.

Phương pháp này có cái giá của nó. Các không điểm khó tìm, và với một số không điểm, ta chỉ biết rằng chúng không quá gần một đường thẳng nào đó. Cuốn sách này cho thấy từ chút ít điều đã biết đó suy ra được bao nhiêu điều. Sách cũng cho thấy một trung bình trên nhiều môđun có thể thay cho điều chưa biết về một môđun như thế nào.

Khi học xong cuốn sách, bạn có thể:

- đi lại giữa một dãy số, các tổng của nó và chuỗi Dirichlet của nó;
- tìm giá trị trung bình của các hàm số học, và chứng minh các định lý Mertens;
- cho cận của hàm zeta trong dải tới hạn, và tính nó với sai số đã biết;
- chứng minh định lý số nguyên tố, lúc đầu không có số hạng sai số rồi sau đó có số hạng sai số;
- làm việc với các đặc trưng modulo $q$, các tổng Gauss và các hàm L của chúng;
- chứng minh định lý Dirichlet về số nguyên tố trong cấp số cộng, và dạng tiệm cận của nó;
- viết các số nguyên tố thành một tổng các sóng trên các không điểm, và nói giả thuyết Riemann cho điều gì;
- dùng định lý Siegel và Walfisz, và nói vì sao không ai tính được các hằng số của nó;
- cho cận của các tổng mũ bằng các phương pháp của Weyl, van der Corput và Vinogradov;
- chứng minh bất đẳng thức sàng lớn và định lý Bombieri và Vinogradov, và dùng chúng;
- nói những gì đã biết về giả thuyết Riemann tính đến năm 2026.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ nhất của chương trình sau đại học đã học xong T1 Lý thuyết số sơ cấp và N5 Giải tích phức. Người lớn tự học ở nhà cũng dùng được sách, vì mỗi bài tập có lời giải hoặc gợi ý. T7 Dạng modula, T9 Phương pháp sàng, T18 Hàm zeta Riemann và T19 Phương pháp đường tròn bắt đầu từ cuốn sách này.

Bạn không cần tích phân Lebesgue, giải tích Fourier hay trường số. Ở chỗ nào cuốn sách cần một sự kiện của giải tích Fourier, sách chứng minh nó. Bạn cần những phần sau của các cuốn sách trước.

- Từ T1: đồng dư và định lý phần dư Trung Hoa ở Chương 1, căn nguyên thủy ở Chương 2, và các ký hiệu Legendre và Jacobi ở Chương 3 và 4. Trên hết, bạn cần Chương 5 về các hàm số học và Chương 10 về các cận Chebyshev. Mục 1.7 còn dùng số cách viết $n$ thành tổng của hai bình phương, từ Chương 6.
- Từ N5: tích phân chu tuyến và thặng dư ở Chương 3 đến 7, và bổ đề Schwarz ở Mục 9.5. Bạn cũng cần công thức Jensen và định lý Hadamard ở Chương 11, và các hàm gamma và zeta ở Chương 12.
- Từ N3: hội tụ đều ở Chương 7, tích phân Riemann-Stieltjes ở Chương 12, và tính trù mật của các đa thức lượng giác ở Chương 14.
- Từ N2: định lý Fubini trên một hình hộp, và đạo hàm của một tích phân có tham số.
- Từ N1: các số điều hòa và hằng số Euler.

Các cuốn sách mà cuốn sách này dựa vào, trực tiếp hay gián tiếp, còn gồm A1, F1 và các cuốn sách phổ thông. Hãy làm bài kiểm tra @sec:t3-are-you-ready trước. Bài này mất khoảng 60 phút. Mỗi đáp án nêu tên mục dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một câu hỏi với các con số. Thường đó là một bảng đặt một số đếm chính xác bên cạnh một công thức đơn giản, và chương giải thích sự khác nhau giữa hai bên.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn sách trước mà chương dùng đến.
4. Các mục. Một ước lượng được gặp lần đầu qua các con số. Sau đó là các định nghĩa, các định lý với chứng minh đầy đủ, và thêm ví dụ. Một chứng minh dài bắt đầu bằng kế hoạch của nó, nói bằng lời. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Thuật toán. Mỗi chương đưa ra các thuật toán cùng chương trình viết bằng ngôn ngữ Go. Ví dụ là một sàng làm việc theo từng khối, hàm zeta với một cận cho sai số, các số nguyên tố tính từ các không điểm, và sai số lớn nhất cho mọi môđun cùng một lúc. Các chương trình nằm trong thư mục `examples/T3` của mã nguồn cuốn sách, cùng các phép thử kiểm tra các số của chúng.
6. Lean. Lean là một chương trình máy tính kiểm tra từng bước của một chứng minh. Thư viện Mathlib của nó có các phương trình hàm của $\zeta(s)$ và $L(s, \chi)$, định lý Dirichlet và định lý số nguyên tố không có số hạng sai số, kể cả cho một lớp modulo $q$. Nó không có miền không chứa không điểm, không có sàng lớn và không có định lý Siegel và Walfisz, nên phần lớn các định lý của những chương sau vẫn đang chờ một chứng minh hình thức. Mỗi chương có một bài tập trong Lean. F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
9. Một bản tóm tắt.
10. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, nhiều bài lấy từ các bài báo gốc. Mỗi bài tập có lời giải hoặc gợi ý ở cuối chương của nó.

Một vài định lý được phát biểu mà không chứng minh, vì chứng minh của chúng cần các công cụ khác hoặc cần cả một cuốn sách riêng. Miền không chứa không điểm của Vinogradov và Korobov và cận Weil cho các tổng Kloosterman là hai trong số đó. Văn bản đánh dấu từng định lý như vậy và nói nơi tìm chứng minh của nó. Bảy chương kết thúc bằng một mục có tiêu đề bắt đầu bằng “Liên kết”, và mục cuối của các Chương 10, 11 và 12 nhìn tới một cuốn sách đang được dự định. Mỗi mục trong mười mục này cho thấy nơi chương gặp một cuốn sách mà cuốn sách này không dựa vào. Đó là T2 Lý thuyết số đại số, T9 Phương pháp sàng, T18 Hàm zeta Riemann, N7 Giải tích hàm, N8 Giải tích Fourier và N10 Hệ động lực. Không mục nào về sau của cuốn sách này dùng một trong mười mục này.

## Cách đọc

Phần lớn các chứng minh của cuốn sách này kết thúc bằng một ước lượng như “tổng bằng $x + O(x/\log x)$”. Hãy đọc mỗi chứng minh với một cây bút chì, và đặt ba câu hỏi cho mỗi ước lượng.

Thứ nhất, nó có tốt hơn cận tầm thường không? Một tổng của $N$ số có giá trị tuyệt đối 1 có giá trị tuyệt đối không vượt quá $N$. Ước lượng chỉ nói được điều gì đó trong khoảng mà nó nhỏ hơn cận này. Hãy tìm khoảng đó trước khi bạn đọc chứng minh.

Thứ hai, hằng số phụ thuộc vào những gì? Văn bản viết $O_A(\cdot)$ hoặc $O_\varepsilon(\cdot)$ khi nó phụ thuộc vào một chữ. Khi có một môđun $q$ trong phát biểu, hãy hỏi hằng số có phụ thuộc vào $q$ không. Toàn bộ Chương 8 nói về câu hỏi này.

Thứ ba, chứng minh có cho một con số cho hằng số không? Nếu có, hằng số được gọi là hữu hiệu. Các hằng số trong định lý Siegel không hữu hiệu: ta biết rằng chúng tồn tại, nhưng chứng minh không cho ta biết một giá trị nào.

Một vài con số trở lại trong nhiều chương. Hãy thử mỗi định lý mới trên chúng.

- Các số nguyên tố nhỏ hơn một triệu, và các lớp của chúng modulo một số $q$ nhỏ.
- Không điểm đầu tiên của hàm zeta, $\frac12 + 14.1347\ldots i$. Sóng của nó là sóng lớn nhất trong các số nguyên tố.
- Đặc trưng modulo 4 bằng 1 tại $4k + 1$ và bằng $-1$ tại $4k + 3$. Hàm L của nó có giá trị $\pi/4$ tại 1.
- Biệt thức $-163$. Hàm L của nó có một giá trị nhỏ khác thường tại 1, và có một không điểm ở độ cao 0.2029, gần trục thực.

## Ký hiệu

$\log$ là lôgarit tự nhiên, như trong T1. Chữ $p$ luôn là một số nguyên tố, còn $n$, $m$ và $d$ là các số nguyên dương. Một biến phức là $s = \sigma + it$, với $\sigma$ và $t$ thực. Một không điểm của $\zeta(s)$ hoặc $L(s, \chi)$ trong dải tới hạn là $\rho = \beta_\rho + i\gamma_\rho$. Chỉ số dưới luôn được giữ, vì $\gamma$ không có chỉ số dưới là hằng số Euler.

$\Lambda$, $\mu$, $\tau$, $\varphi$ và $\omega$ là các hàm của T1: hàm von Mangoldt, hàm Möbius, số các ước, hàm Euler và số các ước nguyên tố. $\pi(x)$ là số các số nguyên tố không vượt quá $x$, $\theta(x)$ là tổng của $\log p$ trên các số đó, và $\psi(x)$ là tổng của $\Lambda(n)$ với $n \le x$. Tích phân lôgarit $\operatorname{li}(x)$ là tích phân của $1/\log t$ từ 2 đến $x$. Với lớp của $a$ modulo $q$, ta viết $\pi(x; q, a)$ và $\psi(x; q, a)$.

Một đặc trưng modulo $q$ là $\chi$, đặc trưng chính là $\chi_0$, và $g(\chi)$ là tổng Gauss. Nhiều sách viết $\tau(\chi)$ cho nó. Ta đặt $e(x) = e^{2\pi i x}$, và $\lVert x \rVert$ là khoảng cách từ số thực $x$ tới số nguyên gần nhất.

$f(x) = O(g(x))$ nói rằng $|f(x)| \le C g(x)$ trong khoảng mà văn bản nêu, với một hằng số $C$. $f(x) = o(g(x))$ nói rằng $f(x)/g(x)$ tiến tới 0, và $f(x) \sim g(x)$ nói rằng nó tiến tới 1. Các chữ $c$ và $C$ là các hằng số dương có thể thay đổi từ dòng này sang dòng khác. Nhiều bài báo viết $f \ll g$ cho $f = O(g)$. Cuốn sách này không dùng ký hiệu đó.

Một tham chiếu như “N5, Mục 12.7” chỉ tới một mục của N5.

## Bốn phần

Phần I, Chương 1 đến 3, đi từ các tổng trên các số nguyên tới định lý số nguyên tố. Chương 1 biến một dãy số thành một chuỗi Dirichlet và tìm các giá trị trung bình mà không cần giải tích phức. Chương 2 nghiên cứu độ lớn của hàm zeta trong dải tới hạn và viết nó thành một tích trên các không điểm của nó. Chương 3 chứng minh định lý số nguyên tố bằng một tích phân chu tuyến ngắn. Phần II, Chương 4 và 5, làm điều tương tự cho các lớp modulo $q$. Chương 4 có các đặc trưng, các tổng Gauss và các hàm L của chúng. Chương 5 chứng minh định lý Dirichlet, và chứng minh rằng trong giới hạn, các lớp được những phần bằng nhau.

Phần III, Chương 6 đến 8, hỏi sai số lớn đến đâu. Chương 6 tìm các miền không có không điểm. Chương 7 viết các số nguyên tố thành một tổng trên các không điểm và rút ra số hạng sai số từ miền đó. Chương 8 cho môđun tăng cùng $x$, và chứng minh định lý Siegel và Walfisz.

Phần IV, Chương 9 đến 12, thay điều chưa biết về một không điểm bằng một trung bình trên nhiều tổng. Chương 9 cho cận của các tổng của $e(f(n))$ trên các số nguyên và trên các số nguyên tố. Chương 10 chứng minh bất đẳng thức sàng lớn, cho cận của nhiều tổng như vậy cùng một lúc. Chương 11 kết hợp cả hai trong chứng minh của cột mốc. Chương 12 nói về giả thuyết Riemann: các dạng khác của nó, những gì đã chứng minh được về các không điểm, và những gì suy ra từ nó.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn. Mỗi lộ trình chứa mọi mục mà các mục của nó dùng đến, và chương trình của @fig:t3-chapter-graph kiểm tra điều này theo từng mục.

- Cột mốc: Mục 1.1 đến 1.6, 2.1 đến 2.6, 2.8, 3.1, 3.2, 4.1 đến 4.8 và 5.1 đến 5.4. Tiếp theo là Mục 6.1 đến 6.7, 7.2 đến 7.7, 8.2, 8.3, 8.5 và 8.6. Phần cuối là Mục 9.1, 9.2, 9.6, 10.1 đến 10.3, 10.5, 10.8 và 11.1 đến 11.4.
- Lộ trình tới T9 Phương pháp sàng: lộ trình của cột mốc, cùng Mục 1.7, 1.8, 10.4, 10.6, 10.7 và 11.5 đến 11.8.
- Lộ trình tới T7 Dạng modula: Mục 1.1 đến 1.6, 2.1 đến 2.5, 4.1 đến 4.7, 7.2, 9.1, 9.2 và 9.8.
- Lộ trình tới T18 Hàm zeta Riemann: Mục 1.1 đến 1.8, 2.1 đến 2.8, 3.1 đến 3.4, 3.6 và 3.8. Tiếp theo là Mục 4.1 đến 4.8, 5.1 đến 5.4, 6.1 đến 6.8, 7.2 đến 7.8, 9.1, 9.2, 9.4 và 9.5. Phần cuối là Mục 10.1 đến 10.3, 10.6 và 12.1 đến 12.6.
- Lộ trình tới T19 Phương pháp đường tròn: lộ trình của cột mốc cho tới Mục 8.6, và Mục 9.1 đến 9.3, 9.6 và 9.7.
- Một khóa học một học kỳ: Chương 1 đến 3, và Mục 4.1 đến 4.8, 5.1 đến 5.6, 6.1 đến 6.4 và 7.1 đến 7.6. Khóa học kết thúc bằng định lý số nguyên tố có số hạng sai số.
