---
title: "Điều mà các tiên đề không cho"
source: content/A10-homological-algebra/11-triangulated-categories/07-tria-limits.md
source_hash: "293b3761"
translator: agent
reviewed_by: ""
---

## Nón không là một hàm tử

::: example ex:tria-two-fillings (Nhiều cách lấp)
Trong $\mathsf{K}(\mathsf{Ab})$, có các tam giác phân biệt
$$ \mathbb{Z} \to 0 \to \mathbb{Z}[1] \xrightarrow{1} \mathbb{Z}[1], \qquad 0 \to \mathbb{Z}[1] \xrightarrow{1} \mathbb{Z}[1] \to 0 . $$
Giữa hai vật đầu tiên của chúng chỉ có các cấu xạ không. Mọi số nguyên $c\colon \mathbb{Z}[1] \to \mathbb{Z}[1]$ cho một cấu xạ của các tam giác, vì cả hai hình vuông có $c$ chứa một số $0$. Vậy TR3 không cho cách chọn tự nhiên nào của $c$.
:::

Ta có thể chọn các vật thứ ba và các cách lấp một cách khéo léo nào đó, để chúng khớp với nhau không?

::: proposition prop:tria-cone-not-functor (Không có nón hàm tử) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Giả sử trong $\mathcal{T}$ ta có thể chọn một tam giác phân biệt $X \xrightarrow{u} Y \to C(u) \to X[1]$ cho mỗi $u$, và cho mỗi hình vuông giao hoán từ $u$ đến $u'$ một cấu xạ $C(u) \to C(u')$ như trong TR3, phù hợp với các cấu xạ đồng nhất và phép hợp thành. Khi đó với mỗi cấu xạ $g$ của $\mathcal{T}$ có một $h$ với $ghg = g$. Vậy không có cách chọn nào như thế trong $\mathsf{K}(\mathsf{Ab})$.
:::

Chứng minh là @exr:tria-cone-not-functor. Với câu cuối, lấy $g = 2$ trên $\mathbb{Z}$: không có số nguyên $h$ nào với $4h = 2$. Nón của các phức là một hàm tử trên các hình vuông giao hoán của $\mathsf{Ch}(\mathcal{A})$. Trong $\mathsf{K}(\mathcal{A})$, một hình vuông giao hoán sai khác một đồng luân, và phạm trù đã quên đó là đồng luân nào. Một số cuốn sách giữ lại các đồng luân, với các phạm trù dg hoặc các $\infty$-phạm trù ổn định.

## Tính biểu diễn được

::: theorem thm:tria-brown (Tính biểu diễn được của Brown) {lean="none: chứng minh cần định lý biểu diễn được của Brown, mà Mathlib không có"}
Cho $\mathcal{T}$ là một phạm trù tam giác có mọi đối tích và được sinh bởi một tập các vật compact. Cho $H\colon \mathcal{T}^{\mathrm{op}} \to \mathsf{Ab}$ là một hàm tử đồng điều gửi các đối tích đến các tích. Khi đó $H \cong \operatorname{Hom}(-, X)$ với một vật $X$ nào đó.
:::

Chúng ta không chứng minh nó. Neeman cho một chứng minh bằng các ống lồng ở dưới [@neeman1996]. Định lý này tạo ra các hàm tử liên hợp. Cho $F\colon \mathcal{T} \to \mathcal{T}'$ là một hàm tử tam giác giữ các đối tích. Với mỗi $Y$, hàm tử $\operatorname{Hom}(F(-), Y)$ thỏa các điều kiện, nên nó là $\operatorname{Hom}(-, G(Y))$. Vậy $F$ có một liên hợp phải, và theo @thm:tria-adjoint, liên hợp phải này là tam giác.

## Các ống lồng

Một dãy các vật không nhất thiết có đối giới hạn trong $\mathcal{T}$. Một nón cho một vật thay thế.

::: definition def:tria-hocolim (Đối giới hạn đồng luân) {lean="none: Mathlib không có các đối giới hạn đồng luân trong một phạm trù tam giác"}
Cho $\mathcal{T}$ có các đối tích đếm được, và cho $X_0 \xrightarrow{j_0} X_1 \xrightarrow{j_1} X_2 \to \cdots$ là một dãy các cấu xạ. Một **đối giới hạn đồng luân của một dãy** là vật thứ ba của một tam giác phân biệt
$$ \bigoplus_n X_n \xrightarrow{\ 1 - j\ } \bigoplus_n X_n \to \operatorname{hocolim} X_n \to \Bigl(\bigoplus_n X_n\Bigr)[1] , $$ {#eq:tria-hocolim}
trong đó $j$ là $j_n\colon X_n \to X_{n+1}$ trên hạng tử $X_n$.
:::

Nó cũng được gọi là *ống lồng* của dãy. Theo @prop:tria-five, nó là duy nhất sai khác một đẳng cấu, và đẳng cấu này không duy nhất. @fig:tria-telescope cho thấy nó với các phức.

::: figure fig:tria-telescope {fig=a10-tria-telescope width=0.95}
Ống lồng của một dãy các phức. Mỗi $X_n$ là một hình trụ, và đầu bên phải của nó được dán vào đầu bên trái của hình trụ tiếp theo bằng $j_n$. Một phần tử của $X_0$ có thể đi sang phải qua mọi hình trụ.
:::

::: proposition prop:tria-hocolim (Các cấu xạ và các ống lồng) {lean="none: phát biểu dùng các đối giới hạn đồng luân trong một phạm trù tam giác, mà Mathlib không có"}
1. Nếu $C$ là compact, thì $\operatorname{Hom}(C, \operatorname{hocolim} X_n) \cong \operatorname{colim} \operatorname{Hom}(C, X_n)$.
2. Với mỗi vật $W$ có một dãy khớp
$$ 0 \to R^1\lim \operatorname{Hom}(X_n[1], W) \to \operatorname{Hom}(\operatorname{hocolim} X_n, W) \to \lim \operatorname{Hom}(X_n, W) \to 0 . $$ {#eq:tria-milnor}
:::

::: proof
1. Cho $M_n = \operatorname{Hom}(C, X_n)$. Ánh xạ $1 - j$ trên $\bigoplus M_n$ là đơn ánh: thành phần khác không đầu tiên của một phần tử ở lại. Đối hạt nhân của nó là $\operatorname{colim} M_n$. Điều tương tự đúng với $\operatorname{Hom}(C, X_n[1])$. Vậy dãy khớp dài @eq:tria-hom-out của @eq:tria-hocolim cho khẳng định.
2. Ta có $\operatorname{Hom}(\bigoplus X_n, W) = \prod \operatorname{Hom}(X_n, W)$. Phép hợp thành với $1 - j$ là ánh xạ @eq:drvf-delta-lim của tháp $\operatorname{Hom}(X_n, W)$. Hạt nhân của nó là giới hạn, và đối hạt nhân của nó là $R^1\lim$ theo @thm:drvf-lim. Bây giờ dùng @eq:tria-hom-into.
:::

Phần thứ hai là dãy của @thm:drvf-milnor ở một chỗ khác. Với $\mathbb{Z} \xrightarrow{2} \mathbb{Z} \xrightarrow{2} \cdots$ trong $\mathsf{K}(\mathsf{Ab})$, ống lồng $T$ là một phức các nhóm tự do với $H^0(T) = \mathbb{Z}[1/2]$ và không có đối đồng điều nào khác. Vậy $T$ tựa đẳng cấu với $\mathbb{Z}[1/2]$, nhưng không đẳng cấu với nó trong $\mathsf{K}(\mathsf{Ab})$. Thật ra, mọi đồng cấu từ $\mathbb{Z}[1/2]$ đến một nhóm tự do là $0$.

::: check chk:tria-limits
1. Ống lồng của $X \xrightarrow{1} X \xrightarrow{1} \cdots$ là gì, và của $X \xrightarrow{0} X \xrightarrow{0} \cdots$ là gì?
2. Bước nào trong chứng minh của @prop:tria-hocolim hỏng nếu $C$ không là compact?
3. Cho mọi $X_n$ là $\mathbb{Z}$ với các ánh xạ $2$, và $W = \mathbb{Z}[1]$ trong $\mathsf{K}(\mathsf{Ab})$. Tính $\operatorname{Hom}(T, W)$ bằng @eq:tria-milnor và @ex:drvf-lim-p.
:::
