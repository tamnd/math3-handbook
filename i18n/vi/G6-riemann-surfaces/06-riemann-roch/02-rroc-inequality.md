---
title: "Bất đẳng thức Riemann"
source: content/G6-riemann-surfaces/06-riemann-roch/02-rroc-inequality.md
source_hash: "d992b23d"
translator: agent
reviewed_by: ""
---

Mục 4.7 đã tìm các hàm bằng cách đếm các vi phân. Ta lặp lại phép đếm đó và ghi lại những gì bị mất.

## Các vi phân có thặng dư bằng không

Cho $D = \sum_{i} n_i \, p_i$ là một ước hữu hiệu trên $X$, với các điểm phân biệt $p_i$ và $n_i \geq 1$. Gọi $W(D)$ là tập các vi phân phân hình $\sigma$ trên $X$ chỉnh hình ngoài các $p_i$ và thỏa hai điều kiện tại mỗi $p_i$. Thặng dư bằng $0$, và $\sigma$ không có cực điểm hoặc có một cực điểm cấp không quá $n_i + 1$. Vi phân $0$ thuộc $W(D)$. Với $D = 0$, tập này là $\Omega(X)$. Nếu $f \in L(D)$ thì $df \in W(D)$, vì đạo hàm của $z^{-n}$ là $-n z^{-n - 1}$ và một vi phân khớp không có thặng dư.

Mỗi $\sigma \in W(D)$ có một lớp trong $H^1(X; \mathbb{C})$. Như trong @eq:hodg-smooth-representative, cho $G_i$ là một nguyên hàm của $\sigma$ gần $p_i$ và $\chi_i$ là một hàm cắt bằng $1$ gần $p_i$. Khi đó $\tilde\sigma = \sigma - \sum_i d(\chi_i G_i)$ trơn và đóng trên $X$, và lớp $[\tilde\sigma]$ chỉ phụ thuộc vào $\sigma$. Các chu kỳ của nó là tích phân của $\sigma$ dọc theo các chu trình tránh các $p_i$.

::: lemma lem:rroc-second-kind (Đếm các vi phân) {lean="none: chứng minh cần các vi phân có kỳ dị cho trước và phép đếm các vi phân điều hòa, mà Mathlib không có"}
Cho $D \geq 0$.

1. Ta có $\dim W(D) = \deg D + g$.
2. Ánh xạ $d \colon L(D) \to W(D)$ là tuyến tính với hạt nhân $\mathbb{C}$, và ảnh của nó là hạt nhân của ánh xạ $W(D) \to H^1(X; \mathbb{C})$, $\sigma \mapsto [\tilde\sigma]$.
:::

::: proof
1. Với $1 \leq m \leq n_i$, cho $\sigma_{i, m}$ là một vi phân có cực điểm duy nhất là $p_i$, với phần chính $dz_i/z_i^{m + 1}$ trong một bản đồ $z_i$ có tâm tại $p_i$ (@thm:hodg-singularities). Cho $\sigma \in W(D)$. Phần chính của nó tại $p_i$ là một tổ hợp của các $dz_i/z_i^{m + 1}$ với $1 \leq m \leq n_i$, vì thặng dư bằng $0$. Vậy $\sigma - \sum c_{i, m} \sigma_{i, m}$ chỉnh hình trên $X$ với đúng một cách chọn các số $c_{i, m}$. Do đó $\deg D$ vi phân $\sigma_{i, m}$ cùng một cơ sở của $\Omega(X)$ lập thành một cơ sở của $W(D)$. Cuối cùng $\dim \Omega(X) = g$ theo @thm:hodg-dimension.
2. Hạt nhân của $d$ gồm các hằng số. Nếu $\sigma = df$ với $f \in L(D)$, ta có thể lấy $G_i = f$ gần $p_i$. Khi đó $\tilde\sigma = d(f - \sum_i \chi_i G_i)$, và hàm trong ngoặc trơn trên $X$, vì nó bằng $0$ gần mỗi $p_i$. Vậy $[\tilde\sigma] = 0$. Ngược lại, nếu $[\tilde\sigma] = 0$ thì $\sigma = df$ với $f \in L(D)$, theo bước cuối trong chứng minh của @thm:hodg-functions-exist.
:::

::: theorem thm:rroc-riemann-inequality (Bất đẳng thức Riemann) {lean="none: chứng minh cần các hàm phân hình mà phân tích Hodge cho, và giống, và Mathlib không có cả hai"}
Cho $D$ là một ước hữu hiệu trên một mặt Riemann compact $X$ giống $g$. Khi đó **bất đẳng thức Riemann**
$$ l(D) \geq \deg D + 1 - g $$ {#eq:rroc-riemann-inequality}
được thỏa mãn. Chính xác hơn, nếu $r(D)$ là hạng của ánh xạ $W(D) \to H^1(X; \mathbb{C})$ thì
$$ l(D) = \deg D + 1 - g + (2g - r(D)) . $$ {#eq:rroc-inequality-rank}
:::

::: proof
Theo phần 2 của @lem:rroc-second-kind, $l(D) - 1$ là số chiều của hạt nhân của một ánh xạ tuyến tính đi từ $W(D)$. Theo phần 1, số chiều đó bằng $\deg D + g - r(D)$. Đây là @eq:rroc-inequality-rank. Theo @thm:hodg-dimension, $\dim H^1(X; \mathbb{C}) = 2g$, nên $r(D) \leq 2g$.
:::

Chứng minh cần $D \geq 0$, vì $W(D)$ chỉ được định nghĩa trong trường hợp đó. Bất đẳng thức đúng với mọi ước, và Mục 6.3 chứng minh điều này. Cho đến lúc đó, ta chỉ dùng nó cho các ước hữu hiệu.

::: example ex:rroc-torus-rank (Hạng trên một xuyến)
Cho $X = \mathbb{C}/\Lambda$ và $D = n [0]$. Không gian $W(0)$ được sinh bởi $dz$, một vi phân có các chu kỳ là các phần tử của $\Lambda$, không phải tất cả đều bằng $0$. Vậy $r(0) = 1$, và @eq:rroc-inequality-rank cho $l(0) = 0 + 1 - 1 + (2 - 1) = 1$. Với $n \geq 1$, không gian $W(n [0])$ có cơ sở $dz, \wp \, dz, \wp' \, dz, \dots, \wp^{(n - 1)} \, dz$. Các vi phân $\wp^{(k)} \, dz = d \wp^{(k - 1)}$ với $k \geq 1$ có lớp $0$. Không tổ hợp $a \, dz + b \wp \, dz$ nào với $(a, b) \neq (0, 0)$ là khớp, vì nguyên hàm của nó sẽ là một hàm có đúng một cực điểm đơn, hoặc một hàm khác hằng không có cực điểm. Vậy $r(n [0]) = 2$ với $n \geq 1$, và $l(n [0]) = n$.
:::

## Phần dôi không bao giờ tăng

Nếu $D \leq E$ là các ước hữu hiệu thì $W(D) \subseteq W(E)$, nên $r(D) \leq r(E)$. Vậy phần dôi $2g - r(D)$ của @eq:rroc-excess không bao giờ tăng khi ta thêm điểm. Với một điểm $p$, các số
$$ l(n p) - (n + 1 - g) , \qquad n = 0, 1, 2, \dots $$
lập thành một dãy số nguyên không tăng và không bao giờ âm. Dãy bắt đầu với $l(0) - (1 - g) = g$, nên nó là hằng khi $n$ lớn. Trong các bảng của Mục 6.1, giá trị cuối cùng là $0$, tức là $l(np) = n + 1 - g$ khi $n$ lớn. Một cách tương đương, khi $n$ lớn, các vi phân trong $W(n p)$ có mọi bộ chu kỳ có thể có. Ta chưa biết điều này có đúng trên mọi mặt hay không. Nó suy ra từ định lý Riemann-Roch, như @prop:rroc-large-degree cho thấy, và chỉ cần $n \geq 2g - 1$.

::: check chk:rroc-inequality
1. Trên $y^2 = x^5 - 1$, dùng bảng của Mục 6.1 để tìm $r(n \infty)$ với $n = 0, 1, 2, 3, 4$.
2. Cho $g \geq 1$ và $p \in X$. Chứng minh rằng $r(p) = r(0) + 1$. Hãy dùng $l(p) = 1$, theo @cor:brc-simple-pole.
3. Trên $\mathbb{P}^1$, tìm $W(D)$ với $D = 2 [0]$, và kiểm tra phần 1 của @lem:rroc-second-kind.
:::
