---
title: Cách dùng cuốn sách này
source: content/C4-optimization/00-front/01-c4-how-to-use.md
source_hash: "6e0357b4"
translator: agent
reviewed_by: ""
---

Một khẩu phần gồm hai loại thức ăn phải cho ít nhất $4$, $3$ và $6$ đơn vị của ba chất dinh dưỡng. Một đơn vị thức ăn thứ nhất có giá $3$ và cho $2$, $1$ và $1$ đơn vị các chất, còn một đơn vị thức ăn thứ hai có giá $2$ và cho $1$, $1$ và $3$ đơn vị. Khẩu phần rẻ nhất là $1$ đơn vị thức ăn thứ nhất và $2$ đơn vị thức ăn thứ hai, với giá $7$. Ba con số chứng minh rằng không có khẩu phần nào rẻ hơn. Cộng hai nhu cầu đầu, $2x + y \ge 4$ và $x + y \ge 3$, với các trọng số $1$, $1$ và $0$, ta được $3x + 2y \ge 7$: mọi khẩu phần đáp ứng các nhu cầu đều có giá ít nhất $7$. Chính ba số đó là giá của các chất dinh dưỡng. Số thứ ba bằng không, vì khẩu phần tốt nhất đã cho $7$ đơn vị chất thứ ba, nhiều hơn $6$ đơn vị cần có. Phương pháp hạ gradient với bước $1/10$ trên $f(x, y) = \tfrac12 (x^2 + 10 y^2)$ cần $52$ bước từ $(10, 1)$ để đưa $f$ xuống dưới $10^{-3}$. Đổi số $10$ thành $100$, và nó cần $653$ bước từ $(1, 1)$ để đưa $f$ xuống dưới $10^{-6}$. Phương pháp Newton cần một bước cho cả hai. Trên một hình lập phương bị ép dẹt trong $\mathbb{R}^3$, phương pháp đơn hình với quy tắc Dantzig đi qua cả $8$ đỉnh, với $7$ phép xoay, và trên cùng loại hình lập phương trong $\mathbb{R}^{10}$ nó thực hiện $1023$ phép xoay. Phương pháp gradient ngẫu nhiên với các bước $1, \tfrac12, \tfrac13, \dots$ cho trung bình của một dãy số, mỗi bước chỉ xem một số, cho sau $k$ bước đúng trung bình của $k$ số đầu tiên. Cuốn sách này giải thích từng sự kiện đó. Nó trình bày lý thuyết về tập lồi và hàm lồi, các điều kiện mà một điểm cực tiểu phải thỏa mãn, và lý thuyết đối ngẫu, rồi đến các phương pháp tìm điểm cực tiểu trong thực hành, cùng chứng minh tốc độ của chúng. Cột mốc của cuốn sách là định lý đối ngẫu mạnh cho các bài toán lồi. Giả sử mọi ràng buộc của một bài toán lồi đều có thể được thỏa mãn với khoảng dư, đó là điều kiện Slater. Khi đó bài toán và bài toán đối ngẫu của nó có cùng giá trị tối ưu, và các điều kiện Karush, Kuhn và Tucker đúng tại mọi nghiệm. @fig:c4-chapter-graph vẽ năm phần của cuốn sách và sự phụ thuộc giữa chúng.

::: figure fig:c4-chapter-graph {fig=c4-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này trong năm phần, với tên rút gọn. Mọi phần đều dùng Phần I, nên Phần I được vẽ thành một dải nằm dưới các phần khác. Một mũi tên từ một phần đến một phần khác nói rằng một chương của phần thứ hai dùng một chương của phần thứ nhất. Phần IV và Phần V đều dùng cả Phần II và Phần III.
:::

## Vì sao nên đọc

N2 Giải tích nhiều biến tìm các điểm cực trị của một hàm bằng gradient và ma trận Hesse của nó. Nó chứng minh định lý Lagrange về cực trị có ràng buộc, và nêu tên các điều kiện Karush, Kuhn và Tucker cho các ràng buộc dạng bất đẳng thức. Nó cũng định nghĩa hàm lồi trên $\mathbb{R}^n$ và viết một phiên bản đầu tiên của phương pháp hạ gradient. N3 Giải tích thực chứng minh nguyên lý ánh xạ co và định lý Kantorovich về phương pháp Newton. A2 Đại số tuyến tính nâng cao xây dựng không gian đối ngẫu và chứng minh định lý phổ, định lý cho biết một dạng toàn phương cong như thế nào. Cuốn sách này biến các công cụ đó thành một lý thuyết về tối ưu hóa và các phương pháp của nó. Nó hỏi khi nào một điểm cực tiểu tồn tại, làm sao nhận ra nó, làm sao chứng minh một điểm là tối ưu, và làm sao tìm điểm đó bằng máy tính.

Các bài toán đến từ nhiều nơi. Khớp một đường thẳng với dữ liệu theo bình phương tối thiểu là tìm cực tiểu của một hàm bậc hai lồi. Một khẩu phần, một kế hoạch vận chuyển hay một chiến lược trong một trò chơi là nghiệm của một bài toán quy hoạch tuyến tính. Lasso khớp một mô hình với ít hệ số khác không bằng tổng của một hàm lồi trơn và một hàm lồi không trơn. Việc huấn luyện một mô hình trên hàng triệu ví dụ là tìm cực tiểu của một tổng hàng triệu số hạng, và phương pháp làm việc đó mỗi lần chỉ xem vài số hạng. Cuốn sách xử lý các bài toán này bằng ba ý tưởng. Tính lồi biến một cực tiểu địa phương thành một cực tiểu toàn cục. Đối ngẫu cho một cận dưới và một bằng chứng của tính tối ưu. Tốc độ hội tụ cho biết một phương pháp cần bao nhiêu bước.

Khi học xong cuốn sách, bạn có thể:

- chứng minh một tập hay một hàm là lồi, bằng định nghĩa, bằng các phép toán giữ tính lồi, hoặc bằng ma trận Hesse;
- tách một điểm khỏi một tập lồi đóng, và chứng minh bổ đề Farkas và các định lý luân phiên của Gordan và Motzkin;
- viết các điều kiện KKT của một bài toán, kiểm tra một điều kiện chính quy của ràng buộc, và giải các bài toán nhỏ bằng tay từ các điều kiện đó, với một phép kiểm tra cấp hai;
- lập bài toán đối ngẫu Lagrange của một bài toán, chứng minh đối ngẫu yếu, chứng minh đối ngẫu mạnh dưới điều kiện Slater, và đọc các nhân tử như các giá;
- viết một bài toán quy hoạch tuyến tính ở dạng chuẩn, chạy phương pháp đơn hình bằng bảng trên các bài toán nhỏ, và tránh vòng lặp bằng quy tắc Bland;
- tìm một nghiệm cơ sở chấp nhận được đầu tiên, và đọc nghiệm đối ngẫu từ bảng cuối cùng;
- chứng minh tốc độ của phương pháp hạ gradient, $O(1/k)$ cho các hàm lồi $L$-trơn và $(1 - \mu/L)^k$ cho các hàm lồi mạnh, và chọn độ dài bước bằng phép lùi;
- chứng minh tốc độ $O(1/k^2)$ của phương pháp Nesterov và cận dưới cho thấy không có phương pháp cấp một nào vượt được nó trên mọi bài toán;
- chứng minh sự hội tụ bậc hai địa phương của phương pháp Newton cho bài toán cực tiểu, chạy BFGS và L-BFGS, và giải thích các điều kiện Wolfe;
- đi theo đường trung tâm của một bài toán quy hoạch tuyến tính bằng một phương pháp hàm chắn, và giải thích vì sao số bước Newton tăng như $\sqrt{m} \log(1/\varepsilon)$;
- tính các toán tử gần kề, chạy ISTA và FISTA trên lasso, và chạy ADMM trên một bài toán tách được;
- chạy phương pháp hạ gradient ngẫu nhiên trên một tổng hữu hạn, chọn các độ dài bước của nó, và chứng minh tốc độ của nó theo kỳ vọng, có và không có giảm phương sai;
- nói điều gì có thể và không thể bảo đảm khi không có tính lồi: hội tụ đến các điểm dừng, điều kiện Polyak-Łojasiewicz, thoát khỏi các điểm yên ngựa chặt, và độ khó của việc quyết định một điểm có là cực tiểu địa phương hay không.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ ba đại học đã học xong N2 Giải tích nhiều biến, N3 Giải tích thực và A2 Đại số tuyến tính nâng cao, và do đó N1 Giải tích, A1 Đại số tuyến tính và F1 Chứng minh. Nó cũng dành cho các kỹ sư, nhà kinh tế, nhà khoa học và lập trình viên gọi một bộ giải cho quy hoạch tuyến tính hay huấn luyện một mô hình bằng một thư viện. Họ có thể học được bộ giải tính gì, câu trả lời của nó bảo đảm điều gì, và vì sao một phương pháp nhanh trên bài toán này và chậm trên bài toán khác. C5 Phân tích dữ liệu, C7 Tối ưu tổ hợp, C17 Giải tích lồi, C21 Lý thuyết trò chơi, C22 Toán tài chính và C24 Lý thuyết điều khiển bắt đầu từ cuốn sách này.

Bạn cần N2, N3 và A2, và qua chúng là N1, A1 và F1. Cuốn sách dùng một số chương của chúng nhiều nhất. Từ N2 nó dùng Chương 1 về chuẩn và siêu phẳng, Chương 2 về tập compact và giá trị cực trị, và các Chương 4 đến 6 về đạo hàm, ma trận Hesse và công thức Taylor. Nó cũng dùng Chương 7 của N2 về cực trị và hàm lồi, và Chương 9 về nhân tử Lagrange. Từ N3 nó dùng các Chương 3 và 4 về tính đầy đủ và tính compact, Chương 5 về ánh xạ Lipschitz, và Chương 8 về ánh xạ co. Từ A1 nó dùng Chương 2 về phép khử, các Chương 10 và 11 về phép chiếu và bình phương tối thiểu, và các Chương 12 và 13 về ma trận xác định dương và phân tích giá trị kỳ dị. Từ A2 nó dùng Chương 3 về đối ngẫu, Chương 9 về định lý phổ, và Chương 13 về chuẩn của ma trận. Nhiều bạn đọc cũng đã đọc C1 Giải tích số, cuốn trình bày phương pháp Newton cho hệ và phương pháp gradient liên hợp, hoặc đọc C3 Đại số tuyến tính số cùng lúc. Cuốn sách này không cần chúng, nhưng nó nói chỗ chúng gặp nhau. Hãy làm bài kiểm tra @sec:c4-are-you-ready trước. Bài mất khoảng 45 phút. Mỗi đáp án nêu mục dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một bài toán mà chương giải.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn trước mà chương dùng.
4. Các mục. Mỗi mục bắt đầu bằng một bài toán hai biến mà bạn có thể giải bằng tay và vẽ ra. Vài bài toán như nhau trở lại trong mọi chương. Đó là hàm bậc hai $\tfrac12 (x^2 + \kappa y^2)$ với $\kappa = 10$ và $\kappa = 100$, bài toán khẩu phần ở trên, và hình tròn $x^2 + y^2 \le 1$ bị cắt bởi đường thẳng $x + y \ge 1$. Bài thứ tư là hàm Rosenbrock $(1 - x)^2 + 100 (y - x^2)^2$, có điểm cực tiểu nằm ở đáy một thung lũng cong và dài. Sau đó mục trình bày các định nghĩa, thuật toán, định lý với chứng minh đầy đủ, và thêm ví dụ. Một chứng minh dài bắt đầu bằng kế hoạch của nó theo các bước đánh số. Một hộp có tên "Cạm bẫy" nêu một lỗi dễ mắc.
5. Thuật toán. Mỗi thuật toán được viết bằng mã giả và thành một chương trình trong ngôn ngữ Go. Các chương trình nằm trong thư mục `examples/C4` của mã nguồn cuốn sách, trong module `github.com/tamnd/math3-handbook/examples`. Mỗi gói có các phép kiểm thử so các chương trình với tốc độ của các định lý. Chúng cũng kiểm tra các đáp số mà bạn có thể tìm bằng tay, như khẩu phần rẻ nhất $(1, 2)$ và các giá $1$, $1$ và $0$ của nó. Mọi con số trong văn bản của một chương đều đến từ các chương trình này hoặc là chính xác và được một phép kiểm thử kiểm tra. Các chương trình chỉ dùng thư viện chuẩn của Go, nên bạn không cần gì khác để chạy chúng.
6. "Tự kiểm tra" ở cuối mỗi mục: các câu hỏi ngắn, với đáp án ở cuối chương.
7. Ghi chú: lịch sử của các ý tưởng, chúng đi đến đâu trong toán học sau này và trong phần mềm, và các sách khác.
8. Một bản tóm tắt.
9. Bài tập trên một thang bốn bậc. Một sao (★) là một áp dụng trực tiếp của một mục. Hai sao (★★) cần chọn một phương pháp hay dùng hai mục cùng nhau. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, một số lấy từ các bài báo nghiên cứu và các sách kinh điển. Các bài đánh dấu (Tính toán) yêu cầu bạn chạy một chương trình của chương, sửa nó, và giải thích điều bạn thấy. Mọi bài tập đều có lời giải hoặc gợi ý ở cuối chương của nó.

Cuốn sách này không có hộp chứa mã Lean. Một số định lý của nó cũng được chứng minh trong Lean, một chương trình máy tính kiểm tra mọi bước của một chứng minh, trong thư viện Lean của bộ sách, và mỗi chương có một bài tập bằng Lean. F1, Chương 12 dạy cách đọc Lean. Thư viện Lean Mathlib có tập lồi và hàm lồi, bao lồi với các định lý Carathéodory, Radon và Helly, và điểm cực biên. Nó cũng có các định lý tách ở dạng Hahn và Banach, một dạng của bổ đề Farkas cho nón, hàm lồi mạnh và gradient. Nó không có định lý Karush, Kuhn và Tucker và không có đối ngẫu của quy hoạch tuyến tính. Nó không có thuật toán như phương pháp đơn hình hay phương pháp hạ gradient, nên các định lý về tốc độ của chúng chưa có chứng minh Lean.

## Cách đọc

Trước hết hãy giải bài toán hai biến bằng tay, và vẽ nó. Phần lớn các bài toán của cuốn sách có thể vẽ trong mặt phẳng: tập chấp nhận được, các đường mức của hàm mục tiêu, và điểm mà một đường mức chạm tập đó lần cuối. Các điều kiện tối ưu nói bằng ký hiệu điều mà hình vẽ cho thấy, và bài toán đối ngẫu cho một con số mà bạn có thể đối chiếu với hình vẽ. Trước khi đọc một chứng minh, hãy chạy phương pháp trên ví dụ nhỏ của mục và theo dõi các con số. Sau khi đọc một chứng minh, hãy gấp sách lại và viết lại chứng minh bằng lời của chính bạn.

Sau đó hãy chạy chương trình Go của chương, và đọc tốc độ từ đồ thị của nó. Mỗi tốc độ hội tụ trong cuốn sách được phát biểu hai lần: dưới dạng một bất đẳng thức, và dưới dạng đồ thị của $\log(f(x_k) - f^*)$ hoặc $\log \lVert x_k - x^* \rVert$ theo bước $k$, với độ dốc mà định lý dự đoán được vẽ bên cạnh. Một đường thẳng đi xuống là hội tụ tuyến tính, và độ dốc của nó là tốc độ. Một đường cong đi xuống ngày càng dốc là hội tụ trên tuyến tính, và với sự hội tụ bậc hai của phương pháp Newton, số chữ số đúng tăng gấp đôi sau mỗi bước. Một đường cong thoải dần là hội tụ dưới tuyến tính, như $O(1/k)$. Các chứng minh tốc độ trong các Chương 6, 7, 10 và 11 theo một khuôn mẫu: một bất đẳng thức cho một bước, rồi một tổng theo các bước. Học khuôn mẫu đó một lần, và mỗi chứng minh về sau là một biến thể của nó.

## Ký hiệu

Cuốn sách viết các bài toán ở dạng "cực tiểu hóa $f(x)$ với điều kiện $x \in C$" hoặc với các ràng buộc $g_i(x) \le 0$ và $h_j(x) = 0$. $p^*$ là giá trị tối ưu của một bài toán, $d^*$ là giá trị tối ưu của bài toán đối ngẫu của nó, và $f^*$ là giá trị nhỏ nhất của $f$ khi không có ràng buộc. $x^*$ là một nghiệm, còn $\lambda^*$ và $\nu^*$ là các nhân tử tối ưu. $\nabla f$ là gradient và $\nabla^2 f$ là ma trận Hesse, như trong N2. $\partial f(x)$ là dưới vi phân của một hàm lồi tại $x$, tập các dưới gradient của nó. $f^*(y)$ là liên hợp lồi của $f$. Ký hiệu này có đối số, nhờ đó phân biệt được nó với giá trị tối ưu $f^*$. $\operatorname{dom} f$ là tập nơi $f$ hữu hạn, và $\operatorname{epi} f$ là trên đồ thị, tập các điểm nằm trên hoặc phía trên đồ thị. $L$ là hằng số trơn, hằng số Lipschitz của $\nabla f$, và $\mu$ là hằng số lồi mạnh. $\kappa = L/\mu$ là số điều kiện của $f$, mà với một hàm bậc hai $\tfrac12 x^{\mathsf{T}} A x$ là số điều kiện $\kappa_2(A)$ của A1. $A \succeq B$ nghĩa là $A - B$ nửa xác định dương, và $A \succ B$ nghĩa là nó xác định dương. $\operatorname{prox}_{\lambda f}$ là toán tử gần kề của $f$ với tham số $\lambda$, và $P_C$ là phép chiếu lên một tập lồi đóng $C$. Một bài toán quy hoạch tuyến tính ở dạng chuẩn là "cực tiểu hóa $c^{\mathsf{T}} x$ với điều kiện $Ax = b$ và $x \ge 0$", trong đó một bất đẳng thức giữa các vectơ đúng theo từng thành phần, còn $B$ và $N$ là các tập cột cơ sở và cột không cơ sở.

Một số chữ cái có nghĩa trong cuốn sách này khác với nghĩa của chúng trong các cuốn khác của bộ sách. $L$ là hằng số trơn, và hàm Lagrange là $\mathcal{L}(x, \lambda, \nu)$. Dấu sao trên một hàm có đối số, như $f^*(y)$, là hàm liên hợp lồi chứ không phải toán tử liên hợp (adjoint). Các vectơ viết bằng chữ thường và không in đậm, và $\langle x, y \rangle = x^{\mathsf{T}} y$ là tích trong của $\mathbb{R}^n$. $\lVert x \rVert$ là chuẩn Euclid trừ khi một chỉ số dưới nói khác. $\log$ là lôgarit tự nhiên. Mã giả đánh chỉ số mảng từ 1, còn các chương trình Go đánh chỉ số từ 0. Một tham chiếu như "N2, Mục 9.5" chỉ đến một mục của N2.

## Năm phần

Phần I, gồm Chương 1 và 2, cho hình học của cuốn sách. Chương 1 bàn về tập lồi: bao, nón, phép chiếu lên một tập lồi đóng, các định lý tách các tập lồi bằng siêu phẳng, bổ đề Farkas, và các đỉnh của tập đa diện. Chương 2 bàn về hàm lồi: trên đồ thị của chúng, các phép toán giữ tính lồi, tính lồi mạnh và tính trơn, dưới gradient cho các hàm có góc, và liên hợp lồi. Phần II, gồm các Chương 3 đến 5, hỏi một nghiệm trông như thế nào. Chương 3 chứng minh các điều kiện Karush, Kuhn và Tucker, cấp một và cấp hai, và Chương 4 xây dựng bài toán đối ngẫu và chứng minh đối ngẫu mạnh, cột mốc của cuốn sách. Chương 5 áp dụng cả hai vào quy hoạch tuyến tính và trình bày phương pháp đơn hình. Phần III, gồm các Chương 6 đến 8, cho các phương pháp cho bài toán trơn không có ràng buộc. Đó là phương pháp hạ gradient với các tốc độ của nó, phép tăng tốc Nesterov với cận dưới làm nó tối ưu, và các phương pháp Newton và BFGS. Phần IV, gồm Chương 9 và 10, đưa các ràng buộc và các góc trở lại. Chương 9 trình bày các phương pháp phạt, hàm chắn và điểm trong, và Chương 10 các phương pháp gần kề cho bài toán không trơn, từ phương pháp dưới gradient đến FISTA và ADMM. Phần V, gồm Chương 11 và 12, chuyển sang các bài toán của dữ liệu. Chương 11 trình bày các phương pháp gradient ngẫu nhiên cho tổng của nhiều số hạng, và Chương 12 nói điều gì có thể chứng minh khi hàm không lồi.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn, và mỗi lộ trình dẫn đến một nhóm các cuốn sách sau.

- Phần lõi, cho mọi bạn đọc: các Chương 1 đến 4 và 6.
- Quy hoạch tuyến tính, và lộ trình đến C7 Tối ưu tổ hợp: các Chương 1 đến 5, rồi các Mục 9.5 và 12.5. Mục 9.5 trình bày các phương pháp điểm trong cho quy hoạch tuyến tính, với phương pháp Newton của N2, Mục 8.7, và Mục 12.5 bàn về các bài toán khó.
- Các phương pháp trơn: phần lõi, rồi các Chương 7 và 8.
- Lộ trình đến C5 Phân tích dữ liệu và C12 Toán học của học máy: phần lõi, rồi các Chương 7, 10 và 11, và các Mục 12.1 đến 12.3 và 12.6.
- Lộ trình đến C17 Giải tích lồi: phần lõi, rồi Chương 10 và các Mục 12.1 đến 12.3.
- Một khóa học một học kỳ: các Chương 1 đến 6, 8 và 9.
