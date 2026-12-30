---
title: "Bài toán Dixmier và giả thuyết Jacobi"
source: content/A18-noncommutative-rings/01-weyl-algebra/08-weya-dixmier.md
source_hash: "f170bb5b"
translator: agent
reviewed_by: ""
---

Khi $k$ có đặc số $0$, vành $A_n(k)$ là vành đơn theo @thm:weya-simple. Hạt nhân của một tự đồng cấu là một iđêan hai phía không chứa $1$, nên mọi tự đồng cấu của $A_n(k)$ đều là đơn ánh. Có phải mọi tự đồng cấu cũng là toàn ánh? Dixmier đã hỏi câu này cho $A_1$ vào năm 1968. Ta chứng minh rằng một câu trả lời khẳng định cho $A_n$ sẽ kéo theo giả thuyết Jacobi trong chiều $n$, và rằng câu trả lời là phủ định với mọi $n \geq 3$.

## Hai giả thuyết

Trong mục này, $k$ là một trường có đặc số $0$, và một tự đồng cấu của $A_n(k)$ là một đồng cấu $k$-đại số $A_n(k) \to A_n(k)$. Một ánh xạ đa thức $F \colon k^n \to k^n$ là một danh sách $F = (F_1, \dots, F_n)$ gồm các đa thức trong $k[x_1, \dots, x_n]$. Ma trận Jacobi của nó là $J_F = (\partial F_i / \partial x_j)$, một ma trận có các phần tử là đa thức, và định thức Jacobi của nó là $\det J_F$. Một nghịch đảo đa thức của $F$ là một ánh xạ đa thức $G$ với $G(F(x)) = x$ và $F(G(x)) = x$ như các đa thức.

Nếu $F$ có một nghịch đảo đa thức $G$, quy tắc dây chuyền cho $J_G(F(x))\, J_F(x) = I$. Khi đó $\det J_F$ là một phần tử khả nghịch của $k[x_1, \dots, x_n]$, nên nó là một hằng số khác không. Một ánh xạ đa thức có định thức Jacobi là một hằng số khác không được gọi là một *ánh xạ Keller*. Giả thuyết hỏi có phải mọi ánh xạ Keller đều có một nghịch đảo đa thức hay không.

::: definition def:weya-two-conjectures (Hai giả thuyết) {lean="none: Mathlib has no Weyl algebra; the Jacobian matrix of a polynomial map is not in Mathlib in this form"}
Cho $k$ là một trường có đặc số $0$ và $n \geq 1$.

1. **Giả thuyết Dixmier** cho $A_n(k)$ khẳng định rằng mọi tự đồng cấu của $A_n(k)$ đều là một tự đẳng cấu.
2. **Giả thuyết Jacobi** trong chiều $n$ trên $k$ khẳng định rằng mọi ánh xạ đa thức $F \colon k^n \to k^n$ có $\det J_F$ là một hằng số khác không đều có một nghịch đảo đa thức.
:::

Dixmier đặt câu hỏi cho $A_1$ thành Bài toán 11.1 của [@dixmier1968], dưới dạng sau: nếu $P, Q \in A_1$ thỏa mãn $[P, Q] = 1$, thì $P$ và $Q$ có sinh ra $A_1$ không? Hai dạng này trùng nhau. Một tự đồng cấu được xác định bởi các giá trị $P$ của nó tại $\partial$ và $Q$ tại $x$; theo @def:weya-weyl-algebra, hai giá trị này có thể là bất kỳ cặp nào với $[P, Q] = 1$; và ảnh là đại số con sinh bởi $P$ và $Q$. Keller nêu câu hỏi thứ hai vào năm 1939 [@keller1939]; xem [@gao2026, Section 1]. Với $n = 1$, giả thuyết Jacobi đúng: nếu $F'(x)$ là một hằng số khác không, thì $F$ có bậc $1$ và khả nghịch.

## Từ toán tử đến ánh xạ

Cố định một ánh xạ đa thức $F$ với $\det J_F = c$, một hằng số khác không. Công thức ma trận phụ hợp cho $J_F^{-1} = c^{-1} \operatorname{adj} J_F$, một ma trận có các phần tử là đa thức. Với $i = 1, \dots, n$, ta đặt

$$
D_i = \sum_{l=1}^{n} (J_F^{-1})_{li}(x)\, \partial_l \in A_n(k) .
$$

Qua $\theta$, phần tử $D_i$ trở thành đạo hàm $\sum_l (J_F^{-1})_{li}\, \partial / \partial x_l$ của $k[x_1, \dots, x_n]$. Với các đa thức $g$ và $f$, ta có $[g(x) \partial_l, f(x)] = g\, \frac{\partial f}{\partial x_l}$ theo @eq:weya-leibniz và @lem:weya-brackets. Vậy

$$
[D_i, F_j(x)] = \sum_l (J_F^{-1})_{li}\, \frac{\partial F_j}{\partial x_l} = (J_F J_F^{-1})_{ji} = \delta_{ij} .
$$ {#eq:weya-new-relation}

Các phần tử $F_j(x)$ và $D_i$ thỏa mãn một nửa các hệ thức của @def:weya-weyl-algebra. Định lý tiếp theo chỉ ra rằng chúng thỏa mãn mọi hệ thức đó.

::: theorem thm:weya-dixmier-jacobian (Giả thuyết Dixmier kéo theo giả thuyết Jacobi) {lean="none: Mathlib has no Weyl algebra"}
Cho $k$ là một trường có đặc số $0$, và cho $F \colon k^n \to k^n$ là một ánh xạ đa thức có $\det J_F$ là một hằng số khác không.

1. Có một tự đồng cấu duy nhất $\varphi_F$ của $A_n(k)$ với $\varphi_F(x_i) = F_i(x)$ và $\varphi_F(\partial_i) = D_i$ cho mọi $i$.
2. Nếu $\varphi_F$ là toàn ánh, thì $F$ có một nghịch đảo đa thức.

Do đó giả thuyết Dixmier cho $A_n(k)$ kéo theo giả thuyết Jacobi trong chiều $n$ trên $k$.
:::

Khẳng định cuối là một nhận xét cũ, mà Tsuchimoto liệt kê như một điều đã biết [@tsuchimoto2005, Proposition 7.2]. Ta trình bày chứng minh.

::: proof
(1) Các $F_i(x)$ giao hoán, và @eq:weya-new-relation cho $[D_i, F_j(x)] = \delta_{ij}$. Còn phải chỉ ra $[D_i, D_j] = 0$. Ánh xạ $\theta$ là đơn ánh (@prop:weya-operators), nên chỉ cần chỉ ra rằng $E = \theta([D_i, D_j])$ bằng $0$. Hoán tử của hai đạo hàm là một đạo hàm: khai triển $E(st)$ thì các số hạng chéo triệt tiêu nhau. Ngoài ra $E(F_m) = 0$ với mọi $m$, vì $\theta(D_j)(F_m) = \delta_{jm}$ là một hằng số và đạo hàm triệt tiêu các hằng số. Một đạo hàm của $k[x_1, \dots, x_n]$ được xác định bởi các giá trị của nó tại các $x_l$, nên $E = \sum_l E(x_l)\, \partial / \partial x_l$. Do đó

$$
0 = E(F_m) = \sum_l \frac{\partial F_m}{\partial x_l}\, E(x_l) \quad \text{với mọi } m ,
$$

tức là $J_F v = 0$ với cột $v = (E(x_1), \dots, E(x_n))$. Nhân với $J_F^{-1}$: $v = 0$, và $E = 0$. Bây giờ tính chất của @def:weya-weyl-algebra cho tự đồng cấu duy nhất $\varphi_F$.

(2) Tâm hóa tử của $x_1, \dots, x_n$ trong $A_n(k)$ là $k[x_1, \dots, x_n]$. Thật vậy, nếu $[P, x_i] = 0$ với mọi $i$, thì theo @lem:weya-brackets, mỗi số hạng $c_{ab}\, x^a \partial^b$ của $P$ có $c_{ab} b_i = 0$ với mọi $i$. Trong đặc số $0$, điều này buộc $b = 0$ mỗi khi $c_{ab} \neq 0$.

Giả sử $\varphi_F$ là toàn ánh. Theo @thm:weya-simple nó là đơn ánh, nên nó là một tự đẳng cấu. Một tự đẳng cấu biến tâm hóa tử của một tập lên tâm hóa tử của ảnh của tập đó. Vậy tâm hóa tử của $F_1(x), \dots, F_n(x)$ là $\varphi_F(k[x_1, \dots, x_n])$, tập mọi $g(F_1, \dots, F_n)$ với $g$ là một đa thức. Mỗi $x_l$ giao hoán với các đa thức $F_i(x)$, nên $x_l = G_l(F_1, \dots, F_n)$ với một đa thức $G_l$ nào đó.

Đặt $G = (G_1, \dots, G_n)$, và định nghĩa các tự đồng cấu của vành $k[x_1, \dots, x_n]$ bởi $\alpha(g) = g(F_1, \dots, F_n)$ và $\beta(g) = g(G_1, \dots, G_n)$. Khi đó $\alpha(\beta(x_l)) = G_l(F) = x_l$, nên $\alpha \circ \beta$ là ánh xạ đồng nhất. Ánh xạ $\alpha$ là thu hẹp của $\varphi_F$, nên nó là đơn ánh. Từ $\alpha \circ \beta = \mathrm{id}$, $\alpha$ cũng là toàn ánh, nên $\beta = \alpha^{-1}$ và $\beta \circ \alpha = \mathrm{id}$. Như vậy $F_l(G_1, \dots, G_n) = \beta(\alpha(x_l)) = x_l$ và $G_l(F_1, \dots, F_n) = x_l$. Vậy $G$ là một nghịch đảo đa thức của $F$.

Với khẳng định cuối, cho $F$ thỏa mãn giả thiết của giả thuyết Jacobi. Nếu giả thuyết Dixmier đúng cho $A_n(k)$, thì $\varphi_F$ là một tự đẳng cấu, nên theo (2), $F$ có một nghịch đảo đa thức.
:::

Phần (1) không dùng giả thuyết Dixmier: mọi ánh xạ Keller $F$ cho một tự đồng cấu $\varphi_F$, và theo (2), tự đồng cấu này không là toàn ánh khi $F$ không có nghịch đảo đa thức.

## Một phản ví dụ với ba biến

Levent Alpöge đã thông báo ánh xạ sau vào tháng 7 năm 2026 [@gao2026, Section 1; @ramoshulakdequeiroz2026], và ta lấy nó từ Gao [@gao2026, Theorem 3.3]. Chỉ trong vài ngày, Ramos, Hulak và de Queiroz đã kiểm tra định thức và ba điểm dưới đây bằng trợ lý chứng minh Isabelle [@ramoshulakdequeiroz2026]. Chúng tôi đã kiểm tra lại chúng bằng tay, như dưới đây, và bằng số học chính xác với các chương trình của chương này trong `examples/A18/weyl/`.

Ta viết $x, y, z$ cho $x_1, x_2, x_3$.

::: proposition prop:weya-alpoege-map (Một ánh xạ Keller không có nghịch đảo) {lean="none: Mathlib has MvPolynomial.pderiv and Matrix.det but no Jacobian matrix of a polynomial map; the Compute exercise of this chapter checks the three points"}
Cho $k$ là một trường có đặc số $0$, và cho $F \colon k^3 \to k^3$ có các thành phần

$$
\begin{aligned} F_1 &= (1+xy)^3 z + y^2 (1+xy)(4+3xy), \\ F_2 &= y + 3x(1+xy)^2 z + 3xy^2 (4+3xy), \\ F_3 &= 2x - 3x^2 y - x^3 z . \end{aligned}
$$ {#eq:weya-alpoege-map}

Khi đó $\det J_F = -2$, và

$$
F\bigl(0, 0, -\tfrac14\bigr) = F\bigl(1, -\tfrac32, \tfrac{13}{2}\bigr) = F\bigl(-1, \tfrac32, \tfrac{13}{2}\bigr) = \bigl(-\tfrac14, 0, 0\bigr).
$$

Vậy $F$ không có nghịch đảo đa thức.
:::

::: proof
*Ba điểm.* Thành phần $F_1$ chỉ phụ thuộc vào $x$ và $y$ qua $xy$ và $y^2$, còn $F_2$ và $F_3$ đổi dấu khi $x$ và $y$ đổi dấu. Vậy $F(-x, -y, z) = (F_1, -F_2, -F_3)$, và điểm thứ ba suy ra từ điểm thứ hai. Tại $(0, 0, -\frac14)$, ta được ngay $(-\frac14, 0, 0)$. Tại $(1, -\frac32, \frac{13}{2})$, ta có $xy = -\frac32$, nên $1 + xy = -\frac12$, $4 + 3xy = -\frac12$ và $y^2 = \frac94$. Khi đó

$$
F_1 = -\tfrac18 \cdot \tfrac{13}{2} + \tfrac94 \cdot \tfrac14 = -\tfrac14, \qquad F_2 = -\tfrac32 + \tfrac34 \cdot \tfrac{13}{2} - \tfrac{27}{8} = 0, \qquad F_3 = 2 + \tfrac92 - \tfrac{13}{2} = 0 .
$$

Một ánh xạ có nghịch đảo đa thức $G$ là đơn ánh trên $k^3$, vì $G(F(p)) = p$ với mọi điểm $p$. Ba điểm đôi một khác nhau, nên $F$ không có nghịch đảo đa thức.

*Định thức.* Ta tính trong trường $K = k(x, y, z)$ các hàm hữu tỷ. Các đạo hàm riêng mở rộng lên $K$ theo quy tắc đạo hàm của thương, và quy tắc dây chuyền đúng cho chúng. Đặt

$$
a = xy, \qquad c = 2 - 3xy - x^2 z, \qquad u = 1 + a ,
$$

khi đó $x^2 z = 2 - 3a - c$. Khai triển $u^2 (2 - 3a) = 2 + a - 4a^2 - 3a^3$. Khi đó $(a + 2) - u^2(2 - 3a) = a^2 (4 + 3a)$ và $(4a + 6) - 3u^2 (2 - 3a) = a + 12 a^2 + 9 a^3$, và với hai đồng nhất thức này, ta kiểm tra được rằng

$$
F_1 = \frac{P}{x^2}, \quad F_2 = \frac{Q}{x}, \quad F_3 = x c, \qquad \text{với} \quad P = u(a + 2) - u^3 c, \quad Q = 4a + 6 - 3u^2 c .
$$

Vậy $F = H \circ \sigma$, trong đó $\sigma(x, y, z) = (x, a, c)$ và $H(x, a, c) = (P/x^2,\ Q/x,\ xc)$, với $P$ và $Q$ là các đa thức theo $a$ và $c$. Ma trận $J_\sigma$ có các hàng $(1, 0, 0)$, $(y, x, 0)$ và $(-3y - 2xz, -3x, -x^2)$, nên $\det J_\sigma = -x^3$. Ma trận $J_H$ có các hàng

$$
\Bigl(-\frac{2P}{x^3}, \frac{P_a}{x^2}, \frac{P_c}{x^2}\Bigr), \qquad \Bigl(-\frac{Q}{x^2}, \frac{Q_a}{x}, \frac{Q_c}{x}\Bigr), \qquad (c, 0, x),
$$

trong đó $P_a$ là đạo hàm riêng theo $a$, và tương tự cho các ký hiệu khác. Nhân hàng thứ nhất với $x^3$ và hàng thứ hai với $x^2$, rồi đưa một thừa số $x$ ra khỏi cột thứ hai và cột thứ ba. Ta được $\det J_H = x^{-5} \cdot x^2 \cdot \Delta = x^{-3} \Delta$, trong đó

$$
\Delta = \det \begin{pmatrix} -2P & P_a & P_c \\ -Q & Q_a & Q_c \\ c & 0 & 1 \end{pmatrix}.
$$

Theo quy tắc dây chuyền, $\det J_F = \det J_H \cdot \det J_\sigma = -\Delta$. Bây giờ $P_a = 2a + 3 - 3u^2 c$, $P_c = -u^3$, $Q_a = 4 - 6uc$ và $Q_c = -3u^2$. Khai triển $\Delta$ theo hàng cuối:

$$
\Delta = c\,(P_a Q_c - P_c Q_a) + (Q P_a - 2 P Q_a).
$$

Biểu thức trong ngoặc thứ nhất bằng $-3u^2(2a+3) + 9u^4 c + 4u^3 - 6u^4 c = -(2a + 5) u^2 + 3 u^4 c$, vì $4u - 3(2a + 3) = -(2a + 5)$. Trong ngoặc thứ hai, các số hạng không chứa $c$ là $2(2a+3)^2 - 8u(a+2) = 2$, các số hạng chứa $c$ là $u^2 c\,\bigl(12(a+2) + 8u - 9(2a+3)\bigr) = (2a + 5) u^2 c$, và các số hạng chứa $c^2$ là $9u^4 c^2 - 12 u^4 c^2 = -3u^4 c^2$. Vậy

$$
\Delta = -(2a+5) u^2 c + 3u^4 c^2 + 2 + (2a+5) u^2 c - 3u^4 c^2 = 2,
$$

và $\det J_F = -2$. Cả hai vế đều là đa thức, nên đồng nhất thức đúng trong $k[x, y, z]$.
:::

Thay $F_1$ bằng $-\frac12 F_1$, ta được một ánh xạ với $\det J_F = 1$ mà vẫn không là đơn ánh.

## Giả thuyết Dixmier sai khi n ít nhất là 3

::: theorem thm:weya-dixmier-fails (Phản ví dụ với mọi n ít nhất là 3) {lean="none: Mathlib has no Weyl algebra"}
Cho $k$ là một trường có đặc số $0$ và $n \geq 3$. Cho $F$ là ánh xạ của @prop:weya-alpoege-map, và đặt $F^{(n)} = (F_1, F_2, F_3, x_4, \dots, x_n)$. Khi đó:

1. $F^{(n)}$ là một ánh xạ Keller của $k^n$ không có nghịch đảo đa thức, nên giả thuyết Jacobi trong chiều $n$ sai trên $k$;
2. tự đồng cấu $\varphi = \varphi_{F^{(n)}}$ của $A_n(k)$ là đơn ánh và không là toàn ánh, và ít nhất một trong các phần tử $x_1, x_2, x_3$ không nằm trong ảnh của nó. Vậy giả thuyết Dixmier cho $A_n(k)$ sai.
:::

::: proof
Các hệ số của $F$ là số hữu tỷ, và $\mathbb{Q} \subseteq k$ vì $k$ có đặc số $0$. Vậy $F^{(n)}$ là một ánh xạ đa thức của $k^n$. Ma trận Jacobi của nó chéo khối, với các khối là $J_F$ và ma trận đơn vị cỡ $n - 3$, nên $\det J_{F^{(n)}} = -2$. Ba điểm của @prop:weya-alpoege-map, viết thêm $n - 3$ số không vào sau, có cùng ảnh qua $F^{(n)}$. Vậy $F^{(n)}$ không là đơn ánh và không có nghịch đảo đa thức. Điều này chứng minh (1).

Theo @thm:weya-dixmier-jacobian, $\varphi$ tồn tại và không là toàn ánh, và theo @thm:weya-simple nó là đơn ánh. Với khẳng định cuối, lưu ý rằng $\varphi(x_l) = x_l$ với $l \geq 4$. Giả sử cả $x_1, x_2, x_3$ cũng nằm trong ảnh, tức là $x_l = \varphi(G_l)$ với $G_l \in A_n(k)$ cho mọi $l$. Khi đó $\varphi([G_l, x_j]) = [x_l, F^{(n)}_j] = 0$ với mọi $j$, và $\varphi$ là đơn ánh, nên $G_l$ giao hoán với mọi $x_j$. Theo mô tả tâm hóa tử trong chứng minh của @thm:weya-dixmier-jacobian, $G_l$ là một đa thức, và $x_l = G_l(F^{(n)})$. Lập luận với $\alpha$ và $\beta$ trong chứng minh đó giờ cho ta một nghịch đảo đa thức của $F^{(n)}$, mâu thuẫn với (1).
:::

@fig:weya-dixmier cho thấy hai giả thuyết kéo theo nhau như thế nào với $n$ nhỏ. Chiều ngược lại của @thm:weya-dixmier-jacobian và các câu hỏi còn mở nằm ở @sec:weya-next.

::: figure fig:weya-dixmier {fig=a18-weya-dixmier width=0.8}
Giả thuyết Jacobi $\mathrm{JC}_n$ và giả thuyết Dixmier $\mathrm{DC}_n$ với $n = 1, 2, 3, 4$, vào ngày 2026-12-29. Một mũi tên thẳng đứng $\mathrm{DC}_n \Rightarrow \mathrm{JC}_n$ là @thm:weya-dixmier-jacobian. Một mũi tên xiên $\mathrm{JC}_{2n} \Rightarrow \mathrm{DC}_n$ là định lý Tsuchimoto, mà @sec:weya-next chỉ phát biểu. $\mathrm{JC}_1$ đúng. Các phát biểu với $n \geq 3$ sai, theo @thm:weya-dixmier-fails. $\mathrm{JC}_2$, $\mathrm{DC}_1$ và $\mathrm{DC}_2$ còn mở vào ngày 2026-12-29; với $\mathrm{DC}_1$, một bản thảo khẳng định có một chứng minh.
:::

::: check chk:weya-dixmier
1. Cho $F(x, y) = (x, y + x^2)$, một ánh xạ của $k^2$. Tìm $\det J_F$, các phần tử $D_1, D_2$ của $A_2(k)$, và nghịch đảo của $F$. Kiểm tra rằng $[D_1, F_2] = 0$.
2. Chỉ ra rằng ánh xạ $F$ của @prop:weya-alpoege-map thỏa mãn $F(-x, -y, z) = (F_1, -F_2, -F_3)(x, y, z)$.
3. Vì sao một phản ví dụ cho giả thuyết Jacobi trong chiều $3$ cho một phản ví dụ trong chiều $4$, nhưng không cho một phản ví dụ trong chiều $2$?
:::
