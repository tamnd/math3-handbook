---
title: "Bài tập"
source: content/N15-several-complex-variables/08-analytic-sets/exercises.md
source_hash: "513ed511"
translator: agent
reviewed_by: ""
---

::: exercise exr:aset-regular-points {level=1}
Tìm các điểm kỳ dị của các tập sau.

1. Tập $z^2 + w^2 = 1$ trong $\mathbb{C}^2$
2. Tập $zw(z - w) = 0$ trong $\mathbb{C}^2$
3. Tập $z^2 = w^5$ trong $\mathbb{C}^2$
4. Tập $xyz = 0$ trong $\mathbb{C}^3$
5. Tập $xy = z^3$ trong $\mathbb{C}^3$
:::

::: exercise exr:aset-dimension-point {level=1}
Cho $A \subseteq \mathbb{C}^4$ được cho bởi $zw = zv = 0$, với các tọa độ $(z, w, v, u)$. Tìm các thành phần bất khả quy, số chiều $\dim_x A$ với mỗi $x \in A$, và các điểm kỳ dị. So sánh các số chiều với phần 2 của @cor:aset-cut.
:::

::: exercise exr:aset-three-lines {level=1}
Cho $A = \{z^2w = w^3\} \subseteq \mathbb{C}^2$. Tìm các thành phần bất khả quy của $A$, của các mầm của $A$ tại $(0, 0)$ và tại $(1, 1)$, và của $A \setminus \{0\}$ trong $\mathbb{C}^2 \setminus \{0\}$.
:::

::: exercise exr:aset-conjugate {level=1}
Tập $\{(z, w) : w = \bar z\}$ có phải là một tập giải tích trong $\mathbb{C}^2$ không? Tìm mọi $f \in \mathcal{O}_2$ bằng $0$ trên tập này ở gần $0$.
:::

::: exercise exr:aset-axis-ideal {level=1}
Cho $Z \subseteq \mathbb{C}^3$ là trục $z$, với các tọa độ $(z, w, v)$. Tìm $\mathcal{I}(Z_0)$. Với những iđêan nào trong các iđêan $(w + zv, v)$, $(w, zv)$ và $(w^2, v)$ ta có $\mathcal{V}(I) = Z_0$? Những iđêan nào trong số đó bằng $\mathcal{I}(Z_0)$?
:::

::: exercise exr:aset-intersection {level=2}
Cho $A_j$ với $j \in J$ là các tập giải tích trong một tập mở $\Omega \subseteq \mathbb{C}^n$.

1. Chỉ ra rằng hợp của hữu hạn tập trong số các tập này là giải tích. Đưa ra một hợp vô hạn đóng nhưng không giải tích.
2. Chỉ ra rằng $\bigcap_{j \in J} A_j$ giải tích, kể cả khi $J$ vô hạn. Các phương trình của $A_j$ ở gần một điểm $a$ có thể chỉ đúng trong một lân cận phụ thuộc vào $j$.
:::

::: exercise exr:aset-nonseparation {level=2}
Cho $\Omega$ là một miền trong $\mathbb{C}^n$ và $A \ne \Omega$ là một tập giải tích trong $\Omega$. Chỉ ra rằng $\Omega \setminus A$ liên thông và trù mật trong $\Omega$. Suy ra rằng nhóm $GL_m(\mathbb{C})$ các ma trận khả nghịch là liên thông.
:::

::: exercise exr:aset-two-generators {level=2}
Cho $\mathfrak{p}$ là iđêan của đường cong $t \mapsto (t^3, t^4, t^5)$ tại $0$, như trong @ex:aset-space-curve.

1. Chỉ ra rằng không có hai phần tử nào sinh ra $\mathfrak{p}$. *Gợi ý:* xét các số hạng bậc 2.
2. Đặt $h = z_3^3 - 2z_1^2z_2z_3 + z_1^5$. Chỉ ra rằng đường cong này là tập không điểm chung của hai hàm $z_2^2 - z_1z_3$ và $h$. *Gợi ý:* viết các điểm với $z_2^2 = z_1z_3$ dưới dạng $(a^2, ab, b^2)$.
:::

::: exercise exr:aset-polynomial-map {level=2}
1. Cho $F : \mathbb{C}^2 \to \mathbb{C}^2$ là đơn ánh, với các thành phần là các đa thức. Chỉ ra rằng $\det F'$ là hằng số và khác $0$.
2. Đưa ra một ánh xạ chỉnh hình đơn ánh $\mathbb{C}^2 \to \mathbb{C}^2$ có định thức không phải là hằng số.
3. Đưa ra một ánh xạ chỉnh hình $\mathbb{C}^2 \to \mathbb{C}^2$ không đơn ánh, mặc dù định thức của ánh xạ này không có không điểm nào.
:::

::: exercise exr:aset-plane-curves {level=2}
Với $V \subseteq \mathbb{P}^n$, số chiều tại một điểm được lấy trong một trong các bản sao của $\mathbb{C}^n$.

1. Cho $V, W \subseteq \mathbb{P}^2$ là các tập giải tích, mỗi tập có số chiều ít nhất là 1 tại một điểm nào đó. Chỉ ra rằng $V \cap W \ne \emptyset$.
2. Cho $V, W \subseteq \mathbb{P}^n$ là các tập giải tích với $\dim V + \dim W \ge n$. Chỉ ra rằng $V \cap W \ne \emptyset$. Điều này có đúng trong $\mathbb{C}^n$ không?
:::

::: exercise exr:aset-balls {level=2}
Cho $F : B_n \to B_m$ là một ánh xạ chỉnh hình riêng giữa các hình cầu đơn vị. Chỉ ra rằng $n \le m$, và $F$ là toàn ánh nếu $n = m$. Đưa ra một ví dụ với $m = n + 1$ không phải là toàn ánh, và với $n = m = 1$, đưa ra một ví dụ không phải là đơn ánh.
:::

::: exercise exr:aset-milnor {level=2}
Cho $f \in \mathcal{O}_n$ với $f(0) = 0$, và đặt $J = (\partial_1f, \dots, \partial_nf)$. Ta nói rằng $f$ có một *điểm kỳ dị cô lập* tại $0$ nếu $0$ là một không điểm của mọi $\partial_jf$, và ở gần $0$ các hàm $f, \partial_1f, \dots, \partial_nf$ không có không điểm chung nào khác.

1. Giả sử $f$ có một điểm kỳ dị cô lập tại $0$. Chỉ ra rằng $\dim_{\mathbb{C}} \mathcal{O}_n/J$ hữu hạn.
2. Tính số chiều này cho $z^2 + w^3$ và $z^3 + w^4$, và chỉ ra rằng số chiều này là vô hạn đối với cái ô $x^2 - y^2z$.
:::

::: exercise exr:aset-weakly-holomorphic {level=2}
Cho $A$ là đường cong có điểm lùi $w^2 = z^3$ và $F(t) = (t^2, t^3)$. Cho $g : A \to \mathbb{C}$ liên tục trên $A$, và chỉnh hình trên đa tạp con $A \setminus \{0\}$.

1. Chỉ ra rằng $h = g \circ F$ là một hàm nguyên, và mỗi hàm nguyên $h$ nhận được từ đúng một hàm $g$.
2. Chỉ ra rằng ở gần $0$, $g$ là hạn chế của một hàm chỉnh hình của $(z, w)$ khi và chỉ khi $h'(0) = 0$.
3. Tìm một đa thức monic trên $\mathcal{O}_1$, vành các mầm theo $z$, nhận hàm $g = w/z$, $g(0) = 0$, làm một không điểm.
:::

::: exercise exr:aset-sheets-program {level=2 compute=true}
Cho $f \in \mathbb{Q}[z, w]$ có $f(0) = 0$ và không có nhân tử bội trong $\mathcal{O}_2$. Ta chiếu đường cong $f = 0$ ở gần $0$ dọc theo các đường thẳng có phương $(u, v)$.

1. Chỉ ra rằng số tờ là cấp của $s \mapsto f(su, sv)$ tại $s = 0$, nếu hàm này khác $0$.
2. Viết một chương trình tính số này. Kiểm tra chương trình với $w^2 = z^3$ và $w^2 = z^2 + z^3$ và các phương $(0, 1)$, $(1, 0)$ và $(1, 1)$.
3. Với những phương nào thì số này lớn hơn cấp của $f$ tại $0$?
:::

::: exercise exr:aset-meromorphic {level=3}
Một *hàm phân hình* trên $\mathbb{P}^n$ được cho bởi một phủ mở $(U_i)$ và các hàm $p_i, q_i \in \mathcal{O}(U_i)$, trong đó $q_i$ không đồng nhất bằng $0$ trên tập mở khác rỗng nào, với $p_iq_j = p_jq_i$ trên $U_i \cap U_j$. Chỉ ra rằng hàm này là hữu tỉ: có các đa thức thuần nhất $p$ và $q$ cùng bậc, $q \ne 0$, với $p_i/q_i = p/q$ tại những nơi mà $q_i \ne 0$ và $q \ne 0$. Dùng các bước sau.

1. Gọi $P$ là tập các điểm không có lân cận nào mà trên đó hàm này chỉnh hình. Lấy $p_i$ và $q_i$ không có nhân tử chung ở gần một điểm $a$, và chỉ ra rằng ở đó $P$ là tập không điểm của $q_i$.
2. Cho $Q \ne 0$ là một đa thức thuần nhất bằng $0$ trên $P$. Chỉ ra rằng với một $N$ nào đó, tích của $Q^N$ và hàm này chỉnh hình trên $\mathbb{C}^{n + 1} \setminus \{0\}$.
:::

::: exercise exr:aset-rank {level=3}
Cho $M_r$ là tập các ma trận phức cỡ $p \times q$ có hạng nhiều nhất là $r$, trong đó $0 \le r < \min(p, q)$.

1. Chỉ ra rằng $M_r$ giải tích trong $\mathbb{C}^{pq}$, và $M_r \setminus M_{r - 1}$ là một đa tạp con liên thông có số chiều $r(p + q - r)$. Ở đây $M_{-1} = \emptyset$.
2. Chỉ ra rằng $M_r$ bất khả quy, có số chiều thuần $r(p + q - r)$.
3. Chỉ ra rằng với $r \ge 1$, các điểm kỳ dị của $M_r$ là các điểm của $M_{r - 1}$. *Gợi ý:* những vectơ nào tiếp xúc với $M_r$ tại $B \in M_{r - 1}$?
:::

::: exercise exr:aset-growth {level=4 source=demailly2012}
Cho $1 \le d < n$, và viết $z = (z', z'')$ với $z' \in \mathbb{C}^d$. Cho $A \ne \emptyset$ là một tập giải tích trong $\mathbb{C}^n$ có số chiều thuần $d$ với
$$ |z''| \le C(1 + |z'|)^N \text{ với mọi } z \in A $$
và các hằng số $C$ và $N$. Chỉ ra rằng $A$ là tập các không điểm chung của hữu hạn đa thức. Dùng các bước sau.

1. Phép chiếu $A \to \mathbb{C}^d$ là một ánh xạ hữu hạn, và là toàn ánh.
2. Với mỗi dạng tuyến tính $\ell$ theo $z''$, có một đa thức monic $H_\ell \in \mathcal{O}(\mathbb{C}^d)[t]$ với $H_\ell(z', \ell(z'')) = 0$ trên $A$, có các không điểm trên $z'$ là các giá trị của $\ell$ trên phần của $A$ trên $z'$.
3. Các hệ số của $H_\ell$ là các đa thức.
4. Các hàm $H_\ell(z', \ell(z''))$ không có không điểm chung nào khác.

Những đồ thị $\{(z, g(z))\}$ nào với một hàm nguyên $g : \mathbb{C} \to \mathbb{C}$ là tập không điểm chung của các đa thức?
:::

::: exercise exr:aset-lean {level=2 lean=true}
Cho $K \subseteq \mathbb{C}^n$ compact và liên thông. Giả sử mỗi tọa độ thỏa mãn nguyên lý cực đại trên $K$: nếu $|z_j|$ đạt cực đại trên $K$ tại $x \in K$, thì $z_j$ là hằng trên $K$ ở gần $x$. Chứng minh trong Lean rằng $K$ có nhiều nhất một điểm. Định lý này có thể thay thế những bước nào trong chứng minh của @prop:aset-compact?
:::

## Cùng trao đổi

- **Giảng cho một bạn cùng lớp.** Giải thích vì sao cái ô phức $x^2 = y^2z$ không có “cán”, mặc dù hình thực của nó có cán. Dùng @fig:aset-three và @fig:aset-sheets.
- **Thảo luận.** Một đường cong trong không gian có thể là tập không điểm chung của hai hàm, trong khi iđêan của nó cần ba phần tử sinh. Khi nào thì tập là điều quan trọng trong công việc của bạn, và khi nào thì iđêan là điều quan trọng?
- **Dự án.** Mở rộng chương trình của chương này sang các đường cong $t \mapsto (p_1(t), p_2(t), p_3(t))$ với các đa thức bất kỳ, bằng một kết thức theo $t$. Sau đó tìm các phương trình của đường cong $(t^2, t^3 + t, t^4)$.
