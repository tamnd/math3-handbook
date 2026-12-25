---
title: "Vành và lược đồ afin"
source: content/G13-schemes/02-spectrum-of-a-ring/04-aff-duality.md
source_hash: "363d7feb"
translator: agent
reviewed_by: ""
---

## Một hàm là một ánh xạ đến đường thẳng

Trong G7, một cấu xạ từ một đa tạp $X$ đến $\mathbb{A}^n$ cũng chính là $n$ hàm chính quy trên $X$ (@prop:mrat-to-affine). Ta tìm phát biểu tương ứng cho các lược đồ afin. Một đồng cấu $\varphi : A \to B$ cho ánh xạ liên tục $\mathfrak{q} \mapsto \varphi^{-1}(\mathfrak{q})$ từ $\operatorname{Spec} B$ đến $\operatorname{Spec} A$ (@prop:prsp-functorial). Trước hết ta xem một trường hợp.

::: example ex:aff-squaring (Ánh xạ bình phương)
Cho $\varphi : \mathbb{C}[t] \to \mathbb{C}[x]$ là đồng cấu $\mathbb{C}$-đại số với $\varphi(t) = x^2$. Một đa thức $g(t)$ được gửi đến $g(x^2)$. Iđêan nguyên tố $(x - a)$ được gửi đến $\{ g : g(a^2) = 0 \} = (t - a^2)$. Vậy trên các điểm đóng, ánh xạ là $a \mapsto a^2$, và một hàm $g$ được kéo lùi thành $g(x^2)$, tức là hợp thành của nó với ánh xạ bình phương. Điểm tổng quát được gửi đến điểm tổng quát, vì $\varphi$ là đơn ánh.
:::

Theo chiều ngược lại, mỗi mũi tên giữa các vành cho một mũi tên giữa các không gian (@fig:aff-duality).

::: figure fig:aff-duality {fig=g13-aff-duality width=0.95}
Trái: một hình vuông gồm các vành và các đồng cấu. Phải: hình vuông gồm các phổ của chúng, với mọi mũi tên bị đảo chiều. Lớp của $i$ trong $\mathbb{F}_5 \times \mathbb{F}_5$ là $(2, 3)$. Hai điểm của $\operatorname{Spec}(\mathbb{F}_5 \times \mathbb{F}_5)$ được gửi đến hai điểm của $\operatorname{Spec}\mathbb{Z}[i]$ trên $(5)$.
:::

## Các ánh xạ đến một lược đồ afin

::: theorem thm:aff-adjunction (Các ánh xạ đến một lược đồ afin)
Cho $A$ là một vành và $X$ là một không gian vành địa phương. Ánh xạ
$$ \operatorname{Hom}(X, \operatorname{Spec} A) \to \operatorname{Hom}(A, \Gamma(X, \mathcal{O}_X)) , \qquad f \mapsto f^\flat_{\operatorname{Spec} A} $$ {#eq:aff-adjunction}
từ các cấu xạ giữa các không gian vành địa phương đến các đồng cấu vành là một song ánh. Cấu xạ $f$ ứng với $\varphi : A \to \Gamma(X, \mathcal{O}_X)$ được cho trên các điểm bởi
$$ \mathfrak{p}_{f(x)} = \{ a \in A : \varphi(a)(x) = 0 \} . $$ {#eq:aff-point-map}
:::

::: proof
Ta viết $Y = \operatorname{Spec} A$. Trước hết ta chứng tỏ rằng $\varphi$ xác định $f$, rồi ta dựng $f$.

*Tính duy nhất.* Cho $f : X \to Y$ là một cấu xạ giữa các không gian vành địa phương với $f^\flat_Y = \varphi$. Cho $x \in X$ và $a \in A$. Theo @prop:lrs-vanish, phần tử $a$ có giá trị $0$ tại $f(x)$ khi và chỉ khi $\varphi(a) = f^\flat(a)$ có giá trị $0$ tại $x$. Đây là @eq:aff-point-map, và nó xác định điểm $f(x)$. Ở đây ta đã dùng việc các đồng cấu $\mathcal{O}_{Y,f(x)} \to \mathcal{O}_{X,x}$ là địa phương.

Các đồng cấu $f^\flat$ trên các tập mở cơ bản cũng được xác định. Thu hẹp của $\varphi(a)$ lên $f^{-1}(D(a))$ là một phần tử khả nghịch, vì $a$ là một phần tử khả nghịch trong $A_a$. Hình vuông
$$ \begin{array}{ccc} A & \xrightarrow{\ \varphi\ } & \Gamma(X, \mathcal{O}_X) \\ \downarrow & & \downarrow \\ A_a & \xrightarrow{\ f^\flat\ } & \mathcal{O}_X(f^{-1}(D(a))) \end{array} $$ {#eq:aff-square}
giao hoán. Theo tính chất phổ dụng (@thm:lclz-universal), đồng cấu ở dưới là đồng cấu duy nhất làm cho nó giao hoán. Một cấu xạ các bó được xác định bởi các giá trị của nó trên một cơ sở, vì mỗi lát cắt được dán từ các thu hẹp lên các tập của cơ sở. Vậy $\varphi$ xác định $f^\flat$.

*Ánh xạ trên các điểm.* Cho trước $\varphi$. Với $x \in X$, gọi $\varphi_x : A \to \mathcal{O}_{X,x}$ là hợp thành của $\varphi$ với ánh xạ đến thớ. Vành $\mathcal{O}_{X,x}$ là vành địa phương, nên nó có iđêan nguyên tố $\mathfrak{m}_x$, và $\varphi_x^{-1}(\mathfrak{m}_x)$ là một iđêan nguyên tố của $A$. Gọi $f(x)$ là điểm này của $Y$. Đây là quy tắc @eq:aff-point-map. Với $a \in A$ ta có
$$ f^{-1}(D(a)) = \{ x \in X : \varphi(a)(x) \ne 0 \} = X_{\varphi(a)} , $$ {#eq:aff-preimage}
và tập này mở theo @prop:lrs-invertible. Các tập $D(a)$ tạo thành một cơ sở, nên $f$ liên tục.

*Ánh xạ giữa các bó.* Theo cùng mệnh đề đó, $\varphi(a)$ là một phần tử khả nghịch trên $X_{\varphi(a)}$. Vậy có đúng một đồng cấu
$$ A_a \to \mathcal{O}_X(X_{\varphi(a)}) , \qquad b/a^n \mapsto \varphi(b) \varphi(a)^{-n} , $$ {#eq:aff-sheaf-map}
làm cho hình vuông @eq:aff-square giao hoán. Cho $D(b) \subseteq D(a)$. Cả hai đường đi từ $A_a$ đến $\mathcal{O}_X(X_{\varphi(b)})$, thu hẹp trước hoặc thu hẹp sau, đều là các đồng cấu tương thích với các đồng cấu từ $A$. Chỉ có một đồng cấu như vậy, nên chúng bằng nhau. Cũng lập luận đó cho thấy đồng cấu này chỉ phụ thuộc vào tập $D(a)$. Vậy các đồng cấu @eq:aff-sheaf-map giao hoán với các thu hẹp. Theo phần 3 của @thm:lrs-basis, chúng mở rộng thành đúng một cấu xạ các bó vành $f^\flat : \mathcal{O}_Y \to f_\ast\mathcal{O}_X$. Với $a = 1$ ta được $f^\flat_Y = \varphi$.

*Các thớ tại các điểm.* Cho $x \in X$ và $\mathfrak{p} = \mathfrak{p}_{f(x)} = \varphi_x^{-1}(\mathfrak{m}_x)$. Theo @eq:aff-sheaf-map, đồng cấu trên các thớ là
$$ A_{\mathfrak{p}} \to \mathcal{O}_{X,x} , \qquad b/s \mapsto \varphi_x(b) \varphi_x(s)^{-1} . $$
Với $s \notin \mathfrak{p}$, mầm $\varphi_x(s)$ không nằm trong $\mathfrak{m}_x$, nên nó là một phần tử khả nghịch. Với $b \in \mathfrak{p}$, mầm $\varphi_x(b)$ nằm trong $\mathfrak{m}_x$. Vậy $\mathfrak{p}A_{\mathfrak{p}}$ được gửi vào $\mathfrak{m}_x$, và đồng cấu là địa phương. Do đó $f$ là một cấu xạ giữa các không gian vành địa phương.
:::

::: lean thm:aff-adjunction
:::

Các vành địa phương được dùng ở hai chỗ. Việc $\mathcal{O}_{X,x}$ là một vành địa phương cho ta một iđêan nguyên tố, và do đó một điểm $f(x)$. Việc một cấu xạ là địa phương trên các thớ của bó buộc $f(x)$ phải là điểm này. Nếu thiếu điều kiện thứ hai thì định lý sai.

::: pitfall pit:aff-not-local (Các cấu xạ giữa các không gian vành không đến từ đồng cấu nào)
Cho $R$ là một vành định giá rời rạc với trường các thương $K$. Không gian $\operatorname{Spec} R$ có điểm đóng $s$ của iđêan tối đại và điểm tổng quát $\eta$, với các thớ của bó cấu trúc là $R$ và $K$. Đó là không gian hai điểm của @ex:lrs-not-local. Có hai cấu xạ giữa các không gian vành từ $\operatorname{Spec} K$ đến $\operatorname{Spec} R$ cảm sinh phép bao hàm $R \to K$ trên các hàm toàn cục. Một cấu xạ đi đến $\eta$ và cấu xạ kia đi đến $s$. Theo @eq:aff-point-map, chỉ cấu xạ thứ nhất là một cấu xạ giữa các không gian vành địa phương, vì hạt nhân của $R \to K$ là $(0)$.
:::

Song ánh @eq:aff-adjunction tương thích với phép hợp thành. Với một cấu xạ $h : X' \to X$ ta có $(f \circ h)^\flat = h^\flat \circ f^\flat$ trên các hàm toàn cục. Với một đồng cấu $\psi : A' \to A$, hợp thành của $X \to \operatorname{Spec} A$ với $\operatorname{Spec} A \to \operatorname{Spec} A'$ ứng với $\varphi \circ \psi$. Vậy $\Gamma$ và $\operatorname{Spec}$ là các hàm tử liên hợp. Trong @exr:aff-unit-counit bạn tìm đơn vị và đối đơn vị của phép liên hợp này.

## Tính đối ngẫu

::: corollary cor:aff-duality (Các lược đồ afin đối ngẫu với các vành)
1. Với các vành $A$ và $B$, các cấu xạ $\operatorname{Spec} B \to \operatorname{Spec} A$ giữa các không gian vành địa phương tương ứng một-một với các đồng cấu vành $A \to B$. Cấu xạ của $\varphi$ gửi $\mathfrak{q}$ đến $\varphi^{-1}(\mathfrak{q})$, trên $D(a)$ nó kéo lùi các hàm bằng $A_a \to B_{\varphi(a)}$, và trên các thớ của bó nó là $A_{\varphi^{-1}(\mathfrak{q})} \to B_{\mathfrak{q}}$.
2. Hàm tử $\operatorname{Spec}$ là một [[equivalence-of-categories|tương đương đối ngẫu]] giữa phạm trù các vành giao hoán và phạm trù các lược đồ afin. Nghịch đảo của nó là $X \mapsto \Gamma(X, \mathcal{O}_X)$.
:::

::: proof
1. Lấy $X = \operatorname{Spec} B$ trong @thm:aff-adjunction, với $\Gamma(X, \mathcal{O}_X) = B$. Phần tử $\varphi(a) \in B$ có giá trị $0$ tại $\mathfrak{q}$ khi và chỉ khi $\varphi(a) \in \mathfrak{q}$. Vậy @eq:aff-point-map nói rằng $\mathfrak{p}_{f(\mathfrak{q})} = \varphi^{-1}(\mathfrak{q})$, và hai khẳng định còn lại là @eq:aff-sheaf-map và công thức trên các thớ của bó.
2. Hàm tử $\operatorname{Spec}$ gửi $\varphi$ đến cấu xạ của phần 1, và nó đảo chiều. Theo phần 1 nó đầy đủ và trung thành. Theo định nghĩa, mỗi lược đồ afin đẳng cấu với một $\operatorname{Spec} A$ nào đó. Vậy nó là một tương đương đối ngẫu theo @thm:eqv-criterion (@def:eqv-dual). Với một lược đồ afin $X \cong \operatorname{Spec} A$, vành $\Gamma(X, \mathcal{O}_X)$ đẳng cấu với $A$, và $f \mapsto f^\flat$ là nghịch đảo trên các cấu xạ.
:::

::: lean cor:aff-duality
:::

::: corollary cor:aff-canonical-map (Ánh xạ chính tắc đến một lược đồ afin)
Cho $X$ là một không gian vành địa phương và $B = \Gamma(X, \mathcal{O}_X)$. Ánh xạ đồng nhất của $B$ cho một cấu xạ $u_X : X \to \operatorname{Spec} B$. Không gian $X$ là một lược đồ afin khi và chỉ khi $u_X$ là một đẳng cấu. Hơn nữa, có đúng một cấu xạ từ mỗi không gian vành địa phương đến $\operatorname{Spec}\mathbb{Z}$, và có đúng một cấu xạ từ $\operatorname{Spec} 0 = \varnothing$ đến mỗi không gian vành địa phương.
:::

::: proof
Nếu $u_X$ là một đẳng cấu thì $X$ là afin theo định nghĩa. Ngược lại, cho $g : X \to \operatorname{Spec} A$ là một đẳng cấu. Khi đó $\varphi = g^\flat : A \to B$ là một đẳng cấu vành, và nó cho một đẳng cấu $h : \operatorname{Spec} B \to \operatorname{Spec} A$. Hợp thành $h \circ u_X$ ứng với $\varphi$, và $g$ cũng vậy. Vậy $h \circ u_X = g$, và $u_X = h^{-1} \circ g$ là một đẳng cấu.

Từ $\mathbb{Z}$ có đúng một đồng cấu đến mỗi vành, nên có đúng một cấu xạ $X \to \operatorname{Spec}\mathbb{Z}$. Không gian rỗng có đúng một ánh xạ liên tục đến mỗi không gian $Y$, và đích của $f^\flat$ chỉ có thể là vành không.
:::

::: lean cor:aff-canonical-map
:::

Vậy mỗi không gian vành địa phương nằm trên $\operatorname{Spec}\mathbb{Z}$ theo đúng một cách. Một điểm $x$ được gửi đến iđêan nguyên tố $(p)$ với $p = \operatorname{char}\kappa(x)$, hoặc đến $(0)$ nếu đặc số là $0$. Với $\operatorname{Spec}\mathbb{Z}[x]$, đó là các thớ trong @fig:aff-zx.

::: example ex:aff-line-maps (Các ánh xạ đến một đường thẳng và đến một đường cong)
Cho $X$ là một không gian vành địa phương.

1. Một đồng cấu $\mathbb{Z}[t] \to B$ được cho bởi ảnh của $t$, và ảnh này có thể là một phần tử bất kỳ. Vậy các cấu xạ $X \to \operatorname{Spec}\mathbb{Z}[t]$ là các hàm toàn cục trên $X$.
2. Các cấu xạ từ $X$ đến $\operatorname{Spec}\mathbb{Z}[x, y]/(x^2 + y^2 - 1)$ là các cặp $(a, b)$ gồm các hàm trên $X$ với $a^2 + b^2 = 1$. Với $X = \operatorname{Spec}\mathbb{Q}$, một trong số đó là $(3/5, 4/5)$.
:::

::: check chk:aff-duality
1. Có bao nhiêu cấu xạ từ $\operatorname{Spec}\mathbb{F}_5$ đến $\operatorname{Spec}\mathbb{Z}[i]$? Có bao nhiêu cấu xạ từ $\operatorname{Spec}\mathbb{F}_3$?
2. Mô tả các cấu xạ từ một không gian vành địa phương $X$ đến $\operatorname{Spec}\mathbb{Z}[t, t^{-1}]$ bằng các hàm trên $X$.
3. Đồng cấu $\mathbb{Z} \to \mathbb{Q}$ cho một cấu xạ $\operatorname{Spec}\mathbb{Q} \to \operatorname{Spec}\mathbb{Z}$. Ảnh của nó là gì? Ảnh này có mở hay đóng không?
4. Có cấu xạ nào từ $\operatorname{Spec}\mathbb{F}_2$ đến $\operatorname{Spec}\mathbb{Q}$ không? Có cấu xạ nào từ $\operatorname{Spec} 0$ không?
:::
