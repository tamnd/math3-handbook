---
title: "Ghi chú"
source: content/A8-representations-of-finite-groups/09-young-tableaux/notes.md
source_hash: "9d333b66"
translator: agent
reviewed_by: ""
---

## Lịch sử

Young đặt các số $1, \dots, n$ vào các biểu đồ trong loạt bài báo về giải tích thay thế của ông từ năm 1900 trở đi [@young1901]. Frobenius đã tính các đặc trưng trong cùng năm đó [@frobenius1900]. Specht dựng các môđun $S^\lambda$ năm 1935 như những không gian đa thức [@specht1935]. Các polytabloid là dạng của chúng theo James [@james1978]. Garnir tìm ra các hệ thức mang tên ông năm 1950 [@garnir1950]. James chứng minh định lý môđun con và viết lý thuyết này trên một trường bất kỳ trong tập bài giảng của ông [@james1978]. Frame, Robinson và Thrall tìm ra công thức độ dài móc năm 1954 [@frame1954], và Greene, Nijenhuis và Wilf đưa ra chứng minh bằng bước đi trên móc năm 1979 [@greenenijenhuiswilf1979]. Murnaghan [@murnaghan1937] và Nakayama [@nakayama1940] tìm ra quy tắc của @sec:ytab-mn. Vershik và Kerov [@vershik1977], và Logan và Shepp [@logan1977], tìm ra hình dạng giới hạn của mục liên kết. Okounkov và Vershik dựng lại lý thuyết từ các phần tử Jucys-Murphy của @exr:ytab-jucys-murphy [@okounkovvershik1996].

## Đi tiếp từ đây

Chương 10 dùng các ma trận hữu tỉ của @cor:ytab-rational để chứng tỏ rằng mỗi $\chi^\lambda$ có chỉ số Frobenius-Schur bằng $1$, và từ đó đếm được các hoán vị có bình phương bằng $1$ là $\sum_\lambda f^\lambda$. Chương 11 nghiên cứu các biểu diễn trên một trường có đặc số $p$ chia hết $|G|$, trong đó có các biểu diễn của $S_3$ và $S_4$, nơi các chứng minh của @sec:ytab-submodule không còn đúng như trong @exr:ytab-submodule-field. Các số Kostka và các đặc trưng $\chi^\lambda$ trở lại trong D6 như các hệ số của hàm Schur, và các biểu diễn của $\mathrm{GL}_n$ trong A11 được đánh chỉ số bởi cùng các biểu đồ đó.

Trong Mathlib [@mathlib2026], các biểu đồ là `YoungDiagram`, với biểu đồ liên hợp `YoungDiagram.transpose` và bổ đề `YoungDiagram.transpose_transpose` của @exr:ytab-lean-transpose. Các cách điền của @def:ytab-kostka là `SemistandardYoungTableau`. Các bảng chuẩn, các môđun Specht, công thức độ dài móc và quy tắc Murnaghan-Nakayama chưa có trong Mathlib.

## Sách khác

[@sagan2001, Chapter 2] dựng các môđun Specht từ các polytabloid. Sách chứng minh định lý môđun con, cơ sở chuẩn, quy tắc rẽ nhánh và quy tắc Young. [@sagan2001, Chapter 3] chứng minh công thức độ dài móc và tương ứng Robinson-Schensted. [@james1978] xét cùng các đối tượng đó trên một trường bất kỳ. [@fultonharris1991, Lecture 4] làm việc với các phần tử đối xứng hóa Young trong đại số nhóm và suy ra công thức độ dài móc từ công thức của Frobenius.
