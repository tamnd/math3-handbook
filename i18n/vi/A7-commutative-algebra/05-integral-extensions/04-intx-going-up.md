---
title: "Tính nằm trên và tính đi lên"
source: content/A7-commutative-algebra/05-integral-extensions/04-intx-going-up.md
source_hash: "e6f9dec2"
translator: agent
reviewed_by: ""
---

Cho $A \subseteq B$. Mỗi iđêan nguyên tố $\mathfrak{q}$ của $B$ co về iđêan nguyên tố $\mathfrak{q} \cap A$ của $A$, tức là ảnh của $\mathfrak{q}$ qua ánh xạ $\operatorname{Spec} B \to \operatorname{Spec} A$ của @prop:prsp-functorial. Mục này hỏi những iđêan nguyên tố nào của $A$ là ảnh, và các xích iđêan nguyên tố của hai vành so với nhau ra sao.

::: definition def:intx-lying-over (Tính nằm trên, tính đi lên, tính đi xuống và tính không so sánh được)
Cho $A \subseteq B$. Một iđêan nguyên tố $\mathfrak{q}$ của $B$ nằm trên một iđêan nguyên tố $\mathfrak{p}$ của $A$ khi $\mathfrak{q} \cap A = \mathfrak{p}$. Mở rộng này có

1. **tính nằm trên** khi mọi iđêan nguyên tố của $A$ đều có một iđêan nguyên tố của $B$ nằm trên nó;
2. **tính đi lên** khi với các iđêan nguyên tố $\mathfrak{p} \subseteq \mathfrak{p}'$ của $A$ và $\mathfrak{q}$ nằm trên $\mathfrak{p}$, có một iđêan nguyên tố $\mathfrak{q}' \supseteq \mathfrak{q}$ nằm trên $\mathfrak{p}'$;
3. **tính đi xuống** khi với các iđêan nguyên tố $\mathfrak{p}' \subseteq \mathfrak{p}$ của $A$ và $\mathfrak{q}$ nằm trên $\mathfrak{p}$, có một iđêan nguyên tố $\mathfrak{q}' \subseteq \mathfrak{q}$ nằm trên $\mathfrak{p}'$;
4. **tính không so sánh được** khi hai iđêan nguyên tố $\mathfrak{q} \subseteq \mathfrak{q}'$ của $B$ nằm trên cùng một iđêan nguyên tố của $A$ thì bằng nhau.
:::

::: lean def:intx-lying-over
:::

Các iđêan nguyên tố nằm trên $\mathfrak{p}$ tạo thành thớ của @def:lclz-fibre. Tính nằm trên nói rằng mọi thớ đều khác rỗng, còn tính không so sánh được nói rằng không thớ nào chứa hai iđêan nguyên tố mà cái này nằm trong cái kia (@fig:intx-lying-over). Mở rộng $k[x] \subseteq k[x, 1/x]$ không có iđêan nguyên tố nào nằm trên $(x)$, vì $x$ khả nghịch ở vành trên. Vậy tính nằm trên không đúng, và mở rộng này không nguyên.

::: figure fig:intx-lying-over {fig=a7-intx-lying-over width=0.9}
Tính nằm trên và tính không so sánh được cho $\mathbb{Z} \subseteq \mathbb{Z}[\sqrt{-5}]$. Phổ của $\mathbb{Z}[\sqrt{-5}]$ được vẽ phía trên phổ của $\mathbb{Z}$, và mỗi cột là thớ trên một số nguyên tố, đọc từ $x^2 + 5$ modulo $p$. Không cột nào rỗng, và không có hai điểm nào trong một cột mà điểm này nằm trong điểm kia. Các chấm rỗng nhỏ là các điểm tổng quát $(0)$, còn chấm rỗng lớn là iđêan nguyên tố trơ $(11)$.
:::

## Mở rộng nguyên của miền nguyên

::: proposition prop:intx-field (Trường trong một mở rộng nguyên)
Cho $A \subseteq B$ là một mở rộng nguyên.

1. Nếu $A$ và $B$ là miền nguyên, thì $A$ là một trường đúng khi $B$ là một trường.
2. Cho $\mathfrak{q}$ là một iđêan nguyên tố của $B$ và $\mathfrak{p} = \mathfrak{q} \cap A$. Khi đó $\mathfrak{q}$ tối đại đúng khi $\mathfrak{p}$ tối đại.
:::

::: proof
1. Cho $A$ là một trường và $b \in B$ khác không. Lấy một phương trình @eq:intx-integral-equation cho $b$ có bậc $n$ nhỏ nhất. Nếu $a_n = 0$, thì $b$ nhân với một phương trình bậc $n - 1$ bằng không, và vì $B$ là miền nguyên nên ta được một phương trình ngắn hơn. Vậy $a_n \neq 0$, và
$$ b \cdot (b^{n-1} + a_1 b^{n-2} + \dots + a_{n-1}) = -a_n $$
cho thấy $b$ có nghịch đảo $-a_n^{-1}(b^{n-1} + \dots + a_{n-1}) \in B$. Bây giờ cho $B$ là một trường và $a \in A$ khác không. Khi đó $a^{-1} \in B$ nguyên trên $A$, với $a^{-n} + a_1 a^{-n+1} + \dots + a_n = 0$. Nhân với $a^{n-1}$ ta được $a^{-1} = -(a_1 + a_2 a + \dots + a_n a^{n-1}) \in A$.
2. Ánh xạ $A/\mathfrak{p} \to B/\mathfrak{q}$ là đơn ánh, với hạt nhân $(\mathfrak{q} \cap A)/\mathfrak{p} = 0$. Rút gọn một phương trình phụ thuộc nguyên modulo $\mathfrak{q}$ cho thấy $B/\mathfrak{q}$ nguyên trên $A/\mathfrak{p}$. Cả hai đều là miền nguyên, nên phần 1 áp dụng được: $B/\mathfrak{q}$ là một trường đúng khi $A/\mathfrak{p}$ là một trường.
:::

::: lean prop:intx-field
:::

## Tính nằm trên

::: theorem thm:intx-lying-over (Tính nằm trên)
Cho $A \subseteq B$ là một mở rộng nguyên. Với mọi iđêan nguyên tố $\mathfrak{p}$ của $A$, có một iđêan nguyên tố $\mathfrak{q}$ của $B$ với $\mathfrak{q} \cap A = \mathfrak{p}$.
:::

::: proof
Cho $S = A \setminus \mathfrak{p}$, và đặt $B_{\mathfrak{p}} = S^{-1}B$. Theo nửa đầu của chứng minh @prop:intx-normal-local, $A_{\mathfrak{p}} \subseteq B_{\mathfrak{p}}$ là một mở rộng nguyên. Vành $B_{\mathfrak{p}}$ khác không, vì nó chứa $A_{\mathfrak{p}}$, nên nó có một iđêan tối đại $\mathfrak{n}$. Theo phần 2 của @prop:intx-field, $\mathfrak{n} \cap A_{\mathfrak{p}}$ là một iđêan tối đại của $A_{\mathfrak{p}}$. Vành địa phương này chỉ có một iđêan tối đại là $\mathfrak{p}A_{\mathfrak{p}}$ (@prop:lclz-local), nên $\mathfrak{n} \cap A_{\mathfrak{p}} = \mathfrak{p}A_{\mathfrak{p}}$. Cho $\mathfrak{q}$ là nghịch ảnh của $\mathfrak{n}$ trong $B$, một iđêan nguyên tố của $B$. Hai ánh xạ $A \to B \to B_{\mathfrak{p}}$ và $A \to A_{\mathfrak{p}} \to B_{\mathfrak{p}}$ trùng nhau. Vậy $\mathfrak{q} \cap A$ là nghịch ảnh của $\mathfrak{p}A_{\mathfrak{p}}$ trong $A$, và nghịch ảnh này là $\mathfrak{p}$ theo @thm:lclz-prime-correspondence.
:::

::: lean thm:intx-lying-over
:::

Phép bao hàm $A \subseteq B$ là quan trọng. Ánh xạ $\mathbb{Z} \to \mathbb{Z}/2$ là toàn ánh, nên nó nguyên, nhưng không có iđêan nguyên tố nào của $\mathbb{Z}/2$ nằm trên $(3)$. Với một đồng cấu nguyên $\varphi : A \to B$, định lý áp dụng cho $\varphi(A) \cong A/\ker\varphi$. Vậy ảnh của $\operatorname{Spec} B \to \operatorname{Spec} A$ là tập đóng $V(\ker\varphi)$.

::: proposition prop:intx-incomparability (Tính không so sánh được)
Cho $A \subseteq B$ là một mở rộng nguyên, và cho $\mathfrak{q} \subseteq \mathfrak{q}'$ là các iđêan nguyên tố của $B$ với $\mathfrak{q} \cap A = \mathfrak{q}' \cap A$. Khi đó $\mathfrak{q} = \mathfrak{q}'$.
:::

::: proof
Đặt $\mathfrak{p} = \mathfrak{q} \cap A$. Như trong phần 2 của @prop:intx-field, $A/\mathfrak{p} \subseteq B/\mathfrak{q}$ là một mở rộng nguyên của các miền nguyên. Iđêan nguyên tố $\bar{\mathfrak{q}}' = \mathfrak{q}'/\mathfrak{q}$ của $B/\mathfrak{q}$ giao với $A/\mathfrak{p}$ chỉ tại không, vì một $a \in A$ có lớp nằm trong $\bar{\mathfrak{q}}'$ thì nằm trong $\mathfrak{q}' \cap A = \mathfrak{p}$. Giả sử $\bar{\mathfrak{q}}'$ có một phần tử khác không $b$, và lấy một phương trình @eq:intx-integral-equation cho $b$ trên $A/\mathfrak{p}$ có bậc nhỏ nhất. Như trong chứng minh @prop:intx-field, $a_n \neq 0$. Nhưng $a_n = -b(b^{n-1} + \dots + a_{n-1})$ nằm trong $\bar{\mathfrak{q}}' \cap (A/\mathfrak{p}) = 0$, mâu thuẫn. Vậy $\bar{\mathfrak{q}}' = 0$ và $\mathfrak{q}' = \mathfrak{q}$.
:::

::: lean prop:intx-incomparability
:::

## Tính đi lên

::: theorem thm:intx-going-up (Tính đi lên)
Cho $A \subseteq B$ là một mở rộng nguyên. Cho $\mathfrak{p} \subseteq \mathfrak{p}'$ là các iđêan nguyên tố của $A$ và $\mathfrak{q}$ là một iđêan nguyên tố của $B$ nằm trên $\mathfrak{p}$. Khi đó có một iđêan nguyên tố $\mathfrak{q}' \supseteq \mathfrak{q}$ của $B$ nằm trên $\mathfrak{p}'$.
:::

::: proof
Như trong phần 2 của @prop:intx-field, $A/\mathfrak{p} \subseteq B/\mathfrak{q}$ là một mở rộng nguyên. Theo @thm:intx-lying-over, nó có một iđêan nguyên tố $\bar{\mathfrak{q}}'$ nằm trên iđêan nguyên tố $\mathfrak{p}'/\mathfrak{p}$. Nghịch ảnh $\mathfrak{q}'$ của nó trong $B$ là một iđêan nguyên tố chứa $\mathfrak{q}$. Một $a \in A$ nằm trong $\mathfrak{q}'$ đúng khi lớp của nó nằm trong $\bar{\mathfrak{q}}' \cap (A/\mathfrak{p}) = \mathfrak{p}'/\mathfrak{p}$, tức là khi $a \in \mathfrak{p}'$.
:::

::: lean thm:intx-going-up
:::

Lặp lại định lý này sẽ nâng cả một xích lên, từng bước một (@fig:intx-going-up). Trong $\mathbb{Z}[x] \subseteq \mathbb{Z}[i][x]$, một mở rộng nguyên vì $i$ là nghiệm của $T^2 + 1$, xích $(0) \subset (x) \subset (x, 5)$ được nâng thành $(0) \subset (x) \subset (x, 2 + i)$. Thật vậy, $\mathbb{Z}[i][x]/(x, 2 + i) \cong \mathbb{Z}[i]/(2 + i) \cong \mathbb{F}_5$, nên $(x, 2 + i)$ co về hạt nhân $(x, 5)$ của $\mathbb{Z}[x] \to \mathbb{F}_5$. Iđêan nguyên tố $(x, 2 - i)$ là một cách nâng thứ hai của bước trên cùng.

::: figure fig:intx-going-up {fig=a7-intx-going-up width=0.8}
Tính đi lên trong $\mathbb{Z}[x] \subseteq \mathbb{Z}[i][x]$. Xích $(0) \subset (x) \subset (x, 5)$ của $\mathbb{Z}[x]$ nằm bên trái, xích được nâng nằm bên phải. Mỗi bước xuất phát từ iđêan nguyên tố đã chọn và đi lên. Bước trên cùng có hai lựa chọn, $(x, 2 + i)$ và $(x, 2 - i)$.
:::

::: corollary cor:intx-dimension (Mở rộng nguyên bảo toàn số chiều)
Cho $A \subseteq B$ là một mở rộng nguyên với $A \neq 0$. Khi đó $\dim B = \dim A$.
:::

::: proof
Cho $\mathfrak{q}_0 \subsetneq \dots \subsetneq \mathfrak{q}_n$ là một xích iđêan nguyên tố của $B$, theo nghĩa của @def:prsp-chain. Các iđêan nguyên tố $\mathfrak{q}_i \cap A$ tạo thành một xích của $A$, và theo @prop:intx-incomparability, hai iđêan kề nhau không bao giờ co về cùng một iđêan. Vậy $\dim A \ge n$. Ngược lại, cho $\mathfrak{p}_0 \subsetneq \dots \subsetneq \mathfrak{p}_n$ là một xích của $A$. @thm:intx-lying-over cho $\mathfrak{q}_0$ nằm trên $\mathfrak{p}_0$, và @thm:intx-going-up cho $\mathfrak{q}_0 \subseteq \mathfrak{q}_1 \subseteq \dots \subseteq \mathfrak{q}_n$ với $\mathfrak{q}_i$ nằm trên $\mathfrak{p}_i$. Các iđêan nguyên tố này phân biệt, vì các iđêan mà chúng co về là phân biệt. Vậy $\dim B \ge n$. Lấy cận trên đúng trong @def:prsp-krull-dimension ta được $\dim B = \dim A$.
:::

::: lean cor:intx-dimension
:::

Chẳng hạn, $\dim \mathbb{Z}[\omega] = \dim \mathbb{Z} = 1$, và $\dim k[x, y]/(y^2 - x^3) = \dim k[x] = 1$, vì vành của điểm lùi là một đại số hữu hạn trên $k[x]$ với cơ sở $1, y$.

::: check chk:intx-going-up
1. Tìm mọi iđêan nguyên tố của $\mathbb{Z}[\sqrt{-5}]$ nằm trên $(2)$, và kiểm tra tính không so sánh được cho chúng.
2. Tìm hai iđêan nguyên tố của $k[x, y]/(y^2 - x)$ nằm trên $(x - 1)$ trong $k[x]$, với $k$ có đặc số khác $2$.
3. Vì sao @cor:intx-dimension không đúng cho $\mathbb{Z} \subseteq \mathbb{Q}$?
:::
