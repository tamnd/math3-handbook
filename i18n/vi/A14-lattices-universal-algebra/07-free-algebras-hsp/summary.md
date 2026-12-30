---
title: "Tóm tắt"
source: content/A14-lattices-universal-algebra/07-free-algebras-hsp/summary.md
source_hash: "1a3b954c"
translator: agent
reviewed_by: ""
---

- Các toán tử $\mathsf{H}$, $\mathsf{S}$ và $\mathsf{P}$ là các toán tử bao đóng trên các lớp, với $\mathsf{SH} \leq \mathsf{HS}$, $\mathsf{PS} \leq \mathsf{SP}$ và $\mathsf{PH} \leq \mathsf{HP}$ (@prop:hsp-operator-rules). Vậy $\mathsf{HSP}(\mathcal{K})$ là đa tạp nhỏ nhất chứa $\mathcal{K}$ (@thm:hsp-tarski).
- Từ đại số hạng thức $T(X)$ vào $A$, chỉ có đúng một đồng cấu mở rộng mỗi ánh xạ $X \to A$ (@lem:hsp-term-universal). Các đồng cấu và các tương đẳng tôn trọng các phép toán hạng thức, và các giá trị của các hạng thức lấp đầy $\operatorname{Sg}^A(Y)$ (@prop:hsp-term-preserved).
- $\operatorname{Id}$ và $\operatorname{Mod}$ tạo thành một phép đối cực giữa các lớp và các tập đồng nhất thức (@prop:hsp-galois). Các toán tử $\mathsf{H}$, $\mathsf{S}$ và $\mathsf{P}$ bảo toàn các đồng nhất thức, nên $\operatorname{Id} \mathcal{K} = \operatorname{Id} \mathsf{V}(\mathcal{K})$ (@lem:hsp-identities-preserved).
- Đại số tự do $F_{\mathcal{K}}(X) = T(X)/\theta_{\mathcal{K}}(X)$ nằm trong $\mathsf{SP}(\mathcal{K})$, và mỗi ánh xạ $X \to A$ với $A \in \mathsf{V}(\mathcal{K})$ mở rộng thành chỉ có đúng một đồng cấu (@thm:hsp-free-universal). Với $X$ vô hạn, đại số này thỏa mãn đúng các đồng nhất thức của $\mathcal{K}$, không hơn không kém (@prop:hsp-free-identities).
- Định lý của Birkhoff: $\mathsf{HSP}(\mathcal{K}) = \operatorname{Mod} \operatorname{Id} \mathcal{K}$, nên các đa tạp là các lớp $\operatorname{Mod} \Sigma$ (@thm:hsp-birkhoff). Các trường và các miền nguyên không phải là đa tạp, và cả hai lớp đều sinh ra đa tạp các vành giao hoán (@ex:hsp-not-varieties).
- Các đồng nhất thức mà năm quy tắc suy dẫn được chính là các đồng nhất thức đúng trong mọi mô hình của $\Sigma$ (@thm:hsp-completeness). Các đồng nhất thức suy dẫn được lập thành tương đẳng bất biến hoàn toàn nhỏ nhất chứa $\Sigma$ (@lem:hsp-derivable). Các đa tạp tương ứng với các tương đẳng bất biến hoàn toàn của $T(X_\omega)$, với quan hệ bao hàm bị đảo ngược (@prop:hsp-theories).
- Với một đại số hữu hạn $A$, $F_A(X_n)$ là đại số con của $A^{A^n}$ sinh bởi các phép chiếu, nên $\mathsf{V}(A)$ là hữu hạn địa phương (@prop:hsp-locally-finite). Các nhóm có số mũ $2$ cho $2^n$ (@ex:hsp-exponent-two), và các dàn phân phối cho $18$ với $n = 3$ (@ex:hsp-free-distributive).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathsf{H}(\mathcal{K})$ | lớp các ảnh đồng cấu của các thành viên của $\mathcal{K}$ | @sec:hsp-operators |
| $\mathsf{S}(\mathcal{K})$ | lớp các đại số đẳng cấu với các đại số con của các thành viên của $\mathcal{K}$ | @sec:hsp-operators |
| $\mathsf{P}(\mathcal{K})$ | lớp các đại số đẳng cấu với các tích của các thành viên của $\mathcal{K}$ | @sec:hsp-operators |
| $\mathsf{I}(\mathcal{K})$ | lớp các đại số đẳng cấu với các thành viên của $\mathcal{K}$ | @sec:hsp-operators |
| $\mathsf{V}(\mathcal{K})$ | đa tạp sinh bởi $\mathcal{K}$, tức là lớp $\mathsf{HSP}(\mathcal{K})$ | @sec:hsp-operators |
| $T(X)$ | đại số hạng thức trên một tập biến $X$ | @sec:hsp-terms |
| $X_\omega$ | tập các biến $x_1, x_2, x_3, \dots$ | @sec:hsp-terms |
| $X_n$ | tập các biến $x_1, \dots, x_n$ | @sec:hsp-terms |
| $t^A$ | phép toán hạng thức của một hạng thức $t$ trên một đại số $A$ | @sec:hsp-terms |
| $s \approx t$ | đồng nhất thức có hai vế $s$ và $t$ | @sec:hsp-identities |
| $\operatorname{Id} \mathcal{K}$ | các đồng nhất thức trên $X_\omega$ đúng trong mỗi thành viên của $\mathcal{K}$ | @sec:hsp-identities |
| $\operatorname{Mod} \Sigma$ | lớp các đại số thỏa mãn mỗi đồng nhất thức của $\Sigma$ | @sec:hsp-identities |
| $\theta_{\mathcal{K}}(X)$ | tương đẳng của $T(X)$ gồm các đồng nhất thức của $\mathcal{K}$ | @sec:hsp-free-algebras |
| $F_{\mathcal{K}}(X)$ | đại số tự do của lớp $\mathcal{K}$ trên $X$ | @sec:hsp-free-algebras |
| $\bar{t}$ | lớp của một hạng thức $t$ trong $F_{\mathcal{K}}(X)$ | @sec:hsp-free-algebras |
| $\Sigma \vdash s \approx t$ | đồng nhất thức $s \approx t$ suy dẫn được từ $\Sigma$ bằng năm quy tắc | @sec:hsp-equational-logic |
| $\theta^{\vdash}_\Sigma(X)$ | tập các đồng nhất thức trên $X$ suy dẫn được từ $\Sigma$ | @sec:hsp-equational-logic |
