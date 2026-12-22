---
title: Tóm tắt
source: content/G5-algebraic-topology/05-cw-complexes-surfaces/summary.md
source_hash: "708ffb34"
translator: agent
reviewed_by: ""
---

- Dán một ô $n$ chiều là dán một đĩa $D^n$ vào một không gian dọc theo một ánh xạ từ mặt cầu biên của nó. Một mặt cầu là một điểm với một ô, hoặc hai ô ở mỗi số chiều (@lem:cw-attach, @lem:cw-recognize, @ex:cw-sphere-one-cell).
- Một phức CW được dựng từng khung một, với tôpô yếu. Mỗi ô có một ánh xạ đặc trưng và một ánh xạ dán, và một phức con là một hợp đóng của các ô (@def:cw-complex, @def:cw-characteristic-map, @def:cw-subcomplex, @lem:cw-topology).
- $\mathbb{R}P^n$ có một ô ở mỗi số chiều tới $n$, và $\mathbb{C}P^n$ có một ô ở mỗi số chiều chẵn tới $2n$. Một không gian thấu kính số chiều $2n - 1$ có một ô ở mỗi số chiều tới $2n - 1$. Các hợp cho ra $S^\infty$, $\mathbb{R}P^\infty$ và $\mathbb{C}P^\infty$ (@prop:cw-projective, @prop:cw-lens).
- Một tập con compact của một phức CW chỉ gặp hữu hạn ô, và một phức CW hữu hạn là compact và Hausdorff (@thm:cw-compact-finite, @prop:cw-finite-hausdorff).
- Một cặp CW có tính chất mở rộng đồng luân. Vì vậy việc co một phức con co rút được là một tương đương đồng luân, và $S^\infty$ co rút được (@thm:cw-hep, @prop:cw-quotient-contractible, @prop:cw-s-infinity).
- Nhóm cơ bản của một phức CW liên thông chỉ phụ thuộc vào khung $2$ chiều của nó. Nó có một phần tử sinh cho mỗi cạnh nằm ngoài một cây tối đại và một quan hệ cho mỗi ô $2$ chiều. Một đồ thị liên thông có kiểu đồng luân của một bó đường tròn (@thm:cw-two-skeleton, @prop:cw-presentation, @prop:cw-graph-bouquet).
- Một mặt đóng là một đa tạp $2$ chiều liên thông compact. Một từ của một đa giác cho một mặt đóng $X_w$ với đặc trưng Euler $\chi(w) = V - E + 1$ (@def:cw-polygon-word, @prop:cw-word-surface).
- Cắt và dán giữ nguyên mặt. Bước xoắn biến $x A x B$ thành $y y A B^{-1}$, và từ của một tổng liên thông nối hai từ lại với nhau (@lem:cw-cut-paste, @lem:cw-twisted, @prop:cw-sum-words).
- Chai Klein là $\mathbb{R}P^2 \# \mathbb{R}P^2$, và $T^2 \# \mathbb{R}P^2$ là $\mathbb{R}P^2 \# \mathbb{R}P^2 \# \mathbb{R}P^2$ (@prop:cw-klein-rp2, @prop:cw-three-crosscaps).
- Theo định lý Radó, mỗi mặt đóng có một phép tam giác phân, và phép dán cho ra một đa giác (@thm:cw-rado, @lem:cw-one-polygon).
- Phép triệt tiêu, bước quai, bước biến đổi đỉnh và bước xoắn rút gọn mỗi từ về $S^2$, $M_g$ hoặc $N_h$ (@lem:cw-moves, @thm:cw-classification, @alg:cw-word, @alg:cw-normal-form).
- Abel hóa của $\pi_1$ cho thấy kiểu và $\chi$. Vì vậy hai mặt đóng đồng phôi khi và chỉ khi chúng có cùng kiểu và cùng đặc trưng Euler (@prop:cw-surface-groups, @cor:cw-distinct-surfaces).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $X^n$ | khung $n$ chiều của một phức CW $X$ | @sec:cw-complexes |
| $e_\alpha$ | ô mở có chỉ số $\alpha$ | @sec:cw-complexes |
| $\Phi_\alpha$ | ánh xạ đặc trưng của ô $e_\alpha$ | @sec:cw-complexes |
| $\varphi_\alpha$ | ánh xạ dán của ô $e_\alpha$ | @sec:cw-complexes |
| $\mathbb{C}P^n$ | không gian xạ ảnh phức gồm các đường thẳng phức trong $\mathbb{C}^{n+1}$ | @sec:cw-complexes |
| $S^\infty$ | hợp của các mặt cầu $S^n$, với tôpô yếu | @sec:cw-complexes |
| $\mathbb{R}P^\infty$ | hợp của các không gian xạ ảnh thực $\mathbb{R}P^n$, với tôpô yếu | @sec:cw-complexes |
| $\mathbb{C}P^\infty$ | hợp của các không gian xạ ảnh phức $\mathbb{C}P^n$, với tôpô yếu | @sec:cw-complexes |
| $X_w$ | mặt của một từ $w$ của một đa giác | @sec:cw-surfaces |
| $X_W$ | mặt của một họ $W$ các từ | @sec:cw-surfaces |
| $\chi(w)$, $\chi(S)$ | đặc trưng Euler của một từ và của một mặt đóng | @sec:cw-surfaces |
| $S \# S'$ | tổng liên thông của hai mặt đóng | @sec:cw-surfaces |
