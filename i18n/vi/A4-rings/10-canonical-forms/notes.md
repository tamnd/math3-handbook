---
title: Ghi chú
source: content/A4-rings/10-canonical-forms/notes.md
source_hash: "7422048f"
translator: agent
reviewed_by: ""
---

## Lịch sử

Camille Jordan tìm ra dạng chính tắc của ông năm 1870, trong cuốn sách về các phép thế [@jordan1870]. Ông làm việc trên các trường $\mathbb{Z}/p$, vì ông nghiên cứu các nhóm phép thế tuyến tính trên chúng, và ông rút gọn một phép thế về các khối, mỗi khối có một giá trị riêng. Karl Weierstrass đã phân loại các chùm dạng song tuyến tính trên số phức theo các ước sơ cấp của chúng từ năm 1868 [@weierstrass1868]. Năm 1874, Jordan và Kronecker tranh luận xem cách tiếp cận nào trong hai cách là đúng [@brechenmacher2007]. @exr:canf-weierstrass xét định lý của Weierstrass cho các chùm có một ma trận khả nghịch.

Ferdinand Georg Frobenius hợp nhất hai cách năm 1879 [@frobenius1879]. Ông rút gọn các ma trận số nguyên và ma trận đa thức về dạng đường chéo bằng các phép biến đổi sơ cấp. Ông chỉ ra rằng $A$ và $B$ đồng dạng khi và chỉ khi $xI - A$ và $xI - B$ có cùng các nhân tử bất biến, và ông viết dạng hữu tỉ với các khối đồng hành. Chứng minh của ông là đại số ma trận, không có môđun. @exr:canf-frobenius xét lại các ước chung lớn nhất của các định thức con của ông.

Emmy Noether và trường phái của bà thấy rằng các nhóm abel và các ma trận là hai trường hợp của một lý thuyết, lý thuyết môđun trên một miền iđêan chính [@noether1927]. Với cách nhìn này, định lý cấu trúc của Chương 9 cho cùng lúc dạng hữu tỉ, dạng Jordan và định lý của A3. Chương này theo cách nhìn đó. Các sách đại số hiện đại trình bày các dạng chính tắc theo cách này [@lang2002].

## Đi tiếp từ đây

Phương pháp của @sec:canf-finite-fields đếm các lớp liên hợp của $\mathrm{GL}_n$ trên một trường hữu hạn với mọi $n$. Các lớp này là điểm xuất phát cho các đặc trưng của các nhóm này, một chủ đề của A8 Biểu diễn nhóm hữu hạn. Môđun $V_T$ cũng là ví dụ đầu tiên về một môđun trên một vành khác $\mathbb{Z}$. A6 Môđun nghiên cứu môđun trên các vành không giao hoán, như các vành nhóm của A8, nơi định lý cấu trúc của Chương 9 không còn đúng ở dạng này.

Đại số tuyến tính số tránh dạng Jordan. Một thay đổi nhỏ của các phần tử có thể thay đổi các khối, nên không thể tính dạng này bằng dấu phẩy động. Các thuật toán làm việc với dạng Schur của A2 thay vào đó, vì nó ổn định.

## Sách khác

[@dummitfoote2004, Chapter 12] chứng minh định lý cấu trúc trong Mục 12.1 và suy ra dạng chính tắc hữu tỉ trong Mục 12.2 và dạng Jordan trong Mục 12.3, như chương này làm. [@hoffmankunze1971, Chapter 7] chứng minh định lý phân tích cyclic bằng vectơ và không gian con, và tính các nhân tử bất biến từ $xI - A$ ở cuối. [@lang2002, Chapter XIV] xét một tự đồng cấu của một không gian vectơ thông qua môđun $V_T$, với cùng từ điển đó.
