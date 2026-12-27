---
title: "Ghi chú"
source: content/F8-model-theory/07-types-saturation/notes.md
source_hash: "4dde2109"
translator: agent
reviewed_by: ""
---

## Lịch sử

Hausdorff nghiên cứu các tập sắp thứ tự và độ đồng cuối của chúng trong một bài báo dài năm 1908 [@hausdorff1908]. Vaught định nghĩa các mô hình đếm được thuần nhất, phổ dụng và bão hòa năm 1961 [@vaught1961]. Ông chứng minh rằng một lý thuyết đầy đủ có một mô hình bão hòa đếm được khi mỗi không gian kiểu là đếm được, và rằng không lý thuyết đầy đủ nào có đúng hai mô hình đếm được.

Morley và Vaught xét các mô hình có cỡ bất kỳ năm 1962 [@morleyvaught1962]. Dưới giả thuyết continuum suy rộng, một lý thuyết đầy đủ có mô hình vô hạn thì có đúng một mô hình vừa thuần nhất vừa phổ dụng ở mỗi cỡ kế tiếp lớn hơn cỡ của ngôn ngữ. Hai ông nêu một định lý của Keisler: một mô hình là thuần nhất và phổ dụng khi và chỉ khi mô hình ấy bão hòa, và đó là @thm:mtyp-homogeneous-universal. Svenonius viết về các lý thuyết phạm trù đếm được năm 1959 [@svenonius1959]. Định lý của Bài tập 17 mang tên ông. Ta cho rằng đó là định lý trong bài báo [@svenonius1959b] của ông, nhưng với bài báo này ta chỉ mở bản ghi thư mục.

## Đi tiếp từ đây

Chương 8 bỏ qua các kiểu và đếm các mô hình đếm được. Chương 11 chứng minh định lý Morley về tính phạm trù [@morley1965] bằng các mô hình bão hòa của chương này. Chương 10 và 12 làm việc trong mô hình lớn.

## Sách khác

- Chương “Realizing and omitting types” [@marker2002, Chương 4].
- Chương “Countable models” [@tentziegler2012, Chương 4].
- Chương “Saturation” [@hodges1993, Chương 10].
- Kiểu `CompleteType` và định lý `exists_modelType_is_realized_in` trong `Mathlib/ModelTheory/Types.lean`, và tôpô compact, hoàn toàn tách được trong `Mathlib/ModelTheory/Topology/Types.lean` [@mathlib2026].
