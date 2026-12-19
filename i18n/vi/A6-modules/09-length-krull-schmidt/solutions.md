---
title: Lời giải
source: content/A6-modules/09-length-krull-schmidt/solutions.md
source_hash: "a35b178c"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:flen-chains
1. Nó là Noether, theo @cor:flen-finitely-generated. Nó không là Artin, vì $2^k\mathbb{Z} \oplus 0$ đi xuống mãi mãi.
2. Dây chuyền $0 \oplus 2^k\mathbb{Z}$ đi xuống mãi mãi, và dây chuyền $H_k \oplus 0$ của @prop:flen-prufer đi lên mãi mãi.
3. Chọn các vectơ cơ sở phân biệt $e_1, e_2, \dots$. Các bao tuyến tính $V_k$ của $e_1, \dots, e_k$ đi lên. Các bao tuyến tính $W_k$ của mọi vectơ cơ sở trừ $e_1, \dots, e_k$ đi xuống.
:::

::: answer chk:flen-rings
1. Các ma trận có $a = c = 0$ và $b \in B$ lập thành một iđêan phải, vì thừa số bên phải nhân $b$ với $c' \in \mathbb{Z}$. Vậy $R'$ không là Noether phải. Ánh xạ $\begin{bmatrix} a & b \\ 0 & c \end{bmatrix} \mapsto \begin{bmatrix} c & b \\ 0 & a \end{bmatrix}$ đảo thứ tự của các tích và chuyển $R'$ lên vành $R$ của @prop:flen-left-not-right. Vậy các iđêan trái của $R'$ là các iđêan phải của $R$, và $R'$ là Noether trái.
2. Một iđêan trái là một nhóm con của $\mathbb{Z}^4$, nên $M_2(\mathbb{Z})$ là Noether trái. Các iđêan $M_2(2^k\mathbb{Z})$ đi xuống mãi mãi, nên vành này không là Artin trái.
3. Có bốn iđêan: $kE_{12}$, $kE_{11} + kE_{12}$ (hàng thứ hai bằng $0$), $kE_{12} + kE_{22}$ (cột thứ nhất bằng $0$) và $T_2(k)$. Nếu $L \ni E_{12}$ có một phần tử $aE_{11} + dE_{22}$ với $a, d \neq 0$, thì $E_{11}$ và $E_{22}$ thuộc $L$, và $L = T_2(k)$.
:::

::: answer chk:flen-jordan-holder
1. Các dãy đi theo các thứ tự của các thừa số nguyên tố $2, 2, 3$: $\mathbb{Z}/12 \supset (2) \supset (4) \supset 0$, $\mathbb{Z}/12 \supset (2) \supset (6) \supset 0$ và $\mathbb{Z}/12 \supset (3) \supset (6) \supset 0$. Có ba dãy.
2. $\mathbb{Z}/2 \oplus \mathbb{Z}/4 \supset \mathbb{Z}/2 \oplus (2) \supset 0 \oplus (2) \supset 0$, với các thương $\mathbb{Z}/2$, $\mathbb{Z}/2$ và $\mathbb{Z}/2$.
3. Mỗi dãy có dạng $0 \subset L \subset V$ với một đường thẳng $L$. Có vô hạn đường thẳng, nên có vô hạn dãy.
:::

::: answer chk:flen-length
1. $72 = 2^3 \cdot 3^2$, nên $\ell = 5$, với các nhân tử hợp thành là $\mathbb{Z}/2$ ba lần và $\mathbb{Z}/3$ hai lần.
2. $x^4 + x = x(x + 1)(x^2 + x + 1)$, và $x^2 + x + 1$ không có nghiệm trong $\mathbb{F}_2$. Vậy độ dài là $3$.
3. $\ell(B) = \ell(\mathbb{Z}/4) + \ell(\mathbb{Z}/6) = 4$, và $|B| = 4 \cdot 6 = 24$.
:::

::: answer chk:flen-fitting
1. Các hạt nhân của $2, 4, 8$ là $(6), (3), (3)$, và các ảnh là $(2), (4), (4)$. Vậy $n = 2$ và $\mathbb{Z}/12 = (3) \oplus (4)$, với $(3) \cong \mathbb{Z}/4$ và $(4) \cong \mathbb{Z}/3$.
2. $A^2 = A$, có hạng $1$. Vậy $n = 1$, $\ker A = \mathbb{Q}e_1$ và $A(\mathbb{Q}^2) = \mathbb{Q}(1, 1)$.
3. Cho $a/b$ và $c/d$ là các phần tử khác không của hai nhóm con. Khi đó $ac = cb \cdot \frac{a}{b} = ad \cdot \frac{c}{d}$ là một phần tử khác không của cả hai nhóm con. Vậy hai nhóm con khác không luôn giao nhau khác không.
:::

::: answer chk:flen-local
1. $\mathbb{Z}/9$ là vành địa phương, với $\mathfrak{m} = (3)$. $\mathbb{Z}/10$ thì không, vì $5 + 6 = 1$. $\mathbb{Q}[x]/(x^2 + 1)$ là một trường, nên nó là vành địa phương với $\mathfrak{m} = 0$.
2. Các phần tử không khả nghịch là $0$, $x$, $x^2$ và $x + x^2$, tức là các phần tử có $a_0 = 0$. Chúng lập thành iđêan $(x)$.
3. Đặt $N = E_{12}$, khi đó $N^2 = 0$. Với $a \neq 0$, $(aI + bN)^{-1} = a^{-1}I - a^{-2}bN$. Các phần tử $bN$ lũy linh, và tổng của chúng có cùng dạng. Vậy $R$ là vành địa phương, với $\mathfrak{m} = kN$.
:::

::: answer chk:flen-krull-schmidt
1. $\mathbb{Z}/4 \oplus \mathbb{Z}/3 \oplus \mathbb{Z}/2 \oplus \mathbb{Z}/9$. Mỗi $\mathbb{Z}/p^k$ không phân tích được, vì các nhóm con của nó lập thành một dây chuyền.
2. $V_A = \mathbb{Q}e_1 \oplus \mathbb{Q}e_2 \oplus \mathbb{Q}e_3 \cong \mathbb{Q}[x]/(x - 2) \oplus \mathbb{Q}[x]/(x - 2) \oplus \mathbb{Q}[x]/(x - 3)$. Các hạng tử không duy nhất: $\mathbb{Q}(e_1 + e_2) \oplus \mathbb{Q}e_2 \oplus \mathbb{Q}e_3$ là một cách phân tích khác.
3. Không. Giao của hai nhóm con khác không $a\mathbb{Z}$ và $b\mathbb{Z}$ chứa $ab \neq 0$.
:::

## Bài tập

::: solution exr:flen-z360
$360 = 2^3 \cdot 3^2 \cdot 5$, nên $\ell = 6$ theo @prop:flen-zn-length. Các nhân tử hợp thành là $\mathbb{Z}/2$ ba lần, $\mathbb{Z}/3$ hai lần và $\mathbb{Z}/5$. Một dãy hợp thành là $\mathbb{Z}/360 \supset (2) \supset (4) \supset (8) \supset (24) \supset (72) \supset 0$.
:::

::: solution exr:flen-kx3
Các môđun con là các iđêan $(x^j)/(x^3)$ với $j = 0, 1, 2, 3$, và chúng lập thành một dây chuyền. Vậy $k[x]/(x^3) \supset (x) \supset (x^2) \supset 0$ là dãy hợp thành duy nhất. Với $x^3 - x = x(x - 1)(x + 1)$, hai dãy hợp thành là $M \supset (x) \supset (x(x - 1)) \supset 0$ và $M \supset (x - 1) \supset ((x - 1)(x + 1)) \supset 0$.
:::

::: solution exr:flen-prufer-fg
Cho $S$ là một tập con hữu hạn. Mỗi phần tử có cấp $p^j$ với một $j$ nào đó, nên $S \subseteq H_k$ với $j = k$ lớn nhất như vậy. Khi đó $S$ sinh ra một nhóm con của $H_k$, và $H_k \neq \mathbb{Z}(p^\infty)$.
:::

::: solution exr:flen-which-finite
$\mathbb{Z}/8 \oplus \mathbb{Z}/9$ có độ dài $3 + 2 = 5$. Các môđun còn lại có độ dài vô hạn. $\mathbb{Q}$ có dây chuyền $2^k\mathbb{Z}$, đi xuống mãi mãi. $\mathbb{Z}(2^\infty) \oplus \mathbb{Z}/2$ và $\mathbb{Q}/\mathbb{Z}$ chứa $\mathbb{Z}(2^\infty)$, vốn không là Noether.
:::

::: solution exr:flen-matrix-length
1. Với $X \in R$ và $C \in C_1$, cột thứ hai của $XC$ là $X \cdot 0 = 0$. Cho $C \in C_1$ có cột thứ nhất $v \neq 0$. Với mỗi cột $w$ có một $X$ với $Xv = w$. Vậy $C$ sinh ra $C_1$, và $C_1$ đơn.
2. $R = C_1 \oplus C_2$, với $C_2$ gồm các ma trận có cột thứ nhất bằng $0$, và $C_2 \cong C_1$. Vậy $\ell({}_R R) = 2$. Tích $E_{ij}X$ có hàng $j$ của $X$ làm hàng $i$ của nó. Vậy một iđêan trái là tập $L_W$ các ma trận có các hàng nằm trong một không gian con $W$ của $k^2$. Một dãy hợp thành là $0 \subset L_W \subset R$ với một đường thẳng $W$, và $\mathbb{F}_q^2$ có $q + 1$ đường thẳng.
:::

::: solution exr:flen-z8
1. Các tự đồng cấu là các phép nhân với $a \in \mathbb{Z}/8$. Với $a$ chẵn, $a^3 = 0$, và với $a$ lẻ, $a$ là phần tử khả nghịch. Các tự đồng cấu lũy linh là $0, 2, 4, 6$.
2. Phép nhân với $4$ trên $\mathbb{Z}/12$ có $4^2 = 4$, nên nó không lũy linh mà cũng không khả nghịch. @cor:flen-nilpotent-or-unit cần một môđun không phân tích được, và $\mathbb{Z}/12 = (3) \oplus (4)$.
:::

::: solution exr:flen-fitting-matrix
Các hàng của $A$ cho hạng $2$. $A^2$ có các hàng $0$, $0$ và $(-1, 2, 9)$, và $A^3$ có các hàng $0$, $0$ và $(-3, 6, 27)$. Vậy các hạng là $2, 1, 1$, và $n = 2$. $\ker A^2$ là mặt phẳng $-a + 2b + 9c = 0$, với cơ sở $u = (2, 1, 0)$ và $Au = (3, -3, 1)$. $A^2(\mathbb{Q}^3) = \mathbb{Q}e_3$, và $Ae_3 = 3e_3$. Trong cơ sở $u, Au, e_3$, ma trận là $\begin{bmatrix} 0 & 0 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 3 \end{bmatrix}$.
:::

::: solution exr:flen-t2-ideals
1. Cho $L = kX$ với $X = \begin{bmatrix} a & b \\ 0 & d \end{bmatrix}$. Nếu $d \neq 0$, thì $E_{12}X = dE_{12}$ không là bội của $X$. Vậy $d = 0$, và khi đó $\begin{bmatrix} p & q \\ 0 & r \end{bmatrix} X = pX$. Đáp số là các đường thẳng $k(aE_{11} + bE_{12})$ với $(a, b) \neq (0, 0)$.
2. $X \begin{bmatrix} p & q \\ 0 & r \end{bmatrix} = \begin{bmatrix} ap & aq + br \\ 0 & 0 \end{bmatrix}$. Với $p = r = 0$ và $q = 1$, tích này là $aE_{12}$, là bội của $X$ chỉ khi $a = 0$. Vậy chỉ có $kE_{12}$ đồng thời là iđêan phải.
:::

::: solution exr:flen-local-examples
$\mathbb{Z}/27$ là vành địa phương với $\mathfrak{m} = (3)$. $\mathbb{Z}/12$ thì không, vì $4 + 9 = 1$. $\mathbb{R}[x]/(x^2 + 1) \cong \mathbb{C}$ là vành địa phương với $\mathfrak{m} = 0$. Trong $\mathbb{R}[x]/(x^2 - 1)$, các ước của không $\frac{1}{2}(1 + x)$ và $\frac{1}{2}(1 - x)$ có tổng bằng $1$. $\mathbb{Q}[[x]]$ là vành địa phương với $\mathfrak{m} = (x)$. $M_2(k)$ thì không, vì $E_{11} + E_{22} = I$.
:::

::: solution exr:flen-length-lattice
1. Theo phần 2 của @thm:modh-isomorphism-theorems và @thm:flen-length-additive, $\ell(N + K) - \ell(K) = \ell(N) - \ell(N \cap K)$.
2. $N$ có cấp $15$ và $K$ có cấp $10$. $N + K = (2)$ có cấp $30$, và $N \cap K = (12)$ có cấp $5$. Vậy $\ell(N + K) + \ell(N \cap K) = 3 + 1$ và $\ell(N) + \ell(K) = 2 + 2$.
:::

::: solution exr:flen-noetherian-onto
1. Giả sử $\ker f^n = \ker f^{n+1}$, và $x \in \ker f$. Vì $f^n$ là toàn ánh, $x = f^n(y)$. Khi đó $f^{n+1}(y) = 0$, nên $y \in \ker f^n$ và $x = 0$.
2. Giả sử $f^n(M) = f^{n+1}(M)$, và $m \in M$. Khi đó $f^n(m) = f^{n+1}(y)$ với một $y$ nào đó. Vậy $f^n(m - f(y)) = 0$, và $m = f(y)$ vì $f^n$ là đơn ánh.
3. Trên $\mathbb{Z}(p^\infty)$, phép nhân với $p$ là toàn ánh nhưng không là đơn ánh. Trên $\mathbb{Z}$, phép nhân với $2$ là đơn ánh nhưng không là toàn ánh.
:::

::: solution exr:flen-cancel
Phân tích $M$, $N$ và $N'$ thành các môđun không phân tích được theo @thm:flen-krull-schmidt. Hai cách phân tích của $M \oplus N \cong M \oplus N'$ có cùng các hạng tử sai khác một đẳng cấu, với cùng bội. Bỏ đi các hạng tử của $M$, thì các hạng tử của $N$ và $N'$ khớp nhau. Vậy $N \cong N'$. Với ví dụ, ánh xạ $(a, (x_1, x_2, \dots)) \mapsto (a, x_1, x_2, \dots)$ là một đẳng cấu $\mathbb{Z} \oplus \mathbb{Z}^{(\mathbb{N})} \to \mathbb{Z}^{(\mathbb{N})}$. Vậy $M \oplus N \cong M \oplus N'$, nhưng $\mathbb{Z} \not\cong 0$.
:::

::: solution exr:flen-local-one-minus
1. Nếu $R$ là vành địa phương và $x$ cùng $1 - x$ đều là phần tử không khả nghịch, thì tổng $1$ của chúng là phần tử không khả nghịch, điều này sai. Ngược lại, cho $a, b$ là các phần tử không khả nghịch với $a + b = u$ khả nghịch. Khi đó $x = u^{-1}a$ và $1 - x = u^{-1}b$ là các phần tử không khả nghịch, trái với giả thiết.
2. Nếu $R$ là vành địa phương, @prop:flen-local-ideal cho iđêan trái tối đại duy nhất $\mathfrak{m}$. Ngược lại, cho $L$ là iđêan trái tối đại duy nhất. Theo bổ đề Zorn, mỗi iđêan trái $\neq R$ nằm trong một iđêan trái tối đại, do đó nằm trong $L$, vì hợp của một dây chuyền các iđêan trái không chứa $1$ thì không chứa $1$. Một phần tử khả nghịch không thuộc $L$. Cho $x \notin L$. Khi đó $Rx = R$, nên $yx = 1$ với một $y$ nào đó.

   Nếu $1 - xy \notin L$, thì $w(1 - xy) = 1$ với một $w$ nào đó. Nhân bên phải với $x$: $w(x - xyx) = 0$, nên $x = 0$, điều này sai. Vậy $1 - xy \in L$. Nếu $y \in L$, thì $xy \in L$ và $1 \in L$, điều này sai. Vậy $y \notin L$, và $zy = 1$ với một $z$ nào đó. Khi đó $z = z(yx) = (zy)x = x$, nên $x$ khả nghịch. Vậy $L$ là tập các phần tử không khả nghịch, và tổng của hai phần tử không khả nghịch là phần tử không khả nghịch.
:::

::: solution exr:flen-length-two
Một $\mathbb{Z}$-môđun với các nhân tử hợp thành này có một môđun con $N \cong \mathbb{Z}/p$ với $M/N \cong \mathbb{Z}/p$. Vậy $p^2M = 0$ và $|M| = p^2$, và $M$ là $\mathbb{Z}/p^2$ hoặc $(\mathbb{Z}/p)^2$. Môđun thứ nhất không phân tích được, vì các nhóm con của nó lập thành một dây chuyền, còn môđun thứ hai thì phân tích được. Với $k[x]$, $M$ là $k^2$ với $x$ tác động bởi một ma trận $A$ có $A^2 = 0$. Nếu $A = 0$, thì $M \cong (k[x]/(x))^2$. Nếu $A \neq 0$, thì $M \cong k[x]/(x^2)$, môđun này không phân tích được, vì đường thẳng bất biến duy nhất của $A$ là $\ker A$.
:::

::: solution exr:flen-remak1911
1. Một nhóm con không phân tích được cấp $4$ là cyclic, vì $(\mathbb{Z}/2)^2$ phân tích được. Các nhóm con cyclic đó là $\langle (1, 0) \rangle$ và $\langle (1, 1) \rangle$, và cả hai đều chứa $(2, 0)$. Một hạng tử cấp $2$ không thể chứa $(2, 0)$, nên nó là $\langle (0, 1) \rangle$ hoặc $\langle (2, 1) \rangle$. Mỗi cặp trong bốn cặp đều thỏa mãn.
2. $\langle (0, 1) \rangle \neq \langle (2, 1) \rangle$, nhưng cả hai đều $\cong \mathbb{Z}/2$.
3. Một nhóm abel hữu hạn là một $\mathbb{Z}$-môđun có độ dài hữu hạn, và các nhóm con của nó là các môđun con của nó. Vậy @thm:flen-krull-schmidt cho tính duy nhất của các nhân tử không phân tích được.
:::

::: solution exr:flen-lam2001
1. Cố định $a \neq 0$ trong $I$. Với $b \in I$, $af(b) = f(ab) = bf(a)$, nên $f(b) = qb$ với $q = f(a)/a$. Nếu $I = (a)$, thì $qa \in (a)$, nên $q \in R$.
2. Với $I = 6\mathbb{Z}$, $\operatorname{End}(I) \cong \mathbb{Z}$, và $3 + (-2) = 1$. Với $I = (2, 1 + \sqrt{-5})$, $I^2 = (2)$. Từ $qI \subseteq I$ ta có $2qR = qI^2 \subseteq I^2 = 2R$, nên $q \in R$, và $\operatorname{End}(I) \cong R$. Một lần nữa $3 + (-2) = 1$ với các phần tử không khả nghịch $3$ và $-2$.
3. Định thức của $(2, 1), (3, 2)$ là $1$, nên $M = N_1 \oplus N_2$. Định thức của $(2, 1), (0, 1)$ là $2$, nên $N_1 \oplus M'$ có chỉ số $2$ trong $M$. Định thức của $(3, 2), (0, 1)$ là $3$, nên $N_2 \oplus M'$ có chỉ số $3$. Bổ đề không áp dụng được, vì $\operatorname{End}(M_1) \cong \mathbb{Z}$ không là vành địa phương.
:::

::: solution exr:flen-compute
1. và 2. Tích của các nhân tử bất biến là $n$. Vậy, theo @thm:flen-length-additive và @prop:flen-zn-length, độ dài là số thừa số nguyên tố của $n$, và các nhân tử hợp thành là các $\mathbb{Z}/p$ với các số nguyên tố đó. $n = 128$ có nhiều nhóm nhất, $15$ nhóm, ứng với các phân hoạch của $7$.
3. $x^{15} - 1 = (x + 1)(x^2 + x + 1)(x^4 + x + 1)(x^4 + x^3 + 1)(x^4 + x^3 + x^2 + x + 1)$ trên $\mathbb{F}_2$, nên độ dài là $5$. Trên $\mathbb{F}_3$, $x^8 - 1 = (x - 1)(x + 1)(x^2 + 1)(x^2 + x + 2)(x^2 + 2x + 2)$, nên độ dài là $5$.
:::

::: solution exr:flen-lean
Số mũ là $3$, vì $2^3 = 8 = 0$.

```lean
example : IsNilpotent (2 : ZMod 8) := ⟨3, by decide⟩
```
:::
