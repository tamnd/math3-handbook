---
title: "Bài tập"
source: content/A15-finite-group-theory/02-p-groups/exercises.md
source_hash: "56eecd86"
translator: agent
reviewed_by: ""
---

::: exercise exr:pgrp-frattini-cyclic {level=1}
Tìm $\Phi(\mathbb{Z}/m)$ và cấp của nó với mỗi $m \ge 1$. Tính nó với $m = 72$. Với những $m$ nào thì nó tầm thường?
:::

::: exercise exr:pgrp-center-semidihedral {level=1}
Tìm các lớp liên hợp của $SD_{16}$ và từ đó đọc ra tâm.
:::

::: exercise exr:pgrp-quaternion-involutions {level=1}
Đếm các phần tử của mỗi cấp trong $Q_{16}$. Chứng minh rằng mọi nhóm con khác 1 của $Q_{16}$ đều chứa cùng một phần tử cấp 2.
:::

::: exercise exr:pgrp-sylow-hundred {level=1}
Tìm lũy thừa lớn nhất của 2 chia hết $100!$. Viết một 2-nhóm con Sylow của $S_{100}$ thành một tích của các tích vòng hoa lặp.
:::

::: exercise exr:pgrp-frattini-product {level=2}
Cho $N \trianglelefteq G$. Chứng minh rằng $\Phi(N) \le \Phi(G)$. Suy ra rằng $\Phi(G \times H) = \Phi(G) \times \Phi(H)$ với mọi nhóm hữu hạn $G$ và $H$.
:::

::: exercise exr:pgrp-frattini-derived {level=2}
Chứng minh rằng một nhóm hữu hạn $G$ là lũy linh khi và chỉ khi $G' \le \Phi(G)$.
:::

::: exercise exr:pgrp-automorphism-order {level=2}
Cho $|P| = p^n$ và $d = d(P)$. Chứng minh rằng $|\operatorname{Aut}(P)|$ là một ước của $p^{d(n-d)}\,|\mathrm{GL}_d(p)|$. So sánh hai số này cho $D_4$ và $Q_8$.
:::

::: exercise exr:pgrp-abelian-index-p {level=2}
Cho $P$ là một $p$-nhóm không abel có một nhóm con abel $A$ chỉ số $p$. Chứng minh rằng $|P| = p\,|P'|\,|Z(P)|$. Kiểm tra công thức này cho $M_{p^n}$ và cho $D_{2^{n-1}}$.
:::

::: exercise exr:pgrp-unitriangular {level=2}
Cho $U = U_n(\mathbb{F}_p)$ với $n \ge 2$. Với $k \ge 1$, cho $N_k$ là tập các ma trận $(a_{ij})$ trong $U$ có $a_{ij} = 0$ khi $0 < j - i < k$. Chứng minh rằng $\gamma_k(U) = N_k$. Suy ra rằng $U$ có lớp $n - 1$.
:::

::: exercise exr:pgrp-omega-class-two {level=2}
Cho $p$ lẻ, và cho $P$ là một $p$-nhóm với $P' \le Z(P)$. Chứng minh rằng các phần tử $x$ với $x^p = 1$ tạo thành một nhóm con. Tìm một phản ví dụ với $p = 2$.
:::

::: exercise exr:pgrp-order-p-cubed {level=2}
Chứng minh rằng mọi nhóm không abel cấp $p^3$ đều siêu đặc biệt. Với mỗi $p$ có bao nhiêu nhóm như thế? Nhóm nào trong các nhóm với $p = 2$ là $2_+^{1+2}$?
:::

::: exercise exr:pgrp-outer-quaternion {level=2}
Chứng minh rằng $\operatorname{Aut}(Q_8)$ có cấp 24, và rằng thương của nó theo các tự đẳng cấu trong đẳng cấu với $S_3$.
:::

::: exercise exr:pgrp-extraspecial-characters {level=3}
Cho $P$ là một nhóm siêu đặc biệt cấp $p^{1+2n}$. Chứng minh rằng mỗi đặc trưng phức bất khả quy của $P$ có bậc 1 hoặc $p^n$, và tìm số đặc trưng của mỗi bậc. Chứng minh rằng một đặc trưng bậc $p^n$ bằng 0 ở ngoài $Z(P)$.
:::

::: exercise exr:pgrp-abelian-maximal {level=3}
Cho $P$ là một $p$-nhóm không abel. Chứng minh rằng số nhóm con abel chỉ số $p$ là $0$, $1$ hoặc $p + 1$. Cho một ví dụ cho mỗi trường hợp.
:::

::: exercise exr:pgrp-baer {level=3 source=baer1938}
Cho $p$ lẻ. Một *cặp Baer* $(V, b)$ là một không gian vectơ hữu hạn $V$ trên $\mathbb{F}_p$ cùng với một ánh xạ song tuyến tính $b : V \times V \to V$ sao cho $b(v, v) = 0$ và $b(b(u, v), w) = 0$ với mọi $u, v, w$. Với một phần tử $c$ có cấp là ước của $p$, viết $c^{1/2} = c^{(p+1)/2}$, để $(c^{1/2})^2 = c$.

1. Cho $(V, b)$ là một cặp Baer. Chứng minh rằng $xy = x + y + \frac12 b(x, y)$ xác định một nhóm trên tập $V$ có lớp nhiều nhất là 2 và thỏa mãn $x^p = 1$ với mọi $x$. Chứng minh rằng hoán tử của nó là $[x, y] = b(x, y)$.
2. Cho $P$ là một nhóm hữu hạn có lớp nhiều nhất là 2 và thỏa mãn $x^p = 1$ với mọi $x$. Chứng minh rằng $x + y = xy\,([x, y]^{1/2})^{-1}$ và $b(x, y) = [x, y]$ xác định một cặp Baer trên tập $P$.
3. Chứng minh rằng hai cách dựng này là ngược của nhau.
:::

::: exercise exr:pgrp-sylow-p-squared {level=3}
Chứng minh rằng $p$-nhóm con Sylow $P = \mathbb{Z}/p \wr \mathbb{Z}/p$ của $S_{p^2}$ có lớp $p$. Suy ra rằng nó là một $p$-nhóm có lớp cực đại. Gợi ý: cho một phần tử sinh của $\mathbb{Z}/p$ ở trên tác động lên vành $\mathbb{F}_p[t]/(t^p - 1)$ bằng phép nhân với $t$.
:::

::: exercise exr:pgrp-higman-numbers {level=4 source=higman1960 compute=true}
Với $p = 2$, mỗi $n \le 12$ và mỗi $r \le n$, tính số $N$ các không gian con có đối chiều $s = n - r$ trong không gian $W$ của @lem:pgrp-free-frattini, và số nguyên $\lceil N/|\mathrm{GL}_r(2)| \rceil$. Cộng các số nguyên này với mọi $r$. So sánh tổng với số nhóm cấp $2^n$ trong @sec:pgrp-opening. Giá trị $r$ nào cho phần lớn nhất? Phương pháp này nói gì về cấp $2^{11}$?
:::

::: exercise exr:pgrp-lean-frattini {level=2 lean=true}
Cho $G$ là một nhóm hữu hạn và $H \ne G$ là một nhóm con. Chứng minh trong Lean rằng $H$ và nhóm con Frattini không sinh ra $G$. Không dùng bổ đề `frattini_nongenerating` của Mathlib. Hãy dùng việc mọi nhóm con khác $G$ đều nằm trong một nhóm con tối đại.
:::

## Cùng trao đổi

- *Dạy lại.* Vẽ bảy điểm và bảy đường thẳng của @fig:pgrp-basis cho $P = (\mathbb{Z}/2)^3$. Nhờ ai đó chọn ba điểm, và giải thích làm thế nào bạn thấy ngay ba điểm ấy có sinh ra nhóm hay không.
- Các nhóm cấp 1024 đã được đếm nhưng chưa được liệt kê. Biết có bao nhiêu đối tượng nghĩa là gì, nếu không ai viết ra được các đối tượng ấy? Bạn có gọi các nhóm này là đã được phân loại không?
- Với $p = 2$, dạng $q$ có nhiều thông tin hơn $\beta$. Nó thấy điều gì mà các hoán tử không thấy? Với $p$ lẻ, cái gì thay chỗ cho nó?
- Dự án: Viết một chương trình dựng $D_8$, $SD_{16}$ và $Q_{16}$ từ các quy tắc @eq:pgrp-rules. Chương trình phải quyết định nó đang có nhóm nào, khi chỉ được cho một hàm nhân hai phần tử bị giấu. Nó cần bao nhiêu phép nhân?
