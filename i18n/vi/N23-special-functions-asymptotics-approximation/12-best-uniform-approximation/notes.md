---
title: "Ghi chú"
source: content/N23-special-functions-asymptotics-approximation/12-best-uniform-approximation/notes.md
source_hash: "98e6dd26"
translator: agent
reviewed_by: ""
---

## Lịch sử

Câu chuyện về luận văn năm 1854 của Chebyshev, viết về các cơ cấu thanh truyền của máy hơi nước [@chebyshev1854], có trong phần ghi chú của N3. De la Vallée Poussin giảng về xấp xỉ bằng các đa thức và bằng các đa thức lượng giác, và các bài giảng ấy ra mắt thành sách năm 1919 [@delavalleepoussin1919]. Cận dưới của @prop:chba-lower-bound mang tên ông trong nhiều cuốn sách.

Haar tìm ra điều kiện của mình năm 1918 [@haar1918]. Năm 1956, Mairhuber chỉ ra rằng nếu miền xác định là một tập compact trong $\mathbb{R}^m$, thì các không gian như vậy có số chiều ít nhất là 2 chỉ tồn tại trên các tập con của một đường tròn [@mairhuber1956]. Ba năm sau, Curtis bỏ được điều kiện này về miền xác định [@curtis1959].

Remez công bố thuật toán của mình năm 1934 [@remez1934]. Tiêu chuẩn Kolmogorov có trong một bài báo năm 1948 [@kolmogorov1948].

Trong những năm 1910, Bernstein và những người khác nghiên cứu các đa thức tốt nhất cho $|x|$ và thấy rằng sai số có cỡ $\frac1n$ [@filip2018, Mục 7]. Bài báo năm 1964 của Newman dài bốn trang [@newman1964]. Varga, Ruttan và Carpenter tính các xấp xỉ hữu tỉ tốt nhất với 200 chữ số thập phân, và từ các số ấy nêu giả thuyết về giới hạn @eq:chba-stahl. Họ làm việc với căn bậc hai trên $[0, 1]$ và dùng $E_{2n,2n}(|x|) = E_{n,n}(\sqrt x)$, như trong @exr:chba-root [@filip2018, Mục 7]. Chứng minh của Stahl ra mắt bằng tiếng Nga năm 1992 và bằng tiếng Anh năm 1993 [@stahl1993a].

## Đi tiếp từ đây

Chương sau hỏi $E_n(f)$ giảm nhanh đến đâu. Câu trả lời phụ thuộc độ trơn của $f$. Xấp xỉ trung bình tốt nhất trở lại ở đó như một công cụ: nó cho hằng số tốt nhất đối với các hàm có đạo hàm bị chặn. Tốc độ $e^{-\pi \sqrt n}$ chứa căn bậc hai và xấp xỉ hữu tỉ nói chung thuộc về N39, tập về xấp xỉ hữu tỉ.

Trong một không gian Hilbert, xấp xỉ tốt nhất là hình chiếu trực giao. Phép chiếu này tuyến tính, và ở đó tính duy nhất mạnh không đúng với $f \notin V$. Nếu $p$ là xấp xỉ tốt nhất của $f$, thì $\lVert f - q \rVert^2 = \lVert f - p \rVert^2 + \lVert p - q \rVert^2$, nên ở gần $p$ khoảng cách chỉ tăng như $\lVert p - q \rVert^2$. Chuẩn max có các tính chất ngược lại.

Tính đối ngẫu của @thm:chba-duality là dạng hữu hạn của một nguyên lý tổng quát. Đối với một hàm trên một tập hữu hạn, khoảng cách và các trọng số là hai phía của một cặp bài toán quy hoạch tuyến tính.

## Sách khác

Cuốn sách của Cheney [@cheney1966] là một tài liệu nhập môn kinh điển về các họ tuyến tính và các hàm hữu tỉ, cùng với các thuật toán. Cuốn sách của Trefethen [@trefethen2019] kể cùng câu chuyện ấy từ phía tính toán. Trong cuốn này, Chương 10 nói về xấp xỉ tốt nhất, và các Chương 23 đến 25 nói về các hàm hữu tỉ. Về một lý thuyết có hệ thống với các định lý thuận, các định lý ngược và các hàm spline, xem [@devorelorentz1993].

Thư viện Mathlib [@mathlib2026] có các đa thức Chebyshev cùng với các không điểm và các điểm cực trị của chúng, cận của hệ số bậc cao nhất (`Polynomial.Chebyshev.leadingCoeff_le_of_forall_abs_le_one`) và cận của @thm:chba-growth cho các đa thức thực bị chặn trên cả đoạn (`Polynomial.Chebyshev.eval_iterate_derivative_le_of_forall_abs_le_one`). Ở đó ta không tìm thấy không gian Haar, cũng không tìm thấy định lý nào về sự luân phiên hay về xấp xỉ hữu tỉ.
