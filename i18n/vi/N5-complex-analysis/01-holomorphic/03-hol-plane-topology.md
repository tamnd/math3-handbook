---
title: Mặt phẳng như một không gian mêtric
source: content/N5-complex-analysis/01-holomorphic/03-hol-plane-topology.md
source_hash: "f2c2ac63"
translator: agent
reviewed_by: ""
---

Môđun cho $\mathbb{C}$ khoảng cách $d(z, w) = |z - w|$. Với $z = a + bi$ và $w = c + di$, khoảng cách này là $\sqrt{(a - c)^2 + (b - d)^2}$, khoảng cách Euclid của $\mathbb{R}^2$. Vậy $\mathbb{C}$ với khoảng cách này chính là [[metric-space|không gian mêtric]] $\mathbb{R}^2$ của N3, và mọi kết quả của N3 về $\mathbb{R}^2$ đều đúng cho $\mathbb{C}$ mà không cần thay đổi gì. Mục này cố định ký hiệu và đặt tên cho các tập mà trên đó các hàm của cuốn sách này sống.

## Đĩa, tập mở và tập compact

Đĩa mở có tâm $a$ và bán kính $r > 0$ là $D(a, r) = \{ z : |z - a| < r \}$, chính là [[metric-open-ball|hình cầu mở]] của N3 (@def:ms-ball). Đĩa đóng là $\bar D(a, r) = \{ z : |z - a| \le r \}$, và đường tròn $C(a, r) = \{ z : |z - a| = r \}$ là biên của nó. Ta viết $\mathbb{D} = D(0, 1)$ cho đĩa đơn vị. Một tập $U \subseteq \mathbb{C}$ là mở khi mỗi điểm của nó là tâm của một đĩa nằm trong $U$ (@def:mtop-open-set). Không gian $\mathbb{C}$ là đầy đủ (@prop:cmpl-rm-complete), và theo định lý Heine-Borel (@thm:cpt-heine-borel), các tập compact của nó là các tập đóng và bị chặn.

Dãy và chuỗi phức không cần lý thuyết mới. Một dãy $z_n = a_n + i b_n$ hội tụ tới $z = a + ib$ khi và chỉ khi $a_n \to a$ và $b_n \to b$, vì
$$ \max(|a_n - a|, |b_n - b|) \le |z_n - z| \le |a_n - a| + |b_n - b| . $$
Một chuỗi $\sum z_n$ hội tụ khi các tổng riêng của nó hội tụ. Vì $\mathbb{C}$ đầy đủ, [[absolute-convergence|hội tụ tuyệt đối]] kéo theo hội tụ. Các chứng minh của N1 chuyển sang nguyên văn: các chuỗi hội tụ tuyệt đối có thể sắp xếp lại, và có thể nhân với nhau theo tích Cauchy (@thm:cauchy-product). Theo chứng minh của N1, chuỗi hình học $\sum_{n \ge 0} z^n$ hội tụ tuyệt đối tới $1/(1 - z)$ khi $|z| < 1$.

## Miền

Các hàm của giải tích phức sống trên các tập mở, và phần lớn các định lý cần các tập mở liền một khối.

::: definition def:hol-region (Miền)
Một **miền** là một [[connected-set|tập liên thông]] mở khác rỗng $U \subseteq \mathbb{C}$.
:::

::: lean def:hol-region
:::

Mặt phẳng, đĩa $\mathbb{D}$, nửa mặt phẳng $\operatorname{Re} z > 0$, hình vành khăn $1 < |z| < 2$ và mặt phẳng có vết cắt $\mathbb{C} \setminus (-\infty, 0]$ là các miền. Tập $\{ z : |z| \neq 1 \}$ mở nhưng không phải là một miền: hai tập mở $\mathbb{D}$ và $\{|z| > 1\}$ tách nó ra. Nhiều sách gọi miền là một “domain”. Trong một miền, ta có thể đi từ một điểm bất kỳ tới một điểm bất kỳ khác dọc theo các đoạn thẳng.

::: proposition prop:hol-region-polygonal (Các miền liên thông bằng đường gấp khúc)
Hai điểm bất kỳ của một miền $U$ được nối bởi một đường gấp khúc nằm trong $U$. Có thể chọn các đoạn của đường gấp khúc song song với các trục.
:::

::: proof
Khẳng định thứ nhất là @thm:mcon-open-path-connected cho $\mathbb{R}^2$. Chứng minh của định lý đó cho thấy tập $W$ các điểm được nối với một điểm cố định $p \in U$ bởi một đường gấp khúc trong $U$ là vừa mở vừa đóng trong $U$. Lý do là mỗi đĩa $D(q, r) \subseteq U$ nằm trong $W$ ngay khi một điểm của nó nằm trong $W$. Cùng chứng minh đó vẫn đúng với các đường có các đoạn song song với các trục. Hai điểm $z, z'$ của một đĩa được nối bên trong đĩa bởi đoạn từ $z$ tới $\operatorname{Re} z' + i \operatorname{Im} z$ và đoạn từ đó tới $z'$.
:::

::: lean prop:hol-region-polygonal
:::

::: example ex:hol-not-region (Các tập mở không phải là miền)
Tập $U = \{ z : \operatorname{Re} z \neq 0 \}$ là mở, và hàm $f = 1$ trên nửa mặt phẳng phải và $f = -1$ trên nửa mặt phẳng trái có đạo hàm bằng $0$ theo mọi nghĩa, nhưng nó không phải hàm hằng. Đó là lý do các phát biểu của @sec:hol-holomorphic về hàm hằng đòi hỏi một miền.
:::

::: check chk:hol-plane-topology
1. Tập nào sau đây là miền: $\{ z : 0 < |z| < 1 \}$, $\{ z : |\operatorname{Re} z| < 1 \}$, $\{ z : \operatorname{Re} z \cdot \operatorname{Im} z > 0 \}$, $\mathbb{C} \setminus \mathbb{Z}$?
2. Chuỗi $\sum_{n \ge 1} i^n / n$ có hội tụ không? Nó có hội tụ tuyệt đối không?
3. Chứng tỏ rằng $z_n \to z$ kéo theo $|z_n| \to |z|$ và $\bar z_n \to \bar z$.
:::
