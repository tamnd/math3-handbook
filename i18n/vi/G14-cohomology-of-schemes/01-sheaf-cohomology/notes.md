---
title: "Ghi chú"
source: content/G14-cohomology-of-schemes/01-sheaf-cohomology/notes.md
source_hash: "c2a86c1f"
translator: agent
reviewed_by: ""
---

## Lịch sử

Serre đưa đối đồng điều của bó vào các đa tạp đại số năm 1955 [@serre1955]. Tôpô Zariski không có phân hoạch đơn vị, nên các phương pháp của Leray và Cartan không áp dụng được. Ông định nghĩa các nhóm bằng các phủ mở, theo phương pháp của Čech, và ông chỉ có dãy khớp dài trong các trường hợp mà ông cần. Với một bó mạch lạc trên một đa tạp trong không gian xạ ảnh, ông chứng minh $H^i = 0$ ở các bậc lớn hơn số chiều (mục số 52). Hai năm sau, Grothendieck định nghĩa $H^i(X, -)$ như một hàm tử dẫn xuất cho mọi không gian [@grothendieck1957]. Mục 3.6 trong bài báo của ông có @thm:shfc-colimit và có @thm:shfc-vanishing, ở đó là Định lý 3.6.5. Ông gọi một không gian Noether là một không gian Zariski. Một nhận xét ở đó nói rằng định lý này tổng quát hóa một định lý của Serre.

Các bó nhão và giải thức @eq:shfc-godement là của Godement, và cuốn sách của ông [@godement1958] trình bày toàn bộ lý thuyết. Công trình của Leray về bó và về dãy phổ của một ánh xạ được mô tả trong các ghi chú của A10 (Chương 4 và Chương 10).

## Đi tiếp từ đây

Chương 2 chứng minh rằng một bó tựa mạch lạc trên một lược đồ afin không có đối đồng điều bậc cao, và biến một phủ gồm các tập mở afin thành một phức mà bạn có thể tính được. Chương 3 tìm mọi nhóm $H^i(\mathbb{P}^n_A, \mathcal{O}(d))$. Dãy @eq:shfc-thickening-picard và các bó $R^if_\ast\mathcal{F}$ là các công cụ cho các họ lược đồ.

Trong Mathlib [@mathlib2026], nhóm $H^i(X, \mathcal{F})$ là `CategoryTheory.Sheaf.H`, cho các bó nhóm abel trên một site bất kỳ. Dãy khớp dài cùng với cấu xạ nối của nó là `CategoryTheory.Sheaf.H.longSequence_exact`. Lớp các bó nhão là `TopCat.Sheaf.IsFlasque`. Phạm trù các môđun trên một lược đồ là `AlgebraicGeometry.Scheme.Modules`, với ảnh trực tiếp `AlgebraicGeometry.Scheme.Modules.pushforward`. Ta không tìm thấy trong thư viện đó @thm:shfc-compare, @thm:shfc-colimit cho các không gian Noether, hay @thm:shfc-vanishing.

## Sách khác

Hartshorne có phần lớn nội dung của chương này trong các Mục III.1 và III.2, và ảnh trực tiếp bậc cao trong Mục III.8 [@hartshorne1977]. Dự án Stacks trình bày torsor và $H^1$ trong Mục 20.4, các bó nhão trong Mục 20.12 và định lý triệt tiêu trong Mục 20.20 [@stacksproject2026].
