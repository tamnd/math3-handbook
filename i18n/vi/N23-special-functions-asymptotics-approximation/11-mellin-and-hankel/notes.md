---
title: "Ghi chú"
source: content/N23-special-functions-asymptotics-approximation/11-mellin-and-hankel/notes.md
source_hash: "4a935149"
translator: agent
reviewed_by: ""
---

## Lịch sử

Biến đổi này mang tên nhà toán học Phần Lan Hjalmar Mellin, sống từ năm 1854 đến năm 1933. Trước đó, Riemann đã dùng biến đổi này trong luận văn của ông về hàm zeta [@flajoletgourdondumas1995]. Năm 1910, Mellin viết một bài tóm tắt các công trình của mình, với các hàm gamma và các hàm siêu bội là những ví dụ chính [@mellin1910; @watson1922, Mục 6.5].

De Bruijn và Knuth đưa phương pháp này vào việc phân tích thuật toán. Độ cao trung bình của một cây phẳng dẫn đến một tổng với hàm ước số $d(n)$ và hàm cơ sở $e^{-x^2}$. Chi phí của một phương pháp sắp xếp dẫn đến các tổng như $B(x)$ của @ex:melh-binary. Tổng $B(x)$ ứng với dãy số 1 liên tiếp dài nhất trong một dãy bit ngẫu nhiên. Năm 1995, Flajolet, Gourdon và Dumas tập hợp các ví dụ như vậy và trình bày phương pháp tổng quát, với từ điển giữa các số hạng và các cực điểm [@flajoletgourdondumas1995].

Ramanujan viết định lý bậc thầy của mình vào năm 1913, trong báo cáo quý đầu tiên gửi Đại học Madras. Báo cáo ấy không được công bố. Hardy trình bày định lý này trong các bài giảng của ông về Ramanujan, và chứng minh định lý bằng thặng dư, cho các hàm có cận @eq:melh-ramanujan-bound. Ông cũng thấy mối liên hệ với định lý Carlson [@olafssonpasquale2012].

Hankel viết luận văn của mình về các tích phân Fourier với hàm Bessel vào năm 1869, và luận văn ấy ra mắt năm 1875 [@hankel1875]. Ở đó ông thu được phép nghịch đảo như một trường hợp giới hạn của chuỗi Fourier-Bessel. Watson chứng minh phép nghịch đảo ấy cho các cấp thực $\nu \ge -\frac12$ và các hàm có biến phân bị chặn [@watson1922, Mục 14.3 và 14.4]. Tích phân của @prop:melh-lipschitz được Lipschitz công bố năm 1859 [@watson1922, Mục 13.2]. Công thức @eq:melh-weber của Weber là từ năm 1868 [@watson1922, Mục 13.31]. Năm 1873, Weber nối các tích phân của @prop:melh-disc với điện thế của một đĩa tròn tích điện [@watson1922, Mục 13.42].

## Đi tiếp từ đây

Tập T3 nghiên cứu các chuỗi Dirichlet có một phương trình hàm. Như trong @exr:melh-eta, một tính đối xứng của biến đổi và một tính đối xứng của hàm ở đó là cùng một tính chất. Biến đổi ngược trên một đường thẳng đứng cũng là bước đầu tiên thường dùng khi nghiên cứu các tổng $\sum_{n \le x} a_n$.

Trong một góc nhị diện, các hàm điều hòa $r^s \cos s\theta$ là các nghiệm sơ cấp của phương trình Laplace, với $r$ là khoảng cách đến cạnh của góc. Vậy biến đổi Mellin theo $r$ giải các bài toán trong một góc nhị diện, như biến đổi Fourier giải các bài toán trong một dải. Biến đổi Hankel làm việc tương tự cho các bài toán có tính đối xứng quanh một trục, chẳng hạn @ex:melh-layers. Trong quang học, sóng ở xa phía sau một thấu kính tròn là biến đổi Hankel cấp 0 của sóng trong thấu kính.

Phép thế $x = e^{-t}$ biến $f^*(s)$ thành biến đổi Laplace của $f(e^{-t})$, với tích phân lấy trên toàn bộ $\mathbb{R}$. Vậy mỗi định lý của Chương 10 về một phía của 0 có một dạng cho biến đổi Mellin của một hàm trên $(0, 1)$.

## Sách khác

Bài báo [@flajoletgourdondumas1995] là bước tiếp theo tốt nhất cho nửa đầu của chương. Bài báo ấy cần ít kiến thức chuẩn bị, và có nhiều ví dụ từ tổ hợp và lý thuyết số. Cuốn chuyên khảo [@titchmarsh1937] trình bày các biến đổi Mellin và Hankel bên cạnh biến đổi Fourier. Về các tích phân với hàm Bessel, nguồn chính vẫn là [@watson1922]. Trong cuốn ấy, Chương 13 có các tích phân từ 0 đến $\infty$, và Chương 14 có tích phân lặp của Hankel. Bài báo [@olafssonpasquale2012] mở đầu bằng một phần giới thiệu ngắn về định lý bậc thầy, rồi mở rộng định lý này cho các không gian đối xứng.

Thư viện Mathlib [@mathlib2026] có biến đổi Mellin (`mellin`) với dải hội tụ, các quy tắc cho $\lambda x$, $x^p$ và $x^c f(x)$, và định lý nghịch đảo (`mellinInv_mellin_eq`). Mathlib có biến đổi của một tổng các hàm mũ (`hasSum_mellin`), và từ đó có phương trình hàm của hàm zeta. Ta không tìm thấy định lý nào đưa một khai triển đến các cực điểm, không có định lý bậc thầy Ramanujan và không có biến đổi Hankel.
