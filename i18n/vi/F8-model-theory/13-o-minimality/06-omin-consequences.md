---
title: "Phân tích ô cho ta điều gì"
source: content/F8-model-theory/13-o-minimality/06-omin-consequences.md
source_hash: "da3c1256"
translator: agent
reviewed_by: ""
---

Mục này đếm các mảnh của một tập định nghĩa được, tìm một cận chung cho cả một họ, và chuyển sang các cấu trúc khác.

## Các thành phần liên thông

::: corollary cor:omin-components (Các thành phần liên thông)
Cho $X \subseteq M^n$ là một tập định nghĩa được và khác rỗng. Khi đó $X$ là hợp rời nhau của hữu hạn tập định nghĩa được $X_1, \dots, X_r$, khác rỗng, liên thông định nghĩa được và vừa mở vừa đóng trong $X$. Mỗi tập con liên thông định nghĩa được của $X$ là tập con của một trong các tập này, nên các tập này là duy nhất.
:::

::: proof
Viết $X$ thành hợp rời nhau của các ô $C_1, \dots, C_k$. Với mỗi $i$, gọi $P_i$ là hợp của tất cả các tập $Q$ thỏa mãn $C_i \subseteq Q \subseteq X$ mà vừa là liên thông định nghĩa được, vừa là hợp của một số ô trong các ô này. Theo @lem:omin-open-cell, tập $C_i$ là một trong các tập $Q$ ấy, và theo @lem:omin-connected, $P_i$ cũng là một tập như vậy. Nếu $P_i \cap P_j \neq \emptyset$, thì $P_i \cup P_j$ là liên thông định nghĩa được, nên $P_i = P_j$. Gọi $X_1, \dots, X_r$ là các tập khác nhau trong số các $P_i$.

Ta chỉ ra rằng $P_i$ đóng trong $X$. Cho $a \in X$ là một điểm thuộc bao đóng của $P_i$, và gọi $C_j$ là ô thỏa mãn $a \in C_j$. Khi đó $P_i \cup \{a\}$ là liên thông định nghĩa được, và $P_i \cup C_j$ cũng vậy, vì cả hai tập $P_i \cup \{a\}$ và $C_j$ đều chứa $a$. Do đó $C_j \subseteq P_i$. Vậy mọi $X_l$ đều đóng trong $X$. Phần bù của $X_l$ trong $X$ là một hợp hữu hạn của các tập đóng, nên $X_l$ mở trong $X$.

Nếu $Y \subseteq X$ là liên thông định nghĩa được và gặp $X_l$, thì $Y \cap X_l$ vừa mở vừa đóng trong $Y$, nên $Y \subseteq X_l$.
:::

Các tập $X_1, \dots, X_r$ là các *thành phần liên thông định nghĩa được* của $X$. Đường cong $y^2 = x^3 - x$ trong $\mathbb{R}^2$ có hai thành phần như vậy, một hình trái xoan trên $[-1, 0]$ và một nhánh trên $[1, \infty)$. Hypebol $xy = 1$ cũng có hai.

## Một cận cho cả một họ

::: corollary cor:omin-uniform (Các cận đều)
Cho $Z \subseteq M^{m+n}$ là một tập định nghĩa được, và cho $\mathcal{D}$ là một phép phân tích của $M^{m+n}$ tương thích với $Z$. Với mỗi $x \in M^m$, các tập khác rỗng trong số các thớ $C_x$ với $C \in \mathcal{D}$ tạo thành một phép phân tích của $M^n$ tương thích với $Z_x$.

Vậy có một số $N$ sao cho với mỗi $x \in M^m$, tập $Z_x$ là hợp của nhiều nhất $N$ ô và có nhiều nhất $N$ thành phần liên thông định nghĩa được. Với $n = 1$, mỗi $Z_x$ là hợp của nhiều nhất $N$ điểm và khoảng.
:::

::: proof
Ta dùng quy nạp theo $n$. Với $n = 0$, điểm $x$ thuộc đúng một ô của $M^m$, và $M^0$ là phép phân tích. Với $n \geq 1$, các ô của $\mathcal{D}$ nằm trên các ô $C$ của một phép phân tích của $M^{m+n-1}$. Theo giả thiết quy nạp, các tập khác rỗng $C_x$ tạo thành một phép phân tích của $M^{n-1}$. Nếu $f_1 < \dots < f_k$ là các hàm trên $C$, thì các hàm $f_i(x, \cdot)$ trên $C_x$ định nghĩa được, liên tục và có cùng thứ tự. Các thớ trên $x$ của các đồ thị và các dải của các $f_i$ là các đồ thị và các dải của các $f_i(x, \cdot)$. Vậy ta có một phép phân tích của $M^n$. Gọi $N$ là số các ô trong $\mathcal{D}$ là tập con của $Z$. Mỗi ô là liên thông định nghĩa được, nên nó là tập con của một thành phần.
:::

@fig:omin-fibers cho thấy một họ các tập hữu hạn. Tập $Z_x$ gồm các nghiệm thực của $y^3 - 3y - x$.

::: figure fig:omin-fibers {fig=f8-omin-fibers width=0.75}
Đường cong $x = y^3 - 3y$ xem như một họ các tập hữu hạn trên trục thứ nhất. Số điểm trong thớ lần lượt là $1$, $2$, $3$, $2$, $1$ trên năm ô $(-\infty, -2)$, $\{-2\}$, $(-2, 2)$, $\{2\}$, $(2, \infty)$. Hình vẽ bỏ qua các dải nằm giữa các cung; các dải này cũng là các ô.
:::

Theo @lem:omin-finiteness, một họ định nghĩa được không thể chứa các tập hữu hạn có mọi cỡ. Trong cấu trúc $(\mathbb{Z}, <)$, là một cấu trúc không trù mật, họ các tập $\{z : a < z < b\}$ lại chứa các tập hữu hạn có mọi cỡ.

## Các cấu trúc thỏa mãn cùng các câu

Định nghĩa của tính o-cực tiểu nói về các tập với tham số lấy từ một cấu trúc. Hai cấu trúc thỏa mãn cùng các câu có các tham số khác nhau. Cận đều giúp ta vượt qua chỗ khác nhau này.

::: corollary cor:omin-elementary (Tính o-cực tiểu là một tính chất của lý thuyết)
Cho $\mathfrak{M}$ là o-cực tiểu, và cho $\mathfrak{N}$ là một cấu trúc của cùng ngôn ngữ thỏa mãn $\mathfrak{N} \equiv \mathfrak{M}$. Khi đó $\mathfrak{N}$ là o-cực tiểu.
:::

::: proof
Thứ tự của $\mathfrak{N}$ là trù mật và không có điểm đầu mút, vì có các câu nói điều này. Cho $\varphi(x, y)$ là một công thức không có tham số, trong đó $x$ là một bộ gồm $m$ biến và $y$ là một biến. Theo @cor:omin-uniform, có $K \geq 1$ sao cho với mỗi $a \in M^m$, tập $\varphi(\mathfrak{M}, a) = \{y : \mathfrak{M} \models \varphi(a, y)\}$ là hợp của nhiều nhất $K$ điểm và khoảng. Tổng cộng, chúng có nhiều nhất $2K$ điểm và đầu mút trong $M$. Vậy điều sau đây đúng trong $\mathfrak{M}$.

Với mọi $x$, có $z_1, \dots, z_{2K}$ sao cho với mọi $y$ và $y'$ khác mọi $z_i$ và thỏa mãn $y < z_i \leftrightarrow y' < z_i$ với mọi $i$, ta có $\varphi(x, y) \leftrightarrow \varphi(x, y')$.

Đây là một câu, nên nó đúng trong $\mathfrak{N}$. Cho $b \in N^m$, và lấy $z_1, \dots, z_{2K} \in N$ ứng với $x = b$. Các điểm này cắt $N$ thành hữu hạn khoảng, và mỗi khoảng là tập con của $\varphi(\mathfrak{N}, b)$ hoặc không gặp tập ấy. Vậy $\varphi(\mathfrak{N}, b)$ là một hợp hữu hạn của các điểm và các khoảng.
:::

Một lý thuyết đầy đủ có một thứ tự trù mật được gọi là o-cực tiểu nếu một mô hình của nó, và do đó mọi mô hình của nó, là o-cực tiểu. Các lý thuyết $\operatorname{DLO}$, $\operatorname{DOAG}$ và $\operatorname{RCF}$ là các ví dụ. Với ba lý thuyết này, ta đã biết từ trước rằng mọi mô hình là o-cực tiểu, nhờ phép khử lượng từ. Với trường số thực có thêm hàm mũ, ta cần đến hệ quả này: tính o-cực tiểu được chứng minh cho các số thực, rồi truyền sang mọi cấu trúc thỏa mãn cùng các câu.

::: example ex:omin-nonstandard (Một trường có các phần tử vô hạn)
Cho $R$ là một trường đóng thực chứa $\mathbb{R}$ và chứa một phần tử lớn hơn mọi số thực. Tập $\mathbb{R} \subseteq R$ bị chặn trên và không có cận trên nhỏ nhất: nếu $s$ là một cận trên, thì $s - 1$ cũng vậy. Theo @prop:omin-supremum, tập $\mathbb{R}$ không định nghĩa được trong $R$. Tập tất cả các $x \in R$ nhỏ hơn một số thực nào đó cũng không có cận trên nhỏ nhất. Tập này vừa mở vừa đóng trong $R$. Vậy $R$ là liên thông định nghĩa được, nhưng không liên thông.
:::

::: check chk:omin-consequences

1. Phần bù của đường tròn đơn vị trong $\mathbb{R}^2$ có bao nhiêu thành phần liên thông định nghĩa được?
2. Với $c \in \mathbb{R}$, gọi $Z_c$ là tập tất cả các $y$ thỏa mãn $y^4 - 2y^2 = c$. Tìm số điểm lớn nhất trong một tập $Z_c$, và mọi số điểm có thể xuất hiện.
3. Trong chứng minh của @cor:omin-elementary, vì sao việc mỗi tập $\varphi(\mathfrak{M}, a)$ là một hợp hữu hạn của các điểm và các khoảng vẫn chưa đủ?
:::
