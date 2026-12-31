---
title: Cách dùng cuốn sách này
source: content/N2-multivariable-calculus/00-front/01-n2-how-to-use.md
source_hash: "aad93a14"
translator: agent
reviewed_by: ""
---

Quả cầu đơn vị có thể tích 2 trên đường thẳng, $\pi$ trong mặt phẳng và $\frac43 \pi$ trong không gian. Trong $\mathbb{R}^5$ thể tích của nó khoảng $5.264$, và từ đó trở đi nó giảm: trong $\mathbb{R}^{20}$ nó khoảng $0.0258$. Một khối đa diện gồm $256$ tam giác có mọi đỉnh nằm trên một mặt trụ bán kính 1 và chiều cao 1 có diện tích $9.65$, nhưng mặt trụ có diện tích $2\pi \approx 6.28$. Với nhiều tam giác hơn cùng loại, diện tích tăng không bị chặn. Phương pháp Newton tìm một điểm tại đó đường tròn $x^2 + y^2 = 4$ cắt hyperbol $xy = 1$. Từ điểm xuất phát $(2, 1)$ các sai số của nó khoảng $0.49$, $0.070$, $0.0018$, $1.5 \cdot 10^{-6}$ và $1.1 \cdot 10^{-12}$, nên số chữ số đúng gần như tăng gấp đôi sau mỗi bước. Phương pháp hạ gradient với tìm kiếm quay lui cần khoảng $6400$ bước trên hàm Rosenbrock từ $(-1.2, 1)$ trước khi độ dài của gradient xuống dưới $10^{-4}$. Hàm $xy(x^2 - y^2)/(x^2 + y^2)$ có hai đạo hàm riêng hỗn hợp tại gốc tọa độ, $-1$ và $1$, mỗi giá trị cho một thứ tự. Trường $(-y, x)/(x^2 + y^2)$ qua được phép thử $\partial P / \partial y = \partial Q / \partial x$ tại mỗi điểm của mặt phẳng bỏ đi gốc tọa độ. Tích phân đường của nó quanh đường tròn đơn vị bằng $2\pi$ chứ không bằng 0, nên nó không là gradient của một hàm trên tập đó. Cuốn sách này giải thích từng sự kiện trên. Nó đưa giải tích của N1 Giải tích tới các hàm nhiều biến, với giới hạn, đạo hàm, cực trị, tích phân và các định lý tích phân của giải tích vectơ. Cột mốc của nó là các định lý Green, Stokes và Gauss, cùng định lý đổi biến đứng sau chúng, ở Chương 11, 13 và 15. Mục 16.6 viết chúng thành một định lý, định lý Stokes cho các hình lập phương. Trong ngôn ngữ của dạng vi phân, định lý này nói rằng $\int_c d\omega = \int_{\partial c} \omega$ với mỗi ảnh trơn $c$ của một hình lập phương. Với các tập như vậy, một công thức này chứa định lý gradient, định lý Green và các định lý của Stokes và Gauss. @fig:n2-chapter-graph cho thấy bốn phần của cuốn sách và cách chúng phụ thuộc vào nhau.

::: figure fig:n2-chapter-graph {fig=n2-front-chapter-graph width=0.95}
Mười sáu chương của cuốn sách này trong bốn phần. Mọi phần đều dùng Phần I, nên Phần I được vẽ thành một dải nằm dưới các phần khác. Mọi phần sau Phần I đều được Phần IV dùng, nên Phần IV được vẽ thành một dải nằm trên Phần II và Phần III. Một mũi tên từ một phần tới một phần khác nói rằng một chương của phần thứ hai dùng một chương của phần thứ nhất. Mỗi chương chỉ dùng các chương đứng trước nó.
:::

## Vì sao nên đọc

Một hàm nhiều biến là trường hợp bình thường trong khoa học và trong kỹ thuật. Nhiệt độ trong một căn phòng phụ thuộc vào ba tọa độ, giá thành của một sản phẩm phụ thuộc vào giá của các bộ phận của nó, và sai số của một mô hình phụ thuộc vào mọi tham số của nó. Các lực của vật lý là các trường vectơ, và các định luật Gauss và bảo toàn khối lượng là các phát biểu về tích phân trên các mặt và các khối. Cuốn sách này đưa ra các công cụ mà những câu hỏi này cần, với chứng minh. Nó hỏi đạo hàm của một ánh xạ từ $\mathbb{R}^n$ vào $\mathbb{R}^m$ là gì, và khi nào nó tồn tại. Nó hỏi cách tìm các giá trị cực trị của một hàm, có và không có ràng buộc, và khi nào một phương trình xác định một biến như một hàm của các biến còn lại. Sau đó nó hỏi cách lấy tích phân trên một miền của mặt phẳng hay của không gian, và cách đổi biến trong một tích phân như vậy. Phần cuối liên hệ một tích phân trên một miền với một tích phân trên biên của nó.

Trong cuốn sách này, đạo hàm của một ánh xạ tại một điểm là một ánh xạ tuyến tính, xấp xỉ tuyến tính tốt nhất cho độ thay đổi của ánh xạ gần điểm đó. Đây là ý tưởng của N1, Mục 7.2, với một ma trận thay cho một số, và đó là lý do cần đến đại số tuyến tính của A1. Quy tắc dây chuyền trở thành một tích ma trận, đạo hàm cấp hai trở thành một ma trận đối xứng, và phép đổi biến cần một định thức. Cuốn sách nói rõ nó chứng minh những gì. Nó chứng minh định lý Fubini trên một hộp, định lý đổi biến, và định lý Green cho các miền cắt được thành các mảnh sơ cấp. Nó chứng minh định lý Stokes cho một mặt cho bởi một ánh xạ trên một hình chữ nhật, và định lý Gauss cho một hình hộp và cho các khối sơ cấp. Các dạng tổng quát của các định lý Green, Stokes và Gauss được phát biểu cùng các giả thiết của chúng. G4 Đa tạp chứng minh chúng khi trường và biên đều trơn, không có cạnh hay góc. Định lý đường cong Jordan được phát biểu mà không chứng minh.

Khi đọc xong cuốn sách, bạn có thể:

- làm việc với chuẩn Euclid, chuẩn max và chuẩn 1 trên $\mathbb{R}^n$, và với chuẩn toán tử của một ánh xạ tuyến tính;
- quyết định một tập là mở, đóng, compact hay liên thông đường, và dùng định lý giá trị cực trị và tính liên tục đều trên các tập compact;
- tính độ dài, độ cong và độ xoắn của một đường cong, và tham số hóa lại một đường cong theo độ dài cung;
- tính các đạo hàm riêng và đạo hàm theo hướng, quyết định một ánh xạ có khả vi hay không, và viết ma trận Jacobi và mặt phẳng tiếp xúc của nó;
- dùng quy tắc dây chuyền ở ba dạng, bất đẳng thức giá trị trung bình, và các tọa độ cực, tọa độ trụ và tọa độ cầu;
- viết công thức Taylor cấp hai với ma trận Hesse, và phân loại các điểm tới hạn thành cực tiểu, cực đại và điểm yên ngựa;
- tìm các giá trị cực trị trên các tập compact, khớp dữ liệu bằng bình phương tối thiểu, và chạy phương pháp hạ gradient;
- áp dụng định lý hàm ngược và định lý hàm ẩn, tìm không gian tiếp xúc của một tập mức, và giải các hệ phương trình bằng phương pháp Newton;
- tìm các giá trị cực trị dưới một hay nhiều ràng buộc bằng nhân tử Lagrange;
- tính các tích phân bội bằng định lý Fubini, bằng một phép đổi biến và bằng máy tính, và tìm diện tích, thể tích, khối lượng và khối tâm;
- tính các tích phân đường và tích phân mặt, quyết định một trường có bảo toàn hay không, và tìm số vòng quấn của một đường cong đóng;
- áp dụng các định lý Green, Stokes và Gauss, và đọc rot và độ phân kỳ như lưu số và thông lượng;
- tính toán với các dạng vi phân, đạo hàm ngoài và phép kéo lùi của chúng, và phát biểu định lý Stokes cho các hình lập phương và bổ đề Poincaré.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ nhất đại học đã học xong N1 Giải tích và A1 Đại số tuyến tính. Nó cũng dành cho các kỹ sư, nhà vật lý, nhà kinh tế và lập trình viên dùng gradient, ma trận Jacobi và tích phân bội trong công việc và muốn thấy vì sao các quy tắc đúng. Tám cuốn sách bắt đầu từ cuốn này, và cả tám đều đã được viết. Đó là N4 Phương trình vi phân thường, N5 Giải tích phức, N6 Độ đo, G3 Đường cong và mặt, G4 Đa tạp, P2 Thống kê, C1 Giải tích số và C4 Tối ưu hóa. “Đi tiếp từ đây” ở cuối sách nói mỗi cuốn trong số đó dùng những chương nào của cuốn sách này.

Bạn cần N1 và A1. Từ N1, cuốn sách dùng Chương 1 đến 3 về số thực, tính đầy đủ và dãy số, với định lý Bolzano-Weierstrass. Nó dùng Chương 5 và 6 về tính liên tục, với định lý giá trị trung gian, định lý giá trị cực trị và tính liên tục đều. Nó dùng Chương 7 đến 9 về đạo hàm, định lý giá trị trung bình và định lý Taylor, và Chương 10 đến 12 về tích phân Riemann, định lý cơ bản, phép đổi biến, tích phân suy rộng và tích phân Gauss. Nó cũng dùng Mục 13.3 đến 13.5 về phép lặp điểm bất động, phương pháp Newton và công thức Simpson, và Mục 16.5 và 16.6 về sin, côsin và số $\pi$. Từ A1, cuốn sách dùng Chương 1 về tích vô hướng, đường thẳng, mặt phẳng và tích có hướng, và Chương 3 về tích, chuyển vị và phân tích LU của ma trận. Nó dùng Chương 6 về ánh xạ tuyến tính và ma trận của chúng, và Chương 7 về định thức và cách chúng co giãn thể tích. Nó cũng dùng Chương 12 về định lý phổ, dạng toàn phương và ma trận xác định dương. Ba mục riêng lẻ hoàn tất danh sách: phần bù trực giao ở Mục 10.3, hệ phương trình chuẩn ở Mục 11.2, và chuẩn của ma trận ở Mục 13.4. Một phần của cuốn sách dùng một cuốn sách thứ ba. Nửa sau của Mục 10.7 ước lượng một tích phân bằng các điểm ngẫu nhiên. Nó dùng phương sai của P1 Xác suất, Mục 4.5, luật yếu số lớn của P1, Mục 10.2, và phương pháp Monte Carlo của P1, Mục 10.5. Phần còn lại của cuốn sách không cần P1. Bạn có thể bỏ qua nửa mục đó và một vài bài tập của Chương 10 và 11 dùng nó. Hãy làm bài kiểm tra @sec:n2-are-you-ready trước. Bài mất khoảng 45 phút. Mỗi đáp án nêu tên mục dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một bài toán mà chương giải quyết.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn sách trước mà chương dùng đến.
4. Các mục. Mỗi mục đưa ra định nghĩa, định lý với chứng minh đầy đủ, và ví dụ. Cuốn sách có $100$ mục, $155$ ví dụ có lời giải và $139$ hình. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc, như niềm tin rằng một hàm có mọi đạo hàm riêng tại một điểm thì liên tục tại đó.
5. Thuật toán. Sáu thuật toán được viết bằng mã giả và thành chương trình bằng ngôn ngữ Go. Đó là độ dài cung ở Mục 3.2, phương pháp hạ gradient ở Mục 7.7, và phương pháp Newton trong $\mathbb{R}^n$ ở Mục 8.7. Tiếp theo là hai phương pháp tính tích phân bội ở Mục 10.7, và công thức dây giày ở Mục 13.5. Các chương trình nằm trong thư mục `examples/N2` của mã nguồn cuốn sách, trong chín gói, cùng các phép thử kiểm tra các con số của văn bản.
6. Các khung có tên “Trong Lean”. Một số định lý của cuốn sách cũng được chứng minh trong Lean, một chương trình máy tính kiểm tra từng bước của một chứng minh. Khung cho biết tên của định lý trong Lean và phát biểu của nó theo cách Lean đọc. Mỗi chương có những khung như vậy. Bạn có thể bỏ qua các khung này. F1 dạy cách đọc chúng, bắt đầu từ Mục 1.6.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, có đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, nơi chúng đi tới trong toán học về sau, và các sách khác.
9. Một bản tóm tắt.
10. Bài tập trên một chiếc thang bốn bậc, tổng cộng $253$ bài. Một sao (★) là áp dụng trực tiếp một mục. Hai sao (★★) cần chọn phương pháp hoặc cần hai mục cùng lúc. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, và $16$ bài trong số đó lấy từ các bài báo nghiên cứu và các cuốn sách kinh điển, như định lý bốn đỉnh. Các bài có đánh dấu (Tính trên máy) yêu cầu bạn chạy một chương trình, sửa nó, và giải thích điều bạn thấy, và các bài có đánh dấu (Lean) yêu cầu bạn viết một chứng minh ngắn trong Lean. Mỗi bài tập có lời giải hoặc gợi ý ở cuối chương của nó.

## Cách đọc

Hãy vẽ hình trước. Phần lớn các ý tưởng của cuốn sách nằm trong mặt phẳng hay trong không gian, nơi bạn nhìn thấy được chúng. Một đạo hàm là một mặt phẳng tiếp xúc, một điểm tới hạn là một cái bát, một cái chóp hay một cái yên ngựa, và tại một giá trị cực trị dưới một ràng buộc, ràng buộc tiếp xúc với một đường mức. Một tích phân là một tổng các cột mỏng, và một phép đổi biến kéo giãn một hình vuông nhỏ thành một hình gần với hình bình hành. Mỗi chương bắt đầu với một hình như vậy. Trước khi đọc một định lý, hãy vẽ hình của nó cho một hàm hai biến, và tìm xem các giả thiết của nó quan trọng ở đâu.

Hãy đọc mỗi chứng minh với một cây bút chì. Nhiều chứng minh của cuốn sách đưa một câu hỏi trong $\mathbb{R}^n$ về một câu hỏi một biến, rồi dùng một định lý của N1. Công thức Taylor suy ra từ hạn chế của hàm trên một đoạn thẳng, và định lý Fubini tính một tích phân kép như hai tích phân một biến. Định lý Green cho một hình chữ nhật suy ra từ định lý Fubini và định lý cơ bản của giải tích. Khi một chứng minh làm như vậy, hãy tìm hàm một biến và định lý của N1 mà nó dùng. Sau khi đọc một chứng minh, hãy gấp sách lại và viết lại nó bằng lời của chính bạn.

Hãy tìm các phản ví dụ. Một hàm có thể có giới hạn 0 dọc mọi đường thẳng qua một điểm mà không có giới hạn tại điểm đó. Một hàm có thể có mọi đạo hàm riêng tại một điểm mà vẫn nhảy tại đó, và hai đạo hàm riêng hỗn hợp của nó có thể khác nhau. Trường góc qua được phép thử gradient mà không là một gradient. Cuốn sách đặt các ví dụ này cạnh các định lý mà chúng giới hạn. Hãy học mỗi ví dụ cùng với định lý của nó.

Hãy tính toán. Làm các ví dụ bằng tay, rồi chạy các chương trình Go của chương trên các hàm của chính bạn. Phương pháp Newton, phương pháp hạ gradient và các công thức tính tích phân bội cho thấy tốc độ của chúng trong vài dòng kết quả, và một công thức sai lộ ra thành một con số sai.

## Ký hiệu

Các điểm và vectơ của $\mathbb{R}^n$ được in đậm: $\mathbf{x} = (x_1, \dots, x_n)$, và $\mathbf{e}_1, \dots, \mathbf{e}_n$ là cơ sở chính tắc. $\mathbf{x} \cdot \mathbf{y}$ là tích vô hướng, và $\lVert \mathbf{x} \rVert$ là chuẩn Euclid. $\lVert \mathbf{x} \rVert_\infty$ và $\lVert \mathbf{x} \rVert_1$ là chuẩn max và chuẩn 1, và $\lVert T \rVert$ là chuẩn toán tử của một ánh xạ tuyến tính $T$. $B(\mathbf{a}, r)$ là hình cầu mở tâm $\mathbf{a}$ bán kính $r$, và $\overline{B}(\mathbf{a}, r)$ là hình cầu đóng. Với một tập $A$, $\operatorname{int} A$ là phần trong của nó, $\overline{A}$ là bao đóng và $\partial A$ là biên của nó. Một đường cong là $\boldsymbol{\gamma}(t)$ và một mặt tham số hóa là $\mathbf{r}(u, v)$. Một hàm có giá trị thực là $f$, và một ánh xạ có giá trị trong $\mathbb{R}^m$ được in đậm, $\mathbf{f} = (f_1, \dots, f_m)$.

$\partial_i f$, $\frac{\partial f}{\partial x_i}$ và, với hai biến, $f_x$ và $f_y$ là các đạo hàm riêng. $D_{\mathbf{u}} f(\mathbf{a})$ là đạo hàm theo hướng $\mathbf{u}$. $D\mathbf{f}(\mathbf{a})$ là đạo hàm toàn phần, một ánh xạ tuyến tính, và $J_{\mathbf{f}}(\mathbf{a})$ là ma trận của nó, ma trận Jacobi. $\nabla f$ là gradient, $H_f$ là ma trận Hesse, và $\Delta u$ là toán tử Laplace. $C^k$ là lớp các hàm có các đạo hàm riêng đến cấp $k$ tồn tại và liên tục. Một đa chỉ số là $\alpha = (\alpha_1, \dots, \alpha_n)$, với cấp $|\alpha|$. Với một hộp $Q$, $v(Q)$ là thể tích của nó và $\int_Q f$ là tích phân của $f$ trên nó. $\int_{\boldsymbol{\gamma}} f \, ds$ là một tích phân đường theo độ dài cung, và $\int_{\boldsymbol{\gamma}} \mathbf{F} \cdot d\mathbf{r}$ là tích phân đường của một trường. Một vòng tròn trên dấu tích phân, $\oint$, chỉ một đường cong đóng. $\iint_S \mathbf{F} \cdot d\mathbf{S}$ là thông lượng của $\mathbf{F}$ qua một mặt $S$ với pháp tuyến đơn vị $\mathbf{n}$. $\operatorname{curl} \mathbf{F} = \nabla \times \mathbf{F}$ và $\operatorname{div} \mathbf{F} = \nabla \cdot \mathbf{F}$ là rot và độ phân kỳ. Trong Chương 16, $dx \wedge dy$ là một tích ngoài, $d\omega$ là đạo hàm ngoài của một dạng $\omega$, và $\boldsymbol{\varphi}^{*} \omega$ là phép kéo lùi của nó bởi một ánh xạ $\boldsymbol{\varphi}$. Một tham chiếu như “N1, Mục 8.3” chỉ tới một mục của N1.

## Bốn phần

Phần I, Chương 1 đến 3, xây dựng không gian $\mathbb{R}^n$. Chương 1 đưa ra chuẩn và khoảng cách, so sánh chuẩn Euclid với các chuẩn khác, và cho các ánh xạ tuyến tính một chuẩn riêng. Chương 2 đưa tôpô của đường thẳng sang $\mathbb{R}^n$: tập mở và tập đóng, dãy, tập compact, giới hạn và tính liên tục, và các tập liên thông đường. Chương 3 xét các đường cong, các hàm một biến có giá trị trong $\mathbb{R}^n$. Nó định nghĩa độ dài cung, độ cong và độ xoắn, và kết thúc với độ dài của đường tròn, điều này nối số $\pi$ của N1 với chu vi của đường tròn đơn vị. Mọi phần sau đều dùng Phần I.

Phần II, Chương 4 đến 9, là phép tính vi phân. Chương 4 định nghĩa đạo hàm toàn phần như một ánh xạ tuyến tính và chỉ ra vì sao các đạo hàm riêng là chưa đủ. Chương 5 chứng minh quy tắc dây chuyền và bất đẳng thức giá trị trung bình, và đưa ra các ma trận Jacobi của tọa độ cực, tọa độ trụ và tọa độ cầu. Chương 6 chứng minh định lý Schwarz về các đạo hàm riêng hỗn hợp và công thức Taylor. Chương 7 phân loại các điểm tới hạn bằng ma trận Hesse và kết thúc với bình phương tối thiểu và phương pháp hạ gradient. Chương 8 chứng minh định lý hàm ngược và định lý hàm ẩn từ nguyên lý ánh xạ co, và đưa ra phương pháp Newton trong $\mathbb{R}^n$. Chương 9 chứng minh phương pháp nhân tử Lagrange.

Phần III, Chương 10 và 11, là phép tính tích phân. Chương 10 định nghĩa tích phân trên một hộp, chứng minh định lý Fubini trên một hộp, lấy tích phân trên các miền có biên với thể tích không, và chỉ ra cách một máy tính tìm một tích phân bội. Chương 11 chứng minh định lý đổi biến. Với định lý này, chương tìm thể tích của quả cầu trong $\mathbb{R}^n$ và tích phân Gauss trong $n$ chiều. Phần III dùng Phần II: phép đổi biến cần định lý hàm ngược.

Phần IV, Chương 12 đến 16, là giải tích vectơ. Chương 12 định nghĩa tích phân đường, chứng minh định lý gradient, và đưa ra số vòng quấn của một đường cong đóng. Chương 13 chứng minh định lý Green, và Chương 14 định nghĩa các mặt, diện tích của chúng và thông lượng qua chúng. Chương 15 chứng minh các định lý Stokes và Gauss trong các trường hợp nêu trên, và phát biểu các dạng tổng quát của chúng. Chương 16 viết bốn định lý thành một, trong ngôn ngữ của dạng vi phân. Nó chứng minh định lý Stokes cho các hình lập phương và phát biểu bổ đề Poincaré.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Chương 1, 2, 4 và 5 là phần lõi, và mọi lộ trình đều bắt đầu với chúng. Các lộ trình dưới đây thêm các chương cho cuốn sách mà bạn đọc tiếp theo.

- Tới C1 Giải tích số: phần lõi, rồi Mục 6.1, 6.2 và 6.4, và Mục 7.1 đến 7.3, 7.6 và 7.7 về phương pháp hạ gradient.
- Tới C4 Tối ưu hóa: phần lõi, rồi Chương 6 đến 9.
- Tới N4 Phương trình vi phân thường: phần lõi, rồi Chương 3, 6 đến 8 và 10 đến 13.
- Tới N5 Giải tích phức: phần lõi, rồi Chương 3, 6, 8, 10, 12 và 13.
- Tới N6 Độ đo: phần lõi, rồi Chương 8, 10 và 11.
- Tới P2 Thống kê: phần lõi, rồi Chương 6 đến 8, 10 và 11.
- Tới G3 Đường cong và mặt: phần lõi, rồi Chương 3 và 6 đến 14.
- Tới G4 Đa tạp: mọi chương trừ Chương 7 và 9.
- Một khóa học hai học kỳ: Chương 1 đến 9 ở học kỳ đầu, về phép tính vi phân, và Chương 10 đến 16 ở học kỳ thứ hai.
