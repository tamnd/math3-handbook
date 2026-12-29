---
title: "Cách dùng cuốn sách này"
source: content/C13-monte-carlo-methods/00-front/01-c13-how-to-use.md
source_hash: "d97ea41b"
translator: agent
reviewed_by: ""
---

Hãy ném một nghìn điểm ngẫu nhiên vào hình vuông đơn vị, và đếm số điểm rơi vào phần tư hình tròn. Tỉ lệ các lần trúng ước lượng diện tích của phần tư hình tròn, với sai số giảm như $n^{-1/2}$ theo số điểm $n$. Làm tương tự với tích phân của một hàm mười biến. Sai số vẫn giảm như $n^{-1/2}$, và một lưới có cùng số điểm cho sai số lớn hơn. Đây là phương pháp Monte Carlo: một tích phân là một kỳ vọng, và trung bình của các giá trị ngẫu nhiên ước lượng kỳ vọng đó. Cuốn sách này chứng minh khi nào phương pháp thành công, sai số của nó lớn đến mức nào, và cách làm sai số nhỏ đi. Khi không có được các giá trị độc lập với phân phối đúng, cuốn sách tạo ra chúng bằng một xích Markov có phân phối hội tụ về phân phối mục tiêu. Cột mốc của cuốn sách nằm ở Chương 8. Dưới một điều kiện trôi và một điều kiện chặn dưới, một xích Metropolis-Hastings hội tụ với tốc độ hình học. Khi đó các trung bình của nó thỏa một định lý giới hạn trung tâm. @fig:c13-chapter-graph cho thấy mười một chương của cuốn sách và cách chúng phụ thuộc vào nhau.

::: figure fig:c13-chapter-graph {fig=c13-front-chapter-graph width=0.95}
Mười một chương của cuốn sách này trong ba phần, với tên ngắn. Mỗi ô ghi tên phần của nó, và các ô của cùng một phần có chung một màu. Một mũi tên từ một chương đến một chương khác nói rằng một chứng minh hoặc một định nghĩa của chương thứ hai dùng chương thứ nhất. Một chương cũng dùng mọi chương mà từ đó có một đường đi gồm các mũi tên dẫn đến nó, và một mũi tên suy ra được từ một đường đi như vậy thì không được vẽ. Chương 8, cột mốc, có khung dày. Các mũi tên là quan hệ dùng trong chứng minh, không phải lời khuyên về thứ tự đọc: các Chương 2 và 11 dễ hơn sau Chương 1, và Chương 6 bắt đầu từ P4.
:::

## Vì sao nên đọc

Cuốn P1 Xác suất đã đưa ra ước lượng Monte Carlo thô và sai số $\sigma/\sqrt{n}$ của nó, phương pháp lấy mẫu loại bỏ, và xích Metropolis trên một tập hữu hạn. Cuốn P4 Quá trình ngẫu nhiên đã chứng minh định lý ergodic cho xích trên một tập đếm được, tiêu chuẩn Foster, và định lý giới hạn trung tâm cho xích bằng lý thuyết đổi mới. Cuốn C1 Giải tích số đã đưa ra các quy tắc cầu phương có sai số giảm như một lũy thừa của bước. Cuốn sách này nối ba cuốn đó lại, và nó đặt ra bốn câu hỏi. Sai số của một trung bình các giá trị ngẫu nhiên lớn đến mức nào, khi $n$ lớn và khi $n$ cố định? Làm sao tạo ra các giá trị ngẫu nhiên có một phân phối cho trước, và làm sao làm phương sai của chúng nhỏ đi? Khi các giá trị đến từ một xích trên một không gian tổng quát, trung bình có hội tụ không, và nhanh đến mức nào? Gradient, hạt và các mức độ chính xác đem lại thêm điều gì?

Các câu trả lời là các định lý của cuốn sách. Định lý giới hạn trung tâm, các cận Chebyshev và Hoeffding và cận dưới Bakhvalov trả lời câu hỏi thứ nhất. Phương pháp nghịch đảo, phương pháp loại bỏ, phương pháp tỉ số các biến đều, giảm phương sai, lấy mẫu quan trọng và tựa Monte Carlo trả lời câu hỏi thứ hai. Phép tách một xích tại một tập nhỏ, định lý ergodic bằng tái sinh, định lý Harris và định lý giới hạn trung tâm cho xích trả lời câu hỏi thứ ba. Các bộ lấy mẫu Langevin và Hamilton, bộ lọc hạt và các ước lượng đa mức trả lời câu hỏi thứ tư.

Khi đọc xong cuốn sách, bạn có thể:

- ước lượng một tích phân với một khoảng có độ phủ đã biết, và nói một sai số cho trước cần bao nhiêu mẫu, trong giới hạn và với một $n$ cố định;
- chứng minh rằng không quy tắc tất định nào vượt được tốc độ $n^{-1/d}$ trên các hàm Lipschitz trên $[0, 1]^d$;
- viết một bộ lấy mẫu cho một mật độ bằng phương pháp nghịch đảo, phương pháp loại bỏ, phương pháp tỉ số các biến đều, phương pháp hợp thành hoặc phương pháp ziggurat, và chứng minh rằng nó đúng;
- chọn giữa cặp đối nghịch, biến điều khiển, phân tầng, siêu lập phương Latin và lấy điều kiện, và chứng minh phương sai của từng phương pháp;
- thiết kế một bộ lấy mẫu quan trọng, đánh giá nó qua các trọng số, và chứng minh khi nào nó hiệu quả với một biến cố hiếm;
- chặn sai số của một quy tắc tựa Monte Carlo bằng độ lệch của các điểm của nó, dựng các điểm Halton và các quy tắc dàn, và nói vì sao $(\log n)^d/n$ gần với bậc tốt nhất;
- tách một xích trên một không gian tổng quát tại một tập nhỏ, và chứng minh định lý ergodic bằng tái sinh;
- viết các hạch Metropolis-Hastings và Gibbs cho một phân phối mục tiêu, và chứng minh rằng chúng giữ nó bất biến;
- chứng minh tính ergodic hình học từ một điều kiện trôi và một điều kiện chặn dưới, kiểm tra cả hai điều kiện cho một xích Metropolis bước ngẫu nhiên, và chứng minh định lý giới hạn trung tâm cho các trung bình của nó;
- chứng minh rằng thuật toán Langevin không hiệu chỉnh là co với một phân phối mục tiêu lõm loga mạnh, và rằng Monte Carlo Hamilton giữ phân phối mục tiêu của nó bất biến;
- chạy một bộ lọc hạt, chứng minh rằng ước lượng hàm hợp lý của nó không chệch, và chặn sai số của nó;
- tính chi phí của một ước lượng đa mức từ ba tốc độ, và chứng minh định lý độ phức tạp của Giles.

## Cuốn sách này dành cho ai

Cuốn sách dành cho học viên sau đại học đã học xong P4 Quá trình ngẫu nhiên và C1 Giải tích số. Nó cũng dành cho người lớn tự học. Bạn có thể học cùng bạn bè hoặc một lớp, cùng nhau chạy các chương trình và so sánh kết quả. Một cuốn sách về sau về định lượng độ bất định, C27, sẽ bắt đầu từ cuốn sách này.

Từ P4, bạn cần các phần mà lộ trình đọc hướng tới C13 của nó ghi tên: các Chương 1 đến 4, và các Mục 7.1 đến 7.3 và 7.8. Chúng cho bạn xích trên một tập đếm được, các độ đo bất biến từ các chuyến đi, định lý ergodic, tiêu chuẩn Foster, phép ghép cặp, các quá trình đổi mới và định lý giới hạn trung tâm cho xích. Chương 6 mở rộng các kết quả này cho không gian tổng quát, và Chương 8 mở rộng định lý giới hạn trung tâm.

Từ P3 Lý thuyết xác suất, bạn cần luật mạnh số lớn, và sự hội tụ yếu với bổ đề Slutsky và định lý portmanteau. Bạn cũng cần định lý giới hạn trung tâm, điều kiện Lindeberg và cận Berry-Esseen. Tiếp theo là kỳ vọng có điều kiện, martingale với định lý dừng tùy chọn, các phân phối nghiêng của lý thuyết độ lệch lớn, và các hạch trên không gian tổng quát. Từ P1, bạn cần ước lượng Monte Carlo thô, các bất đẳng thức Chebyshev và Hoeffding, phương pháp nghịch đảo, phương pháp loại bỏ, xích Metropolis, biến phân toàn phần và phép ghép cặp. Từ C1, bạn cần các quy tắc cầu phương của Chương 6 và các phương pháp một bước của Chương 10. Từ N6 Độ đo, bạn cần các định lý Fubini và Tonelli và các không gian $L^p$, và từ A1 Đại số tuyến tính, bạn cần phân tích Cholesky.

Bao đóng các kiến thức cần có của cuốn sách này gồm A1, A2, C1, D1, F1, F3, G1, N1, N2, N3, N6, P1, P3, P4 và các cuốn sách phổ thông trừ S22. Cuốn sách nhắc đến một số cuốn nằm ngoài bao đóng, trong các ghi chú và trong các chỉ dẫn mà không chứng minh nào dùng đến. Đó là P2 Thống kê, P6 Giải tích ngẫu nhiên, P7 Thống kê toán học, P8 Xác suất nhiều chiều, C8 Cơ học cổ điển và D15 Thuật toán ngẫu nhiên. Khi cần một kết quả của một cuốn như vậy, cuốn sách này chứng minh lại nó hoặc phát biểu nó kèm một nguồn. Hãy làm bài kiểm tra @sec:c13-are-you-ready trước. Bài mất khoảng một giờ. Mỗi đáp án ghi tên mục dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một câu hỏi mở đầu, được giải trên một ví dụ của kho ví dụ dưới đây.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn sách trước mà chương dùng đến.
4. Các mục. Mỗi mục đưa ra các định nghĩa, các định lý với chứng minh đầy đủ, và các ví dụ giải sẵn. Một chứng minh dài bắt đầu bằng kế hoạch của nó. Một định lý mà cuốn sách phát biểu không chứng minh được đánh dấu “chỉ phát biểu”, và nó ghi tên một nguồn.
5. Chương trình. Mỗi chương có một gói viết bằng ngôn ngữ Go, trong thư mục `examples/C13` của mã nguồn cuốn sách, với các phép thử kiểm tra các số của nó. Các hình của mỗi chương được vẽ bởi các chương trình trong thư mục `figs/C13`, với các hạt giống cố định.
6. Ghi chú về Lean. Lean là một chương trình máy tính kiểm tra từng bước của một chứng minh, và F1 dạy cách đọc nó. Mã nguồn của mỗi định nghĩa và định lý cho biết thư viện Mathlib của Lean có nó hay không, và dưới tên gì.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
9. Một bản tóm tắt.
10. Mười sáu bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, một số lấy từ các bài báo nghiên cứu. Một bài tập có tên “Tính toán” yêu cầu bạn đổi một tham số của chương trình và dự đoán kết quả trước khi chạy. Một bài tập khác có tên “Lean” yêu cầu một chứng minh trong Lean. Mỗi bài tập có lời giải hoặc gợi ý.

## Cách đọc

Hãy chạy chương trình trước, và đoán kết quả của nó trước khi đọc chứng minh. Cuốn sách giữ năm quy tắc.

- Mỗi ý tưởng mới bắt đầu bằng ví dụ nhỏ nhất, lấy từ một kho ví dụ cố định. Kho gồm tích phân của $e^x$ trên $[0, 1]$, diện tích của phần tư hình tròn, và đuôi $\mathbb{P}(Z > 5)$ của một biến chuẩn tắc $Z$. Kho cũng có các hàm dưới dấu tích phân $\prod_{j \le d} (1 + (x_j - \frac12)/j)$ và $\prod_{j \le d} e^{x_j}/(e - 1)$ trên $[0, 1]^d$, và xích $X_{n+1} = \rho X_n + \sqrt{1 - \rho^2} \, \varepsilon_{n+1}$ với $\rho = 0.9$. Các phân phối mục tiêu là phân phối chuẩn, phân phối Student với ba bậc tự do, phân phối Gauss $N(0, \mathrm{diag}(1, 100))$, và một phân phối Gauss hai chiều với hệ số tương quan $\rho$. Kho kết thúc với một mô hình không gian trạng thái Gauss tuyến tính và một quyền chọn mua kiểu châu Âu trên chuyển động Brown hình học.
- Một con số trong văn bản đến từ một chương trình trong `examples/C13`. Mỗi con số Monte Carlo đi kèm sai số chuẩn của nó và hạt giống của lần chạy.
- Một định lý được đánh dấu “chỉ phát biểu” không được chứng minh trong cuốn sách này. Văn bản nói rõ điều đó ngay chỗ phát biểu định lý, và ghi tên một nguồn. Không kết quả nào có chứng minh đầy đủ dựa trên một định lý chỉ phát biểu.
- Chữ “còn mở” có kèm năm. Khi văn bản nói một câu hỏi còn mở, nó ghi năm mà điều đó đúng, như trong “còn mở vào năm 2026”.
- Một khẳng định về chi phí ghi rõ mô hình của nó. Nó nói một bước tốn gì, chẳng hạn một giá trị của một mật độ, của gradient của mật độ hay của một quỹ đạo. Nó cũng ghi tên khoảng cách dùng để đo sai số.

Bạn có thể kiểm tra ngay một số con số của cuốn sách. Với biến chuẩn tắc $Z$, $\mathbb{P}(Z > 5) = 2.86651572 \cdot 10^{-7}$. Một ước lượng thô với sai số tương đối $0.1$ cần $3.49 \cdot 10^8$ lần rút. Với $10^6$ lần rút, xác suất không lần rút nào rơi vào biến cố vào khoảng $0.75$, và khi đó ước lượng bằng 0. Chương 1 giải thích các con số này, và Chương 4 sửa ước lượng.

## Ký hiệu

Chữ $\pi$ là phân phối mục tiêu, và cũng là mật độ của nó đối với một độ đo tham chiếu $\lambda$, là độ đo Lebesgue trừ khi một mục nói khác. Chữ $\pi$ cũng chỉ số $3.14159\ldots$ trong Mục 1.1, trong các hằng số của mật độ chuẩn và trong các hàm mũ của Chương 5. Ở lần dùng đầu tiên như vậy, mỗi chương đều nói rõ. $f$ là hàm cần lấy tích phân, $\theta = \pi(f)$ là tích phân của nó, $\hat{\theta}_n$ là một ước lượng từ $n$ mẫu, và $\sigma^2 = \operatorname{Var}_\pi f$ là phương sai của một mẫu. $n$ và $d$ là số mẫu và số chiều. $U$ và $U_i$ là các biến đều trong các Chương 1 đến 5, 10 và 11. $Z$ là một biến hoặc vectơ chuẩn tắc, còn $\mathbb{P}$ và $\mathbb{E}$ là xác suất và kỳ vọng.

$P$ là một hạch Markov, với $\mu P$, $Pf$ và $P^n$ như trong P3 và P4, và $\mu$ là một phân phối ban đầu. $Q$ và $q(x, y)$ là một hạch đề xuất và mật độ của nó, và $\alpha(x, y)$ là xác suất chấp nhận. Trong Chương 4, $q$ là mật độ đề xuất và $w = \pi/q$ là trọng số quan trọng. $C$, $\nu$ và $\varepsilon$ là một tập nhỏ, một xác suất chặn dưới và hằng số trong $P(x, \cdot) \ge \varepsilon \nu$ trên $C$. $V$ là một hàm độ trôi với các hằng số $\gamma$ và $K$ trong $PV \le \gamma V + K$. $d_{\mathrm{TV}}$ là khoảng cách biến phân toàn phần của P1, hiệu lớn nhất của hai phân phối trên một tập. Trong Chương 8, $\rho_\beta$ là một khoảng cách có trọng, với $\rho_0 = 2 d_{\mathrm{TV}}$. $g$ là nghiệm của phương trình Poisson $g - Pg = f - \pi(f)$, và $\sigma^2_\infty(f)$ là phương sai tiệm cận của một trung bình theo xích.

Trong Chương 5, $D^*_n$ và $D_2$ là độ lệch sao và độ lệch $L^2$ của $n$ điểm, và $V_{\mathrm{HK}}(f)$ là biến phân theo nghĩa Hardy và Krause. Trong Chương 9, $\pi \propto e^{-U}$ với một thế năng $U$, và $m$ và $L$ là các hằng số lồi và trơn. Ở đó $p$ là động lượng, và $W_2$ là khoảng cách Wasserstein bậc 2. Trong Chương 10, $M_t$, $G_t$, $\gamma_t$, $\eta_t$ và $Z_t$ thuộc về một mô hình Feynman-Kac, và $N$ là số hạt. Trong Chương 11, $\ell$ là một mức, $L$ là mức mịn nhất, và $\alpha$, $\beta$ và $\gamma$ là các tốc độ của Giles. Trong cả cuốn sách, $h$ là một cỡ bước. Một tham chiếu như “P4, Mục 2.6” chỉ đến một mục của P4.

## Ba phần

Phần I, các Chương 1 đến 5, dùng các điểm độc lập. Chương 1 chứng minh sai số của ước lượng thô, khoảng từ định lý giới hạn trung tâm, các cận với một $n$ cố định, và cận dưới cho các quy tắc tất định. Chương 2 tạo ra các biến ngẫu nhiên từ các số đều, bằng phương pháp nghịch đảo, phương pháp loại bỏ, phương pháp tỉ số các biến đều, phương pháp hợp thành và phương pháp ziggurat. Chương 3 làm phương sai nhỏ đi bằng cặp đối nghịch, biến điều khiển, phân tầng, siêu lập phương Latin và lấy điều kiện. Chương 4 đổi phân phối của các mẫu bằng lấy mẫu quan trọng, với biến cố hiếm là ứng dụng chính. Chương 5 thay các điểm ngẫu nhiên bằng các điểm trải ra đều, và chặn sai số bằng độ lệch.

Phần II, các Chương 6 đến 8, là Monte Carlo xích Markov. Chương 6 nghiên cứu xích trên không gian tổng quát, tách chúng tại một tập nhỏ, và chứng minh định lý ergodic bằng tái sinh. Chương 7 dựng các hạch Metropolis-Hastings và Gibbs và chứng minh rằng chúng giữ phân phối mục tiêu của chúng bất biến. Chương 8, cột mốc, chứng minh tính ergodic hình học bằng định lý Harris và định lý giới hạn trung tâm cho xích.

Phần III, các Chương 9 đến 11, thêm gradient, hạt và các mức. Chương 9 nghiên cứu các bộ lấy mẫu Langevin và Hamilton trong số chiều cao. Chương 10 dựng bộ lọc hạt và các phương pháp Monte Carlo tuần tự khác. Chương 11 dựng các ước lượng đa mức cho những đại lượng cần một phép rời rạc hóa.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây chỉ lấy những gì một mục tiêu cần. Một số lộ trình lấy vài mục của một chương, và các mục đó không dùng phần còn lại của chương.

- Hướng tới cột mốc: các Mục 1.2 và 1.3, 6.2 đến 6.4 và 6.8, 7.2 và 7.3, 8.2 và 8.3, và 8.5 đến 8.8.
- Định lý ergodic bằng tái sinh: các Mục 6.2 đến 6.7.
- Monte Carlo với các điểm độc lập: các Chương 1 đến 4.
- Tựa Monte Carlo: các Mục 1.2, 1.3, 1.6, 1.8, 3.4 và 3.5, và Chương 5.
- Lấy mẫu trong số chiều cao: các Mục 6.2, 6.3, 7.2, 8.2 và 8.3, và Chương 9.
- Lọc: các Mục 1.2, 1.3, 4.2 đến 4.5, 6.2 và 7.2, và Chương 10.
- Tài chính tính toán: các Chương 1, 3, 4 và 11.
- Đi từ P4: đọc P4, các Chương 1 đến 4 và các Mục 7.1 đến 7.3 và 7.8, trước Chương 6.
- Một khóa học một học kỳ: các Chương 1 đến 4 trừ các Mục 1.7, 2.8 và 4.8, rồi các Chương 6 đến 8 trừ các Mục 6.9, 7.8 và 8.9.

Chương trình của @fig:c13-chapter-graph kiểm tra từng lộ trình: mọi mục mà một lộ trình lấy chỉ dùng những mục mà lộ trình đó cũng lấy.
