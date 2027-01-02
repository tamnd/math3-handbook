---
title: "Bài tập"
source: content/D6-algebraic-combinatorics/05-quasisymmetric-functions/exercises.md
source_hash: "1816f4aa"
translator: agent
reviewed_by: ""
---

::: exercise exr:qsym-f-in-m {level=1}
Viết $F_{21}$ và $F_{12}$ theo cơ sở $M_\alpha$, và viết $M_{21}$ theo cơ sở $F_\alpha$.
:::

::: exercise exr:qsym-m1-m11 {level=1}
Tính $M_1 M_{11}$ bằng @eq:qsym-product. Sau đó viết kết quả theo cơ sở $F_\alpha$, và kiểm tra kết quả bằng @eq:qsym-shuffle.
:::

::: exercise exr:qsym-not-symmetric {level=1}
Chỉ ra rằng $M_{12}$ không đối xứng, nhưng $M_{12} + M_{21}$ thì đối xứng.
:::

::: exercise exr:qsym-descents-221 {level=1}
Tìm các tập điểm giảm của năm bảng Young chuẩn có hình dạng $(2, 2, 1)$. Viết $s_{221}$ theo cơ sở $F_\alpha$, và tìm $K_{221, 221}$ bằng @eq:qsym-kostka-descent.
:::

::: exercise exr:qsym-ribbon-121 {level=1}
Viết $r_{121}$ theo cơ sở $h_\lambda$. Dùng kết quả để đếm các hoán vị $w \in S_4$ với $\operatorname{Des}(w) = \{1, 3\}$, và liệt kê chúng.
:::

::: exercise exr:qsym-chain-antichain {level=2}
Tìm $\mathcal{L}(P, \theta)$ và $K_{P, \theta}$ khi $P$ là một xích và khi $P$ là một phản xích (@def:mob-antichain), với một cách gán nhãn $\theta$ bất kỳ.
:::

::: exercise exr:qsym-square {level=2}
Tìm $X_G$ theo cơ sở $e_\lambda$ cho chu trình có bốn đỉnh. Kiểm tra phần 3 của @thm:qsym-chromatic.
:::

::: exercise exr:qsym-chromatic-polynomial {level=2}
Cho $m \ge 1$. Đặt $x_1 = \dots = x_m = 1$ và $x_i = 0$ với $i > m$ trong $X_G$. Chỉ ra rằng kết quả là số các cách tô màu đúng của $G$ bằng các màu $1, \dots, m$. Dùng @eq:qsym-chromatic-p để chỉ ra rằng số này là một đa thức theo $m$, và tìm đa thức đó cho đường đi có ba đỉnh.
:::

::: exercise exr:qsym-disjoint-union {level=2}
Cho $G$ và $H$ là các đồ thị có các tập đỉnh rời nhau, và gọi $G \sqcup H$ là hợp của chúng, không có cạnh nào giữa hai đồ thị. Chỉ ra rằng $X_{G \sqcup H} = X_G X_H$.
:::

::: exercise exr:qsym-hooks {level=2}
Cho $a \ge 1$, $b \ge 0$ và $n = a + b$. Chỉ ra trực tiếp rằng tổng các $q^{\operatorname{maj}(T)}$ theo các bảng Young chuẩn có hình dạng móc $(a, 1^b)$ bằng $q^{b(b+1)/2}$ nhân với hệ số nhị thức Gauss $\binom{n-1}{b}_q$. So sánh với @eq:qsym-major-hook.
:::

::: exercise exr:qsym-trees-compute {level=2 compute=true}
Dùng gói `quasi`, kiểm tra rằng hai cây có nhiều nhất $9$ đỉnh và có cùng $X_T$ thì đẳng cấu. Tại sao chỉ cần so sánh các khai triển @eq:qsym-chromatic-p?
:::

::: exercise exr:qsym-lean-compositions {level=2}
Trong Lean với Mathlib, chứng minh rằng có $2^{n-1}$ hợp thành của $n$, bằng `composition_card`. Suy ra trường hợp $n = 4$.
:::

::: exercise exr:qsym-reverse-plane {level=3}
Cho $\lambda \vdash n$. Với $T \in \operatorname{SYT}(\lambda)$, gọi $c(T)$ là tổng các $n - j$ theo các $j$ sao cho $j + 1$ nằm trong một hàng của $T$ cao hơn hàng của $j$. Chỉ ra rằng các phân hoạch phẳng ngược $\pi$ có hình dạng $\lambda$ (@def:ptab-reverse-plane-partition) thỏa mãn $\sum_\pi q^{\lvert \pi \rvert} = \sum_T q^{c(T)} / (q)_n$. Từ @thm:ptab-hillman-grassl, suy ra rằng $\sum_T q^{c(T)} = [n]! / \prod_{c \in \lambda} [h(c)]$, và kiểm tra điều này với $\lambda = (2, 2)$.
:::

::: exercise exr:qsym-reciprocity {level=3}
Cho $\theta$ là một cách gán nhãn của một tập sắp thứ tự $P$ có $n \ge 1$ phần tử, và đặt $\bar\theta = n + 1 - \theta$. Gọi $\Omega_\theta(m)$ là số các $(P, \theta)$-phân hoạch có các giá trị không quá $m$. Chỉ ra rằng $F_{n, D}(1^m) = \binom{m + n - 1 - \lvert D \rvert}{n}$. Suy ra rằng $\Omega_\theta$ là một đa thức và $\Omega_{\bar\theta}(m) = (-1)^n \Omega_\theta(-m)$. Kiểm tra điều này với tập sắp thứ tự $V$.
:::

::: exercise exr:qsym-path {level=3}
Gọi $P_n$ là đường đi có $n$ đỉnh, và đặt $X_{P_0} = 1$. Chứng minh rằng
$$ \sum_{n \ge 0} X_{P_n} z^n = \frac{\sum_{i \ge 0} e_i z^i}{1 - \sum_{i \ge 1} (i - 1) e_i z^i} . $$
:::

::: exercise exr:qsym-omega {level=3}
Cho $\psi \colon \operatorname{QSym} \to \operatorname{QSym}$ là ánh xạ cộng tính sao cho $\psi(F_{n, D}) = F_{n, D^c}$, trong đó $D^c = \{1, \dots, n - 1\} \setminus D$. Chứng minh rằng $\psi$ là một đồng cấu vành, và $\psi(f) = \omega(f)$ với mọi $f \in \Lambda$.
:::

::: exercise exr:qsym-sinks {level=4}
Cho $X_G = \sum_\lambda c_\lambda e_\lambda$. Khẳng định sau là một định lý của Stanley [@stanley1995, Theorem 3.3]. Chứng minh rằng $\sum_{\ell(\lambda) = j} c_\lambda$ là số các định hướng không chu trình của $G$ có đúng $j$ đỉnh chìm, tức là các đỉnh không có cung nào đi ra. Gợi ý: cho $\varphi \colon \operatorname{QSym} \to \mathbb{Z}[t]$ là ánh xạ cộng tính sao cho $\varphi(F_{n, D}) = \sum_k (t - 1)^{n-k}$, với tổng lấy theo các $k \in \{0, \dots, n\}$ sao cho $\{1, \dots, k - 1\} \subseteq D \subseteq \{1, \dots, k\}$. Với $k = 0$, cả hai tập ở hai đầu đều rỗng. Tìm $\varphi(K_{P, \theta})$ với một cách gán nhãn ngặt $\theta$.
:::
