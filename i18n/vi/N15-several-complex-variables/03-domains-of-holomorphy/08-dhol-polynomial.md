---
title: "Tính lồi đa thức"
source: content/N15-several-complex-variables/03-domains-of-holomorphy/08-dhol-polynomial.md
source_hash: "e3ae56a4"
translator: agent
reviewed_by: ""
---

Các đa thức là những hàm chỉnh hình đơn giản nhất. Trong mục này ta chỉ cho phép dùng các đa thức.

::: definition def:dhol-polynomial (Bao đa thức) {lean="none: thư viện không có định nghĩa này"}
Cho $K \subset \mathbb{C}^n$ là tập compact khác rỗng. *Bao đa thức* của $K$ là
$$ \hat K = \Bigl\{ z \in \mathbb{C}^n : \lvert p(z) \rvert \le \max_K \lvert p \rvert \text{ với mọi đa thức } p \Bigr\} . $$ {#eq:dhol-polynomial}
Tập $K$ là một **tập lồi đa thức** nếu $\hat K = K$. Tập rỗng cũng là một tập lồi đa thức.
:::

Bao này không mới: $\hat K = \hat K_{\mathbb{C}^n}$. Các đa thức là hàm nguyên, nên $\hat K_{\mathbb{C}^n} \subseteq \hat K$. Ngược lại, cho $z \in \hat K$ và cho $f$ là một hàm nguyên. Theo @thm:hsev-taylor, các tổng riêng của chuỗi Taylor của $f$ tại 0 hội tụ đều tới $f$ trên tập compact $K \cup \{z\}$. Các tổng riêng này là đa thức, nên qua giới hạn ta được $\lvert f(z) \rvert \le \max_K \lvert f \rvert$. Theo @prop:dhol-hull, $\hat K$ compact và là tập con của bao lồi đóng của $K$. Vậy mỗi tập lồi compact đều lồi đa thức.

## Một biến

Cho $K \subset \mathbb{C}$ là tập compact, và cho $U$ là một thành phần liên thông bị chặn của $\mathbb{C} \setminus K$. Biên của $U$ là tập con của $K$. Theo @cor:cif-maximum-boundary, $\lvert p \rvert \le \max_K \lvert p \rvert$ trên $U$ với mỗi đa thức $p$. Vậy $U \subseteq \hat K$. Như vậy ta đã chứng minh một nửa của một định lý: một tập lồi đa thức trong mặt phẳng có phần bù liên thông. Nửa còn lại cũng đúng, và Mục 6.5 chứng minh nửa đó: nếu $\mathbb{C} \setminus K$ liên thông thì $K$ lồi đa thức. Vậy trong mặt phẳng, tính lồi đa thức là một tính chất của tôpô của $\mathbb{C} \setminus K$.

## Hai đường tròn

Trong $\mathbb{C}^2$, việc phần bù liên thông không quyết định được gì. Ta so sánh hai đường tròn trong @fig:dhol-circles.

::: example ex:dhol-circles (Hai đường tròn trong không gian hai biến)
Đặt
$$ K_1 = \{ (\zeta, 0) : \lvert \zeta \rvert = 1 \} , \qquad K_2 = \{ (\zeta, \bar\zeta) : \lvert \zeta \rvert = 1 \} . $$ {#eq:dhol-circles}

*Bao của $K_1$* là đĩa $\{ (\zeta, 0) : \lvert \zeta \rvert \le 1 \}$. Các đa thức $z$ và $w$ chỉ ra rằng $\lvert z \rvert \le 1$ và $w = 0$ trên bao. Nguyên lý cực đại cho $p(\cdot, 0)$ chỉ ra rằng toàn bộ đĩa thuộc bao.

*Tập $K_2$ là bao của chính nó.* Trên $K_2$ ta có $zw = \zeta \bar\zeta = 1$, nên đa thức $zw - 1$ bằng 0 trên $K_2$ và trên bao. Ta cũng có $\lvert z \rvert \le 1$ và $\lvert w \rvert \le 1$ trên bao. Từ $\lvert z \rvert \lvert w \rvert = 1$ suy ra $\lvert z \rvert = \lvert w \rvert = 1$, và $w = \frac1z = \bar z$. Vậy mỗi điểm của bao đều thuộc $K_2$.
:::

Ánh xạ $(z, w) \mapsto (z, w + \bar z)$ là một song ánh tuyến tính thực của $\mathbb{C}^2$, và ánh xạ này biến $K_1$ thành $K_2$. Vậy đối với một người quan sát thực, hai đường tròn có cùng một vị trí trong $\mathbb{C}^2$, và các phần bù của chúng đồng phôi. Chỉ cấu trúc phức mới cho thấy sự khác biệt. Đường tròn $K_1$ là biên của một đĩa chỉnh hình. Theo ví dụ, không có đĩa chỉnh hình khác hằng nào có biên là tập con của $K_2$. Chính xác hơn: nếu $\varphi \colon \overline\Delta \to \mathbb{C}^2$ liên tục, chỉnh hình trên $\Delta$, và $\varphi(\partial\Delta) \subseteq K_2$, thì $\varphi(\overline\Delta) \subseteq \hat K_2 = K_2$ theo nguyên lý cực đại, và $\varphi$ là ánh xạ hằng, vì thành phần tọa độ thứ nhất của nó có môđun không đổi bằng 1.

::: figure fig:dhol-circles {fig=n15-dhol-circles width=0.95 panels=2}
Hai đường tròn, được vẽ phía trên mặt phẳng $z$. Độ cao là phần thực của $w$. Bên trái: đường tròn $K_1$ và bao của nó, một đĩa phẳng. Bên phải: đường tròn $K_2$. Đây là một đường cong kín với $w = \bar z$, và bao không có thêm điểm nào.
:::

## Một khối đa diện trong một đa đĩa

Quanh mỗi tập compact $K$ với $\hat K_\Omega = K$ có những khối đa diện giải tích nhỏ, theo @cor:dhol-polyhedra. Nếu $K$ lồi đa thức thì chứng minh của hệ quả đó dùng được với các đa thức: với mỗi điểm $p \notin K$, có một đa thức lớn hơn tại $p$ so với trên $K$. Vậy các hàm $f_1, \ldots, f_m$ trong khối đa diện có thể là đa thức. Ý tưởng của Oka là nhìn một tập như vậy từ một không gian có số chiều cao hơn.

::: proposition prop:dhol-oka-map (Khối đa diện là đa tạp con của một đa đĩa) {lean="none: thư viện không có mệnh đề này"}
Cho $P$ là một khối đa diện giải tích trong $\Omega \subseteq \mathbb{C}^n$, cho bởi $f_1, \ldots, f_m \in \mathcal{O}(\Omega)$, và cho $R > 0$ đủ lớn để $\lvert z_j \rvert < R$ với mọi $z \in \overline P$ và mọi $j$. Đặt
$$ \varphi \colon P \to \Delta^{n+m} , \qquad \varphi(z) = \Bigl( \frac{z_1}R, \ldots, \frac{z_n}R, f_1(z), \ldots, f_m(z) \Bigr) . $$ {#eq:dhol-oka-map}
Khi đó $\varphi$ là đơn ánh, và $M = \varphi(P)$ là một tập con đóng của $\Delta^{n+m}$ và là một đa tạp con phức có số chiều $n$. Ánh xạ ngược $M \to P$ là hạn chế của ánh xạ tuyến tính $(u, v) \mapsto Ru$.
:::

::: proof
Với $n$ thành phần tọa độ đầu tiên, $z$ hoàn toàn được xác định. Từ đó có tính đơn ánh và ánh xạ ngược.

*Tập $M$ đóng.* Cho $z_k \in P$ và giả sử $\varphi(z_k) \to (u, v) \in \Delta^{n+m}$. Khi đó $z_k \to z = Ru \in \overline P \subset \Omega$, nên $f(z) = v$ và $\lvert f_j(z) \rvert < 1$ với mọi $j$. Vậy $z$ thuộc tập $N$ ở @eq:dhol-polyhedron. Như trong phần 6 của @prop:dhol-operations, thành phần liên thông của $N$ chứa $z$ cắt $P$, nên $z \in P$ và $(u, v) = \varphi(z) \in M$.

*Tập $M$ là một đa tạp con.* Tập $U = \{ (u, v) \in \Delta^{n+m} : Ru \in P \}$ mở và chứa $M$. Ánh xạ $(u, v) \mapsto (u, v - f(Ru))$ song chỉnh hình từ $U$ lên một tập mở, với ánh xạ ngược $(u, v') \mapsto (u, v' + f(Ru))$. Qua ánh xạ này, ảnh của $M$ là phần của tập mở đó mà trên phần ấy $m$ tọa độ cuối bằng 0. Đây là @def:hsev-submanifold.
:::

Đa đĩa là miền đơn giản nhất mà ta biết. Vậy một bài toán trên $P$ trở thành một bài toán trên $\Delta^{n+m}$, nếu các hàm trên $M$ thác triển được lên đa đĩa. Chương 10 trở lại với ánh xạ này.

::: check chk:dhol-polynomial
1. Bao đa thức của hình vành khăn $1 \le \lvert z \rvert \le 2$ trong $\mathbb{C}$ là gì?
2. Tập $\{ (\zeta, 1) : \lvert \zeta \rvert = 1 \} \subset \mathbb{C}^2$ có lồi đa thức không?
3. Cho $P$ là đĩa $D(0, \frac12)$, được cho trong $\Omega = \mathbb{C}$ bởi $f_1 = 2z$, và cho $R = 1$. Tập $M \subset \Delta^2$ là gì?
:::
