---
title: "Ghi chú"
source: content/N20-geometric-measure-theory/01-hausdorff-coverings/notes.md
source_hash: "b10efb9a"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1914, Carathéodory định nghĩa độ đo tuyến tính của một tập trong không gian với sự trợ giúp của các phép phủ nhỏ [@caratheodory1914]. Năm 1918, Hausdorff mở rộng cách xây dựng này cho các số mũ không phải là số nguyên [@hausdorff1918].

Phép đối xứng hóa mang tên Steiner. Bài báo năm 1838 của ông đưa ra các chứng minh cho bài toán đẳng chu, tức là câu hỏi về diện tích lớn nhất với độ dài cho trước [@steiner1838]. Bieberbach dùng đường kính thay cho độ dài: năm 1915 ông chứng minh rằng trong các tập phẳng có đường kính cho trước, hình tròn có diện tích lớn nhất [@bieberbach1915].

Bổ đề phủ của Vitali năm 1908 dành cho độ đo Lebesgue [@vitali1908]. Besicovitch công bố nguyên lý phủ của ông trong hai bài báo năm 1945 và 1946. Nhan đề của các bài báo nêu rõ mục đích của nó: đạo hàm tương đối của các hàm cộng tính [@besicovitch1945; @besicovitch1946]. Füredi và Loeb nghiên cứu hằng số tốt nhất trong định lý của ông [@furediloeb1994].

## Đi tiếp từ đây

Chương 3 tính $\mathcal{H}^m$ của các mặt cong bằng một tích phân, và Chương 4 dùng mật độ để nhận ra các tập trông giống như mặt. Chương 5 hỏi điều gì suy ra được nếu mật độ tồn tại hầu khắp nơi. Đạo hàm của một tập có chu vi hữu hạn trong Chương 6 là một độ đo Radon vectơ, và dạng cực của nó là pháp tuyến của tập đó. Các định lý về tính compact của các Chương 6, 9 và 10 đều bắt đầu bằng @thm:hcov-weak-compactness. Chương 11 dùng @prop:hcov-content-density.

N13 đưa định lý phủ theo một hướng khác, đến các hàm cực đại cho các độ đo tổng quát.

## Sách khác

Cuốn [@evansgariepy2015, Chapter 1] có các định lý phủ, đạo hàm của các độ đo Radon và hội tụ yếu, và [@evansgariepy2015, Chapter 2] có độ đo Hausdorff và bất đẳng thức đẳng kính. Cuốn [@mattila1995, Chapter 2] trình bày phép phủ và đạo hàm, và [@mattila1995, Chapter 6] trình bày các định lý về mật độ cho các độ đo Hausdorff. Tài liệu tham khảo chuẩn là cuốn sách của Federer, với lý thuyết độ đo tổng quát trong [@federer1969, Chapter 2]. Tập bài giảng [@simon1983a] đi tiếp đến các dòng, các varifold và tính chính quy của chúng.

Mathlib có độ đo Hausdorff, định lý phủ Besicovitch và đạo hàm của các độ đo suy ra từ nó [@mathlib2026]. @exr:hcov-lean so sánh độ đo Hausdorff của Mathlib với độ đo của chúng ta.
