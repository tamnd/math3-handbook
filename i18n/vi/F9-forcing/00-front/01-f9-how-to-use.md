---
title: "Cách dùng cuốn sách này"
source: content/F9-forcing/00-front/01-f9-how-to-use.md
source_hash: "ec3c95df"
translator: agent
reviewed_by: ""
---

Một đường thẳng có bao nhiêu điểm? Nhiều hơn số các số tự nhiên, như Cantor đã chứng minh năm 1874. Bốn năm sau ông đề xuất bước tiếp theo: mỗi tập vô hạn các số thực hoặc là đếm được, hoặc lớn bằng cả đường thẳng. Đó là giả thuyết continuum, viết tắt là CH. Trong ngôn ngữ của các bản số, nó nói rằng $2^{\aleph_0} = \aleph_1$.

Không có chứng minh nào của CH từ các tiên đề của ZFC, và cũng không có chứng minh nào của phủ định của nó, trừ khi ZFC mâu thuẫn. Hai nửa của định lý này là cột mốc của cuốn sách. Năm 1938 Gödel dựng bên trong vũ trụ của các tập hợp một vũ trụ nhỏ hơn, $\mathbf{L}$, trong đó CH đúng. Năm 1963 Cohen tìm ra cách thêm các số thực mới vào một mô hình của lý thuyết tập hợp, nhiều đến mức CH sai trong mô hình lớn hơn. Phương pháp của ông có tên là forcing. Từ đó đến nay, nó đã cho thấy với hàng trăm câu hỏi khác rằng các tiên đề không trả lời được chúng.

Có thể thấy bước đầu tiên của phương pháp này trong một bảng nhỏ. Hãy lấy hai câu hỏi: “0 có thuộc tập đó không?” và “1 có thuộc tập đó không?” Một điều kiện là một danh sách các câu trả lời cho một số câu trong đó. Có 9 điều kiện: danh sách rỗng, 4 danh sách có một câu trả lời và 4 danh sách có hai câu trả lời. Một danh sách có hai câu trả lời xác định một trong 4 tập con của $\{0, 1\}$, và không có gì mới có thể xuất hiện từ đó. Bây giờ hãy đặt câu hỏi như vậy cho mỗi số tự nhiên, và để một điều kiện trả lời hữu hạn câu. Hãy lấy một mô hình đếm được của lý thuyết tập hợp. Ta có thể chọn các câu trả lời theo từng bước, sao cho tập thu được khác với mọi tập số tự nhiên có trong mô hình. Tập thu được là mới. Định lý Cohen thêm $\aleph_2$ tập như vậy cùng một lúc và chỉ ra rằng không bản số nào bị mất. @fig:f9-chapter-graph cho thấy mười hai chương của cuốn sách trong bốn phần và cách chúng phụ thuộc vào nhau.

::: figure fig:f9-chapter-graph {fig=f9-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này, với tên ngắn, trong các khung của bốn phần. Chương 6, được tô nền, chứa cột mốc. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Điều này cũng đúng với các chương mà từ đó có một đường đi theo các mũi tên tới nó. Hình chỉ vẽ các mũi tên mà không dãy mũi tên nào khác cho được. Một chương thường chỉ cần vài mục của một chương trước, và các lộ trình đọc dưới đây có tính đến điều này.
:::

## Vì sao nên đọc

Một chứng minh cho thấy một phát biểu suy ra được từ các tiên đề. Để chỉ ra rằng một phát biểu không suy ra được, ta cần một mô hình: một cấu trúc trong đó các tiên đề đúng và phát biểu ấy sai. Với các tiên đề của nhóm, việc này dễ, vì một bảng nhỏ có thể là một nhóm không giao hoán. Với các tiên đề của lý thuyết tập hợp thì khó, vì một mô hình phải chứa hình ảnh của toàn bộ toán học. Cuốn sách này cho bạn hai cách dựng những mô hình như vậy. Cách thứ nhất đi vào bên trong, tới các tập mà các công thức có thể mô tả. Cách thứ hai đi ra bên ngoài, tới một tập mà mô hình không có.

Các kết quả vươn xa ra ngoài lý thuyết tập hợp. Suslin đã hỏi liệu một danh sách ngắn các tính chất về thứ tự có xác định được đường thẳng thực hay không. Bài toán Whitehead hỏi liệu một lớp nhóm Abel nào đó có phải chỉ gồm các nhóm tự do hay không. Một nhà giải tích có thể hỏi liệu hợp của $\aleph_1$ tập có độ đo không có độ đo không hay không. Không câu hỏi nào trong số này có câu trả lời trong ZFC, và các tiên đề cùng các mô hình của cuốn sách này cho thấy vì sao. Phương pháp này cũng cho bạn biết khi nào có thể dừng lại: nếu một phát biểu đúng trong một mô hình và sai trong một mô hình khác, thì không có chứng minh nào từ ZFC, và việc tìm kiếm cần một tiên đề mới.

Khi học xong cuốn sách, bạn có thể:

- quyết định xem một khái niệm trong một mô hình có cùng nghĩa như trong toàn bộ vũ trụ hay không, và chứng minh điều đó;
- dựng $\mathbf{L}$, và suy ra tiên đề chọn cùng giả thuyết continuum suy rộng trong đó;
- chọn một poset forcing cho một mục đích đã cho, và tính toán với các tên và với quan hệ cưỡng bức;
- chứng minh rằng CH độc lập với ZFC, và tìm giá trị của $2^{\aleph_0}$ trong một mở rộng;
- chỉ ra rằng một poset bảo toàn các bản số, hoặc thấy nó làm sụp một bản số như thế nào;
- cho các bản số chính quy những lũy thừa mà định lý Easton cho phép;
- dùng tiên đề Martin mà không cần forcing, và chứng minh rằng tiên đề ấy phi mâu thuẫn;
- dựng một siêu lũy thừa của vũ trụ từ một bản số đo được, và chứng minh rằng $\mathbf{V}$ khác $\mathbf{L}$;
- nói những phát biểu nào về các số thực mà forcing không thể thay đổi, và chứng minh rằng các trò chơi mở là xác định, và các trò chơi giải tích cũng vậy nếu có một bản số đo được;
- nói định lý nào trong số này đã được máy kiểm tra, và ở dạng nào.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ nhất cao học đã học xong F2 Logic và F3 Lý thuyết tập hợp. Người lớn tự học ở nhà cũng dùng được sách, vì mỗi bài tập có lời giải hoặc gợi ý. F16 Bản số lớn và các mô hình trong, F17 Lý thuyết tập hợp mô tả và tổ hợp Borel, và G43 Tôpô lý thuyết tập hợp bắt đầu từ cuốn sách này.

Bạn cần những phần sau của các cuốn sách trước.

- Từ F3: số thứ tự và phép đệ quy ở Chương 3 và 4, cùng phép co Mostowski ở Mục 4.6. Bạn cũng cần các bản số ở Chương 6, tiên đề chọn ở Chương 7, và độ đồng cuối cùng định lý König ở Chương 8. Các tập club và bổ đề Fodor nằm ở Chương 9, còn các tầng $V_\alpha$ và nguyên lý phản chiếu nằm ở Chương 10. Chương 12 của cuốn sách này dùng các tập hợp của Lean từ Chương 11.
- Từ F2: đại số Boole ở Mục 2.3 đến 2.6, và định lý đầy đủ ở Chương 7. Bạn cũng cần siêu tích, cấu trúc con sơ cấp và định lý Löwenheim-Skolem đi xuống ở Mục 8.3 đến 8.5, và các định lý bất toàn ở Chương 11.
- Từ N3: định lý phạm trù Baire ở Chương 9, và các tập có độ đo không ở Mục 13.1.
- Từ G1: các không gian Ba Lan ở Mục 11.3.

Bạn không cần lý thuyết mô hình, lý thuyết topos hay lý thuyết độ đo. Cuốn sách chứng minh những gì nó dùng từ các môn đó. Hãy làm bài kiểm tra @sec:f9-are-you-ready trước. Bài này mất khoảng 60 phút. Mỗi đáp án nêu tên mục dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một câu hỏi với các con số. Thường đó là một trường hợp nhỏ mà bạn có thể kiểm tra bằng tay, như 16 tập của tầng $V_4$, một poset có 9 điều kiện hoặc một trò chơi có 5 nước đi. Chương giải thích câu trả lời.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn sách trước mà chương dùng đến.
4. Các mục. Một khái niệm tổng quát được gặp lần đầu qua một trường hợp hữu hạn. Sau đó là các định nghĩa, các định lý với chứng minh đầy đủ, và thêm ví dụ. Một chứng minh dài bắt đầu bằng kế hoạch của nó, nói bằng lời. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Thuật toán. Mỗi chương đưa ra các thuật toán cùng chương trình viết bằng ngôn ngữ Go. Ví dụ là phép thử các tiên đề trên các tập nhỏ, các tầng đầu tiên của $\mathbf{L}$, các phản xích của một poset hữu hạn và người thắng của một trò chơi hữu hạn. Các chương trình nằm trong thư mục `examples/F9` của mã nguồn cuốn sách, cùng các phép thử kiểm tra các số của chúng.
6. Lean. Lean là một chương trình máy tính kiểm tra từng bước của một chứng minh. Thư viện Mathlib của nó có số thứ tự, bản số, tập club, một mô hình của các tiên đề của lý thuyết tập hợp, và bổ đề Rasiowa-Sikorski về các bộ lọc generic. Nó không có vũ trụ xây dựng được, không có forcing và không có bản số đo được, nên nhiều định lý của cuốn sách này vẫn đang chờ một chứng minh hình thức ở đó. Mỗi chương có một bài tập trong Lean. F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6, và Chương 12 của cuốn sách này kể những gì đã được kiểm tra trong các hệ khác.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
9. Một bản tóm tắt.
10. Bài tập trên một chiếc thang bốn bậc. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, nhiều bài lấy từ các bài báo gốc. Mỗi bài tập có lời giải hoặc gợi ý ở cuối chương của nó.

Một vài định lý được phát biểu mà không chứng minh, vì chứng minh của chúng cần các bản số lớn hơn hoặc cần cả một cuốn sách riêng. Định lý Martin-Steel về các trò chơi xạ ảnh và cận của Shelah cho $2^{\aleph_\omega}$ là hai trong số đó. Văn bản đánh dấu từng định lý như vậy và nói nơi tìm chứng minh của nó, và không chứng minh nào của cuốn sách này dùng chúng.

Lý thuyết tập hợp tiến rất nhanh, và một số kết quả còn mới hơn cuốn sách này. Ở đây, một kết quả mới chỉ có dưới dạng bản thảo hoặc dưới dạng một kho mã được gọi là một tuyên bố. Văn bản cho ngày tháng và đường liên kết của nó, và nói rằng chưa có người phản biện nào kiểm tra nó. Không định lý nào của cuốn sách này là một tuyên bố như vậy, và không chứng minh nào dùng một tuyên bố như vậy.

## Cách đọc

Hãy luôn hỏi mình đang ở đâu. Một câu như “tập $x$ đếm được” có thể đúng ở nơi này và sai ở nơi khác. Trong cuốn sách này có ba nơi. Nơi thứ nhất là $\mathbf{V}$, vũ trụ của mọi tập hợp. Nơi thứ hai là một mô hình $M$, thường là một mô hình đếm được. Nơi thứ ba là mở rộng $M[G]$, có các tập của $M$ và thêm các tập mới. Ở mỗi bước văn bản nói nó đang làm việc ở nơi nào. Hãy làm như vậy trong ghi chép của bạn, và viết chữ $M$ hoặc $M[G]$ bên cạnh mỗi khẳng định về một mô hình.

Hai thói quen nữa cũng có ích.

Thứ nhất, hãy nhớ chiều của thứ tự. Trong cuốn sách này một điều kiện mạnh hơn là một điều kiện nhỏ hơn, nên $p \le q$ nói rằng $p$ trả lời mọi câu hỏi mà $q$ trả lời, và có thể nhiều hơn. Một số sách dùng chiều ngược lại.

Thứ hai, hãy hỏi một giả thiết có giá bao nhiêu. “Cho $M$ là một mô hình bắc cầu đếm được của ZFC” là một cách nói. Mục 1.7 nói câu ấy thay cho điều gì, và Mục 5.8 biến nó thành một chứng minh chỉ cần tính phi mâu thuẫn của ZFC. Một bản số đo được thì khác: ZFC không chứng minh rằng có một bản số như vậy, và mỗi định lý dùng nó đều nói rõ điều này.

Một vài đối tượng trở lại trong nhiều chương. Hãy thử mỗi định lý mới trên chúng.

- Tầng $V_4$ với 16 tập của nó, và tầng $V_{\omega + \omega}$.
- Tập $H(\kappa)$ gồm mọi tập được dựng từ ít hơn $\kappa$ tập.
- Các hàm bộ phận hữu hạn từ $\omega$ đến $\{0, 1\}$, vốn thêm một số thực mới, và các hàm tương tự với $\omega_2 \times \omega$ thay cho $\omega$.
- Các hàm bộ phận đếm được từ $\omega_1$ đến $\{0, 1\}$, vốn làm cho CH đúng.
- Bộ lọc của các tập club của $\omega_1$, và một siêu lọc chuẩn tắc trên một bản số đo được.

## Ký hiệu

Các chữ $\mathbf{V}$, $\mathbf{L}$ và $\mathbf{Ord}$ chỉ lớp mọi tập hợp, lớp các tập xây dựng được và lớp các số thứ tự. Các tập $V_\alpha$ và $L_\alpha$ là các tầng của hai phân cấp. Công thức $\varphi^M$ là công thức $\varphi$ với mọi lượng từ thu hẹp về $M$. Tập $H(\kappa)$ gồm các tập mà bao đóng bắc cầu có ít hơn $\kappa$ phần tử. Các bản số vô hạn là $\kappa$, $\lambda$, $\mu$ và $\theta$, còn $\mathfrak{c}$ là $2^{\aleph_0}$. Các chữ này giống như trong F3.

Các chữ $\mathbb{P}$ và $\mathbb{Q}$ chỉ các poset forcing, với các điều kiện $p$, $q$, $r$ và điều kiện lớn nhất $1$. Ký hiệu $p \perp q$ nói rằng $p$ và $q$ không tương thích. Tập $\operatorname{Fn}(I, J)$ gồm các hàm bộ phận hữu hạn từ $I$ đến $J$, và $\operatorname{Fn}(I, J, \kappa)$ gồm các hàm bộ phận có ít hơn $\kappa$ phần tử. Các chữ $G$ và $H$ chỉ các bộ lọc generic. Các chữ $\tau$ và $\sigma$ chỉ các tên, $\tau_G$ là giá trị của $\tau$, và $\check{x}$ là tên chính tắc của $x$. Mô hình $M[G]$ là mở rộng generic, và $p \Vdash \varphi$ nói rằng $p$ cưỡng bức $\varphi$. Ký hiệu $\lVert \varphi \rVert$ là giá trị Boole của $\varphi$.

Lớp $\operatorname{Ult}(\mathbf{V}, U)$ là siêu lũy thừa của vũ trụ theo một siêu lọc $U$, và $j$ là một phép nhúng sơ cấp với điểm tới hạn $\operatorname{crit}(j)$. Các chữ $\mathcal{N}$ và $\mathcal{C}$ chỉ các không gian $\omega^\omega$ và $2^\omega$. Trong Chương 11, $G(A)$ là trò chơi với tập thắng $A$.

Một số thực là một phần tử của $\omega^\omega$, của $2^\omega$ hoặc của $\mathcal{P}(\omega)$, và văn bản nói rõ là loại nào. Một định lý nêu tên lý thuyết của nó nếu lý thuyết đó không phải là ZFC. Một tham chiếu như “F3, Mục 8.2” chỉ tới một mục của F3.

## Bốn phần

Phần I, Chương 1 đến 3, nhìn vào bên trong vũ trụ. Chương 1 hỏi những câu nào giữ nguyên nghĩa của chúng trong một mô hình. Chương 2 dựng $\mathbf{L}$ từ các tập mà các công thức có thể mô tả. Chương 3 chứng minh rằng tiên đề chọn và giả thuyết continuum suy rộng đúng trong $\mathbf{L}$, và tìm thấy một đường thẳng Suslin ở đó.

Phần II, Chương 4 đến 6, dựng các mô hình lớn hơn. Chương 4 có các poset, các tập trù mật và các bộ lọc generic. Chương 5 định nghĩa các tên và chứng minh định lý forcing: mọi điều đúng trong mở rộng đều được một điều kiện cưỡng bức. Chương 6 chứng minh định lý Cohen, và cho một mô hình của các tiên đề không có tiên đề chọn.

Phần III, Chương 7 đến 9, điều khiển mở rộng. Chương 7 tìm các bản số được giữ lại. Chương 8 chứng minh định lý Easton, định lý nói $2^\kappa$ có thể là gì với các bản số chính quy $\kappa$. Chương 9 lặp lại forcing $\omega_2$ lần và được một mô hình của tiên đề Martin.

Phần IV, Chương 10 đến 12, nhìn những gì nằm ngoài ZFC và những gì nằm dưới nó. Chương 10 có các bản số đo được và định lý Scott, nói rằng $\mathbf{V} = \mathbf{L}$ sai nếu có một bản số như vậy. Chương 11 nghiên cứu các tập số thực mà ta có thể định nghĩa, và các trò chơi có độ dài vô hạn. Chương 12 kể máy tính đã kiểm tra tính độc lập của CH như thế nào.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn. Mỗi lộ trình chứa mọi mục mà các mục của nó dùng đến, và chương trình của @fig:f9-chapter-graph kiểm tra điều này theo từng mục.

- Lộ trình ngắn nhất tới cột mốc: Mục 1.1 đến 1.5, 1.7, 2.1 đến 2.6 và 3.1 đến 3.5. Tiếp theo là Mục 4.1 đến 4.4, 4.6, 4.7, 5.1 đến 5.6, 5.8 và 6.1 đến 6.4.
- Forcing không có $\mathbf{L}$: Mục 1.1 đến 1.5, 1.7, 4.1 đến 4.4, 4.6, 4.7 và 5.1 đến 5.8. Tiếp theo là Mục 6.1 đến 6.3 và 6.6. Hãy đọc thêm định lý thứ nhất của Mục 6.4, định lý này không cần $\mathbf{L}$.
- Lộ trình tới F16 Bản số lớn và các mô hình trong: Chương 1 đến 3, và Mục 4.1 đến 4.4, 4.6, 4.7 và 5.1 đến 5.8. Tiếp theo là Mục 6.1 đến 6.4, 6.6 và 10.1 đến 10.8.
- Lộ trình tới F17 Lý thuyết tập hợp mô tả và tổ hợp Borel: Mục 1.1 đến 1.5, 1.7, 1.8, 2.1 đến 2.6 và 3.1 đến 3.7. Tiếp theo là Mục 4.1 đến 4.4, 4.6, 4.7, 5.1 đến 5.8, 6.1 đến 6.6, 7.1 đến 7.6 và 7.8. Cuối cùng là Mục 9.1 đến 9.8 và 10.1 đến 10.3, và Chương 11.
- Lộ trình tới G43 Tôpô lý thuyết tập hợp: lộ trình tới F17, bỏ Chương 10 và 11 và thêm Mục 9.9.
- Máy tính: lộ trình ngắn nhất tới cột mốc, và Chương 12.
- Một khóa học một học kỳ: Mục 1.1 đến 1.7, 2.1 đến 2.6 và 3.1 đến 3.5, và Mục 4.1 đến 4.8, 5.1 đến 5.8 và 6.1 đến 6.8. Khóa học kết thúc bằng cột mốc và một mô hình không có tiên đề chọn.
