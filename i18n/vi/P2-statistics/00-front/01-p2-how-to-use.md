---
title: Cách dùng cuốn sách này
source: content/P2-statistics/00-front/01-p2-how-to-use.md
source_hash: "d15c22a4"
translator: agent
reviewed_by: ""
---

Năm 1908, một nhà hóa học làm việc ở một nhà máy bia tại Dublin công bố một nghiên cứu về mười bệnh nhân đã dùng thử hai loại thuốc ngủ. Với một loại thuốc, các bệnh nhân ngủ nhiều hơn trung bình 1.58 giờ so với loại kia, và mười hiệu số có độ lệch chuẩn mẫu là 1.23 giờ. Hiệu số này là thật, hay chỉ do ngẫu nhiên? Với mười con số, xấp xỉ chuẩn của P1 không đủ tốt. Nhà hóa học ấy, W. S. Gosset, đã tìm ra phân phối mà câu hỏi này cần. Xác suất bắt đầu từ một mô hình và tính xem dữ liệu sẽ trông như thế nào. Thống kê đi theo chiều ngược lại: nó bắt đầu từ dữ liệu và hỏi mô hình có thể là gì. Cuốn sách này đưa ra các định lý làm cho bước đi đó trở nên trung thực, và các phương pháp suy ra từ chúng. @fig:p2-chapter-graph cho thấy bốn phần của cuốn sách và cách chúng phụ thuộc vào nhau.

::: figure fig:p2-chapter-graph {fig=p2-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này trong bốn phần, với tên rút gọn. Mọi phần đều dùng Phần I, nên Phần I được vẽ thành một dải nằm dưới các phần khác. Một mũi tên từ phần này đến phần kia nói rằng một chương của phần thứ hai dùng một chương của phần thứ nhất. Phần II được Phần III và Phần IV dùng, và Phần III được Phần IV dùng.
:::

## Vì sao nên đọc

Mọi ngành khoa học có đo đạc đều dùng thống kê. Một thử nghiệm lâm sàng, một cuộc thăm dò trước bầu cử, một phép thử một linh kiện mới trong nhà máy và việc huấn luyện một mô hình học máy đều đặt ra cùng những câu hỏi. Đâu là một phỏng đoán tốt cho một số chưa biết? Phỏng đoán đó có thể cách sự thật bao xa? Dữ liệu có phù hợp với một khẳng định không, hay chúng chống lại khẳng định đó? Cuốn sách này trả lời các câu hỏi ấy bằng chứng minh, và cho thấy cách tính từng câu trả lời trên dữ liệu thật.

Khi học xong cuốn sách, bạn có thể:

- mô tả một mẫu bằng các thống kê thứ tự, các phân vị, hàm phân phối thực nghiệm và ước lượng mật độ hạch của nó, và chứng minh định lý Glivenko-Cantelli;
- dẫn ra các phân phối khi bình phương, $t$ và $F$, và chứng minh rằng trung bình và phương sai của một mẫu chuẩn là độc lập;
- dùng định lý Slutsky và phương pháp delta cho các thống kê của mẫu lớn;
- đánh giá một ước lượng qua độ chệch, phương sai, sai số bình phương trung bình và tính vững của nó, và cải tiến nó bằng một thống kê đủ;
- tính các ước lượng hợp lý cực đại, chứng minh cận Cramér-Rao, và dùng xấp xỉ chuẩn của ước lượng hợp lý cực đại;
- xây dựng khoảng tin cậy từ các đại lượng trục, từ hàm hợp lý và cho một tỉ lệ, và giải thích ý nghĩa của xác suất phủ của chúng;
- thiết kế các kiểm định, chứng minh bổ đề Neyman-Pearson, tính giá trị p và lực của kiểm định, và nói được một giá trị p không có nghĩa là gì;
- cập nhật một phân phối tiên nghiệm liên hợp thành một phân phối hậu nghiệm, và tính trung bình hậu nghiệm, khoảng tin cậy Bayes và phân phối dự báo;
- dùng các kiểm định hạng, kiểm định hoán vị và bootstrap khi bạn không tin một mô hình tham số, và biết khi nào bootstrap thất bại;
- khớp một mô hình tuyến tính bằng bình phương tối thiểu, kiểm tra nó bằng phần dư và ma trận mũ, và thực hiện phân tích phương sai;
- chứng minh định lý Gauss-Markov và định lý Cochran, và từ chúng suy ra kiểm định $F$ chính xác cho một giả thuyết tuyến tính.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ hai đại học đã học xong P1 Xác suất, N2 Giải tích nhiều biến và A2 Đại số tuyến tính nâng cao. Sách cũng dành cho người lớn tự học muốn biết vì sao các phương pháp thống kê hoạt động. Những bạn đã biết các ý tưởng đầu tiên của S22 Thống kê sẽ gặp lại chúng ở đây, cùng với chứng minh. P7 Thống kê toán học bắt đầu từ cuốn sách này, và các cuốn sách sau về thống kê và về học từ dữ liệu cũng vậy.

Bạn cần Chương 3 đến 11 của P1: biến ngẫu nhiên, kỳ vọng và phương sai, các phân phối kinh điển, phân phối đồng thời, kỳ vọng có điều kiện, hàm sinh, các luật số lớn và định lý giới hạn trung tâm. Bạn cần Chương 10 đến 12 của A1: phép chiếu, bình phương tối thiểu, định lý phổ và ma trận xác định dương. Từ A2, bạn cần các toán tử dương và căn bậc hai của chúng trong Chương 9. Từ N2, bạn cần ma trận Hesse, các điểm tới hạn của Chương 7 và phép đổi biến trong tích phân bội của Chương 11. Hãy làm bài kiểm tra @sec:p2-are-you-ready trước. Bài mất khoảng 45 phút. Mỗi đáp án nêu tên mục của P1, A1, A2, N1 hay N2 dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một bài toán mà chương giải quyết.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn trước mà chương dùng đến.
4. Các mục. Mỗi mục bắt đầu bằng một tập dữ liệu hay một hình vẽ, rồi đưa ra định nghĩa, định lý với chứng minh đầy đủ, và các ví dụ có số liệu. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc, và nhiều lỗi trong số đó xuất hiện cả trong các công trình đã công bố.
5. Thuật toán. Nhiều mục đưa ra một thuật toán, cùng một chương trình viết bằng ngôn ngữ Go. Các chương trình nằm trong thư mục `examples/P2` của mã nguồn cuốn sách, cùng các phép thử kiểm tra chúng. Chúng tính các phân phối $t$, khi bình phương và $F$, khớp mô hình bằng hợp lý cực đại và bằng bình phương tối thiểu, và chạy các kiểm định hạng, kiểm định hoán vị và bootstrap.
6. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
7. Ghi chú: lịch sử của các ý tưởng, chúng dẫn tới đâu trong toán học về sau, và các sách khác.
8. Một bản tóm tắt.
9. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, một số lấy từ các bài báo nghiên cứu và các cuốn sách kinh điển. Mỗi bài tập có lời giải hoặc gợi ý ở cuối chương của nó. Mỗi chương cũng có một bài tập đánh dấu (Compute), yêu cầu viết một chương trình.

Sau nhiều phát biểu của cuốn sách này có một khung mang tên “Trong Lean”. Khung này cho biết tên của phát biểu trong Lean và phát biểu đó theo cách Lean đọc, và bạn có thể bỏ qua nó. Nhiều định lý của sách cũng được chứng minh trong Lean, một chương trình máy tính kiểm tra từng bước của một chứng minh, trong thư viện Lean của bộ sách. F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6.

## Cách đọc

Chứng minh là một nửa cuốn sách này, và dữ liệu là nửa còn lại. Hãy đọc mỗi chứng minh với một cây bút chì. Trước khi đọc một chứng minh, hãy tự tìm ý tưởng trong vài phút. Sau khi đọc, hãy gấp sách lại và viết lại chứng minh bằng lời của chính bạn.

Hãy thử mỗi phương pháp bằng tay trên các tập dữ liệu nhỏ. Một mẫu ba hay bốn số đã cho thấy phần lớn các ý tưởng: bạn có thể liệt kê mọi mẫu lặp lại, mọi hoán vị và mọi hạng của nó. Sau đó hãy chạy phương pháp trên một mẫu lớn bằng một chương trình, và so sánh kết quả với định lý. Một mô phỏng không chứng minh được một định lý, nhưng nó tìm ra một định lý sai rất nhanh.

Dữ liệu của cuốn sách có hai loại. Dữ liệu thật, như dữ liệu giấc ngủ của Gosset và số binh lính bị ngựa đá chết, được chép từ nguồn có ghi tên. Dữ liệu mô phỏng đến từ một chương trình với một hạt giống cố định, nên bạn có thể tạo lại chúng. Văn bản luôn nói rõ mỗi tập dữ liệu thuộc loại nào.

## Ký hiệu

$X_1, \dots, X_n$ là một mẫu: các biến ngẫu nhiên độc lập có chung một phân phối. Các chữ thường $x_1, \dots, x_n$ là các giá trị quan sát được. Chữ in hoa là ngẫu nhiên và chữ thường là dữ liệu, và cuốn sách giữ đúng quy ước này. $\bar X_n$ là trung bình mẫu và $S_n^2 = \frac{1}{n-1} \sum_i (X_i - \bar X_n)^2$ là phương sai mẫu. $X_{(1)} \le \dots \le X_{(n)}$ là các thống kê thứ tự, và $F_n$ là hàm phân phối thực nghiệm.

Một mô hình thống kê là một họ $\{P_\theta : \theta \in \Theta\}$ các phân phối, và $E_\theta$ và $\operatorname{Var}_\theta$ là kỳ vọng và phương sai dưới $P_\theta$. Một ước lượng của $\theta$ được viết là $\hat\theta$ hay $\hat\theta_n$. $L_n(\theta)$ là hàm hợp lý, $\ell_n(\theta) = \ln L_n(\theta)$, và $I(\theta)$ là thông tin Fisher của một quan sát. $z_\alpha$ là điểm $\alpha$ trên của phân phối chuẩn tắc, nên $\Phi(z_\alpha) = 1 - \alpha$. Tương tự, $t_{k,\alpha}$, $\chi^2_{k,\alpha}$ và $F_{m,n,\alpha}$ là các điểm $\alpha$ trên của các phân phối $t$, khi bình phương và $F$. $N_p(\mu, \Sigma)$ là phân phối chuẩn trên $\mathbb{R}^p$ với kỳ vọng $\mu$ và ma trận hiệp phương sai $\Sigma$.

Trong một mô hình tuyến tính, $X$ là ma trận thiết kế cỡ $n \times p$, $\beta$ là vectơ các hệ số và $H = X(X^\top X)^{-1} X^\top$ là ma trận mũ. $\hat Y = HY$ là các giá trị khớp, $e = Y - \hat Y$ là các phần dư, $\mathrm{RSS} = \|e\|^2$, và $s^2 = \mathrm{RSS}/(n - p)$. Trong Chương 7, $\pi(\theta)$ là một phân phối tiên nghiệm và $\pi(\theta \mid x)$ là một phân phối hậu nghiệm. Một tham chiếu như “P1, Mục 11.7” chỉ đến một mục của P1.

## Bốn phần

Phần I, gồm Chương 1 và 2, nói về mẫu. Chương 1 mô tả một mẫu bằng số và bằng hình, và chứng minh rằng hàm phân phối thực nghiệm hội tụ về hàm phân phối thật. Chương 2 tìm phân phối của các thống kê của một mẫu chuẩn, tức các phân phối khi bình phương, $t$ và $F$, và đưa ra các công cụ cho mẫu lớn. Phần II, gồm Chương 3 đến 5, nói về ước lượng: điều gì làm một ước lượng trở nên tốt, phương pháp hợp lý cực đại, và khoảng tin cậy. Phần III, gồm Chương 6 đến 9, nói về suy luận: kiểm định và giá trị p, suy luận Bayes, kiểm định hạng và kiểm định hoán vị, và bootstrap. Phần IV, gồm Chương 10 đến 12, nói về mô hình tuyến tính: hồi quy bình phương tối thiểu, phân tích phương sai, và mô hình tuyến tính chuẩn với các định lý Gauss-Markov và Cochran.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn, và mỗi lộ trình dẫn tới một nhóm sách sau.

- Lộ trình cốt lõi, cho một học kỳ: Chương 1 đến 6 và Chương 10.
- Lộ trình phân tích dữ liệu: Chương 1, 2, 3, 5, 6, 9 và 10. Mục 5.5 và 5.6 dùng Chương 4, nên hãy bỏ qua chúng trên lộ trình này.
- Lộ trình Bayes: Chương 1 đến 4 và Chương 7.
- Lộ trình phi tham số: Chương 1, Mục 6.1 và 6.2, và Chương 8 và 9.
- Lộ trình mô hình tuyến tính: Chương 2 và Chương 10 đến 12.
- Lộ trình tới P7 Thống kê toán học: Chương 2 đến 7 và Chương 12.
