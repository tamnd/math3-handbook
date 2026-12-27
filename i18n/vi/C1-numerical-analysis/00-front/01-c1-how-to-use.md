---
title: Cách dùng cuốn sách này
source: content/C1-numerical-analysis/00-front/01-c1-how-to-use.md
source_hash: "a5f15972"
translator: agent
reviewed_by: ""
---

Trong máy tính, $0.1 + 0.2$ không bằng $0.3$. Công thức nghiệm của phương trình bậc hai, gõ vào đúng như nó được viết, có thể làm mất mọi chữ số của nghiệm nhỏ. Phương pháp Newton tìm $\sqrt{2}$ đến 16 chữ số trong năm bước, nhưng cùng phương pháp đó trên một đa thức có nghiệm kép cần khoảng năm mươi bước cho cùng số chữ số. Đa thức đi qua 21 giá trị cách đều của hàm $1/(1 + 25x^2)$ sai gần 60 ở gần hai đầu khoảng. Đa thức đi qua 21 điểm được chọn tốt sai ít hơn 0.02 ở mọi nơi. Phép khử không đổi chỗ hàng giải một hệ hai phương trình có nghiệm gần $(1, 1)$, và nó cho $(0, 1)$. Một bước Euler hiện hơi dài quá một chút làm nghiệm tính được của một phương trình tắt dần tăng không bị chặn. Một phương pháp hai bước trông chính xác hơn mọi phương pháp khác cùng loại cho một số gần $-4 \cdot 10^{20}$ sau 40 bước trên phương trình $y' = y$, trong khi giá trị đúng là khoảng 55. Cuốn sách này dạy vì sao mỗi điều trên xảy ra, và cách tính để nó không xảy ra. Cột mốc của sách là một cặp định lý của Germund Dahlquist. Một phương pháp đa bước tuyến tính hội tụ khi và chỉ khi nó nhất quán và có tính ổn định không. Một phương pháp đa bước tuyến tính ổn định với mọi bài toán tuyến tính tắt dần có bậc không quá 2. @fig:c1-chapter-graph cho thấy bốn phần của cuốn sách và cách chúng phụ thuộc vào nhau.

::: figure fig:c1-chapter-graph {fig=c1-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này trong bốn phần, với tên ngắn. Mọi phần đều dùng Phần I, nên Phần I được vẽ thành một dải nằm dưới các phần khác. Một mũi tên từ một phần đến một phần khác nói rằng một chương của phần thứ hai dùng một chương của phần thứ nhất. Phần II được Phần III và Phần IV dùng, còn Phần III được Phần IV dùng.
:::

## Vì sao nên đọc

N1 Giải tích kết thúc bằng một cái nhìn đầu tiên về các phương pháp số: số dấu phẩy động, phương pháp chia đôi, điểm bất động, phương pháp Newton, công thức hình thang và công thức Simpson, ngoại suy Richardson và phương pháp Euler. A1 và A2 thêm phép khử, phân tích QR, số điều kiện, phương pháp lũy thừa và phương pháp gradient liên hợp. Cuốn sách này đi tiếp từ đó. Mỗi phương pháp đi kèm một chứng minh về tốc độ hội tụ hoặc độ lớn sai số của nó. Nó cũng đi kèm một lần chạy với số thật cho thấy chứng minh hoạt động ra sao, và một chương trình mà bạn có thể chạy và sửa. Sách cũng đặt ra một câu hỏi mà các cuốn trước bỏ ngỏ: khi một đáp số tính được bị sai, lỗi nằm ở bài toán hay ở phương pháp? Các từ cho điều này là tính điều kiện và tính ổn định, và Chương 1 định nghĩa chúng. Mọi chương sau đều dùng chúng.

Học xong cuốn sách, bạn có thể:

- mô hình hóa số học dấu phẩy động, chặn sai số làm tròn của tổng, tích và giá trị của đa thức, và phân biệt một bài toán có điều kiện xấu với một thuật toán không ổn định;
- giải một phương trình, và một hệ phương trình, bằng phương pháp kẹp nghiệm, phép lặp điểm bất động, phương pháp Newton và phương pháp cát tuyến, và chứng minh bậc hội tụ của mỗi phương pháp;
- nội suy bằng công thức trọng tâm, chặn sai số, giải thích hiện tượng Runge bằng hằng số Lebesgue, và dùng điểm Chebyshev và spline bậc ba;
- chứng minh định lý dao động đều, tính xấp xỉ bình phương tối thiểu và xấp xỉ minimax, và đọc độ trơn của một hàm từ tốc độ giảm của các hệ số Chebyshev của nó;
- nội suy dữ liệu tuần hoàn bằng tổng các hàm sin và côsin, suy ra biến đổi Fourier nhanh, và dùng nó cho tích chập, cho đạo hàm và cho hệ số Chebyshev;
- tính đạo hàm và tích phân bằng số với bước đúng, chứng minh sai số của các công thức Newton-Cotes và công thức Gauss, và viết một chương trình cầu phương thích nghi;
- giải hệ tuyến tính bằng phép khử có chọn trụ, giải thích định lý Wilkinson về sai số ngược của nó, và dùng cấu trúc băng và cấu trúc thưa;
- giải các hệ thưa lớn bằng phương pháp Jacobi, Gauss-Seidel, giảm dư liên tiếp và gradient liên hợp có tiền điều kiện, và dự đoán tốc độ từ phổ;
- tính trị riêng bằng phương pháp lũy thừa, phép lặp nghịch đảo, phép lặp thương Rayleigh, thuật toán QR và dãy Sturm, và cho biết một trị riêng được xác định tốt đến đâu;
- giải bài toán giá trị ban đầu bằng phương pháp Runge-Kutta và phương pháp đa bước có điều khiển cỡ bước, chứng minh rằng chúng hội tụ, và chọn một phương pháp ẩn cho một bài toán cứng;
- phát biểu và chứng minh định lý tương đương của Dahlquist và rào cản Dahlquist thứ hai.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ hai đại học đã học xong N2 Giải tích nhiều biến và A2 Đại số tuyến tính nâng cao, và do đó cả N1 Giải tích, A1 Đại số tuyến tính và F1 Chứng minh. Sách cũng dành cho kỹ sư, nhà khoa học và lập trình viên dùng phần mềm số và muốn biết vì sao nó hoạt động và khi nào nó thất bại. C3 Đại số tuyến tính số và C13 Phương pháp Monte Carlo bắt đầu từ nó, và qua C3 nó dẫn tới C10 Phương trình đạo hàm riêng số.

Bạn cần N2 và A2, và qua chúng là N1, A1 và F1. Cuốn sách này dùng một số chương của chúng nhiều nhất. Từ N1, sách dùng Chương 8 về định lý giá trị trung bình, Chương 9 về định lý Taylor với phần dư và Chương 13 về các phương pháp số. Sách cũng dùng Chương 14 về hội tụ đều và định lý xấp xỉ Weierstrass, và Chương 17 về phương trình vi phân. Từ N2, sách dùng Chương 1 về chuẩn và Chương 4 và 5 về đạo hàm của một ánh xạ của $\mathbb{R}^n$. Từ A1, sách dùng Chương 2 và 3 về phép khử và phân tích LU, và Mục 8.8 về phương pháp lũy thừa. Sách cũng dùng Chương 10 đến 13 về tính trực giao, bình phương tối thiểu, ma trận đối xứng và số điều kiện. Từ A2, sách dùng Chương 7 về ma trận đồng hành và Mục 8.7 về biến đổi Fourier rời rạc. Sách cũng dùng Chương 13 về bán kính phổ và về các cận của trị riêng, và Chương 14 về những bước đầu của đại số tuyến tính số. Nhiều bạn đọc cũng đã đọc N3 Giải tích thực, D12 Thuật toán và P1 Xác suất. Cuốn sách này không cần chúng, nhưng nó chỉ ra nơi chúng gặp nhau. Hãy làm bài kiểm tra @sec:c1-are-you-ready trước. Bài này mất khoảng 45 phút. Mỗi đáp án nêu tên mục dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một bài toán mà chương giải quyết.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn trước mà chương dùng đến.
4. Các mục. Mỗi mục bắt đầu bằng một phép tính nhỏ mà bạn có thể theo dõi với một máy tính bỏ túi hoặc một chương trình ngắn: $\sqrt{2}$ bằng bốn phương pháp, một hàm được lấy mẫu tại mười một điểm, một hệ ba phương trình. Sau đó mục đưa ra định nghĩa, thuật toán, định lý với chứng minh đầy đủ, và thêm ví dụ. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc. Một khung mang tên “Trong Lean” cho biết tên trong Lean của phát biểu ở phía trên nó và phát biểu đó theo cách Lean đọc, và bạn có thể bỏ qua khung này. Lean là một chương trình máy tính kiểm tra từng bước của một chứng minh, và F1 dạy cách đọc nó, bắt đầu từ Mục 1.6.
5. Thuật toán. Mỗi thuật toán được viết bằng mã giả và thành một chương trình bằng ngôn ngữ Go. Các chương trình nằm trong thư mục `examples/C1` của mã nguồn cuốn sách. Mỗi gói có các phép thử kiểm tra chương trình với các đáp số đã biết và với các cận sai số của các định lý. Các chương trình chỉ dùng thư viện chuẩn của Go, nên bạn không cần gì khác để chạy chúng.
6. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
7. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau và trong phần mềm, và các sách khác.
8. Một bản tóm tắt.
9. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, một số lấy từ các bài báo nghiên cứu và các cuốn sách kinh điển. Các bài tập có ghi (Tính trên máy) yêu cầu bạn chạy một chương trình của chương, sửa nó, và giải thích điều bạn thấy. Mỗi bài tập có lời giải hoặc gợi ý ở cuối chương của nó.

## Cách đọc

Một phương pháp số có ba điều cần hiểu: nó tính gì, sai số của nó lớn đến đâu, và nó tốn bao nhiêu. Trước khi đọc một chứng minh, hãy chạy phương pháp trên ví dụ nhỏ của mục, và theo dõi sai số từ bước này sang bước khác. Với một phép lặp, một chứng minh về bậc $p > 1$ nói rằng số chữ số đúng tăng lên khoảng $p$ lần ở mỗi bước. Với một công thức có bước $h$, nó nói rằng sai số giảm $2^p$ lần khi bước được chia đôi. Hãy kiểm tra điều này trên các con số. Sau khi đọc một chứng minh, hãy gấp sách lại và viết lại chứng minh bằng lời của chính bạn.

Sau đó hãy chạy chương trình Go, và so sánh điều nó đo được với điều định lý nói. Phần lớn các hình của cuốn sách này là đồ thị của các lần chạy thật, với sai số trên thang lôgarit, và độ dốc mà định lý dự đoán được vẽ cạnh đường cong đo được. Khi hai thứ không khớp nhau, luôn có lý do: hàm không đủ trơn, sai số làm tròn đã lấn át, hoặc bước quá dài để giữ ổn định. Phần chữ nói lý do nào, và các bài tập yêu cầu bạn tự tìm ra nó.

## Ký hiệu

Sách viết $\operatorname{fl}(x)$ cho số dấu phẩy động gần $x$ nhất, và $u = 2^{-53}$ cho đơn vị làm tròn của độ chính xác kép. Epsilon máy của A2 là $2u$. $\gamma_n = nu/(1 - nu)$, như trong A2. $\kappa_f(x)$ là số điều kiện tương đối của một hàm $f$ tại $x$, và $\kappa(A)$ là số điều kiện của một ma trận, như trong A1. $f[x_0, \dots, x_k]$ là một tỉ sai phân, $\Lambda_n$ là một hằng số Lebesgue, và $E_n(f)$ là sai số của xấp xỉ đều tốt nhất bậc $n$. $T_n$ là đa thức Chebyshev bậc $n$ trong Chương 4 đến 6. Trong N1 cùng chữ cái đó là tổng hình thang và đa thức Taylor, và cuốn sách này viết những thứ đó bằng lời. Vectơ là chữ thường in đậm, như $\mathbf{x}$, và ma trận là chữ in hoa, như trong A1.

Một số ký hiệu có nghĩa trong cuốn sách này khác với nghĩa của chúng trong các cuốn khác của bộ sách. Trong Chương 11 và 12, $\rho(\zeta)$ và $\sigma(\zeta)$ là hai đa thức đặc trưng của một phương pháp đa bước. Chúng không phải bán kính phổ của A2 hay một giá trị kỳ dị, và trong các chương này sách viết “bán kính phổ của $A$” bằng lời. $R(z)$ là hàm ổn định của một phương pháp trong Chương 12, không phải một phần dư. Biến đổi Fourier rời rạc của Chương 5 không có thừa số $1/\sqrt{N}$, khác với biến đổi unita của A2: sách viết $\hat c_k = \frac{1}{N}\sum_j f_j e^{-ikx_j}$ và nói rõ điều này ở chỗ nó bắt đầu. Mã giả đánh chỉ số mảng từ 1, còn các chương trình Go đánh chỉ số từ 0. Mọi phép tính đều ở độ chính xác kép IEEE, trừ khi một mục nói khác. Một tham chiếu như “N1, Mục 13.4” chỉ đến một mục của N1.

## Bốn phần

Phần I, Chương 1 và 2, đưa ra nền tảng. Phần này mô hình hóa sai số làm tròn của số học dấu phẩy động và định nghĩa tính điều kiện của một bài toán và tính ổn định của một thuật toán. Sau đó nó giải một phương trình, và các hệ phương trình, bằng các phương pháp có bậc hội tụ được chứng minh. Phần II, Chương 3 đến 6, xấp xỉ hàm số. Phần này nội suy bằng đa thức và spline, và giải thích vì sao các điểm cách đều thất bại còn điểm Chebyshev thì không. Nó chứng minh định lý dao động đều cho xấp xỉ đều tốt nhất và suy ra biến đổi Fourier nhanh. Sau đó nó xây dựng các công thức cho đạo hàm và tích phân từ các đa thức nội suy, đến tận cầu phương Gauss và cầu phương Clenshaw-Curtis. Phần III, Chương 7 đến 9, giải hệ tuyến tính và bài toán trị riêng. Phần này chứng minh rằng phép khử với chọn trụ một phần là ổn định ngược trong thực hành, dùng cấu trúc băng và cấu trúc thưa, lặp trên các hệ thưa lớn, và tính trị riêng bằng phương pháp lũy thừa, thuật toán QR và dãy Sturm. Phần IV, Chương 10 đến 12, giải bài toán giá trị ban đầu. Phần này chứng minh sự hội tụ của các phương pháp một bước, xây dựng các phương pháp Runge-Kutta có điều khiển cỡ bước, chứng minh định lý tương đương của Dahlquist cho phương pháp đa bước, và giải thích tính cứng, miền ổn định và rào cản Dahlquist thứ hai.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn, và mỗi lộ trình dẫn tới một nhóm các cuốn sách sau.

- Lộ trình cốt lõi, cho một học kỳ: Chương 1 và 2 và các Mục 3.1 đến 3.5, 4.3 đến 4.5, 5.1 đến 5.4 và 6.1 đến 6.5. Sau đó là Mục 7.1 đến 7.3, 8.1 đến 8.3 và 8.6, và Chương 10 và 11.
- Lộ trình đến cột mốc: Mục 1.1 đến 1.6, 2.3, 3.1, 3.4 và 6.1, và Chương 10 đến 12.
- Lộ trình xấp xỉ, trước N3 Giải tích thực và các phương pháp phổ của C10: Chương 1 và Chương 3 đến 6.
- Lộ trình đại số tuyến tính, trước C3 Đại số tuyến tính số: Chương 1 và Chương 7 đến 9.
- Lộ trình tính toán, cho lập trình viên: mọi chương trình Go của cuốn sách và mọi bài tập (Tính trên máy), cùng các mục mà mỗi chương trình đến từ.
