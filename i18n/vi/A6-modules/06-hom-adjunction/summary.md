---
title: Tóm tắt
source: content/A6-modules/06-hom-adjunction/summary.md
source_hash: "70d6a213"
translator: agent
reviewed_by: ""
---

- $\operatorname{Hom}_R(M, N)$ là một nhóm abel, và là một môđun khi $R$ giao hoán. $\operatorname{Hom}_R(R/I, N) \cong N[I]$, và trên một miền iđêan chính, với $a$ và $b$ khác không, $\operatorname{Hom}(R/(a), R/(b)) \cong R/(\gcd(a, b))$ (@prop:hadj-cyclic-hom). Các ánh xạ đi ra từ một tổng trực tiếp và đi vào một tích là các họ ánh xạ, và các ánh xạ giữa các tổng hữu hạn là các ma trận (@prop:hadj-sums-products). Vì vậy cấp của $\operatorname{Hom}(A, B)$ với các nhóm abel hữu hạn là một tích các ƯCLN (@alg:hadj-hom-groups).
- $\operatorname{Hom}_R(M, -)$ và $\operatorname{Hom}_R(-, N)$ là khớp trái nhưng không khớp (@thm:hadj-left-exact). $P$ là xạ ảnh khi và chỉ khi $\operatorname{Hom}_R(P, -)$ là khớp (@thm:hadj-projective).
- Môđun đối ngẫu $M^* = \operatorname{Hom}_R(M, R)$ quên phần xoắn: $(\mathbb{Z}/n)^* = 0$ và $\mathbb{Q}^* = 0$. Ánh xạ $M \to M^{**}$ là tự nhiên, và là một đẳng cấu khi $M$ xạ ảnh hữu hạn sinh (@prop:hadj-double-dual). Với $M$ như vậy, ta có $M^* \otimes N \cong \operatorname{Hom}(M, N)$ (@thm:hadj-dual-tensor).
- Phép liên hợp tensor-Hom: $\operatorname{Hom}_S(M \otimes_R N, P) \cong \operatorname{Hom}_R(N, \operatorname{Hom}_S(M, P))$ với một $(S, R)$-song môđun $M$, qua $f \mapsto (n \mapsto f(- \otimes n))$, và nó tương thích với các ánh xạ (@thm:hadj-adjunction).
- Với $R \to S$, mỗi ánh xạ $R$-tuyến tính $M \to N$ vào một $S$-môđun mở rộng thành đúng một ánh xạ $S$-tuyến tính $S \otimes_R M \to N$ (@thm:hadj-scalars). Với các nhóm, đây là luật thuận nghịch Frobenius cho môđun cảm sinh $k[G] \otimes_{k[H]} V$, có số chiều $[G : H] \dim V$ (@def:hadj-induced-module, @prop:hadj-frobenius-reciprocity).
- Các ma trận $X$ với $XA = BX$ tạo thành một không gian có số chiều $\sum_{i, j} \deg \gcd(d_i, e_j)$, lấy trên các nhân tử bất biến (@thm:hadj-commuting-dimension). Tâm hóa tử của $A$ có số chiều ít nhất là $n$, với dấu bằng xảy ra khi và chỉ khi $A$ có đúng một nhân tử bất biến (@exr:hadj-frobenius1910), và $XA - BX = C$ luôn có đúng một nghiệm khi các đa thức tối tiểu nguyên tố cùng nhau.
- Chỉ riêng phép liên hợp, không cần thêm gì khác, đã chứng minh được rằng phép lấy tích tensor là khớp phải và bảo toàn tổng trực tiếp (@prop:hadj-left-adjoint).
