---
title: "Nhóm con"
source: content/A10-homological-algebra/06-group-cohomology/06-grco-subgroups.md
source_hash: "a2de1ed8"
translator: agent
reviewed_by: ""
---

## Ánh xạ hạn chế

Cho $H$ là một nhóm con của $G$, và cho $P \to \mathbb{Z}$ là một giải thức xạ ảnh trên $\mathbb{Z}[G]$. Vành $\mathbb{Z}[G]$ là một $\mathbb{Z}[H]$-môđun trái tự do, với một phần tử cơ sở trong mỗi lớp kề $Hx$. Vậy $P$ cũng là một giải thức xạ ảnh trên $\mathbb{Z}[H]$. Một đồng cấu của các $G$-môđun là một đồng cấu của các $H$-môđun, nên
$$ \operatorname{Hom}_G(P, A) \subseteq \operatorname{Hom}_H(P, A) . $$ {#eq:grco-restriction}
**Ánh xạ hạn chế** $\operatorname{res}\colon H^n(G, A) \to H^n(H, A)$ là ánh xạ trên đối đồng điều của phép nhúng này. Ở bậc $0$ nó là phép nhúng $A^G \subseteq A^H$. Giải thức bar của $H$ là một phức con của giải thức bar của $G$, và phép nhúng là một ánh xạ của các giải thức trên $\mathbb{Z}[H]$. Vậy trên các đối xích, $\operatorname{res}$ thu hẹp một hàm trên $G^n$ về $H^n$. Nó giao hoán với các đồng cấu nối, vì @eq:grco-restriction là tự nhiên theo $A$. Nếu $f$ là hệ nhân tử của một mở rộng $E$ của $A$ bởi $G$, thì hạn chế của nó thuộc về nhóm con $\pi^{-1}(H)$ của $E$, và nhóm con này là một mở rộng của $A$ bởi $H$.

## Bổ đề Shapiro

Bây giờ cho $B$ là một $H$-môđun. **Môđun đối cảm sinh** là $G$-môđun
$$ \operatorname{Coind}_H^G B = \operatorname{Hom}_H(\mathbb{Z}[G], B) = \{ \varphi\colon G \to B : \varphi(hx) = h\varphi(x) \text{ với } h \in H \} , \qquad (g\varphi)(x) = \varphi(xg) . $$ {#eq:grco-coinduced}
Một $\varphi$ như vậy được cho bởi các giá trị của nó trên các đại diện của các lớp kề $Hx$, nên $\operatorname{Coind}_H^GB$ là một tích các bản sao của $B$, một bản sao cho mỗi lớp kề. Nhóm $G$ di chuyển các bản sao (@fig:grco-shapiro). Với $H = 1$ nó là môđun của mọi hàm $G \to B$. Định lý tiếp theo được gọi là **bổ đề Shapiro**.

::: figure fig:grco-shapiro {fig=a10-grco-shapiro width=0.95}
Môđun đối cảm sinh với $G = C_6$ và $H = \{1, s^3\}$, và một $H$-môđun tầm thường $B$. Một hàm trong nó là hằng trên mỗi lớp kề của $H$, nên nó gồm ba giá trị. Phần tử sinh $s$ di chuyển các giá trị theo vòng tròn. Một hàm mà $G$ cố định có một giá trị, và giá trị này là một phần tử của $B$.
:::

::: theorem thm:grco-shapiro (Bổ đề Shapiro)
Cho $H$ là một nhóm con của $G$, và cho $B$ là một $H$-môđun. Với mọi $n$
$$ H^n(G, \operatorname{Coind}_H^G B) \cong H^n(H, B) , \qquad H_n(G, \mathbb{Z}[G] \otimes_H B) \cong H_n(H, B) . $$
Đẳng cấu thứ nhất là ánh xạ hạn chế về $H$, tiếp theo là ánh xạ của đồng cấu $\varphi \mapsto \varphi(1)$ của các $H$-môđun.
:::

::: proof
Cho $P \to \mathbb{Z}$ là một giải thức xạ ảnh trên $\mathbb{Z}[G]$. Với $\Phi \in \operatorname{Hom}_G(P_n, \operatorname{Coind}_H^GB)$ ta gán $\Psi(p) = \Phi(p)(1)$. Ánh xạ này là $H$-tuyến tính, vì $\Phi(hp)(1) = (h\Phi(p))(1) = \Phi(p)(h) = h\Phi(p)(1)$. Ngược lại, cho $\Psi$ là $H$-tuyến tính, và đặt $\Phi(p)(x) = \Psi(xp)$. Khi đó $\Phi(p)(hx) = h\Phi(p)(x)$, và $\Phi(gp)(x) = \Psi(xgp) = (g\Phi(p))(x)$. Hai phép gán là nghịch đảo của nhau, vì $\Phi(p)(x) = (x\Phi(p))(1) = \Phi(xp)(1)$. Chúng giao hoán với các vi phân. Vậy các phức $\operatorname{Hom}_G(P, \operatorname{Coind}_H^GB)$ và $\operatorname{Hom}_H(P, B)$ đẳng cấu với nhau, và đẳng cấu này là đẳng cấu trong khẳng định cuối. Với đồng điều, $P \otimes_G (\mathbb{Z}[G] \otimes_H B) = P \otimes_H B$.
:::

::: lean thm:grco-shapiro
:::

::: corollary cor:grco-coinduced-acyclic (Môđun đối cảm sinh là acyclic) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Môđun $\operatorname{Coind}_1^GB$ của mọi hàm $G \to B$ có $H^n = 0$ với $n \geq 1$. Mỗi $G$-môđun $A$ là một môđun con của $\operatorname{Coind}_1^GA$, qua $a \mapsto (x \mapsto xa)$.
:::

::: proof
Đối đồng điều của nhóm tầm thường bằng $0$ ở các bậc dương. Ánh xạ là đơn ánh, vì $x = 1$ cho $a$. Nó là $G$-tuyến tính, vì $ga$ đi đến $x \mapsto xga$.
:::

Vậy ta có thể dịch chuyển bậc: $H^n(G, A) \cong H^{n-1}(G, \operatorname{Coind}_1^GA/A)$ với $n \geq 2$ (@prop:drvf-shifting). Cho chỉ số $[G : H]$ hữu hạn. Với $b \in B$, lấy hàm bằng $hb$ tại mỗi $h \in H$ và bằng $0$ ngoài $H$. Các hàm này tạo thành một bản sao của $B$, và các ảnh dịch của nó cho một đẳng cấu $\mathbb{Z}[G] \otimes_H B \cong \operatorname{Coind}_H^GB$. Đặc biệt, môđun hoán vị $\mathbb{Z}[G/H]$ có $H^n(G, \mathbb{Z}[G/H]) \cong H^n(H, \mathbb{Z})$.

## Ánh xạ đối hạn chế

Nếu chỉ số của $H$ hữu hạn, có một ánh xạ theo chiều kia. Với $a \in A^H$, phần tử $\sum_{gH \in G/H} ga$ không phụ thuộc vào các đại diện, và $G$ cố định nó. Tương tự, cho $f \in \operatorname{Hom}_H(P_n, A)$, và đặt
$$ (\operatorname{Tr} f)(p) = \sum_{gH \in G/H} g f(g^{-1}p) . $$ {#eq:grco-transfer}
Nếu $g$ được thay bằng $gh$ với $h \in H$, thì $ghf(h^{-1}g^{-1}p) = gf(g^{-1}p)$. Vậy tổng được định nghĩa tốt. Với $x \in G$ ta có $(\operatorname{Tr}f)(xp) = \sum xg' f(g'^{-1}p)$ với $g' = x^{-1}g$, nên $\operatorname{Tr} f$ là $G$-tuyến tính. Nó giao hoán với $f \mapsto fd$. Ánh xạ trên đối đồng điều là **ánh xạ đối hạn chế** $\operatorname{cor}\colon H^n(H, A) \to H^n(G, A)$. Nó tự nhiên theo $A$ và giao hoán với các đồng cấu nối. @fig:grco-transfer cho thấy bậc $0$.

::: figure fig:grco-transfer {fig=a10-grco-transfer width=0.95}
Tổng trên các lớp kề với $G = C_6$ tác động lên các hàm trên một hình lục giác, và $H = \{1, s^3\}$. Trái: một hàm có tính đối xứng $H$, nên các đỉnh đối nhau có giá trị bằng nhau. Giữa: ba ảnh dịch của nó bởi $1$, $s$, $s^2$. Phải: tổng của chúng, là một hàm hằng. Nếu hàm ban đầu là hằng, tổng là $3$ lần hàm này.
:::

::: theorem thm:grco-cor-res (Ánh xạ hạn chế và ánh xạ đối hạn chế) {lean="none: Mathlib không có phép đối hạn chế trên đối đồng điều nhóm ở mọi bậc"}
Cho $H$ là một nhóm con có chỉ số hữu hạn trong $G$. Khi đó $\operatorname{cor} \circ \operatorname{res}\colon H^n(G, A) \to H^n(G, A)$ là phép nhân với $[G : H]$.
:::

::: proof
Cho $f \in \operatorname{Hom}_G(P_n, A)$. Khi đó $gf(g^{-1}p) = f(p)$ với mọi $g$, nên $\operatorname{Tr}f = [G : H]f$.
:::

Với $G$ hữu hạn và $H = 1$, đây lại là @cor:grco-annihilate, vì $H^n(1, A) = 0$ với $n \geq 1$. Với một nhóm con Sylow, nó nói nhiều hơn. Với một nhóm abel $M$, cho $M(p)$ là nhóm con gồm các phần tử có cấp là một lũy thừa của $p$.

::: corollary cor:grco-sylow (Nhóm con Sylow) {lean="none: phát biểu dùng phép đối hạn chế trên đối đồng điều nhóm ở mọi bậc, mà Mathlib không có"}
Cho $G$ hữu hạn, $n \geq 1$, và cho $P$ là một $p$-nhóm con Sylow của $G$. Khi đó $H^n(G, A)$ là tổng trực tiếp của các nhóm $H^n(G, A)(p)$ với các số nguyên tố $p$ chia hết $\lvert G \rvert$. Ánh xạ hạn chế về $P$ là đơn ánh trên $H^n(G, A)(p)$. Vậy một lớp bằng $0$ khi các hạn chế của nó về một nhóm con Sylow cho mỗi $p$ đều bằng $0$.
:::

::: proof
Nhóm $H^n(G, A)$ bị $\lvert G \rvert$ triệt tiêu, nên nó là tổng của các phần $p$ của nó với các $p$ này. Cho $x$ thuộc phần $p$ với $\operatorname{res}(x) = 0$. Khi đó $[G : P]x = 0$. Cấp của $x$ là một lũy thừa của $p$, và $[G : P]$ không chia hết cho $p$. Vậy $x = 0$. Với khẳng định cuối, cho $x = \sum x_p$. Hạn chế của $x_q$ về $P$ nằm trong $H^n(P, A)$, nhóm bị một lũy thừa của $p$ triệt tiêu, nên nó bằng $0$ với $q \neq p$. Vậy $\operatorname{res}(x_p) = \operatorname{res}(x) = 0$ trên $P$, và $x_p = 0$.
:::

::: example ex:grco-sylow-split (Tính chẻ ra được thấy trên một nhóm con Sylow)
Cho $E$ là một nhóm hữu hạn, cho $A$ là một nhóm con chuẩn tắc abel có cấp là một lũy thừa của $p$, và cho $G = E/A$. Cho $S/A$ là một $p$-nhóm con Sylow của $G$. Nhóm $H^2(G, A)$ bị một lũy thừa của $p$ triệt tiêu, nên nó là phần $p$ của chính nó. Vậy lớp của $E$ bằng $0$ đúng khi hạn chế của nó về $S/A$ bằng $0$. Theo @thm:grco-extensions, $A$ có một phần bù trong $E$ đúng khi nó có một phần bù trong $S$, và $S$ là một $p$-nhóm con Sylow của $E$. Đây là một định lý của Gaschütz [@gaschutz1952].

Chẳng hạn, cho $A$ là nhóm con $\{1, -1\}$ của nhóm $\mathrm{SL}_2(\mathbb{F}_3)$ cấp $24$. $2$-nhóm con Sylow của nhóm này là $Q_8$, và $A$ không có phần bù trong đó. Vậy $\mathrm{SL}_2(\mathbb{F}_3)$ không chẻ ra trên $A$.
:::

::: check chk:grco-subgroups
1. Nhóm $C_2$ đổi chỗ hai tọa độ của $\mathbb{Z}^2$. Dùng @thm:grco-shapiro để tìm $H^n(C_2, \mathbb{Z}^2)$ với mọi $n$.
2. $\operatorname{cor}\colon H^0(H, \mathbb{Z}) \to H^0(G, \mathbb{Z})$ là gì với môđun tầm thường và một nhóm con $H$ có chỉ số hữu hạn?
3. Cho $G = S_3$ và cho $A$ là một không gian vectơ trên $\mathbb{F}_2$. Nhóm con nào quyết định xem một lớp trong $H^n(S_3, A)$ có bằng $0$ không?
:::
