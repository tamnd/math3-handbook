---
title: Tóm tắt
source: content/A4-rings/08-modules/summary.md
source_hash: "700a3ff7"
translator: agent
reviewed_by: ""
---

- Một môđun trên một vành giao hoán $R$ là một nhóm abel với một phép nhân với các phần tử của $R$ tuân theo các quy tắc của một không gian vectơ (@def:modh-module). Các không gian vectơ là các môđun trên một trường, các nhóm abel là các môđun trên $\mathbb{Z}$, và một toán tử $T$ trên $V$ biến $V$ thành một môđun $V_T$ trên $F[x]$. Một đồng cấu môđun bảo toàn tổng và tích với vô hướng (@def:modh-homomorphism).
- Một môđun con là một nhóm con đóng với phép nhân vô hướng, và thương $M/N$ lại là một môđun (@def:modh-submodule, @def:modh-quotient). Các môđun con của $V_T$ là các không gian con bất biến dưới $T$. Các định lý đẳng cấu đúng cho môđun với cùng dạng như cho nhóm và vành (@thm:modh-isomorphism-theorems).
- $\operatorname{Hom}_R(M, N)$ là một $R$-môđun, và $\operatorname{Hom}_R(R, M) \cong M$ (@prop:modh-hom-from-r). Một đồng cấu có hạt nhân, ảnh và đối hạt nhân. Trên $\mathbb{Z}$, $\operatorname{Hom}(\mathbb{Z}/m, \mathbb{Z}/n) \cong \mathbb{Z}/\gcd(m, n)$ (@prop:modh-hom-cyclic).
- $M = N \oplus K$ khi và chỉ khi $N \cap K = 0$ và $N + K = M$ (@prop:modh-internal). Một môđun con là một hạng tử trực tiếp khi và chỉ khi có một đồng cấu $M \to N$ giữ cố định $N$ (@prop:modh-summand). Trên $\mathbb{Z}$ một môđun con không nhất thiết có phần bù: $2\mathbb{Z}$ không có phần bù trong $\mathbb{Z}$.
- Một môđun tự do có một cơ sở, và một đồng cấu đi ra từ nó có thể gửi cơ sở đến bất cứ đâu (@thm:modh-free-universal). Mọi môđun là thương của một môđun tự do (@prop:modh-quotient-of-free). Trên một vành giao hoán khác không, $R^m \cong R^n$ chỉ khi $m = n$ (@thm:modh-rank). Một ma trận trên $R$ khả nghịch khi và chỉ khi định thức của nó là một phần tử khả nghịch. $\mathbb{Z}/n$ và $\mathbb{Q}$ không tự do trên $\mathbb{Z}$ (@prop:modh-q-not-free).
- Một dãy khớp ngắn $0 \to N \to M \to P \to 0$ chẻ ra khi và chỉ khi $M \cong N \oplus P$ tương thích với các ánh xạ (@thm:modh-split). Mọi dãy khớp ngắn kết thúc ở một môđun tự do đều chẻ ra (@prop:modh-free-splits). Dãy $0 \to \mathbb{Z}/2 \to \mathbb{Z}/4 \to \mathbb{Z}/2 \to 0$ thì không.
- $Rm \cong R/\operatorname{Ann}(m)$ (@prop:modh-cyclic). Trên một miền nguyên, các phần tử xoắn tạo thành một môđun con, và $M/M_{\mathrm{tors}}$ không xoắn (@prop:modh-torsion-submodule).
- Một ma trận $A$ trình bày môđun $R^n / AR^k$ (@def:modh-presentation). Các ma trận tương đương trình bày các môđun đẳng cấu, và $xI - A$ trình bày $V_A$ trên $F[x]$. Trên $\mathbb{Z}$, phép rút gọn cột về dạng bậc thang cho cấp của $\mathbb{Z}^n / A\mathbb{Z}^k$ bằng tích các phần tử trụ, và bằng $|\det A|$ với một ma trận vuông (@alg:modh-quotient-order, @prop:modh-quotient-order).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $V_T$ | môđun trên $F[x]$ của một toán tử $T$ trên $V$ | @sec:modh-modules |
| $\operatorname{Hom}_R(M, N)$ | môđun các đồng cấu từ $M$ đến $N$ | @sec:modh-homomorphisms |
| $\operatorname{coker} \varphi$ | đối hạt nhân của $\varphi$, thương của đích của nó cho ảnh của nó | @sec:modh-homomorphisms |
| $M \oplus N$ | tổng trực tiếp của hai môđun | @sec:modh-direct-sums |
| $\operatorname{Ann}(m)$ | linh hóa tử của $m$, các vô hướng $r$ với $rm = 0$ | @sec:modh-torsion |
| $M_{\mathrm{tors}}$ | môđun con xoắn của một môđun trên một miền nguyên | @sec:modh-torsion |
