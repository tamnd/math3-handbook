---
title: "Tóm tắt"
source: content/F8-model-theory/09-fraisse-limits/summary.md
source_hash: "d021bc8a"
translator: agent
reviewed_by: ""
---

- Tuổi của một cấu trúc là lớp các cấu trúc con hữu hạn sinh của nó, sai khác một đẳng cấu (@def:frai-age). Một lớp có đếm được lớp đẳng cấu, có tính chất di truyền và tính chất nhúng chung là tuổi của một cấu trúc đếm được (@thm:frai-age).
- Một lớp Fraïssé còn có tính chất hợp nhất (@def:frai-amalgamation). Nó là tuổi của đúng một cấu trúc đếm được siêu thuần nhất, sai khác một đẳng cấu, và đó là giới hạn Fraïssé của nó (@thm:frai-fraisse). Siêu thuần nhất nghĩa là có tính chất mở rộng (@lem:frai-extension-homogeneous).
- Các giới hạn: tập sắp thứ tự $\mathbb{Q}$, đồ thị ngẫu nhiên, các đồ thị Henson (@prop:frai-henson), một thứ tự bộ phận phổ dụng, đại số Boole không có nguyên tử, một không gian vectơ vô hạn trên một trường hữu hạn. Lớp các rừng không có tính chất hợp nhất (@prop:frai-forests).
- Trong một ngôn ngữ hữu hạn chỉ gồm các ký hiệu quan hệ, lý thuyết của một giới hạn là đầy đủ và khử được lượng từ, và lý thuyết ấy là $\aleph_0$-phạm trù nếu giới hạn vô hạn (@thm:frai-theory).
- Đồ thị ngẫu nhiên là đồ thị đếm được có tính chất mở rộng (@def:frai-extension-property, @thm:frai-random-graph). Đồ thị chữ số là một bản sao của nó (@prop:frai-digits), và khi chia nó thành hữu hạn phần, luôn có một phần cũng là một bản sao của nó (@prop:frai-pieces).
- Một phép đếm (@lem:frai-count) cho luật 0-1: một câu về đồ thị đúng trong hầu hết mọi đồ thị hữu hạn khi và chỉ khi câu ấy đúng trong $\mathfrak{R}$, còn nếu câu ấy sai trong $\mathfrak{R}$ thì nó sai trong hầu hết mọi đồ thị hữu hạn (@thm:frai-zero-one). Vậy $\mathfrak{R}$ là giả hữu hạn (@cor:frai-pseudofinite), và “chẵn” không phải là một tính chất bậc nhất (@ex:frai-even).
- Các quỹ đạo của nhóm tự đẳng cấu của một giới hạn là các kiểu không có lượng từ (@prop:frai-orbits). Các tự đẳng cấu của $\mathbb{Q}$ được viết ra tường minh (@prop:frai-extend-automorphism). Ta đã biết tất cả các đồ thị đếm được siêu thuần nhất (@thm:frai-lachlan-woodrow), và tính cực kỳ amenable tương ứng với tính chất Ramsey (@thm:frai-kpt).
- Một phép tìm kiếm cho các nhân chứng nhỏ nhất trong đồ thị chữ số (@alg:frai-witness), và các đồ thị Paley thỏa mãn các tiên đề mở rộng cho các tập nhỏ.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
|---|---|---|
| $\langle X \rangle$ | cấu trúc con sinh bởi $X$ | 9.2 |
| $\operatorname{Age}(\mathfrak{M})$ | lớp các cấu trúc hữu hạn sinh nhúng được vào $\mathfrak{M}$ | 9.2 |
| $\mathfrak{H}_n$ | đồ thị Henson: giới hạn của các đồ thị không chứa $K_n$ | 9.4 |
| $\delta_{\mathfrak{D}}$ | công thức mô tả cấu trúc hữu hạn $\mathfrak{D}$ | 9.5 |
| $T_{\mathcal{K}}$ | lý thuyết của giới hạn của $\mathcal{K}$ | 9.5 |
| $\mathfrak{R}$ | đồ thị ngẫu nhiên | 9.6 |
| $\mu_n(\sigma)$ | tỉ lệ các đồ thị trên $\{1, \dots, n\}$ trong đó $\sigma$ đúng | 9.7 |
| $f(n, m)$ | $\binom{n}{m} 2^m (1 - 2^{-m})^{n - m}$ | 9.7 |
| $m K_r$ | hợp của $m$ đồ thị đầy đủ rời nhau, mỗi đồ thị có $r$ đỉnh | 9.8 |
| $P_q$ | đồ thị Paley trên $\mathbb{F}_q$ | 9.9 |
