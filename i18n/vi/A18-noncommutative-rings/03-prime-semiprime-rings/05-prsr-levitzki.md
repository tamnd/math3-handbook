---
title: "Định lý Levitzki"
source: content/A18-noncommutative-rings/03-prime-semiprime-rings/05-prsr-levitzki.md
source_hash: "9acc4dbb"
translator: agent
reviewed_by: ""
---

Trong một vành Noether trái, mọi iđêan một phía nil đều lũy linh. Ta trình bày chứng minh của Utumi. Chứng minh này chỉ cần một điều kiện dây chuyền trên các linh hóa tử của từng phần tử.

Với một tập con $X$ của một vành $R$, linh hóa tử trái của $X$ là
$$ \ell(X) = \{ r \in R : rx = 0 \text{ với mọi } x \in X \} , $$
và ta viết $\ell(a)$ cho $\ell(\{a\})$. Mỗi $\ell(X)$ là một iđêan trái. Nếu $X \subseteq Y$, thì $\ell(Y) \subseteq \ell(X)$. Nếu $c = by$ với một $y \in R$ nào đó, thì $\ell(b) \subseteq \ell(c)$, vì $xb = 0$ cho $xc = xby = 0$.

Ta nói rằng $R$ thỏa điều kiện dây chuyền trên các $\ell(a)$ khi mọi dây chuyền $\ell(a_1) \subseteq \ell(a_2) \subseteq \cdots$ với $a_i \in R$ đều dừng. Khi đó, theo lập luận của A4, @thm:noeth-equivalent, mọi tập khác rỗng các iđêan trái có dạng $\ell(a)$ đều có một phần tử tối đại. Một vành Noether trái thỏa điều kiện dây chuyền này, vì mỗi $\ell(a)$ là một iđêan trái.

::: lemma lem:prsr-utumi (Bổ đề Utumi) {lean="none: Mathlib has no semiprime rings that do not commute"}
Cho $R$ là một vành và $a \in R$.

1. Iđêan trái $Ra$ là nil khi và chỉ khi iđêan phải $aR$ là nil.
2. Nếu $R$ là nửa nguyên tố và thỏa điều kiện dây chuyền trên các $\ell(a)$, thì mọi iđêan trái nil của $R$ và mọi iđêan phải nil của $R$ đều bằng $0$.
:::

Chứng minh phần 2 trước hết đưa các iđêan trái về các iđêan phải nhờ phần 1. Trong một iđêan phải nil khác không $U$, ta lấy $b \neq 0$ có $\ell(b)$ tối đại, và ta chỉ ra rằng $bRb = 0$.

::: proof
1. Với $r \in R$ và $n \geq 1$,
$$ (ar)^{n+1} = a (ra)^n r \quad \text{và} \quad (ra)^{n+1} = r (ar)^n a . $$
Nếu $Ra$ là nil, thì $(ra)^n = 0$ với một $n$ nào đó, nên $(ar)^{n+1} = 0$. Vậy mọi phần tử $ar$ của $aR$ đều lũy linh. Chiều ngược lại dùng đẳng thức thứ hai theo cùng cách đó.

2. Cho $L \neq 0$ là một iđêan trái nil, và chọn $a \neq 0$ trong $L$. Khi đó $Ra \subseteq L$ là nil, nên $aR$ là nil theo phần 1, và $aR \neq 0$, vì $a = a \cdot 1$. Vậy chỉ cần chỉ ra rằng mọi iđêan phải nil $U$ đều bằng $0$.

Giả sử $U \neq 0$. Tập các $\ell(b)$ với $b \in U$ và $b \neq 0$ khác rỗng, nên nó có một phần tử tối đại $\ell(b)$. Cho $r \in R$. Ta chỉ ra rằng $brb = 0$.

Nếu $br = 0$, thì $brb = 0$. Cho $br \neq 0$. Vì $U$ là một iđêan phải, $br \in U$, nên $br$ lũy linh. Cho $m$ là số nguyên nhỏ nhất sao cho $(br)^m = 0$. Khi đó $m \geq 2$, vì $(br)^1 \neq 0$. Đặt $c = (br)^{m-1}$. Khi đó $c \neq 0$ theo cách chọn $m$, và
$$ c = b \cdot r (br)^{m-2} \in bR \subseteq U , $$
trong đó $(br)^0 = 1$. Vậy $\ell(b) \subseteq \ell(c)$, và $\ell(b) = \ell(c)$ do tính tối đại của $\ell(b)$. Bây giờ $(br) c = (br)^m = 0$, nên $br \in \ell(c) = \ell(b)$, tức là $brb = 0$.

Vậy $bRb = 0$ với $b \neq 0$. Điều này không thể xảy ra trong một vành nửa nguyên tố. Do đó $U = 0$.
:::

@fig:prsr-levitzki vẽ bước cuối của chứng minh này.

::: figure fig:prsr-levitzki {fig=a18-prsr-levitzki width=0.9}
Chứng minh của @lem:prsr-utumi. Phần tử $c = (br)^{m-1}$ thuộc $bR$, nên $\ell(b) \subseteq \ell(c)$. Vì $\ell(b)$ tối đại, hai linh hóa tử trái bằng nhau, và $br$, phần tử triệt tiêu $c$, cũng triệt tiêu $b$.
:::

::: theorem thm:prsr-levitzki (Định lý Levitzki) {lean="none: Mathlib has no prime two-sided ideals of noncommutative rings"}
Cho $R$ là một vành Noether trái. Khi đó mọi iđêan trái nil và mọi iđêan phải nil của $R$ đều lũy linh và nằm trong $\operatorname{Nil}_*(R)$. Vậy $\operatorname{Nil}_*(R)$ là iđêan trái nil lớn nhất và là iđêan phải nil lớn nhất của $R$.
:::

Ta gọi @thm:prsr-levitzki là **định lý Levitzki**. Chứng minh chuyển sang $R/N$, trong đó $N$ là căn nguyên tố. Vì $N$ lũy linh, một iđêan một phía của $R$ nằm trong $N$ thì lũy linh. Vành thương $R/N$ là nửa nguyên tố và Noether trái, nên theo @lem:prsr-utumi, nó không có iđêan một phía nil khác không nào.

::: proof
Đặt $N = \operatorname{Nil}_*(R)$. Theo @thm:prsr-minimal-primes, $N^k = 0$ với một $k$ nào đó. Đặt $\bar R = R/N$ và gọi $\pi \colon R \to \bar R$ là ánh xạ thương. Theo @thm:prsr-prime-radical[3], $\bar R$ là nửa nguyên tố.

Vành $\bar R$ là Noether trái. Thật vậy, cho $\bar L_1 \subseteq \bar L_2 \subseteq \cdots$ là các iđêan trái của $\bar R$. Các nghịch ảnh $\pi^{-1}(\bar L_i)$ của chúng tạo thành một dây chuyền các iđêan trái của $R$, dây chuyền này dừng, và $\bar L_i = \pi(\pi^{-1}(\bar L_i))$. Vậy $\bar R$ thỏa điều kiện dây chuyền trên các $\ell(\bar a)$, và @lem:prsr-utumi áp dụng được cho $\bar R$.

Cho $L$ là một iđêan trái nil của $R$. Khi đó $\pi(L)$ là một iđêan trái nil của $\bar R$, nên $\pi(L) = 0$ theo @lem:prsr-utumi. Do đó $L \subseteq N$ và $L^k \subseteq N^k = 0$. Cùng lập luận đó dùng được cho một iđêan phải nil.

Cuối cùng, $N$ là một iđêan nil theo @thm:prsr-prime-radical[2], nên nó là một iđêan trái nil và là một iđêan phải nil chứa tất cả các iđêan kia.
:::

Định lý cũng đúng với một vành Noether phải $R$. [[opposite-ring|Vành đối]] $R^{\mathrm{op}}$ (A6, @def:lmod-opposite-ring) có cùng các iđêan với $R$, và $a R b \subseteq P$ trong $R$ có nghĩa là $b * R * a \subseteq P$ trong $R^{\mathrm{op}}$. Vậy $R$ và $R^{\mathrm{op}}$ có cùng các iđêan nguyên tố và cùng căn nguyên tố. Các iđêan trái của $R^{\mathrm{op}}$ là các iđêan phải của $R$, và một phần tử lũy linh trong $R^{\mathrm{op}}$ khi và chỉ khi nó lũy linh trong $R$. Nếu $R$ là Noether phải, thì $R^{\mathrm{op}}$ là Noether trái, và định lý cho $R^{\mathrm{op}}$ chính là định lý cho $R$ với hai phía đổi chỗ cho nhau.

Định lý Hopkins-Levitzki của A6, @thm:jrad-hopkins-levitzki, là một kết quả khác: nó nói rằng một vành Artin trái là Noether trái. Với một vành giao hoán, @thm:prsr-levitzki nói rằng các phần tử lũy linh của một vành Noether tạo thành một iđêan lũy linh. Vành của @ex:prsr-nil-not-nilpotent cho thấy điều này sai khi không có điều kiện dây chuyền. Chương 4 lại dùng @lem:prsr-utumi. Ở đó, điều kiện Goldie là một điều kiện dây chuyền trên các linh hóa tử trái của mọi tập con, và nó kéo theo điều kiện của ta trên các $\ell(a)$.

::: check chk:prsr-levitzki

1. Trong $\mathbb{Z}/8$, tính $\ell(2)$ và $\ell(4)$, và kiểm tra rằng $\ell(2) \subseteq \ell(4)$.
2. Trong chứng minh của @lem:prsr-utumi, $c$ bằng gì khi $(br)^2 = 0$ và $br \neq 0$?
3. Vành tam giác $T$ trên $\mathbb{Z}$ là Noether trái. Tìm iđêan trái nil lớn nhất của nó.
:::
