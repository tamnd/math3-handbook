---
title: "Ghi chú"
source: content/P8-high-dimensional-probability/10-chaining/notes.md
source_hash: "e7c3e3aa"
translator: agent
reviewed_by: ""
---

## Lịch sử

Paul Lévy tìm ra môđun liên tục của chuyển động Brown [@levy1937], và sau đó xây dựng chuyển động này từ các điểm nhị phân [@levy1948]. Andrei Kolmogorov và Vladimir Tikhomirov đếm số hình cầu của một lưới cho nhiều lớp hàm số, và gọi lôgarit của số này là $\varepsilon$-entropy [@kolmogorovtikhomirov1959]. Richard Dudley định nghĩa tích phân entropy của một tập trong một không gian Hilbert và chứng tỏ rằng một tích phân hữu hạn cho các quỹ đạo Gauss liên tục [@dudley1967]. Vladimir Sudakov liên hệ cận trên đúng của một quá trình Gauss với entropy của tập chỉ số [@sudakov1969]. Về sau, Dudley cho rằng công lao về @eq:chn-dudley thuộc về Sudakov [@dudley2016].

Xavier Fernique chứng minh rằng tích phân này cũng là một cận dưới với các quá trình dừng (@exr:chn-stationary) [@fernique1975]. David Pollard dùng phương pháp xâu chuỗi cho các quá trình thực nghiệm với entropy của lớp trên mẫu [@pollard1990].

## Đi tiếp từ đây

Chương 11 dùng các cận theo entropy cho các vectơ thưa. Chương 12 thay các lưới bằng các dãy phân hoạch.

## Sách khác

Chương 8 trong cuốn sách của Vershynin trình bày cùng chủ đề [@vershynin2018]. Chương 2 trong cuốn sách của Talagrand giải thích tích phân entropy mất mát ở đâu [@talagrand2021]. Chương 11 trong cuốn sách của Ledoux và Talagrand trình bày phương pháp xâu chuỗi cho các chuẩn Orlicz, như trong @exr:chn-psi1 [@ledouxtalagrand1991].

## Lean

Mathlib có `Metric.coveringNumber`, và có điều kiện mômen của Kolmogorov dưới tên `ProbabilityTheory.IsKolmogorovProcess` [@mathlib2026]. Mathlib không có các bản sửa đổi khả li và không có tích phân entropy.
