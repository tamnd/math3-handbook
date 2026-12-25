---
title: "Các họ như hàm tử"
source: content/G13-schemes/12-functor-of-points/07-fop-moduli.md
source_hash: "062e3251"
translator: agent
reviewed_by: ""
---

## Các điểm trên một đường thẳng

Một họ gồm $n$ điểm trên một đường thẳng là gì? Hai điểm có thể chập vào nhau, nên các tập hợp là chưa đủ. Ta lấy các lược đồ con đóng luôn có bậc $n$. Với một lược đồ $T$, gọi $F_n(T)$ là tập các lược đồ con đóng $Z \subseteq \mathbb{A}^1_T$ sao cho $\pi : Z \to T$ hữu hạn và $\pi_\ast\mathcal{O}_Z$ tự do địa phương hạng $n$. Một phép đổi cơ sở bảo toàn các điều kiện này, nên $F_n$ là một hàm tử.

::: proposition prop:fop-points-on-line (Các điểm trên một đường thẳng là các đa thức) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Với mọi vành $A$, mỗi phần tử của $F_n(\operatorname{Spec} A)$ là $\operatorname{Spec} A[x]/(f)$ với đúng một đa thức monic
$$ f = x^n - c_1x^{n - 1} + c_2x^{n - 2} - \dots + (-1)^nc_n . $$ {#eq:fop-monic}
Vậy $\mathbb{A}^n$ với các tọa độ $c_1, \dots, c_n$ biểu diễn $F_n$.
:::

::: proof
Nếu $f$ là monic bậc $n$ thì $A[x]/(f)$ tự do với cơ sở $1, x, \dots, x^{n - 1}$, theo phép chia có dư. Vậy nó cho một phần tử của $F_n(\operatorname{Spec} A)$.

Ngược lại, cho $Z = \operatorname{Spec} B$ với $B = A[x]/J$ là một phần tử của tập này. Xét ánh xạ $\varphi : A^n \to B$, $(a_i) \mapsto \sum_{i < n} a_ix^i$, và một iđêan nguyên tố $\mathfrak{p}$ của $A$ với trường thặng dư $\kappa$. Vành $B \otimes_A \kappa$ là một thương $n$ chiều của $\kappa[x]$, nên nó là $\kappa[x]/(g)$ với $\deg g = n$. Do đó $\varphi \otimes \kappa$ là toàn ánh. Đối hạt nhân của $\varphi$ là hữu hạn sinh, và theo bổ đề Nakayama, địa phương hóa của nó tại mỗi $\mathfrak{p}$ là $0$. Vậy $\varphi$ là toàn ánh. Một cách địa phương trên $\operatorname{Spec} A$, môđun $B$ tự do hạng $n$, và $\varphi$ là một ma trận vuông $M$. Vì $\varphi$ là toàn ánh, có một ma trận $N$ với $MN = 1$. Vậy $\det M$ khả nghịch, và $\varphi$ là một đẳng cấu.

Vì thế trong $B$ phần tử $x^n$ viết được theo đúng một cách thành một tổ hợp của $1, \dots, x^{n - 1}$ với các hệ số trong $A$. Điều này cho đúng một $f \in J$ monic bậc $n$. Ánh xạ $A[x]/(f) \to B$ gửi một cơ sở đến một cơ sở. Vậy nó là một đẳng cấu, và $J = (f)$.

Một đồng cấu $A \to A'$ gửi $f$ đến đa thức của kéo lùi của $Z$. Với một $T$ bất kỳ, các đa thức trên các tập mở afin trùng nhau trên các tập nhỏ hơn, vì chúng là duy nhất. Vậy chúng dán lại thành $n$ hàm $c_1, \dots, c_n$ trên $T$, tức là thành một cấu xạ $T \to \mathbb{A}^n$.
:::

Chứng minh này không cần vành Noether nào. Với các điểm $a_1, \dots, a_n \in A$ và $f = \prod (x - a_i)$, số $c_i$ là [[elementary-symmetric-polynomial|đa thức đối xứng sơ cấp]] thứ $i$ của các $a_j$. Vậy thứ tự của các điểm không có ý nghĩa, và các tọa độ quên nó đi. Trong @fig:fop-line-points bạn thấy một họ gồm ba điểm.

::: figure fig:fop-line-points {fig=g13-fop-line-points width=0.95}
Ba điểm có tổng $0$ chuyển động trên một đường thẳng và gặp nhau tại thời điểm $t = 0$. Phải: đa thức $x^3 + c_2x - c_3$ của ba điểm, xem như một điểm của mặt phẳng $c_1 = 0$ trong $\mathbb{A}^3$. Trên đường cong $4c_2^3 + 27c_3^2 = 0$ hai trong ba điểm trùng nhau.
:::

::: example ex:fop-two-points (Hai điểm)
Với $n = 2$, ta viết $f = x^2 - sx + p$ với tổng $s$ và tích $p$. Hai điểm bằng nhau trên đường cong $s^2 = 4p$. Trên $k[\varepsilon]$, điểm kép $x^2 = 0$ có nhiều chuyển động nhỏ. Với $f = x^2 - \varepsilon x$, một điểm đứng yên và điểm kia chuyển động với vận tốc $1$, vì $f = x(x - \varepsilon)$. Với $f = x^2 - \varepsilon$, tổng không thay đổi, và không có $a \in k[\varepsilon]$ nào có $f(a) = 0$. Không gian tiếp xúc của $\mathbb{A}^2$ tại điểm này có số chiều $2$.
:::

## Hàm tử Hilbert

Câu hỏi này cũng có nghĩa với các lược đồ con của một không gian bất kỳ.

::: definition def:fop-hilbert (Hàm tử Hilbert) {lean="none: Mathlib không có hàm tử Hilbert"}
Cho $X$ là một $S$-lược đồ. **Hàm tử Hilbert** của $X$ trên $S$ gửi một $S$-lược đồ $T$ đến tập các lược đồ con đóng $Z \subseteq X_T$ phẳng, riêng và trình bày hữu hạn trên $T$. Các ánh xạ của nó là phép kéo lùi của các lược đồ con.
:::

Tính phẳng là điều giữ các thớ $Z_t$ lại với nhau, như ta đã thấy trong Chương 11. Với một lược đồ con đóng của $\mathbb{P}^n_T$ phẳng trên một $T$ Noether địa phương, đa thức Hilbert của các thớ là hằng địa phương (@thm:flm-hilbert). Vậy hàm tử này tách thành các phần, mỗi đa thức một phần.

::: theorem thm:fop-hilbert (Grothendieck, các lược đồ Hilbert) {lean="none: stated here, not proved"}
Cho $S$ là một lược đồ Noether và $X$ là một lược đồ con đóng của $\mathbb{P}^n_S$. Trên các $S$-lược đồ Noether địa phương, hàm tử Hilbert của $X$ trên $S$ được biểu diễn bởi một hợp rời của các lược đồ $\operatorname{Hilb}^P$, mỗi đa thức Hilbert $P$ một lược đồ. Mỗi $\operatorname{Hilb}^P$ là xạ ảnh trên $S$.
:::

Định lý này được chứng minh trong [@grothendieck1961b, Section 3], và [@fantechi2005] có một chứng minh với đầy đủ chi tiết. Lược đồ này là *lược đồ Hilbert* của $X$. Với các không gian con tuyến tính của $\mathbb{P}^{n - 1}$ có số chiều $r - 1$, nó là lược đồ Grassmann. Với $P = 1$, nó là chính $X$, vì một họ gồm một điểm là một lát cắt.

## Các phân thớ đường không có không gian như vậy

Các phân thớ đường trên $X_T$ trông giống một ví dụ tương tự. Nhưng phép thử đầu tiên của @thm:fop-representable không đạt.

::: proposition prop:fop-pic (Hàm tử của các phân thớ đường không phải là một bó) {lean="none: phát biểu dùng nhóm Picard của một lược đồ, mà Mathlib không có"}
Cho $X$ là một lược đồ khác rỗng trên một trường $k$. Hàm tử $T \mapsto \operatorname{Pic}(X_T)$ trên các $k$-lược đồ không phải là một bó Zariski. Vậy không có lược đồ nào biểu diễn nó.
:::

::: proof
Cho $T = \mathbb{P}^1_k$ với phủ $T = U_0 \cup U_1$ của nó, và $\mathcal{L} = q^\ast\mathcal{O}(1)$ với phép chiếu $q : X_T \to T$. Thu hẹp của $\mathcal{O}(1)$ lên $U_i$ là tầm thường. Vậy $\mathcal{L}$ và $\mathcal{O}_{X_T}$ có cùng các thu hẹp lên $X_{U_0}$ và lên $X_{U_1}$, sai khác đẳng cấu. Ta chứng tỏ rằng chúng không đẳng cấu. Chọn một điểm của $X$, và gọi $K$ là trường thặng dư của nó. Điểm này cho một cấu xạ $\mathbb{P}^1_K \to X_T$ trên $T$. Kéo lùi của $\mathcal{L}$ là $\mathcal{O}(1)$ trên $\mathbb{P}^1_K$, và bó này không tầm thường theo @cor:lbd-pic-pn. Vậy $\mathcal{L}$ không tầm thường.
:::

Điều gì đã hỏng? Một phân thớ đường có các tự đẳng cấu, đó là các phần tử khả nghịch. Dùng chúng, ta có thể dán các phân thớ tầm thường và được một phân thớ không tầm thường. Một cách sửa thường gặp là bỏ đi các phân thớ đến từ $T$. Giả sử $X$ xạ ảnh và phẳng trên một lược đồ Noether địa phương $S$, có các thớ hình học nguyên và có một lát cắt $S \to X$. Khi đó có một lược đồ biểu diễn $T \mapsto \operatorname{Pic}(X_T)/\operatorname{Pic}(T)$ trên các $S$-lược đồ Noether địa phương. Đó là *lược đồ Picard*, và phần của Kleiman trong [@fantechi2005] có chứng minh. Với các đường cong, nó tách thành các phần theo bậc. Trong một họ xạ ảnh phẳng các đường cong trên một đáy Noether địa phương, bậc của một phân thớ đường trên các thớ là hằng địa phương. Lý do là các đa thức Hilbert của $\mathcal{L}$ và $\mathcal{O}$ là hằng địa phương [@hartshorne1977, Section III.9].

## Moduli

::: definition def:fop-moduli (Không gian moduli mịn)
Cho $F$ là một hàm tử gửi một lược đồ $T$ đến tập các lớp đẳng cấu của các họ trên $T$ gồm một loại đối tượng nào đó. Một lược đồ $M$ cùng với một đẳng cấu $h_M \cong F$ là một **không gian moduli mịn** cho các đối tượng này. Họ trên $M$ ứng với $\operatorname{id}_M$ là *họ phổ dụng*.
:::

::: lean def:fop-moduli
:::

Theo bổ đề Yoneda, mỗi họ trên $T$ là kéo lùi của họ phổ dụng theo đúng một cấu xạ $T \to M$. Các lược đồ Grassmann, các không gian xạ ảnh và các lược đồ Hilbert là các không gian moduli mịn. Các đối tượng của chúng là các đối tượng con của một đối tượng cố định, hoặc các thương, và các đối tượng như vậy không có tự đẳng cấu.

::: example ex:fop-no-moduli (Các đường cong giống 0)
Gọi $F(T)$ là tập các lớp đẳng cấu của các $T$-lược đồ xạ ảnh trơn có các thớ hình học đẳng cấu với $\mathbb{P}^1$. Giả sử một lược đồ $M$ biểu diễn $F$. Theo @prop:schm-points, một phần tử của $M(\mathbb{R})$ là một điểm $x$ cùng với một đồng cấu $\kappa(x) \to \mathbb{R}$. Vậy ánh xạ $M(\mathbb{R}) \to M(\mathbb{C})$ là đơn ánh. Nhưng đường conic $x^2 + y^2 + z^2 = 0$ và $\mathbb{P}^1_{\mathbb{R}}$ không đẳng cấu trên $\mathbb{R}$, còn trên $\mathbb{C}$ thì chúng đẳng cấu (@ex:flm-conic). Vậy không có không gian moduli mịn nào.
:::

Hai đường cong thực này khác nhau ở tự đẳng cấu của $\mathbb{P}^1_{\mathbb{C}}$ dùng để dán chúng (@ex:flm-conic). Với mọi $g$ đều có những đường cong giống $g$ mang tự đẳng cấu, và cùng một vấn đề trở lại. Lý thuyết các *stack* giữ lại các tự đẳng cấu như một phần của dữ liệu (G23).

::: check chk:fop-moduli
1. Họ nào trên $T = \operatorname{Spec} k[t]$ ứng với cấu xạ $T \to \mathbb{A}^2$, $s = 0$, $p = -t$? Mô tả các thớ trên $t = 0$ và $t = 1$.
2. Vì sao lược đồ con đóng $tx = 1$ của $\mathbb{A}^1_T$ trên $T = \operatorname{Spec} k[t]$ không phải là một phần tử của $F_n(T)$ nào?
3. Khẳng định trong @prop:fop-pic có đúng với $X = \operatorname{Spec} k$ không? Khi đó thương $\operatorname{Pic}(X_T)/\operatorname{Pic}(T)$ là gì?
4. Chứng tỏ rằng không có không gian moduli mịn cho các bó tự do địa phương hạng $2$, sai khác đẳng cấu.
:::
