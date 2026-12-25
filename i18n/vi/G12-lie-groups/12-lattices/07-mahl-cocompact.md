---
title: "Dạng toàn phương và các thương compact"
source: content/G12-lie-groups/12-lattices/07-mahl-cocompact.md
source_hash: "ce4aa8b7"
translator: agent
reviewed_by: ""
---

Dàn $SL(n, \mathbb{Z})$ không đối compact. Số học cũng cho các dàn đối compact, và tiêu chuẩn Mahler cho thấy tính compact trong vài dòng. Dữ kiện đầu vào là một phương trình vô nghiệm.

::: lemma lem:mahl-no-zero (Một phương trình vô nghiệm)
Nếu $x, y, z$ là các số nguyên với $x^2 + y^2 = 3z^2$ thì $x = y = z = 0$.
:::

::: proof
Giả sử có một nghiệm khác $(0, 0, 0)$, và lấy một nghiệm có $\max(|x|, |y|, |z|)$ nhỏ nhất có thể. Một số chính phương có số dư $0$ hoặc $1$ khi chia cho $3$. Vậy $3 \mid x^2 + y^2$ chỉ có thể xảy ra nếu $3 \mid x$ và $3 \mid y$. Khi đó $9 \mid 3z^2$, nên $3 \mid z$. Bây giờ $(x/3, y/3, z/3)$ là một nghiệm nhỏ hơn, và đây là một mâu thuẫn.
:::

::: lean lem:mahl-no-zero
:::

Cho $Q$ là một dạng toàn phương theo $n$ biến có hệ số nguyên, và cho
$$ H = \{ h \in SL(n, \mathbb{R}) : Q(hx) = Q(x) \text{ với mọi } x \} . $$ {#eq:mahl-form-group}
Đây là một nhóm con đóng, nên nó là một nhóm Lie (@thm:gsub-closed-subgroup). Nó tác động lên $X_n$, và nhóm con ổn định của $\mathbb{Z}^n$ là $H_{\mathbb{Z}} = H \cap SL(n, \mathbb{Z})$, tức là các *điểm nguyên* của $H$. Nếu $Q$ không xác định dấu và không suy biến thì hầu hết các quỹ đạo của $H$ trong $X_n$ là phức tạp, nhưng quỹ đạo này thì không.

::: lemma lem:mahl-closed-orbit (Một quỹ đạo đóng) {lean="none: not in Mathlib"}
Quỹ đạo $H\mathbb{Z}^n = \{ h\mathbb{Z}^n : h \in H \}$ là một tập con đóng của $X_n$.
:::

::: proof
Cho $h_k \in H$ với $h_k\mathbb{Z}^n \to g\mathbb{Z}^n$ trong $X_n$. Khi đó có các $\gamma_k \in SL(n, \mathbb{Z})$ với $h_k\gamma_k \to g$. Vì $Q \circ h_k = Q$,
$$ Q \circ \gamma_k = Q \circ (h_k\gamma_k) \to Q \circ g . $$ {#eq:mahl-integral-forms}
Các dạng $Q \circ \gamma_k$ có hệ số nguyên. Một dãy số nguyên hội tụ là hằng số từ một lúc nào đó, nên $Q \circ \gamma_k = Q \circ g$ với một $k$ nào đó. Cho $h = g\gamma_k^{-1}$. Khi đó $\det h = 1$ và $Q \circ h = Q$, nên $h \in H$ và $g\mathbb{Z}^n = h\mathbb{Z}^n$ nằm trong quỹ đạo.
:::

::: theorem thm:mahl-anisotropic (Dạng không có không điểm sinh ra dàn đối compact) {lean="none: not in Mathlib"}
Cho $Q$ là một dạng toàn phương có hệ số nguyên và $Q(v) \ne 0$ với mọi $v \in \mathbb{Z}^n$ mà $v \ne 0$. Khi đó $H/H_{\mathbb{Z}}$ compact, và $H_{\mathbb{Z}}$ là một dàn đối compact trong $H$.
:::

::: proof
Có một số $C > 0$ sao cho $|Q(w)| \le C|w|^2$ với mọi $w \in \mathbb{R}^n$. Cho $h \in H$ và $v \in \mathbb{Z}^n \setminus \{0\}$. Số nguyên $Q(v)$ khác $0$, nên
$$ 1 \le |Q(v)| = |Q(hv)| \le C|hv|^2 . $$ {#eq:mahl-gap}
Do đó $\ell(h\mathbb{Z}^n) \ge C^{-1/2}$ trên cả quỹ đạo. Theo @thm:mahl-mahler, quỹ đạo có bao đóng compact. Nó đóng theo @lem:mahl-closed-orbit, nên nó compact. Theo phần 2 của @prop:gsub-orbit, ánh xạ $hH_{\mathbb{Z}} \mapsto h\mathbb{Z}^n$ là một phép đồng phôi từ $H/H_{\mathbb{Z}}$ đến quỹ đạo. Vậy $H/H_{\mathbb{Z}}$ compact. Theo @exr:mahl-cocompact, nhóm con rời rạc $H_{\mathbb{Z}}$ là một dàn trong $H$.
:::

::: example ex:mahl-anisotropic (Dạng $x^2 + y^2 - 3z^2$)
Theo @lem:mahl-no-zero, định lý áp dụng được cho $Q = x^2 + y^2 - 3z^2$. Ta có thể lấy $C = 3$, nên mọi dàn $h\mathbb{Z}^3$ có $\ell \ge 1/\sqrt3$. Nhóm $H = SO(Q)$ liên hợp với $SO(2, 1)$ và không compact, nhưng $H/H_{\mathbb{Z}}$ compact.

Ta có thể nhìn thấy thương này. Các đường thẳng qua $0$ mà trên đó $Q$ âm là các điểm $(x, y, 1)$ với $x^2 + y^2 < 3$. Hình tròn này là một mô hình của mặt phẳng hyperbolic, và $H$ tác động lên nó bằng các phép đẳng cự. Với một vectơ $e$ mà $Q(e) > 0$, phép phản xạ
$$ s_e(v) = v - \frac{2B(v, e)}{Q(e)}e , \qquad B(v, w) = v_1w_1 + v_2w_2 - 3v_3w_3 , $$ {#eq:mahl-reflection}
bảo toàn $Q$, và $-s_e$ nằm trong $H$. Với $e = (1, -1, 0)$, $(0, 1, 0)$ và $(3, 0, 1)$, ma trận của $s_e$ có các phần tử nguyên. Ba gương là các đường thẳng $x = y$, $y = 0$ và $x = 1$ trong hình tròn. Chúng giới hạn một tam giác có các góc $\frac\pi4$, $\frac\pi6$ và $\frac\pi2$ (@fig:mahl-anisotropic). Các ảnh của nó dưới $H_{\mathbb{Z}}$ phủ hình tròn mà không chồng lên nhau, và giờ ta chứng minh điều này. Tam giác ở cách xa biên của hình tròn, và đây là tính compact của định lý.

Cho $o = (0, 0, 1)$, và cho $V$ là tập các vectơ $\pm ho$ với $h \in H_{\mathbb{Z}}$ có tọa độ cuối dương. Với $p = (x, y, 1)$ trong hình tròn và $v = (a, b, c)$ trong $V$, ta có $-B(p, v) = 3c - ax - by$. Vì $a^2 + b^2 = 3c^2 - 3$ và $x^2 + y^2 < 3$, số này dương, và chỉ có hữu hạn $v \in V$ cho một giá trị nằm dưới một cận cho trước. Vậy có một $v \in V$ cho giá trị nhỏ nhất.

*Các ảnh phủ hình tròn.* Một phần tử của $H_{\mathbb{Z}}$ đưa $v$ này đến $\pm o$. Vậy ta có thể lấy $p$ trong quỹ đạo của nó sao cho $o$ cho giá trị nhỏ nhất, tức là $3$. Các phép đối xứng của hình vuông có các đỉnh $(\pm1, \pm1)$ giữ cố định $o$ và giữ bất biến $V$, nên ta cũng có thể lấy $0 \le y \le x$. Vectơ $s_e(o) = (3, 0, 2)$ với $e = (3, 0, 1)$ nằm trong $V$. Do đó $6 - 3x \ge 3$, nên $x \le 1$, và $p$ nằm trong tam giác.

*Các ảnh không chồng lên nhau.* Cho $v = (a, b, c) \in V$ với $v \ne o$. Khi đó $c \ge 2$ và $|a| + |b| \le 3c - 3$. Với $c \ge 5$, điều này suy ra từ $(|a| + |b|)^2 \le 2(a^2 + b^2) = 6(c^2 - 1) \le 9(c - 1)^2$. Với $c = 2$ và $c = 4$, tổng $a^2 + b^2$ là $9 = 3^2 + 0^2$ và $45 = 6^2 + 3^2$, không có cách viết nào khác thành hai số chính phương, và với $c = 3$ nó là $24$, không phải là tổng của hai số chính phương. Với $p$ bên trong tam giác, ta có $0 < y < x < 1$, nên $ax + by < |a| + |b| \le 3c - 3$. Do đó $o$ là vectơ duy nhất của $V$ có giá trị nhỏ nhất $3$. Nếu $h \in H_{\mathbb{Z}}$ đưa $p$ đến một điểm khác bên trong tam giác thì $ho = \pm o$. Vậy $h$ tác động lên hình tròn như một phép đối xứng của hình vuông, và chỉ phép đồng nhất đưa một điểm có $0 < y < x$ đến một điểm như vậy.
:::

::: figure fig:mahl-anisotropic {fig=g12-mahl-anisotropic width=0.62}
Hình tròn $x^2 + y^2 < 3$ như một mô hình của mặt phẳng hyperbolic, với các ảnh của một tam giác dưới các điểm nguyên của $SO(Q)$, $Q = x^2 + y^2 - 3z^2$. Trong mô hình này, các gương là các đường thẳng. Tam giác đậm có các đỉnh $(0, 0)$, $(1, 0)$ và $(1, 1)$.
:::

Hãy so sánh điều này với $\mathcal{F}$, miền có một điểm nhọn. Với dạng $x^2 + y^2 - z^2$, định lý không nói gì, vì $3^2 + 4^2 = 5^2$. Trong trường hợp đó, các điểm nguyên là một dàn không đối compact, và các bộ ba số nguyên $(x, y, z) \ne (0, 0, 0)$ với $x^2 + y^2 = z^2$ là các hướng của các điểm nhọn của nó.

Định lý là một trường hợp riêng của một kết quả tổng quát. Cho $G$ là một nhóm nửa đơn gồm các ma trận, được định nghĩa bởi các đa thức có hệ số hữu tỉ. Khi đó nhóm $G_{\mathbb{Z}}$ gồm các ma trận của nó có phần tử nguyên và nghịch đảo nguyên là một dàn trong $G_{\mathbb{R}}$ [@borelharishchandra1962]. Nó đối compact khi và chỉ khi mọi ma trận hữu tỉ trong $G$ là nửa đơn, tức là chéo hóa được trên $\mathbb{C}$. Godement đã phỏng đoán *tiêu chuẩn compact* này, và có hai chứng minh, trong [@borelharishchandra1962] và [@mostowtamagawa1962]. Với $SO(Q)$, điều kiện nói rằng $Q$ không có không điểm hữu tỉ nào ngoài $0$, nếu $n \ge 3$.

::: check chk:mahl-cocompact
1. Kiểm tra rằng $s_e$ có các phần tử nguyên với $e = (3, 0, 1)$.
2. Chứng minh của @lem:mahl-closed-orbit dùng việc các hệ số của $Q$ là số nguyên ở chỗ nào? Bổ đề có đúng với $Q = x^2 - \sqrt2y^2$ theo cùng chứng minh đó không?
3. @thm:mahl-anisotropic nói gì với $Q = x_1^2 + \dots + x_n^2$?
:::
