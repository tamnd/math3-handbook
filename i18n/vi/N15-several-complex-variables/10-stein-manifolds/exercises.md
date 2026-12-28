---
title: "Bài tập"
source: content/N15-several-complex-variables/10-stein-manifolds/exercises.md
source_hash: "e2b23c48"
translator: agent
reviewed_by: ""
---

::: exercise exr:stei-six {level=1}
Trong các đa tạp sau, đa tạp nào là đa tạp Stein?

1. tập $\mathbb{C}^2 \setminus \{zw = 0\}$
2. vỏ cầu $\{x \in \mathbb{C}^2 : 1 < |x| < 2\}$
3. tập $\{(z, w) \in \mathbb{C}^2 : z^2 + w^2 = 1\}$
4. tích $\mathbb{C} \times (\mathbb{C}/\Lambda)$, trong đó $\Lambda$ được sinh ra bởi $1$ và $i$
5. tập $\mathbb{P}^2 \setminus \{z_0 = 0\}$
6. không gian $\mathbb{P}^2$ bỏ đi một điểm
:::

::: exercise exr:stei-graph {level=1}
Cho $X$ là một đa tạp Stein và $g \in \mathcal{O}(X)$. Chỉ ra rằng $Y = \{(x, t) \in X \times \mathbb{C} : t \, g(x) = 1\}$ là một đa tạp con đóng của $X \times \mathbb{C}$. Từ đó suy ra rằng $X \setminus \{g = 0\}$ là một đa tạp Stein.
:::

::: exercise exr:stei-punctured-hull {level=1}
Cho $X = \mathbb{C}^2 \setminus \{0\}$. Chỉ ra rằng mỗi $f \in \mathcal{O}(X)$ là thu hẹp của một hàm nguyên. Tìm bao $\hat K_X$ của mặt cầu đơn vị $K$. Trong ba tính chất ở @def:stei-stein, $X$ có những tính chất nào?
:::

::: exercise exr:stei-annulus-class {level=1}
Cho $R = \{z \in \mathbb{C} : 1 < |z| < 2\}$.

1. Tìm $H^1(R, \mathcal{O})$ và $H^1(R, \mathbb{C})$.
2. Cho $U$ là $R$ bỏ đi các số thực âm và $V$ là $R$ bỏ đi các số thực dương. Đặt $g = 0$ trên nửa trên của $U \cap V$ và $g = 1$ trên nửa dưới. Tìm $a \in \mathcal{O}(U)$ và $b \in \mathcal{O}(V)$ với $g = a - b$. Có các hàm hằng với tính chất này không?
:::

::: exercise exr:stei-line-times {level=2}
Cho $X = \mathbb{C} \times \mathbb{P}^1$. Chỉ ra rằng $X$ không phải là đa tạp Stein, mặc dù $H^q(X, \mathcal{O}) = 0$ với mọi $q \ge 1$. Tìm $\mathcal{O}(X)$ và một bó iđêan mạch lạc $\mathcal{I}$ trên $X$ với $H^1(X, \mathcal{I}) \ne 0$.
:::

::: exercise exr:stei-hypersurface {level=2}
Cho $q$ là một đa thức thuần nhất bậc $d \ge 1$ theo $z_0, \dots, z_n$, với $q \ne 0$. Chỉ ra rằng $\mathbb{P}^n \setminus \{q = 0\}$ là một đa tạp Stein.
:::

::: exercise exr:stei-taylor {level=2}
Cho $D$ là một tập đóng rời rạc trong một đa tạp Stein $X$. Với mỗi $x \in D$, cho trước một bản đồ quanh $x$, một số $m_x \ge 0$ và một đa thức $p_x$ có bậc nhiều nhất là $m_x$ theo các tọa độ. Chỉ ra rằng có một $f \in \mathcal{O}(X)$ sao cho với mỗi $x \in D$, đa thức Taylor bậc $m_x$ của $f$ tại $x$ là $p_x$.
:::

::: exercise exr:stei-hypersurfaces {level=2}
1. Chỉ ra rằng mỗi phân thớ đường thẳng chỉnh hình trên $\mathbb{C}^n$ là tầm thường.
2. Cho $A \subseteq \mathbb{C}^n$ là một tập giải tích đóng sao cho ở gần mỗi điểm, bó iđêan $\mathcal{I}_A$ được sinh ra bởi một hàm. Chỉ ra rằng có một $f \in \mathcal{O}(\mathbb{C}^n)$ sinh ra $\mathcal{I}_A$ tại mọi điểm.
3. Chỉ ra rằng các phân thớ đường thẳng trên $(\mathbb{C} \setminus \{0\})^2$ tạo thành một nhóm đẳng cấu với $\mathbb{Z}$.
:::

::: exercise exr:stei-line-bundle {level=2}
Cho $\Omega = \mathbb{C}^2 \setminus \{0\}$ với phủ gồm $U = \{z \ne 0\}$ và $V = \{w \ne 0\}$. Dùng hàm $g = e^{1/(zw)}$ trên $U \cap V$ để dán $U \times \mathbb{C}$ và $V \times \mathbb{C}$ thành một phân thớ đường thẳng $L$.

1. Chỉ ra rằng $L$ là tầm thường như một phân thớ liên tục.
2. Chỉ ra rằng $L$ không tầm thường như một phân thớ chỉnh hình.
:::

::: exercise exr:stei-intersection {level=2}
Cho $U$ và $V$ là các tập con mở của một đa tạp phức. Chỉ ra rằng $U \cap V$ là một đa tạp Stein nếu $U$ và $V$ là các đa tạp Stein.
:::

::: exercise exr:stei-compact-set {level=2}
Chỉ ra rằng một tập giải tích compact trong một đa tạp Stein là hữu hạn.
:::

::: exercise exr:stei-iteration {level=2 compute=true}
Cho $M(z) = \begin{pmatrix} 1 & z/4 \\ z/4 & 1 + 1/(4z) \end{pmatrix}$ trên đường tròn đơn vị, và tách như trong @ex:stei-annulus.

1. Chỉ ra rằng giá trị lớn nhất của $|M - I|$ là $\frac{1 + \sqrt 5}{8}$, và $|M_1 - I| \le \frac19$.
2. Tính các sai số với $k = 0, 1, 2, 3$ bằng một chương trình.
3. Với $50$ chữ số thập phân, ta được sai số $6.64 \cdot 10^{-21}$ với $k = 4$. Một chương trình với các số dấu phẩy động thông thường có $53$ bit có thể cho thấy sai số đó không?
:::

::: exercise exr:stei-lean {level=2 lean=true}
Chứng minh trong Lean rằng một hàm chỉnh hình trên một đa tạp phức compact liên thông là hằng. Dùng `MDifferentiable.apply_eq_of_compactSpace`. Sau đó chứng minh rằng một đa tạp như vậy chỉ có một điểm nếu các hàm chỉnh hình của nó tách các điểm.
:::

::: exercise exr:stei-quotient {level=3}
Cho $h$ là một hàm phân hình trên một đa tạp Stein liên thông $X$. Vậy ở gần mỗi điểm, ta có $h = f/g$ với $f$ và $g$ chỉnh hình, trong đó $g$ không đồng nhất bằng $0$ trên bất kỳ tập mở nào. Chỉ ra rằng $h = F/G$ với $F, G \in \mathcal{O}(X)$, $G \ne 0$. *Gợi ý:* xét các mầm $d$ mà $dh$ chỉnh hình.
:::

::: exercise exr:stei-covering {level=3}
Cho $\pi : Y \to X$ là một ánh xạ chỉnh hình giữa các đa tạp phức và $r \ge 1$. Giả sử mỗi điểm của $X$ có một lân cận mở $V$ sao cho $\pi^{-1}(V)$ là hợp của $r$ tập mở rời nhau, và $\pi$ ánh xạ mỗi tập đó song chỉnh hình lên $V$. Giả sử $X$ là một đa tạp Stein.

1. Chỉ ra rằng $Y$ lồi chỉnh hình.
2. Chỉ ra rằng bó các $\mathcal{O}_X$-môđun $\mathcal{G}(V) = \mathcal{O}(\pi^{-1}(V))$ mạch lạc.
3. Chỉ ra rằng $Y$ là một đa tạp Stein.
:::

::: exercise exr:stei-top-degree {level=3}
Cho $n \ge 2$ và $\Omega = \mathbb{C}^n \setminus \{0\}$. Chỉ ra rằng $H^{n - 1}(\Omega, \mathcal{O})$ là không gian các chuỗi $\sum c_\nu z^\nu$ lấy trên mọi $\nu \in \mathbb{Z}^n$ với $\nu_1, \dots, \nu_n \le -1$, hội tụ với mọi $z$ có $z_1 \cdots z_n \ne 0$. Nhóm $H^q(\Omega, \mathcal{O})$ với $q \ge n$ là gì?
:::

::: exercise exr:stei-surface-bundles {level=3}
Cho $X$ là một đa tạp phức liên thông có số chiều $1$ và không compact. Dùng các định lý của @sec:stei-further.

1. Chỉ ra rằng mỗi phân thớ vectơ chỉnh hình trên $X$ là tầm thường. Bạn có thể dùng kết quả sau: các ánh xạ đồng luân với nhau kéo lùi một phân thớ vectơ liên tục thành các phân thớ đẳng cấu.
2. Cho $D \subseteq X$ đóng và rời rạc, và cho $m_x \in \mathbb{Z}$ với $x \in D$. Chỉ ra rằng có một hàm phân hình trên $X$ có cấp $m_x$ tại mỗi $x \in D$ và không có không điểm hay cực điểm nào khác.
:::

::: exercise exr:stei-vanishing-converse {level=4 source=abe2007}
Cho $n \ge 2$, và cho $\Omega \subseteq \mathbb{C}^n$ là một tập mở sao cho $H^q(\Omega, \mathcal{O}) = 0$ với $1 \le q \le n - 1$. Chỉ ra rằng $\Omega$ là một miền chỉnh hình.

1. Cho $a \notin \Omega$. Tìm các bó $\mathcal{K}_0 = \mathcal{O}, \mathcal{K}_1, \dots, \mathcal{K}_{n - 1} \cong \mathcal{O}$ trên $\Omega$ và các dãy khớp $0 \to \mathcal{K}_i \to \mathcal{O}^{N_i} \to \mathcal{K}_{i - 1} \to 0$, trong đó ánh xạ $\mathcal{O}^{N_1} = \mathcal{O}^n \to \mathcal{O}$ là $(f_j) \mapsto \sum_j (z_j - a_j)f_j$.
2. Từ đó suy ra rằng $\sum_j (z_j - a_j)f_j = 1$ có một nghiệm $f_1, \dots, f_n \in \mathcal{O}(\Omega)$.
3. Giả sử $\Omega$ không phải là một miền chỉnh hình, và chọn $a$ trong tập $V$ của @def:dhol-domain.
:::

## Cùng trao đổi

- **Giảng cho một bạn cùng lớp.** Giải thích vì sao mỗi bài toán trong ba bài toán ở @fig:stei-problems đều dễ ở gần một điểm, và $H^1$ đo cái gì.
- **Thảo luận.** Định lý B nói rằng không có trở ngại nào. Trong công việc của bạn, ở đâu có các nghiệm địa phương, và điều gì ngăn cản một nghiệm toàn cục?
- **Dự án.** Mở rộng chương trình của chương này sang các ma trận trên một đường tròn có định thức với số vòng quay khác $0$. Bạn phải đặt ma trận nào vào giữa hai nhân tử?
