---
title: Đổi tham số
source: content/G3-curves-and-surfaces/03-regular-surfaces/03-rsf-change-of-parameters.md
source_hash: "742e7951"
translator: agent
reviewed_by: ""
---

Một điểm của một mặt nằm trong nhiều lân cận tọa độ. Một hàm trên mặt phải trơn hay không trơn bất kể ta dùng bản đồ nào để nhìn nó. Điều này đòi hỏi phép chuyển từ một bản đồ sang bản đồ khác là trơn. Nghịch đảo $\mathbf{x}^{-1}$ của một bản đồ chỉ được xác định trên một mảnh của $S$, nên quy tắc dây chuyền của N2 không áp dụng trực tiếp cho nó. Mẹo là mở rộng $\mathbf{x}^{-1}$ thành một ánh xạ trơn trên một tập mở của $\mathbb{R}^3$.

## Một mở rộng trơn của nghịch đảo

::: lemma lem:rsf-smooth-inverse (Nghịch đảo của một bản đồ mở rộng được)
Cho $\mathbf{x} \colon U \to S$ là một tham số hóa của một mặt chính quy $S$, cho $\mathbf{q} \in U$ và $\mathbf{p} = \mathbf{x}(\mathbf{q})$. Khi đó có một tập mở $W$ của $\mathbb{R}^3$ với $\mathbf{p} \in W$ và $W \cap S \subseteq \mathbf{x}(U)$, và một ánh xạ trơn $\mathbf{G} \colon W \to \mathbb{R}^2$, sao cho $\mathbf{G} = \mathbf{x}^{-1}$ trên $W \cap S$.
:::

::: proof
Cho $\mathbf{n} = \mathbf{x}_u(\mathbf{q}) \times \mathbf{x}_v(\mathbf{q})$, một vectơ cố định, và định nghĩa
$$ \mathbf{F}(u, v, t) = \mathbf{x}(u, v) + t\,\mathbf{n} , \qquad (u, v) \in U , \ t \in \mathbb{R} . $$
Ánh xạ $\mathbf{F}$ trơn, và các cột của ma trận Jacobi của nó tại $(\mathbf{q}, 0)$ là $\mathbf{x}_u(\mathbf{q})$, $\mathbf{x}_v(\mathbf{q})$ và $\mathbf{n}$. Hai cột đầu độc lập, còn cột thứ ba trực giao với cả hai và khác $\mathbf{0}$, nên ma trận khả nghịch. Theo định lý hàm ngược, có một tập mở $U_1 \subseteq U$ với $\mathbf{q} \in U_1$, một $\varepsilon > 0$ và một tập mở $W_1 \ni \mathbf{p}$ sao cho $\mathbf{F}$ là một vi phôi từ $U_1 \times (-\varepsilon, \varepsilon)$ lên $W_1$.

Theo điều kiện 2, $\mathbf{x}(U_1)$ mở trong $S$, nên $\mathbf{x}(U_1) = W_2 \cap S$ với một tập mở $W_2$. Đặt $W = W_1 \cap W_2$ và cho $\mathbf{G}$ là hai tọa độ đầu của $\mathbf{F}^{-1}$ trên $W$. Nó trơn. Một điểm $\mathbf{p}' \in W \cap S$ nằm trong $\mathbf{x}(U_1)$, nên $\mathbf{p}' = \mathbf{x}(\mathbf{q}')$ với $\mathbf{q}' \in U_1$. Khi đó $\mathbf{F}(\mathbf{q}', 0) = \mathbf{p}'$ với $(\mathbf{q}', 0)$ trong miền của vi phôi, nên $\mathbf{F}^{-1}(\mathbf{p}') = (\mathbf{q}', 0)$ và $\mathbf{G}(\mathbf{p}') = \mathbf{q}' = \mathbf{x}^{-1}(\mathbf{p}')$.
:::

Chứng minh dùng điều kiện 2 ở một chỗ: để biết rằng các điểm của $S$ gần $\mathbf{p}$ đến từ các tham số gần $\mathbf{q}$. Với mặt trụ trên đường hình số tám của @sec:rsf-definition, điều này sai, và bổ đề cũng sai.

## Phép đổi tham số là trơn

::: theorem thm:rsf-change-of-parameters (Đổi tham số)
Cho $\mathbf{x} \colon U \to S$ và $\mathbf{y} \colon V \to S$ là các tham số hóa của một mặt chính quy $S$ với $O = \mathbf{x}(U) \cap \mathbf{y}(V)$ khác rỗng. Khi đó [phép đổi tham số]{.idx}
$$ \mathbf{h} = \mathbf{x}^{-1} \circ \mathbf{y} \colon \mathbf{y}^{-1}(O) \to \mathbf{x}^{-1}(O) $$
là một [[diffeomorphism|vi phôi]] giữa các tập mở của $\mathbb{R}^2$.
:::

::: proof
Tập $O$ mở trong $S$, và $\mathbf{y}$ và $\mathbf{x}$ liên tục, nên $\mathbf{y}^{-1}(O)$ và $\mathbf{x}^{-1}(O)$ mở trong $\mathbb{R}^2$. Ánh xạ $\mathbf{h}$ là một song ánh với nghịch đảo $\mathbf{y}^{-1} \circ \mathbf{x}$. Cho $\mathbf{r} \in \mathbf{y}^{-1}(O)$ và $\mathbf{p} = \mathbf{y}(\mathbf{r})$. Lấy $W$ và $\mathbf{G}$ của @lem:rsf-smooth-inverse cho $\mathbf{x}$ tại $\mathbf{x}^{-1}(\mathbf{p})$. Vì $\mathbf{y}$ liên tục, $\mathbf{y}(\mathbf{r}') \in W$ với $\mathbf{r}'$ gần $\mathbf{r}$, và khi đó $\mathbf{h}(\mathbf{r}') = \mathbf{G}(\mathbf{y}(\mathbf{r}'))$. Đây là hợp của các ánh xạ trơn, nên $\mathbf{h}$ trơn gần $\mathbf{r}$. Cùng lập luận với $\mathbf{x}$ và $\mathbf{y}$ đổi chỗ cho thấy $\mathbf{h}^{-1}$ trơn.
:::

@fig:rsf-change cho thấy hai bản đồ của mặt cầu và phép đổi tham số giữa các miền của chúng. Vì $\mathbf{y} = \mathbf{x} \circ \mathbf{h}$, quy tắc dây chuyền cho
$$ \mathbf{y}_{\bar u} = \frac{\partial u}{\partial \bar u}\,\mathbf{x}_u + \frac{\partial v}{\partial \bar u}\,\mathbf{x}_v , \qquad \mathbf{y}_{\bar v} = \frac{\partial u}{\partial \bar v}\,\mathbf{x}_u + \frac{\partial v}{\partial \bar v}\,\mathbf{x}_v , \qquad \mathbf{y}_{\bar u} \times \mathbf{y}_{\bar v} = \det(D\mathbf{h})\,\mathbf{x}_u \times \mathbf{x}_v , $$ {#eq:rsf-change-normal}
trong đó $(u, v) = \mathbf{h}(\bar u, \bar v)$, như trong @lem:surf-normal-reparametrization của N2.

::: figure fig:rsf-change {fig=g3-rsf-change width=1.0}
Hai bản đồ chiếu nổi của mặt cầu, từ cực bắc (miền bên trái) và từ cực nam (miền bên phải), và mặt cầu ở giữa chúng. Các đường cong cùng màu có cùng ảnh: đường tròn bán kính $\rho$ bên trái và đường tròn bán kính $1/\rho$ bên phải. Ảnh của hai bản đồ chồng lên nhau trên mặt cầu bỏ đi hai cực. Phép đổi tham số ánh xạ mặt phẳng bỏ đi gốc tọa độ lên chính nó bởi $\mathbf{h}(\bar u, \bar v) = (\bar u, \bar v)/(\bar u^2 + \bar v^2)$.
:::

Cùng bổ đề đó cho thấy điều kiện 2 tự động đúng cho một ánh xạ vào một mặt mà ta đã biết.

::: proposition prop:rsf-injective-regular (Một ánh xạ chính quy đơn ánh vào một mặt là một bản đồ)
Cho $S$ là một mặt chính quy, $U \subseteq \mathbb{R}^2$ mở và $\mathbf{x} \colon U \to \mathbb{R}^3$ trơn, đơn ánh và có $d\mathbf{x}$ đơn ánh khắp nơi. Nếu $\mathbf{x}(U) \subseteq S$ thì $\mathbf{x}(U)$ mở trong $S$ và $\mathbf{x}$ là một tham số hóa của $S$.
:::

::: proof
Cho $\mathbf{q} \in U$ và $\mathbf{p} = \mathbf{x}(\mathbf{q})$. Lấy một bản đồ $\mathbf{y} \colon V \to S$ tại $\mathbf{p}$ và $W$, $\mathbf{G}$ của @lem:rsf-smooth-inverse cho nó. Gần $\mathbf{q}$, ánh xạ $\mathbf{k} = \mathbf{G} \circ \mathbf{x}$ trơn và $\mathbf{y} \circ \mathbf{k} = \mathbf{x}$. Theo quy tắc dây chuyền $d\mathbf{x} = d\mathbf{y} \circ d\mathbf{k}$, và $d\mathbf{x}$ đơn ánh, nên ma trận $2 \times 2$ $D\mathbf{k}(\mathbf{q})$ khả nghịch. Theo định lý hàm ngược, $\mathbf{k}$ ánh xạ một tập mở $U_1 \ni \mathbf{q}$ một cách vi phôi lên một tập mở $V_1$.

Khi đó $\mathbf{x}(U_1) = \mathbf{y}(V_1)$, là tập mở trong $S$ vì $\mathbf{y}$ là một phép đồng phôi lên một tập mở của $S$. Vậy $\mathbf{x}(U)$ là hợp của các tập mở của $S$, và nó mở. Trên $\mathbf{x}(U_1)$, nghịch đảo của $\mathbf{x}$ là $\mathbf{k}^{-1} \circ \mathbf{y}^{-1}$, vì $\mathbf{x}$ đơn ánh. Ánh xạ này liên tục, nên $\mathbf{x}^{-1}$ liên tục gần mỗi điểm.
:::

## Hàm trơn và ánh xạ trơn

::: definition def:rsf-smooth-function (Hàm trơn trên mặt)
Cho $A$ là một tập mở của một mặt chính quy $S$. Một hàm $f \colon A \to \mathbb{R}$ là một **hàm trơn trên mặt** khi với mỗi bản đồ $\mathbf{x} \colon U \to S$, hàm $f \circ \mathbf{x}$ trơn trên tập mở $\mathbf{x}^{-1}(A)$.
:::

::: lean def:rsf-smooth-function
:::

Theo @thm:rsf-change-of-parameters, chỉ cần kiểm tra một bản đồ quanh mỗi điểm: nếu $\mathbf{y}$ là một bản đồ khác thì $f \circ \mathbf{y} = (f \circ \mathbf{x}) \circ \mathbf{h}$ gần điểm đó, là hợp của các ánh xạ trơn. Nếu $f$ là thu hẹp lên $A$ của một hàm trơn $\tilde f$ trên một tập mở của $\mathbb{R}^3$ thì $f \circ \mathbf{x} = \tilde f \circ \mathbf{x}$ trơn. Vậy các hàm tọa độ $x$, $y$, $z$, độ cao và khoảng cách từ một điểm nằm ngoài $S$ là các hàm trơn trên $S$. Ngược lại, @lem:rsf-smooth-inverse cho thấy một hàm trơn $f$ gần mỗi điểm là thu hẹp của hàm trơn $(f \circ \mathbf{x}) \circ \mathbf{G}$.

::: definition def:rsf-smooth-map (Ánh xạ trơn giữa các mặt)
Cho $S_1$ và $S_2$ là các mặt chính quy và $A$ mở trong $S_1$. Một ánh xạ liên tục $\boldsymbol{\varphi} \colon A \to S_2$ là một **ánh xạ trơn giữa các mặt** khi với mỗi bản đồ $\mathbf{x}$ của $S_1$ và mỗi bản đồ $\mathbf{y}$ của $S_2$, ánh xạ $\mathbf{y}^{-1} \circ \boldsymbol{\varphi} \circ \mathbf{x}$ trơn ở nơi nó được xác định. Nó là một **vi phôi giữa các mặt** khi nó là một song ánh từ $A$ lên một tập mở của $S_2$ và nghịch đảo của nó cũng trơn.
:::

::: lean def:rsf-smooth-map
:::

Ánh xạ $\mathbf{y}^{-1} \circ \boldsymbol{\varphi} \circ \mathbf{x}$ là [biểu diễn địa phương]{.idx} của $\boldsymbol{\varphi}$. Nó được xác định trên một tập mở của $\mathbb{R}^2$, vì $\boldsymbol{\varphi}$ liên tục. Một lần nữa, chỉ cần một cặp bản đồ quanh mỗi điểm. Như với hàm, cho $\boldsymbol{\Phi}$ là một ánh xạ trơn từ một tập mở của $\mathbb{R}^3$ vào $\mathbb{R}^3$ ánh xạ $S_1$ vào $S_2$. Thu hẹp của nó lên $S_1$ là trơn, vì gần mỗi điểm $\mathbf{y}^{-1} \circ \boldsymbol{\Phi} \circ \mathbf{x} = \mathbf{G} \circ \boldsymbol{\Phi} \circ \mathbf{x}$.

::: example ex:rsf-diffeomorphisms (Vi phôi giữa các mặt)
Một phép quay $R$ của $\mathbb{R}^3$ ánh xạ $S^2$ lên chính nó, và ánh xạ xuyên tâm đối $\mathbf{p} \mapsto -\mathbf{p}$ cùng mọi phép phản xạ cũng vậy. Tất cả đều là thu hẹp của các ánh xạ tuyến tính có nghịch đảo tuyến tính, nên chúng là các vi phôi của $S^2$. Ánh xạ tuyến tính $(x, y, z) \mapsto (x/a, y/b, z/c)$ ánh xạ ellipsoid của @ex:rsf-quadrics lên $S^2$, với nghịch đảo $(x, y, z) \mapsto (ax, by, cz)$. Vậy ellipsoid và mặt cầu vi phôi với nhau. Bản thân một bản đồ $\mathbf{x} \colon U \to S$ là một vi phôi từ mặt phẳng $U \times \{0\}$ lên $\mathbf{x}(U)$, theo @thm:rsf-change-of-parameters.
:::

::: check chk:rsf-change-of-parameters
1. Tính phép đổi tham số của @fig:rsf-change: chứng tỏ rằng $\pi_{-\mathbf{n}} \circ \pi_{\mathbf{n}}^{-1}(u, v) = (u, v)/(u^2 + v^2)$.
2. Cho $f(x, y, z) = z$ trên $S^2$. Viết $f$ trong bản đồ chiếu nổi, và kiểm tra rằng nó trơn.
3. Vì sao định nghĩa ánh xạ trơn đòi hỏi $\boldsymbol{\varphi}$ liên tục?
:::
