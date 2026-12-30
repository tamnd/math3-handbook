---
title: "Giải tích không trơn và giải tích biến phân"
source: content/C17-convex-analysis/06-variational-analysis/index.md
source_hash: "cd82db96"
translator: agent
reviewed_by: ""
---

Nhiều bài toán tối ưu dẫn đến các hàm không lồi cũng không trơn. Ví dụ là giá trị lớn nhất của hữu hạn hàm trơn, khoảng cách tới một mặt cầu, và sai số bình phương tối thiểu xét trên các vectơ có nhiều nhất $s$ thành phần khác không. Tại một điểm mà hàm như vậy không có đạo hàm, các dưới gradient của Chương 3 thường không tồn tại. Chương này xây dựng hai phép tính thay cho chúng. Phép tính thứ nhất dùng các tập độ dốc lồi của Clarke. Phép tính thứ hai dùng giới hạn của các độ dốc địa phương từ phía dưới, và cho các tập nhỏ hơn, không nhất thiết lồi. @fig:vrnl-saddle cho thấy hai tập đó với ví dụ đầu tiên của @sec:vrnl-opening.

::: figure fig:vrnl-saddle {fig=c17-vrnl-saddle width=0.95}
(a) Mặt phẳng của $x$ cho $f(x) = \lvert x_1 \rvert - \lvert x_2 \rvert$, với các đường mức của $f$ và gradient trong mỗi góc phần tư (các mũi tên). Trong miền tô màu, $f < 0$. Miền này chứa trục $x_2$ bỏ đi điểm $0$, nên $f$ giảm từ $0$ theo cả hai chiều dọc trục này. (b) Trong mặt phẳng các độ dốc, dưới vi phân Clarke $[-1, 1]^2$ (tô màu) chứa $0$. Dưới vi phân giới hạn $[-1, 1] \times \{ -1, 1 \}$ (hai đoạn dày) thì không.
:::

Với các công cụ này, ta chứng minh một nguyên lý thay cho phép tách, và ta kiểm tra tính ổn định của các phương trình và của các hệ ràng buộc. Ta cũng chuyển qua giới hạn trong các bài toán cực tiểu hóa, và chứng minh rằng các phương pháp giảm hội tụ khi hàm thỏa mãn bất đẳng thức KL.

Các chương trình nằm trong `examples/C17/variational/`.

## Mục tiêu

Sau chương này bạn có thể:

- tính các dưới vi phân Clarke, và dùng quy tắc tổng cùng định lý giá trị trung bình của Lebourg;
- tính các nón pháp tuyến và các dưới gradient Fréchet và giới hạn, và dùng nguyên lý cực trị cùng quy tắc tổng cho các dưới gradient giới hạn;
- chứng minh tính chính quy mêtric của một ánh xạ có đạo hàm là toàn ánh, và suy ra các không gian tiếp xúc và các nhân tử Lagrange trong các không gian Banach;
- xác định tính chính quy mêtric trong hữu hạn chiều bằng đối đạo hàm, và liên hệ nó với điều kiện Mangasarian-Fromovitz;
- tính các giới hạn epi, và chuyển qua giới hạn trong các giá trị nhỏ nhất, trong các bao Moreau và trong các hàm liên hợp;
- chứng minh rằng một dãy sinh bởi phương pháp giảm cho một hàm KL có độ dài hữu hạn, và áp dụng điều này cho bình phương tối thiểu thưa.

## Kiến thức cần có

Từ Chương 1, bạn cần phép tách (@thm:csep-separation). Từ Chương 2, bạn cần lớp $\Gamma_0$ (@def:lcvf-gamma-zero), các trên đồ thị đóng (@prop:lcvf-closure), tính liên tục Lipschitz địa phương (@thm:lcvf-lipschitz) và định lý Fenchel-Moreau (@thm:lcvf-fenchel-moreau). Từ Chương 3, bạn cần nguyên lý biến phân Ekeland (@thm:cvsd-ekeland) và quy tắc tổng (@thm:cvsd-sum-rule). Từ C4, bạn cần nón tiếp xúc và nón pháp tuyến (@def:kkt-tangent-cone, @def:kkt-normal-cone), điều kiện Mangasarian-Fromovitz (@def:kkt-mfcq), định lý Gordan (@cor:cvxs-gordan) và định lý Carathéodory (@thm:cvxs-caratheodory). Bạn cũng cần bổ đề giảm (@thm:cvxf-descent-lemma), bao Moreau (@def:prox-moreau-envelope) và bất đẳng thức KL (@sec:ncvx-pl) của C4. Từ N3, bạn cần đạo hàm ngặt (@def:bder-strict). Từ N7, bạn cần định lý ánh xạ mở (@thm:omap-open-mapping), định lý Hahn-Banach (@thm:hahn-dominated) và định lý Banach-Alaoglu (@thm:wtop-alaoglu). Từ N6, bạn cần đối ngẫu của $C_0(X)$ (@thm:rmk-dual).

Các vô hướng là số thực. Với một không gian Banach $X$, ta viết $\langle v, \xi \rangle$ cho giá trị của $\xi \in X^*$ tại $v \in X$. Trong $\mathbb{R}^n$ đây là tích vô hướng. Các hàm nhận giá trị trong $(-\infty, +\infty]$, và $\iota_C$ là hàm chỉ của một tập $C$: nó bằng $0$ trên $C$ và bằng $+\infty$ ngoài $C$.
