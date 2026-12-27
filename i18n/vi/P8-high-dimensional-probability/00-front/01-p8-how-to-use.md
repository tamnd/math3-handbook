---
title: "Cách dùng cuốn sách này"
source: content/P8-high-dimensional-probability/00-front/01-p8-how-to-use.md
source_hash: "1f8d1aae"
translator: agent
reviewed_by: ""
---

Lấy một vectơ $g$ gồm 1000 số Gauss chuẩn tắc độc lập. Với mỗi vectơ đơn vị $t$, tích trong $\langle g, t\rangle$ lại là một số Gauss chuẩn tắc, nên cỡ của nó vào khoảng 1. Giá trị lớn nhất của tích trong này là bao nhiêu, nếu $t$ chạy trên một tập $T$ gồm các vectơ đơn vị?

Câu trả lời phụ thuộc vào tập đó. Nếu $T$ là toàn bộ mặt cầu thì tích trong lớn nhất là độ dài của $g$. Kỳ vọng của nó là 31.6, và trong phần lớn các lần lấy mẫu nó cách kỳ vọng này không quá 1.5. Nếu $T$ chỉ có 1000 vectơ của cơ sở chính tắc thì tích trong lớn nhất là tọa độ lớn nhất, và kỳ vọng của nó là 3.24. Tiếp theo, hãy làm các vectơ của cơ sở ngắn đi một chút, và cho vectơ thứ $k$ có độ dài $1/\sqrt{1 + \log k}$. Khi đó tích trong lớn nhất có kỳ vọng nhỏ hơn 2 trong mọi số chiều, dù có 1000 tọa độ hay $10^{100}$ tọa độ.

Vậy số điểm không quyết định cỡ của tích trong lớn nhất, và độ dài của các điểm cũng không quyết định nó. Cả ba trường hợp còn cho thấy một điều thứ hai. Tích trong lớn nhất là một hàm của 1000 biến độc lập, nhưng trong phần lớn các lần lấy mẫu nó chỉ cách kỳ vọng của nó không quá khoảng 1, và điều này đúng trong mọi số chiều. Vậy một tích trong lớn nhất có kỳ vọng lớn thì gần như hằng số.

Cột mốc của cuốn sách này là một định lý của Talagrand về câu hỏi trên. Định lý nói rằng kỳ vọng của tích trong lớn nhất được xác định, sai khác hai nhân tử hằng số, chỉ bởi hình học của $T$. Con số $\gamma_2(T)$ cho biết các tập hữu hạn có 1, 4, 16, 256 điểm và cứ thế tiếp tục có thể xấp xỉ mọi điểm của $T$ cùng một lúc tốt đến đâu. Các hằng số là như nhau cho mọi tập trong mọi số chiều.

Những câu hỏi như vậy có ở khắp nơi. Chuẩn của một ma trận ngẫu nhiên là số lớn nhất trong các số $\langle Ax, y\rangle$ khi $x$ và $y$ chạy trên mọi vectơ đơn vị. Sai số của một ước lượng từ một mẫu là sai số lớn nhất trên một lớp các hàm. Con đường từ tổng của các lần tung đồng xu đến định lý Talagrand là con đường qua cuốn sách này, và @fig:p8-chapter-graph vẽ con đường đó.

::: figure fig:p8-chapter-graph {fig=p8-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này, với các tiêu đề rút gọn, trong các khung của năm phần. Các Chương 1, 3, 6, 8, 10 và 12, được tô màu, dẫn đến cột mốc. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Một chương cũng dùng những chương mà từ đó có một đường gồm các mũi tên đi đến nó, và Chương 12 dùng sáu chương trong số các chương trước nó. Một chương thường chỉ dùng vài mục của một chương khác, và các lộ trình đọc dưới đây tính đến điều này. Hình chỉ vẽ những mũi tên không thể thay bằng một đường khác gồm các mũi tên.
:::

## Vì sao nên đọc

Trong số chiều thấp, một đối tượng ngẫu nhiên khó dự đoán. Trong số chiều cao, việc dự đoán thường dễ. Độ dài của một vectơ ngẫu nhiên, góc giữa hai vectơ như vậy, chuẩn của một ma trận ngẫu nhiên và độ dài của hành trình ngắn nhất qua các điểm ngẫu nhiên đều gần với kỳ vọng của chúng. Lý do luôn như nhau: có nhiều biến độc lập cùng tác động, và không một biến riêng lẻ nào có ảnh hưởng lớn.

Thống kê hiện đại, lý thuyết học và đại số tuyến tính số cho các ma trận lớn đều dùng điều này. Các ngành đó cần những cận tường minh, đúng cho mỗi cỡ chứ không chỉ trong giới hạn. Cuốn sách này chứng minh các cận như vậy.

Khi đọc xong cuốn sách, bạn có thể:

- tìm chuẩn thích hợp cho một biến có đuôi nhẹ, và từ đó tìm đuôi của một tổng;
- cho biết một vectơ ngẫu nhiên dài bao nhiêu, và hai vectơ như vậy tạo với nhau góc nào;
- chứng minh theo hai cách rằng một hàm Lipschitz của một vectơ Gauss gần với kỳ vọng của nó;
- dùng khoảng cách lồi của Talagrand và phương pháp entropy cho các hàm của những biến độc lập;
- chặn các giá trị kỳ dị của một ma trận ngẫu nhiên, và chuẩn của một tổng các ma trận ngẫu nhiên;
- so sánh hai quá trình Gauss qua các khoảng cách giữa các biến của chúng;
- tìm số chiều VC của một lớp các tập, và chứng minh một luật số lớn đều cho lớp đó;
- chặn cận trên đúng của một quá trình bằng phương pháp xâu chuỗi (tiếng Anh là *chaining*), và nhận ra khi nào tích phân Dudley quá lớn;
- cho biết một ma trận hiệp phương sai cần bao nhiêu mẫu, và một vectơ thưa cần bao nhiêu phép đo;
- chứng minh rằng $\gamma_2$ cho cỡ của mọi quá trình Gauss.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ nhất của một chương trình sau đại học đã học xong P3 Lý thuyết xác suất và N7 Giải tích hàm. Nó cũng dành cho người lớn tự học. P9 Ma trận ngẫu nhiên, P15 Thống kê nhiều chiều, C12 Toán học của học máy và C26 Đại số tuyến tính số ngẫu nhiên bắt đầu từ cuốn sách này. Hai cuốn về các vật thể lồi trong số chiều cao cũng bắt đầu từ nó: N46 và G42.

Bạn không cần thống kê, lý thuyết học, tối ưu lồi hay giải tích ngẫu nhiên. Bạn cần các phần sau đây của các cuốn sách trước.

- Từ P3: tính độc lập, phương pháp Lindeberg và các vectơ Gauss, hàm sinh tích lũy, kỳ vọng có điều kiện, và martingale cùng bất đẳng thức của Azuma và Hoeffding. Định nghĩa của chuyển động Brown được dùng trong các ví dụ.
- Từ P1: các bất đẳng thức của Markov và của Chebyshev, hàm sinh mômen, và bất đẳng thức Hoeffding.
- Từ N7: không gian đối ngẫu, các định lý của Hahn và Banach cùng sự tách các tập lồi, và không gian Hilbert.
- Từ N6: các định lý của Tonelli và của Fubini, các bất đẳng thức của Hölder và của Minkowski, định lý hội tụ bị trội, và tọa độ cực.
- Từ N3: các tập hoàn toàn bị chặn, tính compact và các ánh xạ Lipschitz.
- Từ A1 và A2: định lý phổ, các ma trận nửa xác định dương, phân tích giá trị kỳ dị và nguyên lý min-max.

Bao đóng của cuốn sách này còn chứa D1, F1, F3, G1, N1 và N2, cùng các cuốn của bậc phổ thông. Hãy làm bài kiểm tra @sec:p8-are-you-ready trước. Bài mất khoảng 60 phút. Mỗi đáp án nêu tên mục dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một bài toán mà chương giải. Thông thường bài toán là về một đối tượng ngẫu nhiên với các con số cụ thể, chẳng hạn 1000 lần tung đồng xu hoặc một ma trận gồm các dấu ngẫu nhiên.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn sách trước mà chương dùng.
4. Các mục. Chúng có các định nghĩa, các định lý với chứng minh đầy đủ, và các ví dụ giải sẵn. Văn bản so sánh mỗi cận với giá trị thật. Văn bản cũng nói khi nào cận là chặt, sai khác một hằng số, và đưa ra một trường hợp trong đó cận không chặt. Một chứng minh dài bắt đầu bằng kế hoạch của nó, viết bằng lời. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Thuật toán. Mỗi chương đưa ra các thuật toán với chương trình bằng ngôn ngữ Go. Ví dụ là đuôi chính xác của một phân phối nhị thức, số chiều VC của một lớp hữu hạn và một dãy phân hoạch dựng theo cách tham lam. Các chương trình nằm trong thư mục `examples/P8` của mã nguồn cuốn sách, với các phép thử so các con số của chúng với các giá trị chính xác.
6. Lean. Lean là một chương trình máy tính kiểm tra mọi bước của một chứng minh. Thư viện Mathlib của nó có các hàm sinh mômen dưới Gauss, entropy tương đối, số phủ và bổ đề của Sauer và Shelah. Mathlib không có phương pháp xâu chuỗi và không có các định lý so sánh các quá trình Gauss, nên phần lớn các định lý của cuốn sách này vẫn chờ một chứng minh hình thức. Mỗi chương có một bài tập bằng Lean. F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, với đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, chúng đi đến đâu trong toán học về sau, và các sách khác.
9. Một bản tóm tắt.
10. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn một phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, nhiều bài lấy từ các bài báo gốc. Mỗi bài tập có lời giải hoặc gợi ý ở cuối chương của nó.

Một vài định lý được phát biểu không kèm chứng minh, vì chứng minh của chúng cần những công cụ khác hoặc cần cả một cuốn sách riêng. Các bất đẳng thức đẳng chu trên mặt cầu và trong không gian Gauss là hai định lý như vậy. Văn bản đánh dấu từng định lý đó và nói nơi tìm chứng minh của nó. Các Chương 1, 3, 4, 8, 9 và 11 kết thúc bằng một mục Liên kết. Tiêu đề của mục này nêu tên một cuốn sách ngoài bao đóng, tức là một trong các cuốn C5, C6, D4, P2 và P4, và mục này cho thấy chỗ chương gặp cuốn sách đó. Không mục nào về sau của cuốn sách này dùng một mục Liên kết.

## Cách đọc

Phần lớn các định lý của cuốn sách này là các bất đẳng thức cho một xác suất. Hãy đọc mỗi chứng minh với một cây bút chì, và đặt ba câu hỏi cho mỗi bất đẳng thức.

Thứ nhất, bất đẳng thức nói gì cho một biến Gauss, hoặc cho một tổng các dấu? Ở đó bạn biết giá trị thật. Nếu một cận cách xa giá trị thật trong các trường hợp này thì chứng minh của nó đã làm mất một điều gì đó, và bạn có thể tìm ra dòng ấy.

Thứ hai, mỗi vế phụ thuộc thế nào vào số chiều $n$, vào số điểm $N$ và vào chuẩn $K$? Một hằng số được giấu trong chữ $C$ không bao giờ phụ thuộc vào các số này.

Thứ ba, tính độc lập được dùng ở đâu? Một số bước cần nó, chẳng hạn tích của các hàm sinh mômen. Các bước khác không cần, chẳng hạn cận hợp. Cận trên đúng của nhiều biến thường được chặn chỉ bằng các bước thuộc loại thứ hai.

Một vài ví dụ trở lại trong nhiều chương. Hãy thử mỗi định lý mới trên chúng.

- Tổng của $n$ dấu ngẫu nhiên, và giá trị lớn nhất của nó trên một tập các hệ số.
- Một vectơ Gauss chuẩn tắc $g$ trong $\mathbb{R}^n$, độ dài của nó và tọa độ lớn nhất của nó.
- Một vectơ ngẫu nhiên lấy từ cơ sở $\sqrt{n}\,e_1, \ldots, \sqrt{n}\,e_n$, tức là cơ sở chính tắc với độ dài đã đổi. Ma trận $\mathbb{E}[XX^\top]$ là $I$, như với $g$, nhưng các hình chiếu của vectơ này có thể có đuôi nặng hơn nhiều.
- Một ma trận $m \times n$ có các phần tử là các dấu ngẫu nhiên hoặc các số Gauss độc lập.
- Các điểm $e_k/\sqrt{1 + \log k}$. Các phương pháp đơn giản thất bại với những điểm này.

## Ký hiệu

Các ký hiệu $\mathbb{P}$ và $\mathbb{E}$ chỉ xác suất và kỳ vọng, và $\log$ là lôgarit tự nhiên. Ký hiệu $|x|$ chỉ chuẩn Euclid của $x \in \mathbb{R}^n$, và $\langle x, y\rangle$ là tích trong. Chuẩn dưới Gauss của một biến ngẫu nhiên là $\lVert X \rVert_{\psi_2}$, và chuẩn dưới mũ là $\lVert X \rVert_{\psi_1}$. Chương 1 định nghĩa cả hai.

Chữ $g$ chỉ một vectơ Gauss chuẩn tắc, $G$ là một ma trận có các phần tử là các biến Gauss chuẩn tắc độc lập, và $\gamma^n$ là phân phối của $g$ trong $\mathbb{R}^n$. Các chữ $\varepsilon_1, \varepsilon_2, \ldots$ có chỉ số là các dấu ngẫu nhiên độc lập, còn $\varepsilon$ không có chỉ số là một số nhỏ. Chữ $\theta$ chỉ một điểm ngẫu nhiên của mặt cầu $S^{n-1}$ với phân phối đều $\sigma_{n-1}$.

Một ma trận có $m$ hàng và $n$ cột. Các giá trị kỳ dị của nó là $s_1 \ge s_2 \ge \cdots \ge s_n$, chuẩn toán tử của nó là $\lVert A \rVert$ và chuẩn Frobenius của nó là $\lVert A \rVert_F$. Với các ma trận đối xứng, $A \preceq B$ nói rằng $B - A$ là nửa xác định dương.

Ký hiệu $N(T, d, \varepsilon)$ chỉ số phủ: số nhỏ nhất các hình cầu mở có bán kính $\varepsilon$ và tâm thuộc $T$ mà phủ $T$. Ký hiệu $P(T, d, \varepsilon)$ chỉ số xếp: số lớn nhất các điểm của $T$ có khoảng cách đôi một ít nhất là $\varepsilon$. Với một tập $T$ trong $\mathbb{R}^n$, $w(T) = \mathbb{E}\sup_{t \in T}\langle g, t\rangle$ là độ rộng Gauss của nó. Ký hiệu $\gamma_2(T, d)$ có chỉ số dưới không liên quan gì đến độ đo $\gamma^n$.

Các chữ $C$ và $c$ chỉ các hằng số tuyệt đối, $C$ lớn và $c$ nhỏ. Chúng có thể thay đổi từ dòng này sang dòng khác, và chúng không bao giờ phụ thuộc vào số chiều, vào phân phối của các biến hay vào tập $T$. Nếu một hằng số phụ thuộc vào một điều gì đó, văn bản nói rõ điều đó. Một tham chiếu như “P3, Mục 7.5” chỉ đến một mục của P3.

Cận trên đúng trên một tập $T$ không đếm được cần được xử lý cẩn thận, vì nó không nhất thiết là một biến ngẫu nhiên. Trong cuốn sách này, đó là cận trên đúng trên một tập con đếm được trù mật, hoặc trên một lớp con đếm được có cùng cận trên đúng. Trường hợp thứ ba là một quá trình khả li, và khi đó việc chọn tập con trù mật không có ảnh hưởng gì. Các Mục 8.1, 9.1 và 10.2 giải thích quy tắc này.

## Năm phần

Phần I, các Chương 1 và 2, nói về các biến riêng lẻ và các vectơ. Chương 1 đo đuôi của một biến bằng một chuẩn, và chứng minh bất đẳng thức Bernstein cho tổng. Chương 2 cho thấy rằng một vectơ ngẫu nhiên trong số chiều cao có độ dài gần như cố định, và rằng hai vectơ như vậy gần như trực giao.

Phần II, các Chương 3 đến 5, nói về các hàm của nhiều biến. Chương 3 chứng minh rằng một hàm Lipschitz trên mặt cầu hoặc trong không gian Gauss gần như hằng số. Chương 4 chứng minh bất đẳng thức Talagrand cho các không gian tích, ở đó tính lồi giúp ích. Chương 5 đưa ra một phương pháp thứ hai, với entropy thay cho phương sai, và phương pháp này tìm được hằng số tốt nhất trong không gian Gauss.

Phần III, các Chương 6 và 7, nói về các ma trận ngẫu nhiên. Chương 6 thay mặt cầu bằng một lưới hữu hạn các điểm. Chương 7 xử lý một tổng các ma trận ngẫu nhiên như một tổng các số ngẫu nhiên, nhờ định lý Lieb.

Phần IV, các Chương 8 đến 10, nói về các cận trên đúng. Chương 8 so sánh các quá trình Gauss với nhau. Chương 9 đếm các tập con mà một lớp các tập có thể cắt ra từ một mẫu. Chương 10 xấp xỉ mỗi điểm bằng một chuỗi các điểm trong các lưới ngày càng mịn, và chứng minh bất đẳng thức Dudley.

Phần V, các Chương 11 và 12, có các ứng dụng và cột mốc. Chương 11 ước lượng các ma trận hiệp phương sai và khôi phục các vectơ thưa. Chương 12 cải thiện các chuỗi xấp xỉ của Chương 10, và theo Talagrand chứng minh rằng không phương pháp nào có thể làm tốt hơn quá một nhân tử hằng số.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn. Mỗi lộ trình chứa mọi mục mà các mục của nó dùng, và chương trình của @fig:p8-chapter-graph kiểm tra điều này cho từng mục.

- Cột mốc: các Mục 1.1 đến 1.4 và 1.8, 3.1 đến 3.3, 6.2, 8.1 đến 8.4 và 8.7. Sau đó hãy đọc các Mục 10.1 đến 10.3 và 10.8, và 12.1 đến 12.5.
- Lộ trình tới C12 Toán học của học máy: Chương 1, và các Mục 2.1 đến 2.4, 3.1 đến 3.4, 5.1 đến 5.6 và 6.1 đến 6.3. Sau đó hãy đọc Mục 8.1, Chương 9 và các Mục 10.1 đến 10.7.
- Lộ trình tới P9 Ma trận ngẫu nhiên: các Chương 1 đến 3, các Mục 5.1 đến 5.6, các Chương 6 và 7, và các Mục 8.1 đến 8.6.
- Lộ trình tới P15 Thống kê nhiều chiều: các Chương 1 đến 3, các Mục 5.1 đến 5.6, các Chương 6 đến 8, và Chương 11.
- Lộ trình tới C26 Đại số tuyến tính số ngẫu nhiên: các Chương 1 và 2, các Mục 3.1 đến 3.7, và các Chương 6 và 7.
- Lộ trình tới N46 và G42 về các vật thể lồi: các Chương 1 đến 3, các Mục 5.1 đến 5.6 và 6.1 đến 6.4, và Chương 8. Sau đó hãy đọc các Mục 10.1 đến 10.4, 10.8 và 12.1 đến 12.7.
- Một khóa học một học kỳ: các Chương 1 đến 3, và các Mục 5.1 đến 5.6, 6.1 đến 6.4 và 7.1 đến 7.6. Sau đó hãy đọc các Mục 8.1 đến 8.4, 9.1 đến 9.5 và 10.1 đến 10.4. Chương 12 có thể dùng làm một đề tài.
