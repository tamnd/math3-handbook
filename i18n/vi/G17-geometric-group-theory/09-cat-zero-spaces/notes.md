---
title: "Ghi chú"
source: content/G17-geometric-group-theory/09-cat-zero-spaces/notes.md
source_hash: "f272def4"
translator: agent
reviewed_by: ""
---

## Lịch sử

Năm 1951, Alexandrov so sánh các tam giác trong không gian mêtric với các tam giác trong mặt phẳng [@alexandrov1951]. Năm 1972, Bruhat và Tits dùng bất đẳng thức @eq:catz-cn để tìm các điểm bất động của các nhóm tác động lên các tòa nhà (building) [@bruhattits1972]. Cả Gromoll và Wolf [@gromollwolf1971] lẫn Lawson và Yau [@lawsonyau1972] đều chứng minh định lý xuyến phẳng cho các đa tạp. Năm 1987, Gromov đưa ra tên gọi CAT(0) và điều kiện về đồ thị liên kết [@gromov1987]. Năm 1990, Alexander và Bishop chứng minh @thm:catz-cartan-hadamard cho các không gian trắc địa [@alexanderbishop1990].

Năm 2021, một nhóm không xoắn tác động một cách hình học lên $E^3$ đem lại một điều bất ngờ. Gardam tìm được một phần tử khả nghịch không tầm thường trong vành nhóm của
$$ P = \langle a, b \mid b^{-1}a^2b = a^{-2}, \ a^{-1}b^2a = b^{-2} \rangle $$
trên trường có hai phần tử [@gardam2021]. Đó là phản ví dụ đầu tiên cho một giả thuyết của Kaplansky về các phần tử khả nghịch.

## Đi tiếp từ đây

Chương 11 xét các phức lập phương, và với chúng điều kiện về đồ thị liên kết là một điều kiện tổ hợp. G8 có các đa tạp với $K \leq 0$ và các không gian đối xứng, G30 có các dàn của chúng và G25 có các tòa nhà.

## Sách khác

Cuốn sách của Bridson và Haefliger là tài liệu chuẩn, và các chứng minh của ta thường theo cuốn này [@bridsonhaefliger1999, Chapters II.1 to II.7]. Một cách nhìn khác có trong [@drutukapovich2018, Chapter 3].

Mathlib có đẳng thức hình bình hành `parallelogram_law_with_norm` và điểm gần nhất của một tập lồi trong một không gian có tích trong, `exists_norm_eq_iInf_of_complete_convex` [@mathlib2026]. Ta không tìm thấy không gian CAT(0) ở đó.
