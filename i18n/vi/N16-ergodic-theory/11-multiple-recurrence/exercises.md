---
title: "Bài tập"
source: content/N16-ergodic-theory/11-multiple-recurrence/exercises.md
source_hash: "e15e2527"
translator: agent
reviewed_by: ""
---

::: exercise exr:fmr-five {level=1}
Tìm một tập con của $\{1, \dots, 9\}$ có năm phần tử và không chứa cấp số cộng ba số hạng nào. Hãy kiểm tra nó qua các cặp phần tử có cùng tính chẵn lẻ.
:::

::: exercise exr:fmr-digits {level=1}
Tính mật độ trên của tập các bội của $3$, và của tập các số nguyên dương có số chữ số thập phân là số chẵn. Mật độ Banach trên của tập thứ hai là bao nhiêu?
:::

::: exercise exr:fmr-longer-blocks {level=1}
Cho $E$ là hợp của các khoảng $[m^3, m^3 + m^2]$ với $m \ge 1$. Tính cả hai mật độ, và so sánh chúng với @ex:fmr-blocks.
:::

::: exercise exr:fmr-density-zero {level=1}
Cho $E$ là tập các số $4^k + j \cdot 2^k$ với $k \ge 1$ và $0 \le j < k$. Chỉ ra rằng $E$ chứa các cấp số cộng với mọi độ dài, và $d^*(E) = 0$.
:::

::: exercise exr:fmr-base-three {level=2}
Chứng minh rằng tập $S$ của @ex:fmr-base-three không chứa cấp số cộng ba số hạng nào.
:::

::: exercise exr:fmr-finite-back {level=2}
Chứng minh @thm:fmr-szemeredi, kể cả khẳng định về tập mọi $a$, từ @cor:fmr-finite.
:::

::: exercise exr:fmr-van-der-waerden {level=2}
Suy ra định lý van der Waerden (@thm:prc-vdw) từ @thm:fmr-szemeredi. Bạn được thêm điều gì? Đây có phải là một chứng minh mới của định lý van der Waerden không?
:::

::: exercise exr:fmr-rotation {level=2}
Cho $T$ là phép quay theo một số vô tỉ $\alpha$ và $A = [0, \delta)$ với $0 < \delta \le \frac12$. Không dùng @thm:fmr-compact, hãy tính giới hạn của các trung bình trong @eq:fmr-positive với mỗi $k \ge 2$. So sánh nó với giới hạn của một ánh xạ trộn yếu.
:::

::: exercise exr:fmr-more-than-half {level=2}
Cho $d^*(E) > \frac12$. Chứng minh rằng $E \cap (E - n) \ne \emptyset$ với mỗi số nguyên $n$. Chỉ ra rằng không thể thay $\frac12$ bằng một số nhỏ hơn.
:::

::: exercise exr:fmr-one-is-enough {level=2}
Cho $\delta > 0$, và giả sử $r_3(N) < \delta N$ với một $N$. Chứng minh rằng $r_3(M) < \delta M$ với mọi $M$ lớn. Dùng $r_3(27) = 11$ để tìm một $M_0$ sao cho $r_3(M) < 0.41 \, M$ với mọi $M \ge M_0$.
:::

::: exercise exr:fmr-squares {level=3}
Cho $(X, \mathcal{B}, \mu, T)$ là một hệ và $\mu(A) > 0$. Chứng minh rằng có một $n \ge 1$ với $\mu(A \cap T^{-n^2}A) > 0$. Hãy dùng độ đo của @thm:kpm-herglotz cho hàm $1_A$ và định lý Weyl về các đa thức (@thm:uqe-weyl-polynomial). Điều gì suy ra cho một tập $E$ các số nguyên với $d^*(E) > 0$?
:::

::: exercise exr:fmr-syndetic {level=3}
Cho $T$ ergodic và $\mu(A) > 0$. Chứng minh rằng tập các $n \ge 1$ với $\mu(A \cap T^{-n}A \cap T^{-2n}A) > 0$ là syndetic. (Gợi ý: xét các trung bình của @thm:fmr-roth trên các khoảng $[M, M + N)$.)
:::

::: exercise exr:fmr-skew {level=3}
Chứng minh rằng tích lệch $F(x, y) = (x + \alpha, y + x)$ là một mở rộng compact của σ-đại số của tọa độ thứ nhất. Chứng minh rằng $F$ không có phổ rời rạc, bằng cách xét một quỹ đạo trong $L^2$.
:::

::: exercise exr:fmr-product {level=3}
Cho $T$ là một ánh xạ ergodic và $S$ là một ánh xạ trộn yếu, cả hai khả nghịch trên các không gian chuẩn. Chứng minh rằng $T \times S$ ergodic, và nó là một mở rộng trộn yếu của σ-đại số $\mathcal{Y}$ của tọa độ thứ nhất.
:::

::: exercise exr:fmr-many {level=4 source=varnavides1959}
Cho $\delta > 0$. Chứng minh rằng có $c > 0$ và $N_0$ sao cho với $N \ge N_0$, mỗi tập con của $\{1, \dots, N\}$ có ít nhất $\delta N$ phần tử đều chứa ít nhất $c N^2$ cấp số cộng ba số hạng. (Gợi ý: đếm các cấp số cộng $m$ số hạng gặp $A$ tại nhiều điểm, với một $m$ cố định.)
:::

::: exercise exr:fmr-commuting {level=4 source=furstenbergkatznelson1978}
Dùng định lý sau của Furstenberg và Katznelson. Tập này không chứng minh định lý đó. *Nếu $T_1, \dots, T_k$ là các ánh xạ khả nghịch giao hoán với nhau và bảo toàn độ đo xác suất $\mu$, và $\mu(A) > 0$, thì $\liminf_{N} \frac1N \sum_{n=1}^{N} \mu(T_1^{-n}A \cap \dots \cap T_k^{-n}A) > 0$.*

1. Suy ra @thm:fmr-multiple-recurrence cho các ánh xạ khả nghịch.
2. Với $E \subseteq \mathbb{Z}^d$, gọi $d^*(E)$ là giới hạn trên, khi $N \to \infty$, của tỉ lệ lớn nhất của $E$ trong một khối lập phương $M + [0, N)^d$ với $M \in \mathbb{Z}^d$. Cho $d^*(E) > 0$, và cho $V \subseteq \mathbb{Z}^d$ là một tập hữu hạn. Chứng minh rằng có $a \in \mathbb{Z}^d$ và $n \ge 1$ sao cho $a + nv \in E$ với mọi $v \in V$.
3. Vậy một tập $E \subseteq \mathbb{Z}^2$ với $d^*(E) > 0$ chứa một góc $(a, b), (a + n, b), (a, b + n)$ với $n \ge 1$. Suy ra định lý Roth từ điều này. (Gợi ý: $a + 2b$.)
:::

::: exercise exr:fmr-compute {level=2 compute=true}
Tính $r_3(N)$ với $N \le 40$, cùng một tập lớn nhất cho mỗi giá trị. Với những $N$ nào thì $r_3(N) > r_3(N-1)$? Tập lớn nhất với $N = 40$ có liên hệ gì với @ex:fmr-base-three?
:::

::: exercise exr:fmr-lean {level=2 lean=true}
Chứng minh bằng Lean với Mathlib rằng $r_3(9) = 5$. Trong Mathlib, kích thước lớn nhất của một tập con của $\{0, \dots, n - 1\}$ không chứa cấp số cộng ba số hạng nào có tên là `rothNumberNat n`.
:::

## Cùng trao đổi

Một người bạn nói: “Có vô hạn số nguyên tố. Vậy định lý Szemerédi cho thấy chúng chứa các cấp số cộng với mọi độ dài.” Sai ở đâu? Lập luận này dùng được cho những tập số nguyên tố nào, và vì sao không có tập nào như vậy?
