---
title: "Cách dùng cuốn sách này"
source: content/N13-harmonic-analysis/00-front/01-n13-how-to-use.md
source_hash: "9d5b1273"
translator: agent
reviewed_by: ""
---

Một tín hiệu là một tổng các sóng. Dịch mỗi sóng của nó đi một phần tư chu kỳ của chính sóng đó, rồi cộng chúng lại. Kết quả có thể lớn đến đâu?

Lấy khối bằng 1 trên khoảng $[0, 1]$ và bằng 0 ở chỗ khác. Các sóng đã dịch cộng lại thành hàm $\frac{1}{\pi}\log\left|\frac{x}{x - 1}\right|$. Năng lượng, tức tích phân của bình phương, vẫn bằng 1, vì không sóng nào đổi độ lớn. Nhưng khối ban đầu bị chặn bởi 1, còn hàm mới không bị chặn. Ở khoảng cách $1/1000$ tới mép $x = 1$, giá trị của nó khoảng 2.2, và ở khoảng cách $10^{-6}$ thì khoảng 4.4. Ở xa, nó chỉ giảm như $1/(\pi x)$, nên tích phân của nó trên đường thẳng là vô hạn.

Vậy hai cận bị mất, một cho giá trị lớn nhất và một cho tích phân. Giữa chúng còn lại bao nhiêu? Với mỗi độ cao $\alpha > 0$, tập mà trên đó hàm mới có giá trị tuyệt đối lớn hơn $\alpha$ có độ dài $2/\sinh(\pi\alpha)$. Độ dài này là 0.17 với $\alpha = 1$ và nhỏ hơn 0.008 với $\alpha = 2$. Vậy các giá trị lớn là hiếm, và tích phân của $|\,\cdot\,|^p$ hữu hạn với mỗi $p$ thỏa mãn $1 < p < \infty$.

Cột mốc của cuốn sách này là định lý của Calderón và Zygmund. Nó nói rằng điều này đúng với mọi tín hiệu, với một hằng số cho mỗi $p$, và trong mọi số chiều. Nó đúng cho một lớp rộng các toán tử, các tích phân kỳ dị. Các nhân của chúng lớn ở gần một điểm đến mức các tích phân chỉ hội tụ nhờ sự triệt tiêu.

Bây giờ lấy một bức ảnh trong mặt phẳng. Giữ lại các sóng có tần số nằm trong một hình vuông quanh 0, và xóa các sóng khác. Với mỗi $p$ giữa 1 và $\infty$, chuẩn $L^p$ tăng nhiều nhất một thừa số hằng số. Tiếp theo, đặt một hình tròn vào chỗ của hình vuông. Khi đó chỉ với $p = 2$ mới có một hằng số như vậy. Chứng minh dùng một tập có diện tích 0 chứa một đoạn thẳng độ dài 1 theo mọi phương. Con đường từ sự kiện thứ nhất đến sự kiện thứ hai là con đường đi qua cuốn sách này, và @fig:n13-chapter-graph cho thấy nó.

::: figure fig:n13-chapter-graph {fig=n13-front-chapter-graph width=0.95}
Mười hai chương của cuốn sách này, với tên ngắn, trong các khung của năm phần. Các Chương 1 đến 4, được tô nền, dẫn đến cột mốc. Một mũi tên từ một chương đến một chương khác nói rằng chương thứ hai dùng chương thứ nhất. Một chương cũng dùng các chương có một đường mũi tên dẫn tới nó, và Chương 12 dùng sáu trong các chương trước nó. Một chương thường chỉ dùng vài mục của một chương mà nó dùng, và các lộ trình đọc dưới đây tính đến điều này. Chỉ những mũi tên mà không đường mũi tên nào khác cho ra mới được vẽ.
:::

## Vì sao nên đọc

Nhiều câu hỏi trong giải tích hỏi về độ lớn của một toán tử. Nghiệm của một phương trình có nhỏ không nếu dữ liệu nhỏ? Các tổng riêng của một chuỗi Fourier có ở gần hàm không? Một sóng lan ra nhanh đến đâu? Câu trả lời là một bất đẳng thức giữa hai chuẩn.

Trong $L^2$, định lý Plancherel thường cho bất đẳng thức này trong một dòng. Với các chuẩn khác, biến đổi Fourier không cho thấy độ lớn của một hàm, và các chứng minh cần những công cụ khác. Cuốn sách này xây dựng chúng. Nó cắt một hàm ở một độ cao, thành các hình lập phương, hoặc thành các dải tần. Nó ước lượng mỗi mảnh theo chuẩn hợp với mảnh đó, rồi cộng các mảnh lại. Cùng vài cách cắt đó chứng minh phần lớn các định lý của cuốn sách.

Khi đọc xong cuốn sách, bạn có thể:

- kiểm soát một hàm bằng hàm cực đại của nó, trên các hình cầu, trên các hình lập phương và với một độ đo tổng quát;
- chứng minh một cận tại hai điểm đầu mút và thu được các cận ở giữa chúng, bằng các định lý của Riesz và Thorin, của Marcinkiewicz, và của Stein;
- cắt một hàm thành một phần tốt và một phần xấu, và chứng minh định lý của Calderón và Zygmund;
- cắt một hàm thành các mảnh theo tần số, và đọc độ lớn cùng độ trơn của nó từ các mảnh;
- quyết định với nhiều ký hiệu xem chúng có cho một toán tử bị chặn trên $L^p$ không;
- dùng không gian BMO thay cho $L^\infty$, và không gian Hardy $H^1$ thay cho $L^1$;
- kiểm tra một hàm trọng, và chuyển một ước lượng sang một không gian có trọng;
- tìm số hạng chính của một tích phân dao động, và cận sai số;
- chứng minh định lý của Stein và Tomas, và dùng nó cho phương trình Schrödinger;
- dựng một tập có diện tích 0 chứa một đoạn thẳng đơn vị theo mọi phương, và nói nó cấm điều gì.

## Cuốn sách này dành cho ai

Sách dành cho sinh viên năm thứ nhất của một chương trình sau đại học đã học xong N8 Giải tích Fourier. Sách cũng dành cho người lớn tự học. N19 Giải tích vi địa phương, N22 Phương trình tiến hóa và T19 Phương pháp đường tròn bắt đầu từ nó. Bốn cuốn ở bậc nghiên cứu cũng bắt đầu từ nó: N29 về lý thuyết hàm hình học, N32 về các phương trình phi tuyến, N36 về các tập Kakeya, và N37 về hội tụ từng điểm.

Bạn không cần phương trình đạo hàm riêng, lý thuyết xác suất hay đa tạp. Bạn cần các phần sau đây của các cuốn sách trước.

- Từ N8: lộ trình của nó tới cuốn sách này. Đó là phần cốt lõi, các Mục 4.1, 4.5, 4.6, 7.1 đến 7.3 và 7.6, Chương 8, các Mục 9.1 đến 9.3, và các Chương 10 và 11. Các Mục 12.4 đến 12.6 cũng cần, về nửa mặt phẳng, về các nhân tử và về phương trình Schrödinger tự do. Lộ trình đó không nêu tên chúng. Định lý Plancherel, các phân bố ôn hòa và biến đổi Hilbert trên $L^2$ được dùng nhiều nhất.
- Từ N7: lộ trình của nó tới N8. Các không gian đối ngẫu của các không gian $L^p$, định lý Banach-Steinhaus và tính compact yếu được dùng nhiều nhất.
- Từ N6: phần cốt lõi, các Chương 1 đến 6, và các Chương 7, 8, 10, 11 và 12. Chúng cho các không gian $L^p$, tích chập, hàm cực đại, bổ đề phủ Vitali, tọa độ cực và các độ đo Radon. Chương 12 của cuốn sách này cũng cần độ đo Hausdorff và số chiều Hausdorff, trong N6, các Mục 13.3 đến 13.6.
- Từ N5: nguyên lý môđun cực đại, công thức Poisson, và các tích phân Dirichlet và Fresnel.
- Từ N3: định lý của Arzelà và Ascoli, và các hàm có biến phân bị chặn.
- Từ N2: định lý hàm ngược và định lý divergence.

Bao đóng của cuốn sách này còn chứa A1, A2, F1, F3, G1 và N1, cùng các cuốn của bậc phổ thông. Hãy làm bài kiểm tra @sec:n13-are-you-ready trước. Bài mất khoảng 60 phút. Mỗi đáp án nêu tên mục dạy kỹ năng đó, nên một câu trả lời sai cho bạn biết cần đọc gì trước khi bắt đầu.

## Một chương diễn ra thế nào

Mỗi chương có cùng các phần.

1. Một hình và một bài toán mà chương giải. Thông thường bài toán là một toán tử được tính trên một hàm, chẳng hạn hàm chỉ thị của một khoảng.
2. Mục tiêu: những gì bạn làm được sau chương.
3. Kiến thức cần có: các chương của cuốn sách này và của các cuốn sách trước mà chương dùng.
4. Các mục. Chúng có các định nghĩa, các định lý với chứng minh đầy đủ, và các ví dụ có lời giải. Ở nơi một định lý sai tại một điểm đầu mút, một ví dụ trong cùng mục cho thấy điều đó. Một chứng minh dài bắt đầu bằng kế hoạch của nó bằng lời. Một khung có tên “Lỗi hay gặp” chỉ ra một lỗi dễ mắc.
5. Thuật toán. Mỗi chương đưa ra các thuật toán với chương trình bằng ngôn ngữ Go. Ví dụ là hàm cực đại của một bảng trong thời gian tuyến tính, chuẩn của một ma trận từ $\ell^p$ đến $\ell^q$, và diện tích chính xác của một hợp các tam giác mảnh. Các chương trình nằm trong thư mục `examples/N13` của mã nguồn cuốn sách, với các phép kiểm thử đối chiếu các con số của chúng với các giá trị chính xác.
6. Lean. Lean là một chương trình máy tính kiểm tra mọi bước của một chứng minh. Thư viện Mathlib của nó có định lý Plancherel, định lý ba đường thẳng của Chương 2 và định lý phủ Besicovitch của Chương 1. Nó không có định lý nội suy nào và không có tích phân kỳ dị nào trên $L^p$, nên phần lớn các định lý của cuốn sách này vẫn chờ một chứng minh hình thức. Mỗi chương có một bài tập bằng Lean. Một khung mang tên “Trong Lean” cho biết tên trong Lean của phát biểu ở phía trên nó và phát biểu đó theo cách Lean đọc, và bạn có thể bỏ qua khung này. F1 dạy cách đọc Lean, bắt đầu từ Mục 1.6.
7. “Tự kiểm tra” ở cuối mỗi mục: các câu hỏi ngắn, với đáp án ở cuối chương.
8. Ghi chú: lịch sử của các ý tưởng, chúng đi đến đâu trong toán học sau này, và các sách khác.
9. Một bản tóm tắt.
10. Bài tập trên một thang bốn bậc. Một sao (★) là một áp dụng trực tiếp của một mục. Hai sao (★★) cần chọn một phương pháp hay dùng hai mục cùng nhau. Ba sao (★★★) cần một ý tưởng, và một số bài có gợi ý. Bốn sao (★★★★) là các bài khó hơn, nhiều bài lấy từ các bài báo gốc. Mọi bài tập đều có lời giải hoặc gợi ý ở cuối chương của nó.

Một vài định lý được phát biểu không kèm chứng minh, vì chứng minh của chúng cần những công cụ khác hoặc cần cả một cuốn sách riêng. Định lý Carleson về chuỗi Fourier và cận với lũy thừa bậc nhất của đặc trưng của một trọng $A_2$ là hai định lý như vậy. Văn bản đánh dấu từng định lý đó và nói nơi tìm chứng minh của nó. Bốn chương kết thúc bằng một mục có tên bắt đầu bằng “Liên kết”. Mục đó cho thấy chỗ chương gặp một cuốn sách ngoài bao đóng. Các cuốn sách đó là N11 Phương trình eliptic, N36 và N37. Không mục nào về sau của cuốn sách này dùng một mục Liên kết.

## Cách đọc

Chứng minh là nội dung chính của cuốn sách này, và phần lớn chúng chứng minh một bất đẳng thức. Hãy đọc mỗi chứng minh với một cây bút chì, và đặt ba câu hỏi cho mỗi bất đẳng thức.

Thứ nhất, nó thay đổi theo tỉ lệ thế nào? Thay $f(x)$ bằng $f(rx)$ và xem hai vế thay đổi ra sao. Một bất đẳng thức trên toàn không gian chỉ có thể đúng với mọi $f$ nếu hai vế thay đổi theo cùng một thừa số. Phép thử này mất một phút, và nó tìm ra các số mũ duy nhất có thể xảy ra.

Thứ hai, điều gì xảy ra tại các điểm đầu mút? Một định lý cho $1 < p < \infty$ có một hằng số phụ thuộc vào $p$. Hãy hỏi nó tăng thế nào khi $p$ dần tới 1 và tới $\infty$, và điều gì đúng tại $p = 1$. Cận yếu, không gian BMO và không gian Hardy là ba câu trả lời cho câu hỏi này.

Thứ ba, toán tử đã được định nghĩa cho những hàm nào? Thường thì công thức chỉ có nghĩa với các hàm trơn. Khi đó bất đẳng thức mở rộng toán tử ra toàn bộ $L^p$, và nó không nói rằng công thức đúng ở đó. Điều ấy cần một cận cho một hàm cực đại, và nó là một định lý riêng.

Một vài hàm trở lại trong nhiều chương. Hãy thử mỗi định lý mới trên chúng.

- Hàm chỉ thị của $[0, 1]$, cho hàm cực đại, biến đổi Hilbert và các mảnh tần số.
- Lũy thừa $|x|^{-a}$ trên $\mathbb{R}^n$. Nó thuộc $L^p$ yếu với $ap = n$, không thuộc $L^p$ nào, và nó là một hàm trọng.
- Hàm $\log|x|$. Nó không bị chặn, và khoảng cách từ nó đến trung bình của nó trên một hình cầu thì bị chặn theo trung bình trên hình cầu đó.
- Hàm Gauss $e^{-\pi|x|^2}$, là biến đổi Fourier của chính nó. Nó cho dấu bằng trong một số bất đẳng thức.
- Hàm chỉ thị của một hình chữ nhật dài và mảnh, nhân với một sóng dọc theo nó. Các Chương 11 và 12 nói về các hàm như vậy và về nhiều phương mà chúng có thể có.

## Ký hiệu

$|E|$ là độ đo Lebesgue của một tập $E$ trong $\mathbb{R}^n$. $B_r(x)$ là hình cầu mở bán kính $r$ với tâm $x$. $Q$ là một hình lập phương có các cạnh song song với các trục, $\ell(Q)$ là độ dài cạnh của nó, và $2Q$ là hình lập phương cùng tâm và có cạnh gấp đôi. $f_Q$ là trung bình của $f$ trên $Q$. $1_E$ là hàm chỉ thị của $E$, và $\sigma$ là độ đo mặt trên một mặt cầu hoặc trên một mặt khác.

$\lVert f \rVert_p$ là chuẩn của $L^p(\mathbb{R}^n)$, và $p'$ là số mũ liên hợp, với $1/p + 1/p' = 1$. $d_f(\alpha)$ là độ đo của tập mà trên đó $|f| > \alpha$, và $\lVert f \rVert_{p,\infty}$ là cận trên đúng của $\alpha\,d_f(\alpha)^{1/p}$ trên các $\alpha > 0$. $Mf$ là hàm cực đại của N6: $Mf(x)$ là trung bình lớn nhất của $|f|$ trên các hình cầu có tâm $x$. $M_d f$ lấy các hình lập phương nhị phân thay cho các hình cầu.

Biến đổi Fourier là biến đổi của N8,
$$ \hat{f}(\xi) = \int_{\mathbb{R}^n} f(x)\,e^{-2\pi i x \cdot \xi} \, dx . $$
$H$ là biến đổi Hilbert, với nhân tử $-i\operatorname{sign}\xi$, và $R_j$ là phép biến đổi Riesz với nhân tử $-i\xi_j/|\xi|$. $T_m$ là toán tử với nhân tử $m$, nên $T_m f$ có biến đổi $m\hat{f}$. $\Delta_j f$ là mảnh của $f$ có các tần số ở gần $2^j$, còn $\Delta$ không có chỉ số là toán tử Laplace.

$H^1(\mathbb{R}^n)$ là không gian Hardy. Trong N8, cùng ký hiệu đó là một không gian Sobolev, mà ở đây được viết là $W^{1,2}(\mathbb{R}^n)$. Chữ $\lambda$ là tham số lớn của một tích phân dao động, và một độ cao là $\alpha$. Chữ $C$ là một hằng số có thể thay đổi từ dòng này sang dòng khác, và văn bản nói nó phụ thuộc vào những gì. Một tham chiếu như “N8, Mục 6.6” chỉ đến một mục của N8.

Đường tròn $\mathbb{T}$ là $\mathbb{R}/\mathbb{Z}$, nên các hàm của nó có chu kỳ 1, và các sóng của nó là $e^{2\pi ikx}$ với các số nguyên $k$. Trong N8 chu kỳ là $2\pi$. Phép đổi biến $\theta = 2\pi x$ đi từ cách này sang cách kia.

## Năm phần

Phần I, các Chương 1 và 2, có hai công cụ mà mọi chương sau dùng. Chương 1 nghiên cứu hàm cực đại trên các hình lập phương, với các độ đo tổng quát và tại điểm đầu mút $p = 1$. Chương 2 chứng minh các định lý của Riesz và Thorin và của Marcinkiewicz. Chúng biến hai cận thành mọi cận ở giữa. Phần II, các Chương 3 và 4, nói về các tích phân kỳ dị. Chương 3 chứng minh định lý của M. Riesz về biến đổi Hilbert, trên đường thẳng và trên đường tròn. Chương 4 cắt một hàm thành một phần tốt và một phần xấu, và chứng minh cột mốc.

Phần III, các Chương 5 và 6, cắt một hàm theo tần số. Chương 5 chứng minh rằng hàm bình phương của các mảnh có độ lớn của hàm trong $L^p$. Chương 6 quyết định những ký hiệu nào cho một toán tử bị chặn, bằng các định lý của Mikhlin và của Marcinkiewicz.

Phần IV, các Chương 7 đến 9, đi tới các điểm đầu mút và tới các hàm trọng. Chương 7 định nghĩa không gian BMO và chứng minh bất đẳng thức của John và Nirenberg. Chương 8 cắt một hàm của không gian Hardy thành các nguyên tử, và chứng minh rằng BMO là đối ngẫu của không gian này. Chương 9 tìm mọi hàm trọng mà với chúng hàm cực đại bị chặn.

Phần V, các Chương 10 đến 12, dùng độ cong. Chương 10 tìm độ lớn của một tích phân dao động, và cùng với nó là tốc độ giảm của biến đổi Fourier của một mặt. Chương 11 chứng minh định lý của Stein và Tomas: biến đổi Fourier của một hàm trong $L^p$ có một hạn chế lên một mặt cầu với một $p > 1$ nào đó. Chương 12 dựng tập Besicovitch có diện tích 0, và chứng minh định lý Fefferman về hình tròn ở đầu trang này.

## Các lộ trình đọc

Bạn có thể đọc cuốn sách theo thứ tự. Các lộ trình dưới đây ngắn hơn. Mỗi lộ trình chứa mọi mục mà các mục của nó dùng, và chương trình của @fig:n13-chapter-graph kiểm tra điều này theo từng mục.

- Cột mốc: các Mục 1.1 đến 1.4, 2.1 đến 2.5, 3.1 đến 3.3 và 4.1 đến 4.6.
- Lộ trình tới N22 Phương trình tiến hóa: các Chương 1 và 2, các Mục 3.1 đến 3.6, và các Chương 4 và 5. Sau đó đọc các Mục 6.1 đến 6.6, 10.1 đến 10.6 và 11.1 đến 11.5.
- Lộ trình tới N19 Giải tích vi địa phương: các Chương 1 và 2, các Mục 3.1 đến 3.6, và các Chương 4 và 5. Sau đó đọc các Mục 6.1 đến 6.6, 7.1 đến 7.4 và 10.1 đến 10.8.
- Lộ trình tới N29, N32 và N37: các Chương 1 đến 5 và 7 đến 9.
- Lộ trình tới N36 và tới T19 Phương pháp đường tròn: các Chương 1 và 2, và các Mục 3.1, 3.2, 4.1 đến 4.4 và 4.8. Sau đó đọc các Mục 5.1 đến 5.5 và 6.1 đến 6.3, và các Chương 10 đến 12.
- Một khóa học một học kỳ: các Chương 1 đến 4, và các Mục 5.1 đến 5.4, 6.1 đến 6.6 và 7.1 đến 7.5. Chương 12 có thể dùng làm một dự án.
