---
title: "Ghi chú"
source: content/N15-several-complex-variables/09-coherent-sheaves/notes.md
source_hash: "074ceb6b"
translator: agent
reviewed_by: ""
---

## Lịch sử

Chứng minh của Oka được công bố năm 1950, trong bài thứ bảy của một loạt bài báo. Trang cuối của bài này ghi rằng bản thảo được nhận ngày 15 tháng 10 năm 1948 [@oka1950]. Bài báo của Cartan đứng ngay sau đó trong cùng một tập. Ông viết rằng ông đã đặt ra hai bài toán vào năm 1944, rằng Oka đã giải bài toán thứ nhất vào năm 1948, và rằng ông đưa ra một lời giải đơn giản hơn cho bài toán đó. Bài toán thứ nhất là @thm:ochr-oka, và bài toán thứ hai là @thm:ochr-cartan. Ông nói thêm rằng dường như Oka cũng có một lời giải cho bài toán thứ hai [@cartan1950].

Năm 1955, Serre định nghĩa các bó môđun mạch lạc trên một bó vành bất kỳ và dùng chúng cho các đa tạp đại số. Bài báo của ông chứa @thm:ochr-serre [@serre1955]. Grauert chứng minh định lý về ảnh trực tiếp qua ánh xạ riêng vào năm 1960, cho các không gian phức mà các vành của chúng có thể có phần tử lũy linh [@grauert1960].

## Đi tiếp từ đây

Chương 10 tính đối đồng điều của các bó mạch lạc và chứng minh rằng trên nhiều miền, đối đồng điều này bằng $0$. Chương đó dùng các giải thức của @sec:ochr-syzygies và các ảnh trực tiếp của @sec:ochr-finite. Chương 12 dùng các bó iđêan. G13 xây dựng lý thuyết các bó mạch lạc cho các lược đồ. Đối với các lược đồ Noether, các vành hàm trên các tập mở affin là các vành Noether, nên tính hữu hạn của chương này dễ đạt được hơn.

## Sách khác

Grauert và Remmert trình bày các bó mạch lạc và các ánh xạ hữu hạn trong các chương đầu của cuốn sách của họ [@grauertremmert1984]. Hörmander chứng minh định lý Oka cho các môđun con trong chương về lý thuyết địa phương [@hormander1990]. Chương thứ hai trong cuốn sách của Demailly có các định lý của Oka và Cartan và các không gian phức [@demailly2012].

## Lean

Mathlib có các bó môđun trên một bó vành, với các vị từ `SheafOfModules.IsFinitePresentation` và `SheafOfModules.IsQuasicoherent` [@mathlib2026]. Các môđun hữu hạn sinh là `Module.Finite`. Theo như ta biết, ở đó không có định nghĩa bó mạch lạc theo nghĩa của @def:ochr-coherent, và không có dạng nào của định lý Oka.
