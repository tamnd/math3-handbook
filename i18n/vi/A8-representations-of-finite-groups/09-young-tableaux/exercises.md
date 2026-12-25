---
title: "Bài tập"
source: content/A8-representations-of-finite-groups/09-young-tableaux/exercises.md
source_hash: "39383806"
translator: agent
reviewed_by: ""
---

::: exercise exr:ytab-small-shapes {level=1}
Hãy liệt kê các bảng chuẩn có hình dạng $(2, 2)$ và $(3, 1, 1)$. Hãy so sánh số lượng của chúng với @thm:ytab-hook-length.
:::

::: exercise exr:ytab-hook-lengths {level=1}
Hãy tìm các độ dài móc của $(3, 3)$ và của $(4, 2, 1)$, rồi tính $f^{(3, 3)}$ và $f^{(4, 2, 1)}$.
:::

::: exercise exr:ytab-polytabloid-21 {level=1}
Cho $t = 31|2$. Hãy viết $e_t$ thành một tổ hợp của các tabloid, rồi trong cơ sở $e_{12|3}, e_{13|2}$.
:::

::: exercise exr:ytab-kostka-four {level=1}
Hãy tính $K_{\lambda\mu}$ với mọi phân hoạch $\lambda$ và $\mu$ của $4$. Hãy dùng quy tắc Young để phân tích từng $\xi^\mu$, và so sánh với @sec:symr-tables.
:::

::: exercise exr:ytab-lean-transpose {level=1 lean=true}
Mathlib có các biểu đồ Young dưới tên `YoungDiagram`, với liên hợp `μ.transpose`, và bổ đề `YoungDiagram.transpose_transpose` nói rằng `μ.transpose.transpose = μ`. Hãy dùng nó để chứng tỏ rằng hai biểu đồ có cùng liên hợp thì bằng nhau.

```lean
import Mathlib.Combinatorics.Young.YoungDiagram

example (μ ν : YoungDiagram) (h : μ.transpose = ν.transpose) : μ = ν := by
  sorry
```
:::

::: lean exr:ytab-lean-transpose
:::

::: exercise exr:ytab-n-cycle-mn {level=2}
Hãy chứng minh lại @prop:ytab-n-cycle bằng @thm:ytab-murnaghan-nakayama. Hãy chứng tỏ rằng $\lambda$ có một dải biên cỡ $n$ chỉ khi $\lambda$ là một móc $(n - k, 1^k)$, và tìm độ cao của nó.
:::

::: exercise exr:ytab-sum-squares-lattice {level=2}
Cho $\mu \vdash n$. Hãy dùng @thm:ytab-branching và @thm:indr-frobenius-reciprocity để chứng tỏ rằng $\operatorname{Ind}_{S_n}^{S_{n + 1}}\chi^\mu = \sum_\lambda \chi^\lambda$, lấy trên các $\lambda \vdash n + 1$ phủ $\mu$. Hãy suy ra $\sum_\lambda f^\lambda = (n + 1)f^\mu$, rồi suy ra @prop:ytab-sum-squares bằng quy nạp theo $n$ từ hệ thức truy hồi của @sec:symr-lattice.
:::

::: exercise exr:ytab-standard-rep {level=2}
Hãy chứng tỏ rằng các polytabloid chuẩn của $S^{(n - 1, 1)}$ là các $b_k = v_k - v_1$ với $k = 2, \dots, n$, theo ký hiệu của @sec:ytab-specht. Hãy tìm ma trận của $n$-chu trình $(1\ 2\ \cdots\ n)$ trong cơ sở này, và kiểm tra rằng vết của nó bằng $\chi^{(n - 1, 1)}$ tại một $n$-chu trình.
:::

::: exercise exr:ytab-straighten {level=2}
Hãy duỗi thẳng $e_{123|54}$ bằng các hệ thức Garnir. Hãy chứng tỏ rằng $e_{123|54} = e_{123|45} - e_{134|25} + e_{135|24}$.
:::

::: exercise exr:ytab-conjugate {level=2}
Hãy chứng minh $f^{\lambda'} = f^\lambda$ theo hai cách: bằng cách lấy đối xứng các bảng chuẩn qua đường chéo, và bằng @thm:ytab-hook-length. Hãy giải thích vì sao điều này khớp với $\chi^{\lambda'} = \varepsilon\chi^\lambda$ của @prop:symr-conjugate.
:::

::: exercise exr:ytab-dominance-tabloids {level=2}
1. Cho $t$ là bảng có hình dạng $(2, 1)$ với các hàng $1\ 3$ và $2$. Hãy áp dụng phần 1 của @lem:ytab-dominance-tabloids với $k = 2$ và $l = 3$, và kiểm tra khẳng định trên các số $m_{ir}$.
2. Hãy chứng tỏ rằng phần 2 của @lem:ytab-dominance-tabloids cần $t$ là bảng chuẩn. Hãy tìm một bảng $t$ có hình dạng $(2, 1)$ và $q \in C_t$ với $\{qt\} \triangleright \{t\}$.
:::

::: exercise exr:ytab-hooks-ten {level=2 compute=true}
Hãy dùng @alg:ytab-hook để tính $f^\lambda$ với $42$ phân hoạch $\lambda$ của $10$. Hãy kiểm tra rằng $\sum_\lambda (f^\lambda)^2 = 10!$, và tìm $f^\lambda$ lớn nhất.
:::

::: exercise exr:ytab-submodule-field {level=3}
Trên trường $\mathbb{F}_2$ có hai phần tử, ta định nghĩa $M^\lambda$, $e_t$ và $S^\lambda$ như trong chương, với dạng song tuyến tính mà với nó các tabloid là trực chuẩn. Lấy $n = 2$ và $\lambda = (1, 1)$.

1. Hãy chứng tỏ rằng $S^{(1, 1)} \subseteq (S^{(1, 1)})^\perp$.
2. Hãy chứng tỏ rằng $S^{(1, 1)}$ không có phần bù nào trong $M^{(1, 1)}$ là một môđun con.
3. Bước nào trong chứng minh của @thm:ytab-irreducible không còn đúng?
:::

::: exercise exr:ytab-branching-young {level=3}
Hãy chứng minh quy tắc rẽ nhánh từ quy tắc Young. Cho $\mu \vdash n - 1$, và cho $(\mu, 1)$ là $\mu$ thêm một phần bằng $1$.

1. Hãy chứng tỏ $K_{\lambda(\mu, 1)} = \sum_\nu K_{\nu\mu}$, lấy trên các $\nu$ mà $\lambda$ phủ. Gợi ý: phần tử lớn nhất nằm ở đâu?
2. Hãy chứng tỏ $\xi^{(\mu, 1)} = \operatorname{Ind}_{S_{n - 1}}^{S_n}\xi^\mu$ bằng @prop:indr-transitivity.
3. Hãy suy ra $\operatorname{Ind}\chi^\nu = \sum_\lambda \chi^\lambda$, lấy trên các $\lambda$ phủ $\nu$, rồi suy ra @thm:ytab-branching.
:::

::: exercise exr:ytab-hook-frobenius {level=3}
Cho $\lambda$ có $k$ phần, và đặt $l_i = \lambda_i + k - i$. Hãy chứng tỏ rằng các độ dài móc ở hàng $i$ là các số $1, \dots, l_i$ bỏ đi các $l_i - l_j$ với $j > i$. Hãy suy ra
$$ f^\lambda = \frac{n!}{l_1! \cdots l_k!}\prod_{i < j}(l_i - l_j) . $$
:::

::: exercise exr:ytab-basis-count {level=3}
Hãy đưa ra một chứng minh thứ hai của @prop:ytab-sum-squares từ dàn. Cho $U$ và $D$ là các ánh xạ tuyến tính trên không gian có cơ sở gồm mọi phân hoạch, với $U\mu = \sum_{\lambda \text{ covers } \mu}\lambda$ và $D\lambda = \sum_{\lambda \text{ covers } \mu}\mu$.

1. Hãy chứng tỏ rằng mỗi biểu đồ có số ô thêm được nhiều hơn số ô bỏ được đúng một. Hãy suy ra $DU - UD = 1$.
2. Hãy chứng tỏ $U^n\emptyset = \sum_{\lambda \vdash n} f^\lambda\lambda$, và $D^nU^n\emptyset = n!\,\emptyset$.
3. Hãy suy ra $\sum_\lambda (f^\lambda)^2 = n!$. Sau đó hãy chứng tỏ rằng phần tính độc lập của @thm:ytab-standard-basis, cùng với @cor:chor-sum-squares, kéo theo phần tính sinh.
:::

::: exercise exr:ytab-mn-proof {level=4 source=sagan2001}
Hãy chứng minh @thm:ytab-murnaghan-nakayama. Cho $\lambda$ có nhiều nhất $k$ phần, đặt $l_i = \lambda_i + k - i$, và cho $L = \{l_1, \dots, l_k\}$.

1. Hãy chứng tỏ rằng các dải biên cỡ $r$ của $\lambda$ tương ứng với các $l \in L$ có $l - r \ge 0$ và $l - r \notin L$. Bỏ dải biên đi tức là thay $l$ bằng $l - r$, và độ cao là số phần tử của $L$ nằm giữa $l - r$ và $l$.
2. Hãy dùng @exr:symr-frobenius-formula, cùng với sự kiện của Frobenius rằng $\omega_\lambda = \chi^\lambda$, để chứng tỏ rằng $\chi^\lambda$ tại kiểu chu trình $\rho$ là hệ số của $x_1^{l_1} \cdots x_k^{l_k}$ trong $\prod_{i < j}(x_i - x_j)\prod_m (x_1^{\rho_m} + \dots + x_k^{\rho_m})$.
3. Hãy nhân với $x_1^{\rho_1} + \dots + x_k^{\rho_1}$ sau cùng, và dùng 1 để suy ra quy tắc.
:::

::: exercise exr:ytab-jucys-murphy {level=4 source=okounkovvershik1996}
Với $k = 2, \dots, n$, phần tử Jucys-Murphy là $X_k = \sum_{i < k}(i\ k)$ trong $\mathbb{C}[S_n]$. Nội dung của ô $(i, j)$ là $j - i$.

1. Hãy chứng tỏ rằng các $X_k$ giao hoán với nhau, và $T_k = X_2 + \dots + X_k$ là tổng các phép chuyển vị của $S_k$, một phần tử nằm trong tâm của $\mathbb{C}[S_k]$.
2. Cho $t$ chuẩn. Hãy chứng tỏ rằng hệ số của $\{t\}$ trong $e_{\tau t}$, với một phép chuyển vị $\tau$, bằng $1$ nếu $\tau$ đổi chỗ hai số trong một hàng của $t$, bằng $-1$ nếu hai số đó cùng một cột, và bằng $0$ trong các trường hợp khác. Hãy suy ra rằng $T_n$ tác động lên $S^\lambda$ như tổng các nội dung của các ô của $\lambda$.
3. Quy tắc rẽ nhánh tách $S^\lambda$ thành các đường thẳng, mỗi đường ứng với một bảng chuẩn $t$, bằng phép thu hẹp về $S_{n - 1}, S_{n - 2}, \dots, S_1$. Hãy chứng tỏ rằng $X_k$ tác động lên đường thẳng của $t$ như nội dung của ô chứa $k$.
:::
