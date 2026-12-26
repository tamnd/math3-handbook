---
title: Định lý Lagrange
source: content/A3-groups/02-subgroups-cosets/05-cos-lagrange.md
source_hash: "c4d6dedc"
translator: agent
reviewed_by: ""
---

Các lớp kề của một nhóm con $H$ cắt một nhóm hữu hạn thành các mảnh có cùng kích thước $|H|$, như một bức tường xây từ những viên gạch bằng nhau (@fig:cos-lagrange-bricks). Đếm các viên gạch cho định lý đầu tiên thực sự mạnh của lý thuyết nhóm. Nó cho biết một nhóm con có thể có những cấp nào, và nó chứng minh các định lý của Fermat và Euler của F1 trong vài dòng.

::: figure fig:cos-lagrange-bricks {fig=a3-cos-lagrange-bricks width=0.9}
Nhóm $\mathbb{Z}/12$ như một bức tường gồm các lớp kề. Với $H = \langle 4 \rangle$ có bốn hàng, mỗi hàng ba phần tử; với $H = \langle 3 \rangle$ có ba hàng, mỗi hàng bốn phần tử. Trong cả hai trường hợp $12 = [G : H] \cdot |H|$.
:::

::: theorem thm:cos-lagrange (Định lý Lagrange)
Cho $G$ là một nhóm hữu hạn và $H$ là một nhóm con của $G$. Khi đó
$$ |G| = [G : H] \cdot |H| . $$ {#eq:cos-lagrange}
Đặc biệt, cấp của $H$ và chỉ số của $H$ đều chia hết cấp của $G$.
:::

::: proof
Theo @prop:cos-cosets-partition các lớp kề trái của $H$ tạo thành một phân hoạch của $G$, và có $[G : H]$ lớp kề như vậy. Theo @prop:cos-coset-size mỗi lớp kề có $|H|$ phần tử. Cộng kích thước của các phần ta được $|G| = [G : H] \cdot |H|$.
:::

::: lean thm:cos-lagrange
:::

Vậy một nhóm cấp 12 không có nhóm con cấp 5, 7, 8, 9, 10 hoặc 11. Trong $D_4$ các nhóm con của @fig:cos-opening có cấp 1, 2, 4 và 8, đều là ước của 8. Định lý không nói rằng với mỗi ước có một nhóm con có cấp đó; @sec:cos-converse cho thấy có thể không có.

## Cấp của các phần tử

::: corollary cor:cos-order-divides (Cấp của một phần tử chia hết cấp của nhóm)
Cho $G$ là một nhóm hữu hạn và $g \in G$. Khi đó $\operatorname{ord}(g)$ chia hết $|G|$, và $g^{|G|} = e$.
:::

::: proof
Theo @prop:cos-cyclic-order nhóm con $\langle g \rangle$ có $\operatorname{ord}(g)$ phần tử, và theo @thm:cos-lagrange số này chia hết $|G|$. Viết $|G| = m \operatorname{ord}(g)$. Khi đó $g^{|G|} = (g^{\operatorname{ord}(g)})^m = e$.
:::

::: lean cor:cos-order-divides
:::

::: example ex:cos-orders-s4 (Cấp của các phần tử trong $S_4$)
24 phần tử của $S_4$ có cấp 1 (một phần tử), 2 (chín phần tử), 3 (tám phần tử) và 4 (sáu phần tử), như @exr:grp-closure-compute tìm ra. Tất cả đều chia hết 24. Không phần tử nào có cấp 6, 8, 12 hoặc 24, mặc dù các cấp này cũng chia hết 24. Vậy $S_4$ không phải là nhóm cyclic, và hệ quả này cho một điều kiện cần, không phải điều kiện đủ.
:::

::: corollary cor:cos-prime-order (Nhóm có cấp nguyên tố)
Một nhóm $G$ có cấp nguyên tố $p$ là nhóm cyclic, và mỗi phần tử khác $e$ sinh ra nó. Vậy $G \cong \mathbb{Z}/p$.
:::

::: proof
Cho $g \neq e$. Cấp của $\langle g \rangle$ chia hết $p$ và khác 1, nên nó bằng $p$, và $\langle g \rangle = G$. Một nhóm cyclic cấp $p$ đẳng cấu với $\mathbb{Z}/p$ theo @sec:cos-cyclic.
:::

::: lean cor:cos-prime-order
:::

Vậy, sai khác một đẳng cấu, có một nhóm cấp 2, một nhóm cấp 3, một nhóm cấp 5 và một nhóm cấp 7. Cùng với hai nhóm cấp 4 và hai nhóm cấp 6 mà Cayley tìm ra (@exr:grp-cayley-1854), điều này liệt kê các nhóm có cấp nhỏ hơn 8. Chương 12 đi tiếp tới cấp 15.

## Fermat và Euler

Các phần tử khả nghịch modulo $n$ tạo thành nhóm $U(n)$ cấp $\varphi(n)$. Định lý Lagrange trong nhóm này chính là định lý Euler của F1 (@prop:euler-theorem).

::: corollary cor:cos-euler (Định lý Euler)
Nếu $\gcd(a, n) = 1$ thì $a^{\varphi(n)} \equiv 1 \pmod{n}$. Đặc biệt, nếu $p$ là một số nguyên tố không chia hết $a$ thì $a^{p-1} \equiv 1 \pmod{p}$.
:::

::: proof
Lớp của $a$ nằm trong $U(n)$, một nhóm cấp $\varphi(n)$. Theo @cor:cos-order-divides lũy thừa bậc $\varphi(n)$ của nó là lớp đơn vị $1$. Với một số nguyên tố $p$, $\varphi(p) = p - 1$, và điều này cho định lý Fermat nhỏ (@thm:fermat-little).
:::

::: lean cor:cos-euler
:::

F1 đã chứng minh các định lý này bằng cách khai triển tích của mọi phần tử khả nghịch theo hai cách. Chứng minh bằng nhóm giấu phép tính đó bên trong phân hoạch thành các lớp kề. Cấp của $a$ modulo $n$, tức số $k \ge 1$ nhỏ nhất với $a^k \equiv 1$, chia hết $\varphi(n)$. Chẳng hạn $2$ có cấp $10$ modulo $11$, một ước của $\varphi(11) = 10$, và $3$ có cấp $5$, vì $3^5 = 243 = 22 \cdot 11 + 1$.

::: check chk:cos-lagrange
1. Một nhóm cấp 20 có thể có một phần tử cấp 8 không? Một nhóm con cấp 10 thì sao?
2. Hãy dùng @cor:cos-euler để tìm $7^{100}$ modulo 15.
3. Một nhóm có cấp 35, và $g^5 \neq e$ và $g^7 \neq e$. Cấp của $g$ bằng bao nhiêu?
:::
