---
title: Vô hướng
source: content/F14-monoidal-categories/01-monoidal-categories/04-mnct-scalars.md
source_hash: "a6ada0df"
translator: agent
reviewed_by: ""
---

Vì sao các tự đồng cấu của vật đơn vị giao hoán trong mỗi ví dụ của @sec:mnct-opening? Tập $\operatorname{End}(I)$ có hai tích. Một tích là hợp thành $s \circ t$, và tích kia đến từ $s \otimes t$. Luật hoán đổi @eq:mnct-interchange liên kết chúng, và thế là đủ.

## Hai tích trên một tập

::: theorem thm:mnct-eckmann-hilton (Lập luận Eckmann-Hilton)
Cho $S$ là một tập với hai tích $\cdot$ và $\star$. Cho $e$ là một đơn vị hai phía của $\cdot$, và $e'$ là một đơn vị hai phía của $\star$. Giả sử rằng
$$ (a \star b) \cdot (c \star d) = (a \cdot c) \star (b \cdot d) $$ {#eq:mnct-two-products}
với mọi $a, b, c, d \in S$. Khi đó $e = e'$, hai tích bằng nhau, và tích này giao hoán và có tính kết hợp.
:::

::: proof
Trước hết ta so sánh các đơn vị:
$$ e = e \cdot e = (e \star e') \cdot (e' \star e) = (e \cdot e') \star (e' \cdot e) = e' \star e' = e' . $$
Từ đây trở đi, $e$ là đơn vị của cả hai tích. Với $a, b \in S$,
$$ a \cdot b = (a \star e) \cdot (e \star b) = (a \cdot e) \star (e \cdot b) = a \star b , $$
$$ a \cdot b = (e \star a) \cdot (b \star e) = (e \cdot b) \star (a \cdot e) = b \star a . $$
Vậy $a \cdot b = a \star b = b \star a$ với mọi $a$ và $b$, và tích giao hoán. Với luật kết hợp, ta dùng @eq:mnct-two-products với một tích ở cả hai vai trò:
$$ (a \cdot b) \cdot c = (a \cdot b) \cdot (e \cdot c) = (a \cdot e) \cdot (b \cdot c) = a \cdot (b \cdot c) . $$
:::

Đây là **lập luận Eckmann-Hilton**. @fig:mnct-eckmann-hilton trình bày nó như một chuyển động. Lưu ý rằng ta không giả thiết luật kết hợp.

::: figure fig:mnct-eckmann-hilton {fig=f14-mnct-eckmann-hilton width=0.95}
Lập luận Eckmann-Hilton. Các hộp đặt cạnh nhau được nhân bằng $\cdot$, và các hộp đặt chồng lên nhau được nhân bằng $\star$. Theo luật hoán đổi, một hình vuông gồm bốn hộp có một giá trị duy nhất, dù ta nhân các cột trước hay các hàng trước. Các hộp có $e$ là chỗ trống. Vậy $a$ có thể đi từ chỗ của nó ở phía trên $b$ tới một chỗ ở phía dưới $b$, và năm hình vuông có cùng một giá trị.
:::

## Các tự đồng cấu của vật đơn vị

::: corollary cor:mnct-scalars (Các vô hướng lập thành một vị nhóm giao hoán)
Cho $\mathcal{C}$ là một phạm trù monoidal. Với $s, t \in \operatorname{End}(I)$,
$$ s \circ t = t \circ s = \lambda_I \circ (s \otimes t) \circ \lambda_I^{-1} . $$
Vậy $\operatorname{End}(I)$ là một vị nhóm giao hoán với tích là phép hợp thành.
:::

::: proof
Đặt $s \cdot t = s \circ t$ và $s \star t = \lambda_I \circ (s \otimes t) \circ \lambda_I^{-1}$. Đơn vị của $\cdot$ là $1_I$. Nó cũng là một đơn vị của $\star$: tính tự nhiên của $\lambda$ cho $1_I \star t = t$. Tính tự nhiên của $\rho$ cho $\rho_I \circ (s \otimes 1_I) \circ \rho_I^{-1} = s$, và đây là $s \star 1_I$ vì $\rho_I = \lambda_I$ theo @thm:mnct-kelly. Luật hoán đổi của $\otimes$ cho
$$ (a \star b) \circ (c \star d) = \lambda_I \circ ((a \circ c) \otimes (b \circ d)) \circ \lambda_I^{-1} = (a \circ c) \star (b \circ d) . $$
Vậy @thm:mnct-eckmann-hilton áp dụng được.
:::

Ba phát biểu của @sec:mnct-opening là hệ quả này cho tập hợp, cho không gian vectơ và cho hàm tử. Một phần tử của $\operatorname{End}(I)$ là một **vô hướng của phạm trù monoidal**. Với các $K$-không gian, với các biểu diễn và với các ma trận, các vô hướng là các phần tử của $K$. Trong $\mathsf{Rel}$ có hai vô hướng, quan hệ rỗng và quan hệ đồng nhất, và tích là từ "và".

## Hai tác động

Trong một phạm trù monoidal có hai cách nhân một cấu xạ với một vô hướng. Với $s \in \operatorname{End}(I)$ và $f \colon A \to B$, đặt
$$ s \cdot f = \lambda_B \circ (s \otimes f) \circ \lambda_A^{-1} , \qquad f \cdot s = \rho_B \circ (f \otimes s) \circ \rho_A^{-1} . $$ {#eq:mnct-actions}
Cả hai đều là các cấu xạ $A \to B$. Theo luật hoán đổi và tính tự nhiên của $\lambda$, cấu xạ thứ nhất là
$$ s \cdot f = (s \cdot 1_B) \circ f = f \circ (s \cdot 1_A) . $$ {#eq:mnct-left-action}
Vậy $1_I \cdot f = f$, và $(s \circ t) \cdot f = (s \cdot 1_B) \circ (t \cdot 1_B) \circ f = s \cdot (t \cdot f)$. Vị nhóm $\operatorname{End}(I)$ tác động lên $\operatorname{Hom}(A, B)$ từ bên trái, và cũng theo cách đó từ bên phải. Với các ánh xạ tuyến tính, hai tác động trùng nhau. Nói chung có đúng như vậy không?

::: proposition prop:mnct-two-actions (Hai tác động khác nhau)
Có một phạm trù monoidal với một vật $A$ và một vô hướng $s$ sao cho $s \cdot 1_A \neq 1_A \cdot s$. Trong phạm trù các $(\mathbb{C}, \mathbb{C})$-song môđun, cho $A = \overline{\mathbb{C}}$ là nhóm $\mathbb{C}$ với các tác động
$$ c \cdot z = cz , \qquad z \cdot c = z \bar{c} \qquad (c \in \mathbb{C}, \ z \in \overline{\mathbb{C}}) . $$
Cho $s$ là vô hướng $z \mapsto iz$ trên $I = \mathbb{C}$. Khi đó $s \cdot 1_A$ là phép nhân với $i$ và $1_A \cdot s$ là phép nhân với $-i$.
:::

::: proof
Hai tác động trên $\overline{\mathbb{C}}$ giao hoán, nên nó là một song môđun. Ánh xạ $s$ là một cấu xạ song môđun, vì $i(czd) = c(iz)d$. Bây giờ ta theo dõi một phần tử $z \in \overline{\mathbb{C}}$. Ở bên trái,
$$ z \mapsto 1 \otimes z \mapsto i \otimes z \mapsto iz , $$
qua $\lambda^{-1}$, $s \otimes 1$ và $\lambda$. Ở bên phải,
$$ z \mapsto z \otimes 1 \mapsto z \otimes i \mapsto z \cdot i = z \bar{\imath} = -iz . $$
Hai kết quả này khác nhau với $z = 1$.
:::

Vậy không phải lúc nào một vô hướng cũng có thể đi từ bên này sang bên kia của một vật. Trong một phạm trù monoidal tuyến tính trên $K$ (@def:mnct-linear), điều này không thể xảy ra với các vô hướng $c 1_I$ với $c \in K$: vì $\otimes$ song tuyến tính, cả hai tác động gửi $f$ tới $cf$. Không có mâu thuẫn nào với @prop:mnct-two-actions. Phạm trù tất cả các $(\mathbb{C}, \mathbb{C})$-song môđun là một phạm trù monoidal tuyến tính trên $\mathbb{Q}$, và vô hướng $s$ ở đó không có dạng $c 1_I$ với $c \in \mathbb{Q}$.

## Tâm của một vành

Với các hàm tử trên môđun, các vô hướng là một đối tượng đã biết.

::: proposition prop:mnct-center (Vô hướng của các hàm tử trên môđun)
Cho $R$ là một vành và $\mathsf{Mod}_R$ là phạm trù các $R$-môđun trái. Trong phạm trù monoidal các hàm tử $\mathsf{Mod}_R \to \mathsf{Mod}_R$, vị nhóm $\operatorname{End}(I)$ đẳng cấu với tâm của $R$. Phần tử $c$ của tâm ứng với phép biến đổi tự nhiên có các thành phần $M \to M$, $m \mapsto cm$.
:::

::: proof
Cho $c$ thuộc tâm (@def:rng-center). Ánh xạ $m \mapsto cm$ là $R$-tuyến tính, vì $c(rm) = r(cm)$, và nó giao hoán với mỗi ánh xạ $R$-tuyến tính $M \to N$. Vậy nó là một phép biến đổi tự nhiên $\theta^c \colon 1 \Rightarrow 1$, và $\theta^c \circ \theta^d = \theta^{cd}$.

Ngược lại, cho $\theta \colon 1 \Rightarrow 1$ tự nhiên, và đặt $c = \theta_R(1) \in R$. Với một môđun $M$ và $m \in M$, ánh xạ $f \colon R \to M$, $r \mapsto rm$, là $R$-tuyến tính, nên
$$ \theta_M(m) = \theta_M(f(1)) = f(\theta_R(1)) = cm . $$
Với $M = R$, điều này cho $\theta_R(r) = cr$. Nhưng $\theta_R$ là $R$-tuyến tính, nên $\theta_R(r) = r \theta_R(1) = rc$. Vậy $c$ thuộc tâm và $\theta = \theta^c$. Các phần tử khác nhau của tâm cho các giá trị khác nhau tại $1 \in R$.
:::

Vậy ta có thể đọc ra tâm của $R$ từ phạm trù các môđun, mà không cần $R$. Một tương đương $\mathsf{Mod}_R \simeq \mathsf{Mod}_{R'}$ chuyển các tự đồng cấu tự nhiên của hàm tử đồng nhất này thành các tự đồng cấu tự nhiên của hàm tử đồng nhất kia. Trong A6, điều này chứng minh rằng khi đó tâm của $R$ và tâm của $R'$ là hai vành đẳng cấu (@thm:mrt-center).

::: check chk:mnct-scalars
1. Chứng minh của @cor:mnct-scalars dùng định lý Kelly ở đâu?
2. Tìm hai tích khác nhau trên $\{0, 1\}$ cùng có đơn vị $1$. Tìm các phần tử mà với chúng @eq:mnct-two-products không đúng.
3. Tìm $\operatorname{End}(I)$ cho các hàm tử $\mathsf{Mod}_R \to \mathsf{Mod}_R$ khi $R$ là vành các ma trận $2 \times 2$ trên $K$.
:::
