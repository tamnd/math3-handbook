---
title: "Ghi chú"
source: content/N15-several-complex-variables/03-domains-of-holomorphy/notes.md
source_hash: "f3ceded6"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1906, Hartogs phát hiện rằng trên một số miền không có hàm nào dừng lại ở biên [@hartogs1906]. Năm 1932, Cartan và Thullen chứng minh rằng các miền chỉnh hình chính là các miền lồi chỉnh hình [@cartanthullen1932]. Phần lịch sử ở đây theo bài biên niên sử của Noguchi, trừ những chỗ có ghi nguồn khác [@noguchi2018]. Năm 1934, Behnke và Thullen viết một bài tổng quan về lý thuyết này, trong đó nêu ba bài toán mở: bài toán Levi, các bài toán Cousin và bài toán xấp xỉ hàm. Oka giải các bài toán này trong những bài báo từ năm 1936 đến năm 1953. Theo bài biên niên sử đó, ông đã có các chứng minh vào năm 1943, trong những báo cáo mà ông không công bố. Tính lồi chỉnh hình là một trong các công cụ của ông.

Bài tổng quan của Merker và Porten gọi bước đi từ $K$ đến bao nhờ các ước lượng Cauchy, như trong @lem:dhol-radius, là lập luận của Cartan và Thullen [@merkerporten2006].

Bài biên niên sử nói trên cũng mô tả ý tưởng nằm sau @prop:dhol-oka-map: nhúng một miền vào một đa đĩa có số chiều cao hơn, mở rộng bài toán lên đa đĩa, và giải bài toán ở đó [@noguchi2018]. Oka dùng ý tưởng này trong các bài báo đầu tiên của ông.

## Đi tiếp từ đây

Chương 4 thay các hàm $\lvert f \rvert$ bằng một lớp hàm rộng hơn. Từ đó ta có một điều kiện lồi mà ta có thể kiểm tra ở gần mỗi điểm biên. Càng nhiều hàm thì bao càng nhỏ, nên theo @thm:dhol-cartan-thullen, mỗi miền chỉnh hình đều thỏa mãn điều kiện này. Chương 5 và Chương 6 chứng minh rằng điều kiện này là đủ.

Mục 6.5 xấp xỉ các hàm ở gần một tập compact là bao của chính nó. Trong Chương 10, tính lồi chỉnh hình trở thành một phần của định nghĩa một lớp đa tạp phức, và các khối đa diện giải tích của @cor:dhol-polyhedra xuất hiện trở lại.

## Liên hệ: các tập lồi

Các chứng minh trong chương này hai lần dùng việc tách một điểm khỏi một tập lồi đóng: trong phần 2 của @prop:dhol-hull, và trong @thm:dhol-reinhardt đối với các lôgarit. N7 chứng minh định lý tách trong mọi không gian định chuẩn, @cor:hahn-closed-convex. Tính lồi chỉnh hình lặp lại ý tưởng của N7 với các hàm khác: một tập là lồi nếu tách được mỗi điểm ở ngoài khỏi tập đó, và lớp các hàm quyết định lồi có nghĩa là gì.

## Sách khác

Các sách của Hörmander [@hormander1990], Range [@range1986] và Krantz [@krantz2001] có các chương về miền chỉnh hình và tính lồi chỉnh hình.

## Lean

Mathlib có bao lồi dưới tên `convexHull` và việc tách một điểm khỏi một tập lồi đóng dưới tên `geometric_hahn_banach_closed_point`. Dạng cho các hàm tuyến tính phức là `RCLike.geometric_hahn_banach_closed_point` [@mathlib2026]. Ở đó ta không tìm thấy bao lồi chỉnh hình, miền chỉnh hình hay định lý Cartan-Thullen. Trong @exr:dhol-lean, bao lồi và các hàm nguyên gặp nhau, và đó là phần 2 của @prop:dhol-hull.
