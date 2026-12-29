---
title: "Ghi chú"
source: content/G26-convex-geometry/08-isoperimetric/notes.md
source_hash: "75dad0cc"
translator: agent
reviewed_by: ""
---

## Lịch sử

Câu chuyện về Dido trong @sec:isym-opening lấy từ Quyển 1 của trường ca Aeneid [@vergil2026]. Steiner dùng các bước của @sec:isym-steiner vào năm 1838, trước hết cho các đa giác và sau đó cho các đường cong [@steiner1838, Sections 3 to 5]. Mỗi bước giữ nguyên diện tích, làm chu vi nhỏ đi và cho một hình đối xứng qua một trục. Ông kết luận rằng một hình có chu vi nhỏ nhất so với diện tích của nó thì đối xứng theo mọi hướng, nên nó là một hình tròn. Lập luận này mặc nhiên coi rằng một hình như vậy tồn tại. Giới hạn trong @thm:isym-convergence không cần điều này. Năm 1902, Hurwitz chứng minh bất đẳng thức trong mặt phẳng bằng chuỗi Fourier, trước hết cho các đường cong lồi và sau đó cho mọi đường cong đóng khả trường [@hurwitz1902]. @exr:isym-hurwitz đi theo chứng minh của ông bằng chuỗi Fourier. Lindelöf tìm ra các khối đa diện của @sec:isym-lindelof vào năm 1869 [@lindelof1869]. Chứng minh bất đẳng thức Bonnesen trong @sec:isym-bonnesen đếm các giao điểm của các đường tròn di động, như trong chứng minh bằng hình học tích phân của Santaló mà Gage trình bày lại [@gage2024].

Hales đã chứng minh giả thuyết tổ ong của @exr:isym-honeycomb, và ông viết rằng L. Fejes Tóth đã chứng minh nó vào năm 1943 cho các ô lồi [@hales2001]. Fusco, Maggi và Pratelli đã chứng minh bất đẳng thức định lượng sắc của @sec:isym-stability vào năm 2008 [@fuscomaggipratelli2008]. Cicalese và Leonardi đưa ra một chứng minh thứ hai bằng một nguyên lý chọn [@cicaleseleonardi2012].

## Đi tiếp từ đây

Mục 9.6 của Chương 9 dùng diện tích mặt $S(K)$ và bất đẳng thức đẳng chu của chương này. Chương 10 dùng ảnh đối xứng hóa Steiner của @prop:isym-steiner và sự hội tụ của @thm:isym-convergence. Chương 11 dùng diện tích mặt của @def:isym-surface-area. Với các tập không lồi, tập N20 trình bày phép đối xứng hóa Steiner và bất đẳng thức đẳng kính.

Mathlib [@mathlib2026] có độ đo Hausdorff `MeasureTheory.Measure.hausdorffMeasure`, đường kính `Metric.diam`, thể tích của hình cầu `EuclideanSpace.volume_ball`, cùng bán kính nội tiếp và bán kính ngoại tiếp của một đơn hình `Affine.Simplex.inradius` và `Affine.Simplex.circumradius`. Tìm trong bản Mathlib đã cố định các từ isoperimetric, isodiametric, Steiner và Bonnesen không thấy từ nào. Vậy @exr:isym-lean-rectangle chứng minh bất đẳng thức cho các hình chữ nhật từ `four_mul_le_sq_add`.

## Sách khác

Các bài giảng mở của Hug và Weil [@hugweil2011] chứng minh bất đẳng thức Brunn-Minkowski cùng với trường hợp dấu bằng xảy ra của nó ở Theorem 3.4.2.
