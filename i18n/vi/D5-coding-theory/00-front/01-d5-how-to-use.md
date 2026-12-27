---
title: Cách dùng cuốn sách này
source: content/D5-coding-theory/00-front/01-d5-how-to-use.md
source_hash: "98c7feeb"
translator: agent
reviewed_by: ""
---

Một người bạn chọn một đa thức $f(x) = a + bx$ trên trường $\mathbb{F}_7$ và gửi cho bạn bảy giá trị $f(0), f(1), \dots, f(6)$ của nó. Kênh truyền có nhiễu, và bạn nhận được $2, 5, 0, 4, 0, 1, 6$. Nhiều nhất hai trong bảy giá trị bị sai. Người bạn đã chọn đa thức nào? Hai đa thức khác nhau có bậc nhiều nhất 1 trùng nhau tại không quá một điểm. Vậy một đa thức sai khớp với nhiều nhất một giá trị đúng và với nhiều nhất hai giá trị sai. Tổng cộng là nhiều nhất ba giá trị, trong khi đa thức đúng khớp với ít nhất năm giá trị. Một phép tìm qua cả 49 đa thức cho câu trả lời, $f(x) = 2 + 3x$, chỉ lệch ở các giá trị tại 2 và 5. Người bạn có hai số cần gửi và đã gửi bảy số, và năm giá trị thêm vào là cái giá để sửa hai lỗi. Một chiếc đĩa hay một mã QR hoạt động theo cùng cách đó, trên một trường có 256 phần tử. Ở đó, tìm kiếm là vô vọng: có khoảng $10^{25}$ cách chọn 16 vị trí sai trong 255 vị trí. Cuốn sách này tìm những lỗi như vậy bằng đại số. @fig:d5-chapter-graph cho thấy mười ba chương của cuốn sách và cách chúng phụ thuộc vào nhau.

::: figure fig:d5-chapter-graph {fig=d5-front-chapter-graph width=0.95}
Mười ba chương của cuốn sách này trong bốn phần, với tên ngắn. RS là viết tắt của Reed-Solomon. Các ô của mỗi phần có cùng một màu. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Một chương cũng dùng mọi chương mà từ đó có một đường đi theo các mũi tên tới nó. Chương 4, 6, 7 và 9 lấy một số ví dụ từ Chương 3, và người đọc có thể bỏ qua các ví dụ đó.
:::

## Vì sao nên đọc

Kênh truyền nào cũng gây lỗi. Tín hiệu vô tuyến từ một tàu thăm dò không gian thì yếu, một chiếc đĩa có vết xước, và một mã in trên giấy có vết nhòe. Cách chữa là gửi nhiều ký hiệu hơn mức thông điệp cần, theo một khuôn mẫu mà người nhận biết. Tập các khuôn mẫu được phép là một mã. Có ba yêu cầu kéo về ba phía khác nhau: một mã phải lãng phí ít ký hiệu, phải sửa được nhiều lỗi, và việc sửa phải nhanh.

Năm 1948, Shannon chứng minh rằng mọi kênh có nhiễu đều có mã tốt, nhưng chứng minh của ông chọn mã một cách ngẫu nhiên. Vào khoảng cùng thời gian đó, Hamming và Golay viết ra những mã tốt đầu tiên. Từ đó đến nay, các công cụ tốt nhất đến từ đại số: không gian con của $\mathbb{F}_q^n$, iđêan trong vành đa thức và nghiệm trong trường hữu hạn. Cuốn sách kết thúc bằng thuật toán của Guruswami và Sudan (1999). Thuật toán này giải mã một mã Reed-Solomon có tốc độ $R$ trong thời gian đa thức khi tỉ lệ lỗi gần tới $1 - \sqrt{R}$. Giới hạn thông thường, một nửa khoảng cách tối thiểu, là một tỉ lệ khoảng $(1 - R)/2$. Với $R = 1/4$, các tỉ lệ này là 0.5 và 0.375.

Học xong cuốn sách, bạn có thể:

- tính độ dài, số chiều và khoảng cách tối thiểu của một mã tuyến tính từ một ma trận sinh hoặc một ma trận kiểm tra, và giải mã nó bằng hội chứng;
- dựng các mã Hamming, Golay, Reed-Solomon, BCH và Reed-Muller, và chứng minh khoảng cách tối thiểu của chúng;
- chứng minh các cận Singleton, Hamming, Plotkin và Gilbert-Varshamov, và đặt một họ mã lên mặt phẳng của tốc độ và khoảng cách tương đối;
- xem một mã cyclic là một iđêan của $\mathbb{F}_q[x]/(x^n - 1)$, và đọc một cận cho khoảng cách của nó từ các nghiệm của nó;
- giải mã một mã Reed-Solomon tới một nửa khoảng cách bằng các thuật toán của Berlekamp và Welch, của Peterson, Gorenstein và Zierler, của Sugiyama, và của Berlekamp và Massey;
- tính đa thức trọng số của một mã đối ngẫu bằng đồng nhất thức MacWilliams, và chặn cỡ của một mã bằng quy hoạch tuyến tính;
- tìm các thiết kế trong các từ của một mã bằng định lý Assmus-Mattson;
- giải mã một mã giãn nở trong thời gian tuyến tính bằng cách lật bit;
- đọc chứng minh đầy đủ của thuật toán Guruswami-Sudan, và dùng nó để giải mã một mã Reed-Solomon vượt quá một nửa khoảng cách.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ tư đại học đã học xong D2 Tổ hợp và A5 Lý thuyết Galois. Sách cũng dành cho người lớn tự học. Bạn có thể học cùng bạn bè hoặc một lớp, cùng chạy các chương trình và so sánh kết quả. Bốn cuốn sách bắt đầu từ cuốn sách này: C38 Tính toán lượng tử, D16 Giả ngẫu nhiên, D19 Thiết kế và Phân tích và P19 Lý thuyết mã hiện đại.

Cuốn sách có hai gốc rễ: đại số tuyến tính trên một trường hữu hạn, với các không gian con mà D2 đã đếm, và các trường hữu hạn của A5. Từ D2, bạn cần Mục 4.4, mục đếm các không gian con của $\mathbb{F}_p^n$ bằng các hệ số nhị thức Gauss. Chứng minh đó cũng đúng trên mọi trường hữu hạn. D2, Mục 4.6 đã hứa rằng một mã tuyến tính là một không gian con như vậy, và Chương 2 của cuốn sách này bắt đầu ở đó. Bạn cũng cần phép đếm các đa thức bất khả quy bằng phép đảo Möbius của D2, Mục 9.6.

Từ A5, trước hết bạn cần Chương 5: một trường có $q$ phần tử tồn tại và duy nhất, nhóm nhân của nó là cyclic, và ta biết các trường con và ánh xạ Frobenius của nó. Nếu bạn đã theo lộ trình của A5 tới trường hữu hạn và mã, qua A5, Chương 1, 2, 4, 5, 6 và 7, thì cuốn sách này là bước tiếp theo của nó. Không mục nào của cuốn sách này cần định lý chính của lý thuyết Galois cho các mở rộng vô hạn hay định lý về các phương trình giải được bằng căn thức.

Hai cuốn sách đó đứng trên các cuốn sách trước, và cuốn sách này cũng dùng các cuốn sách ấy. A1 đã cho mã đầu tiên của bộ sách, mã Hamming độ dài 7 ở A1, Mục 4.7, cùng với ma trận, hạng và không gian null. A2 cho không gian thương và linh hóa tử, còn A3 cho lớp kề và tác động nhóm. A4 cho vành đa thức, iđêan, thuật toán Euclid và định lý phần dư Trung Hoa. D1 cho đồ thị ở D1, Chương 9 và 10, và không gian xác suất hữu hạn với các bất đẳng thức Markov và Chebyshev ở D1, Chương 15. Bao đóng các kiến thức cần có của cuốn sách này còn gồm F1, N1 và các cuốn sách phổ thông. Bạn không cần P1 hay P5: Chương 1 dựng kênh có nhiễu như một không gian xác suất hữu hạn.

Hãy làm bài kiểm tra @sec:d5-are-you-ready trước. Bài này mất khoảng 45 phút. Mỗi đáp án nêu tên mục của A1, A2, A4, A5, D1 hoặc D2 dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một câu hỏi mở đầu về một mã mà bạn có thể cầm trong tay, chẳng hạn mã Hamming độ dài 7 hoặc 759 từ có trọng số 8 của mã Golay. Chương trình Go của chương trả lời trường hợp nhỏ bằng tìm kiếm. Rồi định lý trả lời trường hợp tổng quát, và phần văn bản so sánh hai câu trả lời.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn sách trước mà chương dùng đến.
4. Các mục. Mỗi mục đưa ra các định nghĩa, các định lý với chứng minh, và các ví dụ. Một chứng minh dài bắt đầu bằng kế hoạch của nó trong các bước đánh số, và chứng minh đi theo kế hoạch đó.
5. Chương trình. Mỗi chương có một gói viết bằng ngôn ngữ Go, trong thư mục `examples/D5` của mã nguồn cuốn sách, cùng các phép thử kiểm tra nó. Từ Chương 5 trở đi, các chương dùng chung một gói cho số học của trường hữu hạn, `examples/D5/gf`, được kiểm tra với các bảng của A5.
6. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
7. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
8. Một bản tóm tắt.
9. Mười sáu bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, một số lấy từ các bài báo kinh điển. Một bài tập yêu cầu bạn tính toán bằng chương trình của chương, và một bài yêu cầu bạn viết một chứng minh trong Lean. Mỗi bài tập có lời giải hoặc gợi ý.

Một số định lý được phát biểu không chứng minh, vì chứng minh của chúng cần nhiều hơn những gì cuốn sách này chứa được. Trong số đó có định lý Tietäväinen-van Lint về mã hoàn hảo ở Chương 3 và định lý Gleason về mã tự đối ngẫu ở Chương 10. Cận của McEliece, Rodemich, Rumsey và Welch ở Chương 10 và các đồ thị giãn nở tường minh ở Chương 12 cũng chỉ được phát biểu. Văn bản đánh dấu từng định lý như vậy, nói nơi tìm chứng minh của nó, và kiểm tra nó trên các ví dụ mà phép tính với tới được.

Sau nhiều phát biểu của cuốn sách này có một khung mang tên “Trong Lean”. Khung này cho biết tên của phát biểu trong Lean và phát biểu đó theo cách Lean đọc, và bạn có thể bỏ qua nó. Lean là một chương trình máy tính kiểm tra từng bước của một chứng minh, và F1 dạy cách đọc nó, bắt đầu từ Mục 1.6. Thư viện của bộ sách có một môđun cho mỗi chương của cuốn sách này. Thư viện Lean Mathlib có khoảng cách Hamming, các hàm entropy, trường hữu hạn, đa thức với thuật toán Euclid, định thức Vandermonde và phép nội suy Lagrange. Nó không có các mã tuyến tính, cyclic, Reed-Solomon, BCH, Reed-Muller hay Golay, không có đa thức trọng số, hệ Steiner, đồ thị giãn nở hay giải mã danh sách. Vì vậy các định nghĩa cho những chủ đề này nằm trong thư viện của bộ sách.

## Cách đọc

Hãy đọc mỗi chứng minh với một cây bút chì. Trước khi đọc một chứng minh, hãy lấy một mã nhỏ và viết ra các từ của nó. Rồi hỏi điều gì quyết định câu hỏi: một phép đếm quả cầu, một hạng, một nghiệm của đa thức hay một tổng các đặc trưng. Sau khi đọc một chứng minh, hãy gấp sách lại và viết lại chứng minh bằng lời của chính bạn.

Cuốn sách giữ ba quy tắc.

- Mỗi chương mở đầu bằng một câu hỏi về một mã mà bạn có thể cầm trong tay, và một chương trình trả lời trường hợp nhỏ bằng tìm kiếm.
- Mỗi bộ giải mã là một chương trình. Nó gửi các từ ngẫu nhiên qua một kênh, giải mã chúng, và in số lần thất bại bên cạnh cận của định lý. Hạt giống được cố định, và văn bản cho biết hạt giống và số lần thử.
- Mỗi chương có tám hình, và Chương 13 có mười. Một chương trình vẽ mỗi hình, và một gói Go trong `examples/D5` tính các số của chương, nên bạn có thể tính lại chúng.

Bạn có thể kiểm tra một số con số của cuốn sách ngay bây giờ. Mã Hamming độ dài 7 có 16 từ: 1 từ trọng số 0, 7 từ trọng số 3, 7 từ trọng số 4 và 1 từ trọng số 7. Mã Golay nhị phân có $2^{12}$ từ độ dài 23, và các quả cầu bán kính 3 quanh chúng lấp đầy không gian mà không chồng lên nhau. Quả thật $2^{12}(1 + 23 + 253 + 1771) = 2^{23}$. Lấy một mã Reed-Solomon độ dài 32 và số chiều 4 trên $\mathbb{F}_{32}$. Giải mã duy nhất sửa được 14 lỗi, thuật toán Sudan 19 lỗi, và thuật toán Guruswami-Sudan 22 lỗi.

Hãy chạy chương trình của một chương sau khi bạn đã giải mã một từ bằng tay. Rồi thêm một lỗi quá mức định lý cho phép, và xem bộ giải mã trả lời gì.

## Ký hiệu

$\mathbb{F}_q$ là trường có $q$ phần tử, và $\mathbb{F}_q^n$ là không gian các từ độ dài $n$ trên trường đó. Trọng số $\operatorname{wt}(x)$ của một từ $x$ là số vị trí khác không của nó. Khoảng cách $d(x, y)$ của hai từ là số vị trí mà chúng khác nhau. $V_q(n, r)$ là số từ ở khoảng cách nhiều nhất $r$ tính từ một từ cố định.

Một mã $(n, M, d)_q$ có $M$ từ độ dài $n$ trên một bảng chữ cái có $q$ ký hiệu, và $d$ là khoảng cách nhỏ nhất giữa hai từ của nó. Một mã $[n, k, d]_q$ là tuyến tính: một không gian con của $\mathbb{F}_q^n$ có số chiều $k$ với khoảng cách tối thiểu $d$. Chỉ số $q$ được bỏ đi khi $q = 2$, và $d$ được bỏ đi khi không cần đến. $R$ là tốc độ của một mã, bằng $k/n$ với một mã tuyến tính, và $\delta = d/n$ là khoảng cách tương đối của nó. $A_q(n, d)$ là số từ lớn nhất của một mã có độ dài $n$ và khoảng cách tối thiểu $d$. $C^\perp$ là mã đối ngẫu của $C$. $h$ và $h_q$ là các hàm entropy nhị phân và $q$-phân, và $\log_2$ là lôgarit cơ số 2.

$R_n$ là vành $\mathbb{F}_q[x]/(x^n - 1)$, và chỉ số phân biệt nó với tốc độ $R$. $\operatorname{RS}_q[n, k]$ là một mã Reed-Solomon và $\operatorname{RM}(r, m)$ là một mã Reed-Muller. $W_C(x, y)$ là đa thức trọng số của $C$, và $K_k$ là một đa thức Krawtchouk. $S(t, k, v)$ là một hệ Steiner, và $J_q(\delta)$ là bán kính Johnson của Chương 13.

Một tham chiếu như “A5, Mệnh đề 5.3” chỉ đến một kết quả của A5.

## Bốn phần

Phần I, Chương 1 đến 4, nói về mã và các giới hạn của chúng. Chương 1 định nghĩa mã, khoảng cách và kênh có nhiễu, và chứng minh định lý Shannon cho kênh đối xứng nhị phân. Chương 2 biến một mã thành một không gian con, cho bởi một ma trận sinh hoặc một ma trận kiểm tra, và giải mã nó bằng hội chứng. Chương 3 dựng các mã Hamming và Golay, có các quả cầu lấp đầy không gian mà không chồng lên nhau. Chương 4 chứng minh các cận mà mọi mã đều tuân theo, và cận Gilbert-Varshamov mà các mã tốt đạt tới.

Phần II, Chương 5 đến 9, dựng mã từ đại số. Chương 5 chuẩn bị số học của trường hữu hạn và gói Go cho nó. Chương 6 chỉ ra rằng các mã cyclic là các iđêan. Chương 7 dựng các mã Reed-Solomon và BCH từ các giá trị và các nghiệm của đa thức. Chương 8 giải mã các mã Reed-Solomon tới một nửa khoảng cách bằng bốn thuật toán, và bắt đầu với thuật toán của Berlekamp và Welch. Chương 9 dùng đa thức nhiều biến cho các mã Reed-Muller, và giải mã chúng bằng bỏ phiếu.

Phần III, Chương 10 và 11, nối mã với tổ hợp. Chương 10 chứng minh đồng nhất thức MacWilliams, cho các trọng số của một mã đối ngẫu từ các trọng số của mã. Chương 11 chứng minh định lý Assmus-Mattson và tìm thấy hệ Steiner $S(5, 8, 24)$ trong mã Golay.

Phần IV, Chương 12 và 13, giải mã nhanh và vượt quá một nửa khoảng cách. Chương 12 dựng mã từ các đồ thị giãn nở và giải mã chúng trong thời gian tuyến tính. Chương 13 cho phép một danh sách ngắn các câu trả lời thay cho một câu trả lời, và chứng minh các thuật toán của Sudan và của Guruswami và Sudan.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn, và mỗi lộ trình dẫn tới một mục tiêu hoặc một cuốn sách sau. Chương trình của @fig:d5-chapter-graph kiểm tra rằng mỗi lộ trình chứa mọi chương mà các chương của nó dùng đến.

- Phần lõi, cho mọi bạn đọc: Chương 1 đến 4.
- Lộ trình tới cột mốc: Chương 1, 2 và 4 đến 8, và Chương 13.
- Lộ trình tới thiết kế và tổ hợp (D19): Chương 1 đến 6, 10 và 11.
- Lộ trình tới thuật toán (D16 và P19): Chương 1, 2, 4 đến 8, 12 và 13.
- Một khóa học một học kỳ: Chương 1 đến 8.
