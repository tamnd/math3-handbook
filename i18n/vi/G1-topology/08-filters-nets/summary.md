---
title: Tóm tắt
source: content/G1-topology/08-filters-nets/summary.md
source_hash: "627b2202"
translator: agent
reviewed_by: ""
---

- Trong đường thẳng đối đếm được và trong $[0, \omega_1]$, dãy không tìm ra được bao đóng: $\omega_1$ nằm trong bao đóng của $[0, \omega_1)$, và không có dãy số thứ tự đếm được nào hội tụ tới nó (@prop:fil-omega-one). Trong một không gian dãy, các tập đóng theo dãy là đóng (@def:fil-sequential-space), và mỗi không gian thỏa tiên đề đếm được thứ nhất là một không gian dãy (@prop:fil-first-countable-sequential).
- Một lưới là một hàm trên một tập định hướng (@def:fil-directed-set, @def:fil-net). Nó hội tụ tới $x$ khi nó cuối cùng nằm trong mỗi lân cận của $x$ (@def:fil-net-limit). Lưới tìm ra bao đóng, kiểm tra tính liên tục và kiểm tra tính chất Hausdorff trong mỗi không gian (@thm:fil-closure-nets, @thm:fil-continuity-nets, @thm:fil-hausdorff-nets).
- Một lưới con lấy chỉ số từ một tập định hướng mới (@def:fil-subnet). Một điểm là một điểm tụ của một lưới khi và chỉ khi có một lưới con hội tụ tới nó (@def:fil-cluster-point, @thm:fil-cluster-subnet).
- Một cơ sở lọc sinh ra một bộ lọc (@def:fil-filter-base). Các lân cận của $x$ tạo thành bộ lọc lân cận $\mathcal{N}(x)$ (@def:fil-neighbourhood-filter), và một bộ lọc hội tụ tới $x$ khi nó chứa $\mathcal{N}(x)$ (@def:fil-filter-limit). Một điểm tụ của một bộ lọc là một giới hạn của một bộ lọc mịn hơn (@lem:fil-cluster-finer). Bộ lọc tìm ra bao đóng, kiểm tra tính liên tục và kiểm tra tính chất Hausdorff mà không cần phép chọn (@thm:fil-closure-filters).
- Một lưới cho bộ lọc các phần đuôi của nó, và một bộ lọc cho lưới của nó. Hai đối tượng này có cùng các giới hạn và các điểm tụ (@thm:fil-nets-filters). Mathlib dùng bộ lọc cho mọi giới hạn, với `Filter.Tendsto` và `nhds`.
- Một siêu lọc hội tụ tới mỗi điểm tụ của nó (@lem:fil-ultra-cluster), và ảnh của nó qua một ánh xạ là một siêu lọc (@prop:fil-image-ultrafilter). Các lưới phổ dụng ứng với các siêu lọc (@def:fil-universal-net).
- Một không gian compact khi và chỉ khi mỗi siêu lọc trên nó hội tụ (@thm:fil-compact-ultrafilters), và khi và chỉ khi mỗi lưới trong nó có một lưới con hội tụ (@thm:fil-compact-nets).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathcal{N}(x)$ | bộ lọc lân cận của một điểm $x$ | @sec:fil-filters |
