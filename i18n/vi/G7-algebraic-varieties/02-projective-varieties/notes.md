---
title: "Ghi chú"
source: content/G7-algebraic-varieties/02-projective-varieties/notes.md
source_hash: "d5dd81f6"
translator: agent
reviewed_by: ""
---

## Lịch sử

Trong chuyên luận năm 1822 của mình, Jean-Victor Poncelet nghiên cứu các tính chất của các hình được phép chiếu xuyên tâm giữ nguyên [@poncelet1822]. Ông dùng các điểm ở vô cực và các điểm ảo như thể chúng là các điểm thông thường. Năm 1827 August Ferdinand Möbius mô tả mỗi điểm của mặt phẳng bằng ba khối lượng đặt tại các đỉnh của một tam giác [@mobius1827]. Chỉ các tỉ số của các khối lượng là quan trọng, nên đây là các tọa độ thuần nhất, và phần (b) của @fig:pvar-five cho thấy chúng. Julius Plücker dùng các giá trị của ba hàm tuyến tính làm tọa độ trong cuốn sách năm 1835 của ông, và áp dụng chúng cho các đường cong bậc $3$ [@plucker1835]. Năm 1865 ông mô tả một đường thẳng trong không gian bằng sáu tọa độ thuần nhất [@plucker1865].

## Đi tiếp từ đây

Chương 3 định nghĩa các ánh xạ giữa các đa tạp xạ ảnh và chứng tỏ rằng đường conic $xz = y^2$ đẳng cấu với một đường thẳng. Chương 6 nghiên cứu các điểm kỳ dị của các đường cong phẳng, trong đó có các điểm lùi. Chương 7 hoàn thiện @prop:pvar-line-hypersurface: hai đường cong phẳng bậc $d$ và $e$ không có thành phần chung gặp nhau tại $de$ điểm, đếm cả bội. Chương 10 biến tập các đường thẳng của $\mathbb{P}^3$ thành một đa tạp xạ ảnh, và ở đó ba đường thẳng chéo nhau của @exr:pvar-transversals trở lại.

G2 Hình học cổ điển trình bày mặt phẳng xạ ảnh bằng các hình vẽ và các tiên đề, và Chương 8 của nó chứng minh định lý của @exr:pvar-pappus. Các đường conic trong các Chương 6 và 9 của nó là các ví dụ đầu tiên về các đa tạp của cuốn sách này. T4 Đường cong elliptic dùng mặt phẳng xạ ảnh cho các đường cong bậc ba, trong đó điểm $[0 : 1 : 0]$ ở vô cực là phần tử không của luật nhóm.

Trong Mathlib [@mathlib2026] không gian xạ ảnh là `Projectivization`, và các dạng là `MvPolynomial.IsHomogeneous`. @lem:pvar-radical là `Ideal.IsHomogeneous.radical`. @thm:pvar-nullstellensatz không có trong thư viện dưới dạng này.

## Sách khác

Reid bắt đầu với các đường conic phẳng và đường conic đi qua năm điểm, và chuyển sang các đa tạp xạ ảnh trong Mục 5 [@reid1988]. Shafarevich trình bày các đa tạp xạ ảnh cùng với các tập con mở của chúng trong Chương I, Mục 4 [@shafarevich2013]. Bài giảng 1 của [@harris1992] chứa đường bậc ba xoắn và định lý của @exr:pvar-rational-normal-curve. Cuốn sách nhỏ của Hartshorne [@hartshorne1967] xây dựng mặt phẳng xạ ảnh từ các tiên đề và chứng minh định lý của @exr:pvar-pappus. Fulton trình bày các đa tạp xạ ảnh trong Chương 4 và định lý Bézout cho các đường cong phẳng xạ ảnh trong Chương 5, và cho vài trăm bài toán [@fulton1969].
