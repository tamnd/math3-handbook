---
title: Tóm tắt
source: content/A6-modules/01-modules-over-rings/summary.md
source_hash: "a198e671"
translator: agent
reviewed_by: ""
---

- Một $\mathbb{Z}/n$-môđun là một nhóm abel bị $n$ triệt tiêu (@prop:lmod-zn-modules). Một $k[x]$-môđun là một không gian cùng với một ma trận, và một $k[x, y]$-môđun là một không gian cùng với hai ma trận giao hoán với nhau, sai khác một phép liên hợp đồng thời (@prop:lmod-commuting-pairs). Trên $\mathbb{F}_2^2$ có $88$ cặp giao hoán, chia thành $28$ lớp.
- Một môđun trái trên một vành bất kỳ thỏa $(rs)m = r(sm)$ (@def:lmod-left-module). Các ví dụ là môđun các cột trên $M_n(k)$, môđun này không có môđun con nào khác $0$ và $k^n$, và các môđun trên $k[G]$, chúng chính là các biểu diễn của $G$ (@prop:lmod-group-action). Các quaternion tạo thành một môđun, và $k[x]$ cũng là một môđun trên đại số Weyl, một đại số không có môđun khác không nào có số chiều hữu hạn khi đặc số bằng $0$ (@prop:lmod-weyl-no-finite).
- Một môđun phải thỏa $m(rs) = (mr)s$ và là một môđun trái trên vành đối $R^{\mathrm{op}}$ (@prop:lmod-right-is-left). Một song môđun mang một tác động trái và một tác động phải giao hoán với nhau (@def:lmod-bimodule).
- Môđun con, môđun thương, các định lý đẳng cấu và tổng trực tiếp vẫn dùng được trên một vành bất kỳ. Nhưng $\operatorname{Hom}_R(M, N)$ chỉ là một nhóm abel, và $m \mapsto rm$ chỉ là một đồng cấu khi $r$ nằm trong tâm.
- $\operatorname{End}_R(R) \cong R^{\mathrm{op}}$ (@thm:lmod-end-of-r) và $\operatorname{End}_R(R^n) \cong M_n(R^{\mathrm{op}})$ (@thm:lmod-end-free). Các phần tử lũy đẳng của $\operatorname{End}_R(M)$ tương ứng với các cách phân tích $M = N \oplus K$ (@thm:lmod-summands-idempotents). @alg:lmod-commutant tính tâm hóa tử của một danh sách ma trận, và @alg:lmod-submodules liệt kê các môđun con của một môđun hữu hạn.
- Một biểu diễn của quiver là một môđun trên đại số đường đi của quiver đó (@prop:lmod-quiver-modules). Các biểu diễn của một mũi tên là tổng của ba biểu diễn không phân tích được, với số lần xuất hiện được đếm bằng hạng (@prop:lmod-two-vertex).
- Một vành có một đồng cấu vào một vành chia thì có số cơ sở bất biến (@thm:lmod-ibn-division), và mọi vành giao hoán khác không cũng vậy. Vành các tự đồng cấu của một không gian có số chiều đếm được thỏa $R \cong R^2$ (@prop:lmod-no-ibn).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| ${}_RM$ | một $R$-môđun trái $M$ | @sec:lmod-left |
| $M_R$ | một $R$-môđun phải $M$ | @sec:lmod-right |
| ${}_RM_S$ | một $(R, S)$-song môđun $M$ | @sec:lmod-right |
| $V_A$ | $k[x]$-môđun của ma trận $A$ | @sec:lmod-concrete |
| $k[G]$ | đại số nhóm của một nhóm $G$ trên $k$ | @sec:lmod-left |
| $\mathbb{H}$ | các quaternion | @sec:lmod-left |
| $A_1(k)$ | đại số Weyl trên $k$ | @sec:lmod-left |
| $T_2(k)$ | các ma trận tam giác trên cấp 2 | @sec:lmod-left |
| $R^{\mathrm{op}}$ | vành đối của $R$, với phép nhân $r * s = sr$ | @sec:lmod-right |
| $\operatorname{End}_R(M)$ | vành tự đồng cấu của $M$ | @sec:lmod-endomorphisms |
| $\rho_a$ | phép nhân bên phải với $a$ | @sec:lmod-endomorphisms |
| $S'$, $S''$ | tâm hóa tử và tâm hóa tử kép của một tập ma trận | @sec:lmod-endomorphisms |
| $kQ$ | đại số đường đi của một quiver $Q$ trên $k$ | @sec:lmod-quivers |
