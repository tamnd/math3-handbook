---
title: "Phép nổ một lược đồ con đóng"
source: content/G13-schemes/07-proj/07-prj-blow-up.md
source_hash: "31f2467a"
translator: agent
reviewed_by: ""
---

## Đại số Rees cho một lược đồ

Để nổ gốc tọa độ của mặt phẳng, G7 lấy bao đóng của đồ thị của $(x, y) \mapsto (x : y)$. Với một iđêan $I = (f_0, \dots, f_r)$ của một vành $A$, theo cách tương tự ta muốn có bao đóng của đồ thị của $q \mapsto (f_0(q) : \dots : f_r(q))$. Các hệ thức thuần nhất giữa các $f_i$ với hệ số trong $A$ là các hệ thức giữa các phần tử $f_it$ của [[rees-algebra|đại số Rees]] $A[It] = \bigoplus_{n \ge 0} I^nt^n$ (@def:acmp-rees-algebra). Vậy đại số Rees là vành tọa độ của bao đóng ấy. Nó chỉ phụ thuộc vào $I$, và $I$ có thể có vô hạn phần tử sinh.

::: definition def:prj-blow-up (Phép nổ một lược đồ con đóng) {lean="none: Mathlib không có các phép nổ"}
Cho $X = \operatorname{Spec} A$, và cho $Z = \operatorname{Spec} A/I$ là một lược đồ con đóng. **Phép nổ một lược đồ con đóng** $Z$ của $X$ là cấu xạ
$$ b : \operatorname{Bl}_Z X = \operatorname{Proj} A[It] \to X . $$ {#eq:prj-blow-up}
Lược đồ con đóng $E = b^{-1}(Z) = Z \times_X \operatorname{Bl}_Z X$ là **ước ngoại lệ của một phép nổ**.
:::

Với $f \in I$, gọi $A[I/f]$ là vành con của $A_f$ sinh bởi ảnh của $A$ và các phân thức $a/f$ với $a \in I$.

::: proposition prop:prj-blow-up-pieces (Các mảnh của một phép nổ) {lean="none: phát biểu dùng các phép nổ, mà Mathlib không có"}
1. Các tập $D_+(ft)$ phủ $\operatorname{Bl}_Z X$ nếu $f$ chạy qua một hệ phần tử sinh của $I$, và $D_+(ft) = \operatorname{Spec} A[I/f]$.
2. Trong $A[I/f]$, phần tử $f$ không phải là một ước của không, và $I \cdot A[I/f] = f \cdot A[I/f]$. Vậy trên $D_+(ft)$, $E$ được cho bởi một phương trình duy nhất $f = 0$.
3. Cấu xạ $b$ là một đẳng cấu trên $X \setminus Z$, và $b^{-1}(X \setminus Z)$ trù mật trong $\operatorname{Bl}_Z X$.
4. Ta có $E = \operatorname{Proj} \bigoplus_n I^n/I^{n + 1}$.
5. Nếu $I$ được sinh bởi $r + 1$ phần tử thì $\operatorname{Bl}_Z X$ là một lược đồ con đóng của $\mathbb{P}^r_A$ trên $A$. Vậy $b$ là xạ ảnh và riêng.
:::

::: proof
1. Các phần tử $ft$ sinh ra iđêan $S_+$ của $S_\bullet = A[It]$, nên các $D_+(ft)$ tạo thành một phủ. Một phần tử của $S_{(ft)}$ là $at^n/(ft)^n$ với $a \in I^n$. Ta gửi nó đến $a/f^n \in A_f$. Nó là $0$ trong $S_{(ft)}$ đúng khi $f^ma = 0$ với một $m$ nào đó, và điều này đúng khi và chỉ khi $a/f^n = 0$ trong $A_f$. Vậy ánh xạ là đơn ánh, và ảnh của nó là tập tất cả các $a/f^n$ với $a \in I^n$. Đây là $A[I/f]$.
2. Trong $A_f$, phần tử $f$ là khả nghịch, nên nó không phải là một ước của không trong một vành con. Với $a \in I$ ta có $a = f \cdot (a/f)$.
3. Trên $D(a)$ với $a \in I$, iđêan trở thành iđêan đơn vị, và theo @prop:prj-base-change ta được $\operatorname{Proj} A_a[t] = \operatorname{Spec} A_a$. Các tập này phủ $X \setminus Z$. Trên $D_+(ft)$, nghịch ảnh của $X \setminus Z$ là $D(f)$ theo phần 2. Tập này trù mật vì $f$ không phải là một ước của không: nếu $D(fh) = \emptyset$ thì $fh$ lũy linh, nên $h$ lũy linh.
4. Đây là @prop:prj-base-change với $A \to A/I$, vì $I^n \otimes_A A/I = I^n/I^{n + 1}$.
5. Với các phần tử sinh $f_0, \dots, f_r$, đồng cấu $A[x_0, \dots, x_r] \to A[It]$ với $x_i \mapsto f_it$ là toàn ánh. Dùng @prop:prj-maps và @thm:prj-projective-proper.
:::

Với một lược đồ con đóng $Z$ của một lược đồ $X$ bất kỳ, ta dán. Với một tập mở afin $U = \operatorname{Spec} A$ và $g \in A$, ta có $A[It]_g = A_g[I_gt]$, nên phép nổ của $U$ thu hẹp thành phép nổ của $D(g)$. Với hai tập mở afin $U$ và $U'$, giao của chúng được phủ bởi các tập vừa có dạng $D(g)$ trong $U$ vừa có dạng $D(g')$ trong $U'$. Trên một tập như vậy, cả hai phép nổ là phép nổ của cùng một vành theo cùng một iđêan. Các đồng nhất này trùng nhau trên các tập nhỏ hơn, và ta được $b : \operatorname{Bl}_Z X \to X$ và $E$ (@thm:lrs-glue-spaces).

Tên của iđêan ít quan trọng hơn bạn tưởng. Đại số Rees của $I^d$ là phần của $A[It]$ ở các bậc chia hết cho $d$, nên theo @prop:prj-veronese, các iđêan $I$ và $I^d$ có cùng một phép nổ. Nhưng $(x, y)$ và $(x^2, y)$, với cùng tập không điểm, có các phép nổ khác nhau (@ex:prj-two-blow-ups). Nếu $I$ lũy linh thì mọi $D_+(ft)$ là rỗng, và phép nổ cũng vậy. Phép nổ có một tính chất phổ dụng: nó là cách tốt nhất để làm cho $I$, về mặt địa phương, được sinh bởi một phần tử không phải là ước của không. Tính chất này được phát biểu và chứng minh trong Chương 9, bằng các phân thớ đường.

## Biến đổi ngặt và phép nổ của G7

::: proposition prop:prj-strict (Biến đổi ngặt) {lean="none: phát biểu dùng các phép nổ, mà Mathlib không có"}
Cho $Y = \operatorname{Spec} A/J$ là một lược đồ con đóng của $X = \operatorname{Spec} A$. Khi đó $\operatorname{Bl}_{Y \cap Z} Y$ là một lược đồ con đóng của $\operatorname{Bl}_Z X$. Trên $D_+(ft)$, iđêan của nó là hạt nhân của $A[I/f] \to (A/J)_f$. Nó là lược đồ con đóng nhỏ nhất của $\operatorname{Bl}_Z X$ chứa $b^{-1}(Y \setminus Z)$.
:::

::: proof
Đặt $\bar{I} = (I + J)/J$, là iđêan của $Y \cap Z = Y \times_X Z$ trong $A/J$. Đồng cấu $A[It] \to (A/J)[\bar{I}t]$ là toàn ánh, nên @prop:prj-maps cho một phép nhúng đóng giữa các phép nổ. Trên $D_+(ft)$ nó là $A[I/f] \to (A/J)[\bar{I}/f] \subseteq (A/J)_f$, và điều này cho hạt nhân. Tập $D_+(ft) \setminus E$ là $D(f) = \operatorname{Spec} A_f$, và ở đó $Y \setminus Z$ là $\operatorname{Spec} (A/J)_f$. Một lược đồ con đóng của $D_+(ft)$ với iđêan $K$ chứa nó đúng khi $K$ được gửi đến $0$ trong $(A/J)_f$. Vậy hạt nhân là $K$ lớn nhất có thể.
:::

Lược đồ con đóng này là *biến đổi ngặt* của $Y$. Với một lược đồ con đóng $Y$ của một lược đồ $X$ bất kỳ, các biến đổi ngặt trên các tập mở afin của $X$ dán lại, cũng như các phép nổ. Biến đổi ngặt không phải là $b^{-1}(Y)$, vốn chứa toàn bộ thớ trên mỗi điểm của $Y \cap Z$. Với một đường cong $C$ qua một điểm trơn $p$ của một mặt và $Z = \{p\}$, nó là biến đổi ngặt của @def:blw-transforms, theo mệnh đề tiếp theo.

::: proposition prop:prj-blow-up-g7 (Sự trùng khớp với G7) {lean="none: phát biểu dùng các phép nổ, mà Mathlib không có"}
Cho $k$ là đóng đại số, cho $X \subseteq \mathbb{P}^n$ là một đa tạp tựa xạ ảnh với lược đồ $W$ của @thm:schm-varieties, và cho $p \in X$. Khi đó $\operatorname{Bl}_{\{p\}} W$, với điểm rút gọn $\{p\}$, là lược đồ của đa tạp mà @def:blw-variety gọi là phép nổ của $X$ tại $p$. Các phép chiếu đến $X$ trùng nhau.
:::

::: proof
Cả hai cách dựng đều có tính địa phương trên $X$, và cả hai là đồng nhất trên $X \setminus \{p\}$. Vậy ta có thể thay $X$ bằng một lân cận mở afin $U$ của $p$ trong một không gian afin $\mathbb{A}^n \subseteq \mathbb{P}^n$ với $p$ là gốc tọa độ. Đặt $A = k[U]$. Các tọa độ $x_1, \dots, x_n$ sinh ra iđêan $\mathfrak{m}$ của $p$ trong $A$. Trong G7, phép nổ là bao đóng $\widetilde{U}$ của tập tất cả các $(q, (x_1(q) : \dots : x_n(q)))$ với $q \in U \setminus \{p\}$ trong $U \times \mathbb{P}^{n - 1}$.

Theo @prop:prj-blow-up-pieces, lược đồ $B = \operatorname{Bl}_{\{p\}} \operatorname{Spec} A$ là một lược đồ con đóng của $\mathbb{P}^{n - 1}_A = \operatorname{Spec} A \times_k \mathbb{P}^{n - 1}_k$. Các tọa độ của nó là các $x_it$. Trên mảnh $x_j \ne 0$, các tọa độ thuần nhất $x_i/x_j$ của một điểm trên $q \ne p$ là các giá trị $x_i(q)/x_j(q)$. Vậy các điểm đóng của $B$ trên $U \setminus \{p\}$ là các điểm của đồ thị. Chúng trù mật trong $B$ theo phần 3. Do đó các điểm đóng của $B$ tạo thành $\widetilde{U}$. Các vành $A[\mathfrak{m}/x_j] \subseteq A_{x_j}$ là rút gọn, vì $A$ rút gọn. Vậy $B$ là lược đồ con đóng rút gọn trên tập này (@prop:fpr-reduced), và đây là lược đồ của đa tạp $\widetilde{U}$. Nếu $X = \{p\}$ thì $\mathfrak{m} = 0$ và cả hai phép nổ là rỗng.
:::

## Hai ví dụ

::: example ex:prj-two-blow-ups (Phép nổ mặt phẳng theo iđêan của một điểm kép)
Cho $A = k[x, y]$. Phép nổ theo $(x, y)$ có các mảnh $k[x, y/x]$ và $k[y, x/y]$, là hai mặt phẳng (@ex:mph-blow-up). Bây giờ cho $I = (x^2, y)$. Các mảnh là
$$ A[y/x^2] = k[x, s], \ y = sx^2 , \qquad A[x^2/y] = k[x, y, u]/(uy - x^2) , $$ {#eq:prj-blow-up-pieces}
được dán bằng $s = 1/u$. Với vành thứ hai, lưu ý rằng $uy - x^2$ bất khả quy và $y$ không phải là ước của không modulo nó. Hơn nữa, cả hai vành trở thành $k[x, y, y^{-1}]$ nếu ta làm cho $y$ khả nghịch. Mảnh thứ nhất là một mặt phẳng. Mảnh thứ hai là mặt nón bậc hai của @fig:prj-homogeneous. Các đạo hàm $-2x$, $u$, $y$ của $uy - x^2$ và phương trình chỉ cùng triệt tiêu tại gốc tọa độ, kể cả trong đặc số $2$. Vậy phép nổ của một mặt trơn có thể có một điểm kỳ dị.

Ước ngoại lệ là $x^2 = 0$ trong mảnh thứ nhất và $y = 0$ trong mảnh thứ hai, nơi nó để lại $k[x, u]/(x^2)$. Vậy $E$ là đường thẳng xạ ảnh trên $k[x]/(x^2)$, một đường thẳng kép. Parabol $y = cx^2$ gặp nó tại $s = c$. Biến đổi ngặt của một đường thẳng $y = cx$ với $c \ne 0$ có $u = x/c$ và đi qua điểm kỳ dị (@fig:prj-blow-up).
:::

::: figure fig:prj-blow-up {fig=g13-prj-blow-up width=0.95}
Phép nổ mặt phẳng theo $(x^2, y)$. Trái: ba parabol $y = cx^2$ và một đường thẳng qua gốc tọa độ. Giữa: trong mảnh với các tọa độ $x$ và $s$, các parabol là các đường thẳng $s = c$. Phải: mảnh $uy = x^2$ là một mặt nón, và đường thẳng đi qua đỉnh của nó. Đường nét đậm là ước ngoại lệ.
:::

::: example ex:prj-arithmetic-blow-up (Một điểm đóng của đường thẳng afin trên các số nguyên)
Cho $A = \mathbb{Z}[x]$, cho $p$ là một số nguyên tố và $I = (p, x)$, là iđêan của điểm $0$ trong thớ trên $p$. Các mảnh là
$$ A[x/p] = \mathbb{Z}[s], \ x = ps , \qquad A[p/x] = \mathbb{Z}[x, u]/(ux - p) , $$ {#eq:prj-arithmetic-pieces}
được dán bằng $s = 1/u$. Ước ngoại lệ là $p = 0$ trong mảnh thứ nhất, với vành $\mathbb{F}_p[s]$, và là $x = 0$ trong mảnh thứ hai, với vành $\mathbb{F}_p[u]$. Vậy $E = \mathbb{P}^1_{\mathbb{F}_p}$.

Thớ của phép nổ trên số nguyên tố $p$ của $\mathbb{Z}$ thì lớn hơn. Trong mảnh thứ nhất nó là $E$. Trong mảnh thứ hai nó có vành $\mathbb{F}_p[x, u]/(xu)$. Đây là $E$ cùng với đường thẳng $u = 0$, biến đổi ngặt của $\mathbb{A}^1_{\mathbb{F}_p}$, và chúng gặp nhau tại một điểm. Trên mọi số nguyên tố khác, không có gì thay đổi.

Một số nguyên $c$ cho lược đồ con đóng $x = c$ của $\mathbb{A}^1_{\mathbb{Z}}$. Nó đi qua điểm đang xét đúng khi $p \mid c$. Trong mảnh thứ nhất nó trở thành $s = c/p$, nên nó gặp $E$ tại $c/p$ modulo $p$. Hai số $c$ và $c'$ như vậy được phép nổ tách ra đúng khi $c \not\equiv c'$ modulo $p^2$. Số $c/p$ modulo $p$ là hướng mà theo đó $c$ tiến đến $0$ tại số nguyên tố $p$.
:::

::: check chk:prj-blow-up
1. Tính cả hai mảnh và ước ngoại lệ của phép nổ của $k[x, y]$ theo $(x^2, y^2)$. Có mảnh nào kỳ dị dọc theo một đường thẳng không?
2. Các lược đồ $\operatorname{Bl}_X X$ và $\operatorname{Bl}_\emptyset X$ là gì?
3. Tìm biến đổi ngặt của đường cong có điểm lùi $y^2 = x^3$ trong cả hai mảnh của phép nổ mặt phẳng tại gốc tọa độ.
4. Với $p = 5$, xét các lược đồ con đóng $x = 5$, $x = 10$, $x = 30$, $x = 6$ của $\mathbb{A}^1_{\mathbb{Z}}$. Những lược đồ con nào gặp nhau trên $5$ trước phép nổ theo $(5, x)$, và những lược đồ con nào gặp nhau sau phép nổ ấy?
:::
