---
title: "Tóm tắt"
source: content/G16-symplectic-geometry/02-darboux-moser/summary.md
source_hash: "063298cf"
translator: agent
reviewed_by: ""
---

- Một dạng diện tích không có hình dạng địa phương (@ex:darb-cylinder), còn một mêtric thì có. Một dạng symplectic phải đóng thì mới có các tọa độ với hệ số hằng (@ex:darb-not-closed).
- Một vi phôi symplectic là một vi phôi giữ nguyên các dạng (@def:darb-symplectomorphism). Các ví dụ về đa tạp symplectic là $\mathbb{R}^{2n}$, các mặt với dạng diện tích, các phân thớ đối tiếp xúc, các tích và các đa tạp con symplectic (@def:darb-symplectic-submanifold).
- $\mathbb{C}P^n$ có dạng $\omega_{\mathrm{FS}}$ với $\pi^*\omega_{\mathrm{FS}} = \iota^*\omega_0$ trên $S^{2n+1}$. Một đường thẳng phức có diện tích $\pi$ (@prop:darb-fubini-study). Hình cầu đơn vị mở là $\mathbb{C}P^n$ bỏ đi một siêu phẳng (@prop:darb-ball-in-cpn).
- Trên một đa tạp symplectic đóng, $[\omega]^k \ne 0$ với $0 \le k \le n$ (@thm:darb-cohomology). Vậy $S^{2n}$ với $n \ge 2$ và $S^1 \times S^3$ không có dạng symplectic nào (@cor:darb-no-sphere).
- $M_{\mathrm{KT}} = \mathbb{R}^4/\Gamma$ là một đa tạp symplectic đóng với $b_1 = 3$ (@prop:darb-kodaira-thurston).
- Phương pháp Moser: nếu $\omega_t' = d\sigma_t$ và $i_{X_t}\omega_t = -\sigma_t$, thì dòng của $X_t$ thỏa mãn $\varphi_t^*\omega_t = \omega_0$ (@lem:darb-time-derivative, @lem:darb-moser-equation).
- Trên một đa tạp đóng, một đường các dạng symplectic có lớp không đổi là một đường của cùng một dạng, sai khác các vi phôi (@thm:darb-moser-stability). Khi không có tính compact, điều này sai (@exr:darb-infinite-area).
- Một dạng đóng bằng $0$ trên $Q$ có một nguyên hàm ở gần $Q$ bằng không tại các điểm của $Q$ (@lem:darb-relative-poincare). Với $Q$ là một điểm, điều này cho định lý Darboux: ở gần mỗi điểm $\omega = \sum_i dq_i \wedge dp_i$ (@thm:darb-darboux).
- Hai dạng thể tích dương trên một đa tạp đóng liên thông được định hướng có cùng tích phân thì liên hệ với nhau bởi một phép đẳng luân (@thm:darb-moser-volume). Vậy giống và diện tích mô tả một mặt đóng liên thông với một dạng diện tích (@cor:darb-surfaces).
- Ánh xạ mũ của một mêtric cho một lân cận ống của một đa tạp con compact (@thm:darb-tubular). Hai dạng symplectic trùng nhau trên $T_xM$ với mọi $x \in Q$ thì liên hệ với nhau ở gần $Q$ (@thm:darb-neighborhood), và có thể tôn trọng một nhóm compact (@cor:darb-equivariant).
- Một lân cận của một đa tạp con symplectic compact được xác định bởi dạng của đa tạp con đó và bởi $N^\omega Q$ (@thm:darb-symplectic-neighborhood).
- Các tích của những dòng Hamilton có giá compact dời $k$ điểm bất kỳ của một đa tạp symplectic liên thông tới $k$ điểm bất kỳ khác (@thm:darb-transitive).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
|---|---|---|
| $\operatorname{Symp}(M, \omega)$ | nhóm các vi phôi symplectic của $(M, \omega)$ | @sec:darb-examples |
| $\omega \oplus \omega'$ | dạng $\pi_1^*\omega + \pi_2^*\omega'$ trên tích $M \times M'$ | @sec:darb-examples |
| $\omega_{\mathrm{FS}}$ | dạng Fubini-Study của $\mathbb{C}P^n$, mà đối với nó một đường thẳng phức có diện tích $\pi$ | @sec:darb-examples |
| $M_{\mathrm{KT}}$ | đa tạp Kodaira-Thurston, thương của $\mathbb{R}^4$ theo nhóm $\Gamma$ | @sec:darb-topology |
| $\varphi_H^t$ | dòng của trường Hamilton $X_H$ tại thời điểm $t$ | @sec:darb-tubular |
| $N^\omega Q$ | phân thớ pháp symplectic của một đa tạp con symplectic $Q$ | @sec:darb-tubular |
| $\mathcal{G}(M)$ | nhóm các tích hữu hạn của các ánh xạ tại thời điểm một của những dòng Hamilton có giá compact | @sec:darb-transitive |
