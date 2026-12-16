---
title: Bài tập
source: content/A4-rings/11-noetherian-rings/exercises.md
source_hash: "36e3a8d7"
translator: agent
reviewed_by: ""
---

::: exercise exr:noeth-generators-monomial {level=1}
Cho $I = (x^3 y, x^2 y^2, x y^4, x^5, x^2 y^3)$ trong $F[x, y]$.

1. Vẽ các đơn thức của $I$ thành các điểm của $\mathbb{N}^2$, và tìm các phần tử sinh tối tiểu của $I$.
2. $x^4 y + x y^5$ có nằm trong $I$ không? Còn $x^4 + x y^5$ thì sao?
3. Có lũy thừa nào của $y$ nằm trong $I$ không? Điều này nói gì về số chiều của $F[x, y]/I$?
:::

::: exercise exr:noeth-is-noetherian {level=1}
Xác định những vành nào là vành Noether, và nêu lý do cho mỗi vành.

1. $\mathbb{Z}[x, y]/(x^2 - y^3)$.
2. $\mathbb{Q}[x_1, x_2, \dots]$, với vô hạn biến.
3. $\mathbb{Z}[\tfrac13, i]$.
4. $\mathbb{F}_2[x]/(x^5)$.
5. Vành các số hữu tỉ $a/b$ với $b$ lẻ.
:::

::: exercise exr:noeth-small-varieties {level=1}
Vẽ các đa tạp affine sau trong $\mathbb{R}^2$.

1. $V(x^2 - y^2)$ và $V(x^2 + y^2)$.
2. $V(xy, x - 1)$ và $V(xy, x^2 + y^2 - 4)$.
3. $V(y - x^2, y - 1)$ và $V((y - x^2)(y - 1))$.
:::

::: exercise exr:noeth-fractions {level=2}
Cho $R$ là một miền Noether với trường các thương $K$, và cho $S \subseteq R$ là một tập các phần tử khác không với $1 \in S$ và $st \in S$ với $s, t \in S$. Cho $S^{-1}R \subseteq K$ là vành các phân số $a/s$ với $a \in R$ và $s \in S$, như trong @def:idom-ring-of-fractions.

1. Với một iđêan $J$ của $S^{-1}R$, chứng minh rằng $J \cap R$ là một iđêan của $R$ và $J$ là tập các phân số $a/s$ với $a \in J \cap R$ và $s \in S$.
2. Kết luận rằng $S^{-1}R$ là vành Noether. Vậy $\mathbb{Z}_{(p)}$ và $\mathbb{Z}[\tfrac1n]$ là vành Noether.
:::

::: exercise exr:noeth-minimal-generators {level=2}
Cho $I = (x^3, x^2 y, y^4, x y^3) + (x^2 y^2)$ trong $F[x, y]$.

1. Tìm các phần tử sinh tối tiểu của $I$, và vẽ hình bậc thang.
2. Liệt kê các đơn thức chuẩn, và tìm số chiều của $F[x, y]/I$.
3. Tìm một iđêan đơn thức của $F[x, y]$ có bốn phần tử sinh tối tiểu và có thương với số chiều $6$.
:::

::: exercise exr:noeth-surjective-injective {level=2}
Cho $M$ là một môđun Noether và $\varphi : M \to M$ là một đồng cấu toàn ánh.

1. Chứng minh rằng $\ker \varphi \subseteq \ker \varphi^2 \subseteq \ker \varphi^3 \subseteq \cdots$, và dây chuyền này dừng tại một $\ker \varphi^n$ nào đó.
2. Cho $\varphi(m) = 0$. Viết $m = \varphi^n(m')$, và chứng minh rằng $m = 0$. Vậy $\varphi$ là đơn ánh.
3. Tìm một đồng cấu toàn ánh từ $\mathbb{Z}$-môđun $\mathbb{Z}[\tfrac12]/\mathbb{Z}$ vào chính nó mà không đơn ánh. Giả thiết nào không thỏa?
:::

::: exercise exr:noeth-z-x-squared {level=2}
Cho $R = \mathbb{Z}[x]/(x^2)$, và viết $\varepsilon$ cho lớp của $x$.

1. Chứng minh rằng $R$ là vành Noether theo hai cách: theo @cor:noeth-polynomials, và như một $\mathbb{Z}$-môđun với cơ sở $1, \varepsilon$, theo @prop:noeth-fg-module.
2. Chứng minh rằng iđêan $(2, \varepsilon)$ không chính.
3. $(\varepsilon)$ có phải là một iđêan nguyên tố không? Một iđêan nguyên sơ?
:::

::: exercise exr:noeth-ideal-of-points {level=2}
Cho $F$ là một trường.

1. Chứng minh rằng $I(\{a\}) = (x_1 - a_1, \dots, x_n - a_n)$ với một điểm $a \in F^n$, và đó là một iđêan tối đại.
2. Chứng minh rằng mọi tập hữu hạn $X \subseteq F^n$ là một đa tạp affine, với $V(I(X)) = X$.
3. Tìm hai đa thức $f, g \in \mathbb{R}[x, y]$ với $V(f, g) = \{ (0, 0), (1, 0), (0, 1) \}$.
:::

::: exercise exr:noeth-power-series {level=3}
Cho $R$ là một vành Noether. Chứng minh rằng vành $R[[x]]$ các chuỗi lũy thừa hình thức là vành Noether. Làm theo chứng minh của @thm:noeth-hilbert-basis, với hạng tử thấp nhất thay cho hạng tử cao nhất.

1. Với một iđêan $I$ của $R[[x]]$ và $d \geq 0$, cho $L_d$ là tập các $a \in R$ sao cho $I$ có một phần tử $a x^d + (\text{các hạng tử bậc cao hơn})$, cùng với $0$. Chứng minh rằng $L_0 \subseteq L_1 \subseteq \cdots$ là các iđêan của $R$, và chọn $N$ cùng các phần tử $f_{d,j}$ như trong chứng minh.
2. Cho $f \in I$. Trừ đi các tổ hợp của các $f_{d,j}$ để lần lượt khử các hạng tử của $f$ có bậc $0, 1, \dots, N - 1$.
3. Với bậc $e \geq N$, các hệ số của tổ hợp cho mỗi bậc tạo thành các chuỗi lũy thừa. Chứng minh rằng chúng hội tụ trong $R[[x]]$, và $f$ nằm trong iđêan sinh bởi các $f_{N,j}$ và các $f_{d,j}$ với $d < N$.
:::

::: exercise exr:noeth-hilbert-contradiction {level=3}
Đưa ra một chứng minh thứ hai cho @thm:noeth-hilbert-basis. Giả sử $I \subseteq R[x]$ không hữu hạn sinh. Chọn $f_1 \in I$ có bậc nhỏ nhất, rồi chọn $f_{k+1} \in I \setminus (f_1, \dots, f_k)$ có bậc nhỏ nhất.

1. Chứng minh rằng $\deg f_1 \leq \deg f_2 \leq \cdots$.
2. Cho $a_k$ là hệ số cao nhất của $f_k$. Chứng minh rằng dây chuyền $(a_1) \subseteq (a_1, a_2) \subseteq \cdots$ dừng, nên $a_{k+1} = \sum_{j \leq k} r_j a_j$ với một $k$ nào đó và các $r_j \in R$.
3. Chứng minh rằng $f_{k+1} - \sum_{j \leq k} r_j x^{\deg f_{k+1} - \deg f_j} f_j$ mâu thuẫn với cách chọn $f_{k+1}$.
:::

::: exercise exr:noeth-dickson-induction {level=3}
Chứng minh phần 2 của @thm:noeth-dickson mà không dùng vành, bằng quy nạp theo $n$.

1. Chứng minh rằng mọi dãy vô hạn các số tự nhiên có một dãy con vô hạn không giảm.
2. Cho $\alpha(1), \alpha(2), \dots$ là một dãy trong $\mathbb{N}^n$. Chuyển sang một dãy con có các phần tử đầu không giảm, và dùng giả thiết quy nạp cho $n - 1$ phần tử còn lại.
3. Suy ra phần 1 của @thm:noeth-dickson từ phần 2: nếu một iđêan đơn thức không có tập phần tử sinh hữu hạn nào, bạn có thể chọn các đơn thức $x^{\alpha(1)}, x^{\alpha(2)}, \dots$ của $I$ với $x^{\alpha(k+1)} \notin (x^{\alpha(1)}, \dots, x^{\alpha(k)})$.
:::

::: exercise exr:noeth-subring-not-noetherian {level=3}
Cho $F$ là một trường và $S = F[x, xy, xy^2, xy^3, \dots]$, vành con của $F[x, y]$ sinh bởi $F$ và các đơn thức $xy^k$.

1. Chứng minh rằng một đơn thức $x^a y^b$ nằm trong $S$ khi và chỉ khi $a = b = 0$ hoặc $a \geq 1$.
2. Cho $I_k = (x, xy, \dots, xy^k)$ trong $S$. Chứng minh rằng $xy^{k+1} \notin I_k$, nên dây chuyền các $I_k$ không dừng.
3. Kết luận rằng một vành con của một vành Noether không nhất thiết là vành Noether.
:::

::: exercise exr:noeth-two-decompositions {level=3}
Cho $I = (x^2, xy)$ trong $F[x, y]$.

1. Cho $M$ là một iđêan tối đại của một vành $R$ và $k \geq 1$. Chứng minh rằng mọi phần tử của $M$ đều lũy linh modulo $M^k$, và mọi phần tử của $R$ nằm ngoài $M$ đều khả nghịch modulo $M^k$. Kết luận rằng $M^k$ là $M$-nguyên sơ.
2. Chứng minh rằng $I = (x) \cap (x^2, y) = (x) \cap (x, y)^2$. Cả hai đều là phân tích nguyên sơ với các căn $(x)$ và $(x, y)$.
3. Chứng minh rằng $I = (x) \cap (x^2, y + cx)$ với mọi $c \in F$. Vậy $I$ có vô hạn phân tích nguyên sơ khi $F$ vô hạn.
:::

::: exercise exr:noeth-hilbert1890 {level=4 source=hilbert1890}
Hilbert phát biểu định lý cơ sở cho các dạng, tức các đa thức thuần nhất. Từ mọi dãy vô hạn $F_1, F_2, \dots$ các dạng theo $x_1, \dots, x_n$, ta có thể chọn $m$ sao cho mọi dạng của dãy đều bằng $A_1 F_1 + \dots + A_m F_m$ với các đa thức $A_i$.

1. Suy ra phát biểu này từ @cor:noeth-polynomials.
2. Ngược lại, giả sử phát biểu của Hilbert đúng với mọi số biến. Trước hết chứng minh rằng một iđêan sinh bởi một tập các dạng thì được sinh bởi hữu hạn dạng trong số đó. Cho $I$ là một iđêan của $F[x_1, \dots, x_n]$. Với $f$ bậc $d$, đặt $f^h = x_0^d f(x_1/x_0, \dots, x_n/x_0)$, một dạng theo $x_0, \dots, x_n$. Áp dụng bước đầu cho các dạng $f^h$ với $f \in I$, đặt $x_0 = 1$, và chứng minh rằng $I$ hữu hạn sinh.
3. Chứng minh rằng phát biểu của Hilbert sai với đa thức vô hạn biến.
:::

::: exercise exr:noeth-noether1921 {level=4 source=noether1921}
Noether xây dựng lý thuyết iđêan của bà trên điều kiện dây chuyền. Chứng minh của bà cho @thm:noeth-lasker-noether đi qua các iđêan bất khả quy, như trong chương này.

1. Chứng minh rằng mọi iđêan nguyên tố đều bất khả quy.
2. Chứng minh rằng các iđêan bất khả quy của $\mathbb{Z}$ là $(0)$ và các $(p^k)$. Vậy trong $\mathbb{Z}$, chúng chính là các iđêan nguyên sơ.
3. Chứng minh rằng $(x, y)^2 = (x^2, y) \cap (x, y^2)$ trong $F[x, y]$. Vậy một iđêan nguyên sơ không nhất thiết bất khả quy.
:::

::: exercise exr:noeth-lasker1905 {level=4 source=lasker1905}
Lasker chứng minh phép phân tích của @thm:noeth-lasker-noether cho các vành đa thức, mười sáu năm trước chứng minh của Noether cho mọi vành có điều kiện dây chuyền.

1. Chứng minh rằng $(x^2 y, x y^2) = (x) \cap (y) \cap (x^2, y^2)$ trong $F[x, y]$, và mỗi iđêan ở vế phải là nguyên sơ.
2. Chứng minh rằng không thể bỏ iđêan nào ở vế phải.
3. Tìm $V(x^2 y, x y^2)$ trong $\mathbb{R}^2$. Đa tạp không thấy được iđêan nào của phép phân tích?
:::

::: exercise exr:noeth-compute {level=2 compute=true}
Cho $I = (x^4, y^3, z^2, x^2 y^2, xyz, x^3 z, x^2 y^2 z)$ trong $F[x, y, z]$.

1. Dùng `MinimalGenerators` để tìm các phần tử sinh tối tiểu của $I$. Nó bỏ phần tử sinh nào, và vì sao?
2. Dùng `StandardMonomials` để tìm số chiều của $F[x, y, z]/I$. Vẽ các đơn thức chuẩn thành các khối lập phương, mỗi lớp ứng với một lũy thừa của $z$.
3. Thêm phần tử sinh $y z$. Còn lại bao nhiêu đơn thức chuẩn?
:::

## Cùng trao đổi

- Điều kiện dây chuyền là một điều kiện hữu hạn không nói gì về kích thước của vành. Trao đổi với một người bạn vì sao $\mathbb{C}[x, y]$, với không đếm được phần tử, thỏa điều kiện này, còn $F[x_1, x_2, \dots]$ trên $\mathbb{F}_2$ thì không.
- Chứng minh của định lý cơ sở không cho biết cách tìm các phần tử sinh. Thảo luận xem một chứng minh rằng một thứ gì đó tồn tại có giá trị gì khi không ai tính được nó.
- Bổ đề Dickson là một phát biểu về các dãy vectơ, không có vành nào trong đó. Tìm những chỗ khác trong toán học hoặc trong khoa học máy tính mà ở đó một tựa thứ tự tốt cho thấy một quá trình phải dừng.
- Phân tích nguyên sơ là duy nhất trong $\mathbb{Z}$ và không duy nhất trong $F[x, y]$. Giải thích cho một người bạn phần nào của nó còn đứng vững, và vì sao đa tạp của $(x^2, xy)$ không thấy được iđêan $(x^2, y)$.
