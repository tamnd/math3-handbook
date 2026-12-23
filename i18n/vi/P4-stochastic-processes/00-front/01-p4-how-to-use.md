---
title: Cách dùng cuốn sách này
source: content/P4-stochastic-processes/00-front/01-p4-how-to-use.md
source_hash: "d705a852"
translator: agent
reviewed_by: ""
---

Lấy một đồng xu cân đối, bước lên một bước mỗi lần được mặt ngửa và bước xuống một bước mỗi lần được mặt sấp. Sau một triệu bước, thu nhỏ thời gian một triệu lần và không gian một nghìn lần. Quỹ đạo bạn thấy trông giống quỹ đạo của các hạt từ hạt phấn hoa trong nước. Thay đồng xu bằng các bước có phân phối bất kỳ với trung bình 0 và phương sai 1, và giới hạn vẫn có cùng phân phối. Giới hạn này là chuyển động Brown, và định lý nói điều đó là nguyên lý bất biến Donsker, cột mốc của cuốn sách này. Một quá trình ngẫu nhiên là một đại lượng ngẫu nhiên thay đổi theo thời gian: thời tiết của từng ngày, số khách trong một hàng đợi, quy mô của một dòng họ, hay vị trí của một hạt. Cuốn sách này dựng các quá trình chính, chứng minh các quy luật dài hạn của chúng, và kết thúc với chuyển động Brown, quá trình mà mọi bước ngẫu nhiên có trung bình 0 và phương sai hữu hạn đều trông giống khi nhìn từ xa. @fig:p4-chapter-graph cho thấy mười ba chương của cuốn sách và cách chúng phụ thuộc vào nhau.

::: figure fig:p4-chapter-graph {fig=p4-front-chapter-graph width=0.95}
Mười ba chương của cuốn sách trong năm phần, với tên ngắn. Mỗi khung ghi tên phần của nó, và các khung của cùng một phần có cùng một màu. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Một chương cũng dùng mọi chương mà từ đó có một đường đi theo các mũi tên đến nó, và một mũi tên suy ra được từ một đường đi như vậy thì không được vẽ. Một mũi tên nét đứt nói rằng chương thứ hai chỉ dùng một phần của chương thứ nhất. Chương 10 chỉ dùng các Mục 9.4 đến 9.6 của Chương 9, và Chương 12 chỉ dùng các Mục 11.2 và 11.7 của Chương 11. Chương 13 chỉ dùng các Mục 11.4 và 11.7. Chương 12 không dùng Mục 11.4, nên mũi tên từ Chương 11 đến Chương 13 được vẽ, dù một đường đi qua Chương 12 cũng nối hai chương này.
:::

## Vì sao nên đọc

Cuốn P3 Lý thuyết xác suất chứng minh các định lý giới hạn cho một dãy biến ngẫu nhiên. Nó cũng có cái nhìn đầu tiên về ba quá trình: xích Markov cho bởi một hạch, quá trình Poisson và chuyển động Brown. Cuốn sách này bước từ một dãy sang cả một quỹ đạo ngẫu nhiên, và hỏi quỹ đạo đó làm gì về lâu dài. Nó đặt ra bốn câu hỏi. Một quá trình sống trên không gian nào khi thời gian của nó chạy qua một tập vô hạn? Khi nào một xích ổn định về một phân phối dừng, và nhanh đến mức nào? Các bước nhảy của một hàng đợi, các lần đổi mới của một cỗ máy và các thế hệ của một dòng họ tuân theo những phân phối nào? Một quỹ đạo Brown trông như thế nào, và vì sao mọi bước ngẫu nhiên đều trông giống nó?

Các câu trả lời là các định lý của cuốn sách. Định lý mở rộng Kolmogorov dựng một quá trình từ các phân phối hữu hạn chiều của nó. Định lý ergodic cho xích trên một tập đếm được, các tiêu chuẩn Foster-Lyapunov và các cận cho thời gian trộn trả lời câu hỏi thứ hai. Các quá trình điểm Poisson, các xích thời gian liên tục, lý thuyết đổi mới và các quá trình phân nhánh trả lời câu hỏi thứ ba. Cách dựng chuyển động Brown, các tính chất quỹ đạo của nó, nguyên lý phản xạ và định lý Donsker trả lời câu hỏi thứ tư.

Khi đọc xong cuốn sách, bạn có thể:

- dựng một quá trình từ các phân phối hữu hạn chiều của nó trên một tập chỉ số bất kỳ, và nói phân phối của nó thấy được những biến cố nào;
- quyết định xem một xích trên một tập đếm được là tạm thời, hồi quy không hay hồi quy dương, bằng tính toán, bằng các chuyến đi và bằng các hàm thử, và chứng minh định lý ergodic;
- chặn thời gian trộn của một xích bằng phép ghép cặp, bằng một thời điểm đạt phân phối dừng mạnh, bằng khe phổ và bằng độ dẫn;
- dựng các quá trình điểm Poisson trên các không gian tổng quát, ánh xạ và đánh dấu chúng, và tính toán với định lý Campbell;
- dựng một xích thời gian liên tục từ ma trận Q của nó trên một tập đếm được, quyết định xem nó có bùng nổ không, và tìm phân phối dài hạn của nó, với các hàng đợi và các mạng hàng đợi làm ví dụ;
- chứng minh các định lý đổi mới và dùng chúng cho tuổi của một quá trình, phần thưởng đổi mới, định luật Little và hàng đợi M/G/1;
- phân loại một quá trình phân nhánh, tính xác suất tuyệt chủng và tổng số con cháu của nó, và xấp xỉ một dịch bệnh bằng một quá trình phân nhánh;
- dựng một quá trình Gauss từ hàm hiệp phương sai của nó, tìm độ đo phổ và khai triển Karhunen-Loève của nó, và dự báo bằng hồi quy quá trình Gauss;
- dựng chuyển động Brown theo ba cách, và chứng minh định lý Kolmogorov-Chentsov;
- chứng minh luật Blumenthal, môđun liên tục Lévy và luật lôgarit lặp cho chuyển động Brown;
- dùng phép dừng tùy chọn trong thời gian liên tục, tính Markov mạnh và nguyên lý phản xạ để tính phân phối của các cực đại, các thời điểm chạm mức và các không điểm cuối cùng;
- chứng minh nguyên lý bất biến Donsker bằng tính chặt và một lần nữa bằng phép nhúng Skorokhod, và dùng nó để tìm các phân phối giới hạn của các bước ngẫu nhiên.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ tư đại học đã học xong P3 Lý thuyết xác suất. Nó cũng dành cho người lớn tự học. Bạn có thể học cùng bạn bè hoặc một lớp, cùng chạy các mô phỏng và so sánh kết quả. Các cuốn P6 Giải tích ngẫu nhiên, P10 Thấm và các mô hình lưới, P13 Hệ hạt tương tác và tính phổ quát KPZ, P14 Thời gian trộn và P17 Thống kê Bayes phi tham số bắt đầu từ cuốn sách này. Các cuốn C13 Phương pháp Monte Carlo, C23 Toán sinh học, C24 Lý thuyết điều khiển, D15 Thuật toán ngẫu nhiên và D18 Đồ thị ngẫu nhiên cũng vậy.

Từ P3, bạn cần các phần mà lộ trình đọc hướng tới P4 của nó ghi tên. Đó là phần cốt lõi, các Chương 1 đến 4 và 9 đến 11, rồi các Chương 5, 6 và 7, rồi Phần IV, các Chương 12 và 13. Chúng cho bạn phân phối và tính độc lập, các luật 0-1 và luật mạnh số lớn, và sự hội tụ yếu với định lý Prokhorov. Chúng cũng cho bạn hàm đặc trưng và định lý giới hạn trung tâm, kỳ vọng có điều kiện, và martingale với các định lý của Doob. Sau cùng là các hạch Markov, quá trình Poisson, các xích thời gian liên tục trên một tập hữu hạn và cái nhìn đầu tiên về chuyển động Brown. Hãy đọc toàn bộ Chương 9 của P3, kể cả khi bạn đã đi theo một lộ trình ngắn hơn ở đó. Các Chương 1 và 9 của cuốn sách này dùng các hạch và các phân phối có điều kiện chính quy của P3, Mục 9.6, và Chương 9 dùng phép lấy điều kiện Gauss của P3, Mục 9.7.

Từ P1 Xác suất, bạn cần Chương 12 về xích Markov với một tập trạng thái hữu hạn hoặc đếm được: tính hồi quy, phân phối dừng, biến phân toàn phần và phép ghép cặp. Bạn cũng cần các quá trình phân nhánh và xác suất tuyệt chủng của chúng trong P1, Chương 9, và xích Metropolis trong P1, Chương 13. Từ N6 Độ đo, bạn cần định lý mở rộng Carathéodory, và từ N3 Giải tích thực, bạn cần định lý Arzelà-Ascoli. Từ G1 Tôpô, bạn cần các không gian Ba Lan, và từ A1 Đại số tuyến tính, bạn cần định lý phổ cho ma trận đối xứng. Từ D1 Toán rời rạc, bạn cần nguyên lý phản xạ cho đường đi trên lưới, nguyên lý bao hàm và loại trừ, và đồ thị siêu lập phương. Từ N2 Giải tích nhiều biến, bạn cần các hàm điều hòa.

Bao đóng các kiến thức cần có của cuốn sách này gồm A1, D1, F1, F3, G1, N1, N2, N3, N6, P1, P3 và các cuốn sách phổ thông trừ S22. Các cuốn P2 Thống kê, D2 Tổ hợp, C5 Phân tích dữ liệu, N4 Phương trình vi phân thường, N5 Giải tích phức và N10 Hệ động lực không nằm trong bao đóng. Nhiều bạn đọc đã gặp chúng, và tám mục là các liên kết đến chúng. Mục 2.8 liên kết đến N10, Mục 3.8 đến N4, Mục 4.8 đến C5 và Mục 5.8 đến P2. Mục 8.8 liên kết đến D2 và N4, Mục 9.8 đến C5, Mục 12.8 đến N5 và Mục 13.8 đến P2. Bạn có thể bỏ qua các mục liên kết này, và không mục nào về sau cần đến chúng. Hãy làm bài kiểm tra @sec:p4-are-you-ready trước. Bài mất khoảng 45 phút. Mỗi đáp án ghi tên mục của P3 dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một câu hỏi mở đầu về một tập dữ liệu thật hoặc một mô phỏng, chẳng hạn tỉ lệ ngày mưa trong một mùa đông hay số lần xáo cần để trộn đều một bộ bài.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn sách trước mà chương dùng đến.
4. Các mục. Mỗi mục mở đầu bằng dữ liệu hoặc một mô phỏng, rồi đưa ra các định nghĩa, các định lý với chứng minh đầy đủ, và các ví dụ giải sẵn. Một chứng minh dài bắt đầu bằng kế hoạch của nó trong các bước đánh số. Một định lý mà cuốn sách phát biểu không chứng minh thì nói rõ điều đó, và ghi tên một nguồn.
5. Chương trình. Mỗi chương có một gói viết bằng ngôn ngữ Go, trong thư mục `examples/P4` của mã nguồn cuốn sách, với các phép thử kiểm tra các số của nó. Mỗi chương cũng có 10 hình, mỗi hình được vẽ bởi một chương trình trong thư mục `figs/P4`.
6. Các khung có tên “Trong Lean”. Lean là một chương trình máy tính kiểm tra từng bước của một chứng minh, và F1, Chương 12 dạy cách đọc nó. Khung ghi tên của một định lý trong Lean và phát biểu của nó theo cách Lean đọc. Bạn có thể bỏ qua các khung này.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
9. Một bản tóm tắt.
10. Mười tám bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, một số lấy từ các bài báo kinh điển. Một bài tập có tên “Tính toán” yêu cầu bạn đổi một tham số của chương trình và dự đoán kết quả trước khi chạy. Một bài tập khác có tên “Lean” yêu cầu một chứng minh trong Lean. Mỗi bài tập có lời giải hoặc gợi ý.

Một vài định lý được phát biểu không kèm chứng minh, vì chứng minh của chúng cần nhiều hơn những gì cuốn sách này chứa được. Định lý de Finetti trong Chương 1 và định lý của Bayer và Diaconis về phép xáo bài kiểu riffle trong Chương 4 nằm trong số đó. Công thức Lévy-Khintchine trong Chương 5, định lý Blackwell cho các phân phối không có dạng lưới trong Chương 7 và giới hạn của quy mô một đợt bùng phát lớn trong Chương 8 cũng vậy. Văn bản đánh dấu từng định lý đó, nói nơi tìm chứng minh của nó, và kiểm tra nó trên một ví dụ hoặc một mô phỏng.

Thư viện Mathlib của Lean có định lý mở rộng Kolmogorov, định lý Ionescu-Tulcea, và các hạch bất biến, khả nghịch và tối giản. Nó có bộ lọc, thời điểm dừng và martingale trong thời gian rời rạc, biến phân toàn phần, định lý Prokhorov theo cả hai chiều, và các quá trình Gauss. Nó cũng có chuyển động Brown như một tính chất của một quá trình. Nó không có định lý ergodic cho xích, không có thời gian trộn, không có quá trình điểm, không có lý thuyết đổi mới và không có quá trình phân nhánh. Nó cũng không có định lý tồn tại cho chuyển động Brown và không có định lý Donsker, nên các kết quả này chưa có chứng minh trong Lean.

## Cách đọc

Hãy chạy mô phỏng trước, và đoán kết quả của nó trước khi đọc chứng minh. Mỗi quá trình gặp một ví dụ cụ thể trước khi gặp một định lý, và mỗi định lý nói nó dự đoán gì về ví dụ của nó. Một chương trình tính cả hai vế, nên bạn có thể so sánh chúng.

Cuốn sách giữ bốn quy tắc.

- Mỗi quá trình gặp một ví dụ cụ thể trước một định lý. Ví dụ là dữ liệu công khai thật có nguồn được trích dẫn, hoặc dữ liệu mô phỏng. @sec:p4-data liệt kê sáu tập dữ liệu thật và nói các mô phỏng cố định hạt giống của chúng thế nào.
- Mỗi định lý nói nó dự đoán gì về ví dụ của nó, và một chương trình tính cả hai vế. Ví dụ là tỉ lệ dài hạn của ngày mưa so với phân phối dừng của một xích, và xác suất tuyệt chủng của các dòng họ so với số đếm của một cuộc điều tra dân số.
- Mỗi định lý giới hạn được kiểm tra trên một mô phỏng trước khi chứng minh. Chương trình vẽ nhiều quỹ đạo và vẽ đồ thị của đại lượng mà định lý nói là hội tụ, và văn bản ghi số quỹ đạo và hạt giống.
- Mỗi chương có 10 hình, mỗi hình được vẽ bởi một chương trình trong `figs/P4`, và một gói Go trong `examples/P4` mà bạn có thể tính lại các số của nó.

Bạn có thể kiểm tra ngay một số con số của cuốn sách. Clarke đếm số bom bay rơi xuống 576 ô vuông ở phía nam London. Tổng cộng 537 lần trúng cho cường độ $0.9323$ trên một ô. Số ô có 0, 1, 2, 3, 4 và từ 5 lần trúng trở lên là 229, 211, 93, 35, 7 và 1. Phân phối Poisson với cường độ này dự đoán $226.7$, $211.4$, $98.5$, $30.6$, $7.1$ và $1.6$. Trong bảng của Lotka từ cuộc điều tra dân số năm 1920, một bé trai da trắng sinh ra ở Hoa Kỳ có trung bình $1.1451$ con trai. Xác suất để dòng nam của cậu bé bị tuyệt chủng là $0.8797$. Các Chương 5 và 8 giải thích các con số này.

## Ký hiệu

Tập $S$ là một không gian trạng thái đếm được, và $P$ là một ma trận chuyển hoặc một hạch trên nó, với $P^n(x, y)$ như trong P1. Phân phối và kỳ vọng của xích xuất phát tại $x$ là $\mathbb{P}_x$ và $\mathbb{E}_x$, như trong P3. Đại lượng $\tau_A$ là thời điểm chạm một tập $A$, $\tau_x^+$ là thời điểm quay lại $x$ lần đầu, và $m_x = \mathbb{E}_x \tau_x^+$ là thời gian quay lại trung bình. Trong Chương 4, $d(t)$ là khoảng cách biến phân toàn phần lớn nhất đến $\pi$ tại thời điểm $t$, và $s(t)$ là khoảng cách tách. Đại lượng $t_{\mathrm{mix}}(\varepsilon)$ là thời gian trộn, $\gamma$ là khe phổ, $\gamma_*$ là khe phổ tuyệt đối, và $t_{\mathrm{rel}} = 1/\gamma_*$ là thời gian hồi phục. Đại lượng $Q(A, B)$ là luồng từ $A$ đến $B$, và $\Phi_*$ là độ dẫn. Trong Chương 5, $N(A)$ là số điểm trong $A$, và $\Lambda$ là độ đo cường độ. Trong Chương 6, $Q$ là một ma trận Q như trong P3, $P_t$ là ma trận chuyển tại thời điểm $t$, và $\zeta$ là thời điểm bùng nổ. Trong Chương 7, $U(t)$ là hàm đổi mới, $A_t$ là tuổi như trong P3, và $R_t$ là thời gian còn lại. Trong Chương 8, $Z_n$ là kích thước của thế hệ $n$, $f$ là hàm sinh của phân phối số con, và $m$ là trung bình của nó. Ở đó $q$ là xác suất tuyệt chủng, và $W$ là giới hạn của $Z_n/m^n$. Trong Chương 9, $K(s, t)$ là một hàm hiệp phương sai. Quá trình $B_t$ là một chuyển động Brown như trong P3, $\mathcal{F}_{t+}$ là giới hạn phải của một bộ lọc, và $\mathcal{F}_{0+}$ là σ-đại số mầm như trong P3. Đại lượng $T_a$ là thời điểm chạm mức $a$ lần đầu, và $M_t$ là cực đại tích lũy. Trong Chương 13, $C[0, 1]$ là không gian các quỹ đạo liên tục với chuẩn sup, $\omega(x, \delta)$ là môđun liên tục của một quỹ đạo $x$, và $\widetilde{W}_n$ là bước ngẫu nhiên co giãn như trong P3. Một tham chiếu như “P3, Định lý 12.2” chỉ đến một phát biểu được đánh số trong P3.

## Năm phần

Phần I, Chương 1, đặt nền móng. Nó định nghĩa một quá trình bằng các phân phối hữu hạn chiều của nó và chứng minh định lý mở rộng Kolmogorov cho một không gian Ba Lan và một tập chỉ số bất kỳ. Nó cũng cho thấy σ-đại số tích không thấy được những biến cố nào, chẳng hạn biến cố một quỹ đạo là liên tục, và nó suy ra định lý Ionescu-Tulcea từ định lý mở rộng.

Phần II, các Chương 2 đến 4, nghiên cứu các xích trên một tập đếm được. Chương 2 cắt một quỹ đạo thành các chuyến đi, dựng các độ đo bất biến từ chúng, và chứng minh định lý ergodic và sự hội tụ theo phân phối. Chương 3 quyết định tính hồi quy và tính tạm thời bằng các hàm điều hòa và siêu điều hòa, và chứng minh tiêu chuẩn Foster. Chương 4 hỏi một xích trộn nhanh đến mức nào, và trả lời bằng phép ghép cặp, các thời điểm đạt phân phối dừng mạnh, khe phổ và độ dẫn.

Phần III, các Chương 5 đến 8, nghiên cứu các bước nhảy, các hàng đợi và các quần thể. Chương 5 dựng các quá trình điểm Poisson trên các không gian tổng quát, với phép ánh xạ, phép tỉa, phép đánh dấu và định lý Campbell. Chương 6 dựng các xích thời gian liên tục trên một tập đếm được từ ma trận Q của chúng, với sự bùng nổ, định lý ergodic, các hàng đợi nhiều người phục vụ và các mạng hàng đợi. Chương 7 chứng minh các định lý đổi mới và dùng chúng cho các hàng đợi và cho định lý giới hạn trung tâm cho xích. Chương 8 nghiên cứu các quá trình phân nhánh, tính tới hạn của chúng, tổng số con cháu, trường hợp nhiều loại và các dịch bệnh.

Phần IV, các Chương 9 đến 12, nghiên cứu các quá trình Gauss và chuyển động Brown. Chương 9 dựng các quá trình Gauss từ các hàm hiệp phương sai, với quá trình Ornstein-Uhlenbeck, cầu Brown, khai triển Karhunen-Loève và hồi quy quá trình Gauss. Chương 10 dựng chuyển động Brown bằng định lý Kolmogorov-Chentsov và bằng chuỗi Wiener. Chương 11 chứng minh các tính chất quỹ đạo: luật Blumenthal, môđun Lévy, luật lôgarit lặp và tập không điểm. Chương 12 chứng minh phép dừng tùy chọn trong thời gian liên tục, tính Markov mạnh, nguyên lý phản xạ và công thức Dynkin.

Phần V, Chương 13, chứng minh nguyên lý bất biến Donsker, cột mốc của cuốn sách. Nó chứng minh tính chặt trong $C[0, 1]$, đưa ra các ứng dụng của nguyên lý, dựng phép nhúng Skorokhod, và chứng minh luật lôgarit lặp cho các tổng.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các Chương 1, 2, 5, 9 và 10 là phần cốt lõi, dành cho mọi bạn đọc. Các lộ trình dưới đây lấy những gì một mục tiêu cần. Một số lộ trình chỉ lấy vài mục của một chương, và các mục đó không dùng phần còn lại của chương.

- Hướng tới cột mốc: Chương 1, các Mục 9.1 đến 9.6, rồi các Chương 10, 11, 12 và 13.
- Hướng tới P6 Giải tích ngẫu nhiên: các Chương 1, 5, 9, 10, 11, 12 và 13.
- Hướng tới P14 Thời gian trộn và D15 Thuật toán ngẫu nhiên: các Chương 1 đến 4.
- Hướng tới C13 Phương pháp Monte Carlo: các Chương 1 đến 4, và các Mục 7.1 đến 7.3 và 7.8.
- Hướng tới các hàng đợi và ứng dụng của chúng: các Chương 1, 2, 3, 5, 6 và 7.
- Hướng tới C23 Toán sinh học: các Chương 1, 2, 5, 7 và 8.
- Hướng tới D18 Đồ thị ngẫu nhiên: các Chương 1, 2, 5 và 8.
- Một khóa học một học kỳ: các Chương 1, 2, 3, 5, 9 và 10, các Mục 11.1, 11.2 và 11.7, và các Mục 12.1 đến 12.6.

Chương trình của @fig:p4-chapter-graph kiểm tra từng lộ trình: mỗi chương hoặc mục mà một lộ trình lấy chỉ dùng các chương và các mục mà lộ trình đó cũng lấy.
