---
title: "Ghi chú"
source: content/N24-integral-equations/02-fredholm-determinant/notes.md
source_hash: "1f6a6e5b"
translator: agent
reviewed_by: ""
---

## Lịch sử

Ivar Fredholm nghiên cứu bài toán Dirichlet ở Paris năm 1899. Ông công bố một báo cáo đầu tiên về các phương trình tích phân của mình năm 1900 và lý thuyết đầy đủ năm 1903 [@fredholm1903]. Trong đó ông đưa vào chuỗi $D(\lambda)$, và ông không nói mình đã tìm ra chuỗi ấy bằng cách nào. Chuỗi này giống một chuỗi mà Helge von Koch đã dùng cho các ma trận vô hạn năm 1892 [@vonkoch1892]. Chúng tôi lấy điều này từ bài tổng quan trong [@bornemann2010]. Các ước lượng của Fredholm cần bất đẳng thức cho định thức mà Jacques Hadamard công bố năm 1893 [@hadamard1893b]. Cùng năm đó, Hadamard công bố định lý của mình về các hàm nguyên có cấp hữu hạn [@hadamard1893], công cụ còn lại của chương này.

David Hilbert tiếp tục công trình này trong sáu bài báo từ năm 1904 đến năm 1910. Bài thứ nhất rút ra chuỗi từ các định thức của các ma trận hữu hạn, với công thức hình chữ nhật như trong @sec:fdet-opening, và chứng minh sự hội tụ [@hilbert1904]. Bài này cũng có chuỗi với các số 0 trên đường chéo. Torsten Carleman nghiên cứu tích $\prod_j (1 - \lambda \mu_j) e^{\lambda \mu_j}$ với các nhân trong $L^2$ [@carleman1921], và vì thế hàm $\det_2$ thường mang tên cả hai người. Năm 1918 Carleman cũng đã tìm ra một nhân liên tục mà toán tử của nó không thuộc lớp vết [@carleman1918].

Einar Hille và Jacob Tamarkin đưa ra các cận cho các trị riêng của các nhân trơn [@hilletamarkin1931], còn Frank Smithies đưa ra các cận cho các giá trị kỳ dị [@smithies1938]. Có nhiều định nghĩa của $\det(I + T)$, và tất cả đều cho cùng một số. Bài báo của Barry Simon dùng các vết của các lũy thừa ngoài của $T$ [@simon1977], còn @sec:fdet-trace-class đi qua $\det_2$. Folkmar Bornemann chỉ ra rằng các định thức của các ma trận cũng là một phương pháp số tốt [@bornemann2010].

## Đi tiếp từ đây

Chương 3 nghiên cứu độ lớn của các giá trị kỳ dị và các trị riêng của một nhân. Chương 5 dùng định lý luân phiên của @sec:fdet-alternative cho các phương trình tích phân của lý thuyết thế vị. Chương 7 dùng cùng định lý ấy cho các phương trình với nhân Cauchy.

Các quy tắc của @sec:fdet-trace-class trở lại trong Chương 10 và 11. Ở hai chương đó, toán tử là một tích của hai toán tử Hankel hoặc là một toán tử trên một đoạn dài ra, và định thức là một hàm của một tham số. Chương 12 trở lại với @alg:fdet-matrix và tìm tốc độ hội tụ của thuật toán.

## Sách khác

Cuốn [@lax2002] trình bày lý thuyết của Fredholm như một phần của giải tích hàm, và cũng có lớp vết và định lý Lidskii. Cuốn [@kress2014, Chương 2 đến 4] có lý thuyết về các toán tử compact, về các nhân kỳ dị yếu và về định lý luân phiên với một cặp không gian thay cho $C(X)$ và $L^2(X)$. Cuốn này không cần định thức. Cuốn [@simon2005, Chương 3 và 9] là tài liệu tham khảo cho $\det(I + T)$ và $\det_2$. Bài báo [@bornemann2010] dễ đọc sau chương này.

Trong Mathlib [@mathlib2026], một toán tử compact là `IsCompactOperator`, và một giới hạn của các toán tử compact là compact theo `isCompactOperator_of_tendsto`. Định lý luân phiên là `IsCompactOperator.hasEigenvalue_or_mem_resolventSet`, và `IsCompactOperator.hasEigenvalue_iff_mem_spectrum` nói rằng một giá trị phổ khác 0 là một trị riêng. @lem:fdet-sylvester là `Matrix.det_one_sub_mul_comm`, và với dấu cộng là `Matrix.det_one_add_mul_comm`. Đạo hàm của $\det(I + tA)$ tại $t = 0$ là `Matrix.derivative_det_one_add_X_smul`, và vết là tổng của các trị riêng theo `Matrix.trace_eq_sum_roots_charpoly`. Về độ lớn của một định thức có `Matrix.det_le`, với thừa số $n!$ chứ không phải với $n^{n/2}$. Mathlib không có bất đẳng thức Hadamard cho định thức, không có toán tử Hilbert-Schmidt hay toán tử lớp vết, không có định thức Fredholm và không có $\det_2$.
