---
title: "Proj của một vành phân bậc"
source: content/G13-schemes/07-proj/02-prj-proj.md
source_hash: "d0158d14"
translator: agent
reviewed_by: ""
---

## Các iđêan nguyên tố thuần nhất

Cho $S_\bullet = \bigoplus_{n \ge 0} S_n$ là một vành phân bậc (@def:hsam-graded-ring). Iđêan $S_+$ được sinh bởi các phần tử có bậc dương. Nó là **iđêan không liên quan** của $S_\bullet$. Với $S_\bullet = k[x_0, \dots, x_n]$ nó là $(x_0, \dots, x_n)$, và không điểm duy nhất của nó là vectơ $0$, không phải là một điểm của $\mathbb{P}^n$.

Cho $f$ là thuần nhất bậc $d \ge 1$. Vành $S_f$ được phân bậc bởi tất cả các số nguyên, và $a/f^m$ có bậc $\deg a - md$. Phần bậc $0$ của nó là vành
$$ S_{(f)} = \{ a/f^m : m \ge 0, \ a \in S_{md} \} \subseteq S_f . $$ {#eq:prj-degree-zero}

::: definition def:prj-proj (Tập Proj và tôpô của nó)
Về mặt tập hợp, $\operatorname{Proj} S_\bullet$ gồm các iđêan nguyên tố thuần nhất $\mathfrak{p}$ của $S_\bullet$ với $S_+ \not\subseteq \mathfrak{p}$. Với một iđêan thuần nhất $I$ và một phần tử thuần nhất $f$, ta đặt
$$ V_+(I) = \{ \mathfrak{p} : I \subseteq \mathfrak{p} \} , \qquad D_+(f) = \{ \mathfrak{p} : f \notin \mathfrak{p} \} . $$ {#eq:prj-topology}
Các tập đóng của $\operatorname{Proj} S_\bullet$ là các tập $V_+(I)$.
:::

::: lean def:prj-proj
:::

Đây là tôpô của một không gian con của phổ. Một iđêan thuần nhất $\mathfrak{p}$ chứa một iđêan đúng khi nó chứa mọi thành phần thuần nhất của các phần tử của iđêan đó. Vậy $V_+(I)$ là giao của các tập $V_+(f)$ với các phần tử thuần nhất $f \in I$, và các tập $D_+(f)$ là một cơ sở. Chỉ cần những tập với $f$ có bậc *dương* là đủ. Cho $f$ có bậc $0$ và $\mathfrak{p} \in D_+(f)$. Có một phần tử thuần nhất $g$ bậc dương không nằm trong $\mathfrak{p}$, và khi đó $\mathfrak{p} \in D_+(fg) \subseteq D_+(f)$. Theo định nghĩa của iđêan nguyên tố, $D_+(f) \cap D_+(g) = D_+(fg)$.

Để kiểm tra xem một iđêan thuần nhất $\mathfrak{p} \ne S_\bullet$ có là nguyên tố không, các phần tử thuần nhất là đủ. Cho $a, b \notin \mathfrak{p}$, và gọi $a_i$ và $b_j$ là các thành phần của chúng có bậc cao nhất trong số các thành phần không nằm trong $\mathfrak{p}$. Thành phần bậc $i + j$ của $ab$ là $a_ib_j$ cộng với các phần tử của $\mathfrak{p}$. Vậy nếu $a_ib_j \notin \mathfrak{p}$ thì $ab \notin \mathfrak{p}$.

::: example ex:prj-first (Ba vành nhỏ)
1. Cho $S_\bullet = A[x]$ với $x$ có bậc $1$. Một iđêan nguyên tố thuần nhất không chứa $x$ là $\mathfrak{q}[x]$ với một iđêan nguyên tố $\mathfrak{q}$ của $A$. Vậy $\operatorname{Proj} A[x] = D_+(x)$, và các điểm của nó là các điểm của $\operatorname{Spec} A$. Vành $S_{(x)}$ là $A$.
2. Với $S_\bullet = k[x, y]$ và $k$ đóng đại số, các điểm là iđêan $0$ và các iđêan $(bx - ay)$ với $(a : b) \in \mathbb{P}^1(k)$ (@fig:prj-homogeneous cho thấy các iđêan như vậy trên một đường cônic).
3. Nếu $S_n = 0$ với mọi $n \ge 1$ thì $S_+ = 0$ và $\operatorname{Proj} S_\bullet$ là rỗng.
:::

::: figure fig:prj-homogeneous {fig=g13-prj-homogeneous width=0.95}
Các iđêan nguyên tố thuần nhất của $S_\bullet = k[x, y, z]/(xz - y^2)$. Trái: mặt nón $\operatorname{Spec} S_\bullet$. Một đường thẳng qua đỉnh là một iđêan nguyên tố thuần nhất, và đỉnh là iđêan nguyên tố $S_+$. Phải: trong $\operatorname{Proj} S_\bullet$ mỗi đường thẳng là một điểm của một đường cônic, và đỉnh bị bỏ đi. Điểm tổng quát là iđêan $0$.
:::

## Lược đồ

::: theorem thm:prj-proj (Proj là một lược đồ)
Cho $S_\bullet$ là một vành phân bậc, và cho $f$ và $g$ là thuần nhất với các bậc $d \ge 1$ và $e \ge 1$.

1. Ánh xạ $\varphi_f : D_+(f) \to \operatorname{Spec} S_{(f)}$, $\mathfrak{p} \mapsto \mathfrak{p}S_f \cap S_{(f)}$, là một phép đồng phôi.
2. Nó biến $D_+(fg)$ thành đúng $D(g^d/f^e)$, và ánh xạ các phân thức $S_{(f)} \to S_{(fg)}$ cảm sinh một đẳng cấu $S_{(f)}[(g^d/f^e)^{-1}] \cong S_{(fg)}$.
3. Có một bó vành $\mathcal{O}$ trên $\operatorname{Proj} S_\bullet$ với $\mathcal{O}(D_+(f)) = S_{(f)}$ với mọi $f$ như vậy, và với các ánh xạ phân thức làm các phép thu hẹp. Với bó này, $\operatorname{Proj} S_\bullet$ là một lược đồ. Tập $D_+(f)$ là một tập mở afin với vành $S_{(f)}$. Các đồng cấu $S_0 \to S_{(f)}$ cho một cấu xạ $\operatorname{Proj} S_\bullet \to \operatorname{Spec} S_0$.
:::

::: proof
*Phần 1.* Ta dựng ánh xạ ngược. Cho $\mathfrak{q}$ là một iđêan nguyên tố của $S_{(f)}$. Với $n \ge 0$, đặt
$$ \mathfrak{p}_n = \{ a \in S_n : a^d/f^n \in \mathfrak{q} \} , \qquad \mathfrak{p} = \bigoplus_n \mathfrak{p}_n . $$ {#eq:prj-inverse}
Phân thức $a^d/f^n$ có bậc $0$, nên điều kiện này có nghĩa. Cho $a, b \in \mathfrak{p}_n$. Mỗi hạng tử của $(a + b)^{2d}/f^{2n}$ chứa $a^d$ hoặc $b^d$, nên nó là một bội của $a^d/f^n$ hoặc của $b^d/f^n$ trong $S_{(f)}$. Bình phương của $(a + b)^d/f^n$ nằm trong $\mathfrak{q}$, và do đó $a + b \in \mathfrak{p}_n$. Với $c \in S_m$ ta có $(ca)^d/f^{m + n} = (c^d/f^m)(a^d/f^n) \in \mathfrak{q}$. Vậy $\mathfrak{p}$ là một iđêan thuần nhất. Nó không chứa $f$, vì $f^d/f^d = 1$. Nếu $a \in S_n$ và $c \in S_m$ có $ca \in \mathfrak{p}$ thì cũng tích ấy cho thấy $c$ hoặc $a$ nằm trong $\mathfrak{p}$. Vậy $\mathfrak{p}$ là một điểm của $D_+(f)$.

Bắt đầu với $\mathfrak{p} \in D_+(f)$. Với $a \in S_n$, phân thức $a^d/f^n$ nằm trong $\mathfrak{p}S_f$ đúng khi $a^d \in \mathfrak{p}$, tức là khi $a \in \mathfrak{p}$. Vậy @eq:prj-inverse cho lại $\mathfrak{p}$. Bắt đầu với $\mathfrak{q}$. Một phần tử $h = a/f^m$ với $a \in S_{md}$ nằm trong $\mathfrak{p}S_f$ đúng khi $a \in \mathfrak{p}$. Điều này có nghĩa là $h^d = a^d/f^{md} \in \mathfrak{q}$, tức là $h \in \mathfrak{q}$. Do đó $\varphi_f$ là song ánh.

Với $\mathfrak{p} \in D_+(f)$, ta có $g \notin \mathfrak{p}$ đúng khi $g^d/f^e \notin \varphi_f(\mathfrak{p})$. Vậy $\varphi_f$ biến $D_+(fg)$ thành đúng $D(g^d/f^e)$. Mỗi tập mở cơ bản của $\operatorname{Spec} S_{(f)}$ có dạng này. Thật vậy, viết một phần tử cho trước thành $h = g/f^m$ với $m \ge 1$ và $g \in S_{md}$. Khi đó $g^d/f^{md} = h^d$, và $D(h^d) = D(h)$. Vậy các cơ sở của hai tôpô tương ứng với nhau.

*Phần 2.* Đặt $h = g^d/f^e$. Trong $S_{(fg)}$ nó có nghịch đảo $f^{d + e}/(fg)^d$, nên ánh xạ $S_{(f)}[h^{-1}] \to S_{(fg)}$ tồn tại. Nó là toàn ánh, vì với $a$ có bậc $m(d + e)$ thì
$$ \frac{a}{(fg)^m} = \frac{a\,g^{m(d - 1)}}{f^{m + me}} \cdot \Big( \frac{g^d}{f^e} \Big)^{-m} . $$ {#eq:prj-fraction}
Cho $a/f^m \in S_{(f)}$ trở thành $0$ trong $S_{fg}$. Khi đó $f^Ng^Na = 0$ với một $N$ nào đó, và vì vậy $h^N \cdot a/f^m = g^{Nd}a/f^{Ne + m} = 0$. Vậy ánh xạ là đơn ánh.

*Phần 3.* Trên $D_+(f)$, gọi $\mathcal{O}_f$ là bó cấu trúc của $\operatorname{Spec} S_{(f)}$, được chuyển sang bằng $\varphi_f$. Theo phần 2, các thu hẹp của $\mathcal{O}_f$ và $\mathcal{O}_g$ lên $D_+(fg)$ đều đẳng cấu với $\mathcal{O}_{fg}$. Trên một tập $D_+(fgh)$, tất cả các đẳng cấu này là các ánh xạ phân thức đến $S_{(fgh)}$. Vậy chúng thỏa mãn điều kiện để dán, và @thm:lrs-glue-sheaves cho $\mathcal{O}$. Các tập $D_+(f)$ phủ $\operatorname{Proj} S_\bullet$, nên nó là một lược đồ. Các ánh xạ $S_0 \to S_{(f)}$ tương thích với các phân thức, và chúng dán thành một cấu xạ đến $\operatorname{Spec} S_0$ (@thm:schm-glue).
:::

::: lean thm:prj-proj
:::

Lược đồ $\operatorname{Proj} S_\bullet$ được gọi là **Proj của một vành phân bậc**. Vành địa phương tại $\mathfrak{p}$ gồm các phân thức $a/s$ với $a$ và $s$ thuần nhất cùng bậc và $s \notin \mathfrak{p}$.

::: pitfall pit:prj-degree-zero (Các phần tử bậc 0)
Cho $f \in S_0$. Khi đó $D_+(f)$ là một tập mở, nhưng nói chung nó không phải là $\operatorname{Spec} (S_f)_0 = \operatorname{Spec} (S_0)_f$. Nó là nghịch ảnh của $D(f) \subseteq \operatorname{Spec} S_0$, nên nó là $\operatorname{Proj}$ của vành phân bậc $S_f$. Trong $\mathbb{P}^1_{\mathbb{Z}}$, tập $D_+(2)$ là đường thẳng xạ ảnh trên $\mathbb{Z}[1/2]$. Các hàm toàn cục của nó là $\mathbb{Z}[1/2]$, nhưng nó không afin. Các hàm cũng có thể khác nhau. Với $S_\bullet = \mathbb{Z}[x]/(2x)$ và $f = 1$ ta có $(S_f)_0 = \mathbb{Z}$, nhưng $\operatorname{Proj} S_\bullet = D_+(x)$ là $\operatorname{Spec} \mathbb{F}_2$.
:::

## Trở lại với không gian xạ ảnh

::: proposition prop:prj-projective-space (Không gian xạ ảnh là một Proj) {lean="none: phát biểu dùng không gian xạ ảnh trên một vành như một lược đồ, mà Mathlib không có"}
Cho $A$ là một vành và $n \ge 0$, và cho $S_\bullet = A[x_0, \dots, x_n]$ với mọi $x_i$ có bậc $1$. Khi đó $\operatorname{Proj} S_\bullet$ là lược đồ $\mathbb{P}^n_A$ của @def:schm-projective-space, và $D_+(x_i)$ là mảnh $U_i$.
:::

::: proof
Một iđêan nguyên tố chứa mọi $x_i$ thì chứa $S_+$. Vậy các tập $D_+(x_i)$ tạo thành một phủ. Vành $S_{(x_i)}$ là $A[x_0/x_i, \dots, x_n/x_i]$, chính là vành $A_i$ của @eq:schm-pieces. Các vành của $D_+(x_ix_j)$, xem là một phần của $D_+(x_i)$ và của $D_+(x_j)$, là cùng một vành con $S_{(x_ix_j)}$ của $A[x_0^{\pm 1}, \dots, x_n^{\pm 1}]$. Vậy các ánh xạ chuyển là các ánh xạ đồng nhất, như trong @def:schm-projective-space, và @thm:schm-glue cho đẳng cấu.
:::

## Tính tách, và khi nào thì tựa compact

::: lemma lem:prj-radical (Một tập đóng rỗng) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $I$ là một iđêan thuần nhất của $S_\bullet$ và $g$ là thuần nhất có bậc dương. Khi đó $V_+(I) \subseteq V_+(g)$ khi và chỉ khi $g^N \in I$ với một $N \ge 1$ nào đó.
:::

::: proof
Nếu $g^N \in I$ thì mỗi iđêan nguyên tố chứa $I$ đều chứa $g$. Ngược lại, cho $V_+(I) \cap D_+(g)$ là rỗng, và đặt $e = \deg g$. Với các phần tử thuần nhất $a \in I$ có bậc $n$, các phân thức $a^e/g^n$ không cùng nằm trong một iđêan nguyên tố nào của $S_{(g)}$, theo phần 1 của @thm:prj-proj. Vậy chúng sinh ra iđêan $S_{(g)}$. Do đó $1 = a/g^m$ với $a \in I \cap S_{me}$, và $g^N = g^{N - m}a \in I$ với một $N$ đủ lớn.
:::

::: proposition prop:prj-separated (Proj là tách)
1. Cấu xạ $\operatorname{Proj} S_\bullet \to \operatorname{Spec} S_0$ là tách với mỗi vành phân bậc $S_\bullet$.
2. Lược đồ $\operatorname{Proj} S_\bullet$ là tựa compact khi và chỉ khi có hữu hạn phần tử thuần nhất $f_1, \dots, f_r$ bậc dương sao cho mỗi phần tử thuần nhất $g \in S_+$ có một lũy thừa nằm trong $(f_1, \dots, f_r)$.
:::

::: proof
1. Ta dùng phủ gồm các tập $D_+(f)$ và @prop:vlc-cover. Giao $D_+(f) \cap D_+(g) = D_+(fg)$ là afin. Theo @eq:prj-fraction, mỗi phần tử của $S_{(fg)}$ là tích của một phần tử của $S_{(f)}$ và phần tử $(g^d/f^e)^{-m} = f^{me}/g^{md}$ của $S_{(g)}$. Vậy $S_{(f)} \otimes_{S_0} S_{(g)} \to S_{(fg)}$ là toàn ánh.
2. Nếu $\operatorname{Proj} S_\bullet$ là tựa compact thì hữu hạn tập $D_+(f_i)$ phủ nó. Ngược lại, nếu hữu hạn tập $D_+(f_i)$ phủ nó thì nó là một hợp hữu hạn của các lược đồ afin, nên nó tựa compact. Chúng tạo thành một phủ đúng khi $V_+(f_1, \dots, f_r)$ là rỗng. Theo @lem:prj-radical, đây là điều kiện về các lũy thừa.
:::

::: lean prop:prj-separated
:::

Với $k[x_1, x_2, \dots]$ có vô hạn biến bậc $1$, lược đồ $\operatorname{Proj}$ không tựa compact. Hữu hạn phần tử $f_i$ bậc dương chỉ chứa hữu hạn biến, chẳng hạn $x_1, \dots, x_m$, và không có lũy thừa nào của $x_{m + 1}$ nằm trong $(x_1, \dots, x_m)$.

::: check chk:prj-proj
1. Cho $S_\bullet = k[x, y]$ với $\deg x = 1$ và $\deg y = 2$. Tìm $S_{(x)}$ và $S_{(y)}$.
2. Cho $S_\bullet = \mathbb{Z}[x, y]/(xy)$ với $x$ và $y$ có bậc $1$. Tìm các mảnh $D_+(x)$ và $D_+(y)$ và giao của chúng.
3. Chứng minh phần 1 của @thm:prj-proj dùng $d \ge 1$ ở đâu?
4. Cho $S_\bullet = A[x]$, và cho $T_\bullet$ là vành con gồm các đa thức có hệ số của $x$ bằng $0$. So sánh $\operatorname{Proj} S_\bullet$ và $\operatorname{Proj} T_\bullet$.
:::
