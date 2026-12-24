---
title: "Tóm tắt"
source: content/G9-differential-topology/10-exotic-spheres/summary.md
source_hash: "97a04ae0"
translator: agent
reviewed_by: ""
---

- Một mặt cầu lạ là một đa tạp trơn đồng phôi và không vi phôi với $S^n$ (@def:exot-exotic-sphere). Không có mặt cầu lạ nào khi $n \leq 3$.
- Đa tạp $M_{h,j}$ là một phân thớ trên $S^4$ với thớ $S^3$. Hai nửa của nó được dán bằng $v \mapsto u^hvu^j$ với các quaternion (@def:exot-milnor-bundle). Nó là một mặt cầu đồng luân khi và chỉ khi $h + j = \pm 1$ (@prop:exot-homology-sphere), và $M_{1,0} \cong S^7$ (@ex:exot-hopf).
- Với $h + j = 1$, hàm $\operatorname{Re}(v)/\sqrt{1 + |u|^2}$ có hai điểm tới hạn, cả hai đều không suy biến. Vậy $M_{h,j}$ đồng phôi với $S^7$ (@thm:exot-topological-sphere).
- Từ bên ngoài, ta lấy các lớp Pontryagin và phương trình $45\sigma = 7p_2 - p_1^2$ cho các 8-đa tạp trơn đóng (@thm:exot-pontryagin-facts). Chúng cho $p_1(E_{h,j}) = 2(h - j)\iota$ (@prop:exot-p1-bundle).
- Nếu hai 8-đa tạp được dán dọc theo một mặt cầu đồng điều 7 chiều thì $\sigma$ và $p_1^2$ của kết quả là các hiệu (@lem:exot-signature-gluing). Vậy $\ell(M) = 2p_1^2[W] - \sigma(W)$ modulo $7$ chỉ phụ thuộc vào đa tạp có định hướng $M = \partial W$ (@thm:exot-milnor-invariant).
- Ta có $\ell(M_{h,j}) = k^2 - 1$ với $k = h - j$. Nếu số này khác $0$ thì $M_{h,j}$ là một mặt cầu lạ (@thm:exot-seven-spheres). Ví dụ đầu tiên là $M_{2,-1}$, ở đó $p_2$ sẽ phải là $81/7$ (@ex:exot-first-sphere).
- Phép dán ống dán hai phân thớ đĩa trên một hình vuông, với đáy và thớ đổi chỗ cho nhau (@def:exot-plumbing). Tám bản sao của phân thớ đĩa của $TS^4$ theo $E_8$ cho một đa tạp có $p_1 = 0$ và $\sigma = 8$, và biên của nó là một mặt cầu lạ (@prop:exot-e8-plumbing).
- Các mặt cầu đồng luân có định hướng có số chiều $n \geq 3$, sai khác một h-cobordism, tạo thành một nhóm giao hoán $\Theta_n$ với phép tổng liên thông. Với $n \geq 5$, các phần tử của nó là các lớp vi phôi (@def:exot-theta, @thm:exot-group).
- Với $n \geq 6$, mỗi mặt cầu đồng luân là một mặt cầu xoắn $\Sigma_\varphi$. Nó là mặt cầu chuẩn tắc khi và chỉ khi $\varphi$ mở rộng được thành một vi phôi của đĩa (@prop:exot-twisted). Vậy có những vi phôi của $S^6$ không mở rộng được lên $D^7$ (@cor:exot-diffeomorphism-s6).
- Nhóm $\Theta_n$ hữu hạn với $n \geq 4$. Các số Bernoulli cho cấp của nhóm con $bP_{4k}$ (@thm:exot-kervaire-milnor). Trong số chiều $7$, nhóm này là nhóm cyclic cấp $28$, và $\mu$ phân biệt các phần tử của nó (@thm:exot-eells-kuiper). Có $16$ trong $28$ lớp là các phân thớ $M_{h,1-h}$ (@ex:exot-sixteen).
- Trong các số chiều lẻ, chỉ $S^1$, $S^3$, $S^5$ và $S^{61}$ có một cấu trúc trơn duy nhất (@thm:exot-wang-xu). Với $S^4$, câu hỏi còn mở.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $E_{h,j}$ | phân thớ vectơ trên $S^4$ với ánh xạ dán $v \mapsto u^hvu^j$ | @sec:exot-bundles |
| $W_{h,j}$ | phân thớ đĩa của nó, một 8-đa tạp compact | @sec:exot-bundles |
| $M_{h,j}$ | biên của $W_{h,j}$, phân thớ mặt cầu của Milnor | @sec:exot-bundles |
| $k$ | số lẻ $h - j$ khi $h + j = 1$ | @sec:exot-bundles |
| $p_1$, $p_2$ | hai lớp Pontryagin đầu tiên của một phân thớ vectơ | @sec:exot-invariant |
| $J$ | đẳng cấu từ $H^4(W, \partial W)$ đến $H^4(W)$ | @sec:exot-invariant |
| $p_1^2[W]$ | bình phương của $p_1(TW)$, xem như một số nguyên | @sec:exot-invariant |
| $\ell(M)$ | bất biến Milnor modulo $7$ | @sec:exot-invariant |
| $\Sigma_E$ | biên của kết quả của phép dán ống $E_8$ | @sec:exot-plumbing |
| $\Theta_n$ | nhóm các mặt cầu đồng luân có số chiều $n$ | @sec:exot-group |
| $\Sigma_\varphi$ | hai đĩa được dán bằng vi phôi $\varphi$ | @sec:exot-group |
| $bP_{n+1}$ | các lớp trong $\Theta_n$ là biên của một đa tạp khả song | @sec:exot-table |
| $\mu(\Sigma)$ | số của Eells và Kuiper | @sec:exot-table |
