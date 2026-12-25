---
title: Tóm tắt
source: content/F14-monoidal-categories/01-monoidal-categories/summary.md
source_hash: "8cfe9d7a"
translator: agent
reviewed_by: ""
---

- Một phạm trù monoidal có một tích $\otimes$, một vật đơn vị $I$ và các đẳng cấu $\alpha$, $\lambda$ và $\rho$ với ngũ giác và tam giác. Trong số các ví dụ có các biểu diễn (@def:mnct-rep) và các không gian phân bậc (@def:mnct-graded). Một phạm trù monoidal tuyến tính có $\otimes$ song tuyến tính trên các cấu xạ (@def:mnct-linear).
- Các hàm tử $I \otimes -$ và $- \otimes I$ là trung thành (@lem:mnct-cancel). Vậy $\lambda_{A \otimes B} \circ \alpha_{I, A, B} = \lambda_A \otimes 1_B$, đẳng thức đối xứng gương của nó và $\lambda_I = \rho_I$ suy ra từ các tiên đề (@thm:mnct-kelly). Hai vật đơn vị đẳng cấu qua đúng một ánh xạ tôn trọng $\lambda$ (@prop:mnct-unit-unique).
- Hai tích có đơn vị thỏa mãn luật hoán đổi thì bằng nhau, giao hoán và có tính kết hợp (@thm:mnct-eckmann-hilton). Vậy các vô hướng $\operatorname{End}(I)$ giao hoán (@cor:mnct-scalars). Chúng tác động lên các cấu xạ từ cả hai phía, và hai tác động có thể khác nhau (@prop:mnct-two-actions).
- Các hàm tử monoidal lỏng, đối lỏng (@def:mnct-oplax) và mạnh giữ tích bằng một ánh xạ theo một chiều, theo chiều kia, hoặc bằng một đẳng cấu. Hợp thành có cùng loại (@prop:mnct-compose), và $\operatorname{Hom}(I, -)$ là lỏng (@prop:mnct-points). Một phép biến đổi tự nhiên monoidal tôn trọng các ánh xạ này (@def:mnct-monoidal-transformation).
- Với $L \dashv R$, các cấu trúc đối lỏng trên $L$ tương ứng với các cấu trúc lỏng trên $R$ (@thm:mnct-adjoint). Tựa nghịch đảo liên hợp của một tương đương monoidal có đúng một cấu trúc monoidal mạnh phù hợp (@thm:mnct-equivalence). Có thể chuyển một cấu trúc monoidal dọc theo một tương đương (@prop:mnct-transport).
- Các vô hướng $\omega(a, b, c)$ trên các không gian $G$-phân bậc cho một phép kết hợp khi và chỉ khi $\omega$ là một 3-đối chu trình, và các phép đơn vị thông thường phù hợp khi và chỉ khi $\omega$ là chuẩn hóa (@thm:mnct-vec-omega). Các ánh xạ tích có thể khử các đối bờ, và chỉ khử được các đối bờ (@prop:mnct-coboundary).
- Với $\mathbb{Z}/2$, dấu $\omega(1, 1, 1) = -1$ là một đối chu trình và không phải là đối bờ nếu $-1 \neq 1$ (@prop:mnct-z2).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $I$ | vật đơn vị của một phạm trù monoidal | @sec:mnct-examples |
| $A \otimes B$ | tích của hai vật hoặc của hai cấu xạ của một phạm trù monoidal | @sec:mnct-examples |
| $\alpha_{A, B, C}$ | phép kết hợp, từ $(A \otimes B) \otimes C$ tới $A \otimes (B \otimes C)$ | @sec:mnct-examples |
| $\lambda_A$ | phép đơn vị trái, từ $I \otimes A$ tới $A$ | @sec:mnct-examples |
| $\rho_A$ | phép đơn vị phải, từ $A \otimes I$ tới $A$ | @sec:mnct-examples |
| $\operatorname{Rep}_K(G)$ | phạm trù các biểu diễn hữu hạn chiều của $G$ trên $K$ | @sec:mnct-examples |
| $\mathsf{Vect}_K(G)$ | phạm trù các không gian vectơ $G$-phân bậc trên $K$ | @sec:mnct-examples |
| $K_a$ | trường $K$ xem như một không gian phân bậc ở bậc $a$ | @sec:mnct-examples |
| $\operatorname{End}(I)$ | các tự đồng cấu của vật đơn vị, tức các vô hướng của một phạm trù monoidal | @sec:mnct-scalars |
| $\varphi_{A, B}$ | ánh xạ $F(A) \otimes F(B) \to F(A \otimes B)$ của một hàm tử monoidal lỏng | @sec:mnct-functors |
| $\psi_{A, B}$ | ánh xạ $F(A \otimes B) \to F(A) \otimes F(B)$ của một hàm tử monoidal đối lỏng | @sec:mnct-functors |
| $\omega(a, b, c)$ | giá trị của một 3-đối chu trình $\omega$, một phần tử khác không của $K$ | @sec:mnct-cocycle |
| $\partial \beta$ | đối bờ của một ánh xạ $\beta$ từ $G^2$ tới $K^\times$ | @sec:mnct-cocycle |
| $\mathsf{Vect}_K(G, \omega)$ | các không gian $G$-phân bậc với phép kết hợp $\alpha^\omega$ | @sec:mnct-cocycle |
