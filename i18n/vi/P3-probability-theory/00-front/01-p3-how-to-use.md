---
title: Cách dùng cuốn sách này
source: content/P3-probability-theory/00-front/01-p3-how-to-use.md
source_hash: "fac7b23e"
translator: agent
reviewed_by: ""
---

Một cái bình chứa một quả bóng đỏ và một quả bóng đen. Rút ngẫu nhiên một quả bóng, bỏ nó lại vào bình, và thêm một quả bóng nữa cùng màu. Làm như vậy nhiều lần. Sau một trăm lần rút, tỉ lệ bóng đỏ trong bình gần như không còn thay đổi: nó đã ổn định. Chạy lại cái bình, và tỉ lệ lại ổn định, nhưng ở một giá trị khác. Tỉ lệ hội tụ trong mỗi lần chạy, và giới hạn của nó là ngẫu nhiên, với phân phối đều trên $[0, 1]$. Cuốn P1 Xác suất có thể phát biểu điều này, nhưng không thể chứng minh nó, vì tỉ lệ bóng đỏ không phải là một tổng các số hạng độc lập, và các luật số lớn của P1 không áp dụng được. Cuốn sách này đưa ra công cụ chứng minh nó: martingale, một quá trình mà giá trị tiếp theo, khi biết quá khứ, có trung bình bằng giá trị hiện tại. Định lý hội tụ martingale của Doob, cột mốc của cuốn sách, nói rằng một quá trình như vậy ổn định khi nó bị chặn theo trung bình. @fig:p3-chapter-graph cho thấy bốn phần của cuốn sách, các chương trong mỗi phần, và các phần phụ thuộc nhau thế nào.

::: figure fig:p3-chapter-graph {fig=p3-front-chapter-graph width=0.95}
Bốn phần của cuốn sách này và các chương trong mỗi phần. Một mũi tên từ một phần đến một phần khác nói rằng phần thứ hai dùng phần thứ nhất. Một mũi tên suy ra được từ một chuỗi các mũi tên khác thì không được vẽ. Các Phần I và III, được tô màu, là phần cốt lõi. Các Phần II và III đều dùng Phần I, và chúng không dùng nhau, nên bạn có thể đọc phần nào trước cũng được.
:::

## Vì sao nên đọc

Cuốn P1 xây dựng xác suất trên một σ-đại số và phát biểu các định lý giới hạn lớn: luật mạnh số lớn, định lý giới hạn trung tâm và sự hội tụ của xích Markov. Nó chứng minh chúng trong các trường hợp riêng, với mômen bậc bốn hoặc với hàm sinh mômen. Cuốn N6 Độ đo xây dựng độ đo và tích phân mà xác suất cần. Cuốn sách này nối hai cuốn đó lại. Nó chứng minh đầy đủ các định lý giới hạn của P1. Nó cũng thêm các ý tưởng làm nền cho phần lớn lý thuyết xác suất hiện đại. Đó là tính độc lập của các σ-đại số và các luật 0-1, sự hội tụ yếu của các phân phối, hàm đặc trưng, độ lệch lớn, kỳ vọng có điều kiện theo một σ-đại số, và martingale.

Cuốn sách đặt ra ba câu hỏi. Khi nào một tổng các biến ngẫu nhiên độc lập ổn định, và nhanh đến mức nào? Khi nào các phân phối hội tụ, và hội tụ về đâu? Ta có thể dự đoán được gì từ thông tin không đầy đủ, và khi nào một dự đoán được cải thiện theo thời gian sẽ hội tụ? Các câu trả lời là định lý ba chuỗi của Kolmogorov và luật mạnh số lớn, định lý liên tục của Lévy và định lý giới hạn trung tâm của Lindeberg và Feller cùng định lý Cramér về các biến cố hiếm, và lý thuyết martingale của Doob. Hai chương cuối là cái nhìn đầu tiên về hai quá trình dùng tất cả những điều này: quá trình Poisson và chuyển động Brown.

Khi đọc xong cuốn sách, bạn có thể:

- dựng một mô hình xác suất trên nền độ đo, tính phân phối của một biến ngẫu nhiên, và dùng định lý π-λ để chứng minh hai phân phối trùng nhau;
- tính kỳ vọng như tích phân, và đổi thứ tự giới hạn và kỳ vọng nhờ các định lý hội tụ đơn điệu, hội tụ bị trội và hội tụ Vitali;
- chứng minh các σ-đại số độc lập qua các phần tử sinh, và dùng các luật 0-1 của Kolmogorov và của Hewitt và Savage cùng các bổ đề của Borel và Cantelli;
- chứng minh luật mạnh số lớn bằng bất đẳng thức cực đại của Kolmogorov và định lý ba chuỗi, và quyết định xem một chuỗi ngẫu nhiên có hội tụ hay không;
- làm việc với sự hội tụ yếu, tính chặt và định lý Prokhorov, và dùng định lý portmanteau, biểu diễn Skorokhod và bổ đề Slutsky;
- tính hàm đặc trưng, tìm ngược phân phối từ nó, và chứng minh sự hội tụ theo phân phối bằng định lý liên tục của Lévy;
- chứng minh định lý giới hạn trung tâm dưới điều kiện Lindeberg và cho các vectơ ngẫu nhiên, và chặn sai số của nó bằng định lý của Berry và Esseen;
- tính hàm tốc độ của định lý Cramér, và dùng phép nghiêng mũ để mô phỏng các biến cố hiếm;
- tính kỳ vọng có điều kiện theo một σ-đại số, và dùng các tính chất của nó và các phân phối có điều kiện chính quy;
- dùng martingale, thời điểm dừng, định lý dừng tùy chọn, các bất đẳng thức của Doob và các định lý hội tụ martingale;
- mô phỏng một quá trình Poisson và một xích Markov thời gian liên tục, và tính toán với các toán tử sinh của chúng;
- dựng chuyển động Brown bằng phương pháp của Lévy, mô phỏng nó, và chứng minh các tính chất đầu tiên của nó.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ ba đại học đã học xong P1 Xác suất và N6 Độ đo. Nó cũng dành cho người lớn muốn học xác suất với chứng minh đầy đủ cùng nhiều mô phỏng và hình vẽ. Các cuốn P4 Quá trình ngẫu nhiên, P7 Thống kê toán học, P8 Xác suất nhiều chiều và N16 Lý thuyết ergodic bắt đầu từ cuốn sách này, và nhiều cuốn sách về sau trong giải tích, thống kê và tính toán cũng vậy.

Bạn cần toàn bộ P1. Đó là không gian xác suất, biến ngẫu nhiên và phân phối của chúng, kỳ vọng và phương sai, các phân phối thông dụng và các hàm sinh. Đó cũng là kỳ vọng có điều kiện theo một biến ngẫu nhiên, luật yếu và luật mạnh số lớn với chứng minh trong các trường hợp riêng, định lý giới hạn trung tâm, và xích Markov trên một tập đếm được. Từ N6, bạn cần σ-đại số và định lý π-λ, độ đo Lebesgue và các độ đo của hàm phân phối, và hàm đo được. Bạn cũng cần tích phân và các định lý giới hạn của nó, độ đo tích với các định lý của Fubini và Tonelli, các không gian $L^p$, và định lý Radon-Nikodym. Từ N1 Giải tích, bạn cần định lý Taylor với phần dư, hàm lồi và công thức Stirling. Từ N3 Giải tích thực, bạn cần không gian mêtric và tập compact, sự hội tụ đều và hàm Weierstrass. Từ A1 Đại số tuyến tính, bạn cần tích trong, phép chiếu trực giao, ma trận đối xứng và ma trận xác định dương, và hàm mũ của một ma trận. Từ D1 Toán rời rạc, bạn cần các chu trình của một hoán vị, các số Stirling loại một và nguyên lý phản xạ cho đường đi trên lưới. Hãy làm bài kiểm tra @sec:p3-are-you-ready trước. Bài mất khoảng 45 phút. Mỗi đáp án ghi tên mục của P1 hoặc N6 dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một bài toán mà chương giải quyết.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn sách trước mà chương dùng đến.
4. Các mục. Mỗi mục mở đầu bằng một mô phỏng hoặc một ví dụ giải sẵn trên một trường hợp nhỏ, chẳng hạn một con xúc xắc, một đồng xu tung vài lần hoặc một bước ngẫu nhiên mười bước. Sau đó mục đưa ra các định nghĩa, các định lý với chứng minh đầy đủ, và thêm ví dụ. Một chứng minh dài hơn nửa trang bắt đầu bằng kế hoạch của nó trong vài bước đánh số. Một định lý mà cuốn sách phát biểu không chứng minh thì nói rõ điều đó, và ghi tên một nguồn. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Thuật toán. Mỗi chương đưa ra các thuật toán với chương trình viết bằng ngôn ngữ Go. Ví dụ là phép lấy mẫu bằng phép biến đổi phân vị, loạt mặt ngửa dài nhất trong một dãy lần tung và phép tìm ngược số của một hàm đặc trưng. Các ví dụ khác là phép biến đổi Legendre của một hàm lồi, thời gian chờ kỳ vọng cho một từ, bình Pólya và cách dựng chuyển động Brown của Lévy. Các chương trình nằm trong thư mục `examples/P3` của mã nguồn cuốn sách. Mỗi chương trình dùng một hạt giống cố định, nên nó in ra cùng các số mỗi lần chạy, và các phép thử của nó so các số đó với giá trị chính xác. Phần lớn các hình của cuốn sách được vẽ từ kết quả của một chương trình như vậy.
6. Lean. Lean là một chương trình máy tính kiểm tra từng bước của một chứng minh. Thư viện Mathlib của nó có một phần lớn lý thuyết xác suất, từ tính độc lập và luật mạnh số lớn đến kỳ vọng có điều kiện và martingale. Sau một số phát biểu của cuốn sách này có một khung mang tên “Trong Lean”. Khung này cho biết tên của phát biểu trong Lean và phát biểu đó theo cách Lean đọc, và bạn có thể bỏ qua nó. Mỗi chương có một bài tập bằng Lean. F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
9. Một bản tóm tắt.
10. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, một số lấy từ các bài báo nghiên cứu và các cuốn sách kinh điển. Mỗi bài tập có lời giải hoặc gợi ý ở cuối chương của nó.

## Cách đọc

Hãy chạy mô phỏng trước. Mỗi ý tưởng của cuốn sách xuất hiện lần đầu trong một mô phỏng. Một biến cố đuôi là một loạt mặt ngửa cứ quay trở lại. Một martingale là vốn của một người chơi trong một trò chơi công bằng. Một độ lệch lớn là một xác suất nằm trên một đường thẳng trong thang lôgarit. Hãy chạy chương trình, hoặc nhìn hình của nó, và đoán định lý trước khi đọc nó.

Hãy làm trường hợp nhỏ bằng tay. Trước khi đọc một định nghĩa về σ-đại số, bộ lọc hay kỳ vọng có điều kiện, hãy lấy một con xúc xắc hoặc ba lần tung một đồng xu và viết mọi thứ ra. Trên một không gian hữu hạn, một σ-đại số là một phân hoạch, và một kỳ vọng có điều kiện là một trung bình trên mỗi ô của phân hoạch. Một martingale là một cây các số trong đó mỗi số là trung bình của các số bên dưới nó.

Hãy hỏi điều gì hỏng khi thiếu từng giả thiết. Các định lý giới hạn của xác suất có phát biểu ngắn với các điều kiện cẩn thận: các biến độc lập, tổng các phương sai hữu hạn, họ khả tích đều, thời điểm dừng bị chặn. Với mỗi điều kiện, cuốn sách đưa ra một ví dụ trong đó định lý sai khi thiếu điều kiện đó. Hãy tìm ví dụ trước khi đọc nó.

## Ký hiệu

Một không gian xác suất là $(\Omega, \mathcal{F}, \mathbb{P})$, và $\mathbb{E}$ là kỳ vọng, như trong P1. σ-đại số sinh bởi một biến ngẫu nhiên $X$ là $\sigma(X)$, và phân phối của $X$ là $\mu_X$, ảnh của $\mathbb{P}$ qua $X$. Sự hội tụ hầu chắc chắn, theo xác suất và theo phân phối được viết $X_n \xrightarrow{\text{h.c.c.}} X$, $X_n \xrightarrow{\mathbb{P}} X$ và $X_n \xrightarrow{d} X$, như trong P1, và sự hội tụ trong $L^p$ được viết $X_n \to X$ trong $L^p$. Sự hội tụ yếu của các độ đo xác suất được viết $\mu_n \Rightarrow \mu$. Hàm đặc trưng của $X$ là $\varphi_X(t) = \mathbb{E}[e^{itX}]$, hàm sinh tích lũy của nó là $\Lambda(\theta) = \log \mathbb{E}[e^{\theta X}]$, và hàm tốc độ của định lý Cramér là $I$. Kỳ vọng có điều kiện của $X$ theo một σ-đại số $\mathcal{G}$ là $\mathbb{E}[X \mid \mathcal{G}]$. Một bộ lọc là $(\mathcal{F}_n)$, một thời điểm dừng là $\tau$, quá trình dừng tại $\tau$ là $X^\tau$, và σ-đại số của quá khứ tại $\tau$ là $\mathcal{F}_\tau$. Ma trận Q của một xích thời gian liên tục là $Q$, quá trình đếm của một quá trình Poisson là $N_t$, và chuyển động Brown là $B_t$. Phân phối chuẩn với trung bình $m$ và phương sai $\sigma^2$ là $N(m, \sigma^2)$, và hàm phân phối của $N(0, 1)$ là $\Phi$. Một tham chiếu như “P1, Định lý 10.4” hay “N6, Định lý 6.3” chỉ đến một phát biểu được đánh số trong P1 hoặc N6.

## Bốn phần

Phần I, các Chương 1 đến 4, đặt xác suất trên nền của N6 và chứng minh luật mạnh số lớn trong trường hợp tổng quát. Chương 1 dựng không gian xác suất, biến ngẫu nhiên và phân phối của chúng, và σ-đại số của một biến ngẫu nhiên. Chương 2 biến kỳ vọng thành một tích phân, với các định lý giới hạn của N6, tính khả tích đều và các kiểu hội tụ. Chương 3 định nghĩa tính độc lập của các σ-đại số và chứng minh các luật 0-1 của Kolmogorov và của Hewitt và Savage. Chương 4 chứng minh bất đẳng thức cực đại của Kolmogorov, định lý ba chuỗi và luật mạnh số lớn cùng với chiều đảo của nó. Phần II, các Chương 5 đến 8, nghiên cứu giới hạn theo phân phối. Các chủ đề của nó là sự hội tụ yếu và định lý Prokhorov, và hàm đặc trưng với định lý liên tục của Lévy. Tiếp theo là định lý giới hạn trung tâm của Lindeberg và Feller với định lý của Berry và Esseen, và các độ lệch lớn của Cramér và Sanov. Phần III, các Chương 9 đến 11, nghiên cứu phép lấy điều kiện và martingale: kỳ vọng có điều kiện theo một σ-đại số, martingale và phép dừng tùy chọn, và các định lý hội tụ của Doob, cột mốc của cuốn sách. Phần IV, các Chương 12 và 13, là cái nhìn đầu tiên về các quá trình: hạch Markov, quá trình Poisson và xích Markov thời gian liên tục, rồi chuyển động Brown. Cuốn P4 Quá trình ngẫu nhiên đi tiếp từ đó.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các Phần I và III là phần cốt lõi, và mọi lộ trình đều bắt đầu với chúng. Các lộ trình dưới đây thêm các chương cho cuốn sách mà bạn đọc tiếp theo.

- Hướng tới P4 Quá trình ngẫu nhiên: phần cốt lõi, rồi các Chương 5, 6 và 7, rồi Phần IV.
- Hướng tới P7 Thống kê toán học: phần cốt lõi, rồi Phần II, cùng các mục Liên kết của nó.
- Hướng tới P8 Xác suất nhiều chiều: phần cốt lõi, rồi các Chương 5, 6 và 8.
- Hướng tới N16 Lý thuyết ergodic: phần cốt lõi, rồi Chương 12.
- Một khóa học một học kỳ: các Chương 1 đến 7 và 9 đến 11, bỏ qua các Mục 3.6, 5.6, 7.7, 9.6 và 11.8. Hai chứng minh về sau dùng một kết quả của một mục mà lộ trình này bỏ qua. Mục 6.6 dùng @prop:wconv-ui-means của Mục 5.6, và phần 2 của @prop:cexp-gaussian dùng các phân phối có điều kiện chính quy của Mục 9.6. Bạn hãy đọc các phát biểu đó khi gặp chúng.

Một số mục ở cuối một chương có chữ “Liên kết” trong tiêu đề. Chúng nối chương với P2 Thống kê, một cuốn sách không phải là kiến thức cần có của cuốn này. Ở đó cuốn sách cho thấy một định lý của chương được dùng thế nào trong thống kê, chẳng hạn các định lý của Slutsky và của Glivenko và Cantelli. Bạn có thể bỏ qua chúng, và không chương nào về sau cần đến chúng.
