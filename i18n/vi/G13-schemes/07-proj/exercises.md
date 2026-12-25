---
title: "Bài tập"
source: content/G13-schemes/07-proj/exercises.md
source_hash: "c6e61b47"
translator: agent
reviewed_by: ""
---

::: exercise exr:prj-clear {level=1}
Tìm vectơ nguyên thủy của điểm $(3/4 : 5/6 : 1)$. Modulo những số nguyên tố nào thì một tọa độ của điểm trở thành $0$? Hãy cho các phép rút gọn ở đó.
:::

::: exercise exr:prj-point {level=1}
Cho $k$ là một trường và cho $x$ có bậc $1$. Mô tả các lược đồ $\operatorname{Proj} k[x]$ và $\operatorname{Proj} k[x]/(x^2)$.
:::

::: exercise exr:prj-conic-pieces {level=1}
Cho $C = \operatorname{Proj} A[x, y, z]/(xz - y^2)$ trên một vành $A$. Tính các vành của các mảnh $D_+(x)$, $D_+(y)$ và $D_+(z)$. Hai mảnh nào trong số đó phủ $C$, và hai mảnh này được dán như thế nào?
:::

::: exercise exr:prj-irrelevant {level=1}
Chứng tỏ rằng $(x, y)$ là iđêan nguyên tố thuần nhất duy nhất của $k[x, y]$ không phải là một điểm của $\operatorname{Proj} k[x, y]$. Với một vành $A$, những iđêan nguyên tố thuần nhất nào của $A[x, y]$ bị bỏ đi?
:::

::: exercise exr:prj-intersection {level=2}
Cho $f$ và $g$ là các phần tử thuần nhất bậc dương của một vành phân bậc.

1. Chứng tỏ rằng $D_+(f) \cap D_+(g) = D_+(fg)$.
2. Cho $f$ và $g$ có cùng bậc. Chứng tỏ rằng $D_+(f + g) \subseteq D_+(f) \cup D_+(g)$, và đưa ra một ví dụ mà hai vế khác nhau.
:::

::: exercise exr:prj-empty {level=2}
Chứng tỏ rằng $\operatorname{Proj} S_\bullet$ là rỗng khi và chỉ khi mọi phần tử của $S_+$ đều lũy linh. Hãy đưa ra một ví dụ trong đó $\operatorname{Proj} S_\bullet$ là rỗng và không lũy thừa nào của iđêan $S_+$ là $0$.
:::

::: exercise exr:prj-p112 {level=2}
Cho $k$ là đóng đại số. Chứng tỏ rằng $\mathbb{P}_k(1, 1, 2)$ có đúng một điểm đóng $q$ mà tại đó không gian vectơ $\mathfrak{m}_q/\mathfrak{m}_q^2$ có số chiều lớn hơn $2$. Đặc số có ảnh hưởng gì không?
:::

::: exercise exr:prj-saturate {level=2}
Tìm phép bão hòa của $I = (x^2y, xy^2)$ trong $k[x, y]$. Từ bậc nào trở đi thì $I$ và $I^{\mathrm{sat}}$ trùng nhau? Chúng xác định lược đồ con nào của $\mathbb{P}^1_k$?
:::

::: exercise exr:prj-product {level=2}
Cho $X$ và $Y$ là xạ ảnh trên $S$. Chứng tỏ rằng $X \times_S Y$ là xạ ảnh trên $S$. Sau đó cho $S = \operatorname{Spec} k$, $X = V_+(x_0x_1) \subset \mathbb{P}^1_k$ và $Y = \mathbb{P}^1_k$, và tìm các phương trình của ảnh của $X \times Y$ trong $\mathbb{P}^3_k$.
:::

::: exercise exr:prj-segre-product {level=3}
Cho $S_\bullet$ và $T_\bullet$ là các $A$-đại số phân bậc với $S_0 = T_0 = A$, được sinh trên $A$ bởi các phần tử bậc $1$, hữu hạn hay vô hạn phần tử. Đặt $R_\bullet = \bigoplus_n S_n \otimes_A T_n$. Chứng tỏ rằng $\operatorname{Proj} R_\bullet \cong \operatorname{Proj} S_\bullet \times_{\operatorname{Spec} A} \operatorname{Proj} T_\bullet$.
:::

::: exercise exr:prj-graph {level=3}
Cho $X$ và $Y$ là xạ ảnh trên một trường $k$. Chứng tỏ rằng mọi $k$-cấu xạ $u : X \to Y$ đều là xạ ảnh. Bạn dùng điều gì về $Y$?
:::

::: exercise exr:prj-p23 {level=3}
Chứng tỏ rằng $\mathbb{P}_A(2, 3) \cong \mathbb{P}^1_A$ với mỗi vành $A$. Vành $A[x, y]$ với các bậc $2$ và $3$ không được sinh bởi các phần tử bậc $1$. Bội nào của bậc giúp được ta?
:::

::: exercise exr:prj-finite {level=3}
Cho $B$ là một $A$-đại số hữu hạn. Chứng tỏ rằng $\operatorname{Spec} B$ là xạ ảnh trên $A$. Sau đó chứng minh lại điều này mà không dùng @prop:prj-quasi-proper: tìm một iđêan thuần nhất $I$ sao cho $\operatorname{Proj} A[x_0, \dots, x_r]/I$ là $\operatorname{Spec} B$, và chứng tỏ rằng không có điểm nào với $x_0 = 0$.
:::

::: exercise exr:prj-principal {level=3}
Cho $f$ là một phần tử của một vành $A$ không phải là ước của không. Chứng tỏ rằng phép nổ của $\operatorname{Spec} A$ theo $(f)$ là một đẳng cấu. Phép nổ của $\operatorname{Spec} k[x, y]/(xy)$ theo $(x)$ là gì?
:::

::: exercise exr:prj-hilbert {level=3}
Cho $k$ là một trường và $S_\bullet = k[x, y]$. Với một lược đồ con đóng $Z$ của $\mathbb{P}^1_k$ được xác định bởi $I$, gọi $P_Z$ là đa thức Hilbert của $S_\bullet/I$ (@thm:hsam-hilbert).

1. Chứng tỏ rằng $P_Z$ chỉ phụ thuộc vào $Z$.
2. Cho $d \ge 1$. Xét các dạng khác không bậc $d$, sai khác một nhân tử trong $k^\times$, và các lược đồ con đóng $Z$ với $P_Z = d$. Chứng tỏ rằng $F \mapsto \operatorname{Proj} S_\bullet/(F)$ là một song ánh từ tập thứ nhất đến tập thứ hai.
:::

::: exercise exr:prj-chow {level=4 source=grothendieck1961a}
Cho $S$ là một lược đồ Noether, và cho $X$ là một lược đồ nguyên, tách và có kiểu hữu hạn trên $S$. Chứng tỏ rằng có một lược đồ nguyên $X'$ tựa xạ ảnh trên $S$, một $S$-cấu xạ xạ ảnh toàn ánh $\pi : X' \to X$ và một tập mở khác rỗng $U \subseteq X$ với $\pi^{-1}(U) \cong U$. Chứng tỏ rằng $X'$ là xạ ảnh trên $S$ nếu $X$ là riêng trên $S$.
:::

::: exercise exr:prj-compute {level=2 compute=true}
Cho $C \subset \mathbb{P}^3$ trên $\mathbb{F}_p$ là đường bậc ba xoắn với iđêan $I = (x_0x_2 - x_1^2, \ x_1x_3 - x_2^2, \ x_0x_3 - x_1x_2)$. Chiếu $C$ từ các điểm $(1 : 0 : 0 : 0)$, $(0 : 1 : 0 : 0)$ và $(1 : 0 : 0 : 1)$ đến $\mathbb{P}^2$, với các tọa độ $(x_1 : x_2 : x_3)$, $(x_0 : x_2 : x_3)$ và $(x_1 : x_2 : x_0 - x_3)$. Với $p = 7$ và $p = 101$, tìm các dạng bậc không quá $3$ trên $\mathbb{P}^2$ bằng $0$ trên ảnh, bằng đại số tuyến tính trên $\mathbb{F}_p$. Ở đây, một dạng bằng $0$ trên ảnh nếu kéo lùi của nó dọc theo $(s : t) \mapsto (s^3 : s^2t : st^2 : t^3)$ bằng $0$ khi xem là một đa thức theo $s$ và $t$. Các không điểm tại các điểm trên $\mathbb{F}_p$ là không đủ. So sánh các không điểm trong $\mathbb{P}^2(\mathbb{F}_p)$ với các ảnh của các điểm của $C(\mathbb{F}_p)$.
:::

::: exercise exr:prj-lean {level=2 lean=true}
Chứng tỏ trong Lean rằng một phép nhúng đóng, tiếp theo là một cấu xạ riêng, là một cấu xạ riêng. Suy ra rằng một lược đồ con đóng của $\operatorname{Proj} S_\bullet$ là riêng trên $\operatorname{Spec} S_0$ nếu $S_\bullet$ là một đại số hữu hạn sinh trên $S_0$.
:::

::: lean exr:prj-lean
:::

## Cùng trao đổi

1. Một người bạn nói rằng $\operatorname{Proj}$ là $\operatorname{Spec}$ của các iđêan thuần nhất. Điều gì đúng trong câu này, và điều gì mất đi cùng với iđêan không liên quan?
2. Các iđêan $(x)$ và $(x^2, xy)$ khác nhau và cho cùng một điểm. Đây là một khiếm khuyết của ngôn ngữ, hay nó có ích?
3. Để chứng tỏ rằng một cấu xạ là riêng, bạn thích dùng cái nào hơn: một phép nhúng vào $\mathbb{P}^n_S$ hay tiêu chuẩn định giá? Tìm một trường hợp cho mỗi cách.

Dự án: chọn một mặt $uy = x^m$ và tìm các iđêan của $k[x, y]$ mà phép nổ có mặt này làm một mảnh. Sau đó nổ điểm kỳ dị của nó, và tiếp tục cho đến khi mọi mảnh đều là mặt phẳng.
