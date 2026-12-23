---
title: "Cách dùng cuốn sách này"
source: content/G8-riemannian-geometry/00-front/01-g8-how-to-use.md
source_hash: "103ba9a8"
translator: agent
reviewed_by: ""
---

Bạn sống trong một không gian ba chiều không có biên và không thiếu điểm nào, và ánh sáng đi theo các đường ngắn nhất của nó. Bạn không thể rời không gian này, và không thể nhìn nó từ bên ngoài. Bạn có thể biết được gì về hình dạng của toàn bộ không gian?

Bạn chỉ làm một loại phép đo. Từ một điểm, bạn phát ra một chùm sáng hẹp hình nón, và đo diện tích mặt cắt ngang của nó ở một khoảng cách nhỏ $t$. Trong không gian thông thường, diện tích này bằng một hằng số nhân với $t^2$. Ở đây nó luôn nhỏ hơn, tại mỗi điểm và theo mỗi hướng. Nó bằng diện tích thông thường nhân với một thừa số $1 - ct^2 + \cdots$, trong đó $c$ phụ thuộc vào điểm và hướng. Trong mọi phép đo của bạn, $c$ ít nhất là $1/3$.

Có một không gian với $c = 1/3$ ở khắp nơi, đó là mặt cầu $S^3$ bán kính 1 trong $\mathbb{R}^4$. Thừa số ở đó là $(\sin t/t)^2$, bằng 0.9967 tại $t = 0.1$. Không gian của bạn có thể có hình dạng khác một mặt cầu, và bạn chỉ đo ở gần mỗi điểm. Nó có thể kéo dài vô tận không?

Không thể. Không có hai điểm nào của không gian cách nhau một khoảng lớn hơn $\pi$. Không gian là compact. Và có một số $N$ sao cho mỗi đường khép kín, khi đi hết $N$ vòng, có thể co lại thành một điểm. Đây là định lý Bonnet-Myers, cột mốc của cuốn sách này. Mặt cầu $S^3$ cho thấy $\pi$ là con số tốt nhất. Định lý cũng cần một cận $c \ge 1/3$ chung cho mọi điểm. Có những không gian đầy đủ kéo dài vô tận mà vẫn có $c > 0$ ở khắp nơi, với $c$ gần 0 ở nơi xa. @fig:g8-chapter-graph cho thấy mười hai chương của cuốn sách trong bốn phần và cách chúng phụ thuộc vào nhau.

::: figure fig:g8-chapter-graph {fig=g8-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này, với tên gọi ngắn, trong các khung cho bốn phần. Các Chương 1 đến 7, được tô nền, chứa chứng minh của cột mốc. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Một chương cũng dùng các chương mà từ đó có một dãy mũi tên đi đến nó, nên mỗi chương trong các Chương 8 đến 12 cần Chương 7 và các chương trước nó. Một chương thường chỉ dùng vài mục của một chương khác, và các lộ trình đọc dưới đây có tính đến điều này. Hình chỉ vẽ các mũi tên mà không dãy mũi tên nào khác cho được.
:::

## Vì sao nên đọc

Một mêtric Riemann cho mỗi không gian tiếp xúc của một đa tạp một tích trong, và nhờ đó nó đo độ dài và góc. Mọi thứ khác trong cuốn sách này đến từ nó: đường thẳng, khoảng cách, thể tích và độ cong. Thuyết tương đối rộng dùng cùng những ý tưởng này cho không gian và thời gian. Một cánh tay robot, một tập ảnh hay một họ phân phối xác suất cũng thường là một không gian cong. Để tìm một trung bình hay một đường ngắn nhất trong đó, ta cần các công cụ của cuốn sách này.

Câu hỏi chính của cuốn sách đi từ nhỏ đến lớn. Độ cong là một con số mà bạn có thể tính ở gần một điểm. Nó nói gì về toàn bộ không gian? Độ cong dương khép không gian lại. Độ cong không bao giờ dương tháo cuộn không gian ra, nên phủ phổ dụng của nó là một bản sao của $\mathbb{R}^n$. Độ cong nằm giữa hai cận làm cho các tam giác mảnh hơn hoặc béo hơn các tam giác của một không gian đã biết. Độ cong không đổi chỉ để lại một danh sách các thương của ba mô hình.

Khi học xong cuốn sách, bạn có thể:

- dựng các mêtric bằng tích, thương, phép ngập và tích cong, và dựng các mêtric trên nhóm Lie;
- lấy đạo hàm các lát cắt của một phân thớ vectơ, vận chuyển các vectơ dọc theo đường cong, và tính liên thông Levi-Civita;
- tìm các đường trắc địa từ phương trình của chúng, từ tính đối xứng và từ các phép ngập;
- tính độ cong thiết diện, độ cong Ricci và độ cong vô hướng bằng tay và bằng chương trình;
- dùng các trường Jacobi để tìm các điểm liên hợp và để so sánh thể tích;
- quyết định một đa tạp có đầy đủ hay không, và tìm các đường trắc địa ngắn nhất;
- chứng minh định lý của Bonnet và Myers và định lý của Synge;
- mô tả một đa tạp có độ cong không dương bằng phủ phổ dụng và nhóm cơ bản của nó;
- so sánh các tam giác với tam giác của một không gian mô hình, bằng các định lý của Rauch và Toponogov;
- liệt kê các không gian có độ cong không đổi dưới dạng các thương của ba mô hình;
- tính độ cong và các không gian con phẳng tối đại của một không gian đối xứng;
- biến một cận của độ cong thành một cận cho các dạng điều hòa, các trường Killing và các trị riêng.

## Cuốn sách này dành cho ai

Cuốn sách dành cho sinh viên năm thứ nhất cao học đã biết đa tạp, mặt và nhóm cơ bản. Sách cũng dành cho người lớn tự học. Từ cuốn này bắt đầu G11 Các lớp đặc trưng, C15 Thuyết tương đối rộng, và các tập nghiên cứu G20, G30, G44, N21 và N34.

Bạn không cần biết trước liên thông, giải tích hàm hay phương trình đạo hàm riêng. Bạn cần các phần sau của những cuốn trước.

- Từ G4 Đa tạp: các Chương 1 đến 10, các Mục 11.1 đến 11.4 và Chương 12. Được dùng nhiều nhất là các trường tensor, đạo hàm Lie và các trường Killing trong Chương 7, và các nhóm Lie trong Chương 12.
- Từ G3 Đường cong và mặt: lộ trình của nó hướng tới cuốn sách này, các Chương 3 đến 10 và 12. G3 có đường trắc địa, độ cong và định lý Gauss-Bonnet cho các mặt. Cuốn sách này bắt đầu mỗi chủ đề đó bằng trường hợp của mặt, và không dạy lại trường hợp ấy.
- Từ G5 Tôpô đại số: các Chương 1 đến 5. Chúng cho nhóm cơ bản, các không gian phủ, phủ phổ dụng và danh sách các mặt compact. Mục 9.7 có thêm một kết quả, mô tả nhóm đối đồng điều thứ nhất bằng các đồng cấu.
- Từ N3 Giải tích thực: các định lý của Chương 8 về phương trình vi phân, và định lý hàm ẩn trong Chương 11.
- Từ G1 Tôpô: các ánh xạ riêng, và định lý Ascoli trong Mục 12.5.
- Từ A2 Đại số tuyến tính nâng cao: ký số của một dạng, phép co tensor và toán tử sao Hodge.

Bao đóng của cuốn sách này cũng chứa A1, A3, A4, F1, F3, N1 và N2, và các tập phổ thông. Hãy làm bài kiểm tra @sec:g8-are-you-ready trước. Bài mất khoảng 60 phút. Mỗi đáp án nêu tên mục dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một bài toán mà chương giải quyết. Thường thì bài toán là trường hợp của mặt mà bạn đã biết từ G3, kèm một câu hỏi mà một mặt không trả lời được.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn trước mà chương dùng.
4. Các mục. Một ý tưởng được thấy lần đầu trên mặt cầu, mặt phẳng Euclid và mặt phẳng hyperbolic. Sau đó là các định nghĩa, các định lý với chứng minh đầy đủ, và các ví dụ trong đó độ cong thay đổi. Một chứng minh dài bắt đầu bằng kế hoạch của nó, viết bằng lời. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Thuật toán. Mỗi chương đưa ra các thuật toán với chương trình trong ngôn ngữ Go. Ví dụ là độ cong của một mêtric cho bởi một hàm và các điểm liên hợp của một ellipsoid. Các ví dụ khác là một đường cong ngắn dần cho đến khi thành một đường trắc địa, và trung bình của các ma trận xác định dương. Các chương trình nằm trong thư mục `examples/G8` của mã nguồn cuốn sách, với các phép kiểm thử đối chiếu các con số của chúng với các giá trị chính xác.
6. Lean. Lean là một chương trình máy tính kiểm tra mọi bước của một chứng minh. Thư viện Mathlib của nó có mêtric Riemann, độ dài của đường đi, đạo hàm hiệp biến cùng độ xoắn của chúng, và ánh xạ phủ. Nó chưa có tensor độ cong và chưa có đường trắc địa của một đa tạp Riemann, nên phần lớn các định lý của cuốn sách này còn chờ một chứng minh hình thức. Mỗi chương có một bài tập bằng Lean. F1, Chương 12 dạy cách đọc Lean.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, với đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, chúng đi đến đâu trong toán học sau này, và các sách khác.
9. Một bản tóm tắt.
10. Bài tập trên một thang bốn bậc. Một sao (★) là một áp dụng trực tiếp của một mục. Hai sao (★★) cần chọn một phương pháp hay dùng hai mục cùng nhau. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, nhiều bài lấy từ các bài báo gốc. Mọi bài tập đều có lời giải hoặc gợi ý ở cuối chương của nó.

Một vài định lý được phát biểu không kèm chứng minh, vì chứng minh của chúng cần những công cụ khác. Định lý Hodge về các dạng điều hòa là một định lý như vậy. Một định lý khác nói rằng các phép đẳng cự của một đa tạp tạo thành một nhóm Lie. Văn bản đánh dấu từng định lý đó và nói nơi tìm chứng minh của nó. Sáu chương kết thúc bằng một mục có tên bắt đầu bằng “Liên kết”. Mục này cho thấy chỗ chương đó gặp một cuốn sách ngoài bao đóng. Các cuốn đó là G11 Các lớp đặc trưng, C8 Cơ học cổ điển, G17 Lý thuyết nhóm hình học và G41 Hình học so sánh. Ngoài ra còn có G31 Đa tạp hyperbolic chiều 3 và G12 Nhóm Lie. Không mục nào về sau của cuốn sách này dùng một mục “Liên kết”.

## Cách đọc

Hãy đọc với một cây bút chì, và tính theo hai cách. Một công thức có chỉ số cho bạn biết cách tính, và một công thức không có chỉ số cho bạn biết đối tượng là gì. Khi văn bản đưa ra một công thức, hãy viết công thức kia cho mặt cầu đơn vị hai chiều. Phần lớn lỗi với tensor độ cong là lỗi về dấu, và mặt cầu phát hiện ra chúng, vì độ cong của nó phải bằng $+1$.

Với mỗi định lý có một giả thiết về độ cong, hãy hỏi ba câu.

Thứ nhất, đó là độ cong nào? Một cận của độ cong thiết diện nói về từng mặt phẳng, và nó kiểm soát các tam giác. Một cận của độ cong Ricci nói về một trung bình trên các mặt phẳng chứa cùng một hướng. Nó kiểm soát thể tích, đường kính và các 1-dạng đóng. Một cận của độ cong vô hướng nói ít hơn nhiều.

Thứ hai, tính đầy đủ được dùng ở đâu? Nửa trên mở của một mặt cầu có cùng độ cong với mặt cầu và không compact. Hầu như mọi định lý từ Chương 7 trở đi đều sai với nó.

Thứ ba, mệnh đề là chặt với không gian nào? Ở đó bạn thấy mỗi bất đẳng thức của chứng minh trở thành đẳng thức.

Một vài không gian trở lại trong nhiều chương. Hãy thử mỗi định lý mới trên chúng.

- Mặt cầu $S^n$, xuyến phẳng $T^n$ và không gian hyperbolic $\mathbb{H}^n$, với các độ cong 1, 0 và $-1$. Từ “phẳng” ở đây nghĩa là độ cong bằng không. Với một mặt, G3 dùng từ “mặt dẹt”.
- Tích $S^1 \times S^2$. Độ cong Ricci của nó ít nhất là 0 và nhóm cơ bản của nó vô hạn, nên nó nằm ở ranh giới của cột mốc.
- Mặt paraboloid $z = x^2 + y^2$, đầy đủ với độ cong dương và không compact.
- Không gian xạ ảnh phức $\mathbb{C}P^n$ với $n \ge 2$, có các độ cong thiết diện lấp đầy đoạn từ 1 đến 4.
- Nhóm $SU(2)$ và không gian các ma trận xác định dương, nơi hình học trở thành đại số.

## Ký hiệu

Cặp $(M, g)$ là một đa tạp Riemann liên thông $n$ chiều không có biên, và mỗi mệnh đề nói rõ nó có đầy đủ hay compact hay không. Ký hiệu $\langle X, Y \rangle$ là $g(X, Y)$ và $|X|$ là độ dài của $X$. Ký hiệu $\mathfrak{X}(M)$ là không gian các trường vectơ và $\Gamma(E)$ là không gian các lát cắt của một phân thớ $E$. Trường $\nabla_X Y$ là một đạo hàm hiệp biến, và $D_t$ là đạo hàm hiệp biến dọc theo một đường cong. Từ Mục 2.7 trở đi, $\nabla$ là liên thông Levi-Civita. Trường $\nabla f$ là gradient của một hàm, mà G4 viết là $\operatorname{grad} f$. Một tổng theo một chỉ số đứng một lần ở trên và một lần ở dưới được viết không có dấu tổng.

Các sách khác nhau ở dấu của tensor độ cong. Ở đây
$$ R(X, Y)Z = \nabla_X\nabla_Y Z - \nabla_Y\nabla_X Z - \nabla_{[X, Y]}Z , \qquad K(u, v) = \frac{\langle R(u, v)v, u \rangle}{|u|^2|v|^2 - \langle u, v \rangle^2} , $$
và mặt cầu đơn vị có $K = 1$. Sách của do Carmo có dấu ngược lại cho $R$ và có cùng $K$. Giá trị $\mathrm{Ric}(Y, Z)$ là vết của ánh xạ $X \mapsto R(X, Y)Z$, và $\mathrm{scal}$ là vết của $\mathrm{Ric}$, nên mặt cầu đơn vị có $\mathrm{Ric} = (n - 1)g$ và $\mathrm{scal} = n(n - 1)$.

Ánh xạ $\exp_p$ là ánh xạ mũ tại $p$, và $d(p, q)$ là khoảng cách Riemann. Chữ $J$ chỉ một trường Jacobi dọc theo một đường trắc địa $\gamma$. Hàm $\mathrm{sn}_k$ là nghiệm của $f'' + kf = 0$ với $f(0) = 0$ và $f'(0) = 1$. Nó là $\sin t$ với $k = 1$, là $t$ với $k = 0$ và là $\sinh t$ với $k = -1$. Ký hiệu $M_k^n$ là không gian mô hình $n$ chiều có độ cong $k$.

Như trong G4, $\Delta f$ là độ phân kỳ của $\nabla f$, nên $\Delta = \sum_i \partial_i^2$ trên $\mathbb{R}^n$. Toán tử Laplace-Hodge trên các dạng là $\Delta_H = d\delta + \delta d$. Nó có dấu ngược lại trên các hàm, $\Delta_H f = -\Delta f$. Một tham chiếu như “G4, Mục 7.7” chỉ đến một mục của G4.

## Bốn phần

Phần I, các Chương 1 đến 3, dựng các công cụ. Chương 1 đưa ra nhiều mêtric, phần lớn trên những đa tạp mà không hình nào trong $\mathbb{R}^3$ cho thấy được. Chương 2 tìm ra cách tốt duy nhất để lấy đạo hàm một trường vectơ trên một đa tạp Riemann. Chương 3 nghiên cứu các đường trắc địa: dòng mà chúng tạo thành, ánh xạ mũ, và chứng minh rằng các đường trắc địa ngắn là những đường cong ngắn nhất.

Phần II, các Chương 4 đến 6, là về độ cong và tính đầy đủ. Chương 4 định nghĩa tensor độ cong và các vết của nó, tính chúng cho các ví dụ của Chương 1, và chứng minh định lý Gauss-Bonnet cho mỗi mêtric trên một mặt compact. Chương 5 đo xem các đường trắc địa tách xa nhau nhanh thế nào, bằng phương trình Jacobi. Chương 6 chứng minh định lý Hopf-Rinow: trong một đa tạp đầy đủ, hai điểm bất kỳ được nối bởi một đường trắc địa ngắn nhất.

Phần III, các Chương 7 đến 9, đi từ độ cong đến tôpô. Chương 7 chứng minh cột mốc bằng biến phân bậc hai của độ dài. Chương 8 chứng minh định lý Cartan-Hadamard cho độ cong không bao giờ dương, và tìm xem nó nói gì về nhóm cơ bản. Chương 9 so sánh các tam giác với tam giác của một không gian mô hình, và chứng minh một định lý mặt cầu.

Phần IV, các Chương 10 đến 12, có ba chủ đề. Chương 10 liệt kê các không gian có độ cong không đổi. Chương 11 nghiên cứu các không gian có một phép đối xứng tại mỗi điểm. Nó cũng dùng Chương 8. Chương 12 đếm các dạng điều hòa và các trường Killing bằng phương pháp Bochner, và nó dùng các đa tạp phẳng của Chương 10. Bạn có thể đọc Chương 11 và Chương 12 theo thứ tự nào cũng được.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn. Mỗi lộ trình chứa mọi mục mà các mục của nó dùng, và chương trình của @fig:g8-chapter-graph kiểm tra điều này theo từng mục.

- Cột mốc: các Mục 1.1 đến 1.3, 1.5, 1.6, 2.1 đến 2.5, 2.7 và 3.1 đến 3.5. Sau đó đọc các Mục 4.1 đến 4.4, 4.6, 5.1 đến 5.4, 6.1 đến 6.3, 6.6, 7.1, 7.2 và 7.6.
- Lộ trình đến G11 Các lớp đặc trưng: các Chương 1 và 2, và các Mục 3.1 đến 3.5, 4.1 đến 4.4 và 4.6 đến 4.9.
- Lộ trình đến G20 Dòng hình học và G41 Hình học so sánh: các Chương 1 đến 10 và 12.
- Lộ trình đến N21 Vận tải tối ưu: các Chương 1 đến 7. Cho N34 Mặt cực tiểu và lý thuyết min-max và cho G44 Mặt cực tiểu và độ cong vô hướng, hãy đọc cả các Mục 12.1 đến 12.3 và 12.6 đến 12.8.
- Lộ trình đến G30 Dàn và tính cứng và G31 Đa tạp hyperbolic chiều 3: các Chương 1 đến 8, 10 và 11.
- Lộ trình đến C15 Thuyết tương đối rộng: các Chương 1 đến 5, và các Mục 6.1 đến 6.3 và 7.1 đến 7.3.
- Một khóa học một học kỳ: các Mục 1.1 đến 1.8, 2.1 đến 2.5, 2.7, 2.8 và 3.1 đến 3.7 cho các công cụ. Tiếp theo là các Mục 4.1 đến 4.6, 4.8, 5.1 đến 5.7, 6.1 đến 6.4, 6.6 và 6.7. Cuối cùng là các Mục 7.1 đến 7.3, 7.6 đến 7.8 và 8.1 đến 8.3.
