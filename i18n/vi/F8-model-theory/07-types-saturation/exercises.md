---
title: "Bài tập"
source: content/F8-model-theory/07-types-saturation/exercises.md
source_hash: "e96dca23"
translator: agent
reviewed_by: ""
---

::: exercise exr:mtyp-empty-types {level=1}
Tìm mọi 1-kiểu trên $\emptyset$ của một tập vô hạn và của $(\mathbb{Q}, <)$.
:::

::: exercise exr:mtyp-naturals {level=1}
Chỉ ra rằng $\{n < x : n \in \mathbb{N}\}$ là một kiểu bộ phận trên $\mathbb{N}$ trong $(\mathbb{N}, <)$ mà $\mathbb{N}$ bỏ qua.
:::

::: exercise exr:mtyp-successor {level=1}
Đặt $S(x) = x + 1$ trên $\mathbb{Z}$. Tìm mọi kiểu trên $\{0\}$ của $(\mathbb{Z}, S)$. Hãy dùng các tự đẳng cấu của các mở rộng sơ cấp, không dùng phép khử.
:::

::: exercise exr:mtyp-finite {level=1}
Chỉ ra rằng một cấu trúc hữu hạn thực hiện mỗi kiểu trên mỗi tập con. Vậy cấu trúc ấy là bão hòa và là $\kappa$-bão hòa với mỗi $\kappa$.
:::

::: exercise exr:mtyp-finite-parameters {level=2}
Chỉ ra rằng mỗi kiểu trên một tập con hữu hạn của $\mathbb{Q}$ được thực hiện trong $(\mathbb{Q}, <)$.
:::

::: exercise exr:mtyp-count-cuts {level=2}
Chỉ ra rằng $\lvert S_1(\mathbb{Q}) \rvert = 2^{\aleph_0}$ trong $(\mathbb{Q}, <)$.
:::

::: exercise exr:mtyp-closed-set {level=2}
Trong $S_1(\mathbb{Q})$ của $(\mathbb{Q}, <)$, chỉ ra rằng $[\Sigma_0] = \{0^+\}$ là đóng và không mở. Chỉ ra rằng các kiểu được thực hiện lập thành một tập con mở và trù mật: mỗi tập mở không rỗng chứa một kiểu như vậy.
:::

::: exercise exr:mtyp-one-point {level=2}
Chỉ ra rằng $[\varphi]$ có đúng một điểm khi và chỉ khi $[\varphi] \neq \emptyset$ và với mỗi $\psi$, một trong hai khẳng định $\mathfrak{M}_A \models \forall x \, (\varphi \to \psi)$ và $\mathfrak{M}_A \models \forall x \, (\varphi \to \neg \psi)$ đúng.
:::

::: exercise exr:mtyp-constants {level=2}
Cho $\mathfrak{M}$ là một cấu trúc $\kappa$-bão hòa và $B \subseteq M$ với $\lvert B \rvert < \kappa$. Chỉ ra rằng $\mathfrak{M}_B$ là $\kappa$-bão hòa. Chỉ ra rằng $(\mathbb{Q}, <)_{\mathbb{Q}}$ không bão hòa.
:::

::: exercise exr:mtyp-vector-space {level=2}
Cho $V$ là một không gian vectơ vô hạn trên một trường $K$, trong $\mathcal{L}_K$. Dùng đẳng thức $\lvert V \rvert = \max(\lvert K \rvert, \dim V)$, chỉ ra rằng $V$ là bão hòa khi và chỉ khi $\dim V = \lvert V \rvert$. Từ đó suy ra rằng mỗi không gian vectơ vô hạn trên một trường hữu hạn là bão hòa.
:::

::: exercise exr:mtyp-ordered-field {level=2}
Chỉ ra rằng một trường sắp thứ tự $\aleph_0$-bão hòa có một phần tử $\varepsilon > 0$ thỏa mãn $\varepsilon < 1/n$ với mỗi $n \geq 1$.
:::

::: exercise exr:mtyp-restriction {level=2}
Cho $\pi \colon S_{n+1}(A) \to S_n(A)$ là ánh xạ đưa $p$ tới tập các công thức của $p$ theo $x_1, \dots, x_n$. Chỉ ra rằng $\pi$ liên tục và là toàn ánh, và rằng $\pi([\varphi]) = [\exists x_{n+1} \, \varphi]$, nên $\pi$ đưa các tập mở tới các tập mở.
:::

::: exercise exr:mtyp-algebraic-numbers {level=2}
Chỉ ra rằng $\overline{\mathbb{Q}}$ là thuần nhất và không bão hòa. (Hãy mở rộng một ánh xạ sơ cấp bộ phận có miền xác định hữu hạn thành một đẳng cấu giữa hai trường con sinh bởi miền xác định và bởi tập giá trị.)
:::

::: exercise exr:mtyp-dense-aleph-one {level=3}
Cho $\mathfrak{M}$ là một thứ tự trù mật $\aleph_1$-bão hòa không có điểm đầu mút. Chỉ ra rằng mỗi tập con đếm được bị chặn trên, và rằng với hai tập đếm được $A < B$, có một phần tử nằm giữa $A$ và $B$.
:::

::: exercise exr:mtyp-definable-size {level=3}
Cho $\mathfrak{M}$ là một mô hình bão hòa vô hạn và $X \subseteq M^n$ là một tập vô hạn định nghĩa được với tham số. Chỉ ra rằng $\lvert X \rvert = \lvert M \rvert$.
:::

::: exercise exr:mtyp-prime-cones {level=3}
Cho $R$ là một trường đóng thực và $x = (x_1, \dots, x_n)$. Một *nón nguyên tố* của $R[x]$ là một tập $P \subseteq R[x]$ thỏa mãn $P + P \subseteq P$, $P P \subseteq P$, $P \cup (-P) = R[x]$, $f^2 \in P$ với mọi $f$, $-1 \notin P$, và sao cho $\mathfrak{p} = P \cap (-P)$ là một iđêan nguyên tố. Chỉ ra rằng $p \mapsto \{f : (f(x) \geq 0) \in p\}$ là một song ánh từ $S_n(R)$ lên tập các nón nguyên tố $P$ thỏa mãn $P \cap R = R_{\geq 0}$. (Để chứng minh tính toàn ánh, hãy sắp thứ tự trường các thương của $R[x]/\mathfrak{p}$ rồi dùng @thm:rcfm-real-closure và @cor:rcfm-decidable.)
:::

::: exercise exr:mtyp-svenonius {level=4}
Đặt $\mathcal{L}' = \mathcal{L} \cup \{R\}$ với một ký hiệu quan hệ $k$ ngôi mới $R$, và cho $T'$ là một $\mathcal{L}'$-lý thuyết. Giả sử với mỗi mô hình $\mathfrak{M}'$ của $T'$, mỗi tự đẳng cấu của thu hẹp $\mathfrak{M}'|_{\mathcal{L}}$ ánh xạ $R$ lên chính $R$. Chứng minh định lý Svenonius: có các $\mathcal{L}$-công thức $\varphi_1, \dots, \varphi_m$ sao cho trong mỗi mô hình của $T'$, một trong các công thức này định nghĩa $R$.

1. Giả sử định lý sai. Chỉ ra rằng $T' \cup \{\neg \forall x \, (R(x) \leftrightarrow \varphi(x))\}$, lấy đồng thời với mọi $\mathcal{L}$-công thức $\varphi$, có một mô hình $\mathfrak{M}'$. Từ đó trở đi, lý thuyết đầy đủ của $\mathfrak{M}'$ thay cho $T'$.
2. Chỉ ra rằng thu hẹp về $\mathcal{L}$ của một $\mathcal{L}'$-cấu trúc $\kappa$-bão hòa là $\kappa$-bão hòa.
3. Dựng $\mathfrak{U}' \succcurlyeq \mathfrak{M}'$ theo @thm:mtyp-big-model, và chỉ ra rằng $\mathfrak{U}'|_{\mathcal{L}}$ có tính chất 2 của định lý ấy.
4. Tìm $a, b$ trong $\mathfrak{U}'$ có cùng $\mathcal{L}$-kiểu, thỏa mãn $R(a)$ và $\neg R(b)$. Từ đó suy ra một mâu thuẫn.
:::

::: exercise exr:mtyp-lean {level=2 lean=true}
Trong Lean với Mathlib, cho `T : L.Theory` và `p : L[[α]].Theory`, trong đó `p` thỏa mãn được hữu hạn và chứa ảnh của `T`. Chứng minh rằng `p` là tập con của một `q : T.CompleteType α` nào đó được thực hiện trong một mô hình của `T`.
:::

## Cùng trao đổi

- Một người bạn nói: “Một mô hình bão hòa có mọi phần tử mà bạn mô tả được.” Mô hình ấy có phần tử cho những mô tả nào, và thiếu phần tử cho những mô tả nào?
- *Giảng lại.* Dùng @fig:mtyp-cuts để giải thích vì sao $(\mathbb{Q}, <)$ bão hòa còn $(\mathbb{R}, <)$ thì không, mặc dù $\mathbb{R}$ lấp các khoảng trống của $\mathbb{Q}$.
