---
title: Tính duy nhất của độ đo
source: content/N6-measure/02-sigma-algebras/06-salg-uniqueness.md
source_hash: "269e4950"
translator: agent
reviewed_by: ""
---

Ta cần biết bao nhiêu về một độ đo để biết nó trên mọi tập? Mục này trả lời: các giá trị của nó trên một π-hệ sinh ra σ-đại số, cùng với một điều kiện hữu hạn. Trên đường thẳng, các giá trị trên các khoảng $(a, b]$ là đủ.

## Độ đo hữu hạn

::: theorem thm:salg-uniqueness (Tính duy nhất của độ đo hữu hạn)
Cho $\mathcal{P}$ là một π-hệ trên $X$, và cho $\mu$ và $\nu$ là các độ đo hữu hạn trên $\sigma(\mathcal{P})$ với $\mu(X) = \nu(X)$ và $\mu(A) = \nu(A)$ với mọi $A \in \mathcal{P}$. Khi đó $\mu = \nu$ trên $\sigma(\mathcal{P})$.
:::

::: proof
Gọi $\mathcal{D}$ là họ các tập $E \in \sigma(\mathcal{P})$ với $\mu(E) = \nu(E)$. Nó chứa $\mathcal{P}$. Nó là một hệ Dynkin. Trước hết, $X \in \mathcal{D}$. Tiếp theo, nếu $E \in \mathcal{D}$ thì theo phần 1 của @prop:salg-subadditive, với các giá trị hữu hạn, $\mu(E^c) = \mu(X) - \mu(E) = \nu(X) - \nu(E) = \nu(E^c)$. Cuối cùng, nếu các $E_n \in \mathcal{D}$ rời nhau thì $\mu\left(\bigcup_n E_n\right) = \sum_n \mu(E_n) = \sum_n \nu(E_n) = \nu\left(\bigcup_n E_n\right)$. Theo @thm:salg-pi-lambda, $\sigma(\mathcal{P}) \subseteq \mathcal{D}$.
:::

Nếu $X \in \mathcal{P}$ thì điều kiện $\mu(X) = \nu(X)$ đã nằm trong sự trùng nhau trên $\mathcal{P}$. Cả hai giả thiết đều cần thiết.

- Họ phải là một π-hệ. Trong trường hợp cụ thể của @sec:salg-pi-lambda, $\mu = \delta_1 + \delta_3$ và $\nu = \delta_2 + \delta_4$ bằng nhau trên $\{1, 2\}$, $\{2, 3\}$ và $X$, và các tập này sinh ra tập lũy thừa của $\{1, 2, 3, 4\}$, nhưng $\mu \ne \nu$.
- Tổng khối lượng phải bằng nhau khi $X \notin \mathcal{P}$. Trên $X = \{1, 2\}$ với $\mathcal{P} = \{\{1\}\}$, các độ đo $\delta_1$ và $\delta_1 + \delta_2$ bằng nhau trên $\mathcal{P}$ và khác nhau trên $\{2\}$.

## Độ đo σ-hữu hạn

::: proposition prop:salg-sigma-finite-uniqueness (Tính duy nhất của độ đo σ-hữu hạn)
Cho $\mathcal{P}$ là một π-hệ trên $X$, và cho $\mu$ và $\nu$ là các độ đo trên $\sigma(\mathcal{P})$ bằng nhau trên $\mathcal{P}$. Giả sử có các tập $X_1 \subseteq X_2 \subseteq \dots$ trong $\mathcal{P}$ với $\bigcup_n X_n = X$ và $\mu(X_n) < \infty$ với mọi $n$. Khi đó $\mu = \nu$ trên $\sigma(\mathcal{P})$.
:::

::: proof
Cố định $n$ và đặt $\mu_n(E) = \mu(E \cap X_n)$ và $\nu_n(E) = \nu(E \cap X_n)$ với $E \in \sigma(\mathcal{P})$. Đây là các độ đo hữu hạn trên $\sigma(\mathcal{P})$: nếu các $E_k$ rời nhau thì các $E_k \cap X_n$ cũng vậy. Với $A \in \mathcal{P}$, tập $A \cap X_n$ thuộc $\mathcal{P}$, nên $\mu_n(A) = \nu_n(A)$, và $\mu_n(X) = \mu(X_n) = \nu(X_n) = \nu_n(X)$. Theo @thm:salg-uniqueness, $\mu_n = \nu_n$. Với $E \in \sigma(\mathcal{P})$, các tập $E \cap X_n$ tăng tới $E$, nên theo @thm:salg-continuity
$$ \mu(E) = \lim_n \mu(E \cap X_n) = \lim_n \nu(E \cap X_n) = \nu(E) . $$
:::

## Độ đo trên đường thẳng

@fig:salg-uniqueness cho thấy trường hợp quan trọng nhất. Với một độ đo hữu hạn $\mu$ trên $\mathcal{B}(\mathbb{R})$, đặt $F(x) = \mu((-\infty, x])$. Khung bên phải vẽ một hàm $F$ như vậy: nó tăng, và một khối lượng điểm làm nó nhảy. Độ đo của $(a, b]$ là độ tăng $F(b) - F(a)$ của đồ thị.

::: figure fig:salg-uniqueness {fig=n6-salg-uniqueness width=0.95}
Bên trái: ba nửa đường thẳng $(-\infty, x_1]$, $(-\infty, x_2]$, $(-\infty, x_3]$. Chúng tạo thành một π-hệ sinh ra các tập Borel. Bên phải: hàm $F(x) = \mu((-\infty, x])$ của một độ đo có một phần trơn và một khối lượng điểm, tại đó $F$ nhảy. Độ đo của $(a, b]$ là độ tăng $F(b) - F(a)$.
:::

::: corollary cor:salg-line (Độ đo trên đường thẳng)
Cho $\mu$ và $\nu$ là các độ đo trên $\mathcal{B}(\mathbb{R})$ với $\mu((a, b]) = \nu((a, b]) < \infty$ với mọi $a < b$. Khi đó $\mu = \nu$. Nếu $\mu$ và $\nu$ hữu hạn và $\mu((-\infty, x]) = \nu((-\infty, x])$ với mọi $x$ thì $\mu = \nu$.
:::

::: proof
Các khoảng $(a, b]$ với $a < b$, cùng với $\emptyset$, tạo thành một π-hệ sinh ra $\mathcal{B}(\mathbb{R})$ (@prop:salg-borel-generators), và $X_n = (-n, n]$ tăng tới $\mathbb{R}$. Áp dụng @prop:salg-sigma-finite-uniqueness. Với khẳng định thứ hai, các nửa đường thẳng tạo thành một π-hệ sinh ra $\mathcal{B}(\mathbb{R})$, và $\mu(\mathbb{R}) = \lim_n \mu((-\infty, n]) = \nu(\mathbb{R})$ theo @thm:salg-continuity. Áp dụng @thm:salg-uniqueness.
:::

Vậy có nhiều nhất một độ đo trên $\mathcal{B}(\mathbb{R})$ với $\mu((a, b]) = b - a$ với mọi $a < b$. Chương 3 chứng minh rằng có một độ đo như vậy, độ đo Lebesgue, và tổng quát hơn có một độ đo với $\mu((a, b]) = F(b) - F(a)$ cho mỗi hàm $F$ tăng và liên tục bên phải.

Tính hữu hạn trong @cor:salg-line là cần thiết. Cho $\mu$ là độ đo đếm trên $\mathcal{B}(\mathbb{R})$ và $\nu = 2 \mu$. Mỗi khoảng $(a, b]$ với $a < b$ là vô hạn, nên $\mu((a, b]) = \nu((a, b]) = \infty$. Nhưng $\mu(\{0\}) = 1$ và $\nu(\{0\}) = 2$.

Trong mặt phẳng và trong $\mathbb{R}^n$, các hộp $(a_1, b_1] \times \dots \times (a_n, b_n]$ đóng vai trò của các khoảng. Giao của hai hộp như vậy là một hộp hoặc rỗng, nên chúng tạo thành một π-hệ, và chúng sinh ra $\mathcal{B}(\mathbb{R}^n)$ theo @prop:salg-dyadic. Vậy một độ đo trên $\mathcal{B}(\mathbb{R}^n)$ hữu hạn trên các hộp bị chặn được xác định bởi các giá trị của nó trên các hộp. Đặc biệt có nhiều nhất một độ đo gán cho mỗi hộp thể tích của nó.

::: check chk:salg-uniqueness
1. Cho $\mu$ và $\nu$ là các độ đo xác suất trên $\mathcal{B}(\mathbb{R})$ với $\mu([x, \infty)) = \nu([x, \infty))$ với mọi $x$. Chứng minh rằng $\mu = \nu$.
2. Hãy tìm hai độ đo khác nhau trên $\mathcal{B}(\mathbb{R})$ bằng nhau trên mọi khoảng mở.
3. Cho $F(x) = \mu((-\infty, x])$ với một độ đo hữu hạn $\mu$. Hãy biểu diễn $\mu(\{a\})$ qua $F$.
:::
