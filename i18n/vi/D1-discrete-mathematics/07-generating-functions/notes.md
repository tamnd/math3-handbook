---
title: Ghi chú
source: content/D1-discrete-mathematics/07-generating-functions/notes.md
source_hash: "09516818"
translator: agent
reviewed_by: ""
---

## Lịch sử

A. de Moivre dùng chuỗi vào những năm 1720 để giải các hệ thức truy hồi tuyến tính, phương pháp của Mục 3. L. Euler biến phương pháp này thành một công cụ đếm. Năm 1748, cả một chương trong cuốn Introductio in analysin infinitorum [@euler1748] của ông bàn về phân hoạch các số. Ở đó ông tìm ra tích của @thm:euler-partition-product và chứng minh @thm:odd-equals-distinct bằng phép giản ước của Mục 5. Ông cũng tìm ra định lý số ngũ giác của @exr:gf-pentagonal bằng cách tính nhiều số hạng, và ông cần thêm vài năm nữa để chứng minh nó. P. S. Laplace đặt tên “hàm sinh” trong công trình về xác suất của ông vào đầu thế kỷ mười chín.

Euler đếm các phép tam giác phân một đa giác lồi vào những năm 1750, và J. A. von Segner tìm ra quy tắc @eq:gf-catalan-rule cho chúng. E. Catalan nghiên cứu các cách đặt dấu ngoặc của một tích năm 1838 [@catalan1838], và các số này mang tên ông từ thế kỷ hai mươi. Cuốn sách của R. P. Stanley [@stanley2015] tập hợp hơn hai trăm họ đối tượng được đếm bởi $C_n$, cùng lịch sử của chúng.

Các song ánh đến muộn hơn các chuỗi. J. W. L. Glaisher đưa ra ánh xạ của @fig:gf-glaisher năm 1883 [@glaisher1883], cùng các đẳng thức khác cùng loại, như trong @exr:gf-glaisher-three. F. Franklin chứng minh định lý số ngũ giác bằng song ánh của @exr:gf-pentagonal năm 1881 [@franklin1881]. G. H. Hardy và S. Ramanujan tìm ra tốc độ tăng của $p(n)$ năm 1918 [@hardyramanujan1918]. P. A. MacMahon tính tay $p(n)$ tới $n = 200$ để kiểm tra công thức của họ, và Ramanujan nhận ra tính chia hết của @exr:gf-partitions-compute trong bảng này.

## Đi tiếp từ đây

Chương 8 quay lại các phân hoạch tập hợp của Mục 6 và các phân hoạch số nguyên của Mục 5. Chương này nghiên cứu các số Stirling, các số Bell của @exr:gf-bell-egf và phân hoạch liên hợp của một phân hoạch, là phép phản xạ biểu đồ Ferrers của nó. Chương 11 đếm các cây có gốc và quay lại các cây nhị phân của Mục 4. Trong xác suất, một biến ngẫu nhiên nhận giá trị trong $\{0, 1, 2, \dots\}$ có chuỗi $\sum_n P(X = n) x^n$, và tổng của các biến độc lập nhân các chuỗi của chúng như trong @ex:gf-dice. Trong phân tích thuật toán, tốc độ tăng của các hệ số đến từ các điểm kỳ dị của hàm, ý tưởng của Mục 7. Trong lý thuyết số, các chuỗi của Mục 5 dẫn tới các dạng modular, giải thích tính chia hết mà Ramanujan tìm ra. Mathlib có chuỗi lũy thừa hình thức dưới tên `PowerSeries`, cùng các định lý về `catalan` và `Nat.Partition` mà bài tập Lean dùng.

## Sách khác

[@graham1994, Chapter 7] là một chương dài về hàm sinh với nhiều bài toán giải mẫu, trong đó có bài đổi một đô la và các số Catalan. [@wilf2006] là một cuốn sách ngắn về cùng phương pháp, có thể tải tự do, và nó bàn cả hai loại chuỗi. [@levin2019] có một mục về hàm sinh ở mức của Mục 1 tới Mục 3. [@stanley2012, Chapter 1] xây dựng chuỗi lũy thừa hình thức một cách cẩn thận và bàn về phân hoạch và chuỗi mũ ở mức cao hơn. [@andrews1976] là giáo trình chuẩn về phân hoạch số nguyên, từ các tích của Euler tới công trình của Hardy và Ramanujan. [@stanley2015] là tài liệu tham khảo về các số Catalan, với bài tập cho mỗi họ.
