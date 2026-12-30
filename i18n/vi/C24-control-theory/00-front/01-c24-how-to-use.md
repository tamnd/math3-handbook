---
title: Cách dùng cuốn sách này
source: content/C24-control-theory/00-front/01-c24-how-to-use.md
source_hash: "760406d0"
translator: agent
reviewed_by: ""
---

Một chiếc xe đứng yên tại vị trí $-1$ trên một đường ray thẳng. Gia tốc của xe là $u(t)$, và tại mỗi thời điểm bạn được chọn nó với $|u(t)| \le 1$. Xe phải dừng lại tại vị trí 0. Việc này làm nhanh được đến mức nào? Hãy đẩy với $u = 1$ trong một giây, rồi hãm với $u = -1$ trong một giây nữa: vận tốc là $t$ rồi $2 - t$, và xe đi được quãng đường $1$. Vậy hai giây là đủ. Vì sao không có điều khiển nào nhanh hơn? Cho xe dừng tại thời điểm $T$. Vận tốc $v$ thỏa $v(t) \le t$, vì $|u| \le 1$, và $v(t) \le T - t$, vì $v(T) = 0$. Quãng đường là $1 = \int_0^T v \, dt \le \int_0^T \min(t, T - t) \, dt = T^2 / 4$, nên $T \ge 2$. Bây giờ cho xe xuất phát tại $-1.01$. Kế hoạch lập cho $-1$ làm xe dừng tại $-0.01$, và xe không tới đích. Đặt $s = x + v |v| / 2$. Luật điều khiển $u = -\operatorname{sign} s$ khi $s \ne 0$ và $u = -\operatorname{sign} v$ khi $s = 0$ nhìn vào vị trí $x$ và vận tốc $v$ tại mỗi thời điểm. Nó đưa xe về trạng thái đứng yên tại 0 từ mọi điểm xuất phát, trong thời gian ngắn nhất. Những hệ nào có các luật điều khiển như vậy? Làm thế nào để tìm điều khiển tốt nhất khi không có mẹo nào kiểu này dùng được, và điều gì thì không điều khiển nào làm được? Cuốn sách này trả lời các câu hỏi đó. @fig:c24-chapter-graph cho thấy mười hai chương của sách trong bốn phần, và cách các chương phụ thuộc vào nhau.

::: figure fig:c24-chapter-graph {fig=c24-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này, với tên ngắn, trong các khung của bốn phần. Con đường ngắn nhất tới cột mốc nằm trong Chương 1 và 9, hai chương được tô bóng. Một mũi tên từ một chương tới một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Một chương cũng dùng các chương mà từ đó có một đường đi theo các mũi tên tới nó. Bảng các lộ trình đọc ở dưới nêu tên các mục, vì một chương thường chỉ dùng vài mục của một chương trước. Hình chỉ vẽ các mũi tên mà không đường đi nào khác theo các mũi tên cho được.
:::

## Vì sao nên đọc

Một câu hỏi chạy suốt cuốn sách này: ta có thể làm cho một hệ làm gì, nếu ta được đẩy nó một chút tại mỗi thời điểm? Một cây chổi dựng trên bàn tay, một vệ tinh, một căn phòng có lò sưởi, một chiếc xe bên lề đường và một dây đàn ghi-ta là những hệ như vậy. Mỗi hệ thay đổi theo một quy luật, và quy luật đó có một đầu vào tự do. Mỗi chương hỏi đầu vào có thể đưa hệ tới đâu, đầu ra cho biết gì, và đầu vào tốt nhất tốn bao nhiêu. Mỗi lần, cuốn sách tìm một phép kiểm tra mà bạn tính được: một hạng, một bất đẳng thức giữa các ma trận, một phương trình Riccati, một đối trạng thái (costate), một móc của các trường vectơ, hoặc thời gian mà một sóng cần.

Cột mốc của cuốn sách là nguyên lý cực đại Pontryagin, với chứng minh đầy đủ. Nguyên lý này nói rằng một điều khiển tối ưu, tại hầu khắp các thời điểm, làm cực đại một hàm của trạng thái và của một biến thứ hai, đối trạng thái, biến này là nghiệm của phương trình vi phân riêng của nó. Chiếc xe ở trên tuân theo nguyên lý đó: đối trạng thái đổi dấu một lần, và điều khiển nhảy một lần từ $1$ sang $-1$.

Khi đọc xong cuốn sách, bạn có thể:

- viết một cỗ máy dưới dạng một hệ điều khiển, tuyến tính hóa nó, và nói khi nào có nghiệm;
- quyết định tính điều khiển được và tính quan sát được bằng một hạng, và tính điều khiển rẻ nhất;
- đặt các cực điểm của một vòng kín, và dựng một bộ quan sát;
- chứng minh tính ổn định bằng một hàm Lyapunov, và dựng một luật điều khiển từ hàm đó;
- nêu một hệ mà không luật điều khiển liên tục nào ổn định hóa được, và nói vì sao;
- giải bài toán tuyến tính bậc hai bằng một phương trình Riccati, bằng ma trận Hamilton của nó và bằng một phép lặp;
- dẫn ra bộ lọc Kalman, và kết hợp nó với độ lợi (gain) tối ưu;
- đọc một biểu đồ Nyquist, tính một chuẩn $H^\infty$, và nói một vòng chịu được những sai số nào của mô hình;
- chứng minh nguyên lý cực đại, và dùng nó để tìm các điều khiển tối ưu thời gian;
- nói hàm giá trị là nghiệm của phương trình của nó theo nghĩa nào, chứng minh rằng đó là nghiệm duy nhất, và tính hàm đó trên một lưới;
- quyết định bằng các móc một chiếc xe có thể đi tới đâu;
- nói một bàn tay ở đầu một sợi dây có thể làm gì trong một thời gian cho trước, và vì sao nhiệt thì khác.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên sau đại học đã học xong N10 Hệ động lực, C4 Tối ưu hóa và P4 Quá trình ngẫu nhiên. Nó cũng dành cho người lớn tự học. Bạn không cần biết kỹ thuật. Mỗi chương giải thích các từ của kỹ thuật mà nó dùng. Cuốn sách dự kiến về học tăng cường bắt đầu từ cuốn sách này.

Phần lớn công việc dựa trên các cuốn sách đứng sau ba cuốn đó. Từ N4 Phương trình vi phân thường, cả bốn phần dùng hàm mũ của một ma trận trong Mục 2.2 và 2.3. Chúng cũng dùng các hệ cưỡng bức trong Mục 2.5 và các phương trình cấp $n$ trong Mục 2.6. Chúng cần sự tồn tại, các nghiệm cực đại và dòng trong các Mục 3.2 đến 3.4 và 3.6. Bất đẳng thức Grönwall và sự phụ thuộc vào dữ liệu đến từ các Mục 4.1, 4.2, 4.4 và 4.5. Mục 5.2 và 5.4 cho ma trận nghiệm chính và phương pháp biến thiên hằng số. Chương 2, 4, 5, 6, 8 và 11 dùng các hàm Lyapunov, phương trình Lyapunov và nguyên lý LaSalle trong các Mục 10.2 đến 10.5. Mục 4.7 dùng định lý Chetaev trong Mục 10.7. Chương 12 dùng khai triển theo các hàm riêng trong Mục 8.6.

Từ A2 Đại số tuyến tính nâng cao, Phần I dùng định lý Cayley-Hamilton trong Mục 5.4 và các ma trận đồng hành trong Mục 7.2 và 7.5. Phần này cũng dùng dạng Jordan và sự tăng trưởng của $e^{A t}$ trong Mục 6.4 và 6.7. Mục 3.7 và Phần II dùng dạng Schur, định lý phổ, căn bậc hai và các giá trị kỳ dị trong các Mục 9.1, 9.3, 9.6 và 9.7. Chương 2 và 6 dùng phương trình Sylvester trong Mục 11.4. Chương 2, 6 và 7 dùng bán kính phổ và định lý Courant-Fischer trong Mục 13.2 và 13.5.

Từ C4, bạn cần định lý tách các tập lồi, các siêu phẳng tựa, phép chiếu và định lý Carathéodory trong các Mục 1.2, 1.4 và 1.5. Các Mục 2.7, 5.8 và 9.4 của cuốn sách này dùng chúng. Mục 9.8 dùng các dưới gradient trong Mục 2.5 của C4, và Mục 6.9 dùng bất đẳng thức Polyak-Łojasiewicz trong Mục 12.2. Chương 7 dùng kỳ vọng có điều kiện và các vectơ Gauss của P3 Lý thuyết xác suất, trong các Mục 7.5, 9.2, 9.3, 9.6 và 9.7 của cuốn đó.

Chương 1, 9 và 12 và một số mục của Phần I và Phần II dùng tích phân Lebesgue của N6 Độ đo. Bạn cần định lý hội tụ bị chặn trong Mục 6.4, định lý Fubini trong Mục 7.4 và định lý Lusin trong Mục 4.6. Các Mục 8.3, 8.4 và 8.7 của N6 cho $L^2$ như một không gian Hilbert, cùng định lý hình chiếu. Mục 10.4 và 10.6 cho các điểm Lebesgue và các hàm liên tục tuyệt đối. Từ N3 Giải tích thực, Chương 1 dùng các ánh xạ co trong Mục 8.1. Chương này cũng dùng đạo hàm trong không gian Banach, bất đẳng thức giá trị trung bình và định lý hàm ẩn trong các Mục 11.4, 11.5 và 11.7. Mục 5.7 và 9.4 dùng định lý Brouwer trong Mục 8.7, và Chương 9 đến 11 dùng định lý Arzelà-Ascoli trong Mục 10.3. Từ N2 Giải tích nhiều biến, bạn cần định lý hàm ngược và định lý hàm ẩn trong Mục 8.3 và 8.5, và số vòng quấn trong Mục 12.6. Cuốn sách nhắc lại mỗi định lý này tại chỗ dùng đến nó.

N10 và P4 cho một cái nhìn rộng hơn. N10 có các dòng của các hệ phi tuyến, và Mục 2.1 của nó có các chuẩn thích nghi cho các ánh xạ tuyến tính. P4 có các quá trình Gauss trong Chương 9 của nó, mà Chương 7 nhắc tên. Cuốn sách nhắc tên thêm vài ý tưởng của N10 và P4 trong các nhận xét.

Bạn không cần tất cả những điều này ngay từ đầu. Con đường ngắn nhất tới cột mốc, các Mục 1.2, 1.3 và 9.2 đến 9.4, cần N4, N6, Chương 8 và 11 của N3 và các siêu phẳng tựa của C4. Hãy làm bài kiểm tra @sec:c24-are-you-ready trước. Bài mất khoảng 60 phút. Mỗi đáp án nêu tên mục của một cuốn sách trước dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình, và một câu hỏi mà chương trả lời.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn sách trước mà chương dùng đến.
4. Các mục. Mục đầu tiên của một chương là một vật phải được điều khiển, với các con số. Ví dụ là một cây chổi, hai con lắc trên một xe, một vệ tinh, một người đi bộ, một chiếc xe bên lề đường và một sợi dây. Các mục khác đưa ra các định nghĩa, các định lý với chứng minh đầy đủ, và các ví dụ. Mỗi định lý được thấy trước hết trên một hệ có một hoặc hai trạng thái mà bạn tính được bằng tay. Một chứng minh dài bắt đầu bằng kế hoạch của nó.
5. Chương trình. Mỗi chương có một chương trình nhỏ viết bằng ngôn ngữ Go, và các con số trong các ví dụ đến từ chương trình đó. Các chương trình nằm trong thư mục `examples/C24` của mã nguồn cuốn sách, cùng các kiểm thử kiểm tra các con số.
6. Lean. Lean là một chương trình máy tính kiểm tra từng bước của một chứng minh, và Mathlib là thư viện của nó. Mỗi chương có một bài tập bằng Lean, và bạn có thể bỏ qua bài đó. F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
9. Một bản tóm tắt với một bảng các ký hiệu.
10. Bài tập trên một chiếc thang nhiều bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, và nhiều bài trong đó lấy từ các bài báo. Mỗi bài tập có lời giải hoặc gợi ý ở cuối chương của nó.

Một định lý mà cuốn sách đưa ra không kèm chứng minh thì có chữ “chỉ phát biểu” đi kèm, cùng nguồn của nó. Tại chỗ đó, cuốn sách nói rằng định lý không được chứng minh ở đây, và không định lý nào có chứng minh đầy đủ dựa vào nó. Khi cuốn sách nói rằng một câu hỏi còn mở, nó ghi ngày của phát biểu này. Cuốn sách xử lý một khẳng định trong một bản thảo chưa đăng theo cùng cách, với ngày của nó.

## Cách đọc

Chứng minh là nội dung chính của cuốn sách này. Hãy đọc mỗi chứng minh với một cây bút chì. Trước khi đọc một chứng minh, hãy tự tìm ý tưởng trong vài phút. Sau khi đọc, hãy gấp sách lại và viết lại chứng minh bằng lời của bạn.

Với mỗi định lý, hãy hỏi ba câu. Tập các trạng thái là gì? Tập các giá trị điều khiển là gì? Những điều khiển nào được phép: đo được, bị chặn, hằng từng khúc, hay cho bởi một luật điều khiển? Từ “điều khiển được” luôn nói rõ từ đâu, tới đâu và trong thời gian nào. Một mô hình không phải là cỗ máy, và cuốn sách nói “mô hình dự đoán”. Chương 7 và 8 chỉ ra một sai số nhỏ của mô hình có thể gây ra điều gì.

Hãy tính trước khi đọc một định lý tổng quát. Các ví dụ sau trở lại trong nhiều chương.

- Bộ tích phân kép $x'' = u$, chiếc xe của trang này. Một luật điều khiển $u = -\kappa x$ chỉ dùng vị trí không thể đưa xe về trạng thái đứng yên, vì $x'' + \kappa x = 0$ dao động khi $\kappa > 0$, và khi $\kappa \le 0$ phương trình có các nghiệm tăng không bị chặn.
- Hệ vô hướng $x' = a x + u$ với $a > 0$. Với $|u| \le 1$, ta chỉ đưa được nó về 0 từ $|x| < 1/a$.
- Cây chổi dựng trên bàn tay gần vị trí cân bằng thẳng đứng, $\theta'' = \lambda^2 \theta - u / \ell$ với $\lambda^2 = g / \ell$ và gia tốc $u$ của bàn tay.
- Bộ dao động $x'' + x = u$. Với $|u| \le 1$, ta đưa được mọi điểm xuất phát về trạng thái đứng yên.
- Bộ lọc vô hướng: một số ẩn $X$ có phương sai 1 và một phép đo $Y = X + V$ với một nhiễu đo $V$ độc lập có phương sai 1. Ước đoán tốt nhất cho $X$ là $Y / 2$.
- Chiếc xe $x' = u_1 \cos \theta$, $y' = u_1 \sin \theta$, $\theta' = u_2$. Nó không thể đi ngang, nhưng vẫn đỗ xe được.
- Sợi dây $y_{tt} = y_{xx}$ trên $[0, 1]$, với một bàn tay ở một đầu. Thời gian 2 là đủ để dừng mọi chuyển động của dây.

Trước khi đọc một định lý tổng quát, hãy kiểm tra nó trên một trong các ví dụ này. Hãy chạy chương trình của chương sau khi bạn đã làm một trường hợp nhỏ bằng tay.

## Ký hiệu

$x \in \mathbb{R}^n$ là trạng thái, $u \in \mathbb{R}^m$ là điều khiển, và $y \in \mathbb{R}^p$ là đầu ra. Trong Chương 12, $x$ là một điểm của một khoảng, và $y$ là sợi dây hoặc nhiệt độ. $X$ là tập mở các trạng thái và $U$ là tập các giá trị điều khiển. Đạo hàm theo thời gian là $x'$, và cuốn sách không dùng dấu chấm trên chữ cái. Một hệ tuyến tính là $x' = A x + B u$, $y = C x + D u$. $T$ là thời điểm cuối và $h$ là bước lấy mẫu.

Dấu của phản hồi được cố định: $u = K x$, và vòng kín là $x' = (A + B K) x$. Một độ lợi vô hướng $\kappa$ có dấu ngược lại, $u = -\kappa x$, để một $\kappa$ dương đẩy ngược lại. Ở chỗ một nguồn viết $u = -K x$, cuốn sách nói điều đó một lần. Một trị riêng là ổn định nếu phần thực của nó âm, và trong thời gian rời rạc nếu môđun của nó nhỏ hơn 1. Cuốn sách luôn nói rõ nó dùng thời gian nào. Một ma trận chỉ có các trị riêng ổn định trong thời gian liên tục là một ma trận Hurwitz.

$W_T$ và $M_T$ là ma trận Gram của tính điều khiển được và ma trận Gram của tính quan sát được. $Q$, $R$ và $S$ là các trọng số của một chi phí, và $P$ là nghiệm của một phương trình Lyapunov hoặc một phương trình Riccati. $L$ là độ lợi của một bộ quan sát hoặc một bộ lọc. Trong Chương 7, $W$, $V$ và $\Sigma$ là các hiệp phương sai của nhiễu tác động, của phép đo và của sai số. Trong Chương 9, $p$ là đối trạng thái, $p_0$ là nhân tử của chi phí và $\lambda$ là nhân tử của điều kiện cuối, và $H = p \cdot f - p_0 \ell$. $v(t, x)$ là giá trị của bài toán xuất phát tại $x$ vào thời điểm $t$. $E_T$ là ánh xạ điểm cuối, và $[f, g] = D g \cdot f - D f \cdot g$ là móc của hai trường vectơ.

Trong một số chương, một vài chữ cái có nghĩa thứ hai, và trong mỗi chương mỗi chữ chỉ có một nghĩa. $V$ là một hàm Lyapunov trong Chương 5. $E$ là một năng lượng trong Chương 5 và 12, và $E[\cdot]$ là một kỳ vọng trong Chương 7. $S$ là hàm độ nhạy trong Chương 8, và $P$ là đối tượng điều khiển trong Mục 8.2. $\lambda$ là một trị riêng ngoài Chương 9, và $p$ cũng là một đa thức trong Chương 1 và 4. $L$ là độ dài của khoảng trong Chương 12.

## Bốn phần

Phần I, Chương 1 đến 4, nói về các hệ tuyến tính. Chương 1 dựng các hệ điều khiển với các điều khiển đo được, chứng minh rằng nghiệm của chúng tồn tại và phụ thuộc trơn vào điều khiển, và quyết định bằng tiêu chuẩn Routh-Hurwitz khi nào một vòng ổn định. Chương 2 quyết định bằng hạng của $[B, A B, \dots, A^{n - 1} B]$ những trạng thái nào một điều khiển có thể tới được, và tìm điều khiển rẻ nhất. Chương 3 hỏi đầu ra cho biết gì về trạng thái, và chứng minh rằng câu hỏi này đối ngẫu với câu hỏi của Chương 2. Chương 4 đặt các trị riêng của một vòng kín và dựng một bộ quan sát.

Phần II, Chương 5 đến 8, nói về tính ổn định, chi phí và nhiễu đo. Chương 5 dựng các luật điều khiển từ các hàm Lyapunov, và chứng minh rằng một số hệ không có luật điều khiển liên tục nào giữ được chúng. Chương 6 giải bài toán tuyến tính bậc hai bằng một phương trình Riccati. Chương 7 dẫn ra bộ lọc Kalman trong thời gian rời rạc và kết hợp nó với độ lợi tối ưu. Chương 8 chuyển sang miền tần số, chứng minh tiêu chuẩn Nyquist, và thiết kế các vòng cho sai số xấu nhất của mô hình.

Phần III, Chương 9 và 10, nói về điều khiển tối ưu. Chương 9 chứng minh cột mốc, tìm các điều khiển có thời gian nhỏ nhất cho các hệ tuyến tính, và hỏi khi nào tồn tại một điều khiển tối ưu. Chương 10 giải mọi bài toán cùng một lúc bằng hàm giá trị. Chương này chứng minh rằng hàm đó là nghiệm nhớt duy nhất của phương trình Hamilton-Jacobi-Bellman, và tính hàm đó trên một lưới.

Phần IV, Chương 11 và 12, rời khỏi thế giới tuyến tính. Chương 11 quyết định bằng các móc Lie một chiếc xe có thể đi tới đâu, và chứng minh định lý Chow-Rashevskii. Chương 12 điều khiển một sợi dây và một thanh từ một đầu. Chương này chỉ ra rằng chỉ có thể dừng một sóng sau khi một khoảng thời gian đã trôi qua. Nhiệt có thể được đưa về 0 trong một thời gian bất kỳ, dù ngắn đến đâu, nhưng có những trạng thái mà nhiệt không thể tới được.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn. Mỗi lộ trình chứa mọi mục mà các mục của nó dùng đến. Mục đầu tiên của một chương là một trường hợp nhỏ, và không mục nào khác dùng nó. Các lộ trình bỏ qua mục đó, nhưng hãy đọc nó khi bạn tới một chương mới.

| Lộ trình | Các mục |
| --- | --- |
| Con đường ngắn nhất tới cột mốc | 1.2, 1.3 và 9.2 đến 9.4 |
| Một khóa học một học kỳ | 1.2 đến 1.6, 2.2 đến 2.5, 2.8, 3.2 đến 3.4, 4.2 đến 4.5, 4.7, 5.2, 5.5, 5.6, 6.2 đến 6.4, 6.8, 7.2 đến 7.5 và 9.2 đến 9.6 |
| Hệ tuyến tính | 1.2 đến 1.7, 2.2 đến 2.8, 3.2 đến 3.8, 4.2 đến 4.8 và 6.2 đến 6.7 |
| Hệ phi tuyến | 1.2, 1.3, 1.6, 2.2 đến 2.6, 2.8, 4.2 đến 4.4, 4.7, 5.2 đến 5.8, 11.2 đến 11.4, 11.7 và 11.8 |
| Nhiễu đo | 1.2 đến 1.6, 2.2 đến 2.5, 2.8, 3.2 đến 3.4, 4.2 đến 4.5, 6.2, 6.4, 6.8 và 7.2 đến 7.8 |
| Vòng và mô hình sai | 1.2, 2.2 đến 2.5, 2.8, 3.2 đến 3.6, 4.2 đến 4.5, 6.2 đến 6.5, 6.7 và 8.2 đến 8.8 |
| Điều khiển tối ưu | 1.2, 1.3, 2.2, 2.3, 6.2, 9.2 đến 9.8 và 10.2 đến 10.9 |
| Dây và thanh | 1.2, 2.2 đến 2.5, 4.2, 4.3 và 12.2 đến 12.9 |

Con đường ngắn nhất tới cột mốc xuất phát từ N4, N6 và C4. Mục 9.8 còn so sánh nguyên lý cực đại với phương trình Riccati của Chương 6, và mũi tên từ Chương 6 tới Chương 9 có mặt vì mục đó.
