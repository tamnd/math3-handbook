---
title: "Tóm tắt"
source: content/F13-proof-theory/08-fragments/summary.md
source_hash: "d6685113"
translator: agent
reviewed_by: ""
---

- Lý thuyết $\mathsf{I}\Sigma_n$ cho phép quy nạp cho các công thức có $n$ khối lượng từ không bị chặn luân phiên nhau, khối đầu tiên thuộc loại $\exists$ (@def:frag-sigma-induction). Phép quy nạp cho $\Sigma_n$, phép quy nạp cho $\Pi_n$ và nguyên lý số nhỏ nhất cho một trong hai lớp này chứng minh cùng các công thức (@thm:frag-induction-least).
- Phép thu thập tìm một cận chung cho các nhân chứng của hữu hạn số. Nó nằm giữa hai bậc của phép quy nạp (@thm:frag-collection), và không có hai bậc nào bằng nhau (@thm:frag-strict).
- Lý thuyết $\mathsf{I}\Sigma_1$ mã hóa các dãy hữu hạn và định nghĩa các hàm bằng đệ quy (@lem:frag-coding, @lem:frag-recursion). Vậy nó chứng minh mọi thứ mà $\mathsf{PRA}$ chứng minh (@thm:frag-pra-in-isigma).
- Dưới dạng một quy tắc của phép tính dãy suy diễn, phép quy nạp ngăn việc khử một số phép cắt. Các phép cắt này có công thức cắt thuộc lớp của phép quy nạp, và mọi phép cắt khác khử được (@thm:frag-free-cut).
- Phương pháp nhân chứng đọc một hàm đệ quy nguyên thủy từ một chứng minh như vậy (@lem:frag-witnessing). Một phép cắt trở thành một phép hợp và một phép quy nạp trở thành một phép đệ quy. Vậy $\mathsf{I}\Sigma_1$ và $\mathsf{PRA}$ chứng minh cùng các câu $\Pi_2$ (@thm:frag-parsons).
- Lý thuyết $\mathsf{I}\Sigma_{n + 1}$ chứng minh rằng $\mathsf{I}\Sigma_n$ phi mâu thuẫn (@thm:frag-consistency). Vậy các lý thuyết ấy khác nhau, và $\mathsf{PA}$ không có danh sách tiên đề hữu hạn nào (@cor:frag-not-finite).
- Các hàm mà $\mathsf{I}\Sigma_n$ chứng minh là toàn phần là các hàm có chương trình với thời gian bị chặn bởi $F_\alpha$ với $\alpha < e_{n - 1}$ (@thm:frag-classification). Thêm một lượng từ trong phép quy nạp thì tốn thêm một phép lấy lũy thừa của các số thứ tự.
- Các kết quả từng phần cho chương trình Hilbert đến từ tính bảo toàn: một chứng minh trong $\mathsf{I}\Sigma_1$ của một câu $\Pi_2$ biến đổi được thành một chứng minh bằng các phương tiện hữu hạn luận, nếu ta coi $\mathsf{PRA}$ là các phương tiện ấy.
- Một chương trình tìm lớp của một công thức theo dạng của nó (@alg:frag-classify), và một chương trình khác tính các nhân chứng từ một phép suy dẫn.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\Sigma_n$, $\Pi_n$ | các lớp công thức theo các lượng từ không bị chặn ở phía trước | @sec:frag-principles |
| $\Delta_1$ | vừa là $\Sigma_1$ vừa là $\Pi_1$, cả hai đều trong $\mathsf{I}\Sigma_1$ | @sec:frag-isigma-one |
| $\mathsf{I}\Sigma_n$, $\mathsf{I}\Pi_n$ | phép quy nạp cho các công thức của lớp | @sec:frag-principles |
| $\mathsf{L}\Sigma_n$, $\mathsf{L}\Pi_n$ | nguyên lý số nhỏ nhất cho lớp | @sec:frag-principles |
| $\mathsf{B}\Sigma_n$, $\mathsf{B}\Pi_n$ | phép thu thập cho lớp | @sec:frag-principles |
| $A_w$ | công thức $A$ với cận $w$ cho các lượng từ đầu tiên của nó | @sec:frag-principles |
| $\beta(c, d, i)$ | phần tử số $i$ của dãy có mã $c, d$ | @sec:frag-isigma-one |
| $\Sigma_n^+$, $\mathsf{I}\Sigma_n^+$ | lớp và lý thuyết có thêm ký hiệu cho các hàm đệ quy nguyên thủy | @sec:frag-isigma-one |
| $\Phi_n$ | tập mọi công thức $\Sigma_n$ và $\Pi_n$ | @sec:frag-free-cut |
| $\operatorname{rk}_\Phi(A)$ | hạng của $A$ trên lớp $\Phi$ | @sec:frag-free-cut |
| $\mathrm{Tr}_{\Sigma_n}$, $\mathrm{Tr}_{\Pi_n}$, $\mathrm{Tr}$ | các công thức chân lý cho các lớp và cho $\Phi_n$ | @sec:frag-consistency |
| $V(d)$ | dãy suy diễn cuối của phép suy dẫn $d$ đúng với mọi giá trị | @sec:frag-consistency |
| $e_n$, $t_i$ | các tháp số thứ tự: $e_0 = \omega$, $t_0 = \omega \cdot k$ | @sec:frag-functions |
| $\mathsf{J}(j)$ | tên cho một phép suy dẫn thực hiện phép quy nạp từng bước một | @sec:frag-functions |
| $W(a)$ | đường đi Hardy từ $\hat{\omega}^a$ kết thúc với mỗi số | @sec:frag-functions |
