---
title: Tóm tắt
source: content/F14-monoidal-categories/07-enriched-categories/summary.md
source_hash: "60a9df30"
translator: agent
reviewed_by: ""
---

- Một phạm trù làm giàu trên một phạm trù monoidal $\mathcal{V}$ có các vật hom trong $\mathcal{V}$ (@def:enrc-category). Cùng với các hàm tử và các phép biến đổi, các phạm trù làm giàu nhỏ tạo thành một 2-phạm trù (@prop:enrc-two-category). Phạm trù đối và tích cần một phép bện (@prop:enrc-opposite).
- Trên $[0, \infty]$ với phép cộng, các phạm trù làm giàu nhỏ là các không gian mêtric Lawvere, và các hàm tử làm giàu là các ánh xạ không giãn (@prop:enrc-metric).
- Một hàm tử monoidal lỏng đổi cơ sở, và không cần phép bện nào (@thm:enrc-change).
- Một phạm trù monoidal đóng được làm giàu trên chính nó (@thm:enrc-self). Khi có tính đối xứng và các giới hạn nhỏ, các phép biến đổi giữa hai hàm tử trên một phạm trù nhỏ tạo thành một vật của $\mathcal{V}$ (@prop:enrc-functor-category).
- Bổ đề Yoneda yếu là một song ánh với các điểm $I \to F(a)$ (@thm:enrc-weak-yoneda). Bổ đề mạnh là một đẳng cấu của $\mathcal{V}$ (@thm:enrc-strong-yoneda). Với các khoảng cách, nó là $d(x, y) = \sup_z (d(z, y) - d(z, x))^+$ (@cor:enrc-kuratowski).
- Một giới hạn có trọng là một bộ cân bằng của các tích của các đối tensor, trong đó các tích và các bộ cân bằng đều theo nón (@thm:enrc-weighted).
- Các cặp liên hợp trên một không gian mêtric là các điểm của bổ sung đầy đủ của nó (@thm:enrc-cauchy).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathcal{A}(a, b)$ | vật hom của một phạm trù $\mathcal{A}$ làm giàu trên $\mathcal{V}$ | @sec:enrc-categories |
| $f \cdot g$ | hợp thành $M \circ (f \otimes g)$ của hai cấu xạ đi vào các vật hom | @sec:enrc-categories |
| $j_a$ | đơn vị $I \to \mathcal{A}(a, a)$ của một phạm trù làm giàu | @sec:enrc-categories |
| $(v - u)^+$ | hom trong của $[0, \infty]$, bằng $\max(v - u, 0)$ và bằng $0$ khi $u = \infty$ | @sec:enrc-lawvere |
| $F_* \mathcal{A}$ | phép đổi phạm trù làm giàu của $\mathcal{A}$ dọc theo một hàm tử monoidal lỏng $F$ | @sec:enrc-base |
| $\mathcal{A}_0$ | phạm trù nền của $\mathcal{A}$ | @sec:enrc-base |
| $f^\flat$ | chuyển vị $X \otimes Y \to Z$ của một cấu xạ $f \colon X \to [Y, Z]$ | @sec:enrc-self |
| $X \pitchfork b$ | đối tensor của vật $b$ với vật $X$ của $\mathcal{V}$ | @sec:enrc-self |
| $X \odot b$ | tensor của vật $b$ với vật $X$ của $\mathcal{V}$ | @sec:enrc-self |
| $[\mathcal{A}, \mathcal{B}](F, G)$ | vật các phép biến đổi giữa hai hàm tử làm giàu | @sec:enrc-self |
| $\{\phi, G\}$ | giới hạn của $G$ với trọng $\phi$ | @sec:enrc-weighted |
