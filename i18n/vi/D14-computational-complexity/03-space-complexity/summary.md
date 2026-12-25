---
title: "Tóm tắt"
source: content/D14-computational-complexity/03-space-complexity/summary.md
source_hash: "7419ea8f"
translator: agent
reviewed_by: ""
---

- Trên một đầu vào có độ dài $n$, một máy chỉ tới không quá $s$ ô làm việc, với $s \geq 1$, thì có không quá $(n + 2) \, 2^{cs}$ cấu hình (@lem:spcx-configurations).
- Cho $S$ là một hàm dựng được theo không gian. Nếu $S(n) \geq n + 1$ thì $\mathrm{NTIME}(S) \subseteq \mathrm{SPACE}(S)$. Nếu $S(n) \geq \log n$ thì $\mathrm{NSPACE}(S)$ nằm trong hợp của các lớp $\mathrm{DTIME}(2^{cS})$ (@thm:spcx-space-time).
- Nếu $g(n) \geq \log n$ là một hàm dựng được theo không gian và $1 \leq f(n) = o(g(n))$ thì $\mathrm{SPACE}(f) \subsetneq \mathrm{SPACE}(g)$ (@thm:spcx-hierarchy). Vậy $\mathrm{L} \subsetneq \mathrm{PSPACE}$ (@cor:spcx-l-pspace).
- Quan hệ $\le_{\ell}$ có tính bắc cầu (@prop:spcx-log-composition), và $\mathrm{PATH}$ là NL-đầy đủ (@thm:spcx-path-nl-complete).
- Nếu $S(n) \geq \log n$ là một hàm dựng được theo không gian thì $\mathrm{NSPACE}(S) \subseteq \mathrm{SPACE}(S^2)$ (@thm:spcx-savitch) và $\mathrm{NSPACE}(S) = \mathrm{coNSPACE}(S)$ (@thm:spcx-immerman-szelepcsenyi). Vậy $\mathrm{NPSPACE} = \mathrm{PSPACE}$ và $\mathrm{NL} = \mathrm{coNL}$.
- Tập $\mathrm{TQBF}$ và trò chơi địa danh tổng quát là PSPACE-đầy đủ theo $\le_p$ (@thm:spcx-tqbf, @thm:spcx-geography).
- Cho $p$ là một số nguyên tố và $P$ là một đa thức trên $\mathbb{F}_p$ với $\deg P < p - 1$. Khi đó tổng của $P(\lambda \tau + v)$ với $\lambda = 1, \dots, p - 1$ là $-P(v)$ (@lem:spcx-dirty-sum). Với $m \geq 1$, có ít nhất $m / \log(2m)$ số nguyên tố không vượt quá $2m$ (@lem:spcx-primes).
- Lấy một cây có chiều cao không vượt quá $h$, với không quá $d \geq 2$ con ở mỗi đỉnh và với các giá trị gồm $b$ bit. Nếu các dữ liệu của cây được tính trong không gian $\sigma$ thì giá trị của gốc được tính trong không gian $O(db + h \log(db) + \sigma)$ (@thm:spcx-cook-mertz).
- Nếu $T(n) \geq n$ và nếu $\operatorname{bin}(T(n))$ được tính trong không gian $O(\sqrt{T \log T})$ thì $\mathrm{DTIME}(T) \subseteq \mathrm{SPACE}(\sqrt{T \log T})$ (@thm:spcx-williams). Vậy có một tập thuộc $\mathrm{SPACE}(n)$ mà không thuộc $\mathrm{DTIME}(n^{2 - \varepsilon})$ với bất kỳ $\varepsilon > 0$ nào (@cor:spcx-williams-lower).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathrm{SPACE}(S)$, $\mathrm{NSPACE}(S)$ | các tập được quyết định trong không gian $O(S(n))$, không có và có phép đoán | @sec:spcx-classes |
| $\mathrm{L}$, $\mathrm{NL}$ | $\mathrm{SPACE}(\log n)$ và $\mathrm{NSPACE}(\log n)$ | @sec:spcx-classes |
| $\mathrm{PSPACE}$, $\mathrm{NPSPACE}$ | các tập được quyết định trong không gian đa thức, không có và có phép đoán | @sec:spcx-classes |
| $A \le_{\ell} B$ | $A$ quy dẫn được về $B$ trong không gian lôgarit | @sec:spcx-log-space |
| $\mathrm{PATH}$ | bài toán đường đi trong đồ thị có hướng | @sec:spcx-log-space |
| $\mathrm{coNSPACE}(S)$, $\mathrm{coNL}$ | các phần bù của các tập trong $\mathrm{NSPACE}(S)$ và trong $\mathrm{NL}$ | @sec:spcx-counting |
| $R_i$, $r_i$ | các đỉnh mà $s$ đi tới được với không quá $i$ cạnh, và số các đỉnh này | @sec:spcx-counting |
| $\mathrm{TQBF}$ | các công thức Boole có lượng từ mà có giá trị đúng | @sec:spcx-tqbf |
| $v_u$, $f_u$ | giá trị và hàm của một đỉnh $u$ của một cây | @sec:spcx-tree |
| $q_j(i)$, $g_j(i)$ | khối của đầu đọc $j$ lúc bắt đầu khoảng $i$, và độ dời của đầu đọc này trong khoảng đó | @sec:spcx-williams |
