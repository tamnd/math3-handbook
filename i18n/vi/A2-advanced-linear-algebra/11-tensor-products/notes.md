---
title: Ghi chú
source: content/A2-advanced-linear-algebra/11-tensor-products/notes.md
source_hash: "ea96ea6f"
translator: agent
reviewed_by: ""
---

## Lịch sử

Tích Kronecker có trước tên gọi của nó. J. G. Zehfuss chứng minh công thức $\det(A \otimes B) = (\det A)^m (\det B)^n$ năm 1858, và K. Hensel gán tích này cho L. Kronecker, người đã dùng nó trong các bài giảng của mình. H. V. Henderson, F. Pukelsheim và S. R. Searle kể lại tên gọi này đã ở lại như thế nào [@henderson1983].

Định nghĩa bằng một tính chất phổ dụng không dùng tọa độ ra đời muộn hơn. H. Whitney định nghĩa tích tensor của hai nhóm abel năm 1938 như một thương của một nhóm tự do theo các quan hệ song tuyến tính [@whitney1938], đó là cách xây dựng của @sec:tp-construction. N. Bourbaki biến nó thành định nghĩa chuẩn cho môđun trong những năm 1940, và cuốn *Algebra* của S. Lang trình bày nó dưới dạng này [@lang2002, Chapter XVI].

F. L. Hitchcock định nghĩa hạng của một tensor nhiều chỉ số năm 1927 là số nhỏ nhất các tích trong một tổng cho ra tensor đó [@hitchcock1927].

Bài báo năm 1969 của V. Strassen có tiêu đề “Gaussian elimination is not optimal” (Phép khử Gauss không tối ưu) [@strassen1969]: với phép nhân ma trận nhanh, ông còn giải các hệ tuyến tính và nghịch đảo ma trận bằng $O(n^{2.81})$ phép tính. S. Winograd chứng minh năm 1971 rằng bảy tích là cần thiết với các ma trận $2 \times 2$ [@winograd1971]. Cuộc tìm kiếm $\omega$ sau đó, từ các thuật toán xấp xỉ của D. Bini và những người khác năm 1979 tới các cận của năm 2024 và 2025 [@vassilevskawilliams2024; @almanduan2025], là câu chuyện của @fig:tp-omega-bounds.

## Đi tiếp từ đây

Chương 12 dựng đại số ngoài bên trong các lũy thừa tensor $V \otimes \dots \otimes V$, như các tensor thay phiên của @exr:tp-sym-alt, và cho định thức như tác động của một toán tử lên lũy thừa ngoài cao nhất. Chương 14 dùng cấu trúc Kronecker của các ma trận sinh ra từ lưới, như toán tử Laplace của @exr:tp-kronecker-eigen. Tích tensor của các môđun trên vành, nơi cơ sở có thể không tồn tại và tích tensor có thể triệt tiêu các phần tử, xuất hiện trong A4 và A6. Phép mở rộng vô hướng của @sec:tp-extension là trường hợp đầu tiên của phép đổi trường cơ sở, thứ mà hình học đại số và lý thuyết số dùng ở khắp nơi.

## Sách khác

Cuốn *Advanced Linear Algebra* của S. Roman [@roman2008, Chapter 14] trình bày tích tensor của các không gian vectơ theo cùng tinh thần với chương này, với tính chất phổ dụng đi trước, rồi đi tiếp tới các đại số tensor. Cuốn *Tensors: Geometry and Applications* của J. M. Landsberg [@landsberg2012] là sách dành cho hạng và hạng biên của tensor và cho độ phức tạp của phép nhân ma trận. G. Golub và C. Van Loan [@golubvanloan2013, Chapter 12] trình bày tích Kronecker và đẳng thức vec trong tính toán số, và N. Higham [@higham2002, Chapter 23] phân tích sai số của phép nhân ma trận nhanh.
