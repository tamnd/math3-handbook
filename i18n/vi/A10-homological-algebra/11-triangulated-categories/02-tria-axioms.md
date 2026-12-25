---
title: "Các tiên đề"
source: content/A10-homological-algebra/11-triangulated-categories/02-tria-axioms.md
source_hash: "7605da6f"
translator: agent
reviewed_by: ""
---

## Các tam giác

Cho $\mathcal{T}$ là một phạm trù cộng tính với một tự đẳng cấu cộng tính $X \mapsto X[1]$, gọi là *phép dịch chuyển*. Các lũy thừa của nó là $X \mapsto X[n]$ với $n \in \mathbb{Z}$. Một *tam giác* $(u, v, w)$ là một dãy
$$ X \xrightarrow{\ u\ } Y \xrightarrow{\ v\ } Z \xrightarrow{\ w\ } X[1] . $$ {#eq:tria-triangle}
Ta gọi $Z$ là *vật thứ ba* của nó. Một cấu xạ đến một tam giác thứ hai $(u', v', w')$ là một bộ ba $(a, b, c)$ các cấu xạ $X \to X'$, $Y \to Y'$ và $Z \to Z'$ với $bu = u'a$, $cv = v'b$ và $a[1]w = w'c$.

::: definition def:tria-triangulated (Phạm trù tam giác)
Một **phạm trù tam giác** là một phạm trù cộng tính $\mathcal{T}$ với một phép dịch chuyển và một lớp các tam giác, gọi là các **tam giác phân biệt**, sao cho bốn tiên đề sau đúng.

- **TR1.** Một tam giác đẳng cấu với một tam giác phân biệt là phân biệt. Tam giác $X \xrightarrow{1} X \to 0 \to X[1]$ là phân biệt. Mọi cấu xạ $u\colon X \to Y$ là cấu xạ thứ nhất của một tam giác phân biệt.
- **TR2.** Một tam giác $(u, v, w)$ là phân biệt đúng khi $(v, w, -u[1])$ là phân biệt.
- **TR3.** Cho $(u, v, w)$ và $(u', v', w')$ là phân biệt, và cho $a$ và $b$ thỏa $bu = u'a$. Khi đó có một $c$ sao cho $(a, b, c)$ là một cấu xạ của các tam giác.
- **TR4.** Cho $u\colon X \to Y$ và $v\colon Y \to Z$ có các tam giác phân biệt
$$ X \xrightarrow{u} Y \xrightarrow{i} P \xrightarrow{p} X[1], \qquad Y \xrightarrow{v} Z \xrightarrow{j} Q \xrightarrow{q} Y[1], \qquad X \xrightarrow{vu} Z \xrightarrow{k} R \xrightarrow{r} X[1] . $$ {#eq:tria-three}
Khi đó có $f\colon P \to R$ và $g\colon R \to Q$ với
$$ fi = kv, \qquad rf = p, \qquad gk = j, \qquad qg = u[1]\,r , $$ {#eq:tria-octahedron}
sao cho tam giác $P \xrightarrow{f} R \xrightarrow{g} Q \xrightarrow{i[1]q} P[1]$ là phân biệt.
:::

::: lean def:tria-triangulated
:::

TR4 là **tiên đề bát diện**. @fig:tria-triangle cho thấy một tam giác xoay theo TR2, và @fig:tria-fill cho thấy TR3.

::: figure fig:tria-triangle {fig=a10-tria-triangle width=0.95}
Một tam giác phân biệt và các phép xoay của nó. Bên trái: tam giác, trong đó mũi tên được đánh dấu $w$ đi đến $X[1]$. Bên phải: cùng các vật đó trên một đường xoắn ốc. Ba bước đi đúng một vòng và cộng $1$ vào phép dịch chuyển. Ba mũi tên liền nhau là một tam giác phân biệt, sai khác các dấu của TR2.
:::

::: figure fig:tria-fill {fig=a10-tria-fill width=0.85}
Tiên đề TR3. Hình vuông bên trái giao hoán, và tiên đề cho một mũi tên $c$ làm hai hình vuông còn lại giao hoán. Nó không nói rằng $c$ là duy nhất.
:::

TR4 nói gì? Nếu $X \subseteq Y \subseteq Z$ là các không gian vectơ, thì $P = Y/X$, $Q = Z/Y$ và $R = Z/X$. Tam giác thứ tư nói rằng $(Z/X)/(Y/X) \cong Z/Y$, và đây là định lý đẳng cấu thứ ba (@fig:tria-quotients). Trong $\mathcal{T}$, vật thứ ba của một tam giác thay cho thương. Sáu vật là các đỉnh của một hình bát diện (@fig:tria-octahedron).

::: figure fig:tria-octahedron {fig=a10-tria-octahedron width=0.9}
Hình bát diện của $u$ và $v$. Các mũi tên được đánh dấu đi đến một phép dịch chuyển đi $1$. Trong tám mặt, bốn mặt là tam giác phân biệt, và chúng được tô màu. Bốn mặt còn lại giao hoán: mặt của $u$ và $v$, các mặt của $rf = p$ và $gk = j$, và mặt định nghĩa $Q \to P[1]$. Hai phương trình còn lại so sánh hai đường đi từ $Y$ đến $R$ và hai đường đi từ $R$ đến $Y[1]$.
:::

::: figure fig:tria-quotients {fig=a10-tria-quotients width=0.85}
Ba không gian con lồng nhau có số chiều $2$, $3$ và $5$. Mỗi hàng đánh dấu một thương con. Cơ sở của $R = Z/X$ là cơ sở của $P = Y/X$, tiếp theo là cơ sở của $Q = Z/Y$.
:::

## Những hệ quả đầu tiên

::: proposition prop:tria-composites (Các hợp thành bằng không)
Trong một tam giác phân biệt, $vu = 0$, $wv = 0$ và $u[1]w = 0$.
:::

::: lean prop:tria-composites
:::

Chứng minh là @exr:tria-composites.

::: proposition prop:tria-long-exact (Các dãy khớp dài)
Cho $(u, v, w)$ là một tam giác phân biệt và $W$ là một vật của $\mathcal{T}$. Các dãy nhóm abel
$$ \cdots \to \operatorname{Hom}(W, X[n]) \to \operatorname{Hom}(W, Y[n]) \to \operatorname{Hom}(W, Z[n]) \to \operatorname{Hom}(W, X[n+1]) \to \cdots $$ {#eq:tria-hom-out}
$$ \cdots \to \operatorname{Hom}(X[n+1], W) \to \operatorname{Hom}(Z[n], W) \to \operatorname{Hom}(Y[n], W) \to \operatorname{Hom}(X[n], W) \to \cdots $$ {#eq:tria-hom-into}
là khớp.
:::

::: proof
Theo TR2, mỗi vị trí của một dãy là vị trí ở giữa của một tam giác phân biệt khác. Các dấu không thay đổi hạt nhân cũng không thay đổi ảnh. Vậy ta chỉ cần tính khớp tại $\operatorname{Hom}(W, Y)$ và tại $\operatorname{Hom}(Y, W)$. Các hợp thành là $0$ theo @prop:tria-composites.

Cho $b\colon W \to Y$ thỏa $vb = 0$. Theo TR1 và TR2, tam giác $W \to 0 \to W[1] \xrightarrow{-1} W[1]$ là phân biệt, và $(v, w, -u[1])$ cũng vậy. Vì $vb = 0$, TR3 cho một cấu xạ từ tam giác thứ nhất đến tam giác thứ hai, bắt đầu bằng $b$ và $0\colon 0 \to Z$. Phần thứ ba $c\colon W[1] \to X[1]$ của nó thỏa $-u[1]c = -b[1]$. Vậy $b = u\,c[-1]$.

Cho $b\colon Y \to W$ thỏa $bu = 0$. Theo TR1 và TR2, tam giác $0 \to W \xrightarrow{1} W \to 0$ là phân biệt. TR3 với $X \to 0$ và $b$ cho một $c\colon Z \to W$ với $cv = b$.
:::

::: lean prop:tria-long-exact
:::

::: proposition prop:tria-five (Vật thứ ba)
1. Cho $(a, b, c)$ là một cấu xạ của các tam giác phân biệt. Nếu $a$ và $b$ là các đẳng cấu, thì $c$ cũng vậy.
2. Vật thứ ba của một tam giác phân biệt trên $u$ là duy nhất sai khác đẳng cấu.
3. Trong một tam giác phân biệt, $u$ là một đẳng cấu đúng khi $Z = 0$.
:::

::: proof
1. Áp dụng $\operatorname{Hom}(W, -)$. Theo @prop:tria-long-exact và bổ đề năm (@thm:chcx-five), $\operatorname{Hom}(W, c)$ là song ánh với mỗi $W$. Vậy $c$ là một đẳng cấu theo @thm:yon-embedding.
2. TR3 với $a = 1$ và $b = 1$ cho một cấu xạ giữa hai tam giác như vậy, và phần 1 áp dụng được.
3. Nếu $Z = 0$, thì $\operatorname{Hom}(W, u)$ là song ánh với mỗi $W$ theo @eq:tria-hom-out. Nếu $u$ là một đẳng cấu, thì $(1, u)$ mở rộng được thành một cấu xạ từ tam giác của $1_X$ đến $(u, v, w)$, và $0 \cong Z$ theo phần 1.
:::

::: lean prop:tria-five
:::

Đẳng cấu trong phần 2 không duy nhất, vì $c$ trong TR3 không duy nhất. @sec:tria-limits chỉ ra rằng đây là một mất mát thật sự.

::: proposition prop:tria-mono-splits (Mọi đơn cấu chẻ ra) {lean="none: thư viện này chưa phát biểu phép co rút và lát cắt"}
Với một tam giác phân biệt $(u, v, w)$, các điều sau tương đương: $u$ là đơn cấu; $w = 0$; có một $r\colon Y \to X$ với $ru = 1$; có một $s\colon Z \to Y$ với $vs = 1$.
:::

Chứng minh là @exr:tria-mono-splits. Khi đó $Y \cong X \oplus Z$ theo @exr:tria-split. Vậy một phạm trù vừa là abel vừa là tam giác thì nửa đơn (@exr:tria-semisimple).

::: check chk:tria-axioms
1. Bạn được tam giác nào từ $X \to 0 \to X[1] \xrightarrow{1} X[1]$ khi xoay nó ngược lại một bước?
2. Trong TR4, cho $v$ là một đẳng cấu. $Q$, $f$ và $g$ là gì?
3. Cho $\operatorname{Hom}(W, X[n]) = 0$ với mọi $n$. @prop:tria-long-exact nói gì về $Y$ và $Z$?
:::
