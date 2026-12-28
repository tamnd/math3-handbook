---
title: "Các tích"
source: content/G14-cohomology-of-schemes/02-cech-cohomology/08-cech-products.md
source_hash: "52e5bf71"
translator: agent
reviewed_by: ""
---

## Tích cup

Một dạng bậc $a$ nhân với một dạng còn thiếu bậc $m$ cho ta một dạng còn thiếu bậc $a + m$, hoặc $0$. Đây là tích của một lát cắt với một lớp bậc $1$. Bây giờ ta nhân các lớp thuộc mọi bậc.

::: definition def:cech-cup (Tích cup) {lean="none: định nghĩa được để lại cho một lượt sau, cùng với các kết quả dùng nó"}
Cho $\mathfrak{U} = (U_i)_{i \in I}$ là một phủ mở của một lược đồ $X$, và cho $\mathcal{F}$ và $\mathcal{G}$ là các $\mathcal{O}_X$-môđun. Với $c \in \check{C}_{\mathrm{full}}^p(\mathfrak{U}, \mathcal{F})$ và $c' \in \check{C}_{\mathrm{full}}^q(\mathfrak{U}, \mathcal{G})$, gọi $c \cup c' \in \check{C}_{\mathrm{full}}^{p+q}(\mathfrak{U}, \mathcal{F} \otimes \mathcal{G})$ là đối xích
$$ (c \cup c')_{i_0 \dots i_{p+q}} = c_{i_0 \dots i_p} \otimes c'_{i_p \dots i_{p+q}} , $$ {#eq:cech-cup}
được thu hẹp lên $U_{i_0 \dots i_{p+q}}$. Giả sử $X$ là tách, $\mathcal{F}$ và $\mathcal{G}$ là tựa mạch lạc và $\mathfrak{U}$ là afin. **Tích cup trong đối đồng điều của bó**
$$ \cup : H^p(X, \mathcal{F}) \times H^q(X, \mathcal{G}) \to H^{p+q}(X, \mathcal{F} \otimes \mathcal{G}) $$ {#eq:cech-cup-classes}
là tích của các lớp qua các ánh xạ so sánh $\kappa$.
:::

Chỉ số $i_p$ xuất hiện trong cả hai thừa số. Định nghĩa này có nghĩa vì
$$ d(c \cup c') = dc \cup c' + (-1)^p \, c \cup dc' . $$ {#eq:cech-leibniz}
Thật vậy, các số hạng của $dc \cup c'$ và của $(-1)^p c \cup dc'$ là các số hạng của $d(c \cup c')$ và hai số hạng nữa. Một là số hạng cuối của tích thứ nhất, $(-1)^{p+1}c_{i_0 \dots i_p} \otimes c'_{i_{p+1} \dots i_{p+q+1}}$. Số hạng kia là số hạng đầu của tích thứ hai, và nó là số đối của số hạng vừa nêu. Vậy tích của các đối chu trình là một đối chu trình, và tích đó là một đối bờ nếu một thừa số là một đối bờ.

Các phần của một dãy tăng là dãy tăng. Vậy @eq:cech-cup cũng là một công thức cho các đối xích có thứ tự, và phép thu hẹp từ phức đầy đủ lên phức có thứ tự giữ nguyên các tích. Với phủ của $\mathbb{P}^1$ gồm $U_0$ và $U_1$, một lát cắt $s = (s_0, s_1)$ và một đối xích $c_{01}$ có các tích $(s \cup c)_{01} = s_0 \otimes c_{01}$ và $(c \cup s)_{01} = c_{01} \otimes s_1$.

::: proposition prop:cech-cup (Các quy tắc cho tích cup) {lean="none: phát biểu dùng tích cup của đối đồng điều của bó, mà Mathlib không có"}
Cho $X$ là một lược đồ tách, cho $\mathcal{F}, \mathcal{G}, \mathcal{H}$ là các bó tựa mạch lạc trên $X$, $\alpha \in H^p(X, \mathcal{F})$ và $\beta \in H^q(X, \mathcal{G})$.

1. Tích không phụ thuộc vào phủ afin. Tích là song tuyến tính trên $\Gamma(X, \mathcal{O}_X)$, tự nhiên theo $\mathcal{F}$ và $\mathcal{G}$, và có tính kết hợp. Với một cấu xạ $h : X' \to X$ giữa các lược đồ tách, $h^\ast(\alpha \cup \beta) = h^\ast\alpha \cup h^\ast\beta$.
2. Gọi $\tau : \mathcal{F} \otimes \mathcal{G} \to \mathcal{G} \otimes \mathcal{F}$ là cấu xạ đổi chỗ hai thừa số. Khi đó $\tau(\alpha \cup \beta) = (-1)^{pq} \, \beta \cup \alpha$.
3. Cho $0 \to \mathcal{F}' \to \mathcal{F} \to \mathcal{F}'' \to 0$ là một dãy khớp các bó tựa mạch lạc vẫn khớp sau $\otimes \, \mathcal{G}$. Với $\alpha \in H^p(X, \mathcal{F}'')$, ta có $\delta(\alpha \cup \beta) = \delta(\alpha) \cup \beta$ và $\delta(\beta \cup \alpha) = (-1)^q \, \beta \cup \delta(\alpha)$.
:::

::: proof
*Phần 1.* Công thức @eq:cech-cup giao hoán với các ánh xạ $\lambda^\ast$ của @eq:cech-refine. Hai phủ afin $(U_i)$ và $(V_j)$ có phép làm mịn chung $(U_i \cap V_j)$, và phủ này là afin vì $X$ là tách. Theo @prop:cech-map, $\kappa$ giao hoán với phép làm mịn, và $\kappa$ là một đẳng cấu đối với cả ba phủ. Vậy các tích trùng nhau. Ba quy tắc tiếp theo đúng với các đối xích. Với $h$, ta lấy một phủ afin của $X'$ là một phép làm mịn của $h^{-1}(\mathfrak{U})$, và dùng tính chất rằng $h^\ast$ giao hoán với $\kappa$ và với các phép làm mịn.

*Phần 2.* Đặt $s_p = (-1)^{p(p+1)/2}$, và định nghĩa $\rho : L_p(I) \to L_p(I)$ bởi $\rho(i_0, \dots, i_p) = s_p \, (i_p, \dots, i_0)$. Nếu ta đảo ngược một dãy và bỏ đi một phần tử thì dấu $(-1)^k$ trở thành $(-1)^{p-k}$. Vì $s_p(-1)^p = s_{p-1}$, ta được $\partial\rho = \rho\partial$. Ánh xạ $\rho$ được mang bởi $S(i) = \{i\}$, và $\varepsilon\rho = \varepsilon$. Theo @lem:cech-carried, $\rho^\ast$ đồng luân với ánh xạ đồng nhất, nên nó là ánh xạ đồng nhất trên đối đồng điều. Với các đối xích $c$ và $c'$ có bậc $p$ và $q$, và với $n = p + q$, ta có
$$ \tau\big((\rho^\ast(c \cup c'))_{i_0 \dots i_n}\big) = s_n \, c'_{i_q \dots i_0} \otimes c_{i_n \dots i_q} = s_n s_p s_q \, (\rho^\ast c' \cup \rho^\ast c)_{i_0 \dots i_n} . $$ {#eq:cech-reverse}
Cuối cùng, $\frac{n(n+1)}{2} = \frac{p(p+1)}{2} + \frac{q(q+1)}{2} + pq$, nên $s_ns_ps_q = (-1)^{pq}$.

*Phần 3.* Cho $c''$ là một đối chu trình của $\alpha$ và $b$ là một đối chu trình của $\beta$. Vì việc lấy lát cắt trên các lược đồ afin là khớp, $c''$ là ảnh của một đối xích $c$ có giá trị trong $\mathcal{F}$, còn $dc$ có giá trị trong $\mathcal{F}'$ và đại diện cho $\delta(\alpha)$. Khi đó $c \cup b$ là một nâng của $c'' \cup b$, và $d(c \cup b) = dc \cup b$ vì $db = 0$. Tương tự, $d(b \cup c) = (-1)^q \, b \cup dc$.
:::

::: example ex:cech-pairing (Các dạng và các dạng còn thiếu)
Trên $\mathbb{P}^1_k$, cho $a \geq 0$. Tích
$$ H^0(\mathbb{P}^1_k, \mathcal{O}(a)) \times H^1(\mathbb{P}^1_k, \mathcal{O}(-2-a)) \to H^1(\mathbb{P}^1_k, \mathcal{O}(-2)) $$ {#eq:cech-pairing}
đi vào một không gian có cơ sở $\frac{1}{xy}$. Không gian thứ nhất có cơ sở $x^iy^j$ với $i + j = a$, và không gian thứ hai có cơ sở $x^{-i-1}y^{-j-1}$ với $i + j = a$. Tích của $x^iy^j$ và $x^{-i'-1}y^{-j'-1}$ là $\frac{1}{xy}$ khi $i = i'$. Khi $i \neq i'$, một số mũ của tích lớn hơn hoặc bằng $0$, nên tích là $0$. Hai cơ sở này đối ngẫu với nhau. Vậy mỗi không gian trong hai không gian là không gian đối ngẫu của không gian kia. Đây là trường hợp đầu tiên của một tính đối ngẫu đúng trên mọi không gian xạ ảnh.
:::

## Tích của các lược đồ

Cho $k$ là một trường, cho $X$ và $Y$ là các lược đồ trên $k$, và gọi $\mathrm{pr}_1$ và $\mathrm{pr}_2$ là các phép chiếu của $X \times_k Y$. Với $\mathcal{F}$ trên $X$ và $\mathcal{G}$ trên $Y$, ta viết $\mathcal{F} \boxtimes \mathcal{G} = \mathrm{pr}_1^\ast\mathcal{F} \otimes \mathrm{pr}_2^\ast\mathcal{G}$. Nếu $U = \operatorname{Spec} R$ và $V = \operatorname{Spec} S$ là afin, và $\mathcal{F}$, $\mathcal{G}$ ứng với các môđun $M$, $N$, thì $\mathcal{F} \boxtimes \mathcal{G}$ ứng với
$$ (M \otimes_k S) \otimes_{R \otimes_k S} (R \otimes_k N) = M \otimes_k N . $$ {#eq:cech-box}

Nếu $X$ và $Y$ là tách thì $X \times_k Y$ cũng vậy (@prop:vlc-separated-rules).

::: theorem thm:cech-kunneth (Công thức Künneth) {lean="none: phát biểu dùng tích cup của đối đồng điều của bó, mà Mathlib không có"}
Cho $X$ và $Y$ là các lược đồ tựa compact và tách trên một trường $k$, và cho $\mathcal{F}$ và $\mathcal{G}$ là các bó tựa mạch lạc trên $X$ và $Y$. Với mỗi $n \geq 0$, ánh xạ
$$ \bigoplus_{a+b=n} H^a(X, \mathcal{F}) \otimes_k H^b(Y, \mathcal{G}) \to H^n(X \times_k Y, \mathcal{F} \boxtimes \mathcal{G}) , \qquad \alpha \otimes \beta \mapsto \mathrm{pr}_1^\ast\alpha \cup \mathrm{pr}_2^\ast\beta , $$ {#eq:cech-kunneth}
là một đẳng cấu.
:::

Các tích $U_i \times V_j$ của các tập afin là một phủ afin của $X \times_k Y$. Nhưng phức Čech của phủ này không phải là tích tensor của hai phức Čech: ở bậc $1$, nó có một số hạng cho hai cặp $(i_0, j_0)$, $(i_1, j_1)$ mà cả hai chỉ số đều thay đổi. Kế hoạch là lấy một phức kép trong đó $I$ và $J$ có các dãy riêng. Ta so sánh nó với phức Čech của phủ tích, và ta dùng định lý Künneth cho các phức.

::: proof
*Phức kép.* Cho $\mathfrak{U} = (U_i)_{i \in I}$ và $\mathfrak{V} = (V_j)_{j \in J}$ là các phủ afin hữu hạn của $X$ và $Y$. Đặt $Z = X \times_k Y$, và gọi $\mathfrak{W}$ là phủ của $Z$ gồm các tập $U_i \times V_j$. Với một bó nhóm abel $\mathcal{H}$ trên $Z$, đặt
$$ L^{a,b}(\mathcal{H}) = \prod \mathcal{H}(U_{i_0 \dots i_a} \times V_{j_0 \dots j_b}) , $$ {#eq:cech-double-cover-complex}
lấy trên mọi dãy trong $I^{a+1}$ và $J^{b+1}$, với các vi phân Čech $d_I$ và $d_J$. Phức toàn phần có vi phân $d_I + (-1)^a d_J$. Với $l \in L^{a,b}(\mathcal{H})$ và $n = a + b$, định nghĩa $\Phi(l) \in \check{C}_{\mathrm{full}}^n(\mathfrak{W}, \mathcal{H})$ bởi
$$ \Phi(l)_{(i_0, j_0) \dots (i_n, j_n)} = l_{i_0 \dots i_a ; \, j_a \dots j_n} . $$ {#eq:cech-front-back}
Phép tính đã dùng cho @eq:cech-leibniz chỉ ra rằng $d\Phi(l) = \Phi(d_Il) + (-1)^a\Phi(d_Jl)$. Vậy $\Phi : \operatorname{Tot} L(\mathcal{H}) \to \check{C}_{\mathrm{full}}^\bullet(\mathfrak{W}, \mathcal{H})$ là một cấu xạ phức.

*Ánh xạ $\Phi$ là một tựa đẳng cấu khi $\mathcal{H}$ nhão.* Với $i_0, \dots, i_a$ cố định, phức $L^{a,\bullet}$ là một tích các phức Čech đầy đủ của các phủ của $U_{i_0 \dots i_a} \times Y$ gồm các tập $U_{i_0 \dots i_a} \times V_j$. Theo phần 1 của @thm:grss-cech và theo @prop:cech-alternating, nó chỉ có đối đồng điều $\prod \mathcal{H}(U_{i_0 \dots i_a} \times Y)$, ở bậc $0$. Các nhóm này tạo thành phức Čech đầy đủ của phủ của $Z$ gồm các tập $U_i \times Y$, và phức này chỉ có đối đồng điều $\mathcal{H}(Z)$, ở bậc $0$. Vậy $\mathcal{H}(Z) \to \operatorname{Tot} L(\mathcal{H})$ là một tựa đẳng cấu theo @cor:chcx-rows-qis. Ánh xạ $\mathcal{H}(Z) \to \check{C}_{\mathrm{full}}^\bullet(\mathfrak{W}, \mathcal{H})$ cũng vậy, và $\Phi$ giao hoán với hai ánh xạ này.

*Ánh xạ $\Phi$ là một tựa đẳng cấu khi $\mathcal{H}$ tựa mạch lạc.* Mọi tập trong hai phức đều là afin. Vậy với $\mathcal{H} \to \mathcal{C}^\bullet(\mathcal{H})$, các lát cắt trên mỗi tập đó tạo thành một dãy khớp, theo @thm:cech-affine. Do đó $L(\mathcal{H})$ và $\check{C}_{\mathrm{full}}(\mathfrak{W}, \mathcal{H})$ tựa đẳng cấu với các phức toàn phần có giá trị trong $\mathcal{C}^\bullet(\mathcal{H})$. Trên các phức toàn phần đó, $\Phi$ là một tựa đẳng cấu theo bước vừa rồi và @cor:chcx-rows-qis.

*Tích tensor.* Đặt $\mathcal{H} = \mathcal{F} \boxtimes \mathcal{G}$. Theo @eq:cech-box, và vì $I$ và $J$ là hữu hạn, $L^{a,b}(\mathcal{H}) = \check{C}_{\mathrm{full}}^a(\mathfrak{U}, \mathcal{F}) \otimes_k \check{C}_{\mathrm{full}}^b(\mathfrak{V}, \mathcal{G})$. Với các dấu ở trên, $\operatorname{Tot} L(\mathcal{H})$ là tích tensor của hai phức (@def:chcx-tensor-complex). Mọi môđun trên $k$ là phẳng, và $\operatorname{Tor}_1$ bằng $0$. Vậy theo @thm:exto-kunneth, đối đồng điều của nó là $\bigoplus_{a+b=n} H^a(X, \mathcal{F}) \otimes_k H^b(Y, \mathcal{G})$. Với các đối chu trình $c$ và $c'$, đối xích $\Phi(c \otimes c')$ có các giá trị $c_{i_0 \dots i_a} \otimes c'_{j_a \dots j_n}$. Đây là $\mathrm{pr}_1^\ast c \cup \mathrm{pr}_2^\ast c'$ trên phủ $\mathfrak{W}$. Vậy đẳng cấu này là ánh xạ @eq:cech-kunneth.
:::

::: example ex:cech-quadric (Mặt bậc hai $\mathbb{P}^1 \times \mathbb{P}^1$)
Đặt $\mathcal{O}(a, b) = \mathcal{O}(a) \boxtimes \mathcal{O}(b)$ trên $\mathbb{P}^1_k \times \mathbb{P}^1_k$. Các số của @ex:cech-line cho ta bảng trong @fig:cech-kunneth. Với mỗi cặp $(a, b)$, nhiều nhất một trong các số $h^0, h^1, h^2$ khác $0$, và cả ba số bằng $0$ nếu $a = -1$ hoặc $b = -1$. Chẳng hạn, $h^1(\mathcal{O}(-2, 3)) = h^1(\mathcal{O}(-2)) \cdot h^0(\mathcal{O}(3)) = 1 \cdot 4 = 4$. Trong mọi trường hợp, $h^0 - h^1 + h^2 = (a + 1)(b + 1)$.
:::

::: figure fig:cech-kunneth {fig=g14-cech-kunneth width=0.95}
Các số chiều $h^n(\mathcal{O}(a, b))$ trên $\mathbb{P}^1 \times \mathbb{P}^1$. Các đường thẳng $a = -1$ và $b = -1$ chỉ có các số không. Chúng cắt mặt phẳng của các cặp $(a, b)$ thành bốn phần. Trong phần trên bên phải, chỉ $h^0$ khác $0$, trong phần dưới bên trái, chỉ $h^2$ khác $0$, và trong hai phần còn lại, chỉ $h^1$ khác $0$.
:::

Với hai đường cong $C_1$ và $C_2$ trên $k$ có $h^0(\mathcal{O}) = 1$ và có $h^1(\mathcal{O}) = g_1$ và $g_2$, mặt $C_1 \times C_2$ có $h^1(\mathcal{O}) = g_1 + g_2$ và $h^2(\mathcal{O}) = g_1g_2$.

::: check chk:cech-products

1. Cho $\alpha \in H^1(X, \mathcal{L})$, trong đó $\mathcal{L}$ là một phân thớ đường trên một lược đồ tách $X$ trên một trường có $2 \neq 0$. Chỉ ra rằng $\alpha \cup \alpha = 0$ trong $H^2(X, \mathcal{L}^{\otimes 2})$. Ở đây $\tau$ là ánh xạ nào?
2. Tính $h^0, h^1, h^2$ của $\mathcal{O}(2, -4)$, $\mathcal{O}(-3, -3)$ và $\mathcal{O}(-1, 7)$ trên $\mathbb{P}^1 \times \mathbb{P}^1$.
3. Trên $\mathbb{P}^1 \times \mathbb{P}^1 \times \mathbb{P}^1$, xét bó $\mathcal{O}(-2) \boxtimes \mathcal{O}(-2) \boxtimes \mathcal{O}(1)$. Đối đồng điều khác $0$ ở bậc nào, và số chiều của nó là bao nhiêu?
:::
