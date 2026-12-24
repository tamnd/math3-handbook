---
title: "Tóm tắt"
source: content/A8-representations-of-finite-groups/11-modular-representations/summary.md
source_hash: "566977a4"
translator: agent
reviewed_by: ""
---

- Trong đặc số $p$ chia hết $|G|$, $k[C_p] \cong k[x]/((x - 1)^p)$ có $p$ môđun không phân tích được $J_1, \dots, J_p$, và chỉ $J_1$ là đơn (@prop:modr-cyclic-p).
- Căn của $k[G]$ khác $0$. Với một $p$-nhóm, môđun tầm thường là môđun đơn duy nhất, và một $p$-nhóm con chuẩn tắc tác động như ánh xạ đồng nhất trên mỗi môđun đơn (@prop:modr-p-group).
- Trên một trường $k$ đóng đại số, số các $k[G]$-môđun đơn bằng số các lớp $p$-chính quy (@def:modr-p-regular, @thm:modr-number-simples).
- Đặc trưng Brauer của một môđun nâng các trị riêng của nó trên các phần tử $p$-chính quy lên $\mathbb{C}$. Một rút gọn modulo $p$ có đặc trưng Brauer là đặc trưng thường (@def:modr-brauer-character, @def:modr-reduction, @prop:modr-reduction-character).
- Các đặc trưng Brauer bất khả quy là một cơ sở của các hàm lớp trên các lớp $p$-chính quy. Ma trận phân tích $D$ viết mỗi $\chi$ theo cơ sở này, và nó là ma trận đơn vị khi $p \nmid |G|$ (@thm:modr-brauer-nesbitt, @thm:modr-brauer-basis, @def:modr-decomposition, @prop:modr-small, @cor:modr-coprime).
- Ma trận Cartan đếm các thương đơn của các môđun không phân tích được chính, và $C = D^{\mathsf T}D$ (@def:modr-cartan, @thm:modr-cdc).
- Các khối chia các môđun đơn và $\operatorname{Irr}(G)$. Một đặc trưng có bậc chứa trọn lũy thừa của $p$ là đặc trưng duy nhất trong khối của nó, và rút gọn của nó là đơn và xạ ảnh (@def:modr-block, @thm:modr-defect-zero).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $J_j$ | môđun $k[x]/((x - 1)^j)$ của $C_p$, một khối Jordan cỡ $j$ | @sec:modr-opening |
| $[A, A]$ | không gian sinh bởi các hoán tử $ab - ba$ trong một đại số $A$ | @sec:modr-count |
| $\varphi_V$ | đặc trưng Brauer của một $k[G]$-môđun $V$ | @sec:modr-brauer |
| $D$ | ma trận phân tích của $G$ tại $p$ | @sec:modr-decomposition |
| $C$ | ma trận Cartan của $k[G]$ | @sec:modr-cartan |
