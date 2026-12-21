---
title: "Ghi chú"
source: content/G5-algebraic-topology/11-poincare-duality/notes.md
source_hash: "c6d4bbbe"
translator: agent
reviewed_by: ""
---

## Lịch sử

Poincaré phát biểu đối ngẫu $b_k = b_{n-k}$ cho các đa tạp đóng định hướng được trong Analysis situs năm 1895 [@poincare1895]. Heegaard phê phán chứng minh và các định nghĩa vào năm 1898. Poincaré trả lời trong phần bổ sung thứ nhất năm 1899 bằng các ô đối ngẫu của Mục 11.1, và ông so sánh các ma trận liên thuộc của một phép tam giác phân và của phép tam giác phân đối ngẫu của nó [@poincare1899b]. Các hệ số xoắn đến sau, trong phần bổ sung thứ hai, và cùng với chúng là đối ngẫu của phần xoắn ở các bậc $k$ và $n - k - 1$ mà @cor:pdual-betti-symmetry chứng minh.

Các bài giảng Colloquium năm 1922 của Veblen đưa ra trình bày có hệ thống đầu tiên của lý thuyết tổ hợp, với đối ngẫu cho các đa tạp được cho bởi các phức [@veblen1922]. Cùng năm đó, Alexander chứng minh một đối ngẫu cho phần bù của một phức trong một mặt cầu, mở rộng định lý tách của Jordan và Brouwer [@alexander1922]. Lefschetz xây dựng giao của các chu trình vào năm 1926, mở rộng đối ngẫu cho các đa tạp có biên, và dùng nó để đếm các điểm bất động [@lefschetz1926]. De Rham chứng minh vào năm 1931 rằng các chu kỳ của các dạng đóng cho đối đồng điều thực của một đa tạp trơn [@derham1931], đó là định lý của Mục 11.7.

Tích cap xuất hiện cùng tích cup trong bài báo năm 1938 của Whitney [@whitney1938b]. Chứng minh ở Mục 11.5, bằng giá compact và quy nạp trên các tập mở, áp dụng được cho các đa tạp tôpô không có phép tam giác phân.

## Đi tiếp từ đây

Chương 12 đếm các điểm bất động bằng các vết. Trên một đa tạp đóng đã định hướng, số Lefschetz của một ánh xạ là số giao của đồ thị của nó với đường chéo, nhờ đối ngẫu trên $M \times M$. G6 dùng dạng giao trên $H_1$ của một mặt đóng cho các chu kỳ của các dạng chỉnh hình. Tôpô vi phân định nghĩa bậc và các số giao của các đa tạp con bằng tính hoành, và đồng nhất chúng với các phép ghép cặp của chương này. Đẳng cấu Thom của một phân thớ vectơ tổng quát hóa @thm:pdual-duality, và ký số của dạng giao là một số đặc trưng của một đa tạp $4$ chiều.

Trong Mathlib [@mathlib2026], định thức là `Matrix.det` và các dạng song tuyến tính không suy biến là `LinearMap.BilinForm.Nondegenerate`. Các định hướng của một không gian vectơ thực, tức bức tranh địa phương của @def:pdual-orientation, là `Orientation`. Đối đồng điều kỳ dị, tích cap, lớp cơ bản và đối ngẫu Poincaré hiện chưa có trong Mathlib.

## Sách khác

Hatcher [@hatcher2002, Section 3.3] chứng minh đối ngẫu bằng giá compact, như chương này, và trình bày các định hướng bằng phủ $M_R$. Bredon [@bredon1993, Chapter VI] trình bày tích cap và đối ngẫu, cùng với tích giao và định lý điểm bất động Lefschetz trong cùng chương đó.
