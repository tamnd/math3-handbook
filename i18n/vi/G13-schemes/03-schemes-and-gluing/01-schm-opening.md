---
title: "Đường thẳng với một điểm ở vô cực trên các số nguyên"
source: content/G13-schemes/03-schemes-and-gluing/01-schm-opening.md
source_hash: "90f61400"
translator: agent
reviewed_by: ""
---

## Hai đường thẳng và một quy tắc

Trên một trường $k$, một điểm của đường thẳng xạ ảnh là một tỉ số $(x_0 : x_1)$. Nếu $x_0 \ne 0$ thì điểm được cho bởi số $t = x_1/x_0$. Nếu $x_1 \ne 0$ thì điểm được cho bởi $u = x_0/x_1$. Nếu cả hai đều khác không thì $u = 1/t$. Vậy $\mathbb{P}^1$ là hai bản sao của đường thẳng, được dán ở nơi $t \ne 0$ và $u \ne 0$ (@ex:vspc-origins). Quy tắc $u = 1/t$ có các hệ số trong $\mathbb{Z}$, nên không có gì trong nó cần đến một trường.

Lấy $U_0 = \operatorname{Spec}\mathbb{Z}[t]$ và $U_1 = \operatorname{Spec}\mathbb{Z}[u]$, hai đường thẳng afin trên các số nguyên (@sec:aff-points). Tập mở $D(t) \subseteq U_0$ có vành $\mathbb{Z}[t, t^{-1}]$, và $D(u) \subseteq U_1$ có vành $\mathbb{Z}[u, u^{-1}]$. Đẳng cấu vành với $u \mapsto t^{-1}$ cho một đẳng cấu $D(t) \to D(u)$ (@cor:aff-duality). Theo @thm:lrs-glue-spaces, hai đường thẳng dán thành một không gian vành địa phương. Đây là *đường thẳng xạ ảnh trên* $\mathbb{Z}$, và ta viết $\mathbb{P}^1_{\mathbb{Z}}$.

Một điểm của $U_0$ không nằm trong $D(t)$ là một iđêan nguyên tố chứa $t$. Đó là $(t)$ và các $(p, t)$ với các số nguyên tố $p$. Vậy $\mathbb{P}^1_{\mathbb{Z}}$ gồm $U_1$ và thêm một điểm nữa trong thớ trên mỗi số nguyên tố và trên $(0)$.

## Các hàm

Một hàm trên $\mathbb{P}^1_{\mathbb{Z}}$ là một cặp gồm một đa thức $f(t) \in \mathbb{Z}[t]$ và một đa thức $g(u) \in \mathbb{Z}[u]$ trùng nhau trên phần giao, tức là
$$ f(t) = g(t^{-1}) \quad \text{trong } \mathbb{Z}[t, t^{-1}] . $$
Vế trái không có lũy thừa âm nào của $t$, và vế phải không có lũy thừa dương nào. Vậy $f = g$ là một hằng số, và các hàm toàn cục trên $\mathbb{P}^1_{\mathbb{Z}}$ là các số nguyên. Nếu $\mathbb{P}^1_{\mathbb{Z}}$ là afin thì nó sẽ đẳng cấu với $\operatorname{Spec}\mathbb{Z}$ (@cor:aff-canonical-map). Nhưng thớ của nó trên $2$ có nhiều hơn một điểm. Vậy nó không phải là afin, và ta không thể nghiên cứu nó bằng một vành duy nhất.

## Các đường đi và chỗ chúng gặp nhau

Cho $a$ và $b$ là các số nguyên nguyên tố cùng nhau. Với một số nguyên tố $p$, chúng không cùng bằng $0$ trong $\mathbb{F}_p$, nên $(a : b)$ là một điểm của đường thẳng xạ ảnh trên $\mathbb{F}_p$. Các điểm này tạo thành đường đi của số $t = b/a$ trong @fig:schm-opening. Đường đi của một số nguyên $c$ là $(1 : c)$, và đường đi của $\infty$ là $(0 : 1)$.

Hai đường đi $(a : b)$ và $(c : d)$ đi qua cùng một điểm trên $p$ khi và chỉ khi hai vectơ tỉ lệ với nhau trong $\mathbb{F}_p^2$, tức là khi
$$ p \ \text{ chia hết } \ ad - bc . $$ {#eq:schm-meet}
Với $0$ và $2$, định thức là $1 \cdot 2 - 0 \cdot 1 = 2$, nên các đường đi chỉ gặp nhau trên $2$. Với $3/5$ và $\infty$, nó là $5 \cdot 1 - 3 \cdot 0 = 5$. Với $3/5$ và $2$, nó là $5 \cdot 2 - 3 \cdot 1 = 7$. Với một số nguyên $c$ và $\infty$, nó là $1$, nên một số nguyên không bao giờ gặp $\infty$.

Trên một trường, hai điểm khác nhau của $\mathbb{P}^1$ luôn tách biệt. Trên $\mathbb{Z}$, các đường đi của hai số hữu tỉ khác nhau có thể gặp nhau tại hữu hạn số nguyên tố, và @sec:schm-computing tìm các số nguyên tố này bằng một chương trình. Trong @sec:schm-projective-points ta sẽ thấy rằng đường đi là một cấu xạ $\operatorname{Spec}\mathbb{Z} \to \mathbb{P}^1_{\mathbb{Z}}$.

::: check chk:schm-opening
1. Đường đi của $4/9$ đi qua những điểm nào trên $2$, $3$, $5$ và $7$?
2. Các đường đi của $1/2$ và $5/3$ gặp nhau trên những số nguyên tố nào?
3. Dán hai đường thẳng theo $u = -1/t$. Tìm các hàm toàn cục. Kết quả có đẳng cấu với $\mathbb{P}^1_{\mathbb{Z}}$ không?
4. Bạn có thể dán hai đường thẳng theo $u = 2/t$ không?
:::
