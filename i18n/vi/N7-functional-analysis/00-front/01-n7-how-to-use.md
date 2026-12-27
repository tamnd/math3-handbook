---
title: Cách dùng cuốn sách này
source: content/N7-functional-analysis/00-front/01-n7-how-to-use.md
source_hash: "2ea31603"
translator: agent
reviewed_by: ""
---

Một sợi dây có độ dài 1 được giữ cố định ở hai đầu, và một lực $f$ đẩy lên nó. Hình dạng $u$ của sợi dây là nghiệm của $-u'' = f$ với $u(0) = u(1) = 0$. Nghiệm là $u = Kf$, trong đó $(Kf)(x) = \int_0^1 (\min(x, y) - xy) f(y) \, dy$. Với $f = 1$, công thức này cho $u(x) = x(1 - x)/2$, và bạn có thể kiểm tra rằng $-u'' = 1$. Các hàm $\sin(n\pi x)$ thỏa mãn $K \sin(n\pi x) = \sin(n\pi x)/(n^2\pi^2)$. Vậy $K$ tác động lên chúng như một ma trận đường chéo với các phần tử $1/(n^2\pi^2)$. Với một ma trận, tổng các phần tử trên đường chéo bằng tổng các trị riêng. Với $K$, tích phân của nhân dọc theo đường chéo là $\int_0^1 (x - x^2) \, dx = 1/6$. Nếu quy tắc cho ma trận đúng với $K$, thì tổng của các số $1/(n^2\pi^2)$ bằng $1/6$, và tổng của các số $1/n^2$ bằng $\pi^2/6$. Quy tắc đó quả thật đúng với $K$, và cuốn sách này chứng minh điều đó. Cuốn sách cũng cho thấy những quy tắc như vậy hỏng ở đâu. Toán tử Volterra $(Vf)(x) = \int_0^x f$ hoàn toàn không có trị riêng nào, dù mọi ma trận xấp xỉ nó đều có trị riêng. @fig:n7-chapter-graph cho thấy mười hai chương của cuốn sách trong bốn phần và cách các chương phụ thuộc vào nhau.

::: figure fig:n7-chapter-graph {fig=n7-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này, với tên rút gọn, trong các khung ứng với bốn phần. Các Chương 1 đến 5, được tô đậm, là phần lõi. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Một chương cũng dùng mọi chương có một đường đi gồm các mũi tên dẫn tới nó, nên Chương 12 dùng các Chương 1 đến 5. Một chương thường chỉ dùng vài mục của một chương mà nó dùng, và các lộ trình đọc dưới đây có tính đến điều này. Chỉ những mũi tên không suy ra được từ một đường đi khác gồm các mũi tên mới được vẽ.
:::

## Vì sao nên đọc

Đại số tuyến tính giải các phương trình trong một không gian hữu hạn chiều. Nhiều phương trình của giải tích cũng tuyến tính, nhưng ẩn của chúng là các hàm, và không gian các hàm có số chiều vô hạn. Một phương trình vi phân, một phương trình tích phân và một bài toán xấp xỉ tốt nhất đều thuộc loại này. Giải tích hàm xem mỗi không gian hàm là một đối tượng duy nhất có một chuẩn. Sau đó nó hỏi những định lý nào của đại số tuyến tính còn đúng khi chuyển sang số chiều vô hạn. Câu trả lời là có định lý vẫn đúng, có định lý đúng khi thêm một giả thiết mới, và có định lý hỏng. Một ma trận vuông phức luôn có một trị riêng, nhưng $V$ không có trị riêng nào. Một ánh xạ tuyến tính trên một không gian hữu hạn chiều luôn liên tục, nhưng phép lấy đạo hàm trên các đa thức với chuẩn sup trên $[0, 1]$ thì không. Cuốn sách chứng minh các định lý còn đúng và đưa ra một ví dụ cho mỗi định lý hỏng. Cột mốc của cuốn sách là định lý phổ cho các toán tử compact tự liên hợp, cùng định lý luân phiên Fredholm. Hai định lý này giải bài toán sợi dây ở trên, và cùng với nó nhiều bài toán về dao động và nhiệt. Cuốn sách kết thúc với các phân bố, chúng cho phép bạn lấy đạo hàm một hàm có điểm gãy, và chúng là nền cho lý thuyết phương trình đạo hàm riêng.

Khi học xong cuốn sách, bạn có thể:

- tính chuẩn của các dãy, các hàm và các toán tử, và quyết định một không gian định chuẩn có đầy đủ, khả li, lồi ngặt hay lồi đều hay không;
- tìm điểm gần nhất của một không gian con đóng của một không gian Hilbert, khai triển một hàm theo một cơ sở trực chuẩn, và giải một bài toán biên dạng yếu bằng định lý Lax-Milgram;
- xác định không gian đối ngẫu của $c_0$, $\ell^p$, $L^p$ và $C(K)$, và chứng minh rằng $\ell^1$, $L^1$ và $C[0, 1]$ không phản xạ;
- mở rộng một phiếm hàm bằng định lý Hahn-Banach, tách các tập lồi bằng một siêu phẳng đóng, và xây dựng một giới hạn Banach;
- dùng nguyên lý bị chặn đều, định lý ánh xạ mở và định lý đồ thị đóng, và nói được mỗi định lý cần giả thiết đầy đủ nào;
- làm việc với hội tụ yếu và hội tụ yếu-sao, chứng minh định lý Banach-Alaoglu từ định lý Tychonoff, và tìm các điểm cực biên của một hình cầu đơn vị;
- tính toán tử liên hợp và phổ của một toán tử, tách phổ thành phần phổ điểm, phổ liên tục và phổ dư, và tính bán kính phổ bằng công thức Gelfand;
- chứng minh định lý luân phiên Fredholm cho $I - K$ với $K$ compact, mô tả phổ của một toán tử compact, và tính chỉ số của một toán tử Fredholm;
- chứng minh định lý phổ cho các toán tử compact tự liên hợp, nguyên lý min-max và định lý Mercer, và dùng chúng để tính tổng của $1/n^2$ và $1/n^4$;
- tính biến đổi Gelfand của $\ell^1(\mathbb{Z})$ và chứng minh bổ đề Wiener;
- lấy đạo hàm một phân bố, tính nghiệm cơ bản của toán tử Laplace trong mặt phẳng, và giải thích vì sao không gian các hàm thử không có chuẩn nào cho đúng sự hội tụ của nó.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ ba đại học đã học xong N6 Độ đo và A2 Đại số tuyến tính nâng cao. Nó cũng dành cho những người lớn tự học. Đây là cuốn sách giải tích thứ hai của năm thứ ba, sau N6. N8 Giải tích Fourier, N15 Hàm nhiều biến phức và N16 Lý thuyết ergodic bắt đầu từ cuốn sách này, và N20 Lý thuyết độ đo hình học dùng đến nó. P6 Giải tích ngẫu nhiên, P8 Xác suất nhiều chiều, C17 Giải tích lồi, F22 Khai thác chứng minh và X6 Toán học cô đặc cũng bắt đầu từ nó.

Bạn cần phần lõi của N6 và các Chương 7, 8, 9 và 12 của nó, như N6 nói trong lộ trình tới cuốn sách này. Các chương đó cho các không gian $L^p$ với bất đẳng thức Hölder, định lý hình chiếu trong $L^2$, định lý Radon-Nikodym, và biểu diễn Riesz của các phiếm hàm trên $C(K)$ bằng các độ đo. Bạn cần lộ trình giải tích của A2, các Chương 1 đến 6, 8, 9 và 13. Lộ trình đó cho không gian đối ngẫu và không gian song đối ngẫu, tích trong và toán tử liên hợp, định lý phổ cho các toán tử chuẩn tắc, cùng chuẩn và bán kính phổ của ma trận.

Từ N3 bạn cần phần lõi, các Chương 1 đến 7, và các Chương 8, 9, 12 và 13, như N3 nói trong lộ trình tới cuốn sách này. Các chương đó cho không gian định chuẩn và không gian Banach, ánh xạ tuyến tính bị chặn, chuỗi Neumann, và định lý phạm trù Baire cùng nguyên lý bị chặn đều. Chúng cũng cho các hàm có biến phân bị chặn cùng tích phân Riemann-Stieltjes, và tính đầy đủ của $L^1[a, b]$. Cuốn sách này còn dùng ba phần của N3 mà lộ trình tới cuốn sách này không nêu tên. Phần thứ nhất là định lý Arzelà-Ascoli cùng các toán tử compact của N3, Chương 10. Phần thứ hai là định lý Stone-Weierstrass của N3, Chương 14. Phần thứ ba là định lý hàm ngược của N3, Mục 11.6, mà Mục 5.7 dùng đến. Từ G1 bạn cần các Chương 1 đến 3, 5 đến 7, 9, 11 và 12, như G1 nói trong lộ trình tới cuốn sách này. Chương 7 của cuốn sách này cũng dùng các lưới của G1, Chương 8. Từ F3 bạn cần tiên đề chọn và bổ đề Zorn, F3, Mục 1.6 và 7.3. Mục 8.4 và Chương 12 dùng định lý Green của N2, Mục 13.4, và Chương 12 dùng định lý Gauss của N2, Mục 15.5.

Bao đóng các kiến thức cần có của cuốn sách này còn gồm A1, F1, N1 và N2, cùng các cuốn sách phổ thông. Hãy làm bài kiểm tra @sec:n7-are-you-ready trước. Bài này mất khoảng 45 phút. Mỗi đáp án nêu tên mục của N6, A2, A1, N3 hoặc G1 dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một bài toán mà chương giải quyết.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn trước mà chương dùng đến.
4. Các mục. Mỗi mục mở đầu bằng một không gian hoặc một toán tử mà bạn có thể tính toán bằng tay. Sau đó nó đưa ra định nghĩa, định lý với chứng minh đầy đủ, và thêm ví dụ. Một chứng minh dài bắt đầu bằng kế hoạch của nó trong các bước được đánh số, và chứng minh đi theo kế hoạch đó. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Thuật toán. Mỗi chương đưa ra các thuật toán cùng chương trình viết bằng ngôn ngữ Go. Chẳng hạn chuẩn của một ma trận xấp xỉ $V$, các trị riêng của một ma trận xấp xỉ $K$, và các hệ số của $1/f$ trong bổ đề Wiener. Các chương trình nằm trong thư mục `examples/N7` của mã nguồn cuốn sách, cùng các phép thử kiểm tra các số của chúng với các giá trị chính xác.
6. Lean. Lean là một chương trình máy tính kiểm tra từng bước của một chứng minh. Thư viện Mathlib của nó có một phần lớn của giải tích hàm. Nhiều định nghĩa và định lý của cuốn sách này được gắn với tên của chúng trong Mathlib, và mỗi chương có một bài tập trong Lean. Một khung mang tên “Trong Lean” cho biết tên trong Lean của phát biểu ở phía trên nó và phát biểu đó theo cách Lean đọc, và bạn có thể bỏ qua khung này. F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
9. Một bản tóm tắt.
10. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, một số lấy từ các bài báo và các cuốn sách kinh điển. Mỗi bài tập có lời giải hoặc gợi ý ở cuối chương của nó.

Một vài định lý được phát biểu không kèm chứng minh, vì chứng minh của chúng dài hoặc cần các công cụ của các cuốn sách sau. Văn bản đánh dấu từng định lý như vậy, nói nơi tìm chứng minh của nó, và kiểm tra nó trên các ví dụ. Một số chương kết thúc bằng một mục có tiêu đề bắt đầu bằng “Liên kết”. Mục đó cho thấy chương gặp một cuốn sách nằm ngoài bao đóng các kiến thức cần có ở đâu, chẳng hạn N4 Phương trình vi phân thường hoặc N5 Giải tích phức. Không mục nào về sau của cuốn sách này dùng một mục Liên kết.

## Cách đọc

Chứng minh là nội dung chính của cuốn sách này. Hãy đọc mỗi chứng minh với một cây bút chì. Trước khi đọc một chứng minh, hãy thử tự tìm ý tưởng trong vài phút. Sau khi đọc xong, hãy gấp sách lại và viết lại chứng minh bằng lời của chính bạn.

Hãy tính toán trước khi đọc một định lý. Bốn toán tử trở lại trong mọi chương.

- Toán tử Volterra $V$ trên $L^2[0, 1]$, với $(Vf)(x) = \int_0^x f$. Nó gửi $1$ thành $x$, $x$ thành $x^2/2$, và $x^{n-1}/(n-1)!$ thành $x^n/n!$. Chuẩn của nó là $2/\pi$, nó không có trị riêng nào, và phổ của nó là $\{0\}$.
- Phép dịch phải $S$ trên $\ell^2$, với $S(x_1, x_2, \ldots) = (0, x_1, x_2, \ldots)$. Nó bảo toàn mọi chuẩn, nhưng nó không là toàn ánh, và nó không có trị riêng nào. Phổ của nó là đĩa đơn vị đóng. Phép dịch trái nhận mỗi $z$ với $|z| < 1$ làm trị riêng, với vectơ riêng $(1, z, z^2, \ldots)$.
- Toán tử nhân $M$ trên $L^2[0, 1]$, với $(Mf)(x) = x f(x)$. Nó tự liên hợp, phổ của nó là $[0, 1]$, và nó không có trị riêng nào.
- Toán tử $K$ của sợi dây ở trên. Nó compact và tự liên hợp, với các trị riêng $1/(n^2\pi^2)$ và các hàm riêng $\sqrt{2} \sin(n\pi x)$.

Trước khi đọc một định lý tổng quát, hãy kiểm tra nó trên một trong các toán tử này.

Hãy kiểm tra mỗi định lý trên ma trận trước. Phần lớn các định lý của cuốn sách này có một phiên bản cho ma trận mà A1 hoặc A2 đã chứng minh. Hãy viết phiên bản đó ra, rồi hỏi bước nào trong chứng minh của nó cần đến tính hữu hạn chiều. Văn bản cũng làm như vậy, rồi cho thấy điều gì hỏng hoặc thay đổi khi số chiều vô hạn.

Hãy chạy chương trình của chương sau khi bạn đã làm một trường hợp nhỏ bằng tay. Chuẩn của một ma trận xấp xỉ $V$ tiến tới $2/\pi \approx 0.6366$, và bạn có thể nhìn thấy nó làm như vậy. Trị riêng lớn nhất của một ma trận xấp xỉ $K$ tiến tới $1/\pi^2 \approx 0.1013$.

## Ký hiệu

$X$ và $Y$ là các không gian định chuẩn, và $\|x\|$ là chuẩn của $x$. $H$ là một không gian Hilbert, và $\langle x, y \rangle$ là tích trong của nó. $B(X, Y)$ là không gian các ánh xạ tuyến tính bị chặn từ $X$ vào $Y$ với chuẩn toán tử $\|T\|$, và $B(X) = B(X, X)$. $I$ là ánh xạ đồng nhất. $X^*$ là không gian đối ngẫu của $X$, không gian các phiếm hàm tuyến tính bị chặn trên $X$, và $X^{**}$ là không gian song đối ngẫu của nó. Với $x \in X$ và $f \in X^*$, phép ghép cặp $\langle x, f \rangle$ là số $f(x)$. Cùng một cặp ngoặc chỉ một phép ghép cặp và một tích trong, và văn bản nói rõ nó muốn chỉ cái nào khi cả hai cùng xuất hiện. Với $T \in B(X, Y)$, $T'$ là toán tử liên hợp Banach trong $B(Y^*, X^*)$. Với $T \in B(H)$, $T^*$ là toán tử liên hợp Hilbert, như với ma trận trong A2.

$\sigma(T)$ là phổ của một toán tử $T$, và $r(T)$ là bán kính phổ của nó. Các cuốn sách trước dùng các chữ này theo những cách khác. Trong N6, $\sigma(\mathcal{C})$ là σ-đại số sinh bởi một họ $\mathcal{C}$ các tập, và trong A1, $\sigma_i$ là một giá trị kỳ dị của một ma trận. A2 viết bán kính phổ của một ma trận là $\rho(A)$. Trong cuốn sách này, $\sigma(T)$ luôn là một phổ và $r(T)$ luôn là một bán kính phổ. $\ell^p$ là không gian các dãy với $\sum |x_n|^p < \infty$, hoặc các dãy bị chặn khi $p = \infty$, và $c_0$ là không gian các dãy tiến tới 0. $L^p$ là không gian của N6, và $C(K)$ là không gian các hàm liên tục trên một không gian compact $K$ với chuẩn sup. Trong cuốn sách này $K$ cũng là toán tử của sợi dây, và văn bản giữ cho hai nghĩa tách biệt. Với một tập mở $\Omega$ trong $\mathbb{R}^n$, $\mathcal{D}(\Omega)$ là không gian các hàm thử trên $\Omega$ và $\mathcal{D}'(\Omega)$ là không gian các phân bố trên $\Omega$. Một tham chiếu như “N6, Mục 8.7” chỉ đến một mục của N6. Một phát biểu được đánh số của một cuốn sách trước được trích dẫn theo cùng cách, với tên cuốn sách đứng trước, như “N3, Định lý” kèm số của nó.

## Bốn phần

Phần I, Chương 1 đến 3, đưa ra các không gian và các toán tử. Chương 1 xây dựng các không gian Banach $\ell^p$, $c_0$, $C[0, 1]$ và $L^p$, cùng không gian thương, cơ sở và hình dạng của hình cầu đơn vị. Chương 2 nói về không gian Hilbert: phép chiếu trực giao, định lý Riesz-Fréchet, cơ sở trực chuẩn và định lý Lax-Milgram. Chương 3 gặp bốn toán tử, chuẩn toán tử, chuỗi Neumann và các không gian đối ngẫu. Phần II, Chương 4 đến 7, gồm các định lý lớn và tính đối ngẫu. Đó là định lý Hahn-Banach cùng phép tách, và các định lý bị chặn đều, ánh xạ mở và đồ thị đóng. Tiếp theo là không gian đối ngẫu của $L^p$ cùng tính phản xạ, và các tôpô yếu và yếu-sao cùng các định lý Banach-Alaoglu và Krein-Milman. Phần III, Chương 8 đến 10, nói về các toán tử và phổ của chúng: toán tử liên hợp và phổ, toán tử compact và định lý luân phiên Fredholm, và định lý phổ cho các toán tử compact tự liên hợp. Phần IV, Chương 11 và 12, đi ra ngoài các toán tử trên một không gian Banach theo hai hướng. Chương 11 nghiên cứu đại số Banach, biến đổi Gelfand và C*-đại số. Chương 12 rời các không gian định chuẩn để tới các không gian lồi địa phương, cùng các hàm thử và các phân bố.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn, và mỗi lộ trình sau phần lõi dẫn tới một nhóm các cuốn sách về sau. Mỗi lộ trình chứa mọi mục mà các mục của nó dùng đến.

- Phần lõi, cho mọi bạn đọc: Chương 1 đến 5.
- Lộ trình tới cột mốc và tới N12 Lý thuyết phổ: phần lõi, rồi Mục 7.1 và 7.2, và Chương 8, 9 và 10. Để có phép tính hàm, thêm Mục 7.4 và 7.5 và Chương 11.
- Lộ trình tới N8 Giải tích Fourier, và qua đó tới N9 Phương trình đạo hàm riêng và N11 Phương trình eliptic: phần lõi, rồi Chương 6 đến 10 và 12.
- Lộ trình tới xác suất (P6 và P8): phần lõi, rồi Chương 6 và 7, Mục 8.1 đến 8.6, Mục 9.1 và 9.2, và Mục 10.1 đến 10.6.
- Một khóa học một học kỳ: Chương 1 đến 5, Mục 7.1 và 7.2, và Chương 8 đến 10, với Mục 7.3 đến 7.5 làm một đề tài.
