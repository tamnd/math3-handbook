---
title: Một phạm trù tác động lên chính nó
source: content/F14-monoidal-categories/02-coherence/03-mlch-cayley.md
source_hash: "2fa28a71"
translator: agent
reviewed_by: ""
---

Các hàm tử hợp thành không cần dấu ngoặc: $(F \circ G) \circ H$ và $F \circ (G \circ H)$ là cùng một hàm tử. Ta có thể thay các vật của một phạm trù monoidal bằng các hàm tử, sao cho $\otimes$ trở thành phép hợp thành không?

## Định lý Cayley cho các vị nhóm

Cho $M$ là một vị nhóm. Mỗi $a \in M$ cho ánh xạ $L_a \colon M \to M$, $L_a(x) = ax$. Khi đó $L_a \circ L_b = L_{ab}$, và $L_a(1) = a$, nên các phần tử khác nhau cho các ánh xạ khác nhau. Những ánh xạ $f \colon M \to M$ nào có dạng $L_a$? Đó đúng là những ánh xạ thỏa mãn
$$ f(xy) = f(x) \, y \qquad \text{với mọi } x, y \in M . $$ {#eq:mlch-equivariant}
Các ánh xạ $L_a$ thỏa mãn điều này vì $a(xy) = (ax)y$. Ngược lại, đặt $x = 1$ trong @eq:mlch-equivariant. Khi đó $f(y) = f(1) \, y$, nên $f = L_a$ với $a = f(1)$. Vậy $M$ đẳng cấu với vị nhóm các ánh xạ giao hoán với phép nhân từ bên phải. Trong vị nhóm đó, tích là phép hợp thành.

Bây giờ ta làm như thế cho một phạm trù monoidal $\mathcal{C}$. Các ánh xạ $f$ trở thành các hàm tử $F \colon \mathcal{C} \to \mathcal{C}$. Đẳng thức @eq:mlch-equivariant trở thành một đẳng cấu $F(X) \otimes Y \to F(X \otimes Y)$, và đẳng cấu này là một phần của dữ liệu, với các quy tắc riêng.

## Tự hàm tử môđun

::: definition def:mlch-module-endofunctor (Tự hàm tử môđun)
Cho $\mathcal{C}$ là một phạm trù monoidal. Một *tự hàm tử môđun* (module endofunctor) của $\mathcal{C}$ là một cặp $(F, \gamma)$ gồm một hàm tử $F \colon \mathcal{C} \to \mathcal{C}$ và một đẳng cấu tự nhiên $\gamma_{X, Y} \colon F(X) \otimes Y \to F(X \otimes Y)$ sao cho
$$ F(\alpha_{X, Y, Z}) \circ \gamma_{X \otimes Y, Z} \circ (\gamma_{X, Y} \otimes 1_Z) = \gamma_{X, Y \otimes Z} \circ \alpha_{F(X), Y, Z} , $$ {#eq:mlch-module-pentagon}
$$ F(\rho_X) \circ \gamma_{X, I} = \rho_{F(X)} $$ {#eq:mlch-module-unit}
với mọi vật $X$, $Y$ và $Z$. Một cấu xạ $\theta \colon (F, \gamma) \to (F', \gamma')$ là một phép biến đổi tự nhiên $\theta \colon F \Rightarrow F'$ thỏa mãn
$$ \theta_{X \otimes Y} \circ \gamma_{X, Y} = \gamma'_{X, Y} \circ (\theta_X \otimes 1_Y) $$ {#eq:mlch-module-morphism}
với mọi vật $X$ và $Y$. Phạm trù các tự hàm tử môđun là $\mathcal{E}(\mathcal{C})$.
:::

@fig:mlch-module-functor cho thấy hai quy tắc. Quy tắc thứ nhất so sánh hai cách đưa $Y$ và $Z$ vào trong $F$, và nó có năm mũi tên như ngũ giác. Từ "môđun" đến từ đại số: với các môđun phải, mỗi ánh xạ $f$ thỏa mãn $f(xy) = f(x) y$. Hợp thành của hai cấu xạ là một cấu xạ, theo @eq:mlch-module-morphism cho cả hai, nên $\mathcal{E}(\mathcal{C})$ là một phạm trù.

::: figure fig:mlch-module-functor {fig=f14-mlch-module-functor width=0.95}
Hai quy tắc cho $\gamma$, với cách viết $FX$ cho $F(X)$ và $XY$ cho $X \otimes Y$. Bên trái: hai đường đi từ $((FX) Y) Z$ tới $F(X(YZ))$. Đường trên đưa $Y$ rồi $Z$ vào, và dời các dấu ngoặc bên trong $F$. Đường dưới dời các dấu ngoặc trước rồi đưa $YZ$ vào cùng một lúc. Bên phải: đưa vật đơn vị vào rồi bỏ nó bên trong $F$ cũng như bỏ nó ở bên ngoài.
:::

Ví dụ chính là $F = A \otimes -$ với một vật $A$, và $\gamma_{X, Y} = \alpha_{A, X, Y}$. @sec:mlch-strictification kiểm tra các quy tắc.

Phạm trù hàm tử của F6 (@def:fnt-functor-category) bắt đầu từ một phạm trù nhỏ, để các phép biến đổi tự nhiên giữa hai hàm tử lập thành một tập hợp. Ở đây $\mathcal{C}$ có thể lớn. Điều này không gây khó khăn, vì một cấu xạ được xác định bởi chỉ một cấu xạ của $\mathcal{C}$, như một ánh xạ $f$ thỏa mãn @eq:mlch-equivariant được xác định bởi $f(1)$.

::: lemma lem:mlch-value (Giá trị tại vật đơn vị)
Cho $\theta \colon (F, \gamma) \to (F', \gamma')$ là một cấu xạ của $\mathcal{E}(\mathcal{C})$. Khi đó với mỗi vật $Y$
$$ \theta_Y \circ F(\lambda_Y) \circ \gamma_{I, Y} = F'(\lambda_Y) \circ \gamma'_{I, Y} \circ (\theta_I \otimes 1_Y) . $$ {#eq:mlch-value}
Vậy hai cấu xạ từ $(F, \gamma)$ tới $(F', \gamma')$ có cùng giá trị tại $I$ thì bằng nhau. Nếu $\mathcal{C}$ nhỏ địa phương, thì $\mathcal{E}(\mathcal{C})$ cũng vậy.
:::

::: proof
Tính tự nhiên của $\theta$ đối với $\lambda_Y \colon I \otimes Y \to Y$ nói rằng $\theta_Y \circ F(\lambda_Y) = F'(\lambda_Y) \circ \theta_{I \otimes Y}$. Hợp thành với $\gamma_{I, Y}$ và dùng @eq:mlch-module-morphism với $X = I$. Ta được @eq:mlch-value. Các ánh xạ $F(\lambda_Y)$ và $\gamma_{I, Y}$ là các đẳng cấu, nên $\theta_I$ xác định $\theta_Y$. Do đó ánh xạ $\theta \mapsto \theta_I$ từ các cấu xạ $(F, \gamma) \to (F', \gamma')$ tới tập $\mathcal{C}(F(I), F'(I))$ là đơn ánh.
:::

## Hợp thành là một tích tensor ngặt

::: proposition prop:mlch-endofunctors-strict (Các tự hàm tử môđun lập thành một phạm trù monoidal ngặt)
Cho $\mathcal{C}$ là một phạm trù monoidal. Với các tự hàm tử môđun $(F, \gamma)$ và $(G, \delta)$, đặt
$$ (F, \gamma) \otimes (G, \delta) = (F \circ G, \varepsilon) , \qquad \varepsilon_{X, Y} = F(\delta_{X, Y}) \circ \gamma_{G(X), Y} , $$ {#eq:mlch-module-product}
và với các cấu xạ $\theta \colon (F, \gamma) \to (F', \gamma')$ và $\kappa \colon (G, \delta) \to (G', \delta')$, đặt $(\theta \otimes \kappa)_X = F'(\kappa_X) \circ \theta_{G(X)}$. Với hàm tử đồng nhất cùng $\gamma = 1$ làm vật đơn vị, $\mathcal{E}(\mathcal{C})$ là một phạm trù monoidal ngặt.
:::

::: proof
*Tích của các vật.* Ánh xạ $\varepsilon_{X, Y} \colon F(G(X)) \otimes Y \to F(G(X) \otimes Y) \to F(G(X \otimes Y))$ là một đẳng cấu tự nhiên. Tính tự nhiên của $\gamma$ đối với $\delta_{X, Y}$ nói rằng $\gamma_{G(X \otimes Y), Z} \circ (F(\delta_{X, Y}) \otimes 1) = F(\delta_{X, Y} \otimes 1) \circ \gamma_{G(X) \otimes Y, Z}$. Vậy
$$ \begin{aligned} FG(\alpha) \circ \varepsilon_{X \otimes Y, Z} \circ (\varepsilon_{X, Y} \otimes 1) &= F\bigl( G(\alpha) \circ \delta_{X \otimes Y, Z} \circ (\delta_{X, Y} \otimes 1) \bigr) \circ \gamma_{G(X) \otimes Y, Z} \circ (\gamma_{G(X), Y} \otimes 1) \\ &= F(\delta_{X, Y \otimes Z}) \circ F(\alpha_{G(X), Y, Z}) \circ \gamma_{G(X) \otimes Y, Z} \circ (\gamma_{G(X), Y} \otimes 1) \\ &= F(\delta_{X, Y \otimes Z}) \circ \gamma_{G(X), Y \otimes Z} \circ \alpha_{FG(X), Y, Z} = \varepsilon_{X, Y \otimes Z} \circ \alpha_{FG(X), Y, Z} . \end{aligned} $$
Bước thứ hai là @eq:mlch-module-pentagon cho $(G, \delta)$, và bước thứ ba là cùng quy tắc đó cho $(F, \gamma)$ tại các vật $G(X)$, $Y$ và $Z$. Với vật đơn vị, $FG(\rho_X) \circ F(\delta_{X, I}) \circ \gamma_{G(X), I} = F(\rho_{G(X)}) \circ \gamma_{G(X), I} = \rho_{FG(X)}$ theo @eq:mlch-module-unit cho $G$ và cho $F$.

*Tích của các cấu xạ.* Phép biến đổi $\theta \otimes \kappa$ là hợp thành ngang của @def:fnt-horizontal. Nó thỏa mãn @eq:mlch-module-morphism, vì
$$ \begin{aligned} F'(\kappa_{X \otimes Y}) \circ \theta_{G(X \otimes Y)} \circ F(\delta_{X, Y}) \circ \gamma_{G(X), Y} &= F'(\kappa_{X \otimes Y} \circ \delta_{X, Y}) \circ \theta_{G(X) \otimes Y} \circ \gamma_{G(X), Y} \\ &= F'(\delta'_{X, Y}) \circ F'(\kappa_X \otimes 1) \circ \gamma'_{G(X), Y} \circ (\theta_{G(X)} \otimes 1) \\ &= F'(\delta'_{X, Y}) \circ \gamma'_{G'(X), Y} \circ \bigl( (F'(\kappa_X) \circ \theta_{G(X)}) \otimes 1 \bigr) . \end{aligned} $$
Các bước dùng tính tự nhiên của $\theta$ đối với $\delta_{X, Y}$, rồi @eq:mlch-module-morphism cho $\kappa$ và cho $\theta$, rồi tính tự nhiên của $\gamma'$ đối với $\kappa_X$. Việc $\otimes$ là một hàm tử chính là luật hoán đổi của @thm:fnt-interchange.

*Tính ngặt.* Phép hợp thành các hàm tử có tính kết hợp với hàm tử đồng nhất làm đơn vị, và hợp thành ngang của các phép biến đổi cũng vậy. Với một cặp thứ ba $(H, \zeta)$, cả hai cách lập tích ba nhân tử đều cho $F(G(\zeta_{X, Y})) \circ F(\delta_{H(X), Y}) \circ \gamma_{GH(X), Y}$. Vậy tích của $\mathcal{E}(\mathcal{C})$ có tính kết hợp ngặt, và vật đơn vị là một đơn vị ngặt.
:::

Phạm trù $\mathcal{E}(\mathcal{C})$ là ngặt với mọi $\mathcal{C}$. Phép kết hợp của $\mathcal{C}$ không mất đi. Nó đã chuyển vào dữ liệu $\gamma$ của các vật.

::: check chk:mlch-cayley
1. Trong vị nhóm các xâu trên $\{0, 1\}$, những ánh xạ $f$ nào thỏa mãn $f(xy) = f(x) y$?
2. Với $F = A \otimes -$ và $\gamma = \alpha$, @eq:mlch-module-pentagon trở thành tiên đề nào của một phạm trù monoidal?
3. Cho $\mathcal{C}$ là ngặt và $F = A \otimes -$ với $\gamma = 1$. Tích của $A \otimes -$ và $B \otimes -$ trong $\mathcal{E}(\mathcal{C})$ là gì?
:::
