---
title: "Ghi chú"
source: content/G26-convex-geometry/05-brunn-minkowski/notes.md
source_hash: "3590b5c3"
translator: agent
reviewed_by: ""
---

## Lịch sử

Chứng minh @thm:brmk-compact bằng một nhát cắt bởi siêu phẳng là theo cách của Hadwiger và Ohmann [@hadwigerohmann1956]. Figalli, Maggi và Pratelli thấy ở nền tảng của chứng minh này một lập luận vận chuyển khối lượng trong một chiều [@figallimaggipratelli2009, Section 1].

Branko Grünbaum chứng minh @thm:brmk-grunbaum năm 1960 [@grunbaum1960]. Ông xem trường hợp phẳng, với cận $\frac49$, là điều đã biết rõ, và mục đích chính của ông là bước sang số chiều cao hơn. Ông nhận xét rằng dễ tìm được các ví dụ cho thấy các cận là tốt nhất có thể [@grunbaum1960, Remark (i)].

C. A. Rogers và G. C. Shephard chứng minh cận trên cho vật thể hiệu năm 1957 [@rogersshephard1957]. Kuperberg dùng cận này trong chứng minh Hệ quả 1.8 của ông, một cận dưới cho tích thể tích của một vật thể lồi và vật thể cực của nó [@kuperberg2008]. Abardia-Evéquoz và Saorín Gómez đặc trưng vật thể hiệu bằng bất đẳng thức này [@abardiasaoringomez2017, Corollary 1.2]. Với $n \ge 2$, xét các ánh xạ liên tục từ các vật thể lồi vào các vật thể đối xứng qua $0$, giao hoán với các ánh xạ tuyến tính khả nghịch và thỏa mãn một bất đẳng thức loại này. Các ánh xạ như vậy chỉ gồm các ánh xạ $K \mapsto \lambda (K - K)$ với $\lambda \ge 0$.

@thm:brmk-stability, ở dạng định lượng, là của Figalli, Maggi và Pratelli [@figallimaggipratelli2009]. Họ dựa trên chứng minh trước đó của chính họ cho một bất đẳng thức đẳng chu định lượng bằng vận chuyển khối lượng [@figallimaggipratelli2010]. Barthe chứng minh một dạng ngược của bất đẳng thức Brascamp và Lieb bằng các ánh xạ bảo toàn độ đo của Brenier. Ông nhận xét rằng bất đẳng thức Prékopa và Leindler là một trường hợp của nó [@barthe1998, Remark 2].

## Đi tiếp từ đây

Bất đẳng thức Brunn và Minkowski có vị trí chính trong cuốn N20, nơi nó được chứng minh cùng với bất đẳng thức đẳng chu. Chương này đưa ra chứng minh riêng, vì các chương sau cần trường hợp dấu bằng xảy ra cho các vật thể lồi. Cuốn N20 cũng là nơi trình bày dạng hàm của Prékopa và Leindler, trong Mục 7.4 của nó. Cuốn G42 Hình học lồi tiệm cận nghiên cứu các vật thể lồi trong số chiều cao.

Chương 6 và Chương 11 dùng @thm:brmk-equality và @thm:brmk-first. Chương 7 dùng @thm:brmk-compact, @thm:brmk-sections và @thm:brmk-equality trên đường đến bất đẳng thức Alexandrov-Fenchel. Chương 8 so sánh dung lượng Minkowski với diện tích mặt và chứng minh bất đẳng thức đẳng chu. Chương 10 dùng định lý Brunn về thiết diện và trường hợp dấu bằng xảy ra.

Mathlib [@mathlib2026] có bất đẳng thức giữa các trung bình có trọng số, `Real.geom_mean_le_arith_mean_weighted`, mà @lem:brmk-means dùng đến, và `Convex.addHaar_frontier`, nói rằng biên của một tập lồi có độ đo $0$. Tìm trong Mathlib các tên Brunn, Prekopa và Leindler chỉ thấy tên một cuốn sách trong một chú thích. Vậy Mathlib không có bất đẳng thức Brunn-Minkowski, và @exr:brmk-lean-boxes chứng minh trường hợp các đoạn và các hộp.

## Sách khác

Bài giảng mở của Hug và Weil [@hugweil2011] ghi ngày 24 tháng 1 năm 2011. Bài giảng này chứng minh bất đẳng thức cho các vật thể lồi cùng trường hợp dấu bằng xảy ra ở Định lý 3.4.2, bằng quy nạp theo số chiều với các thiết diện. Sách của họ [@hugweil2020] là một giáo trình nhập môn về vật thể lồi.
