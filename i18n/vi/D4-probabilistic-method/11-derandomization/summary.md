---
title: "Tóm tắt"
source: content/D4-probabilistic-method/11-derandomization/summary.md
source_hash: "12a03018"
translator: agent
reviewed_by: ""
---

- Phương pháp kỳ vọng có điều kiện lần lượt cố định các lựa chọn ngẫu nhiên độc lập mà không làm giảm trung bình có điều kiện, và kết thúc tại một điểm với $X \ge \mathbb{E} X$.
- Nó tìm một lát cắt với ít nhất $m/2$ cạnh trong thời gian $O(n + m)$, và một phép gán thỏa ít nhất $(1 - 2^{-k}) m$ mệnh đề tuyển của một công thức $k$-SAT. Nó tìm một phép tô màu $K_n$ với nhiều nhất $\binom{n}{k} 2^{1 - \binom{k}{2}}$ bản sao $K_k$ đơn sắc.
- Nếu $\sum_A 2^{-\lvert A \rvert} < 1/2$, Breaker thắng trò chơi Maker-Breaker bằng cách chiếm một điểm có trọng số lớn nhất trong hàm thế $\Phi$.
- Một hàm ước lượng bi quan chặn xác suất có điều kiện của một biến cố xấu và không tăng với một lựa chọn nào đó. Cùng với các mômen mũ, nó cho một phép tô màu tất định $m$ tập trên $n$ điểm với mọi tổng nhỏ hơn $\sqrt{2 n \ln(2m)}$.
- Tính chẵn lẻ của $b$ bit cho $2^b - 1$ bit độc lập từng đôi trên $2^b$ điểm, và các đa thức bậc nhỏ hơn $k$ trên $\mathbb{F}_p$ cho $p$ biến độc lập $k$-bộ trên $p^k$ điểm.
- Một không gian độc lập $k$-bộ của $n$ biến không phải hằng có ít nhất $\sum_{i \le k/2} \binom{n}{i}$ điểm.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\Phi$ | hàm thế của một vị trí trong trò chơi Maker-Breaker, tổng của $2^{-f(A)}$ trên các tập thắng còn sống | @sec:drnd-games |
| $\mathbb{F}_p$ | trường các số nguyên theo môđun một số nguyên tố $p$ | @sec:drnd-kwise |
| $Y_S$ | tính chẵn lẻ $\sum_{i \in S} B_i \bmod 2$ của các bit trong $S$ | @sec:drnd-kwise |
