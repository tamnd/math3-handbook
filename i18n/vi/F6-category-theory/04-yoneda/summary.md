---
title: Tóm tắt
source: content/F6-category-theory/04-yoneda/summary.md
source_hash: "273bbe9b"
translator: agent
reviewed_by: ""
---

- Định lý Cayley nói rằng một nhóm được biết qua các phép nhân trái của nó, và đó chính là các song ánh giao hoán với các phép nhân phải (@thm:yon-cayley). Một phần tử của một tập sắp thứ tự bộ phận được biết qua tập dưới của nó (@prop:yon-down-sets). Bổ đề Yoneda là cùng phát biểu đó cho mọi phạm trù.
- Một tiền bó trên $\mathcal{C}$ là một hàm tử $\mathcal{C}^{\mathrm{op}} \to \mathsf{Set}$ (@def:yon-presheaf), và nó biểu diễn được khi nó đẳng cấu tự nhiên với một hàm tử Hom $\operatorname{Hom}(-, X)$ (@def:yon-representable). Các tập con được biểu diễn bởi $\{0, 1\}$ (@prop:yon-power-set), các tập mở bởi không gian Sierpiński (@prop:yon-sierpinski), và các phần tử khả nghịch của vành giao hoán bởi $\mathbb{Z}[x, x^{-1}]$ (@prop:yon-ring-units).
- Bổ đề Yoneda: các phép biến đổi tự nhiên $\operatorname{Hom}(-, X) \Rightarrow F$ tương ứng với các phần tử của $F(X)$, qua $\alpha \mapsto \alpha_X(1_X)$, với nghịch đảo $x \mapsto (f \mapsto F(f)(x))$, và song ánh này tự nhiên theo $X$ và theo $F$ (@thm:yon-lemma). Dạng hiệp biến đúng cho các hàm tử $\mathcal{C} \to \mathsf{Set}$ (@cor:yon-covariant).
- Phép nhúng Yoneda $\mathsf{y} \colon \mathcal{C} \to [\mathcal{C}^{\mathrm{op}}, \mathsf{Set}]$ là đầy đủ và trung thành (@thm:yon-embedding). Vì vậy $X \cong Y$ khi và chỉ khi $\operatorname{Hom}(-, X) \cong \operatorname{Hom}(-, Y)$ (@cor:yon-iso), và mọi phạm trù nhỏ tương đương với một phạm trù con đầy của một phạm trù các tiền bó.
- Một phần tử phổ dụng của $F$ là một cặp $(A, a)$ với $a \in F(A)$ sao cho mỗi phần tử của $F$ là $F(f)(a)$ với đúng một $f$ (@def:yon-universal-element). Các phần tử phổ dụng chính là các phép biểu diễn (@prop:yon-universal). Nhóm tự do, vành đa thức, trường các thương, vành thương, tích tensor, tích và không gian thương là các phần tử phổ dụng (@ex:yon-universal), và hai phần tử phổ dụng của cùng một hàm tử đẳng cấu với nhau qua đúng một đẳng cấu (@thm:yon-unique).
- Phạm trù các phần tử $\operatorname{el}(F)$ có các vật là các cặp $(X, x)$ với $x \in F(X)$ (@def:yon-elements). Các vật cuối của nó là các phần tử phổ dụng của $F$, nên $F$ biểu diễn được khi và chỉ khi $\operatorname{el}(F)$ có một vật cuối (@thm:yon-elements). Với một tác động nhóm, nó là grupoit tác động.
- Trên một phạm trù hữu hạn, gói `yoneda` kiểm tra các tiền bó, liệt kê các phép biến đổi tự nhiên bằng một phép tìm kiếm, và dựng phạm trù các phần tử, và các phép thử của nó kiểm tra @thm:yon-lemma và @thm:yon-elements trên các đồ thị ngẫu nhiên.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{Nat}(F, G)$ | tập các phép biến đổi tự nhiên từ một hàm tử $F$ đến một hàm tử $G$ | @sec:yon-representable |
| $\mathsf{y}$ | phép nhúng Yoneda của một phạm trù $\mathcal{C}$ vào các tiền bó trên $\mathcal{C}$ | @sec:yon-embedding |
| $\mathord{\downarrow} x$ | tập dưới của một phần tử $x$ của một tập sắp thứ tự bộ phận, tức là tập các $y$ với $y \le x$ | @sec:yon-cayley |
| $\operatorname{el}(F)$ | phạm trù các phần tử của một tiền bó $F$ | @sec:yon-elements |
