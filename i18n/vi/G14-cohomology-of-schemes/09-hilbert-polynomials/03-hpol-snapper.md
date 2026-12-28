---
title: "Nhiều phân thớ đường"
source: content/G14-cohomology-of-schemes/09-hilbert-polynomials/03-hpol-snapper.md
source_hash: "0265825c"
translator: agent
reviewed_by: ""
---

## Một đa thức hai biến

Đặt $X = \mathbb{P}^1_k \times_k \mathbb{P}^1_k$. Theo phần 3 của @prop:sfin-euler, các phân thớ đường $\mathcal{O}(a, b)$ trên $X$ có
$$ \chi(\mathcal{O}(a, b)) = (a + 1)(b + 1) = ab + a + b + 1 . $$ {#eq:hpol-quadric}
Đây là một đa thức theo hai số mũ của $\mathcal{O}(1, 0)$ và $\mathcal{O}(0, 1)$ (@fig:hpol-snapper). Bậc của nó là $2$, bằng số chiều của $X$. Hệ số của $ab$ là $1$. Một đường thẳng thuộc họ đường thẳng thứ nhất và một đường thẳng thuộc họ đường thẳng thứ hai cắt nhau tại một điểm, và ta sẽ thấy rằng đây là cùng một con số.

::: figure fig:hpol-snapper {fig=g14-hpol-snapper width=0.75}
Các giá trị $\chi(\mathcal{O}(a, b)) = (a + 1)(b + 1)$ trên $\mathbb{P}^1 \times \mathbb{P}^1$ tại các điểm $(a, b)$ của lưới. Chúng bằng $0$ trên các đường thẳng $a = -1$ và $b = -1$, dương trong hai trong số bốn miền và âm trong hai miền còn lại.
:::

::: theorem thm:hpol-snapper (Snapper) {lean="none: Mathlib không có đặc trưng Euler của một bó mạch lạc"}
Cho $X$ là một lược đồ riêng trên một trường $k$, cho $\mathcal{F}$ là một bó mạch lạc trên $X$, và cho $\mathcal{L}_1, \dots, \mathcal{L}_r$ là các bó khả nghịch trên $X$, với $r \geq 1$. Khi đó có đúng một đa thức $P \in \mathbb{Q}[z_1, \dots, z_r]$ thỏa mãn
$$ P(m_1, \dots, m_r) = \chi(X, \mathcal{F} \otimes \mathcal{L}_1^{m_1} \otimes \dots \otimes \mathcal{L}_r^{m_r}) \qquad \text{với mọi } m \in \mathbb{Z}^r . $$ {#eq:hpol-snapper}
Đa thức này nhận giá trị nguyên, và bậc toàn phần của nó nhiều nhất là $\dim\operatorname{Supp}\mathcal{F}$.
:::

Ta gọi $P$ là **đa thức Snapper** của $\mathcal{F}$ và $\mathcal{L}_1, \dots, \mathcal{L}_r$. Ở đây $X$ không nhất thiết là xạ ảnh, và ta không giả thiết tính dương nào của các $\mathcal{L}_i$. Vì vậy có thể không có lát cắt nào để cắt $X$. Trong chứng minh, ta thay siêu phẳng bằng hai iđêan.

::: proof
Một đa thức bằng $0$ trên $\mathbb{Z}^r$ thì bằng $0$, nên có nhiều nhất một đa thức như vậy. Với $m \in \mathbb{Z}^r$, đặt $\mathcal{L}^m = \mathcal{L}_1^{m_1} \otimes \dots \otimes \mathcal{L}_r^{m_r}$. Ta cố định $r$. Với một số nguyên $d \geq -1$, gọi $E(d)$ là khẳng định sau. Cho $Y$ là một $k$-lược đồ riêng có số chiều nhiều nhất là $d$, cho $\mathcal{G}$ là một bó mạch lạc trên $Y$, và cho $\mathcal{L}_1, \dots, \mathcal{L}_r$ là các bó khả nghịch trên $Y$. Khi đó hàm $m \mapsto \chi(Y, \mathcal{G} \otimes \mathcal{L}^m)$ là một đa thức có bậc nhiều nhất là $d$. Với $d = -1$, lược đồ $Y$ rỗng, và hàm này bằng $0$. Cho $d \geq 0$ và giả sử $E(d - 1)$ đúng.

*Quy về các lược đồ nguyên.* Cố định $Y$ và các $\mathcal{L}_i$. Gọi $\mathcal{C}$ là lớp các bó mạch lạc $\mathcal{G}$ trên $Y$ sao cho hàm này là một đa thức có bậc nhiều nhất là $d$. Ta dùng phép tháo gỡ (@lem:sfin-devissage). Phép xoắn với $\mathcal{L}^m$ giữ cho các dãy vẫn khớp và $\chi$ là cộng tính, nên $\mathcal{C}$ thỏa mãn điều kiện (a). Đối với điều kiện (b), cho $Z \subseteq Y$ là một lược đồ con đóng nguyên. Ta chỉ ra rằng $\mathcal{O}_Z$ thuộc $\mathcal{C}$. Theo @prop:cech-projection và phần 4 của @prop:sfin-euler, ta có thể tính trên $Z$, với các thu hẹp của các $\mathcal{L}_i$. Nếu $\dim Z < d$ thì $E(d - 1)$ áp dụng được cho $Z$. Bây giờ giả sử $\dim Z = d$.

*Hai iđêan.* Cho $\mathcal{M}$ là một trong các bó $\mathcal{L}_j|_Z$, và gọi $K$ là trường hàm của $Z$. Thớ của bó $\mathcal{M}$ tại điểm tổng quát là một $K$-không gian vectơ có số chiều $1$. Ta chọn một cơ sở, và khi đó $\mathcal{M}$ là một bó con của bó hằng $K$ trên $Z$. Trên một tập mở afin nhỏ $\operatorname{Spec} A$, ta có $\mathcal{M} = A \cdot \frac{g}{h}$ với $g, h \in A$ khác $0$. Đặt
$$ \mathcal{I} = \{ f \in \mathcal{O}_Z : f\mathcal{M} \subseteq \mathcal{O}_Z \} . $$
Trên $\operatorname{Spec} A$, đây là iđêan gồm mọi $f \in A$ với $fg \in hA$. Nó là một iđêan mạch lạc, và nó chứa $h \neq 0$. Tích $\mathcal{J} = \mathcal{I}\mathcal{M} \cong \mathcal{I} \otimes \mathcal{M}$ bên trong $K$ cũng là một iđêan mạch lạc khác không của $\mathcal{O}_Z$. Ta xoắn hai dãy khớp với $\mathcal{L}^m$ và được
$$ \begin{gathered} 0 \to \mathcal{I} \otimes \mathcal{M} \otimes \mathcal{L}^m \to \mathcal{M} \otimes \mathcal{L}^m \to \mathcal{O}_Z/\mathcal{I} \otimes \mathcal{M} \otimes \mathcal{L}^m \to 0 , \\ 0 \to \mathcal{J} \otimes \mathcal{L}^m \to \mathcal{L}^m|_Z \to \mathcal{O}_Z/\mathcal{J} \otimes \mathcal{L}^m \to 0 . \end{gathered} $$
Các số hạng bên trái đẳng cấu với nhau. Vậy với $f(m) = \chi(Z, \mathcal{L}^m|_Z)$, ta được
$$ f(m + e_j) - f(m) = \chi(\mathcal{O}_Z/\mathcal{I} \otimes \mathcal{L}^{m + e_j}) - \chi(\mathcal{O}_Z/\mathcal{J} \otimes \mathcal{L}^m) . $$ {#eq:hpol-two-ideals}
Các lược đồ con đóng của $\mathcal{I}$ và $\mathcal{J}$ không phải là toàn bộ $Z$, nên số chiều của chúng nhiều nhất là $d - 1$. Theo $E(d - 1)$, vế phải là một đa thức có bậc nhiều nhất là $d - 1$. Điều này đúng với mọi $j$. Theo @lem:hpol-numerical, $f$ là một đa thức nhận giá trị nguyên có bậc nhiều nhất là $d$. Vậy $\mathcal{O}_Z$ thuộc $\mathcal{C}$, và ta suy ra $E(d)$.

*Kết thúc.* Với $\mathcal{F} = 0$, đa thức là $0$. Giả sử $\mathcal{F} \neq 0$. Linh hóa tử của $\mathcal{F}$ xác định một lược đồ con đóng $j : Y \to X$ có các điểm là các điểm của $\operatorname{Supp}\mathcal{F}$, và $\mathcal{F} = j_\ast j^\ast\mathcal{F}$. Ta áp dụng $E(\dim Y)$ cho $j^\ast\mathcal{F}$ và các $j^\ast\mathcal{L}_i$, cùng với @prop:cech-projection như trước.
:::

Với $r = 1$ và $\mathcal{L}$ rất dồi dào, đây lại là @thm:hpol-polynomial, nhưng ở đó bậc được xác định chính xác. Nói chung bậc có thể nhỏ hơn: với $\mathcal{L} = \mathcal{O}_X$, đa thức là một hằng số.

## Các số giao

::: definition def:hpol-intersection (Số giao) {lean="none: Mathlib không có đặc trưng Euler của một bó mạch lạc"}
Cho $X$ là một lược đồ riêng trên một trường $k$, $\mathcal{F}$ là một bó mạch lạc trên $X$ và $n \geq 0$ là một số nguyên với $n \geq \dim\operatorname{Supp}\mathcal{F}$. **Số giao của các phân thớ đường** $\mathcal{L}_1, \dots, \mathcal{L}_n$ trên $\mathcal{F}$ là hệ số của $z_1z_2 \cdots z_n$ trong đa thức Snapper của $\mathcal{F}$ và $\mathcal{L}_1, \dots, \mathcal{L}_n$. Ta viết số này là $(\mathcal{L}_1 \cdots \mathcal{L}_n \cdot \mathcal{F})$. Với $n = 0$, nó là $\chi(\mathcal{F})$. Với một lược đồ con đóng $Z$, ta viết $(\mathcal{L}_1 \cdots \mathcal{L}_n \cdot Z)$ thay cho $(\mathcal{L}_1 \cdots \mathcal{L}_n \cdot \mathcal{O}_Z)$, và viết $(\mathcal{L}_1 \cdots \mathcal{L}_n)$ khi $Z = X$. Nếu mọi $\mathcal{L}_i$ đều bằng $\mathcal{L}$, ta viết $(\mathcal{L}^n \cdot \mathcal{F})$.
:::

Từ @eq:hpol-quadric, ta đọc ra $(\mathcal{O}(1, 0) \cdot \mathcal{O}(0, 1)) = 1$. Công thức tiếp theo cho thấy các số giao là số nguyên.

::: proposition prop:hpol-intersection (Các quy tắc cho số giao) {lean="none: Mathlib không có đặc trưng Euler của một bó mạch lạc"}
Cho $X$, $\mathcal{F}$, $n$ và $\mathcal{L}_1, \dots, \mathcal{L}_n$ như trong định nghĩa, với $n \geq 1$.

1. Ta có
$$ (\mathcal{L}_1 \cdots \mathcal{L}_n \cdot \mathcal{F}) = \sum_{I \subseteq \{1, \dots, n\}}(-1)^{\lvert I\rvert}\chi\Bigl(\mathcal{F} \otimes \bigotimes_{i \in I}\mathcal{L}_i^{-1}\Bigr) . $$ {#eq:hpol-alternating}
Nói riêng, số giao là một số nguyên.

2. Số giao không phụ thuộc vào thứ tự của các $\mathcal{L}_i$. Nó cộng tính theo từng $\mathcal{L}_i$: với một bó khả nghịch $\mathcal{L}_1'$, ta có $((\mathcal{L}_1 \otimes \mathcal{L}_1')\,\mathcal{L}_2 \cdots \mathcal{L}_n \cdot \mathcal{F}) = (\mathcal{L}_1\mathcal{L}_2 \cdots \mathcal{L}_n \cdot \mathcal{F}) + (\mathcal{L}_1'\mathcal{L}_2 \cdots \mathcal{L}_n \cdot \mathcal{F})$.
3. Nếu $n > \dim\operatorname{Supp}\mathcal{F}$ thì số giao bằng $0$. Với một dãy khớp $0 \to \mathcal{F}' \to \mathcal{F} \to \mathcal{F}'' \to 0$ các bó mạch lạc, số giao trên $\mathcal{F}$ là tổng của các số giao trên $\mathcal{F}'$ và $\mathcal{F}''$.
4. Giả sử $\dim X \leq n$, và cho $D$ là một ước Cartier hữu hiệu trên $X$. Khi đó $\dim D \leq n - 1$ và
$$ (\mathcal{L}_1 \cdots \mathcal{L}_{n-1} \cdot \mathcal{O}_X(D)) = (\mathcal{L}_1|_D \cdots \mathcal{L}_{n-1}|_D) , $$ {#eq:hpol-cut-divisor}
trong đó vế phải là một số giao trên $D$.

5. Với một bó khả nghịch $\mathcal{L}$ trên $X$, hệ số của $z^n$ trong đa thức $\chi(\mathcal{F} \otimes \mathcal{L}^z)$ là $(\mathcal{L}^n \cdot \mathcal{F})/n!$. Nếu $\mathcal{L}$ rất dồi dào và $n = \dim\operatorname{Supp}\mathcal{F}$, thì $(\mathcal{L}^n \cdot \mathcal{F})$ là bậc của $\mathcal{F}$, và số này dương.
6. Nếu $X$ là một đường cong theo nghĩa của Chương 6 (khác rỗng và xạ ảnh, với mọi thành phần bất khả quy có số chiều $1$), thì $(\mathcal{L}) = \deg\mathcal{L}$. Trên một mặt theo nghĩa của Chương 7, số $(\mathcal{L}\mathcal{M})$ là số giao $\mathcal{L} \cdot \mathcal{M}$ của @def:rrsf-intersection.
:::

::: proof

1. Với một đa thức $g$, đặt $(\nabla_ig)(z) = g(z) - g(z - e_i)$. Toán tử $\nabla_i$ biến một đơn thức không chứa $z_i$ thành $0$. Đơn thức duy nhất có bậc nhiều nhất là $n$ và chứa tất cả $z_1, \dots, z_n$ là $z_1 \cdots z_n$. Vậy $\nabla_1 \cdots \nabla_n$ biến một đa thức có bậc nhiều nhất là $n$ thành hằng số bằng hệ số của $z_1 \cdots z_n$ trong đa thức đó. Với đa thức Snapper $P$, giá trị của $\nabla_1 \cdots \nabla_nP$ tại $0$ là vế phải.

2. Khẳng định thứ nhất suy ra từ định nghĩa. Đối với khẳng định thứ hai, gọi $P(u, v, z_2, \dots, z_n)$ là đa thức Snapper của $\mathcal{F}$ và $n + 1$ bó $\mathcal{L}_1, \mathcal{L}_1', \mathcal{L}_2, \dots, \mathcal{L}_n$. Bậc của nó nhiều nhất là $n$. Với $v = 0$ và với $u = 0$, ta được các đa thức của hai số ở vế phải. Với $u = v = z_1$, ta được đa thức của vế trái. Trong đa thức này, đơn thức $z_1z_2 \cdots z_n$ chỉ đến từ $uz_2 \cdots z_n$ và từ $vz_2 \cdots z_n$. Vậy hệ số của nó là tổng của hai hệ số này.

3. Trong trường hợp thứ nhất, bậc của đa thức Snapper nhỏ hơn $n$. Khẳng định thứ hai suy ra từ phần 1, vì $\chi$ là cộng tính.

4. Tại một điểm $x \in D$, ước được cho bởi một phương trình trong $\mathcal{O}_{X,x}$ không phải là ước của không. Vậy $\dim\mathcal{O}_{D,x} = \dim\mathcal{O}_{X,x} - 1$ theo @prop:hsam-hypersurface, và $\dim D \leq n - 1$. Với $I \subseteq \{1, \dots, n - 1\}$, đặt $\mathcal{N}_I = \bigotimes_{i \in I}\mathcal{L}_i^{-1}$. Bó iđêan của $D$ là $\mathcal{O}_X(D)^{-1}$. Ta lấy tích tensor của $0 \to \mathcal{O}_X(D)^{-1} \to \mathcal{O}_X \to \mathcal{O}_D \to 0$ với $\mathcal{N}_I$. Trong tổng ở phần 1, các số hạng ứng với $I$ và với $I \cup \{n\}$ cùng nhau cho ta
$$ (-1)^{\lvert I\rvert}\bigl(\chi(\mathcal{N}_I) - \chi(\mathcal{N}_I \otimes \mathcal{O}_X(D)^{-1})\bigr) = (-1)^{\lvert I\rvert}\chi(\mathcal{N}_I|_D) . $$
Tổng trên mọi $I$ là số giao trên $D$.

5. Gọi $cz^n$ là hạng tử bậc $n$ của $\chi(\mathcal{F} \otimes \mathcal{L}^z)$. Đa thức Snapper ứng với $n$ bản sao của $\mathcal{L}$ là đa thức này tại $z = z_1 + \dots + z_n$. Hệ số của $z_1 \cdots z_n$ trong $c(z_1 + \dots + z_n)^n$ là $n!\,c$, và các hạng tử bậc thấp hơn không đóng góp gì. Khẳng định thứ hai là @thm:hpol-polynomial.

6. Với $n = 1$, phần 1 cho ta $(\mathcal{L}) = \chi(\mathcal{O}_X) - \chi(\mathcal{L}^{-1}) = -\deg\mathcal{L}^{-1} = \deg\mathcal{L}$ theo @def:rrcv-degree và @thm:rrcv-degree. Với $n = 2$, phần 1 là công thức @eq:rrsf-intersection.
:::

Phần 4 không đặt điều kiện nào lên vị trí của $D$. Chẳng hạn, $D$ có thể là một thành phần của các ước của những $\mathcal{L}_i$ khác. Nếu mọi $\mathcal{L}_i = \mathcal{O}_X(D_i)$ và các ước $D_i$ cắt nhau một cách tốt, thì phần 4 cắt $X$ xuống thành một lược đồ hữu hạn, và số giao là số chiều trên $k$ của vành của lược đồ đó.

::: example ex:hpol-products (Các không gian xạ ảnh và mặt bậc hai)

1. Trên $\mathbb{P}^n_k$, đặt $\mathcal{L}_i = \mathcal{O}(d_i)$. Đa thức Snapper là $\binom{d_1z_1 + \dots + d_nz_n + n}{n}$. Phần bậc $n$ của nó là $\frac{1}{n!}(d_1z_1 + \dots + d_nz_n)^n$. Vậy $(\mathcal{O}(d_1) \cdots \mathcal{O}(d_n)) = d_1d_2 \cdots d_n$, con số trong định lý Bézout.
2. Trên $\mathbb{P}^1_k \times_k \mathbb{P}^1_k$, lấy $\mathcal{L}_1 = \mathcal{O}(a, b)$ và $\mathcal{L}_2 = \mathcal{O}(c, d)$. Đa thức là $(az_1 + cz_2 + 1)(bz_1 + dz_2 + 1)$, và $(\mathcal{O}(a, b) \cdot \mathcal{O}(c, d)) = ad + bc$. Vậy $\mathcal{O}(1, 0)$ có số tự giao $0$, và $(\mathcal{O}(a, b)^2) = 2ab$. Với $\mathcal{O}(1, 1)$, số này là $2$, bậc của mặt bậc hai.
:::

::: example ex:hpol-bundle (Bậc của một phân thớ xạ ảnh)
Cho $C$ là một đường cong xạ ảnh trơn trên $k$, cho $\mathcal{L}$ và $\mathcal{M}$ là các bó khả nghịch trên $C$ có bậc lần lượt là $l$ và $l'$, và đặt $\mathcal{E} = \mathcal{L} \oplus \mathcal{M}$. Xét $\pi : X = \mathbb{P}(\mathcal{E}) \to C$ và $m \geq 0$. Theo @thm:cpsp-projective-bundle, $\pi_\ast\mathcal{O}(m)$ là $\operatorname{Sym}^m\mathcal{E} = \bigoplus_{i=0}^m\mathcal{L}^i \otimes \mathcal{M}^{m-i}$, và các ảnh trực tiếp bậc cao bằng $0$. Vậy theo @cor:shfc-leray,
$$ \chi(X, \mathcal{O}(m)) = \sum_{i=0}^m\bigl(il + (m - i)l' + \chi(\mathcal{O}_C)\bigr) = \frac{m(m + 1)}{2}(l + l') + (m + 1)\chi(\mathcal{O}_C) . $$
Hệ số của $m^2$ là $\frac{1}{2}(l + l')$. Do đó $(\mathcal{O}(1)^2) = l + l' = \deg\mathcal{E}$ theo phần 5. Nếu $\mathcal{O}(1)$ rất dồi dào thì $X$ có bậc $\deg\mathcal{E}$ trong phép nhúng này. Với $C = \mathbb{P}^1$ và $\mathcal{E} = \mathcal{O}(1) \oplus \mathcal{O}(1)$, đây lại là mặt bậc hai, có bậc $2$. Nếu $k$ đóng đại số và $C$ liên thông, thì @prop:rrsf-ruled cho ta $(\mathcal{O}(1)^2) = \deg\mathcal{E}$ với mọi $\mathcal{E}$ có hạng $2$.
:::

## Một tiêu chuẩn số cho tính dồi dào

Nếu $\mathcal{L}$ dồi dào trên $X$ thì $(\mathcal{L}^d \cdot Z) > 0$ với mỗi lược đồ con đóng nguyên $Z$ có số chiều $d \geq 1$ (@exr:hpol-ample). Bài tập đó giả sử $X$ xạ ảnh, và đây không phải là một hạn chế: một lược đồ riêng trên một trường có một bó khả nghịch dồi dào thì là xạ ảnh (@thm:lbd-ample, @prop:prj-quasi-proper). Chiều ngược lại cũng đúng.

::: theorem thm:hpol-nakai (Tiêu chuẩn Nakai) {lean="none: Mathlib không có các bó dồi dào"}
Cho $X$ là một lược đồ riêng trên một trường đóng đại số, và $\mathcal{L}$ là một bó khả nghịch trên $X$. Khi đó $\mathcal{L}$ dồi dào khi và chỉ khi $(\mathcal{L}^{\dim Z} \cdot Z) > 0$ với mỗi lược đồ con đóng nguyên $Z \subseteq X$ có số chiều dương.
:::

Ta không chứng minh định lý này ở đây, và không chứng minh nào trong chương này dùng đến nó. Fujino và Miyamoto chứng minh định lý này, thậm chí cho các phân thớ đường có hệ số thực [@fujinomiyamoto2022, Định lý 1.3]. Về chi tiết của tiêu chuẩn cho các phân thớ đường, họ dẫn tới Kleiman [@kleiman1966]. Trường hợp các mặt là @thm:rrsf-nakai-moishezon, có kèm chứng minh. Ta cần điều kiện trên mọi $Z$, chứ không chỉ điều kiện cho $Z = X$: trên mặt bậc hai, $\mathcal{O}(-1, -1)$ có số tự giao $2$.

::: check chk:hpol-snapper

1. Đa thức Snapper của $\mathcal{O}_X$ và $\mathcal{O}_X(1)$, $\mathcal{O}_X(1)$ đối với một đường bậc ba phẳng $X$ là gì? Phần nào của nó là một số giao?
2. Tính $(\mathcal{O}(1, 2) \cdot \mathcal{O}(3, 1))$ trên $\mathbb{P}^1 \times \mathbb{P}^1$.
3. Vì sao phần 2 của mệnh đề cho ta $(\mathcal{L}_1^{-1}\mathcal{L}_2 \cdots \mathcal{L}_n \cdot \mathcal{F}) = -(\mathcal{L}_1\mathcal{L}_2 \cdots \mathcal{L}_n \cdot \mathcal{F})$?
:::
