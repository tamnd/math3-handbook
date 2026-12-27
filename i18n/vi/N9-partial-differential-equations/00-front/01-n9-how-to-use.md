---
title: Cách dùng cuốn sách này
source: content/N9-partial-differential-equations/00-front/01-n9-how-to-use.md
source_hash: "e95bac35"
translator: agent
reviewed_by: ""
---

Lấy một hình cầu đặc bán kính 1 trong $\mathbb{R}^3$ và đặt ba câu hỏi về nó.

Thứ nhất, giữ nửa trên của mặt cầu ở nhiệt độ 1 và nửa dưới ở nhiệt độ 0, rồi chờ đến khi không còn gì thay đổi. Điểm trên trục ở độ cao $1/2$ ấm đến mức nào? Nhiệt độ $u$ là nghiệm của phương trình Laplace $\Delta u = 0$ trong hình cầu, và công thức Poisson cho $u \approx 0.829$ tại điểm này.

Thứ hai, cho hình cầu có nhiệt độ 1 và toàn bộ không gian xung quanh có nhiệt độ 0, rồi để nhiệt lan đi. Một điểm cách tâm một khoảng bằng 5 ấm đến mức nào? Nhiệt độ là nghiệm của phương trình truyền nhiệt $u_t = \Delta u$. Tại $t = 1$ nó vào khoảng $0.0003$, và tại $t = 5$ vào khoảng $0.0024$. Nó dương tại mọi thời điểm $t > 0$, dù nhỏ đến đâu, nên nhiệt đến mọi nơi ngay lập tức.

Thứ ba, cho hình cầu phát ra một âm thanh, với áp suất 0 tại thời điểm 0, còn tốc độ thay đổi ban đầu bằng 1 trong hình cầu và bằng 0 bên ngoài. Khi nào điểm cách tâm một khoảng bằng 5 nghe thấy âm thanh? Áp suất là nghiệm của phương trình sóng $u_{tt} = \Delta u$. Nó bằng đúng 0 cho đến $t = 4$, tăng lên $0.05$ tại $t = 5$, và từ $t = 6$ trở đi lại bằng đúng 0. Âm thanh bắt đầu dứt khoát và kết thúc dứt khoát. Trong mặt phẳng, cùng dữ kiện đó cho một âm thanh không bao giờ dứt.

Ba phương trình trông giống nhau cho ba kiểu hành vi khác nhau. Cuốn sách này giải thích vì sao. Với mỗi phương trình, sách hỏi có nghiệm hay không, nghiệm có duy nhất không, và một thay đổi nhỏ của dữ kiện có làm nghiệm thay đổi ít hay không. @fig:n9-chapter-graph cho thấy mười một chương của cuốn sách trong bốn phần và cách chúng phụ thuộc vào nhau.

::: figure fig:n9-chapter-graph {fig=n9-front-chapter-graph width=0.95}
Mười một chương của cuốn sách này, với tên ngắn, trong các khung của bốn phần. Các ô tô màu của Chương 3, 4, 5, 6 và 8 chứa chứng minh của cột mốc. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Một chương cũng dùng mọi chương mà từ đó có một đường đi theo các mũi tên tới nó, nên Chương 8 dùng các Chương 1 đến 7. Một chương thường chỉ dùng vài mục của một chương mà nó dùng, và các lộ trình đọc dưới đây có tính đến điều này. Hình chỉ vẽ những mũi tên không được cho bởi một đường đi khác theo các mũi tên. Mũi tên từ Chương 5 đến Chương 10 cắt mũi tên từ Chương 2 đến Chương 6.
:::

## Vì sao nên đọc

Một phương trình vi phân thường theo dõi một điểm khi thời gian trôi. Một phương trình đạo hàm riêng theo dõi cả một hàm: nhiệt độ của một vật, hình dạng của một mặt trống, mật độ xe trên một con đường. Hàm chưa biết phụ thuộc vào nhiều biến, và phương trình liên hệ các đạo hàm riêng của nó. Nhiệt, âm thanh, ánh sáng, các vật đàn hồi, chất lưu và giá cả được mô tả bằng những phương trình như vậy. Trong hình học và xác suất, chúng là công cụ chứng minh.

Không có một lý thuyết chung cho mọi phương trình đạo hàm riêng. Môn học phát triển từ một vài phương trình mẫu, và cuốn sách này xử lý mỗi phương trình bằng các phương pháp riêng của nó. Cột mốc của cuốn sách là sự tồn tại và tính duy nhất của nghiệm cho ba bài toán mẫu. Bài toán Dirichlet trong một hình cầu được giải bằng công thức Poisson, và nguyên lý cực đại chứng minh rằng không có nghiệm thứ hai. Bài toán Cauchy cho phương trình truyền nhiệt được giải bằng nhân nhiệt. Bài toán Cauchy cho phương trình sóng trong $\mathbb{R}^3$ được giải bằng công thức Kirchhoff, và phương pháp năng lượng cho tính duy nhất.

Khi học xong cuốn sách, bạn có thể:

- phân loại một phương trình tuyến tính cấp hai là eliptic, parabolic hay hyperbolic, và tìm các đường cong đặc trưng của nó;
- giải một phương trình cấp một bằng phương pháp đường đặc trưng, và tìm thời điểm nghiệm bị vỡ;
- chứng minh tính chất giá trị trung bình và nguyên lý cực đại trong $\mathbb{R}^n$, và dùng chúng cho tính duy nhất và cho các đánh giá sai số;
- viết các hàm Green của một nửa không gian và của một hình cầu, và giải bài toán Dirichlet trong một hình cầu;
- giải bài toán Cauchy cho phương trình truyền nhiệt, và nói vì sao tính duy nhất cần một điều kiện về độ tăng của nghiệm;
- giải phương trình sóng trong số chiều 1, 2 và 3, và giải thích vì sao một âm thanh trong $\mathbb{R}^3$ kết thúc dứt khoát;
- khai triển nghiệm theo các hàm riêng trên hình chữ nhật, hình tròn và hình cầu, rồi chứng minh luật Weyl cho các trị riêng của một tập mở bị chặn;
- chứng minh tính duy nhất và tốc độ lan truyền hữu hạn bằng năng lượng;
- giải một phương trình Hamilton-Jacobi bằng công thức Hopf-Lax, và một luật bảo toàn vô hướng có sóng xung kích;
- tìm nghiệm cơ bản bằng biến đổi Fourier.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ tư đại học đã học xong N4 Phương trình vi phân thường và N8 Giải tích Fourier. Sách cũng dành cho người lớn tự học. N11 Phương trình eliptic, C15 Thuyết tương đối rộng và C23 Toán sinh học bắt đầu từ cuốn sách này. Qua N11, sách dẫn tới N17 Phép tính biến phân, N22 Phương trình tiến hóa và C18 Cơ học môi trường liên tục và trường.

Bạn không cần không gian Sobolev hay đa tạp, và văn bản không gọi tên chúng. Bạn cần những phần sau của các cuốn sách trước.

- Từ N4: phần lõi, Chương 1 đến 4, và Chương 5 đến 8, như N4 nói trong lộ trình dẫn tới cuốn sách này. Chúng cho các dòng và sự phụ thuộc trơn của chúng vào giá trị ban đầu, và các hàm Bessel. Chúng cũng cho các bài toán biên trên một khoảng cùng các hàm Green của chúng, và các khai triển Sturm-Liouville.
- Từ N8: lộ trình của nó dẫn tới cuốn sách này. Đó là Chương 1, 2, 3, 5 và 6, Mục 4.5, 4.6 và 7.1 đến 7.3, và Chương 8 và 12. Chúng cho phương trình truyền nhiệt trên đường tròn, biến đổi Fourier trên $\mathbb{R}^n$ và các phân bố ôn hòa. Chỉ Chương 11 của cuốn sách này cần các phân bố ôn hòa trong một chứng minh.
- Từ N7: lộ trình của nó dẫn tới N8. Các không gian Hilbert, định lý phổ cho toán tử compact và các phân bố được dùng ở đây, hai thứ đầu trong Chương 7 và 8, thứ cuối trong Chương 11.
- Từ N6: phần lõi, Chương 1 đến 6, và Chương 7, 8, 10 và 11, như N6 nói trong lộ trình dẫn tới phương trình đạo hàm riêng. Chúng cho định lý Fubini, các hàm làm trơn, các tập compact trong $L^p$, các điểm Lebesgue và tọa độ cực trong $\mathbb{R}^n$.
- Từ N5: Chương 4, cho các ước lượng Cauchy, và Chương 8, chứa lý thuyết hàm điều hòa trong mặt phẳng. Chương 3 và 4 của cuốn sách này chứng minh cùng các kết quả đó trong $\mathbb{R}^n$ bằng cách khác.
- Từ N2: toán tử Laplace của Chương 6, định lý hàm ngược của Chương 8, các tích phân của Chương 10, 11 và 14, và định lý divergence của Chương 15. Hầu hết mọi chương của cuốn sách này dùng định lý divergence.

Các cuốn sách mà cuốn sách này dựa vào, trực tiếp hay gián tiếp, còn gồm A1, A2, F1, F3, G1, N1 và N3, cùng các cuốn sách phổ thông. Hãy làm bài kiểm tra @sec:n9-are-you-ready trước. Bài này mất khoảng 45 phút. Mỗi đáp án nêu tên mục dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một bài toán mà chương giải.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn sách trước mà chương dùng đến.
4. Các mục. Một phương pháp được gặp lần đầu trên một bài toán mà bạn có thể tính nghiệm bằng tay. Sau đó là các định nghĩa, các định lý với chứng minh đầy đủ, và thêm ví dụ. Một chứng minh dài bắt đầu bằng kế hoạch của nó trong các bước đánh số, và chứng minh đi theo kế hoạch đó. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Thuật toán. Mỗi chương đưa ra các thuật toán cùng chương trình viết bằng ngôn ngữ Go. Ví dụ là lược đồ ngược gió, phương pháp giảm dư cho phương trình Laplace, công thức Kirchhoff tính bằng cầu phương và lược đồ Godunov cho sóng xung kích. Các chương trình nằm trong thư mục `examples/N9` của mã nguồn cuốn sách, cùng các phép thử so các số của chúng với giá trị chính xác.
6. Lean. Lean là một chương trình máy tính kiểm tra từng bước của một chứng minh. Thư viện Mathlib của nó có toán tử Laplace, các hàm điều hòa với công thức Poisson trong hình tròn, và biến đổi Fourier. Nó không có phương trình truyền nhiệt, phương trình sóng hay luật bảo toàn, nên phần lớn các định lý của cuốn sách này vẫn đang chờ một chứng minh hình thức. Mỗi chương có một bài tập trong Lean. Một khung mang tên “Trong Lean” cho biết tên trong Lean của phát biểu ở phía trên nó và phát biểu đó theo cách Lean đọc, và bạn có thể bỏ qua khung này. F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
9. Một bản tóm tắt.
10. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, một số lấy từ các bài báo và các cuốn sách kinh điển. Mỗi bài tập có lời giải hoặc gợi ý ở cuối chương của nó.

Một vài định lý được phát biểu mà không chứng minh, vì chứng minh của chúng cần các công cụ của các cuốn sách về sau. Tiêu chuẩn Wiener cho các điểm biên của một miền và phương trình Lewy không có nghiệm là hai trong số đó. Văn bản đánh dấu từng định lý như vậy và nói nơi tìm chứng minh của nó. Sáu chương kết thúc bằng một mục có tiêu đề bắt đầu bằng “Liên kết”. Mục đó cho thấy nơi chương gặp một cuốn sách mà cuốn sách này không dựa vào. Đó là C8 Cơ học cổ điển, C1 Giải tích số, P4 Quá trình ngẫu nhiên và N11 Phương trình eliptic. Không mục nào về sau của cuốn sách này dùng một mục Liên kết.

## Cách đọc

Chứng minh là nội dung chính của cuốn sách này. Hãy đọc mỗi chứng minh với một cây bút chì. Trước khi đọc một chứng minh, hãy thử tự tìm ý tưởng trong vài phút. Sau khi đọc, hãy gấp sách lại và viết lại chứng minh bằng lời của bạn.

Các từ ngữ vật lý giúp bạn đoán điều gì đúng, nhưng chúng không chứng minh điều đó. Nhiệt truyền từ nơi nóng sang nơi lạnh, nên bạn chờ đợi rằng nhiệt độ đạt cực đại lúc ban đầu hoặc trên biên. Nguyên lý cực đại chứng minh điều này từ phương trình. Hãy đọc mỗi câu vật lý theo cách này, như một câu hỏi mà một định lý trả lời.

Hãy kiểm tra một công thức theo hai cách. Thay nó vào phương trình rồi lấy đạo hàm, và tính một giá trị bằng chương trình của chương. Một vài nghiệm trở lại trong nhiều chương, và bạn có thể thử một định lý mới trên từng nghiệm đó.

- Hàm $|x|^{-1}$ trên $\mathbb{R}^3$ bỏ đi điểm 0. Nó điều hòa, và nhân với thừa số $1/(4\pi)$ thì nó là thế của một điện tích điểm.
- Nhân nhiệt $K_t(x) = (4\pi t)^{-n/2} e^{-|x|^2/(4t)}$. Tích phân của nó trên $\mathbb{R}^n$ bằng 1 với mọi $t > 0$.
- Sóng $F(x - ct) + G(x + ct)$ trên đường thẳng, với tốc độ $c > 0$ và hai hàm $F$ và $G$ thuộc lớp $C^2$. Nó là tổng của hai biên dạng di chuyển mà không đổi hình dạng.
- Tích $e^{-k^2 t}\sin kx$ với $k = 1, 2, \ldots$. Nó là nghiệm của phương trình truyền nhiệt trên $[0, \pi]$ và triệt tiêu tại cả hai đầu mút.
- Hàm $u(x, t) = |x| - t/2$ với $|x| \ge t$ và $x^2/(2t)$ với $|x| \le t$. Nó là nghiệm của $u_t + u_x^2/2 = 0$ với giá trị ban đầu $|x|$. Đạo hàm theo $x$ của nó là một sóng tỏa ra như một cái quạt.

Hãy đặt ba câu hỏi cho mỗi bài toán mới. Có nghiệm không? Nghiệm có duy nhất không? Một thay đổi nhỏ của dữ kiện có làm nghiệm thay đổi ít không? Câu trả lời có thể gây bất ngờ. Phương trình truyền nhiệt trên đường thẳng có một nghiệm khác 0 xuất phát từ 0. Phương trình Laplace với dữ kiện Cauchy có thể biến một sai số cỡ $e^{-10}$ thành một sai số cỡ $10^{36}$. Một phương trình phi tuyến có thể bắt đầu trơn rồi bị vỡ sau một thời gian hữu hạn.

## Ký hiệu

Ký hiệu $U$ chỉ một tập mở của $\mathbb{R}^n$, bị chặn trừ khi văn bản nói khác, $\partial U$ là biên của nó, và $\nu$ là pháp tuyến đơn vị hướng ra ngoài. Ký hiệu $\Delta$ là toán tử Laplace, tổng các đạo hàm cấp hai theo $x_1, \ldots, x_n$. Đạo hàm cũng được viết bằng chỉ số, nên $u_t = \partial u/\partial t$ và $u_{xx} = \partial^2 u/\partial x^2$. Ký hiệu $\nabla u$ là gradient theo các biến không gian. Tập $U_T = U \times (0, T]$ là một hình trụ trong không gian và thời gian, và $\Gamma_T$ là biên parabolic của nó, gồm đáy và các mặt bên. Số $\omega_n$ là thể tích của hình cầu đơn vị của $\mathbb{R}^n$, nên mặt cầu đơn vị có diện tích $n\omega_n$. Ký hiệu $dS$ là độ đo diện tích trên một mặt. Đại lượng $M_u(x, r)$ là trung bình của $u$ trên mặt cầu tâm $x$ bán kính $r$. Các chữ $g$, $h$ và $f$ là giá trị ban đầu hoặc giá trị biên, tốc độ ban đầu, và nguồn. Chữ $c$ là tốc độ của sóng. Trong Chương 10, $f$ là thông lượng.

Dấu của ba hàm được cố định trong toàn cuốn sách. Hàm $\Phi$ là nghiệm cơ bản với $-\Delta\Phi = \delta$. Trong $\mathbb{R}^3$ nó bằng $1/(4\pi|x|)$, nên nó dương. N7 lấy một nghiệm cơ bản $E$ của chính $\Delta$, với $\Delta E = \delta$, nên $\Phi = -E$. Hàm $G(x, y)$ là hàm Green của $-\Delta$, và nó không bao giờ âm, giống như hàm Green của $-y''$ trong N4, Chương 7. Các trị riêng $\lambda_1 \le \lambda_2 \le \cdots$ của một tập mở bị chặn là các trị riêng của $-\Delta$ với giá trị 0 trên biên, nên chúng dương. Số $N(\lambda)$ là số các trị riêng không vượt quá $\lambda$.

Biến đổi Fourier là biến đổi của N8,
$$ \hat{f}(\xi) = \int_{\mathbb{R}^n} f(x)\,e^{-2\pi i x \cdot \xi}\,dx , $$
không có thừa số phía trước. Vậy biến đổi của $\Delta f$ là $-4\pi^2|\xi|^2 \hat{f}(\xi)$. Ký hiệu $K_t$ là nhân nhiệt của $\mathbb{R}^n$, và $H_t$ là nhân nhiệt của đường tròn, như trong N8. Chữ $H$ không có chỉ số là hàm Hamilton của Chương 9, và $L$ là Lagrangian của nó. Đại lượng $E(t)$ là năng lượng của một nghiệm tại thời điểm $t$. Một tham chiếu như “N4, Mục 7.3” chỉ tới một mục của N4.

## Bốn phần

Phần I, Chương 1 và 2, đi những bước đầu tiên. Chương 1 rút ra các phương trình mẫu từ các định luật cân bằng, phân loại các phương trình cấp hai, và chứng minh định lý Cauchy-Kovalevskaya cho dữ kiện giải tích. Chương 2 giải các phương trình cấp một bằng cách đi theo các đường cong đặc trưng của chúng. Phần II, Chương 3 đến 6, nói về ba phương trình mẫu. Chương 3 chứng minh tính chất giá trị trung bình và nguyên lý cực đại cho các hàm điều hòa. Chương 4 tìm các hàm Green, chứng minh công thức Poisson và giải bài toán Dirichlet bằng phương pháp Perron. Chương 5 nghiên cứu phương trình truyền nhiệt với nhân của nó, nguyên lý cực đại của nó và các giới hạn của tính duy nhất. Chương 6 giải phương trình sóng trong số chiều 1, 2 và 3.

Phần III, Chương 7 và 8, nói về các miền có biên. Chương 7 tách biến, gặp các hàm Bessel và các hàm điều hòa cầu, và chứng minh luật Weyl. Chương 8 chứng minh tính duy nhất, sự tắt dần và tốc độ hữu hạn bằng cùng một phương pháp, tích phân năng lượng. Phần IV, Chương 9 đến 11, nói về các phương trình phi tuyến và các phép biến đổi. Chương 9 nghiên cứu phương trình Hamilton-Jacobi và công thức Hopf-Lax. Chương 10 nghiên cứu các luật bảo toàn, nơi nghiệm có bước nhảy và một điều kiện entropy chọn ra nghiệm đúng. Chương 11 trở lại các phương trình tuyến tính với biến đổi Fourier, và chứng minh rằng mọi phương trình tuyến tính hệ số hằng đều có một nghiệm cơ bản.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn. Mỗi lộ trình chứa mọi mục mà các mục của nó dùng đến, và chương trình của @fig:n9-chapter-graph kiểm tra điều này theo từng mục.

- Cột mốc: Chương 1, Mục 2.1, Mục 3.1 đến 3.3, và Mục 4.1, 4.2 và 4.4. Sau đó là Mục 5.1, 5.2, 5.5 và 5.6, Mục 6.1, 6.2, 6.4 và 6.5, và Mục 8.1, 8.4 và 8.5.
- Lộ trình tới N11 Phương trình eliptic: Chương 1, 3 và 4, Mục 5.1, 5.2 và 5.5, Chương 7, và Mục 8.1 đến 8.3.
- Lộ trình tới N22 Phương trình tiến hóa: Chương 1, 2 và 3, Mục 4.1, Chương 5 và 6, Mục 7.1, 7.5 và 7.6, và Chương 8 đến 11.
- Lộ trình tới phương trình Hamilton-Jacobi trong N17 Phép tính biến phân và tới các sóng xung kích trong C18 Cơ học môi trường liên tục và trường. Lộ trình này gồm Mục 1.1 đến 1.5, Chương 2, Mục 5.1, 5.2, 5.5 và 5.6, và Chương 9 và 10.
- Lộ trình tới C15 Thuyết tương đối rộng và C23 Toán sinh học: Chương 1 đến 7. Với C15, thêm Mục 8.1, 8.4 và 8.5.
- Một khóa học một học kỳ: Chương 1 đến 3, Mục 4.1 đến 4.4, 5.1 đến 5.6, 6.1 đến 6.6, 7.1 đến 7.5 và 8.1 đến 8.6. Chương 9 có thể dùng làm một đề tài.
