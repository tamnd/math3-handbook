---
title: Tóm tắt
source: content/A3-groups/01-symmetries/summary.md
source_hash: "336581fb"
translator: agent
reviewed_by: ""
---

- Một phép đối xứng của một hình là một ánh xạ của mặt phẳng giữ khoảng cách và gửi hình đó lên chính nó. Hình vuông có 8 phép đối xứng, tam giác đều có 6 và bông tuyết có 12. Hợp của hai phép đối xứng là một phép đối xứng, và bảng Cayley liệt kê mọi tích.
- Một nhóm là một tập với một phép toán có tính kết hợp, có phần tử đơn vị và có nghịch đảo (@def:grp-group). Phần tử đơn vị và nghịch đảo là duy nhất, luật giản ước đúng, $(ab)^{-1} = b^{-1}a^{-1}$, và tích của một số nhân tử bất kỳ không cần dấu ngoặc. Một nhóm là abel khi $ab = ba$ với mọi $a$ và $b$.
- Các ví dụ gồm các số nguyên với phép cộng, $\mathbb{Z}/n$ và nhóm các phần tử khả nghịch $U(n)$ có cấp $\varphi(n)$. Các ví dụ khác là $\mathrm{GL}_n(F)$ với $\mathrm{SL}_n$ và $\mathrm{O}(n)$ nằm bên trong, nhóm đường tròn, các căn của đơn vị và nhóm bốn Klein.
- Nhóm nhị diện $D_n$ có $2n$ phần tử $r^k$ và $r^k s$ (@thm:grp-dihedral-elements), với $r^n = s^2 = e$ và $srs = r^{-1}$. Các phần tử của nó là các ma trận trong $O(2)$.
- Nhóm đối xứng $S_n$ có $n!$ phần tử. Các hoán vị được hợp từ phải sang trái và được viết thành tích của các chu trình rời nhau. Các ma trận hoán vị tạo thành một bản sao của $S_n$ bên trong $\mathrm{GL}_n$. Một chương trình tìm mọi tích của một vài hoán vị bằng @alg:grp-closure.
- Cấp của $g$ là số $n \geq 1$ nhỏ nhất với $g^n = e$. Khi đó $g^k = e$ khi và chỉ khi $n \mid k$, cấp của $g^k$ là $n/\gcd(n, k)$, và cấp của một hoán vị là bội chung nhỏ nhất của các độ dài chu trình của nó (@alg:grp-order).
- Một đẳng cấu là một song ánh với $\varphi(ab) = \varphi(a)\varphi(b)$, một cách đặt lại tên cho bảng. Các nhóm đẳng cấu có cùng cấp, cùng abel hoặc cùng không abel, và có cùng số phần tử ở mỗi cấp. $D_3 \cong S_3$ và $U(5) \cong \mathbb{Z}/4$, nhưng $U(8) \not\cong \mathbb{Z}/4$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $e$ | phần tử đơn vị của một nhóm | @sec:grp-axioms |
| $\lvert G \rvert$ | cấp của một nhóm | @sec:grp-axioms |
| $\mathbb{Z}/n$ | các số nguyên modulo $n$ với phép cộng | @sec:grp-examples |
| $U(n)$ | các phần tử khả nghịch modulo $n$ với phép nhân, nhóm các phần tử khả nghịch | @sec:grp-examples |
| $\mathrm{GL}_n(F)$ | các ma trận khả nghịch cỡ $n$ nhân $n$ trên một trường $F$, nhóm tuyến tính tổng quát | @sec:grp-examples |
| $\mathrm{SL}_n(F)$ | các ma trận cỡ $n$ nhân $n$ có định thức 1 trên một trường $F$ | @sec:grp-examples |
| $\mathrm{O}(n)$ | các ma trận thực trực giao cỡ $n$ nhân $n$, nhóm trực giao | @sec:grp-examples |
| $\mathbb{T}$ | nhóm đường tròn gồm các số phức có môđun 1 | @sec:grp-examples |
| $V_4$ | nhóm bốn Klein | @sec:grp-examples |
| $D_n$ | nhóm nhị diện cấp $2n$, các phép đối xứng của một đa giác đều $n$ cạnh | @sec:grp-dihedral |
| $S_n$ | nhóm đối xứng trên $n$ điểm | @sec:grp-permutations |
| $(a_1\ a_2\ \dots\ a_k)$ | một chu trình | @sec:grp-permutations |
| $\operatorname{ord}(g)$ | cấp của một phần tử | @sec:grp-order |
| $G \cong H$ | $G$ và $H$ đẳng cấu với nhau | @sec:grp-isomorphic |
