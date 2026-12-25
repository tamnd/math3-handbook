---
title: "Thương Verdier"
source: content/A10-homological-algebra/11-triangulated-categories/06-tria-verdier.md
source_hash: "ae498ce4"
translator: agent
reviewed_by: ""
---

## Các phạm trù con

::: definition def:tria-thick (Phạm trù con tam giác và phạm trù con dày)
Một *phạm trù con tam giác* $\mathcal{N}$ của một phạm trù tam giác $\mathcal{T}$ là một phạm trù con đầy chứa $0$ và đóng dưới các đẳng cấu và dưới các phép dịch chuyển $[1]$ và $[-1]$. Nếu nó chứa hai vật đầu tiên của một tam giác phân biệt, nó cũng chứa vật thứ ba. Nó là một **phạm trù con dày** nếu nó cũng chứa $X$ và $Y$ mỗi khi nó chứa $X \oplus Y$.
:::

::: lean def:tria-thick
:::

Theo TR2, khi đó nó chứa cả ba vật của một tam giác phân biệt nếu nó chứa hai vật bất kỳ trong số chúng. Với một phạm trù abel $\mathcal{A}$, các phức acyclic lập thành một phạm trù con dày của $\mathsf{K}(\mathcal{A})$. Tổng quát hơn, @exr:tria-kernel làm điều này cho mỗi hàm tử đồng điều.

Ta muốn làm cho các vật của $\mathcal{N}$ trở thành không. Khi đó các cấu xạ có vật thứ ba trong $\mathcal{N}$ phải trở thành đẳng cấu, theo @prop:tria-five. Cho $S_{\mathcal{N}}$ là lớp các cấu xạ $s\colon X \to Y$ có một tam giác phân biệt $X \xrightarrow{s} Y \to N \to X[1]$ với $N \in \mathcal{N}$. Với các phức acyclic, $S_{\mathcal{N}}$ là lớp các tựa đẳng cấu (@cor:lexh-cone-qis).

::: theorem thm:tria-verdier-quotient (Thương Verdier) {lean="none: thư viện này chưa phát biểu phạm trù thương và tính chất phổ dụng của nó"}
Cho $\mathcal{N}$ là một phạm trù con tam giác của $\mathcal{T}$.

1. $S_{\mathcal{N}}$ có một phép tính phân thức.
2. Cho $\mathcal{T}/\mathcal{N} = \mathcal{T}[S_{\mathcal{N}}^{-1}]$, và gọi một tam giác của $\mathcal{T}/\mathcal{N}$ là phân biệt nếu nó đẳng cấu với ảnh dưới $Q$ của một tam giác phân biệt của $\mathcal{T}$. Khi đó $\mathcal{T}/\mathcal{N}$ là một phạm trù tam giác, và $Q$ là một hàm tử tam giác.
3. Ta có $Q(N) = 0$ với $N \in \mathcal{N}$. Mỗi hàm tử tam giác $F$ trên $\mathcal{T}$ với $F(N) = 0$ với mọi $N \in \mathcal{N}$ là $\bar{F}Q$ với đúng một hàm tử $\bar{F}$, và $\bar{F}$ là tam giác.
:::

Phạm trù $\mathcal{T}/\mathcal{N}$ là **thương Verdier** (@fig:tria-quotient).

::: figure fig:tria-quotient {fig=a10-tria-quotient width=0.9}
Một phạm trù tam giác và thương của nó theo $\mathcal{N}$. Các vật của $\mathcal{N}$ trở thành $0$. Một cấu xạ $s$ có vật thứ ba trong $\mathcal{N}$ trở thành một đẳng cấu, nên $X$ và $X'$ trở thành đẳng cấu với nhau.
:::

::: proof
*Phần 1.* F1: Vật thứ ba của $1_X$ là $0$. Nếu $u$ và $v$ nằm trong $S_{\mathcal{N}}$, thì trong TR4 các vật thứ ba của $u$ và $v$ nằm trong $\mathcal{N}$. Vậy vật thứ ba của $vu$ cũng nằm trong đó, và $vu \in S_{\mathcal{N}}$.

F2: Cho $f\colon X \to Y$, và cho $Y' \xrightarrow{s} Y \xrightarrow{e} N \to Y'[1]$ là phân biệt với $N \in \mathcal{N}$. Theo TR1 và TR2, có một tam giác phân biệt $X' \xrightarrow{t} X \xrightarrow{ef} N \to X'[1]$. Vậy $t \in S_{\mathcal{N}}$. Theo TR2 và TR3, các cấu xạ $f$ và $1_N$ mở rộng được thành một cấu xạ của các tam giác này. Phần thứ nhất $f'\colon X' \to Y'$ của nó thỏa $sf' = ft$.

F3: Cho $s\colon Y \to Y'$ nằm trong $S_{\mathcal{N}}$ và $h = f - g$ với $sh = 0$. Trong một tam giác phân biệt $N \xrightarrow{n} Y \xrightarrow{s} Y' \to N[1]$ với $N \in \mathcal{N}$, ta có $h = ne$ với một $e\colon X \to N$ nào đó, theo @prop:tria-long-exact. Lấy một tam giác phân biệt $X' \xrightarrow{t} X \xrightarrow{e} N \to X'[1]$. Khi đó $t \in S_{\mathcal{N}}$ và $ht = net = 0$.

*Phần 2.* Phép dịch chuyển gửi $S_{\mathcal{N}}$ vào chính nó, nên nó mở rộng được lên $\mathcal{T}/\mathcal{N}$, và phạm trù này là cộng tính theo @thm:tria-fractions.

TR1 và TR2: Một cấu xạ $Q(f)Q(s)^{-1}$ đẳng cấu với $Q(f)$, và $f$ có một tam giác phân biệt trong $\mathcal{T}$. Các phần khác của TR1, và TR2, đúng vì chúng đúng trong $\mathcal{T}$.

*Một dãy khớp dài.* Ta chỉ ra rằng $\operatorname{Hom}_{\mathcal{T}/\mathcal{N}}(W, -)$ là khớp tại $Y$ với ảnh của một tam giác phân biệt $(u, v, w)$ của $\mathcal{T}$. Cho $Q(b)Q(s)^{-1}\colon W \to Y$ có hợp thành $0$ với $Q(v)$. Khi đó $Q(vb) = 0$, nên $vbt = 0$ với một $t \in S_{\mathcal{N}}$ nào đó, và $bt = ua$ với một $a$ nào đó. Vậy $Q(b)Q(s)^{-1} = Q(u)\,Q(a)Q(st)^{-1}$. Vì TR2 đúng, @eq:tria-hom-out là khớp trong $\mathcal{T}/\mathcal{N}$. Vậy phần 1 của @prop:tria-five đúng ở đó, với cùng chứng minh.

TR3: Cho $(u, v, w)$ và $(u', v', w')$ là phân biệt trong $\mathcal{T}$, và cho $\alpha\colon X \to X'$ và $\beta\colon Y \to Y'$ là các cấu xạ của $\mathcal{T}/\mathcal{N}$ với $\beta Q(u) = Q(u')\alpha$. Viết $\beta = Q(b)Q(t)^{-1}$ với $t\colon Y_1 \to Y$. Theo F2 cho $u$ và $t$, và theo F2 một lần nữa cho một mẫu số chung với $\alpha$, có $s\colon X_1 \to X$ trong $S_{\mathcal{N}}$, $a\colon X_1 \to X'$ và $u_1\colon X_1 \to Y_1$ với
$$ \alpha = Q(a)Q(s)^{-1}, \qquad tu_1 = us . $$
Khi đó $Q(bu_1) = \beta Q(us) = Q(u')\alpha Q(s) = Q(u'a)$. Theo phần 2 của @thm:tria-fractions, ta có thể thay $X_1$ bằng nguồn của một cấu xạ trong $S_{\mathcal{N}}$ sao cho $bu_1 = u'a$ đúng trong $\mathcal{T}$. Lấy một tam giác phân biệt $X_1 \xrightarrow{u_1} Y_1 \to Z_1 \to X_1[1]$ của $\mathcal{T}$. Theo TR3 trong $\mathcal{T}$, các cặp $(s, t)$ và $(a, b)$ mở rộng được thành các cấu xạ của các tam giác, với các phần thứ ba $c\colon Z_1 \to Z$ và $c'\colon Z_1 \to Z'$. Vì $Q(s)$ và $Q(t)$ là các đẳng cấu, $Q(c)$ cũng vậy. Cấu xạ $Q(c')Q(c)^{-1}$ là phần thứ ba mà ta cần.

TR4: Cho $\alpha\colon X \to Y$ và $\beta\colon Y \to Z$ là các cấu xạ của $\mathcal{T}/\mathcal{N}$. Viết $\beta = Q(v)Q(t)^{-1}$ với $t\colon Y_1 \to Y$, và $Q(t)^{-1}\alpha = Q(u)Q(s)^{-1}$ với $s\colon X_1 \to X$ và $u\colon X_1 \to Y_1$. Vậy cặp $\alpha$, $\beta$ đẳng cấu với cặp $Q(u)$, $Q(v)$. Theo TR3 và phần 1 của @prop:tria-five, ba tam giác đã cho đẳng cấu với ảnh của các tam giác của $u$, $v$ và $vu$. Ảnh của một hình bát diện của $\mathcal{T}$ cho $f$ và $g$.

*Phần 3.* Cấu xạ $N \to 0$ nằm trong $S_{\mathcal{N}}$, nên $Q(N) = 0$. Nếu $s \in S_{\mathcal{N}}$, thì $F(s)$ là một đẳng cấu theo @prop:tria-five. Vậy $\bar{F}$ tồn tại và là duy nhất theo @thm:tria-fractions. Nó là tam giác, vì mỗi tam giác phân biệt của $\mathcal{T}/\mathcal{N}$ đến từ $\mathcal{T}$.
:::

## Cái gì trở thành không

::: proposition prop:tria-verdier-kernel (Hạt nhân của thương) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $\mathcal{N}$ là một phạm trù con tam giác của $\mathcal{T}$. Khi đó $Q(X) = 0$ đúng khi $X$ là một hạng tử trực tiếp của một vật của $\mathcal{N}$. Nếu $\mathcal{N}$ là dày, thì $Q(X) = 0$ đúng khi $X \in \mathcal{N}$.
:::

::: proof
Nếu $X \oplus Y \in \mathcal{N}$, thì $Q(X) \oplus Q(Y) = 0$, nên $Q(X) = 0$. Ngược lại, cho $Q(1_X) = 0$. Theo @thm:tria-fractions, một $t\colon X' \to X$ nào đó trong $S_{\mathcal{N}}$ là $0$. Tam giác của $0\colon X' \to X$ có vật thứ ba $X \oplus X'[1]$ (@exr:tria-sum). Vậy $X \oplus X'[1] \in \mathcal{N}$.
:::

::: example ex:tria-rational (Đối đồng điều hữu hạn trở thành không)
Cho $\mathcal{T}$ là phạm trù của @ex:tria-k0, và cho $\mathcal{N}$ gồm các phức có các nhóm đối đồng điều hữu hạn. Nó là dày. Mỗi $n \neq 0$ trong $\mathbb{Z} = \operatorname{Hom}(\mathbb{Z}, \mathbb{Z})$ nằm trong $S_{\mathcal{N}}$, vì nón $P_n$ có đối đồng điều $\mathbb{Z}/n$. Ta khẳng định rằng $\operatorname{Hom}_{\mathcal{T}/\mathcal{N}}(\mathbb{Z}, \mathbb{Z}) = \mathbb{Q}$.

Cho $\mathbb{Z} \xleftarrow{s} A \xrightarrow{f} \mathbb{Z}$ là một mái. Khi đó $H^0(s)$ có đối hạt nhân hữu hạn, nên một lớp nào đó trong $H^0(A) = \operatorname{Hom}(\mathbb{Z}, A)$ đi đến một số nguyên $n \neq 0$. Ta hạn chế mái dọc theo $\mathbb{Z} \to A$ này và được mái $(n, m)$ gồm các số nguyên. Hai mái như vậy $(n, m)$ và $(n', m')$ là tương đương đúng khi $m/n = m'/n'$.
:::

::: example ex:tria-roof (Một mái không là một cấu xạ)
Cho $\mathcal{N}$ là các phức acyclic trong $\mathsf{K}(\mathsf{Ab})$. Phức $P$ của @ex:tria-opening có một tựa đẳng cấu $s\colon P \to \mathbb{Z}/2$ và cấu xạ $\pi\colon P \to \mathbb{Z}[1]$. Vậy có một mái
$$ \mathbb{Z}/2 \xleftarrow{\ s\ } P \xrightarrow{\ \pi\ } \mathbb{Z}[1] . $$ {#eq:tria-roof-z2}
Nó không là $Q(f)$ với bất kỳ $f$ nào. Cấu xạ duy nhất $\mathbb{Z}/2 \to \mathbb{Z}[1]$ trong $\mathsf{K}(\mathsf{Ab})$ là $0$, vì hai phức không có bậc chung nào. Nếu mái là $0$, thì $Q(\pi) = 0$, và $\pi t = 0$ với một tựa đẳng cấu $t\colon A \to P$. Vì $P$ là một phức bị chặn các nhóm xạ ảnh, @cor:resl-complex-projective cho một $r\colon P \to A$ với $tr = 1$. Khi đó $\pi = \pi t r = 0$, nhưng $\pi \neq 0$ theo @ex:tria-opening.
:::

Mái @eq:tria-roof-z2 là mới, và nó là mở rộng $0 \to \mathbb{Z} \to \mathbb{Z} \to \mathbb{Z}/2 \to 0$ dưới một dạng khác. Chương 12 nghiên cứu $\mathsf{K}(\mathcal{A})$ modulo các phức acyclic, và đây là phạm trù dẫn xuất.

::: check chk:tria-verdier
1. $\mathcal{T}/\mathcal{N}$ là gì với $\mathcal{N} = 0$ và với $\mathcal{N} = \mathcal{T}$?
2. Cho $N \in \mathcal{N}$. Vì sao $Q(X) \cong Q(X \oplus N)$?
3. Trong @ex:tria-rational, ảnh của $\mathbb{Z}$ và của $P_6$ trong $\mathcal{T}/\mathcal{N}$ là gì?
:::
