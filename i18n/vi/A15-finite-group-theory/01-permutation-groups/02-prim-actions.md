---
title: "Tác động bắc cầu và tác động chính quy"
source: content/A15-finite-group-theory/01-permutation-groups/02-prim-actions.md
source_hash: "0e9aec54"
translator: agent
reviewed_by: ""
---

Mỗi tác động bắc cầu ẩn chứa một nhóm con, đó là nhóm con ổn định của một điểm. Mục này chứng minh rằng nhóm con ấy xác định tác động. Sau đó ta hỏi những hoán vị nào của $X$ giao hoán với mọi phần tử của $G$.

## Một tác động là một nhóm con

Nhóm $S_3$ tác động lên ba điểm $1, 2, 3$. Nó cũng tác động lên ba chuyển vị của nó bằng phép liên hợp. Hãy gửi điểm $k$ tới chuyển vị giữ cố định $k$. Ánh xạ này là một song ánh, và nó biến tác động thứ nhất thành tác động thứ hai: nếu $g$ chuyển $k$ tới $l$, thì phép liên hợp bởi $g$ chuyển chuyển vị giữ cố định $k$ thành chuyển vị giữ cố định $l$. Vậy hai tác động chỉ khác nhau ở tên của các điểm.

::: definition def:prim-equivalent (Tác động tương đương) {lean="none: Mathlib có các song ánh đẳng biến, và không có từ riêng cho các tác động tương đương"}
Hai tác động của một nhóm $G$ lên các tập $X$ và $Y$ là *tương đương* nếu có một song ánh $f \colon X \to Y$ với $f(gx) = g f(x)$ với mọi $g \in G$ và mọi $x \in X$.
:::

Một phép tương đương giữ nguyên mọi con số của một tác động: độ dài các quỹ đạo, số điểm bất động của mỗi phần tử, cấp của mỗi nhóm con ổn định. Thật ra $G_x = G_{f(x)}$, vì $gx = x$ cũng có nghĩa là $gf(x) = f(x)$.

::: proposition prop:prim-cosets (Tác động bắc cầu và nhóm con) {lean="none: Mathlib có ánh xạ của phần 1 dưới dạng một tương đương từ tập thương tới quỹ đạo"}
Cho $G$ là một nhóm.

1. Nếu $G$ tác động bắc cầu lên $X$ và $x \in X$, thì ánh xạ $gG_x \mapsto gx$ là một phép tương đương từ tác động lên các lớp kề $G/G_x$ tới tác động lên $X$.
2. Với các nhóm con $H$ và $K$ của $G$, tác động lên $G/H$ và tác động lên $G/K$ tương đương khi và chỉ khi $H$ và $K$ liên hợp trong $G$.
:::

::: proof
Với phần 1, ta có $gx = hx$ khi và chỉ khi $h^{-1}g \in G_x$, và điều này có nghĩa là $gG_x = hG_x$. Vậy ánh xạ xác định tốt và là đơn ánh. Nó là toàn ánh vì tác động bắc cầu. Phần tử $a$ gửi $gG_x$ tới $agG_x$, và ảnh của lớp kề này là $agx = a(gx)$.

Với phần 2, cho $f \colon G/H \to G/K$ là một phép tương đương, và đặt $f(H) = aK$. Nhóm con ổn định của lớp kề $H$ là $H$. Nhóm con ổn định của $aK$ là $aKa^{-1}$, theo @lem:prim-transitive. Một phép tương đương giữ nguyên các nhóm con ổn định, nên $H = aKa^{-1}$. Ngược lại, giả sử $H = aKa^{-1}$ và đặt $f(gH) = gaK$. Nếu $h \in H$, thì $h = aka^{-1}$ với $k \in K$, và $gha K = gakK = gaK$. Vậy $f$ xác định tốt. Ánh xạ $gK \mapsto ga^{-1}H$ xác định tốt vì cùng lý do, và nó là ánh xạ ngược của $f$. Cuối cùng, $f(b \cdot gH) = bgaK = b f(gH)$.
:::

Vậy các tác động bắc cầu của $G$, sai khác một phép tương đương, tương ứng với các lớp liên hợp của các nhóm con của $G$. Nhóm $S_3$ có bốn lớp nhóm con, với các cấp 1, 2, 3 và 6. Nó có bốn tác động bắc cầu, trên 6, 3, 2 và 1 điểm.

::: pitfall pit:prim-same-size (Hai tác động trên các tập có cùng cỡ)
Các tác động bắc cầu của một nhóm trên các tập có cùng cỡ không nhất thiết tương đương. Cho $V = \{1, a, b, c\}$ là nhóm bốn Klein. Nó tác động lên các lớp kề của $\langle a \rangle$ và lên các lớp kề của $\langle b \rangle$, mỗi lần trên hai điểm. Trong tác động thứ nhất $a$ giữ cố định cả hai điểm, còn trong tác động thứ hai nó di chuyển chúng. Hai nhóm con $\langle a \rangle$ và $\langle b \rangle$ khác nhau, và trong một nhóm abel hai nhóm con khác nhau không bao giờ liên hợp.
:::

## Các tác động không có điểm bất động

Sáu phép quay của một hình lục giác đều tác động lên các đỉnh của nó, và với hai đỉnh bất kỳ có đúng một phép quay đưa đỉnh thứ nhất đến đỉnh thứ hai.

::: definition def:prim-regular (Tác động nửa chính quy và tác động chính quy) {lean="none: Mathlib có các tác động tự do, và dùng một tên khác cho chúng"}
Một tác động của $G$ lên $X$ là một **tác động nửa chính quy** nếu $G_x = 1$ với mọi $x \in X$. Nó là một **tác động chính quy** nếu nó nửa chính quy và bắc cầu.
:::

Nói bằng lời, một tác động là nửa chính quy nếu không phần tử nào khác 1 có điểm bất động. Theo định lý quỹ đạo và nhóm con ổn định, mỗi quỹ đạo của một tác động nửa chính quy có $|G|$ điểm, nên $|G|$ chia hết $|X|$. Nếu tác động là chính quy, thì $|G| = |X|$. Ngược lại, nếu $|G| = |X|$, thì một tác động bắc cầu là chính quy, và một tác động nửa chính quy cũng vậy. Tác động của $D_6$ lên các đỉnh của một hình lục giác không nửa chính quy, vì một phép phản xạ có trục đi qua hai đỉnh giữ cố định cả hai đỉnh đó.

Theo @prop:prim-cosets, mỗi tác động chính quy của $G$ tương đương với một mẫu duy nhất, là tác động lên các lớp kề của nhóm con tầm thường. Đó là tác động của $G$ lên chính nó. Có hai cách tự nhiên để viết tác động này. Với $a, b \in G$, đặt

$$
\lambda_a(x) = ax, \qquad \rho_b(x) = xb^{-1} \qquad (x \in G) .
$$ {#eq:prim-translations}

Các *phép tịnh tiến trái* $\lambda_a$ tạo thành nhóm hoán vị $\lambda(G)$, và các *phép tịnh tiến phải* $\rho_b$ tạo thành $\rho(G)$. Ta cần phần tử nghịch đảo trong $\rho_b$ để có $\rho_b \rho_c = \rho_{bc}$. Cả hai nhóm đều chính quy trên $G$. Chúng giao hoán với nhau, vì $a(xb^{-1}) = (ax)b^{-1}$. @fig:prim-regular vẽ chúng cho $S_3$.

::: figure fig:prim-regular {fig=a15-prim-regular width=0.95}
Nhóm $S_3$ dưới dạng đồ thị Cayley cho $a = (1\ 2\ 3)$, với các mũi tên liền nét từ $x$ tới $xa$, và $b = (1\ 2)$, với các đường đứt nét từ $x$ tới $xb$. Trái: các mũi tên đậm vẽ phép tịnh tiến trái $x \mapsto bx$. Nó chuyển cả đồ thị thành chính đồ thị ấy và đổi chỗ hai tam giác. Phải: các mũi tên đậm vẽ phép tịnh tiến phải $x \mapsto xb$. Nó chuyển mỗi điểm dọc theo đường đứt nét của điểm đó, và nó đảo chiều các mũi tên liền nét của mỗi tam giác.
:::

Một phép tịnh tiến trái $\lambda_g$ giữ nguyên các mũi tên của đồ thị Cayley (@def:cos-cayley-graph), vì nó gửi mũi tên từ $x$ tới $xs$ thành mũi tên từ $gx$ tới $gxs$. Các mũi tên chính là các phép tịnh tiến phải được vẽ lên giấy. Định lý tiếp theo tìm mọi hoán vị giao hoán với một nhóm bắc cầu cho trước.

## Các hoán vị giao hoán với một nhóm bắc cầu

::: theorem thm:prim-centralizer (Tâm hóa tử của một nhóm bắc cầu) {lean="none: không có trong Mathlib ở dạng này"}
Cho $G$ là một nhóm con bắc cầu của $\operatorname{Sym}(X)$, gọi $C$ là tâm hóa tử của $G$ trong $\operatorname{Sym}(X)$, và cho $x \in X$. Khi đó $C$ nửa chính quy, và $C \cong N_G(G_x)/G_x$.
:::

::: proof
Giả sử $c \in C$ giữ cố định một điểm $y$. Với mỗi $g \in G$ ta có $c(gy) = g(cy) = gy$. Vì $G$ bắc cầu, $c$ giữ cố định mọi điểm, tức là $c = 1$. Vậy $C$ nửa chính quy.

Bây giờ ta dựng một đồng cấu từ $N = N_G(G_x)$ lên $C$. Một phần tử $c \in C$ được xác định bởi ảnh của $x$, và ảnh này phải có dạng $n^{-1}x$ với một $n \in G$ nào đó. Với $n \in N$, ta thử đặt
$$
c_n(gx) = g n^{-1} x \qquad (g \in G) .
$$ {#eq:prim-centralizer-map}
Ánh xạ này có xác định tốt không? Nếu $gx = hx$, thì $h = gk$ với $k \in G_x$. Khi đó $hn^{-1}x = g n^{-1} (nkn^{-1}) x = gn^{-1}x$, vì $nkn^{-1} \in G_x$. Đây là chỗ ta cần $n$ chuẩn hóa $G_x$. Ánh xạ $c_n$ giao hoán với $G$, vì $c_n(agx) = agn^{-1}x = a \, c_n(gx)$. Tiếp theo, $c_n(c_m(gx)) = c_n(gm^{-1}x) = gm^{-1}n^{-1}x = c_{nm}(gx)$. Do đó $c_n c_{n^{-1}} = c_1 = 1$, nên mỗi $c_n$ là một hoán vị, và $n \mapsto c_n$ là một đồng cấu $N \to C$. Hạt nhân của nó gồm các $n \in N$ với $n^{-1}x = x$, và đó là $G_x$.

Còn phải chứng minh rằng mỗi $c \in C$ là một $c_n$ nào đó. Chọn $n \in G$ với $cx = n^{-1}x$. Với $k \in G_x$ ta có $kn^{-1}x = kcx = ckx = cx = n^{-1}x$. Vậy $nkn^{-1}$ giữ cố định $x$. Điều này cho thấy $nG_xn^{-1} \subseteq G_x$, và hai vế có cùng cấp, nên $n \in N$. Cuối cùng, $c(gx) = gcx = gn^{-1}x = c_n(gx)$ với mọi $g$. Định lý đẳng cấu thứ nhất cho $N/G_x \cong C$.
:::

Những điểm nào có thể là ảnh của $x$ dưới $C$? Chứng minh cho biết: đó là các điểm $n^{-1}x$ với $n \in N_G(G_x)$. Đây đúng là các điểm mà $G_x$ giữ cố định, vì $G_x \le G_{gx} = gG_xg^{-1}$ có nghĩa là $g$ chuẩn hóa $G_x$. Vì $C$ nửa chính quy, cấp của nó bằng số điểm mà $G_x$ giữ cố định.

::: example ex:prim-hexagon-centralizer (Hình lục giác)
Cho $D_6$ tác động lên các đỉnh $0, 1, \dots, 5$ của một hình lục giác. Nhóm con ổn định của đỉnh 0 có cấp 2 và chứa phép phản xạ $t \mapsto -t$. Phép này giữ cố định 0 và 3. Vậy tâm hóa tử của $D_6$ trong $S_6$ có hai phần tử, là phần tử đơn vị và một phần tử đổi chỗ 0 và 3. Phần tử thứ hai là phép quay $t \mapsto t + 3$. Với $S_n$, $n \ge 3$, nhóm con ổn định của một điểm không giữ cố định điểm nào khác, và chỉ phần tử đơn vị giao hoán với cả $S_n$. Với nhóm của hai cách tráo trong Mục 1.1, cùng lập luận đó cho thấy tâm hóa tử là tầm thường.
:::

Nếu $G$ chính quy, thì $G_x = 1$ và $N_G(G_x) = G$. Vậy tâm hóa tử của $\lambda(G)$ trong $\operatorname{Sym}(G)$ có cấp $|G|$. Nó chứa $\rho(G)$, cũng có cấp ấy. Do đó các hoán vị giao hoán với mọi phép tịnh tiến trái là các phép tịnh tiến phải, và không còn hoán vị nào khác.

## Nhóm toàn hình

Ta đi thêm một bước và hỏi những hoán vị nào của $G$ chuẩn hóa $\lambda(G)$. Trong số đó có các phần tử của $\operatorname{Aut}(G)$, vì với $\alpha \in \operatorname{Aut}(G)$

$$
\alpha \lambda_a \alpha^{-1}(x) = \alpha(a \, \alpha^{-1}(x)) = \alpha(a) x = \lambda_{\alpha(a)}(x) .
$$ {#eq:prim-aut-normalizes}

::: definition def:prim-holomorph (Nhóm toàn hình) {lean="none: Mathlib có tích nửa trực tiếp và không có tên cho nhóm này"}
**Nhóm toàn hình** (holomorph) của một nhóm $G$ là tích nửa trực tiếp $\operatorname{Hol}(G) = G \rtimes \operatorname{Aut}(G)$, trong đó $\alpha \in \operatorname{Aut}(G)$ tác động lên $G$ theo $g \mapsto \alpha(g)$.
:::

::: theorem thm:prim-holomorph (Nhóm toàn hình là một chuẩn hóa tử) {lean="none: không có trong Mathlib"}
Gọi $M$ là chuẩn hóa tử của $\lambda(G)$ trong $\operatorname{Sym}(G)$. Khi đó $M = \{\lambda_a \alpha : a \in G, \ \alpha \in \operatorname{Aut}(G)\}$. Nhóm con ổn định của điểm $1$ trong $M$ là $\operatorname{Aut}(G)$, và $M \cong \operatorname{Hol}(G)$. Nhóm $M$ chứa $\rho(G)$.
:::

::: proof
Theo @eq:prim-aut-normalizes, mỗi tích $\lambda_a \alpha$ chuẩn hóa $\lambda(G)$. Ngược lại, cho $f \in M$ và $a = f(1)$. Khi đó $h = \lambda_a^{-1} f$ nằm trong $M$ và giữ cố định 1. Ta chứng minh rằng $h$ là một tự đẳng cấu của $G$. Với $b \in G$, hoán vị $h \lambda_b h^{-1}$ là một phép tịnh tiến trái, gọi nó là $\lambda_{\beta(b)}$. Phép liên hợp bởi $h$ là một tự đẳng cấu của $\lambda(G)$, nên $\beta \in \operatorname{Aut}(G)$. Áp dụng $h\lambda_b = \lambda_{\beta(b)}h$ vào điểm 1. Vì $h(1) = 1$, ta được $h(b) = \beta(b)$. Vậy $h = \beta$ là một tự đẳng cấu, và $f = \lambda_a h$ có dạng cần tìm.

Một phần tử $\lambda_a \alpha$ gửi 1 tới $a$. Vậy nhóm con ổn định của 1 trong $M$ là $\operatorname{Aut}(G)$, và $\lambda(G) \cap \operatorname{Aut}(G) = 1$. Do đó $\operatorname{Aut}(G)$ là một phần bù của nhóm con chuẩn tắc $\lambda(G)$ trong $M$. Kết hợp @eq:prim-aut-normalizes và @thm:sdp-internal-semidirect, ta được $M \cong G \rtimes \operatorname{Aut}(G)$.

Đặt $c_b(x) = bxb^{-1}$. Khi đó $\lambda_{b^{-1}} c_b (x) = xb^{-1} = \rho_b(x)$, nên $\rho(G) \le M$.
:::

::: example ex:prim-holomorph-cyclic (Các ánh xạ affine)
Với $G = \mathbb{Z}/n$, các tự đẳng cấu là các ánh xạ $x \mapsto ux$ với $u \in U(n)$, theo @prop:hom-aut-cyclic. Vậy nhóm toàn hình gồm các ánh xạ $x \mapsto ux + b$, và nó có $n\varphi(n)$ phần tử. Với $n = 7$, đó là 42 ánh xạ. Với $n = 6$, ta chỉ được 12 ánh xạ, $x \mapsto \pm x + b$, và đây là $D_6$ trên các đỉnh của hình lục giác.
:::

::: check chk:prim-actions
1. Nhóm cyclic cấp 12 có bao nhiêu tác động bắc cầu, sai khác một phép tương đương? Những tác động nào trong số đó là trung thành?
2. Nhóm nhị diện $D_5$ tác động lên các đỉnh của một hình ngũ giác. Tìm tâm hóa tử của nó trong $S_5$.
3. Một hoán vị $f$ của $\mathbb{Z}/5$ thỏa mãn $f(x + 1) = f(x) + 2$ với mọi $x$. $f$ là hoán vị nào, và vì sao nó nằm trong nhóm toàn hình?
:::
