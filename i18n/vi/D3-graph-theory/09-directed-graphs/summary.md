---
title: "Tóm tắt"
source: content/D3-graph-theory/09-directed-graphs/summary.md
source_hash: "dd4857c6"
translator: agent
reviewed_by: ""
---

- Một đồ thị có hướng không có chu trình có hướng là không chu trình, khi và chỉ khi nó có một thứ tự tô pô. Thuật toán Kahn bỏ từng nguồn một.
- Các thành phần liên thông mạnh chia tập đỉnh, và đồ thị co là không chu trình. Thuật toán Tarjan tìm các thành phần bằng một lần tìm kiếm theo chiều sâu.
- Robbins: một đồ thị có ít nhất hai đỉnh có một định hướng mạnh khi và chỉ khi nó 2-liên thông cạnh.
- Một giải đấu là một định hướng của $K_n$. Nó bắc cầu khi và chỉ khi nó không chu trình, khi và chỉ khi các điểm của nó là $0, 1, \dots, n - 1$.
- Rédei: mọi giải đấu có một đường đi Hamilton, và phép chèn nhị phân tìm ra một đường như vậy với khoảng $n \log_2 n$ trận đấu. Camion: một giải đấu có ít nhất ba đỉnh có một chu trình Hamilton khi và chỉ khi nó mạnh. Moon: trong một giải đấu mạnh, mỗi đỉnh nằm trên các chu trình với mọi độ dài từ 3 tới $n$.
- Landau: một đỉnh có điểm lớn nhất là một vua. Các số nguyên $s_1 \le \dots \le s_n$ là một dãy điểm khi và chỉ khi $s_1 + \dots + s_k \ge \binom{k}{2}$ với mọi $k$, với dấu bằng khi $k = n$.
- Gallai-Roy: mọi định hướng $D$ của $G$ có $\ell(D) \ge \chi(G) - 1$, và có một định hướng đạt dấu bằng. Hệ thức truy hồi $a(G) = a(G - e) + a(G / e)$ cho các định hướng không chu trình chứng minh định lý Stanley.
- Một đồ thị có hướng với đồ thị nền liên thông có một chu trình Euler khi và chỉ khi $\deg^{+}(v) = \deg^{-}(v)$ tại mọi đỉnh. Một chu trình Euler của $B(k, n)$ cho một dãy de Bruijn.
- Một đồ thị có hướng không chu trình có đúng một nhân, và Richardson mở rộng sự tồn tại cho các đồ thị không có chu trình có hướng lẻ. Chvátal-Lovász: mọi đồ thị có hướng có một nửa nhân.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\deg^{+}(v)$ | bậc ra của $v$ | @sec:dig-basics |
| $\deg^{-}(v)$ | bậc vào của $v$ | @sec:dig-basics |
| $s(v)$ | điểm của $v$ trong một giải đấu | @sec:dig-tournaments |
| $\ell(D)$ | độ dài lớn nhất của một đường đi có hướng của $D$, tính theo cung | @sec:dig-gallai-roy |
| $B(k, n)$ | đồ thị de Bruijn | @sec:dig-de-bruijn |
