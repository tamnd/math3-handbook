---
title: "Cách dùng cuốn sách này"
source: content/P7-mathematical-statistics/00-front/01-p7-how-to-use.md
source_hash: "d89697e1"
translator: agent
reviewed_by: ""
---

Một cái cân có một sai số nhỏ $\theta$ mà không ai biết. Bạn để cân trống và đọc số chỉ của cân 100 lần. Các số đọc độc lập, và mỗi số đọc có phân phối chuẩn với kỳ vọng $\theta$ và phương sai 1. Ước lượng tự nhiên của $\theta$ là trung bình của $n = 100$ số đọc, và sai số bình phương trung bình của nó là $\frac1n$ với mỗi $\theta$. Joseph Hodges thay đổi ước lượng này một chút. Nếu độ lớn của trung bình nhỏ hơn $n^{-1/4}$, ở đây là $0.316$, thì ông nói rằng $\theta$ bằng 0. Nếu không, ông giữ nguyên trung bình.

Có vẻ như đây là một món lợi mà không phải trả giá. Nếu cân đúng, ước lượng mới hầu như luôn nói như vậy, và sai số bình phương trung bình của nó chỉ bằng 2 phần trăm của $\frac1n$. Nếu $\theta$ là một số cố định khác và $n$ lớn, thì quy tắc này hầu như không bao giờ thay đổi trung bình, nên không mất gì. Trong giới hạn, ước lượng mới không kém trung bình ở bất cứ đâu, và tốt hơn nhiều tại một điểm. Nhưng giả sử $\theta$ bằng $0.3$. Khi đó, với 100 số đọc, sai số bình phương trung bình lớn gấp $5.6$ lần sai số của trung bình. Với 10,000 số đọc, hệ số xấu nhất là 69, và với một triệu số đọc, hệ số đó là 858. Chỗ xấu tiến dần về 0 khi $n$ tăng, nên một giới hạn tại một $\theta$ cố định không bao giờ thấy chỗ ấy.

Một định lý phải nói gì để trung bình lại là tốt nhất? Định lý phải xét cùng lúc mọi tham số ở gần một điểm, tại các khoảng cách cỡ $\frac{1}{\sqrt n}$. Có hai định lý làm điều này, và chúng là cột mốc của cuốn sách. Định lý tích chập của Hájek và Le Cam nói về các ước lượng có phân phối giới hạn không thay đổi khi tham số dịch chuyển một đoạn nhỏ như vậy. Phân phối giới hạn của mỗi ước lượng ấy là phân phối chuẩn tốt nhất, cộng thêm một sai số độc lập. Định lý minimax tiệm cận địa phương nói về mọi ước lượng. Trong giới hạn, không ước lượng nào có rủi ro lớn nhất ở gần một điểm nhỏ hơn rủi ro của phân phối chuẩn tốt nhất. Cả hai định lý đều đúng với mỗi mô hình trơn có hữu hạn tham số và có ma trận thông tin khả nghịch. Dưới các điều kiện của Chương 5, một ước lượng hợp lý cực đại vững có phân phối giới hạn tốt nhất. Ước lượng đó cũng đạt cận thứ hai với mỗi hàm tổn thất liên tục và bị chặn của định lý.

Thống kê toán học hỏi dữ liệu có thể cho biết bao nhiêu, và phương pháp nào lấy được hết. P2 có các phương pháp. Cuốn sách này hỏi phương pháp nào là tốt nhất, theo nghĩa nào, và điều gì không phương pháp nào làm được. @fig:p7-chapter-graph cho thấy con đường.

::: figure fig:p7-chapter-graph {fig=p7-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này, với tên ngắn, trong các khung của bốn phần. Các Chương 10 và 12, được tô nền, dẫn tới cột mốc. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Một chương cũng có thể dùng các chương mà từ đó có một đường đi theo các mũi tên tới nó. Hình chỉ vẽ những mũi tên không thể thay bằng một đường đi khác theo các mũi tên. Thường thì chỉ cần vài mục của chương trước. Chẳng hạn, lộ trình ngắn nhất tới cột mốc có 18 mục, trong đó chỉ có một mục của Chương 3 và một mục của Chương 4.
:::

## Vì sao nên đọc

Nhiều người dùng một phương pháp thống kê mà không bao giờ thấy vì sao phương pháp ấy đúng. Một định lý của cuốn sách này cho biết khi nào phương pháp dùng được và cái giá của nó là gì. Có những định lý gây bất ngờ. Để ước lượng ba kỳ vọng không liên quan đến nhau với tổng sai số nhỏ, bạn không nên dùng ba trung bình mẫu. Một kiểm định có thể là tốt nhất với từng giả thuyết đối riêng lẻ ở một phía, và không kiểm định nào là tốt nhất cho cả hai phía. Giả sử bạn kiểm định 10,000 giả thuyết trên các dữ liệu độc lập. Bạn có thể chọn một danh sách các phát hiện sao cho tỉ lệ phát hiện sai, tính trung bình, nhiều nhất là 5 phần trăm. Để làm được điều đó, bạn không cần biết có bao nhiêu giả thuyết đúng.

Một cận dưới cũng tiết kiệm công sức. Nếu bạn biết rằng không ước lượng nào của một đường cong có một đạo hàm lại có sai số với bậc nhỏ hơn $n^{-1/3}$, thì bạn thôi không tìm một ước lượng như vậy nữa. Khi đó bạn hỏi biết thêm điều gì về đường cong thì có ích.

Khi học xong cuốn sách, bạn có thể:

- chứng minh rằng một bản tóm tắt của dữ liệu không làm mất gì, và tìm bản tóm tắt ngắn nhất như vậy;
- so sánh các quy tắc quyết định qua rủi ro của chúng, và chứng minh rằng một quy tắc là minimax hoặc chấp nhận được;
- chứng minh rằng trung bình mẫu không chấp nhận được trong ba chiều;
- tìm ước lượng không chệch tốt nhất, và tính xem một tham số thứ hai chưa biết làm mất bao nhiêu thông tin;
- dựng kiểm định không chệch tốt nhất trong một họ mũ có thêm các tham số chưa biết khác;
- chứng minh rằng một ước lượng được định nghĩa bởi một phương trình là vững và có tính chuẩn tiệm cận, cả khi mô hình sai;
- suy ra các phân phối giới hạn bằng phương pháp delta, bằng phép chiếu và bằng tỉ số hợp lý, và nói khi nào bootstrap dùng được;
- chứng minh một định lý giới hạn trung tâm đúng đều trên một lớp hàm, và từ đó suy ra phân phối của thống kê Kolmogorov-Smirnov;
- chứng minh tốc độ của một ước lượng đường cong, và chứng minh rằng không phương pháp nào có tốc độ tốt hơn;
- kiểm soát tỉ lệ phát hiện sai trong nhiều kiểm định;
- chuyển một phân phối giới hạn từ một tham số sang một tham số gần đó, và chứng minh rằng một phân phối hậu nghiệm gần với một phân phối chuẩn;
- chứng minh định lý tích chập và định lý minimax tiệm cận địa phương, và nói theo nghĩa nào thì ước lượng hợp lý cực đại là tốt nhất.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ nhất cao học đã học xong P2 Thống kê, P3 Lý thuyết xác suất và P8 Xác suất nhiều chiều. Sách cũng dành cho người lớn tự học. Bốn cuốn sách về sau dùng trực tiếp cuốn này. Đó là P15 về các mô hình có nhiều tham số, P16 về nguyên nhân và kết quả, P17 về các tiên nghiệm cho hàm số, và P18 về các phương pháp không giả định một mô hình nào.

Bạn không cần quá trình ngẫu nhiên hay lý thuyết thông tin, và về giải tích hàm chỉ cần một định lý về tập lồi. Bạn cần những phần sau của các cuốn sách trước.

- Từ P2: Chương 2, 3, 4 và 6 về phân phối mẫu, ước lượng, hợp lý và kiểm định. Bạn cũng cần Mục 1.2, 1.5 và 1.6 về trung vị, hàm phân phối thực nghiệm và ước lượng hạch, và Mục 5.8 về nhiều khoảng cùng lúc. Tiếp theo là Mục 7.1 đến 7.5 và 7.9 về phương pháp Bayes, và Mục 8.3, 8.4, 8.7 và 8.8 về các kiểm định không cần dữ liệu chuẩn. Tiếp theo nữa là Mục 9.5 và 9.7 về bootstrap và phương pháp jackknife, Mục 10.6 về các giá trị mũ và Mục 11.3 về các bình phương trung bình. Cuối cùng là Mục 12.1, 12.3 và 12.5 đến 12.9 về mô hình tuyến tính chuẩn.
- Từ P3: Chương 5 về hội tụ yếu, và Mục 9.2 đến 9.7 về kỳ vọng có điều kiện và phân phối có điều kiện. Hai phần này được dùng nhiều nhất. Bạn cũng cần Mục 1.6 và 3.2 về sự tồn tại của các biến ngẫu nhiên, Mục 2.4 và 2.5 về giới hạn của các kỳ vọng, và Mục 2.7 về phép đổi xác suất. Tiếp theo là Mục 4.5 về luật mạnh, Mục 6.2, 6.5, 6.6 và 6.8 về hàm đặc trưng, và Mục 7.3 và 7.5 về các định lý giới hạn trung tâm. Cuối cùng là Mục 8.4 và 8.6 về phép nghiêng mũ và entropy tương đối, Mục 10.5 về dừng tùy chọn, và Mục 13.3 cho đuôi của phân phối chuẩn.
- Từ P8: Mục 5.4 về entropy tương đối. Bạn cũng cần Mục 6.2, 9.2 đến 9.7, 10.2, 10.3 và 10.5 về số phủ, đối xứng hóa, lớp VC và phương pháp xâu chuỗi. Trừ Mục 5.4, chỉ Chương 7 dùng các mục này.
- Từ P1: Mục 1.4 về hợp của các biến cố, Mục 2.5 về bổ đề Borel-Cantelli, Mục 7.5 về hiệp phương sai và Mục 10.3 về bất đẳng thức Hoeffding.
- Từ N6: Chương 6 và 7 về các giới hạn và về tích của các độ đo, Mục 8.2, 8.4, 8.5 và 8.7 về các không gian $L_p$, và Mục 9.5 về mật độ. Mục 3.8 và 10.6 chỉ được dùng một hoặc hai lần.
- Từ N2: Mục 2.3 về tập compact, Mục 6.4 về công thức Taylor, và Mục 8.3 và 8.5 về hàm ngược và hàm ẩn.
- Từ A1: Mục 10.4 về phép chiếu, Mục 12.2 và 12.4 về ma trận đối xứng và ma trận xác định dương, và Mục 14.2 về ma trận hiệp phương sai.
- Từ N1, N3, N7 và D1: Mục 6.1 và 15.3 của N1 về các giá trị trung gian và về chuỗi lũy thừa, và Mục 8.1 của N3 về định lý điểm bất động Banach. Bạn cũng cần Mục 4.6 của N7 về các tập lồi, và Mục 3.2 và 3.5 của D1 về các tổng hệ số nhị thức và về các đường đi. Mỗi phần này chỉ được dùng một hoặc hai lần.

Những cuốn sách mà cuốn này dựa vào, trực tiếp hay gián tiếp, còn có A2, F1, F3, G1 và các cuốn của bậc phổ thông. Hãy làm bài kiểm tra @sec:p7-are-you-ready trước. Bài này mất khoảng 60 phút. Mỗi đáp án nêu tên mục dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình vẽ và một câu hỏi mà chương trả lời. Câu hỏi nói về dữ liệu, hoặc về một thí nghiệm mà bạn có thể làm với một đồng xu, một bảng số hay một chương trình nhỏ.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn sách trước mà chương dùng đến.
4. Các mục. Trong đó có các định nghĩa, các định lý với chứng minh đầy đủ, và các ví dụ tính với con số. Một chứng minh dài bắt đầu bằng kế hoạch của nó, nói bằng lời. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Thuật toán. Mỗi chương đưa ra các thuật toán cùng với các chương trình viết bằng ngôn ngữ Go. Ví dụ là kiểm định chính xác cho một bảng có hai hàng, thủ tục Benjamini-Hochberg, và rủi ro chính xác của ước lượng Hodges. Các chương trình nằm trong thư mục `examples/P7` của mã nguồn cuốn sách, cùng các phép thử kiểm tra những con số của chúng.
6. Lean. Lean là một chương trình máy tính kiểm tra từng bước của một chứng minh. Thư viện Mathlib của nó có phân phối có điều kiện, phân phối hậu nghiệm, rủi ro Bayes và rủi ro minimax, định lý giới hạn trung tâm và entropy tương đối. Chúng tôi không tìm thấy trong đó thống kê đủ, kiểm định, thông tin Fisher hay tính liền kề. Vì vậy phần lớn các định lý của cuốn sách này vẫn đang chờ một chứng minh trong Mathlib. Mỗi chương có một bài tập trong Lean. F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
9. Một bản tóm tắt.
10. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, nhiều bài lấy từ các bài báo gốc. Mỗi bài tập có lời giải hoặc gợi ý ở cuối chương của nó.

Một số định lý được phát biểu mà không chứng minh, vì chứng minh của chúng dài và không chứng minh nào của cuốn sách này cần đến chúng. Hai định lý trong số đó là định lý của Hunt và Stein về các kiểm định có tính đối xứng, và định lý về hằng số Pinsker cho việc ước lượng đường cong. Mỗi lần như vậy, văn bản nói rằng định lý chỉ được phát biểu, và nêu tên một nguồn.

Mỗi định lý giới hạn trong cuốn sách này đều nêu tên các điều kiện của nó. Có ba bộ điều kiện trở lại nhiều lần và có tên riêng. Đó là các điều kiện thông tin của Mục 3.4, các điều kiện cổ điển của Mục 5.4, và điều kiện khả vi theo trung bình bình phương của Mục 10.5. Hai định lý của cột mốc chỉ cần điều kiện cuối cùng. Khi văn bản nói rằng một câu hỏi còn mở, văn bản ghi rõ điều đó đúng đến ngày nào.

Mục cuối cùng của các Chương 1, 2 và 7 cho thấy chương ấy liên hệ với một cuốn sách khác ở chỗ nào. Không mục nào về sau của cuốn sách này dùng các mục này.

## Cách đọc

Phần lớn sai lầm trong thống kê đến từ một câu không nói rõ cái gì là ngẫu nhiên. Với mỗi phát biểu, hãy đặt ba câu hỏi.

1. Cái gì là ngẫu nhiên, và cái gì được giữ cố định? Trong một khoảng tin cậy, hai đầu là ngẫu nhiên và tham số là cố định. Trong một phân phối hậu nghiệm, tham số là ngẫu nhiên và dữ liệu là cố định.
2. Phát biểu đúng với từng tham số, hay đúng đều trên nhiều tham số? Ước lượng Hodges tốt với từng $\theta$ cố định, nhưng xấu khi xét đều trên mọi tham số.
3. Chỉ số nào tiến tới vô cực, và giới hạn tốt đến mức nào với $n$ mà bạn có? Các hình về phân phối giới hạn trong cuốn sách này vẽ phân phối chính xác của một mẫu hữu hạn bên cạnh giới hạn.

Một vài đối tượng trở lại trong nhiều chương. Hãy thử mỗi định nghĩa mới trên chúng.

- Một đồng xu có xác suất ra mặt ngửa chưa biết, được tung $n$ lần.
- Một mẫu từ phân phối chuẩn có kỳ vọng chưa biết. Trong Phần IV, mọi mô hình trơn đều trông giống mô hình này trong giới hạn.
- Một mẫu từ phân phối đều trên $(0, \theta)$. Mật độ của nó có một bước nhảy dịch chuyển theo $\theta$, nên tốc độ thông thường $\frac{1}{\sqrt n}$ không còn đúng, và nhiều định lý cũng vậy.
- Một họ mũ. Ở đó hầu như mọi thứ đều tính được.
- Mười số đếm của Mục 1.1. Chúng cho thấy một tổng giữ lại điều gì và quên điều gì.

## Ký hiệu

Dữ liệu là $X$, hoặc là $X_1, \ldots, X_n$ với một mẫu cỡ $n$. Một mô hình là một họ phân phối $P_\theta$ với $\theta$ thuộc một tập $\Theta$, và $k$ là số chiều của $\Theta$ nếu tập này nằm trong $\mathbb{R}^k$. Mật độ của $P_\theta$ là $p_\theta$, và kỳ vọng dưới $P_\theta$ là $E_\theta$. Phân phối của một mẫu cỡ $n$ là $P_\theta^n$. Dấu mũ chỉ một ước lượng, như trong $\hat\theta$. Mọi lôgarit đều là lôgarit tự nhiên. Mỗi vectơ là một vectơ cột.

Hàm điểm $s_\theta$ là gradient của $\ln p_\theta$ theo $\theta$, còn $I(\theta)$ hoặc $I_\theta$ là thông tin Fisher của một quan sát. Vì chữ $I$ đã được dùng, ma trận đơn vị có $k$ hàng là $\mathbf{1}_k$. Chữ $\phi$ chỉ một kiểm định, tức là một hàm có giá trị trong $[0, 1]$. Mật độ của phân phối chuẩn tắc là $\varphi_0$, và hàm phân phối của nó là $\Phi$. Hàm tổn thất là $L(\theta, a)$, rủi ro là $R(\theta, \delta)$, và rủi ro Bayes đối với tiên nghiệm $\pi$ là $r(\pi, \delta)$.

Trung bình của một hàm $f$ trên mẫu là $P_n f$, và ta đặt $G_n f = \sqrt{n}\,(P_n f - P f)$. Mũi tên $\Rightarrow$ chỉ sự hội tụ theo phân phối, như trong P3. Ký hiệu $o_P(1)$ chỉ một số hạng tiến tới 0 theo xác suất, và $O_P(1)$ chỉ một số hạng bị chặn theo xác suất. Khoảng cách biến phân toàn phần $d_{TV}$ là hiệu lớn nhất giữa hai xác suất của cùng một biến cố, nên nó nhiều nhất là 1.

Trong các Chương 10 đến 12, chữ $h$ là tham số địa phương, với $\theta = \theta_0 + \frac{h}{\sqrt n}$. Trong Chương 8, chữ này là độ rộng băng của một hạch. Trong Chương 9, chữ $m$ là số kiểm định, và trong Mục 5.2, một hàm $m_\theta$ định nghĩa một ước lượng. Một tham chiếu như “P3, Mục 9.6” chỉ tới một mục của P3.

## Bốn phần

Phần I, Chương 1 đến 4, là lý thuyết chính xác. Các định lý của phần này đúng với mỗi cỡ mẫu. Chương 1 hỏi bản tóm tắt nào của dữ liệu giữ lại mọi điều mà dữ liệu nói về tham số. Chương 2 biến một ước lượng thành một quyết định có cái giá, và chứng minh rằng trong ba chiều, một vectơ ngắn hơn trung bình mẫu thì tốt hơn. Chương 3 tìm các ước lượng không chệch tốt nhất, và chứng minh các cận dưới cho sai số của mọi ước lượng. Chương 4 làm điều tương tự cho các kiểm định, và các định lý cuối của chương đo xem có thể phân biệt hai phân phối rõ đến mức nào.

Phần II, Chương 5 đến 7, nói về mẫu lớn. Chương 5 nghiên cứu một ước lượng được định nghĩa bởi một phương trình hoặc bởi một cực đại. Chương 6 chuyển các phân phối giới hạn qua các hàm trơn, và chứng minh định lý Wilks cho nhiều tham số. Chương 7 chứng minh định lý giới hạn trung tâm cho cả một lớp hàm cùng lúc.

Phần III, Chương 8 và 9, nói về các tốc độ và về nhiều kiểm định. Chương 8 ước lượng một đường cong thay vì một số, và chứng minh rằng không phương pháp nào có tốc độ tốt hơn. Chương 9 kiểm định hàng nghìn giả thuyết cùng nhau, và kiểm soát tỉ lệ sai lầm trong danh sách các phát hiện.

Phần IV, Chương 10 đến 12, nhìn một mô hình qua một thấu kính có độ rộng $\frac{1}{\sqrt n}$. Trong Chương 10, mỗi mô hình trơn trở thành một mô hình chuẩn với kỳ vọng chưa biết. Trong Chương 11, phân phối hậu nghiệm trở thành phân phối chuẩn, và giới hạn là như nhau với mỗi tiên nghiệm có mật độ dương và liên tục ở gần giá trị đúng. Chương 12 chứng minh hai định lý của cột mốc, và khép lại câu chuyện về ước lượng Hodges.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn. Mỗi lộ trình chứa mọi mục mà các định nghĩa và chứng minh trong các mục của nó dùng đến, và chương trình của @fig:p7-chapter-graph kiểm tra điều này theo từng mục. Một số mục còn phát biểu một kết quả nằm ngoài lộ trình, hoặc nêu tên một kết quả như vậy để so sánh. Ở những chỗ ấy, chỉ cần phát biểu là đủ.

- Cột mốc: Mục 1.2, 1.3, 1.5, 2.2, 2.3, 3.4, 4.9, 10.2 đến 10.6 và 12.1 đến 12.6.
- Kiểm định chính xác: Mục 1.2 đến 1.8, 4.2 đến 4.6 và 4.8.
- Ước lượng chính xác: Mục 1.2 đến 1.6, 2.2 đến 2.4, 2.6 và 3.2 đến 3.9.
- Mẫu lớn: Mục 1.2, 1.3, 1.5, 2.2, 3.4, 5.2 đến 5.11, 6.2, 6.3 và 6.6 đến 6.11.
- Quá trình thực nghiệm: Mục 5.2, 5.3 và 7.2 đến 7.9.
- Tốc độ cho đường cong: Mục 1.2, 1.3, 2.2 đến 2.4, 4.9 và 8.2 đến 8.10.
- Nhiều kiểm định: Mục 4.2 và 9.2 đến 9.10.
- Phân phối hậu nghiệm: Mục 1.2, 1.3, 1.5, 2.2, 2.3, 3.4, 4.9, 5.2 đến 5.4 và 10.2 đến 10.6. Tiếp theo là Mục 11.2 đến 11.5, 11.7 và 11.8.
- Lộ trình tới P15 Thống kê nhiều chiều: Mục 1.2, 1.3, 1.5, 2.2 đến 2.4, 2.6, 3.4 và 4.9. Tiếp theo là Mục 5.2 đến 5.7, 5.10, 7.2 đến 7.4, 7.7, 7.8 và 8.2 đến 8.10.
- Lộ trình tới P16 Suy luận nhân quả: Mục 1.2, 1.3, 1.5, 2.2, 2.3, 3.4, 3.5, 4.9, 5.2 đến 5.6 và 6.2. Tiếp theo là Mục 10.2 đến 10.6, 11.2 đến 11.5, 12.1 đến 12.7 và 12.10.
- Lộ trình tới P17 Bayes phi tham số: Mục 1.2, 1.3, 1.5, 2.2 đến 2.4, 3.4, 4.9 và 5.2 đến 5.5. Tiếp theo là Mục 8.2 đến 8.8, 10.2 đến 10.6 và 11.2 đến 11.8.
- Lộ trình tới P18 Suy luận không giả định phân phối: Mục 1.2 đến 1.6, 1.8, 4.2 đến 4.5, 4.8 và 9.2 đến 9.6.
- Một khóa học một học kỳ: Mục 1.2 đến 1.6, 2.2 đến 2.4, 2.6, 3.2, 3.4 và 3.5. Tiếp theo là Mục 4.2 đến 4.4, 4.9 và 5.2 đến 5.5. Phần cuối là Mục 6.2, 6.3, 6.6, 10.2 đến 10.6 và 12.1 đến 12.6.
