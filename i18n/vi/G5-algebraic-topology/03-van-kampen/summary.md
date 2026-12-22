---
title: "Tóm tắt"
source: content/G5-algebraic-topology/03-van-kampen/summary.md
source_hash: "74ea6c35"
translator: agent
reviewed_by: ""
---

- Một đồng cấu vào một nhóm abel không phân biệt được $a b$ với $b a$, nên nhóm của hình số tám cần một công cụ mới (@sec:svk-examples).
- Tích tự do của các nhóm là nhóm các từ rút gọn, và nó là đối tích của chúng (@prop:svk-reduced-words, @thm:svk-free-product-universal, @alg:svk-reduce). Tích hỗn hợp là thương của nó theo các quan hệ $i_1(h) = i_2(h)$, với một phép trình bày lấy từ phép trình bày của các thừa số (@prop:svk-amalgam-presentation).
- $\mathbb{Z}/2 \ast \mathbb{Z}/2$ là nhóm nhị diện vô hạn, và $\langle x, y \mid x^2 = y^3 \rangle$ có toàn cấu lên $\mathbb{Z}/2 \ast \mathbb{Z}/3$ và lên $S_3$ (@ex:svk-infinite-dihedral, @ex:svk-amalgam-23).
- Lấy một phép phủ bởi các tập mở liên thông đường có các giao đôi một liên thông đường. Nhóm của các mảnh sinh ra nhóm của hợp, và khi các giao bộ ba liên thông đường thì các quan hệ duy nhất đến từ các giao (@thm:svk-van-kampen).
- Nhóm của một tổng nêm là tích tự do của các nhóm, nên $\pi_1(S^1 \vee S^1) = F_2$ và $a b \neq b a$ (@prop:svk-wedge, @ex:svk-figure-eight).
- Nhóm của một đồ thị liên thông là tự do trên các cạnh nằm ngoài một cây tối đại, có hạng $E - V + 1$ với một đồ thị hữu hạn (@lem:svk-maximal-tree, @thm:svk-graph-free, @cor:svk-graph-rank).
- Gắn một đĩa dọc theo một vòng giết lớp của vòng ấy, các ô chiều $3$ trở lên không thay đổi gì, và mọi nhóm là nhóm của một không gian chiều $2$ (@thm:svk-attach-cell, @prop:svk-higher-cells, @thm:svk-every-group).
- Một đa giác có các đỉnh tạo thành một lớp có nhóm với các chữ cái là phần tử sinh và từ là quan hệ duy nhất (@lem:svk-polygon). Điều này cho nhóm của mặt xuyến, $\mathbb{R}P^2$, chai Klein và các mặt $M_g$ và $N_h$, và hình vuông $a b a b$ cần được xử lý cẩn thận (@prop:svk-surfaces).
- Abel hóa của một nhóm cho bởi phép trình bày đến từ dạng Smith của ma trận số mũ, và nó phân biệt được các mặt (@lem:svk-abelianize, @alg:svk-abelianize, @cor:svk-abelianization-distinguishes).
- Phần bù của một đường tròn phẳng có nhóm $\mathbb{Z}$, còn phần bù của nút ba lá có nhóm $\langle x, y \mid x^2 = y^3 \rangle$, không abel, nên nút ba lá thực sự bị thắt (@prop:svk-circle-complement, @prop:svk-trefoil).
- Định lý nói rằng $\pi_1$ biến các đối tích thớ này của không gian thành các đối tích thớ của nhóm; với grupoit, nó cũng bao quát các giao không liên thông, như mục cuối của chương chỉ ra.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $F(S)$, $F_n$ | nhóm tự do trên một tập $S$, và trên $n$ chữ cái | @sec:svk-examples |
| $G \ast H$ | tích tự do của hai nhóm | @sec:svk-free-product |
| $\iota_\alpha$ | phép bao hàm $G_\alpha$ vào tích tự do | @sec:svk-free-product |
| $D_\infty$ | nhóm nhị diện vô hạn | @sec:svk-free-product |
| $G_1 \ast_H G_2$ | tích tự do hỗn hợp của hai nhóm trên $H$ | @sec:svk-free-product |
| $\Phi$ | đồng cấu từ tích tự do của các $\pi_1(U_\alpha)$ vào $\pi_1(X)$ | @sec:svk-theorem |
| $\gamma_e$ | vòng của một đồ thị qua một cạnh $e$ nằm ngoài một cây tối đại | @sec:svk-graphs |
| $\varphi_w$ | vòng của một từ $w$ trong một bó đường tròn | @sec:svk-cells |
| $[a, b]$ | hoán tử $a b a^{-1} b^{-1}$ | @sec:svk-surfaces |
| $M_g$ | mặt đóng định hướng được giống $g$, ứng với từ $[a_1, b_1] \cdots [a_g, b_g]$ | @sec:svk-surfaces |
| $N_h$ | mặt đóng không định hướng được giống $h$, ứng với từ $a_1^2 \cdots a_h^2$ | @sec:svk-surfaces |
| $e_s(r)$ | tổng số mũ của chữ cái $s$ trong từ $r$ | @sec:svk-surfaces |
