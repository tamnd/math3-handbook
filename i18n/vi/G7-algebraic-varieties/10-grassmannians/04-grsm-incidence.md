---
title: "Đa tạp liên thuộc"
source: content/G7-algebraic-varieties/10-grassmannians/04-grsm-incidence.md
source_hash: "7ef50028"
translator: agent
reviewed_by: ""
---

## Hai phép chiếu

Tập mọi đường thẳng trong $\mathbb{P}^3$ cắt một đường cong cho trước lớn đến đâu? Ta có thể chọn một điểm của đường cong, với một tham số, rồi chọn một đường thẳng đi qua nó, với hai tham số. Nhưng cách này đếm các cặp gồm một điểm *và* một đường thẳng. Một đường thẳng cắt đường cong tại hai điểm được đếm hai lần.

Vậy ta nghiên cứu chính các cặp ấy. Trước hết lấy mọi cặp gồm một điểm và một đường thẳng đi qua nó:
$$ I = \{ (x, L) \in \mathbb{P}^3 \times \mathrm{Gr}(2, 4) : x \in L \} . $$
Tập này có hai phép chiếu (@fig:grsm-incidence). Trên một điểm $x$ là mặt phẳng $\Pi_x$ gồm mọi đường thẳng đi qua $x$. Trên một đường thẳng $L$ là chính đường thẳng đó. Cả hai cách đếm cho cùng một số chiều: ta có $3 + 2 = 5$ và $4 + 1 = 5$.

::: figure fig:grsm-incidence {fig=g7-grsm-incidence width=0.85}
Đa tạp liên thuộc của các điểm và các đường thẳng trong không gian, với hai phép chiếu của nó. Mỗi số là một số chiều. Số chiều ở trên là tổng của số chiều ở dưới và số chiều của thớ, ở cả hai bên.
:::

Một **đa tạp liên thuộc** là một tập con đóng của một tích các đa tạp, có các điểm là những cặp đối tượng ở một vị trí cho trước đối với nhau. Các ví dụ về vị trí là “$x$ nằm trong $W$” và “$W$ nằm trong $X$”. Một phép chiếu thường có các thớ dễ hiểu, và phép chiếu kia trả lời câu hỏi. Công cụ là @thm:vdim-irreducible cho phép chiếu thứ nhất và @thm:vdim-fibres cho phép chiếu thứ hai, như trong @ex:vdim-incidence.

Với $d \ge 1$, gọi $S_d$ là không gian các dạng bậc $d$ trong $S = k[x_0, \dots, x_{n - 1}]$. Các siêu mặt bậc $d$ trong $\mathbb{P}^{n - 1}$ được cho bởi các điểm $[F]$ của không gian xạ ảnh $\mathbb{P}(S_d)$ có số chiều $\binom{n - 1 + d}{d} - 1$. Ta cho phép mọi dạng khác không, kể cả các dạng có nhân tử bội.

::: proposition prop:grsm-incidence (Hai đa tạp liên thuộc) {lean="none: Mathlib has no products of Grassmannians with projective spaces as varieties and no theorem on the dimension of fibres, so these incidence varieties have no statement there"}
Cho $0 < r < n$ và $d \ge 1$.

1. Tập $\{ (x, W) \in \mathbb{P}^{n - 1} \times \mathrm{Gr}(r, n) : x \in W \}$ là đóng và bất khả quy, có số chiều $r(n - r) + r - 1$.
2. Tập $\{ (W, [F]) \in \mathrm{Gr}(r, n) \times \mathbb{P}(S_d) : F = 0 \text{ trên } W \}$ là đóng và bất khả quy, có số chiều
$$ r(n - r) + \dim \mathbb{P}(S_d) - \binom{r - 1 + d}{d} . $$ {#eq:grsm-incidence-dim}
:::

::: proof
Ta chứng minh phần 1. Phần 2 là @exr:grsm-incidence.

Cho $x = [w]$, và cho $\omega$ là tích ngoài của một cơ sở của $W$. Khi đó $w \in W$ khi và chỉ khi $w \wedge \omega = 0$ (@cor:wedge-span). Các tọa độ của $w \wedge \omega$ là song thuần nhất bậc $(1, 1)$ theo các tọa độ của $w$ và các $p_I(W)$. Vậy tập này đóng (@prop:mrat-product). Nó là một đa tạp xạ ảnh.

Bây giờ lấy phép chiếu đến $\mathrm{Gr}(r, n)$. Thớ trên $W$ là không gian con tuyến tính $\mathbb{P}(W)$ của $\mathbb{P}^{n - 1}$. Nó bất khả quy, có số chiều $r - 1$, và nó không bao giờ rỗng. Đa tạp $\mathrm{Gr}(r, n)$ bất khả quy có số chiều $r(n - r)$ theo @prop:grsm-charts. Vậy @thm:vdim-irreducible cho khẳng định.
:::

Trong phần 2 số $\binom{r - 1 + d}{d}$ là số các điều kiện: đó là số chiều của không gian các dạng bậc $d$ trên $W$. Với một đường thẳng có $d + 1$ điều kiện.

## Các đường thẳng cắt một đa tạp

::: proposition prop:grsm-meeting (Các đường thẳng cắt một đa tạp) {lean="none: Mathlib has no Grassmannian as a variety and no theorem on the dimension of fibres, so the variety of lines that meet X has no statement there"}
Cho $X \subsetneq \mathbb{P}^{n - 1}$ là một đa tạp xạ ảnh bất khả quy có số chiều $m$, với $n \ge 3$. Tập các đường thẳng cắt $X$ là một tập con đóng bất khả quy của $\mathrm{Gr}(2, n)$ có số chiều $m + n - 2$.
:::

::: proof
Gọi $I_X$ là tập các cặp $(x, L)$ với $x \in X \cap L$. Theo phần 1 của @prop:grsm-incidence nó là một đa tạp xạ ảnh. Thớ trên một điểm $x = [w]$ của $X$ là tập mọi đường thẳng đi qua $x$. Đó là các điểm $[w \wedge v]$, và chúng lập thành một không gian con tuyến tính của không gian Plücker, có số chiều $n - 2$. Vậy $I_X$ bất khả quy, có số chiều $m + n - 2$ theo @thm:vdim-irreducible.

Tập đang xét là ảnh $Z$ của $I_X$ trong $\mathrm{Gr}(2, n)$. Vậy nó đóng (@cor:mrat-image) và bất khả quy. Để tìm số chiều của nó, chọn một điểm $q \notin X$, một điểm $x \in X$ và đường thẳng $L$ đi qua $q$ và $x$. Tập $X \cap L$ là một tập con đóng của $L$. Nó khác $L$ và khác rỗng, nên nó hữu hạn. Do đó thớ của $I_X \to Z$ trên $L$ có số chiều $0$. Theo phần 1 của @thm:vdim-fibres, $0 \ge \dim I_X - \dim Z$. Vì $\dim Z \le \dim I_X$, hai số chiều bằng nhau.
:::

Với một điểm trong $\mathbb{P}^3$ ta được mặt phẳng $\Pi_x$, có số chiều $2$. Với một đường thẳng trong $\mathbb{P}^3$ ta được số chiều $3$, phù hợp với thiết diện siêu phẳng của @sec:grsm-klein. Với một đường cong số chiều cũng là $3$. Theo @exr:grsm-chow có một phương trình, và bậc của nó là số điểm mà tại đó một mặt phẳng tổng quát cắt đường cong. Mọi đường thẳng đều cắt một mặt trong $\mathbb{P}^3$: số chiều là $2 + 2 = 4$.

## Cờ

Một điểm trên một đường thẳng trong một mặt phẳng là một *cờ* trong $\mathbb{P}^3$. Trong A2 một cờ có một không gian con với mỗi số chiều, và ta gọi nó là một *cờ đầy đủ*. Ở đây một cờ là một xích các không gian con có các số chiều cho trước bất kỳ.

::: definition def:grsm-flag (Đa tạp cờ)
Cho $0 < r_1 < r_2 < \dots < r_m < n$. **Đa tạp cờ** $\mathrm{Fl}(r_1, \dots, r_m; n)$ là tập các xích
$$ W_1 \subset W_2 \subset \dots \subset W_m \subset k^n , \qquad \dim W_i = r_i , $$
xem như một tập con của $\mathrm{Gr}(r_1, n) \times \dots \times \mathrm{Gr}(r_m, n)$.
:::

::: lean def:grsm-flag
:::

Tập này đóng, nên nó là một đa tạp xạ ảnh. Để thấy điều đó, cho $\omega$ là tích ngoài của một cơ sở của $W_2$. Điều kiện $W_1 \subset W_2$ nói rằng $w \wedge \omega = 0$ với các vectơ cơ sở $w$ của $W_1$. Trên một bản đồ $G_I$ của $\mathrm{Gr}(r_1, n)$ các vectơ này là các hàng của ma trận $X$ trong @prop:grsm-charts. Vậy điều kiện được cho bởi các đa thức theo các tọa độ của bản đồ và theo $\omega$, tuyến tính theo $\omega$. Theo @prop:mrat-product đây là một tập đóng trên mỗi bản đồ. Các bản đồ lập thành một phủ mở, nên điều kiện là đóng. Các điều kiện cho những bước khác cũng như vậy.

::: example ex:grsm-flags (Một điểm, một đường thẳng và một mặt phẳng)
Đa tạp liên thuộc $I$ của @fig:grsm-incidence là $\mathrm{Fl}(1, 2; 4)$. Đa tạp $\mathrm{Fl}(1, 2, 3; 4)$ gồm mọi cờ đầy đủ trong $\mathbb{P}^3$ có ánh xạ đến $\mathbb{P}^3$ cho bởi điểm. Các đường thẳng đi qua điểm này lập thành một $\mathbb{P}^2$, và các mặt phẳng chứa một đường thẳng cho trước lập thành một $\mathbb{P}^1$. Vậy số chiều là $3 + 2 + 1 = 6$.
:::

Trong @exr:grsm-full-flags ta xét các cờ đầy đủ trong $k^n$.

::: check chk:grsm-incidence
1. Số chiều của đa tạp các cặp $(x, h)$ gồm một điểm $x$ và một mặt phẳng $h$ trong $\mathbb{P}^3$ với $x \in h$ là bao nhiêu? Hãy tính nó bằng cả hai phép chiếu.
2. Để một mặt bậc $d$ trong $\mathbb{P}^3$ chứa một mặt phẳng cho trước cần bao nhiêu điều kiện? So sánh với số chiều của không gian các dạng bậc $d - 1$.
3. Cho $C$ và $C'$ là hai đường cong rời nhau trong $\mathbb{P}^3$. Bạn chờ đợi số chiều nào cho tập các đường thẳng cắt cả hai? Chứng minh điều đó cho hai đường thẳng chéo nhau.
:::
