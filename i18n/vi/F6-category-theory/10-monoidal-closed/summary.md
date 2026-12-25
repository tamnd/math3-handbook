---
title: Tóm tắt
source: content/F6-category-theory/10-monoidal-closed/summary.md
source_hash: "31f70440"
translator: agent
reviewed_by: ""
---

- Một phạm trù monoidal có một tích $A \otimes B$ của các vật và các cấu xạ, một vật đơn vị $I$, và các đẳng cấu tự nhiên $\alpha$, $\lambda$ và $\rho$ thỏa mãn ngũ giác và tam giác (@def:mcc-monoidal). Các tập hợp, các không gian vectơ, các tự hàm tử và các ma trận cho các ví dụ.
- Theo định lý nhất quán, mọi biểu đồ dựng từ $\alpha$, $\lambda$ và $\rho$ đều giao hoán (@thm:mcc-coherence). Một hàm tử monoidal lỏng có một cấu xạ tự nhiên $\varphi \colon F(A) \otimes F(B) \to F(A \otimes B)$, và hàm tử không gian vectơ tự do là mạnh (@prop:mcc-free-strong).
- Một phép bện là một đẳng cấu tự nhiên $\sigma_{A, B} \colon A \otimes B \to B \otimes A$ thỏa mãn hai lục giác, và nó là một phép đối xứng khi $\sigma_{B, A} \sigma_{A, B} = 1$ (@def:mcc-braided). Trên các không gian vectơ phân bậc, quy tắc dấu là một phép đối xứng khác với phép đổi chỗ (@prop:mcc-graded-symmetric).
- Một vật vị nhóm có $\mu \colon M \otimes M \to M$ và $\eta \colon I \to M$ với các luật vị nhóm dưới dạng đẳng thức giữa các cấu xạ (@def:mcc-monoid-object). Các vật vị nhóm là các vị nhóm, các vành, các đại số và các vị nhóm tôpô trong bốn phạm trù (@thm:mcc-monoid-objects), và là các đơn tử trong các tự hàm tử (@thm:mcc-endofunctor-monads).
- Một phạm trù monoidal là đóng khi mỗi $- \otimes A$ có một liên hợp phải $[A, -]$ (@def:mcc-closed). Các không gian vectơ là đóng với $[V, W] = \operatorname{Hom}(V, W)$ (@thm:mcc-vect-closed).
- Một phạm trù đóng Descartes có các lũy thừa $B^A$ với $\operatorname{ev} \colon B^A \times A \to B$ (@def:mcc-cartesian-closed). Các tập hợp, các phạm trù nhỏ và các tiền bó là đóng Descartes (@thm:mcc-set-ccc, @thm:mcc-presheaf-ccc). Các không gian tôpô thì không (@prop:mcc-top-not-ccc), nhưng một không gian Hausdorff compact địa phương có lũy thừa (@prop:mcc-exponential-law).
- Trong một phạm trù đóng Descartes, tích phân phối đối với đối tích (@prop:mcc-distributive). Vậy một phạm trù có một vật không và một vật khác không thì không đóng Descartes.
- Các số hạng của phép tính $\lambda$ có kiểu đơn giản là các cấu xạ của mỗi phạm trù đóng Descartes, với phép trừu tượng hóa là chuyển vị (@eq:mcc-interpretation), và các quy tắc $\beta$ và $\eta$ đúng (@prop:mcc-beta-eta). Các số hạng lập thành phạm trù đóng Descartes tự do.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $A \otimes B$ | tích monoidal của hai vật hoặc của hai cấu xạ của một phạm trù monoidal | @sec:mcc-monoidal |
| $I$ | vật đơn vị của một phạm trù monoidal | @sec:mcc-monoidal |
| $\alpha_{A, B, C}$ | phép kết hợp của một phạm trù monoidal, từ $(A \otimes B) \otimes C$ tới $A \otimes (B \otimes C)$ | @sec:mcc-monoidal |
| $\lambda_{A}$ | phép đơn vị trái của một phạm trù monoidal, từ $I \otimes A$ tới $A$ | @sec:mcc-monoidal |
| $\rho_{A}$ | phép đơn vị phải của một phạm trù monoidal, từ $A \otimes I$ tới $A$ | @sec:mcc-monoidal |
| $\sigma_{A, B}$ | phép bện của một phạm trù monoidal bện, từ $A \otimes B$ tới $B \otimes A$ | @sec:mcc-braided |
| $[A, B]$ | hom trong của hai vật $A$ và $B$ của một phạm trù monoidal đóng | @sec:mcc-closed |
| $B^{A}$ | vật lũy thừa của $A$ và $B$ trong một phạm trù đóng Descartes | @sec:mcc-closed |
| $\operatorname{ev}$ | cấu xạ lấy giá trị của một hom trong hoặc của một vật lũy thừa | @sec:mcc-closed |
