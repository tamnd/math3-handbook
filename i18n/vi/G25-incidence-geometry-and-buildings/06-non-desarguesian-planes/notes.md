---
title: "Ghi chú"
source: content/G25-incidence-geometry-and-buildings/06-non-desarguesian-planes/notes.md
source_hash: "a15db548"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1907, Oswald Veblen và Joseph Wedderburn đưa ra một mặt phẳng cấp $9$ không phải là mặt phẳng Desargues. Hughes kể điều này ở đầu bài báo năm 1957 của ông, và các mặt phẳng của ông ở Mục 6.6 chứa mặt phẳng của Veblen và Wedderburn như trường hợp $q = 3$ [@hughes1957, Section 1]. Gần trường có trước mặt phẳng này. Brittain, Coulter và Hui viết rằng Dickson đã tìm ra các gần trường, và họ dẫn hai bài báo năm 1905 của Dickson. Dickson đưa ra một lớp vô hạn và bảy ví dụ khác, và năm 1935, Zassenhaus chứng minh rằng đây là tất cả các gần trường hữu hạn [@brittaincoulterhui2025, Section 2]. Hughes gọi các đại số của Mục 6.3 có luật phân phối trái là các hệ Veblen-Wedderburn trái [@hughes1957, Section 2].

Năm 1943, Marshall Hall đưa ra vành tam phân phẳng khi ông gán tọa độ cho một mặt phẳng tùy ý, và ông chứng minh rằng mỗi vành tam phân phẳng đến từ một mặt phẳng [@brittaincoulterhui2025, Section 1]. Các mặt phẳng Hall của Mục 6.5 mang tên ông, và các gần trường của Mục 6.6 là một trường hợp đặc biệt của các tựa thể của André [@moorhouse2007, Section 3]. Các bài giảng của Moorhouse dựng các mặt phẳng tịnh tiến từ các khung trải, và thay một regulus của một khung trải bằng regulus đối của nó, như ta đã làm [@moorhouse2007, Sections 3 and 26].

Lenz đưa ra phân loại của ông năm 1954 và Barlotti làm mịn phân loại đó năm 1957 [@coulter2016, Section 5]. Keppens kể về định lý Artin-Zorn về các vành chia thay phiên hữu hạn [@keppens2020, Section 4.3], và Szilasi kể về định lý của Bruck-Kleinfeld và Skornyakov [@szilasi2023, Section 2]. Như Moorhouse thuật lại, bốn mặt phẳng cấp $9$ được tìm ra bằng một cuộc tìm kiếm bằng máy tính của Lam, Kolesova và Thiel năm 1991 [@moorhouse2007, Example 7.4].

## Đi tiếp từ đây

Chương 7 dựng các không gian cực từ các tiên đề. Cameron ghi nhận rằng nếu các mặt phẳng của một không gian cực hạng $3$ không phải là mặt phẳng Desargues, thì các mặt phẳng đó là các mặt phẳng Moufang trên các vành chia thay phiên [@cameronpps, Section 7.6]. Chương 8 dùng các số octonion tách của Mục 6.7 cho lục giác Cayley tách. Các mặt phẳng tịnh tiến của Mục 6.4 là điểm khởi đầu của lý thuyết khung trải trong các không gian xạ ảnh, và các bài giảng của Moorhouse theo lý thuyết này xa hơn.

Mathlib có các trường hữu hạn dưới dạng `GaloisField` và các đại số quaternion dưới dạng `QuaternionAlgebra` [@mathlib2026]. Mathlib không có vành tam phân phẳng, tựa thể, gần trường hay vành thay phiên, và không có phép cộng tuyến có tâm của một mặt phẳng.

## Các sách khác

Các bài giảng của Moorhouse [@moorhouse2007] trình bày các mặt phẳng tịnh tiến, các khung trải và các mặt phẳng cấp nhỏ, và có thể đọc miễn phí. Bài báo của Hughes [@hughes1957] ngắn. Bài báo định nghĩa các đường thẳng bằng một nhóm các phép cộng tuyến, như ta đã làm, nhưng các chứng minh trong bài báo khác với các chứng minh của ta. Mục tổng quan của Coulter [@coulter2016] liệt kê các kiểu Lenz-Barlotti và các vành tam phân đi cùng với các kiểu đó.
