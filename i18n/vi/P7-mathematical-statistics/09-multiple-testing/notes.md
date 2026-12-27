---
title: "Ghi chú"
source: content/P7-mathematical-statistics/09-multiple-testing/notes.md
source_hash: "277ed0bc"
translator: agent
reviewed_by: ""
---

## Lịch sử

Marcus, Peritz và K. R. Gabriel công bố nguyên lý bao đóng năm 1976 [@marcus1976], và Holm công bố thủ tục của mình năm 1979 [@holm1979]. Benjamini và Yekutieli cho biết Seeger đã chứng minh đẳng thức của Simes từ năm 1968 [@benjaminiyekutieli2001]; Simes công bố nó năm 1986 [@simes1986]. Năm 1988, Hochberg và Hommel công bố các quy tắc cho từng giả thuyết riêng lẻ, bác bỏ ít nhất những gì quy tắc Holm bác bỏ, và đôi khi bác bỏ nhiều hơn [@hochberg1988; @hommel1988]. Sarkar chứng minh bất đẳng thức này cho một lớp các biến phụ thuộc dương [@sarkar1998]. Simes cũng nhắc đến quy tắc bước lên với các số $\frac{q k}{m}$, như một cách để khám phá dữ liệu. Năm 1995, Benjamini và Hochberg chứng minh rằng quy tắc này kiểm soát tỉ lệ phát hiện sai kỳ vọng [@benjaminihochberg1995]. Với các kiểm định hai phía, Reiner-Benaim đưa ra các cận trên của tỉ lệ này năm 2007 [@reinerbenaim2007].

## Đi tiếp từ đây

Mục 10.7 trở lại với các hiệu ứng yếu: mục đó tìm lực đối với các hiệu ứng nhỏ dần khi mẫu lớn lên. Cuốn P18 trình bày các giá trị e (e-value), các kiểm định trực tuyến và phương pháp knockoff, là phương pháp kiểm soát tỉ lệ phát hiện sai kỳ vọng bằng các biến nhân tạo [@barbercandes2015]. Nếu biết sự phụ thuộc giữa các kiểm định, ta có thể điều chỉnh các giá trị tới hạn theo sự phụ thuộc đó [@fithianlei2022].

## Sách khác

Lehmann và Romano trình bày kiểm định đóng, thủ tục Holm và tỉ lệ phát hiện sai kỳ vọng [@lehmannromano2022].

## Lean

Mathlib có `MeasureTheory.measure_mono` và cận hợp `MeasureTheory.measure_iUnion_le` [@mathlib2026]. Các quy tắc cho nhiều kiểm định và các tỉ lệ sai lầm của chúng chưa có ở đó.
