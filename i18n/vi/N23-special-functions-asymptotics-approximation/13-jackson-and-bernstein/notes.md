---
title: "Ghi chú"
source: content/N23-special-functions-asymptotics-approximation/13-jackson-and-bernstein/notes.md
source_hash: "4bf368cd"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1912, Bernstein đưa ra chứng minh ngắn của định lý Weierstrass bằng các đa thức $B_n f$ và một lập luận xác suất [@bernstein1912]. Cùng năm đó, Jackson công bố các cận của mình cho xấp xỉ bằng các tổng lượng giác và bằng các đa thức [@jackson1912]. Bài báo dài của Bernstein về $|x|$ ra mắt năm 1914 [@bernstein1914b]. Trong đó có chứng minh rằng $n E_n(|x|)$ có giới hạn.

Marcel Riesz tìm ra công thức cho đạo hàm năm 1914 và từ đó rút ra một số bất đẳng thức cho các đa thức [@rieszm1914]. Bài báo của V. A. Markov về các đạo hàm cấp cao ra mắt trong bản dịch tiếng Đức năm 1916 [@markoff1916]. Lớp hàm ứng với số mũ 1 mang tên Zygmund, người đã nghiên cứu lớp này trong một bài báo về các hàm trơn năm 1945 [@zygmund1945].

Varga và Carpenter giải quyết câu hỏi về $\frac{1}{2\sqrt\pi}$ năm 1985 bằng các cận được chứng minh từ cả hai phía [@vargacarpenter1985]. Chỉ riêng các số $n E_n(|x|)$ tính được thì không chứng minh được một điều như vậy. Các số này tăng chậm đến mức tại $n = 104$ chúng vẫn còn dưới $0.28016$.

## Đi tiếp từ đây

Ba nhân dương xuất hiện trong chương này: các đa thức Bernstein, nhân Fejér và nhân Jackson. Trong mỗi trường hợp, trung bình của $|t|$ hoặc $t^2$ đối với nhân cho ta tốc độ, như đối với các nhân trong Chương 10.

Phương pháp các khối đi xa hơn chương này nhiều. Các tổng của những mảnh có tần số gần $2^k$ mô tả nhiều không gian hàm trơn, và N13 xây dựng lý thuyết Littlewood và Paley trên các tổng ấy. Nếu ta đo các sai số trong $L^p$ rồi cộng lại với các trọng số, ta được các không gian Besov. Tốc độ đối với các hàm hữu tỉ thuộc về N39. Ở đó $|x|$ không còn là một hàm chậm nữa, như @thm:chba-newman cho thấy.

Các hàm spline, tức là các hàm ghép từ những mảnh đa thức, cũng có các định lý thuận và các định lý ngược. Số mảnh thay cho bậc. Đây là cơ sở của các phương pháp số với phần tử hữu hạn.

## Sách khác

Cuốn sách của DeVore và Lorentz [@devorelorentz1993] là tài liệu chuẩn về nội dung của chương này. Trong đó có các hằng số tốt nhất, định lý Timan, sự bão hòa và các hàm spline. Cheney [@cheney1966] chứng minh các định lý của Jackson theo lối một giáo trình. Về các hàm chỉnh hình và về các tốc độ có thể nhìn thấy trên máy tính, bạn hãy đọc Trefethen [@trefethen2019, Chương 7 và 8].

Thư viện Mathlib [@mathlib2026] có sự hội tụ đều của các đa thức Bernstein (`bernsteinApproximation_uniform`), định lý Weierstrass (`exists_polynomial_near_of_continuousOn`) và các cận cho những đạo hàm của một đa thức tại các điểm nằm ngoài $(-1, 1)$ (`Polynomial.Chebyshev.eval_iterate_derivative_le_of_forall_abs_le_one`). Ta không tìm thấy môđun liên tục, tốc độ xấp xỉ hay định lý ngược nào ở đó.
