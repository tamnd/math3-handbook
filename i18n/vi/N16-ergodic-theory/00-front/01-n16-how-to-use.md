---
title: "Cách dùng cuốn sách này"
source: content/N16-ergodic-theory/00-front/01-n16-how-to-use.md
source_hash: "26cac72a"
translator: agent
reviewed_by: ""
---

Hãy chọn một số trong các số từ 1 đến 9 sao cho không có ba số nào trong chúng cách đều nhau. Các số 1, 2, 4, 8 và 9 là một cách chọn như vậy, và không cách chọn nào có sáu số. Từ 1 đến 27, cách chọn lớn nhất có 11 số. Vậy tỉ lệ lớn nhất giảm từ $5/9$ xuống $11/27$. Nó có giảm về 0 không? Hay bạn có thể giữ được một tỉ lệ cố định, chẳng hạn cứ một nghìn số lấy một số, dù đi xa đến đâu?

Erdős và Turán đặt câu hỏi này năm 1936, cho ba số hạng và cho mọi số lượng số hạng khác. Câu trả lời là tỉ lệ đó giảm về 0. Roth chứng minh điều này cho ba số hạng năm 1953, và Szemerédi chứng minh cho mọi số lượng số hạng năm 1975. Nói cách khác, một tập số nguyên giữ được một tỉ lệ dương thì chứa các dãy số cách đều có độ dài tùy ý.

Năm 1977, Furstenberg tìm ra một chứng minh trong đó hầu như không có con số nào xuất hiện. Hãy viết tập đó thành một dãy các ký hiệu 0 và 1, rồi dịch dãy này đi một chỗ, lặp đi lặp lại. Giờ đây bạn theo dõi một điểm chuyển động. Tỉ lệ của tập trở thành độ lớn của một miền $A$ trong một không gian các dãy, và phép dịch không làm thay đổi độ lớn của miền nào. Nếu điểm đó nằm trong $A$ tại các thời điểm $a$, $a + n$ và $a + 2n$, thì tập chứa ba số cách đều nhau. Như vậy, một câu hỏi về số nguyên nay là một câu hỏi về chuyển động: một miền có quay lại chính nó nhiều lần, sau những khoảng thời gian bằng nhau, hay không?

Đó là lý thuyết ergodic. Nó nghiên cứu các ánh xạ bảo toàn một độ đo, và hỏi hầu mọi quỹ đạo làm gì sau một thời gian dài. Cột mốc của cuốn sách này là định lý Furstenberg về hồi quy bội, với hệ quả là định lý Szemerédi.

Cũng lý thuyết này trả lời những câu hỏi thuộc các loại khác. Hãy lấy một số thực và viết nó thành một liên phân số. Chữ số 1 xuất hiện thường xuyên đến mức nào? Trong 1000 chữ số đầu tiên của $\pi$ sau chữ số 3, nó chiếm tỉ lệ 0.413, và với hầu mọi số, tỉ lệ này dần tới $\log_2(4/3) = 0.4150\ldots$. Hãy lấy một đồng xu cân đối và một con xúc xắc ba mặt cân đối, rồi tung mỗi thứ mãi mãi. Có một phép mã hóa nào làm việc theo cùng một quy tắc tại mọi thời điểm, cho một ký hiệu với mỗi ký hiệu, và biến một trong hai dãy ngẫu nhiên này thành dãy kia mà không mất mát gì không? Không có, và một con số, entropy, chứng minh điều đó. Con đường đến những câu trả lời này là con đường đi qua cuốn sách, và @fig:n16-chapter-graph cho thấy nó.

::: figure fig:n16-chapter-graph {fig=n16-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này, với tên ngắn, trong các khung của năm phần. Các Chương 1 đến 4, 10 và 11, được tô nền, dẫn đến cột mốc. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Một chương cũng dùng các chương có một đường mũi tên dẫn tới nó. Một chương thường chỉ dùng vài mục của một chương mà nó dùng. Chẳng hạn, các mục của Chương 10 mà cột mốc cần không dùng gì từ các Chương 5 đến 9. Chỉ những mũi tên mà không đường mũi tên nào khác cho ra mới được vẽ.
:::

## Vì sao nên đọc

Với phần lớn các ánh xạ, không công thức nào cho điểm sau một triệu bước, và một máy tính lạc mất điểm đó chỉ sau vài chục bước. Nhưng các trung bình dọc theo một quỹ đạo thường đơn giản. Với hầu mọi điểm xuất phát, tỉ lệ thời gian mà quỹ đạo ở trong một miền dần tới một giới hạn. Nếu hệ là ergodic, giới hạn này là như nhau với hầu mọi điểm xuất phát. Đó là định lý ergodic từng điểm của Birkhoff. Luật mạnh số lớn là một trường hợp của nó.

Cách đổi câu hỏi này làm cho lý thuyết có ích ở những nơi cách xa cơ học. Một dãy biến ngẫu nhiên, các chữ số của một số, một văn bản và một tập số nguyên đều là quỹ đạo của một phép dịch. Vì vậy, một định lý về các trung bình cho một định lý về từng đối tượng đó.

Khi đọc xong cuốn sách, bạn có thể:

- nhận ra một hệ bảo toàn một độ đo, và tìm mật độ bất biến của một ánh xạ trên một khoảng;
- giải thích vì sao hầu mọi quỹ đạo quay lại, và tính thời gian quay lại trung bình;
- chứng minh định lý ergodic trung bình và định lý ergodic từng điểm, và dùng chúng cho các số, cho các dãy ngẫu nhiên và cho các tích ma trận;
- quyết định xem các phép quay, các phép dịch và các tự đẳng cấu của xuyến có ergodic, trộn yếu hay trộn không;
- tìm thống kê của các chữ số của một liên phân số;
- đọc các tính chất ergodic của một hệ từ phổ của một toán tử unita;
- tính entropy của một hệ, và dùng nó để chứng minh rằng hai hệ là khác nhau;
- tách một hệ thành các phần ergodic, và làm việc với các độ đo trên các phần đó;
- chứng minh định lý Szemerédi bằng động lực học;
- nói những nhóm nào cho phép lấy trung bình, và chứng minh các định lý ergodic cho chúng.

## Cuốn sách này dành cho ai

Sách dành cho sinh viên năm thứ nhất của một chương trình sau đại học đã học xong N7 Giải tích hàm, N10 Hệ động lực và P3 Lý thuyết xác suất. Sách cũng dành cho người lớn tự học. N27 Hệ động lực trơn và D8 Tổ hợp cộng tính dùng nó. Sáu cuốn ở bậc nghiên cứu cũng dùng nó. Ba cuốn đầu là F17 về tổ hợp Borel, N37 về hội tụ từng điểm và N43 về lý thuyết Ramsey ergodic. Ba cuốn còn lại là N45 về đại số von Neumann, N47 về các toán tử Schrödinger ngẫu nhiên và X8 về động lực học thuần nhất.

Bạn không cần giải tích phức, hình học vi phân hay biến đổi Fourier trên đường thẳng. Bạn cần các phần sau đây của các cuốn sách trước.

- Từ N10: lộ trình của nó tới cuốn sách này, các Chương 1, 6, 8, 10 và 11. Các phép quay của đường tròn, các phép dịch, entropy tôpô và tính ergodic duy nhất được dùng nhiều nhất. Mục 12.3 có định lý hồi quy cho một ánh xạ bảo toàn diện tích.
- Từ N7: các Chương 1 đến 5 và 7, và các Mục 8.2, 10.2 và 10.5. Các phép chiếu, định lý Alaoglu, các điểm cực biên và các toán tử tự liên hợp compact được dùng nhiều nhất.
- Từ P3: lộ trình của nó tới cuốn sách này, các Chương 1 đến 4 và 9 đến 12. Các luật 0-1, kỳ vọng có điều kiện và martingale được dùng nhiều nhất. Các Mục 5.5, 5.7 và 8.6 cũng cần, về định lý Prokhorov, về khoảng cách giữa các phân phối và về entropy tương đối. Một ví dụ dùng chuyển động Brown của Chương 13.
- Từ N6: các Chương 1 đến 9 và 12, và các Mục 10.2, 10.4 và 11.3. Chúng cho các độ đo và các độ đo ảnh, tích phân, độ đo tích, các không gian $L^p$, mật độ và định lý Riesz về $C(X)$.
- Từ N3: định lý Baire, và định lý của Stone và Weierstrass.
- Từ A2: bổ đề Zorn, và định lý của Perron và Frobenius. Từ G1: định lý Tychonoff. Từ A1: xích Markov với hữu hạn trạng thái.

Bao đóng của cuốn sách này là tập hợp mọi cuốn mà nó cần đến, một cách trực tiếp hoặc qua các cuốn ở trên. Nó còn chứa D1, F1, F3, N1, N2, N4 và P1, cùng các cuốn của bậc phổ thông. Hãy làm bài kiểm tra @sec:n16-are-you-ready trước. Bài mất khoảng 60 phút. Mỗi đáp án nêu tên mục dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một bài toán mà chương giải. Thông thường bài toán là một thí nghiệm với một ánh xạ hay một dãy mà máy tính có thể tạo ra.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn sách trước mà chương dùng.
4. Các mục. Chúng có các định nghĩa, các định lý với chứng minh đầy đủ, và các ví dụ có lời giải. Với mỗi định lý, văn bản nói rõ ánh xạ có cần khả nghịch không và hệ có cần ergodic không. Một chứng minh dài bắt đầu bằng kế hoạch của nó bằng lời. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Thuật toán. Mỗi chương đưa ra các thuật toán với chương trình bằng ngôn ngữ Go. Ví dụ là quỹ đạo chính xác của một điểm dưới ánh xạ nhân đôi, và entropy của một văn bản tính từ các thời gian quay lại của nó. Một ví dụ khác là tập con lớn nhất của các số từ 1 đến $N$ không có ba số cách đều nhau. Các chương trình nằm trong thư mục `examples/N16` của mã nguồn cuốn sách, với các phép kiểm thử kiểm tra các con số của chúng.
6. Lean. Lean là một chương trình máy tính kiểm tra mọi bước của một chứng minh. Thư viện Mathlib của nó có các ánh xạ bảo toàn độ đo và các ánh xạ ergodic, định lý hồi quy Poincaré, định lý ergodic trung bình và định lý Roth. Ta không tìm thấy trong đó định lý ergodic từng điểm, tính trộn hay entropy của một độ đo. Vì vậy phần lớn các định lý của cuốn sách này vẫn chờ một chứng minh hình thức. Mỗi chương có một bài tập bằng Lean. F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, với đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, chúng đi đến đâu trong toán học sau này, và các sách khác.
9. Một bản tóm tắt.
10. Bài tập trên một thang bốn bậc. Một sao (★) là một áp dụng trực tiếp của một mục. Hai sao (★★) cần chọn một phương pháp hay dùng hai mục cùng nhau. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, nhiều bài lấy từ các bài báo gốc. Mọi bài tập đều có lời giải hoặc gợi ý ở cuối chương của nó.

Một vài định lý được phát biểu không kèm chứng minh, vì chứng minh của chúng cần những công cụ khác hoặc cần cả một cuốn sách riêng. Định lý hội tụ của Host và Kra và định lý Lindenstrauss cho các dãy Følner ôn hòa là hai định lý như vậy. Văn bản đánh dấu từng định lý đó và nói nơi tìm chứng minh của nó. Chương 9 chứng minh các định lý của Sinai và của Ornstein từ một bổ đề được phát biểu kèm nguồn của nó. Các Chương 5, 6, 8, 9, 11 và 12 kết thúc bằng một mục có tên bắt đầu bằng “Liên kết”. Mục đó cho thấy chỗ chương gặp các cuốn sách khác: N10, P3, T1 Lý thuyết số sơ cấp, D5 Lý thuyết mã, N43 và A3 Nhóm. Không mục nào về sau của cuốn sách này dùng một mục Liên kết.

## Cách đọc

Chứng minh là nội dung chính của cuốn sách này. Hãy đọc mỗi chứng minh với một cây bút chì, và đặt ba câu hỏi cho mỗi định lý.

Thứ nhất, cụm từ “hầu mọi” bỏ qua những gì? Cụm từ này cho phép một tập ngoại lệ có độ đo 0, và tập đó thường lớn theo những nghĩa khác. Ánh xạ nhân đôi có một tập trù mật các điểm tuần hoàn, và các trung bình dọc theo hầu mọi quỹ đạo không nói gì về chúng. Hãy tìm một ngoại lệ cho mỗi định lý loại này.

Thứ hai, định lý có cần một hệ ergodic không? Nếu một không gian có hai phần mà ánh xạ luôn giữ tách rời nhau, thì các trung bình có hai giới hạn. Hãy thử mỗi phát biểu trên một hệ như vậy. Nó cho thấy ngay chỗ nào phải thay một hằng số bằng một kỳ vọng có điều kiện.

Thứ ba, một máy tính cho thấy điều gì? Một quỹ đạo tính bằng số dấu phẩy động không phải là một quỹ đạo của ánh xạ, và một triệu bước không phải là một giới hạn. Các chương trình của cuốn sách này dùng số nguyên chính xác ở nơi nào có thể, và với mỗi bảng, văn bản nói bảng đó không thể cho thấy điều gì.

Bốn hệ trở lại trong gần như mọi chương. Hãy thử mỗi tính chất mới trên chúng.

- Phép quay $x \mapsto x + \alpha$ của đường tròn, với $\alpha$ vô tỉ. Nó ergodic, nó bảo toàn mọi khoảng cách, và nó không bao giờ trộn.
- Ánh xạ nhân đôi $x \mapsto 2x \bmod 1$ trên $[0, 1)$, chính là phép dịch trên các chữ số nhị phân. Nó không khả nghịch.
- Phép dịch Bernoulli, tức một dãy các ký hiệu ngẫu nhiên độc lập được xem như một điểm chuyển động.
- Ánh xạ con mèo trên xuyến $\mathbb{T}^2$, cho bởi ma trận có các hàng $(2, 1)$ và $(1, 1)$. Nó khả nghịch, và nó trộn.

## Ký hiệu

Một hệ là $(X, \mathcal{B}, \mu, T)$: một tập, một σ-đại số, một độ đo xác suất và một ánh xạ đo được $T$ từ $X$ đến $X$ thỏa mãn $\mu(T^{-1}A) = \mu(A)$ với mỗi $A \in \mathcal{B}$. Tập $T^{-n}A$ gồm các điểm $x$ mà $T^n x \in A$, và nó có nghĩa cả khi $T$ không có ánh xạ ngược. Trong N10, một ánh xạ là $f$ và một hàm là $\varphi$. Ở đây một ánh xạ là $T$, còn $f$ và $g$ là các hàm trên $X$. Độ đo ảnh của $\mu$ qua một ánh xạ là $T_*\mu$.

Đường tròn $\mathbb{T}$ là $\mathbb{R}/\mathbb{Z}$, nên các sóng của nó là $e^{2\pi inx}$ với các số nguyên $n$. Độ đo Lebesgue trên đường tròn, trên $[0, 1)$ và trên xuyến $\mathbb{T}^d$ là $m$. Phép dịch là $\sigma$, và $\Sigma_k$ là không gian các dãy gồm $k$ ký hiệu.

Các trung bình của một hàm dọc theo một quỹ đạo là
$$ A_N f(x) = \frac{1}{N}\sum_{n = 0}^{N - 1} f(T^n x) , $$
và $U_T f$ là hàm $f \circ T$. Các tập bất biến tạo thành σ-đại số $\mathcal{I}$. Kỳ vọng có điều kiện của $f$ theo một σ-đại số $\mathcal{A}$ là $E(f \mid \mathcal{A})$, mà P3 viết là $\mathbb{E}[f \mid \mathcal{A}]$.

Entropy của một hệ là $h_\mu(T)$, và $h(T)$ là entropy tôpô của N10. Mọi lôgarit đều là lôgarit tự nhiên, và từ “bit” nói rằng một lôgarit có cơ số 2. Mật độ trên của một tập $E$ các số nguyên là $\bar{d}(E)$. Một tham chiếu như “N7, Mục 7.5” chỉ đến một mục của N7.

## Năm phần

Phần I, các Chương 1 đến 3, có các hệ và các trung bình. Chương 1 định nghĩa các hệ, xây dựng các ví dụ và nói thế nào là một hệ ergodic. Chương 2 chứng minh rằng hầu mọi điểm quay lại, và tìm xem việc đó mất bao lâu. Nó cũng chứng minh định lý van der Waerden về các cách tô màu, mà Chương 11 cần. Chương 3 chứng minh định lý ergodic trung bình và định lý ergodic từng điểm.

Phần II, các Chương 4 đến 6, đi sâu hơn vào các ví dụ. Chương 4 sắp xếp các hệ theo cách chúng trộn. Chương 5 lấy một ánh xạ liên tục và nghiên cứu mọi độ đo bất biến của nó cùng một lúc, và nó chứng minh định lý Weyl về đa thức. Chương 6 áp dụng mọi điều đã có cho các chữ số của liên phân số.

Phần III, các Chương 7 đến 9, hỏi khi nào hai hệ là như nhau. Chương 7 gắn một toán tử unita với một hệ và đọc phổ của nó. Chương 8 định nghĩa entropy và tính nó. Chương 9 chứng minh định lý Ornstein: hai phép dịch Bernoulli với hữu hạn ký hiệu là cùng một hệ khi và chỉ khi chúng có cùng entropy.

Phần IV, các Chương 10 và 11, tháo rời một hệ. Chương 10 tách nó thành các phần ergodic và xây dựng các độ đo trên các thớ của một nhân tử. Chương 11 leo từ nhân tử này lên nhân tử khác cho đến khi tới toàn bộ hệ, và nhờ đó chứng minh cột mốc.

Phần V, Chương 12, thay thời gian $\mathbb{Z}$ bằng một nhóm. Nó tìm các nhóm mà với chúng các trung bình có nghĩa, và chứng minh các định lý ergodic cho chúng.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn. Mỗi lộ trình chứa mọi mục mà các định nghĩa và chứng minh trong các mục của nó dùng, và chương trình của @fig:n16-chapter-graph kiểm tra điều này theo từng mục. Một số nhận xét và ví dụ còn nêu tên một kết quả nằm ngoài lộ trình. Bạn có thể bỏ qua chúng.

- Cột mốc: các Mục 1.1 đến 1.4, 1.6 đến 1.8, 2.6, 3.1, 3.2, 3.4, 3.5, 3.7 và 4.1 đến 4.6. Sau đó đọc các Mục 10.1 đến 10.4, 10.6, 10.8, 11.1 đến 11.3 và 11.5 đến 11.8.
- Các con số: các Mục 1.1 đến 1.8, 2.2, 2.5, 3.1 đến 3.6, 4.1 đến 4.5 và 5.1 đến 5.6, và Chương 6.
- Entropy: các Mục 1.1 đến 1.8, 2.2, 2.3, 3.1, 3.2, 3.4 đến 3.7 và 4.1 đến 4.6. Sau đó đọc các Mục 5.2, 6.1 đến 6.4 và 7.2, và các Chương 8 và 9.
- Lộ trình tới N27 Hệ động lực trơn: các Chương 1 đến 6 và 8, và các Mục 10.1 đến 10.5.
- Lộ trình tới N43 Lý thuyết Ramsey ergodic: cột mốc, các Mục 5.1 đến 5.6 và 7.1 đến 7.7, phần còn lại của Chương 11, và Chương 12.
- Lộ trình tới N37: các Chương 1 và 3, và các Mục 2.2, 2.5, 4.1 đến 4.5, 5.1 đến 5.6 và 7.1 đến 7.5. Sau đó đọc các Mục 12.1 đến 12.3, 12.6 và 12.7.
- Lộ trình tới N45: các Chương 1, 3, 4, 7, 10 và 12, và các Mục 2.2, 2.5, 5.1 đến 5.7, 8.1 đến 8.4 và 9.1 đến 9.5.
- Lộ trình tới N47: các Chương 1 và 3, và các Mục 2.2, 2.5, 4.1 đến 4.5, 5.1 đến 5.4 và 7.1 đến 7.5.
- Một khóa học một học kỳ: Chương 1, và các Mục 2.1 đến 2.5, 3.1 đến 3.7, 4.1 đến 4.5, 5.1 đến 5.6 và 8.1 đến 8.5. Chương 6 có thể dùng làm một dự án.
