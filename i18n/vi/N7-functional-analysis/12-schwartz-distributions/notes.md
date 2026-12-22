---
title: "Ghi chú"
source: content/N7-functional-analysis/12-schwartz-distributions/notes.md
source_hash: "391b0e05"
translator: agent
reviewed_by: ""
---

## Lịch sử

Luận án năm 1906 của Fréchet định nghĩa một khoảng cách trên một tập trừu tượng bằng các tính chất của nó, với các không gian hàm nằm trong số những ví dụ đầu tiên [@frechet1906]. Cuốn sách năm 1932 của Banach nghiên cứu các không gian vectơ mêtric đầy đủ dưới tên các không gian kiểu (F), bên cạnh các không gian định chuẩn [@banach1932].

Schwartz xây dựng lý thuyết phân bố trong hai tập sách của ông vào năm 1950 và 1951 [@schwartz1950]. Ông cho không gian các hàm thử tôpô của nó, định nghĩa đạo hàm bằng @eq:lcvx-derivative, và chứng minh định lý cấu trúc địa phương của @exr:lcvx-schwartz1950. Malgrange và Ehrenpreis đã chứng minh, độc lập với nhau, rằng mỗi toán tử với hệ số hằng có một nghiệm cơ bản [@malgrange1956; @ehrenpreis1954].

## Đi tiếp từ đây

N8, Chương 7, chứng minh công thức tổng Poisson đứng sau @eq:lcvx-comb. N8, Chương 8, thay các hàm thử bằng không gian Schwartz các hàm giảm nhanh, có đối ngẫu là không gian các phân bố ôn hòa, và mở rộng biến đổi Fourier lên đối ngẫu đó. N9 Phương trình đạo hàm riêng và N11 Phương trình eliptic dựa trên các nghiệm cơ bản và trên các không gian Sobolev của N8.

## Sách khác

Mathlib có các nửa chuẩn là `Seminorm`, với `map_add_le_add`, các họ nửa chuẩn là `SeminormFamily`, và tôpô của một họ là `WithSeminorms` [@mathlib2026]. Các không gian lồi địa phương là `LocallyConvexSpace`. Mathlib không có lớp nào cho các không gian Fréchet. Các hàm bướu của Mục 12.4 là `ContDiffBump`. Các hàm thử là `TestFunction`, với đạo hàm `TestFunction.fderivCLM`. Các phân bố là `Distribution`, với `Distribution.ofFun` cho một hàm, `Distribution.delta` và đạo hàm `Distribution.lineDerivCLM`. Không gian Schwartz và các phân bố ôn hòa của N8 là `SchwartzMap` và `TemperedDistribution`. Các không gian Montel là `MontelSpace`. Các không gian thùng, tức là các không gian lồi địa phương mà trong đó một dạng của định lý Banach-Steinhaus đúng, là `BarrelledSpace`, và mỗi không gian Fréchet là một không gian như vậy.
