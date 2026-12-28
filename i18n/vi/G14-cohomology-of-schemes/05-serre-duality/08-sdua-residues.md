---
title: "Thặng dư và vết trên một đường cong"
source: content/G14-cohomology-of-schemes/05-serre-duality/08-sdua-residues.md
source_hash: "096a7ca8"
translator: agent
reviewed_by: ""
---

## H¹ qua các phần chính

Vết $H^n(X, \omega^\circ_X) \to k$ đến từ một cách chọn bên trong một chứng minh. Với các đường cong, ta có thể viết nó ra. Trong mục này, $k$ là một trường đóng đại số có đặc số tùy ý, và $C$ là một đường cong xạ ảnh trơn nguyên trên $k$ với trường hàm $K$ và điểm tổng quát $\eta$. Chữ $P$ luôn chỉ một điểm đóng của $C$. Ta viết $\Omega = \Omega_C = \omega_C$, và viết $\Omega_K$ cho thớ của nó tại $\eta$, tức là các dạng vi phân hữu tỉ, gọi tắt là các dạng hữu tỉ.

Cho $\mathcal{E}$ là một bó tự do địa phương hạng hữu hạn trên $C$. Thớ $\mathcal{E}_\eta$ là một không gian vectơ trên $K$, và mỗi $\mathcal{E}_P$ là một nhóm con của nó. *Phần chính* của $e \in \mathcal{E}_\eta$ tại $P$ là lớp của $e$ trong $\mathcal{E}_\eta/\mathcal{E}_P$. Với $\mathcal{E} = \mathcal{O}_C$, phần chính ghi lại các số hạng cực của một hàm tại $P$.

::: proposition prop:sdua-repartitions (Đối đồng điều qua các phần chính) {lean="none: không có trong Mathlib ở phiên bản được cố định"}
Cho $C$ là một đường cong xạ ảnh trơn nguyên trên một trường đóng đại số, và $\mathcal{E}$ là một bó tự do địa phương hạng hữu hạn trên $C$. Có một dãy khớp
$$ 0 \to H^0(C, \mathcal{E}) \to \mathcal{E}_\eta \to \bigoplus_{P \in C} \mathcal{E}_\eta/\mathcal{E}_P \xrightarrow{\ \delta\ } H^1(C, \mathcal{E}) \to 0 . $$ {#eq:sdua-repartitions}
Dãy này tự nhiên theo $\mathcal{E}$.
:::

::: proof
Ta cũng dùng $\mathcal{E}_\eta$ để chỉ bó hằng tương ứng. Bó $\mathcal{Q} = \mathcal{E}_\eta/\mathcal{E}$ có thớ $\mathcal{E}_\eta/\mathcal{E}_P$ tại $P$ và thớ $0$ tại $\eta$. Một lát cắt của $\mathcal{E}_\eta$ thuộc $\mathcal{E}_P$ với mọi $P$ trừ ra hữu hạn điểm. Vậy các lát cắt của $\mathcal{Q}$ trên một tập mở $U$ là các phần tử của $\bigoplus_{P \in U} \mathcal{E}_\eta/\mathcal{E}_P$. Điều này cho thấy $\mathcal{Q}$ là nhão. Bó hằng là nhão, vì $C$ bất khả quy. Vậy $0 \to \mathcal{E} \to \mathcal{E}_\eta \to \mathcal{Q} \to 0$ là một giải thức nhão, và các lát cắt toàn cục của nó tính $H^\bullet(C, \mathcal{E})$ theo @thm:drvf-flasque. $\square$
:::

Vậy $H^1(C, \mathcal{E})$ là trở ngại của bài toán Mittag-Leffler: ta cho trước các phần chính tại hữu hạn điểm và tìm một lát cắt toàn cục có các phần chính này (@fig:sdua-repartition). Với $\mathcal{E} = \mathcal{O}_C(D)$, nhóm này là thương $\mathcal{R}/(\mathcal{R}(D) + K)$ của không gian các [[repartition|phân bố]] trong G7 (@def:cdiv-repartition).

::: figure fig:sdua-repartition {fig=g14-sdua-repartition width=0.95}
Các phần chính tại ba điểm của một đường cong. Chúng lập thành một phần tử của $\bigoplus_P K/\mathcal{O}_{C, P}$. Các hàm toàn cục cho ta một số trong các phần tử này, còn các phần tử khác cho ta các lớp trong $H^1(C, \mathcal{O}_C)$.
:::

## Thặng dư trong mọi đặc số

Cho $t$ là một tham số địa phương tại $P$. Khi đó $\Omega_{C, P} = \mathcal{O}_{C, P}dt$ và $\Omega_K = K dt$. Đầy đủ hóa của $\mathcal{O}_{C, P}$ là $k[[t]]$, nên $K \subset k((t))$. Với $\omega = h \, dt$ và $h = \sum_i a_it^i$, thặng dư là
$$ \operatorname{Res}_P\omega = a_{-1} . $$ {#eq:sdua-residue}
Thặng dư bằng $0$ với $\omega \in \Omega_{C, P}$, nên nó chỉ phụ thuộc vào phần chính của $\omega$.

Thặng dư không phụ thuộc vào $t$. Cho $s$ là một tham số khác, $t = c_1s + c_2s^2 + \cdots$ với $c_1 \neq 0$. Ta viết $\frac{dt}{ds} = c_1 + 2c_2s + \cdots$ cho đạo hàm của chuỗi này. Khi đó $dt = \frac{dt}{ds}ds$ trong $\Omega_K$. Thật vậy, với mỗi $n$, hiệu của $t$ và $c_1s + \cdots + c_ns^n$ thuộc $s^{n+1}\mathcal{O}_{C, P}$, nên vi phân của hiệu này thuộc $s^n\Omega_{C, P}$. Vậy hai vế trùng nhau modulo mọi lũy thừa của $s$.

Cho $h = \sum_i a_it^i$ như trước. Các số hạng với $i \geq 0$ có tổng là một chuỗi lũy thừa theo $s$, và chúng không đóng góp gì. Chỉ còn lại hữu hạn số hạng. Vậy do tính tuyến tính, ta cần hệ số của $s^{-1}$ trong $t^i\frac{dt}{ds}$ với $i < 0$. Với $i = -1$, viết $t = sv$ với $v(0) \neq 0$. Khi đó $\frac{1}{t}\frac{dt}{ds} = \frac{1}{s} + \frac{1}{v}\frac{dv}{ds}$, và hệ số là $1$. Với $i \leq -2$, hệ số phải bằng $0$. Hệ số này là một đa thức với hệ số nguyên theo $c_1^{-1}, c_1, c_2, \dots$, và đa thức ấy là như nhau trên mọi trường. Vậy ta tính nó trên vành $\mathbb{Z}[c_1^{\pm 1}, c_2, \dots]$ với các biến $c_j$. Ở đó $(i + 1)t^i\frac{dt}{ds} = \frac{d}{ds}t^{i+1}$, và một đạo hàm không có số hạng $s^{-1}$. Vành này không có ước của không và $i + 1 \neq 0$, nên hệ số bằng $0$. Trong đặc số $p$, ta không thể trực tiếp chia cho $i + 1$. Đường vòng qua $\mathbb{Z}$ giúp ta làm được điều đó.

::: example ex:sdua-residues (Một dạng, ba đặc số)
Cho $\omega = \frac{dz}{z^3 - z}$ trên $\mathbb{P}^1_k$. Nếu $\operatorname{char} k \neq 2$ thì dạng này có các cực điểm đơn tại $0$, $1$ và $-1$. Tại $a$, thặng dư là $\frac{1}{3a^2 - 1}$. Tại $\infty$, với $u = 1/z$ ta được $\omega = -\frac{u\,du}{1 - u^2}$, và ở đó không có cực điểm.

| đặc số | $\operatorname{Res}_0$ | $\operatorname{Res}_1$ | $\operatorname{Res}_{-1}$ | tổng |
| --- | --- | --- | --- | --- |
| $0$ | $-1$ | $\frac{1}{2}$ | $\frac{1}{2}$ | $0$ |
| $3$ | $-1$ | $-1$ | $-1$ | $-3 = 0$ |
| $5$ | $-1$ | $3$ | $3$ | $5 = 0$ |

Trong đặc số $2$, các điểm $1$ và $-1$ là cùng một điểm, với một cực điểm cấp $2$. Các thặng dư là $1$ tại $0$ và $1$ tại cực điểm kép, với tổng $2 = 0$.
:::

Trên $\mathbb{P}^1$, tổng các thặng dư luôn bằng $0$. Bằng cách phân tích thành các phân thức đơn giản, ta thấy mỗi dạng là một tổ hợp tuyến tính của các dạng $z^j\,dz$ với $j \geq 0$ và $\frac{dz}{(z - a)^j}$ với $j \geq 1$. Dạng thứ nhất chỉ có cực điểm tại $\infty$, ở đó nó là $-u^{-j-2}du$ với thặng dư $0$. Với $j \geq 2$, dạng thứ hai chỉ có cực điểm tại $a$, với thặng dư $0$. Với $j = 1$, các thặng dư là $1$ tại $a$ và $-1$ tại $\infty$.

## Vết của một dạng

Để chuyển kết quả này sang $C$, ta lấy một ánh xạ đến $\mathbb{P}^1$ và lấy tổng trên các thớ của nó. Cho $K/F$ là một mở rộng tách được hữu hạn giữa các trường hàm của các đường cong. Theo @prop:smo-fields ta có $\Omega_K = K \otimes_F \Omega_F$. **Vết của vi phân** là ánh xạ
$$ \operatorname{Tr} : \Omega_K \to \Omega_F , \qquad \operatorname{Tr}(h\theta) = \operatorname{Tr}_{K/F}(h)\,\theta \quad \text{với } h \in K, \ \theta \in \Omega_F . $$ {#eq:sdua-trace}

::: lemma lem:sdua-trace-residue (Vết và thặng dư) {lean="none: không có trong Mathlib ở phiên bản được cố định"}
Cho $f : C \to \mathbb{P}^1_k$ là một cấu xạ khác hằng sao cho $K$ tách được trên $F = k(\mathbb{P}^1)$. Khi đó với mỗi điểm đóng $Q \in \mathbb{P}^1$ và mỗi $\omega \in \Omega_K$
$$ \sum_{f(P) = Q} \operatorname{Res}_P\omega = \operatorname{Res}_Q\operatorname{Tr}(\omega) . $$ {#eq:sdua-trace-residue}
:::

::: proof
*Các điểm nằm trên $Q$.* Đặt $A = \mathcal{O}_{\mathbb{P}^1, Q}$ với một tham số $u$, và gọi $B$ là bao đóng nguyên của $A$ trong $K$. Theo @prop:dede-closure, $B$ là một miền Dedekind và là một $A$-môđun hữu hạn sinh, nên nó là tự do hạng $[K : F]$. Các điểm $P$ nằm trên $Q$ tương ứng với các iđêan tối đại $\mathfrak{m}$ của $B$, với $\mathcal{O}_{C, P} = B_\mathfrak{m}$. Thật vậy, với một điểm $P$ như thế, vành $\mathcal{O}_{C, P}$ chứa $A$ và đóng nguyên, nên nó chứa $B$, và nó chứa $B_\mathfrak{m}$ với một $\mathfrak{m}$ nào đó. Cả hai đều là vành định giá rời rạc của $K$, nên chúng bằng nhau. Đảo lại, cho trước $\mathfrak{m}$. Theo @thm:vlc-proper, cấu xạ $\operatorname{Spec} K \to C$ thác triển lên $\operatorname{Spec} B_\mathfrak{m}$. Gọi $P$ là ảnh của điểm đóng. Khi đó $\mathcal{O}_{C, P} \subseteq B_\mathfrak{m}$ là một đồng cấu địa phương, nên $P \neq \eta$ và hai vành này bằng nhau. Hai cấu xạ $\operatorname{Spec} B_\mathfrak{m} \to \mathbb{P}^1$, một đi qua $C$ và một đi qua $\operatorname{Spec} A$, trùng nhau tại điểm tổng quát, nên chúng bằng nhau. Từ đó ta có $f(P) = Q$.

*Đầy đủ hóa.* Đặt $\hat{A} = k[[u]]$ và viết $u B = \prod_P \mathfrak{m}_P^{e_P}$. Theo định lý phần dư Trung Hoa, $B/u^mB = \prod_P \mathcal{O}_{C, P}/\mathfrak{m}_P^{me_P}$. Qua giới hạn, $B \otimes_A \hat{A} = \prod_P k[[t_P]]$ với các tham số $t_P$ (@prop:acmp-tensor). Vậy $K \otimes_F k((u)) = \prod_P k((t_P))$, và $\operatorname{Tr}_{K/F}(h)$ là tổng các vết của $h$ từ $k((t_P))$ xuống $k((u))$. Do đó chỉ cần chỉ ra rằng, tại một điểm, với $t = t_P$ và $e = e_P$, ta có
$$ \operatorname{Res}_t(h \, du) = \operatorname{Res}_u(\operatorname{Tr}(h)\,du) \qquad \text{với mọi } h \in k((t)) . $$ {#eq:sdua-local-trace}
Ở đây $u = c_et^e + c_{e+1}t^{e+1} + \cdots$ với $c_e \neq 0$, và $du = \frac{du}{dt}dt$ với đạo hàm của chuỗi này, theo lập luận cho $dt$ ở trên. Các lũy thừa $1, t, \dots, t^{e-1}$ là một cơ sở của $k[[t]]$ trên $k[[u]]$ và của $k((t))$ trên $k((u))$.

*Khẳng định địa phương.* Với $h \in k[[t]]$, cả hai vế bằng $0$, vì khi đó $\operatorname{Tr}(h) \in k[[u]]$. Do tính tuyến tính, ta có thể lấy $h = t^i$ với $i < 0$. Một lần nữa, cả hai vế được cho bởi các đa thức với hệ số nguyên theo $c_e^{-1}, c_e, c_{e+1}, \dots$. Với vế phải, điều này đúng vì trên $R = \mathbb{Z}[c_e^{\pm 1}, c_{e+1}, \dots]$, các lũy thừa $1, t, \dots, t^{e-1}$ cũng là một cơ sở của $R((t))$ trên $R((u))$. Vậy chỉ cần chứng minh khẳng định trên một trường $L$ có đặc số $0$ chứa $R$ và chứa một căn bậc $e$ của $c_e$. Trên $L$ có một tham số $\tau = c_e^{1/e}t(1 + \cdots)$ với $\tau^e = u$, theo chuỗi nhị thức. Thặng dư không phụ thuộc vào tham số. Cả hai vế triệt tiêu trên $L[[\tau]]$, nên ta lấy $h = \tau^j$ với $j < 0$. Trong cơ sở $1, \tau, \dots, \tau^{e-1}$, ta thấy $\operatorname{Tr}(\tau^j) = eu^{j/e}$ nếu $e$ là ước của $j$, và $\operatorname{Tr}(\tau^j) = 0$ trong trường hợp ngược lại. Vậy $\operatorname{Res}_u(\operatorname{Tr}(\tau^j)du)$ là $e$ với $j = -e$, và bằng $0$ với các $j$ khác. Còn $\tau^jdu = e\tau^{j+e-1}d\tau$ có cùng thặng dư. $\square$
:::

::: example ex:sdua-trace (Hai vết)
Cho $f : \mathbb{P}^1 \to \mathbb{P}^1$ xác định bởi $u = z^2$, với $\operatorname{char} k \neq 2$, và $\omega = \frac{3z + 1}{z^2 - 1}dz$. Các thặng dư tại $1$ và $-1$ là $2$ và $1$. Ta có $dz = \frac{du}{2z}$, và vết của một hàm là tổng các giá trị của hàm đó tại $z$ và $-z$. Vậy
$$ \operatorname{Tr}(\omega) = \Bigl(\frac{3z + 1}{2z(z^2 - 1)} + \frac{-3z + 1}{-2z(z^2 - 1)}\Bigr)du = \frac{3\,du}{u - 1} , $$
với thặng dư $3 = 2 + 1$ tại $u = 1$ (@fig:sdua-residues).

Bây giờ cho $u = z^2 + z^3$ và $\omega = z^{-3}du = (2z^{-2} + 3z^{-1})dz$. Nằm trên $u = 0$ có các điểm $z = 0$ và $z = -1$, với các thặng dư $3$ và $0$. Phần tử $w = 1/z$ thỏa mãn $w^3 - \frac{1}{u}w - \frac{1}{u} = 0$. Vậy $\operatorname{Tr}(w) = 0$, và $\operatorname{Tr}(w^3) = \frac{1}{u}\operatorname{Tr}(w) + \frac{3}{u} = \frac{3}{u}$, với thặng dư $3$. Điều này cũng đúng trong đặc số $2$. Ở đó sự phân nhánh tại $z = 0$ là hoang dã: $u$ không là bình phương của một tham số.
:::

::: figure fig:sdua-residues {fig=g14-sdua-residues width=0.95}
Ánh xạ $z \mapsto z^2$ và hai điểm nằm trên $Q = 1$. Các thặng dư của $\omega = \frac{3z + 1}{z^2 - 1}dz$ tại các điểm nằm trên $Q$ có tổng bằng thặng dư của $\operatorname{Tr}(\omega)$ tại $Q$.
:::

## Định lý thặng dư

::: theorem thm:sdua-residues (Các thặng dư và vết) {lean="none: không có trong Mathlib ở phiên bản được cố định"}
Cho $C$ là một đường cong xạ ảnh trơn nguyên trên một trường đóng đại số $k$, với trường hàm $K$.

1. Với mỗi dạng hữu tỉ $\omega \in \Omega_K$ ta có $\sum_{P \in C}\operatorname{Res}_P\omega = 0$.
2. Ánh xạ $\operatorname{res} : H^1(C, \Omega_C) \to k$ biến lớp của các phần chính $(\omega_P)_P$ thành $\sum_P\operatorname{Res}_P\omega_P$ được xác định tốt và là một đẳng cấu.
3. Bó $\Omega_C$ cùng với vết $\operatorname{res}$ là một bó đối ngẫu hóa của $C$. Với mỗi bó tự do địa phương $\mathcal{E}$ hạng hữu hạn, phép ghép cặp
$$ H^0(C, \mathcal{E}^\vee \otimes \Omega_C) \times H^1(C, \mathcal{E}) \to k , \qquad \bigl(\varphi, (e_P)_P\bigr) \mapsto \sum_P\operatorname{Res}_P\varphi(e_P) , $$ {#eq:sdua-residue-pairing}
là hoàn hảo.
:::

::: proof

1. Không gian $\Omega_K$ có số chiều $1$ trên $K$, và nó được sinh bởi các vi phân. Vậy có một $z \in K$ với $dz \neq 0$. Khi đó $\Omega_{K/k(z)} = 0$, và $K/k(z)$ là hữu hạn và tách được theo @prop:smo-fields. Theo @thm:vlc-extend, $z$ xác định một cấu xạ $f : C \to \mathbb{P}^1$. Theo @lem:sdua-trace-residue, tổng các thặng dư của $\omega$ là tổng các thặng dư của $\operatorname{Tr}(\omega)$ trên $\mathbb{P}^1$, và tổng này bằng $0$.
2. Ta dùng @eq:sdua-repartitions với $\mathcal{E} = \Omega_C$. Tổng các thặng dư được xác định trên $\bigoplus_P \Omega_K/\Omega_{C, P}$, và theo phần 1, nó bằng $0$ trên ảnh của $\Omega_K$. Vậy $\operatorname{res}$ được xác định tốt. Ánh xạ này khác $0$: lấy phần chính $\frac{dt}{t}$ tại một điểm. Theo @cor:sdua-smooth, không gian $H^1(C, \Omega_C)$ đối ngẫu với $H^0(C, \mathcal{O}_C)$, tức là với $k$ theo @cor:sfin-functions. Vậy $\operatorname{res}$ là một đẳng cấu.
3. Theo @cor:sdua-smooth, $\Omega_C$ có một vết $\operatorname{tr}$ làm cho nó trở thành một bó đối ngẫu hóa. Vết này là một dạng tuyến tính khác $0$ trên không gian $H^1(C, \Omega_C)$ có số chiều $1$. Vậy $\operatorname{res} = c \cdot \operatorname{tr}$ với $c \in k^\times$, và $\operatorname{res}$ cũng cho ta các phép ghép cặp hoàn hảo. Với $\mathcal{F} = \mathcal{E}$, phép ghép cặp biến $(\varphi, \beta)$ thành $\operatorname{res}(\varphi_\ast(\beta))$. Vì @eq:sdua-repartitions tự nhiên, đây chính là công thức đã phát biểu. $\square$
:::

Vậy một họ các phần chính $(e_P)$ của $\mathcal{E}$ đến từ một lát cắt hữu tỉ khi và chỉ khi $\sum_P\operatorname{Res}_P\varphi(e_P) = 0$ với mọi cấu xạ toàn cục $\varphi : \mathcal{E} \to \Omega_C$. Với $\mathcal{E} = \mathcal{O}_C(D)$, điều này nói rằng $h^1(\mathcal{O}_C(D)) = h^0(\Omega_C(-D))$, tính đối ngẫu nằm bên trong định lý Riemann-Roch (@thm:cdiv-riemann-roch). G7 đã chứng minh phần 1 trong đặc số $0$ (@prop:cdiv-residues).

::: example ex:sdua-elliptic (Một lớp chỉ có một thành phần)
Cho $\operatorname{char} k \neq 2$, cho $C$ là đường cong eliptic $y^2 = x^3 - x$ với điểm $O$ ở vô cực, và $\omega = \frac{dx}{y}$. Từ $2y\,dy = (3x^2 - 1)dx$ ta thấy rằng cũng có $\omega = \frac{2\,dy}{3x^2 - 1}$. Ở ngoài $O$, bó $\Omega_C$ được sinh bởi $dx$ ở nơi $y \neq 0$, và bởi $dy$ ở nơi $3x^2 - 1 \neq 0$. Tại mỗi điểm, ít nhất một trong hai điều kiện này đúng, vì $x^3 - x$ không có nghiệm kép. Vậy $\omega$ không có không điểm và không có cực điểm ở ngoài $O$.

Một tham số tại $O$ là $w = x/y$. Từ phương trình ta có $x = w^{-2} + \cdots$ và $y = w^{-3} + \cdots$, trong đó các dấu chấm chỉ các lũy thừa cao hơn của $w$. Vậy $\omega = (-2 + \cdots)dw$ cũng không có không điểm và không có cực điểm tại $O$, và $\Omega_C = \mathcal{O}_C\omega$.

Lấy họ có phần chính duy nhất $w^{-1}\omega$ tại $O$ và bằng $0$ ở các điểm khác. Thặng dư của nó là $-2 \neq 0$, nên lớp của nó sinh ra $H^1(C, \Omega_C)$. Mặt khác, $\omega$ là một đẳng cấu $\mathcal{O}_C \to \Omega_C$. Vậy phần chính $w^{-1}$ tại $O$ sinh ra $H^1(C, \mathcal{O}_C) \cong k$. Nói cách khác, không có hàm nào trên $C$ mà cực điểm duy nhất là một cực điểm đơn tại $O$. Các hàm $x$ và $y$ có các cực điểm cấp $2$ và $3$.
:::

::: example ex:sdua-canonical-extension (Một mở rộng trên mỗi đường cong)
Trên đường cong $C$ của mục này, ta có $\operatorname{Ext}^1(\mathcal{O}_C, \Omega_C) = H^1(C, \Omega_C) \cong k$, qua thặng dư. Vậy sai khác một nhân tử trong $k^\times$, có đúng một mở rộng
$$ 0 \to \Omega_C \to \mathcal{V} \to \mathcal{O}_C \to 0 $$ {#eq:sdua-canonical-extension}
không chẻ ra. Với $C = \mathbb{P}^1$, đó là $\mathcal{V} = \mathcal{O}(-1)^2$, từ @ex:sdua-ext-extension. Để xây dựng mở rộng này từ các thặng dư, ta chọn một điểm $P$ và một tham số $t$. Các lát cắt của $\mathcal{V}$ trên $U$ là các cặp $(\theta, a)$ gồm một dạng hữu tỉ và một hàm $a \in \mathcal{O}_C(U)$ sao cho $\theta$ chính quy trên $U \setminus \{P\}$ và, nếu $P \in U$, dạng $\theta - a\frac{dt}{t}$ chính quy tại $P$. Một lát cắt nâng của lát cắt $1$ sẽ là một dạng có một cực điểm đơn và không có cực điểm nào khác. Theo phần 1 của @thm:sdua-residues, không có dạng nào như vậy.
:::

::: check chk:sdua-residues

1. Tìm một dạng hữu tỉ trên $\mathbb{P}^1$ có các cực điểm đơn tại $0$, $1$, $\infty$ với các thặng dư lần lượt là $1$, $1$, $-2$.
2. Với $u = z^2$ trong đặc số $\neq 2$, tính $\operatorname{Tr}(\frac{dz}{z})$, và kiểm tra @eq:sdua-trace-residue tại $u = 0$.
3. Cho $C$ là đường cong eliptic của @ex:sdua-elliptic và $P \neq O$ là một điểm với tham số $t$. Với những $a \in k$ nào thì có một hàm trên $C$ có các phần chính $w^{-1}$ tại $O$ và $at^{-1}$ tại $P$ và không có cực điểm nào khác?
:::
