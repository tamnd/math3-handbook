---
title: "Tóm tắt"
source: content/F14-monoidal-categories/12-deligne-theorem/summary.md
source_hash: "740a1b9a"
translator: agent
reviewed_by: ""
---

- Trong một phạm trù đóng compact, vết của một hoán vị $w$ của $X^{\otimes n}$ là $t^{\operatorname{cyc}(w)}$ với $t = \dim X$ (@prop:dlgn-cycles).
- Trong đặc số 0, các biểu diễn bất khả quy của $S_n$ cắt $X^{\otimes n}$ thành các hàm tử Schur (@thm:dlgn-schur-decomposition). Số chiều của $S_\lambda(X)$ là tích của các số $(t + c) / h$ trên các ô của $\lambda$ (@thm:dlgn-dimension).
- Mỗi vật có tăng trưởng vừa phải bị một hàm tử Schur nào đó triệt tiêu, và số chiều của nó là một số nguyên (@prop:dlgn-growth-schur, @cor:dlgn-integer).
- Trên một trường đóng đại số có đặc số 0, tăng trưởng vừa phải là điều kiện duy nhất để có một hàm tử đến các siêu không gian, và khi đó phạm trù thuộc về một siêu nhóm (@thm:dlgn-deligne, được phát biểu không kèm chứng minh).
- Phạm trù $\operatorname{Rep}(S_t)$ được dựng từ các biểu đồ phân hoạch. Với $t = n$, nó có một hàm tử đầy đủ đến $\operatorname{Rep}_K(S_n)$ (@cor:dlgn-interpolation). Với các $t$ khác, nó không có hàm tử nào đến các siêu không gian (@prop:dlgn-no-fibre).
- Các cấu xạ không đáng kể lập thành iđêan tensor thực sự lớn nhất (@thm:dlgn-negligible), và thương theo các cấu xạ ấy là nửa đơn nếu các tự đồng cấu lũy linh có vết 0 (@thm:dlgn-semisimplification).
- Trong đặc số $p$, điều này cho ta $\mathsf{Ver}_p$. Phạm trù $\mathsf{Ver}_5$ có tăng trưởng vừa phải và có một vật với $X \otimes X \cong I \oplus X$, nên nó không có hàm tử nào đến các siêu không gian (@prop:dlgn-verlinde-small).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $P_w$ | tác động của $w \in S_n$ lên $X^{\otimes n}$ | @sec:dlgn-permutations |
| $\operatorname{cyc}(w)$ | số các chu trình của $w$ | @sec:dlgn-permutations |
| $\operatorname{ptr}_X$ | vết riêng phần theo $X$ | @sec:dlgn-permutations |
| $J_i$ | phần tử Jucys-Murphy trong $K[S_n]$ | @sec:dlgn-permutations |
| $S_\lambda(X)$ | hàm tử Schur của $\lambda$ | @sec:dlgn-schur |
| $\operatorname{Rep}_K(G, \varepsilon)$ | các biểu diễn mà trên đó $\varepsilon$ là tính chẵn lẻ | @sec:dlgn-theorem |
| $\mathsf{Par}(t)$ | phạm trù phân hoạch | @sec:dlgn-partitions |
| $\operatorname{Rep}(S_t)$ | phạm trù Deligne | @sec:dlgn-partitions |
| $\mathcal{N}$ | iđêan của các cấu xạ không đáng kể | @sec:dlgn-negligible |
| $\mathsf{Ver}_p$ | phạm trù Verlinde | @sec:dlgn-negligible |
| $L_j$ | ảnh của khối Jordan $J_j$ trong $\mathsf{Ver}_p$ | @sec:dlgn-negligible |
