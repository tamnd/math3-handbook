---
title: "Ghi chú"
source: content/G9-differential-topology/08-cobordism/notes.md
source_hash: "fa4bcdff"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1895, Poincaré đã có ý tưởng xem biên như một hệ thức. Trong *Analysis situs*, một số đa tạp con của một đa tạp đồng điều với không nếu chúng cùng nhau là biên của một đa tạp con cao hơn một chiều [@poincare1895]. Đồng điều theo cách dùng ngày nay đã thay các đa tạp con bằng các xích. Cobordism trở lại với các đa tạp, và bỏ đi không gian bao quanh chúng.

Pontryagin dùng các đa tạp con có khung pháp để tính các nhóm đồng luân của các mặt cầu. Cuốn sách của ông về các đa tạp trơn xét các ánh xạ từ $S^{n+1}$ và $S^{n+2}$ vào $S^n$ theo cách này [@pontryagin1959]. Ánh xạ Hopf có trước đó: năm 1931, Hopf chứng minh bằng số móc nối rằng ánh xạ này không đồng luân với một ánh xạ hằng [@hopf1931]. Arf tìm ra bất biến của ông trong đại số, như số cuối cùng cần có để phân loại các dạng toàn phương trên một trường có đặc số $2$ [@arf1941].

Năm 1951, Rokhlin chứng tỏ rằng mỗi đa tạp 3 chiều đóng có định hướng là một biên [@rohlin1951]. Ba năm sau, Thom đảo chiều phép dựng của Pontryagin [@thom1954]. Ông tính được mọi nhóm $\mathfrak{N}_n$, và tính được các nhóm $\Omega_n$ sai khác các phần tử có cấp hữu hạn. Dold đưa ra các phần tử sinh trong các số chiều lẻ [@dold1956]. Wall tìm ra các phần tử có cấp hữu hạn của $\Omega_n$ và chứng minh rằng các số đặc trưng quyết định lớp [@wall1960b]. Năm 1988, Atiyah viết ra các tiên đề cho các lý thuyết trường, trong đó các cobordism là các mũi tên [@atiyah1988].

## Đi tiếp từ đây

Chương 9 xét một cobordism đặc biệt $W$ từ $M$ đến $M'$, trong đó các phép bao hàm của cả hai đầu là các tương đương đồng luân. Với các đa tạp đơn liên có số chiều ít nhất là $5$, cobordism này là một hình trụ. Chương 10 dùng @thm:cobd-signature và @eq:cobd-l-genus để chứng tỏ rằng một số mặt cầu có số chiều $7$ có một cấu trúc trơn khác.

G10 định nghĩa các nhóm đồng luân trong mọi số chiều và tính thêm nhiều nhóm. Cuốn đó tìm $\pi_{n+1}(S^n)$ và $\pi_{n+2}(S^n)$ bằng các phương pháp khác. Ở đó, các không gian Thom của @thm:cobd-thom tạo thành ví dụ đầu tiên về một phổ, và các nhóm đồng luân của nó là các giá trị của một lý thuyết đồng điều tại một điểm. G11 dựng các lớp Stiefel-Whitney và các lớp Pontryagin, và tính đối đồng điều của các đa tạp Grassmann. Với cả hai kết quả này, ta có thể tính các vành cobordism (@thm:cobd-ring). G28 đặt một câu hỏi tinh tế hơn câu hỏi của chương này: ta có thể biến một ánh xạ giữa các đa tạp thành một tương đương đồng luân bằng các phẫu thuật không? Ký số là vật cản đầu tiên.

Mathlib [@mathlib2026] có các đối tượng của một lý thuyết bordism: `SingularManifold` là một đa tạp đóng với một ánh xạ vào một không gian. Mathlib không có quan hệ cobordism, không có các nhóm $\mathfrak{N}_n$ và không có các không gian Thom. Mathlib cũng có số các bình phương dương và số các bình phương âm của một dạng toàn phương, là `sigPos` và `sigNeg`. Lời giải của @exr:cobd-lean chứng minh phần đại số trong @lem:cobd-half.

## Sách khác

Milnor [@milnor1965, Mục 7] chứng minh định lý Pontryagin trong vài trang, và xét trường hợp các điểm cùng với định lý Hopf. Hirsch [@hirsch1976, Chương 7] có các nhóm không có định hướng và có định hướng, và định lý Thom. Kosinski [@kosinski1993, Chương 9] xét các đa tạp có khung pháp và phép dựng của Pontryagin. Milnor và Stasheff [@milnorstasheff1974, Mục 4, 17 và 18] là nguồn cho các số đặc trưng và cho vành có định hướng.
