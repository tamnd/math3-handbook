---
title: "Tính toán với các bó mạch lạc"
source: content/N15-several-complex-variables/09-coherent-sheaves/04-ochr-calculus.md
source_hash: "1812b80f"
translator: agent
reviewed_by: ""
---

Theo định lý Oka, các bó $\mathcal{O}_X^p$ là mạch lạc. Định lý sau đây tạo ra nhiều bó mạch lạc khác từ các bó này. Định lý đúng với mỗi bó vành giao hoán, và chứng minh chỉ chuyển các danh sách hữu hạn từ bó này sang bó khác.

::: theorem thm:ochr-serre (Hai trong ba) {lean="none: dựa trên def:ochr-coherent"}
Cho $\mathcal{A}$ là một bó vành giao hoán trên một không gian tôpô $X$, và cho
$$ 0 \longrightarrow \mathcal{F} \longrightarrow \mathcal{G} \xrightarrow{\ \beta\ } \mathcal{H} \longrightarrow 0 $$ {#eq:ochr-exact}
là một dãy khớp các bó các $\mathcal{A}$-môđun. Nếu hai trong ba bó này mạch lạc, thì bó thứ ba cũng mạch lạc.
:::

::: proof
Ta xem $\mathcal{F}$ là hạt nhân của $\beta$. Cho $a \in X$. Ta làm việc trên các lân cận mở của $a$ và thu nhỏ chúng hữu hạn lần.

*(a) Giả sử $\mathcal{G}$ và $\mathcal{H}$ mạch lạc.* Cho $g_1, \dots, g_p$ sinh ra $\mathcal{G}$ ở gần $a$. Vì $\mathcal{H}$ mạch lạc, có các phần tử sinh $c_1, \dots, c_s$ của $\mathcal{R}(\beta g_1, \dots, \beta g_p)$ ở gần $a$. Ta viết $c_l = (c_{l1}, \dots, c_{lp})$ và đặt

$$ f_l = \sum_i c_{li}g_i \qquad (l = 1, \dots, s) . $$ {#eq:ochr-transfer}

Khi đó $\beta f_l = 0$, nên $f_l$ là một lát cắt của $\mathcal{F}$. Một phần tử của $\mathcal{F}_x$ là một tổng $\sum_i a_ig_i$ với $\sum_i a_i \, \beta g_i = 0$. Vậy $(a_1, \dots, a_p) = \sum_l b_lc_l$ với $b_l \in \mathcal{A}_x$, và phần tử đó là $\sum_l b_lf_l$. Do đó $\mathcal{F}$ có kiểu hữu hạn. Các lát cắt của $\mathcal{F}$ trên $U$ cũng là các lát cắt của $\mathcal{G}$, với cùng các quan hệ. Vậy bó các quan hệ của chúng có kiểu hữu hạn.

*(b) Giả sử $\mathcal{F}$ và $\mathcal{G}$ mạch lạc.* Ảnh của các phần tử sinh của $\mathcal{G}$ sinh ra $\mathcal{H}$. Cho $h_1, \dots, h_p$ là các lát cắt của $\mathcal{H}$ ở gần $a$. Trên một lân cận nhỏ hơn, $h_i = \beta g_i$ với các lát cắt $g_i$ của $\mathcal{G}$. Cho $f_1, \dots, f_q$ sinh ra $\mathcal{F}$ ở gần $a$. Với $a_i \in \mathcal{A}_x$, ta có $\sum_i a_ih_i = 0$ khi và chỉ khi $\sum_i a_ig_i \in \mathcal{F}_x$, tức là khi và chỉ khi có $b_j \in \mathcal{A}_x$ với $\sum_i a_ig_i + \sum_j b_jf_j = 0$.

Vậy $\mathcal{R}(h_1, \dots, h_p)$ là ảnh của $\mathcal{R}(g_1, \dots, g_p, f_1, \dots, f_q)$ qua phép chiếu lên $p$ thành phần đầu tiên. Bó thứ hai này có kiểu hữu hạn, nên ảnh của nó cũng vậy.

*(c) Giả sử $\mathcal{F}$ và $\mathcal{H}$ mạch lạc.* Ở gần $a$, ta lấy các phần tử sinh của $\mathcal{F}$, và các lát cắt của $\mathcal{G}$ có ảnh sinh ra $\mathcal{H}$. Tất cả các lát cắt này cùng nhau sinh ra $\mathcal{G}$. Bây giờ cho $g_1, \dots, g_p$ là các lát cắt bất kỳ của $\mathcal{G}$ ở gần $a$. Cho $c_1, \dots, c_s$ sinh ra $\mathcal{R}(\beta g_1, \dots, \beta g_p)$ ở gần $a$, và lấy các $f_l \in \mathcal{F}$ như trong @eq:ochr-transfer. Cho $d_1, \dots, d_t$ sinh ra $\mathcal{R}(f_1, \dots, f_s)$ ở gần $a$. Nếu $\sum_i a_ig_i = 0$ tại $x$, thì $(a_1, \dots, a_p) = \sum_l b_lc_l$ như trong (a), và $0 = \sum_l b_lf_l$. Vậy $b$ là một tổ hợp của $d_1, \dots, d_t$. Do đó $t$ vectơ $\sum_l d_{ml}c_l$ sinh ra $\mathcal{R}(g_1, \dots, g_p)$ ở gần $a$.
:::

@fig:ochr-three vẽ ba trường hợp. Trong (a), các quan hệ của $\mathcal{H}$ trở thành các phần tử sinh của $\mathcal{F}$. Trong (b), các phần tử sinh của $\mathcal{F}$ trở thành các quan hệ của $\mathcal{H}$.

::: figure fig:ochr-three {fig=n15-ochr-three width=1.0}
Ba trường hợp của @thm:ochr-serre. Một ô được tô màu là một bó đã biết là mạch lạc. Dòng thứ hai của mỗi ô ghi tên danh sách mà chứng minh lấy từ bó này, hoặc tìm được cho bó này.
:::

Từ đây, $X$ là một đa tạp phức và $\mathcal{A} = \mathcal{O} = \mathcal{O}_X$. Cho $\mathcal{F}$ và $\mathcal{G}$ là các bó các $\mathcal{O}$-môđun. *Tích tensor của các bó* $\mathcal{F} \otimes \mathcal{G}$ là bó hóa của $U \mapsto \mathcal{F}(U) \otimes_{\mathcal{O}(U)} \mathcal{G}(U)$. Các thớ của nó là $\mathcal{F}_x \otimes_{\mathcal{O}_x} \mathcal{G}_x$. Trên $U$, các lát cắt của *bó Hom* $\mathcal{H}om(\mathcal{F}, \mathcal{G})$ là các đồng cấu $\mathcal{F}|_U \to \mathcal{G}|_U$. *Linh hóa tử* $\operatorname{Ann}(\mathcal{F}) \subseteq \mathcal{O}$ gồm các hàm $h$ với $h\mathcal{F} = 0$. Với một bó con $\mathcal{F} \subseteq \mathcal{G}$ và $g \in \mathcal{O}(X)$, gọi $(\mathcal{F} : g) \subseteq \mathcal{G}$ là bó các lát cắt $s$ của $\mathcal{G}$ với $gs \in \mathcal{F}$.

::: corollary cor:ochr-calculus (Các quy tắc cho bó mạch lạc) {lean="none: dựa trên thm:ochr-serre và thm:ochr-oka"}
Cho $\mathcal{F}$ và $\mathcal{G}$ là các bó mạch lạc trên $X$.

1. Mỗi bó con có kiểu hữu hạn của $\mathcal{G}$ đều mạch lạc.
2. Hạt nhân, ảnh và đối hạt nhân của mỗi đồng cấu $\mathcal{F} \to \mathcal{G}$ đều mạch lạc.
3. Bó $\mathcal{F} \oplus \mathcal{G}$ mạch lạc. Nếu $\mathcal{F}$ và $\mathcal{F}'$ là các bó con mạch lạc của $\mathcal{G}$, thì $\mathcal{F} + \mathcal{F}'$ và $\mathcal{F} \cap \mathcal{F}'$ mạch lạc.
4. Một bó các $\mathcal{O}$-môđun là mạch lạc khi và chỉ khi ở gần mỗi điểm có một dãy khớp $\mathcal{O}^q \to \mathcal{O}^p \to \mathcal{F} \to 0$.
5. Các bó $\mathcal{F} \otimes \mathcal{G}$ và $\mathcal{H}om(\mathcal{F}, \mathcal{G})$ mạch lạc. Thớ của $\mathcal{H}om(\mathcal{F}, \mathcal{G})$ tại $x$ là $\operatorname{Hom}(\mathcal{F}_x, \mathcal{G}_x)$.
6. Linh hóa tử $\operatorname{Ann}(\mathcal{F})$ mạch lạc, và có thớ $\operatorname{Ann}(\mathcal{F}_x)$ tại $x$. Với một bó con mạch lạc $\mathcal{F} \subseteq \mathcal{G}$ và $g \in \mathcal{O}(X)$, bó $(\mathcal{F} : g)$ mạch lạc.
7. Trong tình huống của phần 6, mỗi điểm $a \in X$ có một lân cận $U$ và một số $N_0$ sao cho $(\mathcal{F} : g^N) = (\mathcal{F} : g^{N_0})$ trên $U$ với mọi $N \ge N_0$.
:::

::: proof
1. Các lát cắt của bó con là các lát cắt của $\mathcal{G}$, với cùng các quan hệ.
2. Ảnh của $\mathcal{F}$ là một bó con có kiểu hữu hạn của $\mathcal{G}$, nên mạch lạc theo phần 1. Bây giờ ta dùng @thm:ochr-serre cho $0 \to \ker \to \mathcal{F} \to \operatorname{im} \to 0$ và cho $0 \to \operatorname{im} \to \mathcal{G} \to \operatorname{coker} \to 0$.
3. Ta dùng dãy $0 \to \mathcal{F} \to \mathcal{F} \oplus \mathcal{G} \to \mathcal{G} \to 0$ và @thm:ochr-serre. Tổng $\mathcal{F} + \mathcal{F}'$ là ảnh của $\mathcal{F} \oplus \mathcal{F}' \to \mathcal{G}$, và $\mathcal{F} \cap \mathcal{F}'$ là hạt nhân của $\mathcal{F} \to \mathcal{G}/\mathcal{F}'$.
4. Một bó mạch lạc có các dãy như vậy theo @eq:ochr-presentation. Ngược lại, $\mathcal{O}^q$ và $\mathcal{O}^p$ mạch lạc theo @thm:ochr-oka, và ta áp dụng phần 2 cho đối hạt nhân.
5. Ở gần một điểm đã cho, giả sử $\mathcal{F}$ là đối hạt nhân của $M = (M_{ij}) : \mathcal{O}^q \to \mathcal{O}^p$, với các phần tử sinh $s_1, \dots, s_p$. Tích tensor của các môđun là khớp phải, nên $\mathcal{F} \otimes \mathcal{G}$ là đối hạt nhân của $M : \mathcal{G}^q \to \mathcal{G}^p$. Cho $V$ là một tập mở. Một đồng cấu $\mathcal{F}|_V \to \mathcal{G}|_V$ được xác định bởi các ảnh $g_i \in \mathcal{G}(V)$ của các $s_i$. Một bộ $(g_i)$ ứng với một đồng cấu khi và chỉ khi $\sum_i M_{ij}g_i = 0$ với mọi $j$. Vậy $\mathcal{H}om(\mathcal{F}, \mathcal{G})$ là hạt nhân của ánh xạ chuyển vị $M^T : \mathcal{G}^p \to \mathcal{G}^q$. Cùng lập luận đó cho các môđun cho thấy hạt nhân của $M^T : \mathcal{G}_x^p \to \mathcal{G}_x^q$ là $\operatorname{Hom}(\mathcal{F}_x, \mathcal{G}_x)$.
6. Với các phần tử sinh $s_1, \dots, s_p$ ở gần một điểm, $\operatorname{Ann}(\mathcal{F})$ là hạt nhân của $\mathcal{O} \to \mathcal{F}^p$, $h \mapsto (hs_1, \dots, hs_p)$. Thớ của bó này gồm các mầm linh hóa các phần tử sinh của $\mathcal{F}_x$. Bó $(\mathcal{F} : g)$ là hạt nhân của $\mathcal{G} \to \mathcal{G}/\mathcal{F}$, $s \mapsto gs$.
7. Các bó $(\mathcal{F} : g^N)$ tăng theo $N$. Môđun $\mathcal{G}_a$ hữu hạn sinh trên vành Noether $\mathcal{O}_a$, nên dãy tăng các thớ tại $a$ trở thành hằng, chẳng hạn từ $N_0$ trở đi. Theo phần 3 của @lem:ochr-near, $(\mathcal{F} : g^{N_0}) = (\mathcal{F} : g^{N_0 + 1})$ trên một lân cận $U$ của $a$. Vì $(\mathcal{F} : g^{N + 1}) = \bigl((\mathcal{F} : g^N) : g\bigr)$, dãy này là hằng trên $U$ từ $N_0$ trở đi.
:::

Một bó mạch lạc cho một số tại mỗi điểm. *Thớ $\mathcal{F}(x)$* của $\mathcal{F}$ tại $x$ là không gian vectơ $\mathcal{F}(x) = \mathcal{F}_x/\mathfrak{m}_x\mathcal{F}_x$. Theo bổ đề Nakayama (@thm:jrad-nakayama, @cor:jrad-lift-generators), số chiều của không gian này là số ít nhất các phần tử sinh của $\mathcal{F}_x$. *Giá* của $\mathcal{F}$ là tập các điểm $x$ với $\mathcal{F}_x \ne 0$.

::: proposition prop:ochr-support (Giá là một tập giải tích) {lean="none: dựa trên cor:ochr-calculus"}
Cho $\mathcal{F}$ là một bó mạch lạc trên $X$. Ở gần một điểm đã cho, giả sử $\mathcal{F}$ là đối hạt nhân của một ma trận $M : \mathcal{O}^q \to \mathcal{O}^p$.

1. Ở gần điểm này, $\dim \mathcal{F}(x) = p - \operatorname{rank} M(x)$. Với mỗi $s$, tập $\{x \in X : \dim \mathcal{F}(x) \ge s\}$ là một tập giải tích trong $X$.
2. Giá của $\mathcal{F}$ là tập $\{x : \dim \mathcal{F}(x) \ge 1\}$. Đó cũng là tập các không điểm chung của các hàm trong $\operatorname{Ann}(\mathcal{F})$. Với $p = q$, ở gần điểm này, giá là tập $\{\det M = 0\}$.
:::

::: proof
1. Các cột của $M$ sinh ra ảnh của $M$ tại $x$. Vậy $\mathcal{F}(x)$ là thương của $\mathbb{C}^p = \mathcal{O}_x^p/\mathfrak{m}_x\mathcal{O}_x^p$ theo không gian sinh bởi các cột của $M(x)$. Số chiều của thương là $p - \operatorname{rank} M(x)$. Số chiều này ít nhất là $s$ khi và chỉ khi $\operatorname{rank} M(x) \le p - s$. Với $1 \le s \le p$, điều này có nghĩa là mọi định thức con cỡ $p - s + 1$ của $M$ bằng $0$ tại $x$. Với $s \le 0$, tập là toàn bộ không gian, và với $s > p$, tập là rỗng. Vậy ở gần mỗi điểm, tập được cho bởi hữu hạn phương trình chỉnh hình.
2. Theo bổ đề Nakayama, $\mathcal{F}_x = 0$ khi và chỉ khi $\mathcal{F}(x) = 0$. Mọi hàm trong $\operatorname{Ann}(\mathcal{F})_x = \operatorname{Ann}(\mathcal{F}_x)$ bằng $0$ tại $x$ khi và chỉ khi iđêan này khác $\mathcal{O}_x$, tức là khi và chỉ khi $\mathcal{F}_x \ne 0$. Với $p = q$, ta có $\operatorname{rank} M(x) < p$ khi và chỉ khi $\det M(x) = 0$.
:::

::: example ex:ochr-support (Một bó trên đường cong có điểm lùi)
Cho $\mathcal{F}$ là đối hạt nhân của
$$ M = \begin{pmatrix} w & z^2 \\ z & w \end{pmatrix} : \mathcal{O}^2 \to \mathcal{O}^2 , \qquad \det M = w^2 - z^3 . $$ {#eq:ochr-cusp-matrix}
Vậy giá là đường cong có điểm lùi $w^2 = z^3$. Hạng của $M(x)$ bằng 2 ở ngoài đường cong này. Trên đường cong, hạng bằng 1, trừ tại $(0, 0)$, nơi $M(0, 0) = 0$. Vậy $\dim \mathcal{F}(x)$ là $0$, $1$ hoặc $2$ trong ba trường hợp tương ứng, như trong @fig:ochr-support.

Bó này có một mô tả khác. Lấy tham số hóa $t \mapsto (t^2, t^3)$ của đường cong có điểm lùi. Ta cho $e_1$ ứng với $1$ và $e_2$ ứng với $-t$. Các cột của $M$ biến thành $t^3 - t^2 \cdot t = 0$ và $(t^2)^2 - t^3 \cdot t = 0$. Vậy $\mathcal{F}$ mô tả các hàm của $t$ như một môđun trên các hàm của $z = t^2$ và $w = t^3$. Tại điểm lùi, cần hai phần tử sinh, là $1$ và $t$. Một bài tập chỉ ra rằng đây là một đẳng cấu (@exr:ochr-normalization).
:::

::: figure fig:ochr-support {fig=n15-ochr-support width=0.7}
Các điểm thực của đường cong có điểm lùi $w^2 = z^3$ cùng với các số $\dim \mathcal{F}(x)$ của bó trong @ex:ochr-support.
:::

Số $\dim \mathcal{F}(x)$ chỉ có thể tăng lên tại các điểm đặc biệt: ở gần $a$, số này nhiều nhất là $\dim \mathcal{F}(a)$. Bó $\mathcal{F}$ là *tự do địa phương* tại $x$ nếu $\mathcal{F}|_U \cong \mathcal{O}_U^r$ trên một lân cận $U$ của $x$, với một $r \ge 0$ nào đó.

::: proposition prop:ochr-free (Các điểm mà tại đó bó tự do địa phương) {lean="none: dựa trên prop:ochr-support"}
Giả sử $X$ liên thông, cho $\mathcal{F}$ là một bó mạch lạc trên $X$, và gọi $r$ là giá trị nhỏ nhất của $\dim \mathcal{F}(x)$ với $x \in X$. Với một điểm $x$, các điều kiện sau tương đương:

1. bó $\mathcal{F}$ tự do địa phương tại $x$;
2. môđun $\mathcal{F}_x$ là tự do trên $\mathcal{O}_x$;
3. ta có $\dim \mathcal{F}(x) = r$.

Các điểm còn lại tạo thành một tập giải tích trong $X$ không có điểm trong.
:::

::: proof
*Tập $B = \{x : \dim \mathcal{F}(x) \ge r + 1\}$.* Tập này là giải tích theo @prop:ochr-support, và $B \ne X$. Giả sử $B$ có điểm trong. Cho $x$ thuộc bao đóng của tập $B^{\circ}$ các điểm trong, và cho $V$ là một lân cận của $x$ mà trong một bản đồ là một hình cầu. Khi đó $B$ chứa một tập con mở khác rỗng của $V$. Theo @lem:aset-identity, $V \subseteq B$, nên $x \in B^{\circ}$. Do đó $B^{\circ}$ vừa mở vừa đóng. Vì $X$ liên thông, $B = X$, và ta gặp mâu thuẫn.

*Từ 1 suy ra 2.* Thớ của $\mathcal{O}_U^r$ tại $x$ là $\mathcal{O}_x^r$.

*Từ 2 suy ra 3.* Cho $\mathcal{F}_x \cong \mathcal{O}_x^m$. Ảnh của các $e_i$ là các lát cắt ở gần $x$. Chúng cho một đồng cấu $\mathcal{O}^m \to \mathcal{F}$ ở gần $x$, có hạt nhân và đối hạt nhân mạch lạc với thớ $0$ tại $x$. Theo phần 2 của @lem:ochr-near, cả hai bằng $0$ ở gần $x$, nên $\mathcal{F} \cong \mathcal{O}^m$ ở gần $x$. Do đó $\dim \mathcal{F}(y) = m$ với mọi $y$ gần $x$. Vì $B$ không có điểm trong, một số điểm $y$ như vậy không thuộc $B$. Vậy $m = r$.

*Từ 3 suy ra 1.* Cho $s_1, \dots, s_r$ là các lát cắt ở gần $x$ có các mầm sinh ra $\mathcal{F}_x$. Theo @lem:ochr-near, chúng sinh ra $\mathcal{F}$ trên một lân cận $U$ của $x$. Cho $(a_1, \dots, a_r)$ là một quan hệ giữa chúng tại một điểm $y \in U$, và giả sử $a_i \ne 0$. Khi đó có một điểm $y' \in U$ gần $y$ với $a_i(y') \ne 0$. Tại $y'$, $a_i$ là một phần tử khả nghịch, nên mầm của $s_i$ là một tổ hợp của các mầm còn lại, và $\dim \mathcal{F}(y') \le r - 1$. Điều này mâu thuẫn với cách chọn $r$. Vậy không có quan hệ nào ngoài $0$, và $\mathcal{O}_U^r \cong \mathcal{F}|_U$.
:::

Trong @ex:ochr-support, ta có $r = 0$, và $\mathcal{F}$ tự do địa phương ở ngoài đường cong có điểm lùi. Bó iđêan $\mathcal{I}$ của các hàm trên $\mathbb{C}^2$ với $f(0) = 0$ được sinh bởi $z$ và $w$, với một quan hệ $(w, -z)$. Vậy $\dim \mathcal{I}(x) = 2 - \operatorname{rank}(w, -z)$, và số này bằng $1$ với $x \ne 0$ và bằng $2$ tại $0$. Bó này tự do ở ngoài gốc tọa độ và không tự do tại gốc tọa độ.

::: check chk:ochr-calculus
1. Cho $\mathcal{F} = (z^2w) \subseteq \mathcal{O}$ trên $\mathbb{C}^2$ và $g = w$. Tìm $(\mathcal{F} : g^N)$ với mọi $N \ge 0$, và số $N_0$ nhỏ nhất trong phần 7 của @cor:ochr-calculus ở gần $0$ và ở gần $(0, 1)$.
2. Cho $\mathcal{F}$ là đối hạt nhân của ma trận đường chéo có các phần tử $z$ và $w$ trên $\mathbb{C}^2$. Tìm $\dim \mathcal{F}(x)$ tại mỗi điểm, giá và linh hóa tử.
:::
