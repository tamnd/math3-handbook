---
title: "Tóm tắt"
source: content/D14-computational-complexity/01-time-hierarchy/summary.md
source_hash: "849589c8"
translator: agent
reviewed_by: ""
---

- Lớp $\mathrm{DTIME}(T)$ chứa các tập mà một máy có băng đầu vào chỉ đọc và một số băng làm việc tùy ý quyết định trong thời gian $O(T(n))$. Với $T(n) \geq n + 1$, ta có $\mathrm{TIME}(T) \subseteq \mathrm{DTIME}(T) \subseteq \mathrm{TIME}(T^2)$ (@prop:tihi-one-tape).
- Cho $T(n) \geq n + 1$ và $\varepsilon > 0$. Một máy chạy trong thời gian $T$ có thể thay bằng một máy mất không quá $(1 + \varepsilon) n + \varepsilon \, T(n) + c$ bước (@thm:tihi-speedup).
- Một cận dựng được theo thời gian có thể dùng làm đồng hồ (@lem:tihi-clock). Lớp $\mathrm{P}$ có một danh sách các máy có đồng hồ (@prop:tihi-clocked-list).
- Nếu $T$ dựng được theo thời gian, thì với mỗi tập của $\mathrm{DTIME}(T)$ có một máy lãng quên với hai băng làm việc quyết định tập đó trong thời gian $O(T \log T)$ (@thm:tihi-hennie-stearns). Một máy phổ dụng cần $c \, |\alpha| + c_u (1 + t \log t)$ bước cho $t$ bước của $M_\alpha$ (@cor:tihi-universal).
- Nếu $f(n) \geq n + 1$, nếu $g$ dựng được theo thời gian và nếu $f(n) \log f(n) = o(g(n))$, thì $\mathrm{DTIME}(f) \subsetneq \mathrm{DTIME}(g)$ (@thm:tihi-time-hierarchy). Vậy $\mathrm{P} \subsetneq \mathrm{EXP}$ (@cor:tihi-p-exp).
- Tập $K_{\mathrm{EXP}}$ là EXP-đầy đủ và không thuộc $\mathrm{P}$ (@prop:tihi-exp-complete).
- Nếu $f$ và $g$ dựng được theo thời gian, nếu $f$ không giảm và nếu $f(n + 1) = o(g(n))$, thì $\mathrm{NTIME}(f) \subsetneq \mathrm{NTIME}(g)$ (@thm:tihi-ntime-hierarchy). Vậy $\mathrm{NP} \subsetneq \mathrm{NEXP}$ (@cor:tihi-np-nexp).
- Với mỗi hàm tính được $r$ sao cho $r(m) \geq m$ có một hàm tính được $t$ với $t(n) \geq n + 1$ và với một khoảng trống đứng sau (@thm:tihi-gap). Với mỗi máy và mọi $x$ trừ một số hữu hạn, một lần chạy trên $x$ dừng trong vòng $r(t(|x|))$ bước thì dừng trong vòng $t(|x|)$ bước. Vậy định lý phân cấp thời gian sai nếu bỏ điều kiện $g$ dựng được theo thời gian.
- Nếu $\mathrm{P} = \mathrm{NP}$, thì $\mathrm{EXP} = \mathrm{NEXP}$. Nếu $\mathrm{DTIME}(n^2) = \mathrm{NTIME}(n^2)$, thì $\mathrm{DTIME}(T) = \mathrm{NTIME}(T)$ với mỗi $T$ dựng được theo thời gian sao cho $T(n) \geq n^2$ (@prop:tihi-padding).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathrm{DTIME}(T)$ | các tập mà một máy nhiều băng quyết định trong thời gian $O(T(n))$ | @sec:tihi-machines |
| $M_\alpha$, $M_i$ | máy có mã $\alpha$, và máy có mã là từ thứ $i$ | @sec:tihi-machines |
| $\langle x, y \rangle$ | cặp của hai từ, viết thành một từ | @sec:tihi-machines |
| $\operatorname{bin}(m)$, $\ell(m)$ | cách viết nhị phân của $m$, và số chữ số của cách viết đó | @sec:tihi-clocks |
| $P_j$, $p_j$ | máy có đồng hồ thứ $j$ trong danh sách cho $\mathrm{P}$, và cận thời gian của máy đó | @sec:tihi-clocks |
| $\nu(t)$ | số $\nu$ lớn nhất sao cho $2^\nu$ chia hết $t$ | @sec:tihi-universal |
| $e_i$ | độ dư của vùng $i$ | @sec:tihi-universal |
| $\mathrm{E}$, $\mathrm{EXP}$ | các tập quyết định được trong thời gian $2^{O(n)}$, và trong thời gian $2^{p(n)}$ với một đa thức $p$ | @sec:tihi-hierarchy |
| $K_{\mathrm{EXP}}$ | bài toán dừng bị chặn với thời gian ở dạng nhị phân | @sec:tihi-hierarchy |
| $\mathrm{NTIME}(T)$ | các tập mà một máy không tất định quyết định trong thời gian $O(T(n))$ | @sec:tihi-ntime |
| $\mathrm{NE}$, $\mathrm{NEXP}$ | các tập mà một máy không tất định quyết định trong thời gian $2^{O(n)}$, và trong thời gian $2^{p(n)}$ với một đa thức $p$ | @sec:tihi-ntime |
