---
title: "Tóm tắt"
source: content/D14-computational-complexity/09-barriers/summary.md
source_hash: "8fe1e933"
translator: agent
reviewed_by: ""
---

- Cả $\mathrm{P} = \mathrm{NP}$ lẫn $\mathrm{P} \neq \mathrm{NP}$ đều không đúng với mọi lời sấm. Vậy không có chứng minh tương đối hóa được nào quyết định được câu hỏi này (@prop:barr-relativization).
- Các định lý phân cấp thời gian, định lý Savitch và định lý Toda đúng với mọi lời sấm. Tính đầy đủ của $\mathrm{SAT}$ cho $\mathrm{NP}$ và của $\mathrm{TQBF}$ cho $\mathrm{PSPACE}$, và $\mathrm{DTIME}(T) \subseteq \mathrm{SPACE}(\sqrt{T \log T})$, thì không (@prop:barr-fails).
- Với một lời sấm ngẫu nhiên $A$, ta có $\mathrm{P}^A \neq \mathrm{NP}^A$ và $\mathrm{NP}^A \neq \mathrm{coNP}^A$, mỗi điều với xác suất $1$ (@thm:barr-random-oracle, @thm:barr-np-conp).
- Một tính chất tự nhiên quyết định được từ bảng chân trị trong thời gian $2^{O(n)}$, và với một hằng số $c$ nào đó và mọi $n$ đủ lớn, nó chứa ít nhất $2^{-cn} \cdot 2^{2^n}$ hàm của $n$ biến (@def:barr-natural).
- Nếu với một $\varepsilon > 0$ nào đó có một họ hàm trong $\mathrm{P/poly}$ là giả ngẫu nhiên đối với các mạch có cỡ $2^{k^\varepsilon}$, thì không có tính chất tự nhiên nào hữu ích đối với $\mathrm{P/poly}$ (@thm:barr-razborov-rudich).
- Nếu $\mathrm{MCSP} \in \mathrm{P}$, thì không có họ nào như vậy (@cor:barr-mcsp).
- Có $A$ và một mở rộng bậc thấp $\tilde A$ của $A$ với $\mathrm{NP}^A \not\subseteq \mathrm{P}^{\tilde A}$, và có những cặp khác với $\mathrm{NP}^{\tilde A} \subseteq \mathrm{P}^A$. Vậy cả $\mathrm{NP} \subseteq \mathrm{P}$ lẫn $\mathrm{NP} \not\subseteq \mathrm{P}$ đều không đại số hóa được (@thm:barr-algebrization).
- Trên $\mathbb{F}_p$ với một số nguyên tố lẻ $p$, một đa thức đa tuyến tính theo $n$ biến có giá trị tại điểm $(\frac12, \dots, \frac12)$ bằng $2^{-n}$ nhân với tổng các giá trị của nó tại các từ (@prop:barr-point).
- Phát biểu không chứng minh: bài toán kích thước mạch nhỏ nhất cho các hàm bộ phận là NP-khó đối với các phép quy dẫn ngẫu nhiên hóa (@thm:barr-hirahara), và $\mathrm{NEXP} \not\subseteq \mathrm{ACC}^0$ (@thm:barr-williams).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $S^A$ | phát biểu $S$ với lời sấm $A$ cho mọi máy và mọi mạch | @sec:barr-relativizing |
| $W_x$ | $n$ từ $x \, 1^j \, 0^{n-j}$ với $1 \leq j \leq n = \lvert x \rvert$ | @sec:barr-random-oracle |
| $Z_n$ | biến cố một lời sấm ngẫu nhiên không có chứng cứ nào có độ dài $n$ | @sec:barr-random-oracle |
| $\mathcal{P}_n$ | các hàm của $n$ biến có tính chất $\mathcal{P}$ | @sec:barr-natural |
| $\mathcal{H}_n$ | các hàm của $n$ biến có cỡ lớn hơn $2^n / (2n)$ | @sec:barr-natural |
| $f_y$ | hàm của họ có khóa $y$ | @sec:barr-razborov-rudich |
| $\mathrm{MCSP}$ | các cặp gồm một bảng chân trị và một cận $s$ cho cỡ | @sec:barr-mcsp |
| $\tilde A_{n, K}$ | đa thức theo $n$ biến trên $K$ mở rộng $A$ | @sec:barr-algebrization |
| $\delta_w$ | đa thức đa tuyến tính bằng $1$ tại $w$ và bằng $0$ tại các từ khác | @sec:barr-algebrization |
| $\mathrm{ACC}^0$ | các tập có mạch cỡ đa thức và độ sâu hằng số với các cổng $\mathrm{MOD}_m$ | @sec:barr-ways-around |
