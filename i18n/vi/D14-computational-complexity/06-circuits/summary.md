---
title: "Tóm tắt"
source: content/D14-computational-complexity/06-circuits/summary.md
source_hash: "df974b01"
translator: agent
reviewed_by: ""
---

- Với một tập $A \subseteq \{0, 1\}^*$, hai điều sau tương đương: các mạch cỡ đa thức quyết định $A$; và một máy quyết định $A$ trong thời gian đa thức nhờ một lời khuyên chỉ phụ thuộc vào $|x|$ và có độ dài đa thức (@thm:ckts-advice). Lớp các tập này là $\mathrm{P/poly}$.
- Nếu $T(n) \geq n + 1$, thì mỗi tập trong $\mathrm{DTIME}(T)$ có các mạch với $O(T \log T)$ cổng (@thm:ckts-from-machines). Bài toán $\mathrm{CVP}$ là P-đầy đủ (@thm:ckts-cvp).
- Nếu $\mathrm{E}$ chứa một tập cần nhiều hơn $2^{\varepsilon n}$ cổng với một $\varepsilon > 0$ nào đó và mọi $n$ đủ lớn, thì $\mathrm{BPP} = \mathrm{P}$ (@thm:ckts-impagliazzo-wigderson, chỉ phát biểu).
- Với $n \geq 6$, hơn một nửa số hàm của $n$ biến cần nhiều hơn $2^n / (2n)$ cổng (@thm:ckts-shannon). Với $n \geq 1$, mỗi hàm có một mạch với không quá $13 \cdot 2^n / n$ cổng (@prop:ckts-upper).
- Ta có $\mathrm{BPP} \subseteq \mathrm{P/poly}$ (@thm:ckts-adleman). Nếu $\mathrm{NP} \subseteq \mathrm{P/poly}$, thì $\mathrm{PH} = \Sigma_2^p$ (@thm:ckts-karp-lipton). Nếu $\mathrm{EXP} \subseteq \mathrm{P/poly}$, thì $\mathrm{EXP} = \Sigma_2^p$ (@thm:ckts-meyer).
- Với mỗi $k \geq 1$ có một tập trong $\Sigma_2^p$ không được quyết định bởi bất kỳ họ mạch nào có không quá $c \, n^k + c$ cổng, dù $c$ là hằng số nào (@thm:ckts-kannan).
- Ta có $\mathrm{NC}^1 \subseteq \mathrm{L} \subseteq \mathrm{NL} \subseteq \mathrm{AC}^1 \subseteq \mathrm{NC}^2$ (@thm:ckts-nl-nc). Nếu có một tập P-đầy đủ thuộc $\mathrm{NC}$, thì $\mathrm{P} = \mathrm{NC}$ (@prop:ckts-p-complete).
- Nếu một mạch có độ sâu $D$ và không có cổng $\oplus$ hay $\leftrightarrow$, thì mạch đó có một chương trình rẽ nhánh với bề rộng $5$ và độ dài không vượt quá $4^D$ (@thm:ckts-barrington). Các hoán vị trong một nhóm giải được không cho một chứng minh như vậy (@prop:ckts-solvable).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $C(x)$ | giá trị của đầu ra của mạch $C$ với từ $x$ | @sec:ckts-classes |
| $u \oplus v$ | cổng cho $1$ nếu đúng một trong hai bit của nó là $1$ | @sec:ckts-opening |
| $u \leftrightarrow v$ | cổng cho $1$ nếu hai bit của nó bằng nhau | @sec:ckts-opening |
| $\mathrm{P/poly}$ | các tập được quyết định bởi các mạch cỡ đa thức | @sec:ckts-classes |
| $\mathrm{CVP}$ | các cặp gồm một mạch $C$ và một từ $x$ với $C(x) = 1$ | @sec:ckts-machines |
| $G_n$ | hàm của một bộ sinh, cho các từ có độ dài $n$ | @sec:ckts-machines |
| $N(n, S)$ | số danh sách gồm $S$ cổng với $n$ đầu vào | @sec:ckts-counting |
| $S_n$ | cỡ lớn nhất của một hàm của $n$ biến | @sec:ckts-counting |
| $L_k$ | tập của Kannan cho số mũ $k$ | @sec:ckts-kannan |
| $\mathrm{NC}^i$ | các tập có những mạch đều theo không gian lôgarit với độ sâu $O((\log n)^i)$ | @sec:ckts-depth |
| $\mathrm{NC}$ | hợp của các lớp $\mathrm{NC}^i$ với $i \geq 1$ | @sec:ckts-depth |
| $\mathrm{AC}^i$ | các tập có những mạch đều theo không gian lôgarit với độ sâu $O((\log n)^i)$, trong đó các cổng $\wedge$ và $\vee$ có số nút tùy ý | @sec:ckts-depth |
| $M_j$ | bảng của các cặp cấu hình có một đường đi gồm không quá $2^j$ bước | @sec:ckts-depth |
| $(v_t, g_t, h_t)$ | một lệnh của một chương trình rẽ nhánh: áp dụng $g_t$ nếu $v_t = 1$, và $h_t$ nếu $v_t = 0$ | @sec:ckts-barrington |
| $A_5$ | nhóm gồm $60$ hoán vị chẵn của năm điểm | @sec:ckts-barrington |
