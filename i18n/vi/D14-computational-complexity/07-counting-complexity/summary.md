---
title: "Tóm tắt"
source: content/D14-computational-complexity/07-counting-complexity/summary.md
source_hash: "9ec17b6b"
translator: agent
reviewed_by: ""
---

- Vĩnh thức của một ma trận là tổng trọng số của các phủ chu trình của đồ thị ứng với ma trận đó (@prop:shrp-covers). Khi các phần tử là $0$ và $1$, vĩnh thức là số cặp ghép hoàn hảo của một đồ thị hai phía.
- Các hàm $\mathrm{\#3SAT}$ và $\mathrm{\#SAT}$ là #P-đầy đủ, với các phép quy dẫn bảo toàn số nghiệm về $\mathrm{\#3SAT}$ (@thm:shrp-sharp-sat).
- Với một 3-CNF $\varphi$ có $m \geq 1$ mệnh đề tuyển và $s$ phép gán thỏa mãn, ta tính được trong thời gian đa thức một ma trận $M_\varphi$ với $\operatorname{perm} M_\varphi = 4^{3m} s$ (@thm:shrp-valiant). Vĩnh thức của các ma trận có phần tử là $0$ và $1$ là #P-đầy đủ (@thm:shrp-zero-one).
- Cho $p > n + 1$ là một số nguyên tố, và cho $\beta$ bằng vĩnh thức trên tất cả các ma trận $n \times n$ trên $\mathbb{F}_p$, trừ một tỉ lệ $\delta$. Khi đó $n + 1$ giá trị của $\beta$ cho $\operatorname{perm} A$ với mỗi $A$, với xác suất ít nhất là $1 - (n + 1) \delta$ (@thm:shrp-lipton).
- Một máy xác suất biến mỗi 3-CNF thỏa được có $n$ biến thành một 3-CNF có đúng một phép gán thỏa mãn, với xác suất ít nhất là $\frac{1}{8n}$. Máy biến mỗi 3-CNF khác thành một 3-CNF không thỏa được (@thm:shrp-valiant-vazirani).
- Ta có $\mathrm{PH} \subseteq \mathrm{BPP}^{\mathrm{\oplus P}}$ (@thm:shrp-ph-parity) và $\mathrm{PH} \subseteq \mathrm{P}^{\mathrm{\#P}}$ với một câu hỏi (@thm:shrp-toda). Nếu $\mathrm{P}^{\mathrm{\#P}} \subseteq \mathrm{PH}$, thì $\mathrm{PH} = \Sigma_k^p$ với một $k$ nào đó (@cor:shrp-above).
- Với một lời sấm trong $\mathrm{NP}$, một máy xác suất tìm được mỗi $f \in \mathrm{\#P}$ sai khác không quá các thừa số $1 \pm \frac{1}{p(n)}$, với xác suất ít nhất là $1 - 2^{-n}$ (@thm:shrp-stockmeyer).
- Nếu $\mathrm{\#SAT}$ có một sơ đồ xấp xỉ ngẫu nhiên thời gian đa thức đầy đủ, thì $\mathrm{NP} = \mathrm{RP}$ (@prop:shrp-no-scheme). Số đếm cho một dạng chuẩn tuyển có một sơ đồ như vậy (@thm:shrp-karp-luby), và vĩnh thức của các ma trận có phần tử là $0$ và $1$ cũng vậy (@thm:shrp-permanent-scheme, chỉ phát biểu).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{perm} M$ | vĩnh thức của ma trận $M$ | @sec:shrp-opening |
| $\mathrm{\#P}$ | các hàm đếm các chứng chỉ có độ dài đa thức | @sec:shrp-class |
| $\mathrm{\#SAT}$, $\mathrm{\#3SAT}$ | số phép gán thỏa mãn của một CNF, của một 3-CNF | @sec:shrp-class |
| $\mathrm{P}^{\mathrm{\#P}}$ | các tập mà một máy quyết định được trong thời gian đa thức với một lời sấm cho một hàm trong $\mathrm{\#P}$ | @sec:shrp-class |
| $M_\varphi$ | ma trận Valiant của công thức $\varphi$ | @sec:shrp-valiant |
| $X(O; I)$ | ma trận $X$ bỏ đi các hàng thuộc $O$ và các cột thuộc $I$ | @sec:shrp-valiant |
| $\mathrm{\oplus P}$ | các tập có một hàm $f \in \mathrm{\#P}$ lấy giá trị lẻ đúng trên các từ của tập | @sec:shrp-parity |
| $\mathrm{BPP}^{\mathrm{\oplus P}}$ | các tập mà một máy có đồng xu quyết định được trong thời gian đa thức với một lời sấm trong $\mathrm{\oplus P}$ và xác suất sai không vượt quá $\frac13$ | @sec:shrp-parity |
| $g^{(i)}$ | đa thức $g(t) = 4t^3 + 3t^4$, áp dụng $i$ lần | @sec:shrp-toda |
