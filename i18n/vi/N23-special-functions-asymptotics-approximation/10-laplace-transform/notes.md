---
title: "Ghi chú"
source: content/N23-special-functions-asymptotics-approximation/10-laplace-transform/notes.md
source_hash: "91502a13"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1823, Abel đặt câu hỏi về đường cong ứng với một thời gian trượt xuống cho trước [@oconnor1998ab], và một bài báo ngắn bằng tiếng Đức ra tiếp vào năm 1826. Bài báo ấy cho phép một lũy thừa bất kỳ giữa 0 và 1 trong nhân, nên có phương trình @eq:lopc-abel ở dạng đầy đủ [@abel1826c].

Oliver Heaviside tính với $p = \frac{d}{dt}$ như với một số. Năm 1893, ông công bố một bài báo về các toán tử như vậy trong vật lý, với các lũy thừa $p^m$ với mọi $m$ và với các chuỗi phân kỳ [@heaviside1893]. Bài nhận xét thời ấy nói rằng sự chính đáng của một phép tính như vậy chỉ có thể đến về sau, từ tính đúng đắn của kết quả. Thomas John I'Anson Bromwich đưa ra một lý do vào năm 1917. Ông giải các hệ tuyến tính với dữ liệu ban đầu cho trước bằng các tích phân trong mặt phẳng phức, và gọi phương pháp của mình là tương đương với các toán tử của Heaviside. Ông nói thêm rằng Cauchy đã đề xuất những nghiệm như vậy từ lâu trước đó [@bromwich1917]. Dạng hiện đại của biến đổi ra đời muộn hơn ta có thể nghĩ. Biến đổi này trở thành công cụ thường dùng của các kỹ sư sau phép tính của Heaviside, và các bài báo của Deakin kể lại việc đó diễn ra như thế nào [@deakin1982; @deakin1992].

Năm 1892, Mathias Lerch chứng minh rằng một hàm liên tục được xác định bởi biến đổi của nó. Năm 1903, ông chỉ ra rằng biến đổi không thể triệt tiêu trên một cấp số cộng vô hạn gồm các số dương, trừ khi biến đổi ấy đồng nhất bằng 0. Cũng bài báo ấy có một chứng minh mới của định lý Weierstrass về đa thức, và lập luận dựa trên định lý này [@lerch1903].

Emil Post tìm ra công thức với các đạo hàm vào năm 1930, trong một bài báo dài về các hàm $f(D)$ của toán tử $D = \frac{d}{dx}$. Ông dẫn Leibniz, Liouville, Riemann và Grünwald về các đạo hàm có cấp không phải số nguyên, và nói rằng Heaviside làm việc bằng trực giác vật lý chứ không bằng sự chặt chẽ toán học [@post1930]. David Widder làm yếu các điều kiện vào năm 1932, và suy ra định lý Bernstein từ công thức này, như @sec:lopc-monotone làm [@widder1932]. Serge Bernstein đã công bố nghiên cứu của mình vào năm 1929 [@bernstein1929]. Ông làm việc với các hàm có sai phân mọi cấp không âm; phép đổi $s$ thành $-s$ đưa từ các hàm ấy đến các hàm đơn điệu hoàn toàn. Định lý Hausdorff trong @exr:lopc-hausdorff là từ năm 1921 [@hausdorff1921].

Titchmarsh tìm ra định lý của mình về tích chập vào năm 1926, như một ứng dụng của một định lý về các không điểm của các hàm $\int_a^b e^{tz} f(t) \, dt$ [@titchmarsh1926].

Talbot và sinh viên của ông là J. S. Green dùng một đường lấy tích phân uốn cong vào giữa những năm 1950, và John Butcher có cùng ý tưởng một cách độc lập. Bài báo của Talbot ra năm 1979 [@talbot1979]. Weideman và Trefethen tính các parabol và hyperbol tốt nhất vào năm 2007 [@weidemantrefethen2007]. Lịch sử của các đường này có trong [@trefethenweideman2014, Mục 16].

## Đi tiếp từ đây

Chương 11 nghiên cứu biến đổi Mellin, tức là biến đổi Laplace ở cả hai phía của 0 sau phép thế $x = e^{-t}$. Các cực điểm của biến đổi ấy cho các khai triển, như điểm kỳ dị tại 0 trong @thm:lopc-large-time. Chương 13 xấp xỉ các hàm bằng các dãy nhân dương, và công thức Post-Widder là một ví dụ về một dãy như vậy.

Định lý Karamata trong Chương 4 là chiều ngược lại mà @prop:lopc-limits không cho: từ $F(s)$ ở gần 0 đến $f(t)$ khi $t$ lớn, dưới một điều kiện về dấu.

Trong xác suất, $F(s)$ với một độ đo xác suất thay cho $f(t) \, dt$ là trung bình của $e^{-sX}$ đối với một biến ngẫu nhiên $X \ge 0$. Định lý Bernstein nói những hàm nào là các trung bình như vậy. Hàm $e^{-s^a}$ của @exr:lopc-stable ứng với một luật ổn định. Trong lý thuyết các phương trình tiến hóa, $\frac{1}{s - A}$ là biến đổi của $e^{tA}$ đối với một toán tử $A$, và công thức Post-Widder trở thành $e^{tA} = \lim_{n \to \infty} \big( 1 - \frac tn A \big)^{-n-1}$.

## Sách khác

Cuốn sách của Widder [@widder1941] là tài liệu kinh điển. Trong cuốn ấy, Chương 2 có sự hội tụ và định lý Lerch, Chương 4 có các hàm đơn điệu hoàn toàn, và Chương 7 có phép nghịch đảo bằng các đạo hàm. Cuốn ấy làm việc với $\int e^{-st} \, d\alpha(t)$ đối với một hàm $\alpha$ có biến phân bị chặn trên mỗi khoảng hữu hạn, và cách này bao gồm cả các hàm lẫn các độ đo của chương này. Các bài báo [@post1930] và [@widder1932] được đọc tự do. Về phần tính toán, bài tổng quan [@trefethenweideman2014] về quy tắc hình thang là chỗ bắt đầu tốt nhất.

Thư viện Mathlib [@mathlib2026] có biến đổi Mellin (`mellin`) với một định lý nghịch đảo (`mellinInv_mellin_eq`), và tích chập (`MeasureTheory.convolution`). Mathlib có các hàm mà mọi đạo hàm đều không âm (`AbsolutelyMonotoneOn`), nhưng không có định lý Bernstein về độ đo. Trong Mathlib không có biến đổi Laplace dưới dạng một giới hạn trên $[0, T]$, không có định lý Lerch, và không có tích phân cấp $\alpha$.
