---
title: "Ghi chú"
source: content/P8-high-dimensional-probability/02-random-vectors/notes.md
source_hash: "2f991e42"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1860, James Clerk Maxwell suy ra phân phối chuẩn cho các vận tốc trong một chất khí [@maxwell1860]. Ông dùng việc các thành phần độc lập và phân phối bất biến dưới các phép quay. Một chất khí có tổng năng lượng cố định cho một điểm trên một mặt cầu có số chiều cao. Vận tốc của một phân tử là một số tọa độ của điểm này. Năm 1914, Émile Borel khảo sát bài toán này và chứng minh phân phối giới hạn cho một tọa độ. Người ta thường gán định lý này cho Henri Poincaré. Persi Diaconis và David Freedman không tìm thấy nó trong các công trình của ông, và nêu Borel là nguồn sớm nhất mà họ biết [@diaconisfreedman1987]. Ba cái tên trong @thm:rvd-maxwell là những cái tên đang được dùng.

Alexander Grothendieck chứng minh bất đẳng thức của ông trong một bài báo về tích tensor của các không gian Banach, và hỏi về hằng số tốt nhất [@grothendieck1953]. Jean-Louis Krivine tìm ra chứng minh với $\pi / (2 \log(1 + \sqrt2))$ và phỏng đoán rằng số này là hằng số tốt nhất [@krivine1979]. Phỏng đoán này còn để ngỏ cho đến khi Mark Braverman, Konstantin Makarychev, Yury Makarychev và Assaf Naor chứng minh rằng hằng số tốt nhất nhỏ hơn hẳn số đó [@braverman2013]. Người ta chưa biết giá trị của hằng số này.

Năm 1995, Michel Goemans và David Williamson đưa ra phép làm tròn một quy hoạch nửa xác định bằng một siêu phẳng ngẫu nhiên, với nhân tử $0.878$ cho lát cắt lớn nhất [@goemanswilliamson1995]. Noga Alon và Assaf Naor dùng bất đẳng thức Grothendieck để xấp xỉ chuẩn cắt của một ma trận, và biến chứng minh của Krivine thành một thuật toán [@alonnaor2006].

## Đi tiếp từ đây

Chương 3 chứng minh cùng sự tập trung này cho các hàm khác ngoài độ dài. Chương 6 đặt các vectơ đẳng hướng dưới Gauss độc lập vào các hàng của một ma trận. Trong Chương 11, các vectơ là các mẫu, và câu hỏi là cần bao nhiêu mẫu để ước lượng $\Sigma$. Cuốn C4 nghiên cứu các quy hoạch nửa xác định của @sec:rvd-grothendieck.

## Sách khác

Cuốn sách của Roman Vershynin có cùng các chủ đề trong Chương 3 [@vershynin2018, Chương 3]. Martin Wainwright trình bày các biến dưới Gauss và dưới mũ [@wainwright2019, Chương 2].

## Lean

Mathlib có các vectơ Gauss dưới tên `ProbabilityTheory.multivariateGaussian μ S` trên `EuclideanSpace ℝ ι`, và độ đo mặt dưới tên `MeasureTheory.Measure.toSphere` [@mathlib2026]. Chúng tôi không tìm thấy ở đó chuẩn $\lVert \cdot \rVert_{\psi_2}$, các vectơ dưới Gauss, các vectơ đẳng hướng, định lý Poincaré-Maxwell-Borel và bất đẳng thức Grothendieck. @exr:rvd-lean-trace chứng minh đồng nhất thức về vết từ một giả thiết về ma trận các mômen cấp hai.
