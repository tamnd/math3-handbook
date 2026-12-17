---
title: Tóm tắt
source: content/G2-classical-geometry/05-affine-geometry/summary.md
source_hash: "7398d40a"
translator: agent
reviewed_by: ""
---

- Một không gian afin là một tập điểm cùng với một không gian vectơ các phép tịnh tiến (@def:afg-affine-space). Một tổng các điểm với các trọng số có tổng $1$ là một điểm, và một cơ sở afin cho tọa độ trọng tâm duy nhất (@prop:afg-combination-origin, @thm:afg-barycentric-unique).
- Một không gian con afin là một điểm cộng với một không gian con các phương, và nó đóng với các tổ hợp afin (@def:afg-affine-subspace, @prop:afg-subspace-combinations). Các không gian con song song có các phương lồng nhau (@def:afg-parallel).
- Một ánh xạ afin là một ánh xạ tuyến tính cộng với một phép tịnh tiến, và ảnh của một cơ sở afin xác định nó (@def:afg-affine-map, @thm:afg-maps-basis). $\mathrm{AGL}_n(F) \cong F^n \rtimes \mathrm{GL}_n(F)$ (@prop:afg-semidirect), và các ánh xạ afin giữ nguyên tỉ số của các đoạn thẳng song song (@prop:afg-ratio-kept).
- Một song ánh của $\mathbb{R}^n$, $n \ge 2$, biến đường thẳng thành đường thẳng là afin (@thm:afg-fundamental), vì tự đẳng cấu duy nhất của $\mathbb{R}$ là ánh xạ đồng nhất (@lem:afg-real-automorphism).
- Ba đường Ceva gặp nhau hoặc song song khi tích các tỉ số có dấu bằng $1$ (@thm:afg-ceva), và ba điểm trên các đường thẳng chứa cạnh nằm trên một đường thẳng khi tích đó bằng $-1$ (@thm:afg-menelaus).
- Bao lồi là tập các tổ hợp lồi (@def:afg-convex-hull), và $n + 1$ điểm là đủ (@thm:afg-caratheodory). Mọi $n + 2$ điểm đều có một phân hoạch Radon (@thm:afg-radon), và các tập lồi gặp nhau theo từng $n + 1$ tập thì cùng gặp nhau (@thm:afg-helly).
- @alg:afg-hull tính bao lồi của $N$ điểm trong mặt phẳng trong thời gian tỉ lệ với $N \log N$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $(x : y : z)$ | điểm có tọa độ trọng tâm tỉ lệ với $(x, y, z)$ | @sec:afg-ceva-menelaus |
| $\operatorname{aff} X$ | bao afin của $X$ | @sec:afg-subspaces |
| $S \vee T$ | phép nối của hai không gian con afin | @sec:afg-subspaces |
| $\mathrm{AGL}_n(F)$ | nhóm afin của $F^n$ | @sec:afg-maps |
| $\operatorname{conv} X$ | bao lồi của $X$ | @sec:afg-convexity |
