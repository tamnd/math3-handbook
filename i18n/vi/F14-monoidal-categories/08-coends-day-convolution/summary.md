---
title: Tóm tắt
source: content/F14-monoidal-categories/08-coends-day-convolution/summary.md
source_hash: "3cbc68a9"
translator: agent
reviewed_by: ""
---

- Một mút là một bộ cân bằng của các tích (@prop:cody-existence). Một hàm tử hom biến một đối mút ở vị trí thứ nhất thành một mút (@prop:cody-hom), và ta có thể đổi thứ tự của hai mút hoặc hai đối mút (@thm:cody-fubini).
- Ta có thể bỏ một hàm tử hom ở dưới một đối mút: $\int^x \mathcal{C}(x, a) \times F(x) \cong F(a)$ (@thm:cody-co-yoneda). Với quy tắc này, mở rộng Kan trái là một đối mút (@prop:cody-kan).
- Tích tensor của một tiền bó và một hàm tử thỏa mãn $w f \otimes x = w \otimes f x$ (@def:cody-tensor). Nó là liên hợp trái của một hàm tử hom (@prop:cody-tensor-hom). Đối mút của $\operatorname{Hom}_K(V, V)$ là $K$, với vết là ánh xạ phổ dụng (@prop:cody-trace).
- Các profunctor được hợp thành bằng một đối mút trên phạm trù ở giữa (@def:cody-profunctor, @prop:cody-composition). Một hàm tử cho một cặp profunctor liên hợp (@prop:cody-representable).
- Bao Karoubi thêm một ảnh cho mỗi lũy đẳng, và nó là phổ dụng với tính chất này (@thm:cody-karoubi). Mọi lũy đẳng của một phạm trù nhỏ chẻ ra khi và chỉ khi mỗi tiền bó có liên hợp phải, xem như một profunctor từ $\mathsf{1}$, đều biểu diễn được (@prop:cody-cauchy).
- Tích chập Day biến các hàm tử trên một phạm trù monoidal nhỏ thành một phạm trù monoidal đóng (@thm:cody-day). Các vị nhóm đối với nó là các hàm tử monoidal lỏng (@thm:cody-day-monoids). Với các loài, nó tách một tập thành hai phần (@prop:cody-species).
- Một hàm tử monoidal $\mathcal{A} \to \mathcal{E}$ mở rộng lên các tiền bó trên $\mathcal{A}$, theo một cách duy nhất sai khác một đẳng cấu, nếu ta đòi hỏi phần mở rộng bảo toàn các đối giới hạn (@thm:cody-day-universal).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\int_c T(c, c)$, $\int^c T(c, c)$ | mút và đối mút của $T$ | @sec:cody-ends |
| $S \cdot E$ | đối tích của các bản sao của $E$, một bản sao cho mỗi phần tử của tập $S$ | @sec:cody-co-yoneda |
| $W \otimes_{\mathcal{C}} F$ | tích tensor của một tiền bó $W$ và một hàm tử $F$ | @sec:cody-tensor |
| $Q \circ P$ | hợp thành của hai profunctor | @sec:cody-profunctors |
| $H_{\mathcal{A}}$ | profunctor đơn vị của $\mathcal{A}$, là hàm tử hom của nó | @sec:cody-profunctors |
| $F_*$ | profunctor $(b, a) \mapsto \mathcal{B}(b, F(a))$ của một hàm tử $F$ | @sec:cody-profunctors |
| $F^*$ | profunctor $(a, b) \mapsto \mathcal{B}(F(a), b)$ của một hàm tử $F$ | @sec:cody-profunctors |
| $\operatorname{Kar}(\mathcal{C})$ | bao Karoubi của $\mathcal{C}$ | @sec:cody-karoubi |
| $\mathcal{C}^{\oplus}$ | phạm trù các dãy hữu hạn gồm các vật của $\mathcal{C}$, với các ma trận là các cấu xạ | @sec:cody-karoubi |
| $F * G$ | tích chập Day của $F$ và $G$ | @sec:cody-day |
| $x * y$ | phần tử sinh của $F * G$ ứng với $x \in F(a)$ và $y \in G(b)$ | @sec:cody-day |
| $J$ | đơn vị $\mathcal{A}(I, -)$ của tích chập Day | @sec:cody-day |
| $\widehat{F}$ | phần mở rộng của một hàm tử monoidal $F$ lên các tiền bó | @sec:cody-universal |
