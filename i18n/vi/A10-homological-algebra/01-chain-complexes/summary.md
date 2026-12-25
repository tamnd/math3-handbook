---
title: "Tóm tắt"
source: content/A10-homological-algebra/01-chain-complexes/summary.md
source_hash: "131ffeef"
translator: agent
reviewed_by: ""
---

- Một phức có $d^2 = 0$, và vi phân của nó tăng bậc. Một phức xích được đọc theo $C^i = C_{-i}$. Đối đồng điều là $H^i = Z^i/B^i$ (@def:chcx-cohomology), và hạt nhân cùng tính khớp của các phức được lấy ở từng bậc (@prop:chcx-abelian).
- Trong một phạm trù abel bất kỳ, một cấu xạ là toàn cấu đúng khi mọi cấu xạ đến đích của nó nâng được sau một phủ (@prop:chcx-covers). Với quy tắc này, một phép săn với các phần tử chứng minh bổ đề năm, bổ đề con rắn và bổ đề ba nhân ba (@thm:chcx-five, @thm:chcx-snake, @lem:chcx-three-by-three).
- Một đồng luân là một họ $s$ với $f - g = ds + sd$ (@def:chcx-homotopy). Các cấu xạ đồng luân với nhau thì bằng nhau trên đối đồng điều, và mọi hàm tử cộng tính giữ các đồng luân (@prop:chcx-additive-homotopy).
- Một tựa đẳng cấu là một đẳng cấu trên đối đồng điều. Các hàm tử khớp giữ nó. Phức $\mathbb{Z}/4$ với mọi ánh xạ là $2$ là acyclic và không co rút được (@prop:chcx-not-contractible).
- Phép dịch chuyển có $C[1]^i = C^{i+1}$ và $d_{C[1]} = -d_C$. Các phép cắt cụt $\tau^{\le n}$ và $\tau^{\ge n}$ giữ đối đồng điều ở một phía của $n$ (@prop:chcx-truncation).
- Đối đồng điều của phức Hom là nhóm các lớp đồng luân $A \to B[n]$ (@thm:chcx-hom-cohomology). Tích tensor và phức Hom liên hợp với nhau, và dạng của A6 có một dấu (@thm:chcx-adjunction).
- Một phức kép bằng $0$ ở bên trái một cột và ở bên dưới một hàng, với các hàng khớp, có phức toàn phần acyclic (@thm:chcx-acyclic-rows). Vậy một cấu xạ là tựa đẳng cấu trên các hàng thì cũng là tựa đẳng cấu trên các phức toàn phần (@cor:chcx-rows-qis).
- Bảng trong @sec:chcx-signs có các dấu của cuốn sách.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathsf{Ch}(\mathcal{A})$ | phạm trù các phức trong một phạm trù abel | @sec:chcx-complexes |
| $\mathsf{K}(\mathcal{A})$ | phạm trù đồng luân các phức trong một phạm trù abel | @sec:chcx-homotopy |
| $Z^i(C)$, $B^i(C)$, $H^i(C)$ | đối chu trình, đối bờ, đối đồng điều | @sec:chcx-complexes |
| $C[n]$ | phép dịch chuyển $n$ bước | @sec:chcx-shift |
| $\tau^{\le n}C$, $\tau^{\ge n}C$ | các phép cắt cụt tại $n$ | @sec:chcx-shift |
| $\sigma^{\le n}C$, $\sigma^{\ge n}C$ | các phép cắt cụt thô | @sec:chcx-shift |
| $\operatorname{Hom}^\bullet(A, B)$ | phức Hom | @sec:chcx-hom-tensor |
| $\operatorname{Tot}(C)$, $\operatorname{Tot}^{\oplus}(C)$, $\operatorname{Tot}^{\Pi}(C)$ | phức toàn phần, với các tổng và với các tích | @sec:chcx-double |
