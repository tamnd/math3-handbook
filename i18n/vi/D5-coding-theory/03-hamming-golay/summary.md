---
title: "Tóm tắt"
source: content/D5-coding-theory/03-hamming-golay/summary.md
source_hash: "259c5a7e"
translator: agent
reviewed_by: ""
---

- Một mã là hoàn hảo khi các quả cầu bán kính $t$ quanh các từ của nó lấp đầy không gian. Khi đó $M \, V_q(n, t) = q^n$ và $d = 2t + 1$.
- Mã $\operatorname{Ham}(r, q)$ có một cột cho mỗi lớp các vectơ tỉ lệ với nhau của $\mathbb{F}_q^r$. Nó hoàn hảo với $d = 3$, và hội chứng cho biết vị trí và độ lớn của lỗi.
- Phép mở rộng giữ $k$, và với một mã nhị phân có $d$ lẻ, nó cho $d + 1$. Phép đục lỗ với $d \ge 2$ giữ $k$ và giảm $d$ đi nhiều nhất 1. Phép rút ngắn giảm $k$ đi nhiều nhất 1, còn $d$ không đổi hoặc tăng lên.
- Mã đơn hình là mã đối ngẫu của mã Hamming. Mọi từ khác không của nó đều có trọng số $q^{r-1}$.
- Mã $\mathcal{G}_{24}$ là một mã $[24, 12, 8]$ tự đối ngẫu, và $\mathcal{G}_{12}$ là một mã $[12, 6, 6]_3$ tự đối ngẫu. Khi đục lỗ tại một vị trí, chúng cho các mã hoàn hảo $\mathcal{G}_{23}$ và $\mathcal{G}_{11}$.
- Trên các bảng chữ cái có kích thước là lũy thừa của số nguyên tố, mọi mã hoàn hảo hoặc là tầm thường, hoặc có các tham số của một mã Hamming hay một mã Golay.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{Ham}(r, q)$ | mã Hamming có độ dư $r$ trên $\mathbb{F}_q$ | @sec:hgol-hamming |
| $\widehat{C}$ | mã mở rộng của $C$ | @sec:hgol-modify |
| $\mathcal{G}_{24}$, $\mathcal{G}_{23}$ | mã Golay mở rộng và mã Golay nhị phân | @sec:hgol-golay |
| $B$ | ma trận tuần hoàn có viền của $\mathcal{G}_{24}$ | @sec:hgol-golay |
| $\mathcal{G}_{12}$, $\mathcal{G}_{11}$ | mã Golay tam phân mở rộng và mã Golay tam phân | @sec:hgol-ternary |
| $S$ | ma trận dấu của $\mathcal{G}_{12}$ | @sec:hgol-ternary |
