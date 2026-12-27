---
title: Cách dùng cuốn sách này
source: content/D4-probabilistic-method/00-front/01-d4-how-to-use.md
source_hash: "a6230e99"
translator: agent
reviewed_by: ""
---

Bạn có thể tổ chức một giải đấu trong đó với hai đấu thủ bất kỳ luôn có một đấu thủ thứ ba thắng cả hai người không? Sáu đấu thủ là quá ít, và một máy tính tìm ra điều này bằng cách kiểm tra cả 32 768 giải đấu trên 6 đấu thủ. Bảy đấu thủ là đủ: cho đấu thủ $i$ thắng các đấu thủ $i + 1$, $i + 2$ và $i + 4$ theo modulo 7. Schütte đặt cùng câu hỏi với $k$ đấu thủ thay cho hai, và Erdős trả lời nó mà không dựng một giải đấu nào. Hãy quyết định mỗi trận bằng một đồng xu cân đối. Một tập $k$ đấu thủ cho trước không có người thắng chung với xác suất $(1 - 2^{-k})^{n-k}$. Nếu $\binom{n}{k}$ nhân với số này nhỏ hơn 1, thì có một giải đấu trên $n$ đấu thủ có tính chất đó. Với $k = 2$, lập luận cần 21 đấu thủ chứ không phải 7, nhưng nó đúng với mọi $k$. Cuốn sách này biến những lập luận như vậy thành một phương pháp. @fig:d4-chapter-graph cho thấy mười hai chương của cuốn sách và cách chúng phụ thuộc vào nhau.

::: figure fig:d4-chapter-graph {fig=d4-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này trong bốn phần, với tên ngắn. Các ô của mỗi phần có cùng một màu. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Một chương cũng dùng mọi chương mà từ đó có một đường đi theo các mũi tên tới nó. Mũi tên nét đứt nói rằng Chương 12 chỉ dùng Mục 8.1 và 8.2 của Chương 8. Mục 12.6 và 12.7 chỉ dùng Chương 1.
:::

## Vì sao nên đọc

Để chỉ ra rằng tồn tại một đối tượng có một tính chất nào đó, hãy chọn một đối tượng ngẫu nhiên và chứng minh rằng nó có tính chất đó với xác suất dương. Đó là phương pháp xác suất. Thường thì đây là cách duy nhất đã biết để chứng minh rằng đối tượng tồn tại. Erdős dùng nó năm 1947 để chỉ ra rằng số Ramsey $R(k, k)$ tăng theo hàm mũ, và từ đó đến nay chưa có cách dựng tường minh nào đạt tới cận của ông. Phương pháp này cũng cho các câu trả lời chính xác về các đối tượng ngẫu nhiên. Lấy một đồ thị ngẫu nhiên trên $n$ đỉnh, trong đó mỗi cặp đỉnh là một cạnh với xác suất $p = (\ln n + c)/n$. Khi $n$ tăng, xác suất để đồ thị liên thông dần tới $e^{-e^{-c}}$. Số này bằng 0.993 với $c = 5$ và nhỏ hơn $10^{-60}$ với $c = -5$. Nhiều lập luận ngẫu nhiên cũng là thuật toán, và một số trong đó trở thành thuật toán tất định. Cuốn sách kết thúc bằng định lý của Park và Pham (2022), định lý đã chứng minh giả thuyết của Kahn và Kalai. Với mọi tính chất tăng, ngưỡng cao hơn ngưỡng kỳ vọng nhiều nhất một thừa số lôgarit, trong đó ngưỡng kỳ vọng là cận dưới mà mômen bậc nhất cho.

Học xong cuốn sách, bạn có thể:

- chứng minh một đối tượng tồn tại bằng cách tính một trung bình, và cải thiện cận bằng cách xóa các phần xấu của một đối tượng ngẫu nhiên;
- chặn xác suất để một số đếm bằng không bằng mômen bậc hai của nó, và tìm ngưỡng của một đồ thị con nhỏ trong $G(n, p)$;
- dùng bổ đề địa phương Lovász cho các biến cố hiếm có ít phụ thuộc, và tìm đối tượng bằng thuật toán của Moser và Tardos;
- nhúng một đồ thị hai phía thưa vào một đồ thị dày bằng chọn ngẫu nhiên phụ thuộc;
- chứng minh một hàm của nhiều lựa chọn độc lập là tập trung, bằng martingale hoặc bằng bất đẳng thức Talagrand;
- chứng minh các biến cố tăng tương quan dương, và chặn xác suất để không biến cố nào của một họ xảy ra bằng bất đẳng thức Janson;
- tính số clique và sắc số của $G(n, 1/2)$ tới bậc nhất;
- tô màu một họ tập hợp với độ lệch thấp, và biến một cách dựng ngẫu nhiên thành một thuật toán tất định;
- đọc chứng minh đầy đủ của định lý Park và Pham, và dùng nó để tìm các ngưỡng sai khác không quá một thừa số lôgarit.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ ba đại học đã học xong D3 Lý thuyết đồ thị và P3 Lý thuyết xác suất. Sách cũng dành cho người lớn tự học. Bạn có thể học cùng bạn bè hoặc một lớp, cùng chạy các chương trình và so sánh kết quả. D7 Tổ hợp cực trị, D9 Hàm Boole, D14 Độ phức tạp tính toán và D15 Thuật toán ngẫu nhiên bắt đầu từ cuốn sách này.

Từ D1, bạn cần Chương 14 và 15. Các chương này cho định lý Ramsey và cận dưới của Erdős cho $R(k, k)$, không gian xác suất hữu hạn, tính tuyến tính của kỳ vọng, và các cận Markov và Chebyshev cho không gian hữu hạn. D1, Mục 15.7 đã đi những bước đầu tiên của phương pháp xác suất: nguyên lý mômen bậc nhất, một lát cắt chứa một nửa số cạnh, và một đồ thị không có clique lớn và không có tập độc lập lớn. Chương 1 của cuốn sách này bắt đầu ở chỗ mục đó dừng lại. Ký hiệu tiệm cận lấy từ D1, Chương 16.

Từ D3, bạn cần Chương 5, 7, 8 và 9: tô màu, tô màu theo danh sách, các định lý của Turán, của Caro và Wei, và của Kővári, Sós và Turán, và giải đấu cùng các vua và dãy điểm của chúng. D3, Mục 5.4 đã chứng minh định lý Erdős về đồ thị có chu vi vòng lớn và sắc số lớn bằng một đồ thị ngẫu nhiên. Chương 2 của cuốn sách này lấy lại chứng minh đó dưới dạng phương pháp xóa. Nếu bạn đã theo lộ trình cực trị của D3, qua D3, Mục 1.7 và Chương 5, 8 và 10, thì cuốn sách này là bước tiếp theo của nó.

Từ P1, bạn cần cận hợp, các bất đẳng thức Markov, Chebyshev, Jensen và Cauchy-Schwarz, và giới hạn Poisson của phân phối nhị thức. Bạn cũng cần các cận Chernoff và Hoeffding của P1, Mục 10.3, và phép ghép cặp của P1, Chương 12. Từ P3, bạn cần tính độc lập từng đôi và các bổ đề Borel-Cantelli của P3, Chương 3, và các cận cho biến cố hiếm của P3, Chương 8. Bạn cũng cần các martingale của P3, Chương 10, với bất đẳng thức Azuma-Hoeffding của P3, Mục 10.8. Mục đó cũng đã chứng minh rằng sắc số của một đồ thị ngẫu nhiên luôn gần trung bình của nó, và Chương 7 của cuốn sách này bắt đầu từ đó.

D11 Tổ hợp Olympic đã đếm bằng hai cách trong Chương 6 của nó, và Chương 1 của cuốn sách này tiếp tục các phép đếm đó bằng một lựa chọn ngẫu nhiên. Bạn không cần D11 để đọc cuốn sách này. Chương 10 dùng các trị riêng của A1 cho cận dưới của nó. Bao đóng các kiến thức cần có của cuốn sách này còn gồm A1, F1, F3, G1, N1 đến N3, N6 và các cuốn sách phổ thông. Hãy làm bài kiểm tra @sec:d4-are-you-ready trước. Bài này mất khoảng 45 phút. Mỗi đáp án nêu tên mục của D1, D3, P1 hoặc P3 dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một câu hỏi mở đầu về một đối tượng hữu hạn nhỏ, chẳng hạn một giải đấu trên 7 đấu thủ hoặc một họ 7 tập hợp cỡ 3. Chương trình Go của chương trả lời chính xác trường hợp nhỏ. Rồi lập luận ngẫu nhiên trả lời trường hợp lớn, và phần văn bản so sánh hai câu trả lời.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn sách trước mà chương dùng đến.
4. Các mục. Mỗi mục đưa ra các định nghĩa, các định lý với chứng minh đầy đủ, và các ví dụ. Một chứng minh dài bắt đầu bằng kế hoạch của nó trong các bước đánh số, và chứng minh đi theo kế hoạch đó.
5. Chương trình. Mỗi chương có một gói viết bằng ngôn ngữ Go, trong thư mục `examples/D4` của mã nguồn cuốn sách, cùng các phép thử kiểm tra nó. Mỗi chương cũng có mười hình, mỗi hình do một chương trình vẽ.
6. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
7. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
8. Một bản tóm tắt.
9. Mười tám bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, một số lấy từ các bài báo kinh điển. Một bài tập yêu cầu bạn tính toán bằng chương trình của chương, và một bài yêu cầu bạn viết một chứng minh trong Lean. Mỗi bài tập có lời giải hoặc gợi ý.

Một vài định lý được phát biểu không chứng minh, vì chứng minh của chúng cần nhiều hơn những gì cuốn sách này chứa được. Trong số đó có hằng số 6 của Spencer ở Chương 10, giới hạn $2\sqrt{n}$ của dãy con tăng dài nhất ở Chương 7, và bất đẳng thức van den Berg-Kesten ở Chương 8. Văn bản đánh dấu từng định lý như vậy, nói nơi tìm chứng minh của nó, và kiểm tra nó trên các ví dụ.

Sau nhiều phát biểu của cuốn sách này có một khung mang tên “Trong Lean”. Khung này cho biết tên của phát biểu trong Lean và phát biểu đó theo cách Lean đọc, và bạn có thể bỏ qua nó. Lean là một chương trình máy tính kiểm tra từng bước của một chứng minh, và F1 dạy cách đọc nó, bắt đầu từ Mục 1.6. Thư viện của bộ sách có một môđun cho mỗi chương của cuốn sách này. Thư viện Lean Mathlib định nghĩa đồ thị ngẫu nhiên $G(V, p)$. Nó có các bất đẳng thức Harris và Kleitman, định lý bốn hàm, các bất đẳng thức FKG và Holley, và các bất đẳng thức Hoeffding và Azuma. Nó không có giải đấu, tính chất B, bổ đề địa phương, bất đẳng thức Janson hay Talagrand, ngưỡng hay độ lệch, nên các định nghĩa cho những chủ đề này nằm trong thư viện của bộ sách.

## Cách đọc

Chứng minh là nội dung chính của cuốn sách này. Hãy đọc mỗi chứng minh với một cây bút chì. Trước khi đọc một chứng minh, hãy thử tự tìm đối tượng ngẫu nhiên trong vài phút. Rồi hỏi cận nào quyết định câu hỏi: một trung bình, một phương sai, bổ đề địa phương, một martingale hay một bất đẳng thức tương quan. Sau khi đọc một chứng minh, hãy gấp sách lại và viết lại chứng minh bằng lời của chính bạn.

Cuốn sách giữ ba quy tắc.

- Mỗi chương mở đầu bằng một câu hỏi về một đối tượng hữu hạn nhỏ, và một chương trình trả lời chính xác trường hợp nhỏ.
- Mỗi cận được một chương trình kiểm tra. Chương trình in ra cận và đại lượng mà nó chặn. Một ví dụ là xác suất để $G(n, p)$ không có tam giác, so với các cận Harris và Janson. Một chương trình lấy mẫu thì cố định hạt giống của nó, và văn bản cho biết hạt giống và số mẫu.
- Mỗi chương có mười hình, mỗi hình do một chương trình vẽ, và một gói Go trong `examples/D4` mà bạn có thể tính lại các số của nó.

Bạn có thể kiểm tra một số con số của cuốn sách ngay bây giờ. Không có giải đấu nào trên 6 đấu thủ có tính chất rằng với 2 đấu thủ bất kỳ có một đấu thủ thứ ba thắng cả hai, còn giải đấu trên 7 đấu thủ ở trên có tính chất đó. Các giá trị nhỏ nhất có thể của phần tử lớn nhất trong một tập $k$ số nguyên dương có các tổng tập con đôi một khác nhau là 1, 2, 4, 7, 13 và 24, với $k = 1$ đến 6. Thành phần khổng lồ của $G(n, 2/n)$ chứa một tỉ lệ $\beta$ các đỉnh, trong đó $1 - \beta = e^{-2\beta}$, nên $\beta = 0.7968$ tới bốn chữ số thập phân.

Hãy chạy chương trình của một chương sau khi bạn đã làm một trường hợp nhỏ bằng tay. Rồi so sánh cận của định lý với câu trả lời chính xác của chương trình. Khoảng cách giữa chúng thường cho thấy một chứng minh tốt hơn có thể bắt đầu từ đâu.

## Ký hiệu

Cuốn sách dùng ký hiệu của D1 cho đồ thị và của P1 và P3 cho xác suất. $\mathbb{P}$ là một xác suất và $\mathbb{E}$ là một kỳ vọng. $\ln$ là lôgarit tự nhiên và $\log_2$ là lôgarit cơ số 2. Bên trong $O$ thì cơ số không quan trọng, và cuốn sách viết $\log$. Các ký hiệu tiệm cận $O$, $o$, $\Theta$ và $\sim$ là các ký hiệu của D1, Chương 16.

$G(n, p)$ là đồ thị ngẫu nhiên trên các đỉnh $1, \dots, n$ trong đó mỗi cặp đỉnh là một cạnh với xác suất $p$, độc lập với các cặp khác. $G(n, m)$ là một đồ thị được chọn đều từ các đồ thị trên các đỉnh này có $m$ cạnh. Một biến cố xảy ra với xác suất cao, viết tắt là whp, khi xác suất của nó dần tới 1 khi $n$ dần tới vô cùng. Với một tập hữu hạn $X$, $2^X$ là họ các tập con của nó, và $\mu_p$ là độ đo tích trên $2^X$. Dưới $\mu_p$, một tập con ngẫu nhiên chứa mỗi phần tử với xác suất $p$, độc lập với các phần tử khác.

$\omega(G)$, $\alpha(G)$ và $\chi(G)$ là số clique, số độc lập và sắc số của một đồ thị $G$, và $\operatorname{ch}(G)$ là số chọn của nó. $\Delta(G)$ là bậc lớn nhất. Ở Chương 3 và 9, các biến cố $A_i$ đến từ một tập con ngẫu nhiên, và $\mu$ là tổng các xác suất của chúng. Ở đó $\Delta$ là tổng của $\mathbb{P}(A_i \cap A_j)$ trên các cặp có thứ tự $i \ne j$ gồm các biến cố phụ thuộc. Ngữ cảnh luôn cho biết đó là $\Delta$ nào. $\operatorname{disc}$ và $\operatorname{herdisc}$ là độ lệch và độ lệch di truyền của một họ tập hợp. Với một họ tăng $\mathcal{F}$, $p_c(\mathcal{F})$ là xác suất tới hạn của nó và $q(\mathcal{F})$ là ngưỡng kỳ vọng của nó. $\ell(\mathcal{F})$ là cỡ của một phần tử tối tiểu lớn nhất của $\mathcal{F}$.

Một tham chiếu như “P3, Mệnh đề 10.21” chỉ đến một kết quả của P3. Ở đây đó là bất đẳng thức Azuma-Hoeffding.

## Bốn phần

Phần I, Chương 1 đến 3, là phương pháp kỳ vọng. Chương 1 chứng minh một đối tượng tồn tại từ một trung bình: giải đấu, tính chất B của siêu đồ thị, tô màu theo danh sách và tập không chứa tổng. Chương 2 xóa các phần xấu của một đối tượng ngẫu nhiên, cho số Ramsey, tập độc lập, tập thống trị, bổ đề giao cắt và mã. Chương 3 dùng phương sai để chỉ ra rằng một số đếm là dương, với ngưỡng của $K_4$ và hai giá trị của số clique của $G(n, 1/2)$. Phần II, Chương 4 đến 6, nói về đồ thị ngẫu nhiên và các phụ thuộc hiếm. Chương 4 dựng $G(n, p)$ và chứng minh các ngưỡng đầu tiên của nó: đồ thị con nhỏ, tính liên thông và thành phần khổng lồ. Chương 5 chứng minh bổ đề địa phương Lovász và thuật toán của Moser và Tardos. Chương 6 dùng chọn ngẫu nhiên phụ thuộc cho số Turán và số Ramsey của đồ thị hai phía.

Phần III, Chương 7 đến 9, bàn về sự tập trung và tương quan. Chương 7 dùng martingale phơi bày và bất đẳng thức Talagrand để chỉ ra rằng một hàm của nhiều lựa chọn độc lập gần trung bình của nó. Chương 8 chứng minh các bất đẳng thức Harris và FKG và định lý bốn hàm. Chương 9 chứng minh bất đẳng thức Janson và tìm sắc số của $G(n, 1/2)$. Phần IV, Chương 10 đến 12, trình bày độ lệch, thuật toán và ngưỡng. Chương 10 chứng minh định lý Spencer rằng $n$ tập trên $n$ điểm có độ lệch $O(\sqrt{n})$. Chương 11 loại bỏ các bit ngẫu nhiên khỏi chứng minh bằng kỳ vọng có điều kiện và không gian mẫu nhỏ. Chương 12 chứng minh định lý Park và Pham, cùng các ứng dụng của nó cho chu trình Hamilton, cặp ghép hoàn hảo của siêu đồ thị và cây khung có bậc bị chặn, và kết thúc bằng hoa hướng dương.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn, và mỗi lộ trình dẫn tới một nhóm các cuốn sách sau. Chương trình của @fig:d4-chapter-graph kiểm tra rằng mỗi lộ trình chứa mọi chương mà các chương của nó dùng đến.

- Phần lõi, cho mọi bạn đọc: Chương 1 đến 4.
- Lộ trình tới cột mốc: Chương 1, 3 và 4, Mục 8.1 và 8.2, và Chương 12.
- Lộ trình tới đồ thị ngẫu nhiên (D18): Chương 1 đến 4, 7, 8 và 9.
- Lộ trình tới tổ hợp cực trị (D7): Chương 1, 2, 3, 4, 6, 7 và 12, và Mục 8.1 và 8.2.
- Lộ trình tới thuật toán (D14 và D15): Chương 1, 5, 10 và 11.
- Một khóa học một học kỳ: Chương 1 đến 5, 7, 8 và 9.
