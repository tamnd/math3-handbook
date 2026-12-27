---
title: "Cách dùng cuốn sách này"
source: content/T8-diophantine-approximation/00-front/01-t8-how-to-use.md
source_hash: "945c9d16"
translator: agent
reviewed_by: ""
---

Phương trình $x^2 - 2y^2 = 1$ có vô hạn nghiệm trong các số nguyên dương. Các nghiệm đầu tiên là $(3, 2)$, $(17, 12)$ và $(99, 70)$, và có một quy tắc cho nghiệm tiếp theo. Giờ hãy viết một lập phương vào chỗ của mỗi bình phương: $x^3 - 2y^3 = 1$. Các nghiệm $(1, 0)$ và $(-1, -1)$ dễ tìm. Hãy tìm các nghiệm khác bao lâu tùy bạn: không có nghiệm nào khác. Vì sao một thay đổi nhỏ biến vô hạn nghiệm thành hai nghiệm?

Hãy đọc một nghiệm như một phân số. Nếu $x^3 - 2y^3 = m$ và $y$ lớn, thì $x/y$ gần $\sqrt[3]{2}$. Sai số vào khoảng $\frac{\lvert m \rvert}{3\sqrt[3]{4}\,y^3}$, nên nó nhỏ cỡ $1/y^3$. Đó là một đòi hỏi mạnh. Mỗi số vô tỉ có vô hạn phân số $p/q$ với sai số dưới $1/q^2$. Với $\sqrt[3]{2}$, vài phân số trong số đó là $5/4$, $63/50$ và $635/504$. Chúng cho $5^3 - 2 \cdot 4^3 = -3$, rồi $63^3 - 2 \cdot 50^3 = 47$, và rồi $635^3 - 2 \cdot 504^3 = -253$. Các giá trị này không giữ được nhỏ. Vậy câu hỏi về một phương trình nay là câu hỏi về một số: $\sqrt[3]{2}$ có thể có vô hạn phân số với sai số cỡ $1/q^3$ không?

Năm 1844 Liouville chứng minh rằng một số đại số bậc $n$ không có phân số nào tốt hơn $1/q^n$ nhiều. Với $\sqrt[3]{2}$, kết quả này chỉ yếu hơn một chút so với mức cần để trả lời câu hỏi. Năm 1909 Thue tìm ra số mũ đầu tiên tốt hơn, và nhờ nó ông chứng minh rằng các phương trình như $x^3 - 2y^3 = m$ có hữu hạn nghiệm. Năm 1955 Roth tìm ra số mũ tốt nhất. Với một số vô tỉ đại số $\alpha$ và mỗi $\varepsilon > 0$, chỉ có hữu hạn phân số thỏa mãn
$$ \left| \alpha - \frac{p}{q} \right| < \frac{1}{q^{2 + \varepsilon}} . $$
Định lý này là cột mốc của cuốn sách.

Xấp xỉ Diophantus nghiên cứu xem các phân số, hay các số được dựng từ các số nguyên, có thể đến gần một số cho trước tới mức nào. Một sự kiện nhỏ nằm sau phần lớn cuốn sách: một số nguyên khác 0 có giá trị tuyệt đối ít nhất là 1. Vì vậy một số vừa là số nguyên vừa nằm giữa $-1$ và $1$ thì bằng không. Với sự kiện này và một hàm được chọn khéo, bạn sẽ chứng minh rằng $e$ và $\pi$ không là nghiệm của bất kỳ đa thức khác 0 nào có hệ số nguyên, và $2^{\sqrt{2}}$ không phải là số đại số. Bạn cũng sẽ cho thấy rằng một số phương trình chỉ có các nghiệm mà một máy tính tìm được trong một bảng ngắn. Con đường đến các kết quả này được vẽ trong @fig:t8-chapter-graph.

::: figure fig:t8-chapter-graph {fig=t8-front-chapter-graph width=0.95}
Mười một chương của cuốn sách này, với tên ngắn, trong các khung của bốn phần. Các Chương 5, 7 và 8, được tô nền, dẫn đến cột mốc. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Một chương cũng có thể dùng các chương có một đường mũi tên dẫn tới nó. Một chương thường chỉ dùng vài mục của một chương mà nó dùng. Chẳng hạn, chứng minh của cột mốc cần hai mục của Chương 5 và không cần gì từ các Chương 1 đến 4. Chỉ những mũi tên mà không đường mũi tên nào khác cho ra mới được vẽ.
:::

## Vì sao nên đọc

Một máy tính có thể tìm các nghiệm của một phương trình, nhưng không cuộc tìm kiếm nào cho thấy rằng không còn nghiệm nào nữa. Các định lý của cuốn sách này làm được điều đó. Chúng nói rằng một nghiệm vượt quá một cỡ nào đó sẽ cho một phân số, hay một tích các lũy thừa, ở quá gần một số. Khi đó danh sách các nghiệm là hữu hạn, và nhiều khi có thể viết nó ra trọn vẹn.

Cũng phương pháp này chứng minh rằng một số cho trước là siêu việt. Dễ chứng minh rằng phần lớn các số là siêu việt, vì tập các số đại số chỉ là một tập đếm được. Khó chứng minh điều đó cho một số không do bạn chọn, chẳng hạn $\pi$. Hermite làm được cho $e$ năm 1873, và Lindemann làm được cho $\pi$ năm 1882. Vì vậy không phép dựng hình nào bằng thước kẻ và compa biến một hình tròn thành một hình vuông có cùng diện tích.

Khi đọc xong cuốn sách, bạn có thể:

- tìm các xấp xỉ tốt của nhiều số với cùng một mẫu số, bằng các dàn và phép rút gọn chúng;
- tính xem một số vô tỉ bậc hai được xấp xỉ tốt đến mức nào, và tìm các số đầu tiên của phổ Markov;
- chứng minh rằng $e$ và $\pi$ siêu việt, và rằng các số $e^{\alpha_1}, \ldots, e^{\alpha_n}$ độc lập tuyến tính trên các số đại số nếu các số mũ đại số khác nhau từng đôi;
- chứng minh rằng $2^{\sqrt{2}}$ và $e^\pi$ siêu việt;
- chặn dưới khoảng cách từ một tổng các lôgarit đến số 0, và dùng cận đó để giải trọn vẹn một phương trình;
- tính độ cao của một số đại số, và chứng minh rằng chỉ có hữu hạn số có bậc bị chặn và độ cao bị chặn;
- xây dựng một đa thức phụ trợ, và chứng minh các định lý của Thue và của Roth;
- phát biểu định lý không gian con Schmidt, chứng minh nó cho ba biến, và suy ra từ nó các định lý hữu hạn;
- chứng minh rằng $x + y = 1$ có hữu hạn nghiệm trong các phần tử S-khả nghịch;
- quyết định xem một tập số được định nghĩa bằng sự xấp xỉ có độ đo bằng 0 hay có độ đo đầy đủ, và tìm số chiều Hausdorff của nó.

## Cuốn sách này dành cho ai

Sách dành cho sinh viên năm thứ nhất của một chương trình sau đại học đã học xong T2 Lý thuyết số đại số và N6 Độ đo. Sách cũng dành cho người lớn tự học. Ba cuốn ở bậc nghiên cứu dùng nó: T21 về độ cao, T22 về siêu việt và chu kỳ, và X8 về động lực học thuần nhất.

Bạn không cần giải tích hàm, lý thuyết ergodic, đường cong eliptic hay hình học đại số. Bạn cần các phần sau đây của các cuốn sách trước.

- Từ T2: các Chương 1 đến 8 và các Mục 11.1 đến 11.7. Các phép nhúng và chuẩn, các dàn và định lý Minkowski, các phần tử khả nghịch và S-khả nghịch, và các chỗ của một trường số được dùng nhiều nhất.
- Từ T1: Chương 7 về liên phân số, và Chương 8 về phương trình Pell. Thêm vào đó là các Mục 5.5 và 5.6 về hàm Euler $\varphi$, các Mục 10.1 đến 10.6 về độ lớn của các số nguyên tố, và Mục 12.3 về cây Markov.
- Từ N6: các Chương 1 đến 7, 10 và 13. Chúng cho các độ đo, độ đo Lebesgue trên đường thẳng, bổ đề Borel-Cantelli, định lý mật độ Lebesgue và số chiều Hausdorff. Chỉ Mục 3.2 và Chương 11 của cuốn sách này dùng chúng.
- Từ N5: các Chương 1 đến 6 và Mục 11.5. Nguyên lý cực đại và công thức tích phân Cauchy được dùng nhiều nhất.
- Từ A5: các Mục 1.4, 1.7, 2.7, 3.1 đến 3.3 và 6.1 đến 6.3, và Chương 11. Chúng cho các số đại số và các số siêu việt, các đa thức đối xứng, các số dựng được, các nhóm Galois, định lý Liouville và tính độc lập đại số.
- Từ N3: định lý Baire trong Chương 9, dùng cho Mục 3.2.

Bao đóng của cuốn sách này còn chứa A1 đến A4, A6, A7, F1, F3, G1, N1 và N2, cùng các cuốn của bậc phổ thông. Hãy làm bài kiểm tra @sec:t8-are-you-ready trước. Bài mất khoảng 60 phút. Mỗi đáp án nêu tên mục dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một câu hỏi về các số mà chương trả lời.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn sách trước mà chương dùng.
4. Các mục. Chúng có các định nghĩa, các định lý với chứng minh đầy đủ, và các ví dụ có lời giải với các con số. Một chứng minh dài bắt đầu bằng kế hoạch của nó bằng lời. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Thuật toán. Mỗi chương đưa ra các thuật toán với chương trình bằng ngôn ngữ Go. Ví dụ là phép rút gọn một cơ sở của dàn, cây các nghiệm của phương trình Markov, và lời giải trọn vẹn của một phương trình bậc ba. Các chương trình nằm trong thư mục `examples/T8` của mã nguồn cuốn sách, với các phép kiểm thử kiểm tra các con số của chúng.
6. Lean. Lean là một chương trình máy tính kiểm tra mọi bước của một chứng minh. Thư viện Mathlib của nó có định lý Dirichlet cho một số, các phân số hội tụ, các số Liouville, bổ đề Siegel cho các số nguyên và độ cao của các số đại số. Ta không tìm thấy trong đó chứng minh nào rằng $e$ hay $\pi$ siêu việt, và không tìm thấy định lý nào của Thue, Roth, Baker hay Schmidt. Vì vậy phần lớn các định lý của cuốn sách này vẫn chờ một chứng minh trong Mathlib. Mỗi chương có một bài tập bằng Lean. F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, với đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, chúng đi đến đâu trong toán học sau này, và các sách khác.
9. Một bản tóm tắt.
10. Bài tập trên một thang bốn bậc. Một sao (★) là một áp dụng trực tiếp của một mục. Hai sao (★★) cần chọn một phương pháp hay dùng hai mục cùng nhau. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, nhiều bài lấy từ các bài báo gốc. Mọi bài tập đều có lời giải hoặc gợi ý ở cuối chương của nó.

Một vài định lý được phát biểu mà không chứng minh, vì chứng minh của chúng cần cả một cuốn sách riêng. Hai trong số đó là cận tường minh của Matveev cho các tổng lôgarit, và định lý không gian con cho nhiều hơn ba biến. Văn bản đánh dấu từng định lý đó bằng từ “được phát biểu” và nêu nguồn của nó. Không kết quả nào có chứng minh đầy đủ dựa vào một định lý như vậy. Một vài kết quả có dựa vào một định lý như vậy, chẳng hạn lời giải của phương trình bậc ba trong Mục 10.3. Mỗi kết quả đó nêu tên định lý được phát biểu ngay trong những từ đầu tiên.

Các Chương 1, 2 và 11 kết thúc bằng một mục có tên bắt đầu bằng “Liên kết”. Mục đó cho thấy chỗ chương gặp G12 Nhóm Lie, N16 Lý thuyết ergodic và X8 Động lực học thuần nhất. Không mục nào về sau của cuốn sách này dùng một mục Liên kết.

## Cách đọc

Chứng minh là nội dung chính của cuốn sách này. Nhiều chứng minh có cùng bốn bước, và Mục 3.4 đặt tên cho chúng.

1. Xây dựng một hàm hay một đa thức từ các số trong định lý.
2. Chứng minh rằng giá trị của nó tại một điểm nào đó rất nhỏ.
3. Chứng minh rằng giá trị này khác không.
4. Chứng minh rằng một giá trị loại này, nếu khác không, thì không thể nhỏ đến vậy.

Trước khi đọc một chứng minh dài, hãy tìm bốn bước này trong kế hoạch của nó. Bước thứ ba trông nhỏ, và nó thường là bước khó nhất. Chứng minh của định lý Roth được tìm ra khi bước này được giải cho các đa thức nhiều biến.

Với mỗi định lý hữu hạn, hãy hỏi xem nó có hữu hiệu không. Từ này có một nghĩa trong cuốn sách này: chứng minh cho một số mà bạn có thể tính từ dữ kiện và số đó chặn mọi nghiệm. Các định lý của Thue và của Roth không hữu hiệu. Chứng minh của chúng cho thấy danh sách các nghiệm có kết thúc, và không nói kết thúc ở đâu. Các cận của lý thuyết Baker là hữu hiệu. Văn bản nói rõ điều này với mỗi định lý hữu hạn.

Hãy xem một hằng số phụ thuộc vào gì. Cuốn sách viết $c(\alpha, \varepsilon)$ cho một hằng số chỉ phụ thuộc vào $\alpha$ và $\varepsilon$. Chữ $c$ có thể chỉ một số khác trong mỗi định lý.

Có năm số trở lại trong nhiều chương. Hãy thử mỗi định lý mới trên chúng.

- Tỉ số vàng $\frac{1 + \sqrt{5}}{2}$, số mà các phân số xấp xỉ kém nhất.
- $\sqrt[3]{2}$, một số đại số bậc 3. Không ai biết các thương riêng của nó có bị chặn không.
- $e$, số có liên phân số theo một quy luật đơn giản.
- $\pi$, số có liên phân số mà người ta chưa biết quy luật nào.
- $\frac{\log 2}{\log 3}$, số nói các lũy thừa của 2 đến gần các lũy thừa của 3 tới mức nào.

## Ký hiệu

Khoảng cách từ một số thực $x$ đến số nguyên gần nhất là $\lVert x \rVert$, nên $\lVert 3.8 \rVert = 0.2$. Một chuẩn trên $\mathbb{R}^n$ có một vạch ở mỗi bên và một chỉ số, như $\lvert x \rvert_\infty$ cho giá trị tuyệt đối lớn nhất của các tọa độ. Một phân số $p/q$ có $q \ge 1$, và $p_n/q_n$ là một phân số hội tụ, với các thương riêng $a_n$, như trong T1.

Có hai cách đo một sự xấp xỉ, bằng $\left| \xi - \frac{p}{q} \right|$ và bằng $\lVert q\xi \rVert$. Số thứ hai bằng $q$ lần số thứ nhất với $p$ tốt nhất, nên các số mũ của chúng khác nhau 1. Các sách chọn khác nhau. Trong cuốn sách này, số mũ vô tỉ của một số thuộc về cách thứ nhất, và định lý Roth có số mũ 2. Các số mũ của các hệ trong Mục 1.2 thuộc về cách thứ hai.

Các số $\alpha$, $\beta$ và $\gamma$ là số đại số, trừ trong các Chương 1, 2 và 11, nơi chúng là số thực. Các số $\xi$ và $\theta$ là số thực, không có giả thiết nào khác. Một dàn là $\Lambda$, và $\lambda_1 \le \cdots \le \lambda_n$ là các cực tiểu liên tiếp của nó. Trong Chương 6, chữ $\Lambda$ là một tổng các lôgarit.

Một trường số là $K$, và vành các số nguyên của nó là $\mathcal{O}_K$. Một chỗ của $K$ là $v$, với giá trị tuyệt đối $\lvert x \rvert_v$, luôn có chỉ số của nó. Tập $S$ là một tập hữu hạn các chỗ chứa mọi chỗ vô hạn. Trong T2, tập $S$ chỉ có các nguyên tố, và nhóm các phần tử S-khả nghịch vẫn là nhóm đó. Độ cao lôgarit của một số đại số là $h(\alpha)$, và $H(P)$ là giá trị tuyệt đối lớn nhất của các hệ số của đa thức $P$. Một lôgarit là lôgarit tự nhiên nếu văn bản không nêu cơ số khác. Độ đo Lebesgue của một tập số thực $E$ là $\operatorname{leb}(E)$. Một tham chiếu như “T2, Mục 7.7” chỉ đến một mục của T2.

## Bốn phần

Phần I, các Chương 1 và 2, nói về phân số và dàn. Chương 1 xấp xỉ nhiều số cùng một lúc. Nó tìm xem có bao nhiêu điểm độc lập của một dàn nằm trong một vật lồi, và chứng minh định lý Kronecker về các bội của một điểm modulo 1. Chương 2 trở lại với một số và liên phân số của nó. Nó đo xem một số có thể được xấp xỉ tốt đến mức nào, tìm các số được xấp xỉ kém nhất, và chứng minh quy luật trong liên phân số của $e$.

Phần II, các Chương 3 đến 6, nói về các số siêu việt. Chương 3 chứng minh rằng $e$ và $\pi$ siêu việt. Chương 4 chứng minh rằng $e^\alpha$ siêu việt với mỗi số đại số $\alpha \neq 0$. Nó cũng chứng minh rằng các lũy thừa như vậy với các số mũ khác nhau không có hệ thức tuyến tính không tầm thường nào với hệ số đại số. Chương 5 giải bài toán thứ bảy của Hilbert, về các lũy thừa như $2^{\sqrt{2}}$. Chương 6 chứng minh định lý Baker về các lôgarit, và cho thấy một cận loại này tìm ra mọi nghiệm của một phương trình như thế nào.

Phần III, các Chương 7 đến 10, nói về các số đại số. Chương 7 chứng minh định lý Thue bằng một đa thức hai biến. Chương 8 dùng nhiều biến và chứng minh định lý Roth. Chương 9 đi từ một số đến nhiều số, với định lý không gian con Schmidt. Chương 10 nói về các phương trình: các phương trình Thue, và $x + y = 1$ trong các phần tử S-khả nghịch.

Phần IV, Chương 11, hỏi điều gì đúng với hầu mọi số. Nó chứng minh rằng các tập số được định nghĩa bằng sự xấp xỉ có độ đo bằng 0 hoặc có độ đo đầy đủ, quyết định xem trường hợp nào xảy ra trong nhiều tình huống, và tìm số chiều của một số tập có độ đo bằng 0.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn. Mỗi lộ trình chứa mọi mục mà các định nghĩa và chứng minh trong các mục của nó dùng, và chương trình của @fig:t8-chapter-graph kiểm tra điều này theo từng mục. Một số mục còn phát biểu một kết quả nằm ngoài lộ trình, hoặc nêu tên một kết quả để so sánh. Ở đó, phát biểu là đủ.

- Cột mốc: các Mục 5.2, 5.3, 7.1, 7.3 đến 7.7 và 8.1 đến 8.7.
- Siêu việt: các Mục 2.5 và 2.6, các Chương 3, 4 và 5, và các Mục 6.1 đến 6.5.
- Phương trình: các Mục 5.2, 5.3, 6.1, 6.2, 6.6, 6.7, 7.1 và 7.3 đến 7.7, và Chương 10.
- Hầu mọi số, cho độc giả của N6: các Mục 1.1 đến 1.3, 2.1, 2.2, 2.6 và 3.1 đến 3.3, và Chương 11.
- Lộ trình tới T21 Độ cao và giao bất thường: các Mục 1.1 đến 1.6, 5.2, 5.3, 6.1, 6.2, 6.6 và 6.7, và các Chương 7 đến 10.
- Lộ trình tới T22 Siêu việt và chu kỳ: các Mục 2.5 và 2.6, và các Chương 3 đến 6.
- Lộ trình tới X8 Động lực học thuần nhất: Chương 1, các Mục 2.1 đến 2.3, 2.6 và 3.1 đến 3.3, và Chương 11.
- Một khóa học một học kỳ: các Mục 1.1 đến 1.7, 2.1, 2.2, 2.5, 2.6 và 3.1 đến 3.6. Sau đó đọc các Mục 5.1 đến 5.7, 7.1 đến 7.7, 8.1 đến 8.8 và 11.1 đến 11.5.
