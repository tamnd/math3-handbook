---
title: Cách dùng cuốn sách này
source: content/N6-measure/00-front/01-n6-how-to-use.md
source_hash: "3ba07e35"
translator: agent
reviewed_by: ""
---

Cho $f_n$ là hàm trên $[0, 1]$ bằng 1 tại $n$ số hữu tỉ đầu tiên của một danh sách liệt kê mọi số hữu tỉ, và bằng 0 tại mọi điểm khác. Mỗi $f_n$ có tích phân Riemann bằng 0. Các hàm này tăng dần, và giới hạn của chúng là hàm bằng 1 tại mọi số hữu tỉ và bằng 0 tại mọi số vô tỉ. Giới hạn đó hoàn toàn không có tích phân Riemann. Như vậy một giới hạn của các hàm khả tích, mỗi hàm có tích phân bằng 0, đã đánh mất tích phân của nó. Giải tích lấy giới hạn liên tục, và một tích phân hỏng khi qua giới hạn là một công cụ kém. Cuốn sách này xây dựng tích phân Lebesgue, một tích phân không hỏng như thế. Trước hết nó cho biết một tập lớn đến mức nào: nó xây dựng một độ đo. Sau đó nó lấy tích phân theo độ đo đó. @fig:n6-chapter-graph cho thấy năm phần của cuốn sách, các chương trong mỗi phần, và cách các phần phụ thuộc vào nhau.

::: figure fig:n6-chapter-graph {fig=n6-front-chapter-graph width=0.95}
Năm phần của cuốn sách này và các chương trong mỗi phần. Một mũi tên từ một phần đến một phần khác nói rằng phần thứ hai dùng phần thứ nhất. Một mũi tên suy ra được từ một chuỗi các mũi tên khác thì không được vẽ. Phần I và II, được tô đậm, là phần lõi. Phần IV và V cùng dùng Phần III, và chúng không dùng lẫn nhau.
:::

## Vì sao nên đọc

Lý thuyết độ đo là ngôn ngữ của phần lớn giải tích hiện đại. Xác suất là lý thuyết độ đo với tổng khối lượng bằng 1: một biến cố là một tập đo được, một biến ngẫu nhiên là một hàm đo được, và một kỳ vọng là một tích phân. Giải tích Fourier làm việc trong các không gian $L^1$ và $L^2$ mà cuốn sách này xây dựng. Phương trình đạo hàm riêng, lý thuyết ergodic và lý thuyết độ đo hình học đều bắt đầu từ các định lý giới hạn của Chương 6 và từ đạo hàm của độ đo trong Chương 9 và 10.

Cuốn sách đặt ra ba câu hỏi. Những tập nào có thể có một kích thước, và kích thước đó được xây dựng thế nào? Ta lấy tích phân theo một kích thước thế nào để giới hạn và tích phân giao hoán với nhau? Ta lấy đạo hàm của một kích thước theo một kích thước khác thế nào? Các câu trả lời là cách xây dựng độ đo Lebesgue của Carathéodory, các định lý hội tụ đơn điệu và hội tụ bị trội, và định lý Radon-Nikodym. Cột mốc của cuốn sách nối chúng lại với nhau. Định lý vi phân Lebesgue nói rằng trung bình của một hàm khả tích trên các hình cầu nhỏ quanh một điểm tiến tới giá trị của hàm tại hầu khắp mọi điểm.

Khi học xong cuốn sách, bạn có thể:

- giải thích vì sao tích phân Riemann hỏng khi qua giới hạn, và vì sao không thể định nghĩa độ dài trên mọi tập con của đường thẳng;
- làm việc với σ-đại số, họ sinh và tập Borel, và chứng minh hai độ đo bằng nhau nhờ định lý π-λ;
- xây dựng độ đo Lebesgue trên $\mathbb{R}$ và $\mathbb{R}^n$, và độ đo của một hàm tăng, từ một độ đo ngoài;
- lấy tích phân của một hàm đo được theo một độ đo bất kỳ, và dùng các định lý hội tụ đơn điệu và hội tụ bị trội cùng bổ đề Fatou;
- tính tích phân kép bằng các định lý Fubini và Tonelli, và biết khi nào thứ tự lấy tích phân là quan trọng;
- làm việc trong các không gian $L^p$ với các bất đẳng thức Hölder và Minkowski, tích chập và các kiểu hội tụ;
- tách một độ đo có dấu thành phần dương và phần âm, và tìm đạo hàm của một độ đo theo một độ đo khác;
- chứng minh định lý vi phân Lebesgue bằng hàm cực đại Hardy-Littlewood;
- đổi biến trong một tích phân trên $\mathbb{R}^n$ cho mọi hàm khả tích;
- xây dựng một độ đo từ một phiếm hàm tuyến tính dương nhờ định lý biểu diễn Riesz;
- tính số chiều Hausdorff của một tập tự đồng dạng như tập Cantor.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ ba đại học đã học xong N2 Giải tích nhiều biến và G1 Tôpô. Nó cũng dành cho những người lớn tự học và muốn có lý thuyết độ đo với chứng minh đầy đủ và nhiều hình vẽ. Lý thuyết độ đo vốn nổi tiếng là khô khan, và cuốn sách này cố gắng để nó không như vậy: mỗi ý tưởng mới trước hết được minh họa trên một hình vẽ hoặc một ví dụ nhỏ. P3 Lý thuyết xác suất và N7 Giải tích hàm bắt đầu từ cuốn sách này. N8 Giải tích Fourier, N16 Lý thuyết ergodic và N20 Lý thuyết độ đo hình học dùng đến nó.

Bạn cần tích phân Riemann, tích phân suy rộng và hội tụ đều của N1, cùng tích phân trên một hộp, định lý Fubini trên một hộp và định lý đổi biến của N2. Từ N3 bạn cần không gian mêtric, tập compact và tập Cantor, không gian định chuẩn và không gian Banach, hàm có biến phân bị chặn, cùng các tập có độ đo không và tiêu chuẩn Lebesgue của N3, Chương 13. Từ G1 bạn cần không gian compact và compact địa phương và bổ đề Urysohn, và từ F1 bạn cần tập đếm được và tập không đếm được. Từ A1 bạn cần định thức và ma trận sơ cấp, mà Chương 11 dùng đến. Hãy làm bài kiểm tra @sec:n6-are-you-ready trước. Bài này mất khoảng 45 phút. Mỗi đáp án nêu tên mục của F1, N1, N2, N3 hoặc G1 dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một bài toán mà chương giải quyết.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn trước mà chương dùng đến.
4. Các mục. Mỗi mục mở đầu bằng một hình vẽ hoặc một ví dụ giải sẵn trên một trường hợp nhỏ, như một tập hữu hạn, một khoảng hay một hàm bậc thang. Sau đó nó đưa ra định nghĩa, định lý với chứng minh đầy đủ, và thêm ví dụ. Một chứng minh dài hơn nửa trang bắt đầu bằng kế hoạch của nó trong vài bước được đánh số. Một định lý mà cuốn sách phát biểu không kèm chứng minh thì nói rõ điều đó, và nêu tên một nguồn. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Thuật toán. Mỗi chương đưa ra các thuật toán cùng chương trình viết bằng ngôn ngữ Go. Chẳng hạn σ-đại số sinh bởi một họ các tập con của một tập hữu hạn và diện tích của một tập phẳng bị kẹp giữa các hình vuông nhị phân. Các ví dụ khác là hàm cực đại của một dãy và số chiều của một tập tự đồng dạng. Các chương trình nằm trong thư mục `examples/N6` của mã nguồn cuốn sách, cùng các phép thử kiểm tra các số của chúng với các giá trị chính xác. Phần lớn các hình của cuốn sách được vẽ từ kết quả của những chương trình như vậy.
6. Các khung có tên “Trong Lean”. Một số định lý của cuốn sách cũng được chứng minh trong Lean, một chương trình máy tính kiểm tra từng bước của một chứng minh. Thư viện của Lean có một phần lớn của lý thuyết độ đo, nên các khung này khá nhiều. Khung này cho biết tên của định lý trong Lean và phát biểu của nó theo cách Lean đọc. Bạn có thể bỏ qua các khung này. F1, Chương 12 dạy cách đọc chúng.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
9. Một bản tóm tắt.
10. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, một số lấy từ các bài báo nghiên cứu và các cuốn sách kinh điển. Mỗi bài tập có lời giải hoặc gợi ý ở cuối chương của nó.

## Cách đọc

Hãy vẽ hình trước. Trước khi đọc một định nghĩa về σ-đại số, hãy lấy một tập bốn điểm và viết họ tập ra. Trước khi đọc một chứng minh về một dãy hàm, hãy vẽ ba hàm của dãy. Phần lớn các phản ví dụ trong cuốn sách này là một cái bướu di chuyển, một cái gai lớn dần hoặc một cao nguyên trải rộng, và một hình vẽ của chúng cho thấy ngay điều mà một định lý loại trừ.

Hãy hỏi điều gì hỏng khi thiếu mỗi giả thiết. Các định lý của lý thuyết độ đo có phát biểu ngắn với các điều kiện cẩn thận: độ đo là σ-hữu hạn, các hàm là không âm, dãy bị chặn bởi một hàm khả tích. Với mỗi điều kiện, cuốn sách đưa ra một ví dụ mà định lý hỏng khi thiếu điều kiện đó. Hãy tìm ví dụ trước khi đọc nó.

Hãy luôn nghĩ đến đường thẳng. Phần lớn các định lý đúng cho mọi độ đo trên mọi tập, nhưng hầu hết chúng được tìm ra trước tiên cho độ dài trên đường thẳng. Khi một phát biểu có vẻ trừu tượng, hãy đọc nó trước cho độ đo Lebesgue trên $[0, 1]$, rồi cho độ đo đếm trên các số nguyên dương, nơi một tích phân là tổng của một chuỗi.

## Ký hiệu

Một không gian độ đo là $(X, \mathcal{A}, \mu)$: một tập $X$, một σ-đại số $\mathcal{A}$ các tập con của $X$, và một độ đo $\mu$ trên $\mathcal{A}$. Các chữ $\mu$ và $\nu$ chỉ các độ đo; trong các cuốn thống kê $\mu$ là một giá trị trung bình, còn trong cuốn sách này thì không bao giờ. σ-đại số sinh bởi một họ $\mathcal{C}$ là $\sigma(\mathcal{C})$, và các tập Borel của một không gian $X$ là $\mathcal{B}(X)$. Độ đo Lebesgue trên $\mathbb{R}^n$ là $m$, hoặc $m_n$ khi số chiều là quan trọng, và $m^*$ là độ đo ngoài Lebesgue. Tích phân của $f$ theo $\mu$ là $\int f \, d\mu$, và theo độ đo Lebesgue nó cũng được viết là $\int f(x) \, dx$. Phần dương và phần âm của $f$ là $f^+$ và $f^-$. Chuẩn của $L^p(\mu)$ là $\|f\|_p$, và số mũ liên hợp của $p$ là $p'$, với $1/p + 1/p' = 1$. Với các độ đo, $\nu \ll \mu$ nói rằng $\nu$ liên tục tuyệt đối theo $\mu$, $\mu \perp \nu$ nói rằng chúng kỳ dị lẫn nhau, và $d\nu/d\mu$ là đạo hàm Radon-Nikodym. Tích của hai độ đo là $\mu \times \nu$, và tích chập của hai hàm là $f * g$. Hàm cực đại của $f$ là $Mf$. Độ đo Hausdorff $s$ chiều là $\mathcal{H}^s$ và số chiều Hausdorff của một tập $E$ là $\dim_H E$. Cụm từ “hầu khắp nơi”, viết tắt là h.k.n., nghĩa là “trừ trên một tập có độ đo không”. Một tham chiếu như “N3, Định lý 13.4” chỉ đến một phát biểu được đánh số trong N3.

## Năm phần

Phần I, Chương 1 đến 3, xây dựng các độ đo. Chương 1 chỉ ra chỗ tích phân Riemann hỏng và vì sao không có độ dài nào áp dụng được cho mọi tập con của đường thẳng: tập Vitali. Chương 2 thiết lập σ-đại số, độ đo và định lý π-λ, định lý chứng minh hai độ đo bằng nhau. Chương 3 xây dựng độ đo Lebesgue từ các phủ bằng khoảng và tiêu chuẩn Carathéodory, và theo cùng cách đó xây dựng độ đo của các hàm tăng. Phần II, Chương 4 đến 6, xây dựng tích phân: hàm đo được, tích phân Lebesgue theo một độ đo bất kỳ, và các định lý giới hạn của Beppo Levi, Fatou và Lebesgue. Phần III, Chương 7 đến 9, đưa ra ba cách tạo các đối tượng mới từ độ đo. Đó là tích của các độ đo cùng các định lý Fubini và Tonelli, các không gian $L^p$, và đạo hàm của một độ đo theo một độ đo khác. Phần IV, Chương 10 và 11, nói về độ đo trong $\mathbb{R}^n$. Chương 10 chứng minh định lý vi phân Lebesgue, cột mốc của cuốn sách, và Chương 11 chứng minh công thức đổi biến cho mọi hàm khả tích. Phần V, Chương 12 và 13, đặt độ đo lên các không gian khác: độ đo Radon trên một không gian compact địa phương, được xây dựng từ các phiếm hàm tuyến tính, và độ đo Hausdorff trên một không gian mêtric, độ đo này đo được các tập có số chiều bất kỳ.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Chương 1 đến 6 là phần lõi, và mọi lộ trình đều bắt đầu từ chúng. Các lộ trình dưới đây thêm các chương cho cuốn sách mà bạn đọc tiếp theo.

- Tới P3 Lý thuyết xác suất: phần lõi, rồi Chương 7, 8 và 9, cùng các mục Liên kết của chúng.
- Tới N7 Giải tích hàm: phần lõi, rồi Chương 7, 8, 9 và 12.
- Tới giải tích điều hòa và phương trình đạo hàm riêng: phần lõi, rồi Chương 7, 8, 10 và 11.
- Tới lý thuyết độ đo hình học và fractal: phần lõi, rồi Chương 7, 8, 10, 11 và 13.
- Một khóa học một học kỳ: Chương 1 đến 8, bỏ qua Mục 1.6, 3.6, 6.6 và 8.8.

Một số mục ở cuối một chương có chữ “Liên kết” trong tiêu đề. Chúng nối chương với P1 Xác suất, một cuốn sách không phải là kiến thức cần có của cuốn sách này. Ở đó cuốn sách chứng minh các kết quả mà P1 phát biểu và để lại cho cuốn sách này, như sự tồn tại của xác suất đều trên $[0, 1]$ và luật mạnh số lớn. Bạn có thể bỏ qua chúng, và không chương nào về sau cần đến chúng.
