---
title: "Ghi chú"
source: content/A8-representations-of-finite-groups/07-burnside-paqb/notes.md
source_hash: "28424ff8"
translator: agent
reviewed_by: ""
---

## Lịch sử

Burnside chứng minh @thm:bpq-burnside năm 1904 bằng cách dùng các đặc trưng để chỉ ra rằng một lớp có cỡ là lũy thừa của một số nguyên tố loại trừ khả năng nhóm là nhóm đơn [@burnside1904]. Lần xuất bản thứ hai của cuốn sách của ông, năm 1911, có thêm lý thuyết đặc trưng và chứng minh này [@burnside1911]. Frobenius chứng minh @thm:bpq-frobenius-kernel năm 1901 cho các nhóm bắc cầu trong đó không có phần tử nào khác phần tử đơn vị giữ cố định hai ký hiệu [@frobenius1901]. Các chứng minh định lý Burnside không dùng đặc trưng ra đời hơn sáu mươi năm sau, của Goldschmidt [@goldschmidt1970], Bender [@bender1972] và Matsuyama [@matsuyama1973]. Năm 1963, Feit và Thompson chứng minh rằng mỗi nhóm cấp lẻ đều giải được [@feitthompson1963].

## Đi tiếp từ đây

Chương 8 dựng các đặc trưng của các nhóm đối xứng, mà mọi giá trị của chúng đều là số nguyên. Tính nguyên của các đặc trưng trở lại trong lý thuyết khối, nơi các giá trị đặc trưng được rút gọn môđulô một số nguyên tố. A15 chứng minh lại định lý Frobenius bằng các đặc trưng, và nghiên cứu sâu hơn các nhóm Frobenius bằng các công cụ của lý thuyết nhóm.

Trong Mathlib [@mathlib2026], một số nguyên đại số là một phần tử thỏa `IsIntegral ℤ`, và `IsIntegral.add` cùng `IsIntegral.mul` cho @thm:bpq-ring. `Representation.isIntegral_character` là @prop:bpq-character-values. Một nhóm giải được là `IsSolvable`, và tâm của một $p$-nhóm không tầm thường được xử lý bởi `IsPGroup.center_nontrivial`. @thm:bpq-degree-divides, @thm:bpq-class-lemma, @thm:bpq-burnside và @thm:bpq-frobenius-kernel chưa có trong Mathlib.

## Sách khác

[@serre1977, Section 6.5] chứng minh rằng các bậc chia hết cấp của nhóm và chỉ số của tâm, bằng các lũy thừa tensor của @exr:bpq-tate. [@isaacs1976, Chapters 3 and 7] chứng minh định lý Burnside và định lý Frobenius, với nhiều kết quả hơn về tính nguyên. [@jamesliebeck2001, Chapters 22 and 31] chứng minh tính chia hết của các bậc và định lý Burnside với nhiều bảng được tính chi tiết.
