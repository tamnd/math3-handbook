---
title: "Lời giải"
source: content/G17-geometric-group-theory/11-cube-complexes/solutions.md
source_hash: "1e878fdb"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:spcc-opening
1. Không. Đưa $b \mapsto x$, $d \mapsto y$ và $a, c \mapsto 1$ trong nhóm tự do $F_2$ trên $x, y$. Ba hệ thức biến thành $1$, còn từ này biến thành $[x, y] \neq 1$.
2. Các chữ cái $a, b$ sinh ra $\mathbb{Z}^2$. Chúng giao hoán, nên mỗi phần tử của nhóm con có dạng $a^ib^j$. Ánh xạ $a \mapsto (1, 0)$, $b \mapsto (0, 1)$, $c, d \mapsto 0$ mở rộng thành $A \to \mathbb{Z}^2$, và nó đưa $a^ib^j$ đến $(i, j)$. Các chữ cái $a, d$ sinh ra một nhóm tự do hạng $2$, theo ánh xạ đến $F_2$ trong @ex:spcc-two-words.
:::

::: answer chk:spcc-cubes
1. Phức liên kết của một góc có hai đỉnh và hai cạnh giữa chúng. Nó không phải là một phức đơn hình. Không gian này là một mặt cầu, và nó không có độ cong không dương.
2. Phức liên kết là một hình tám mặt. Nó có $6$ đỉnh, một đỉnh cho mỗi cạnh có hướng. Hai đỉnh được nối với nhau nếu chúng không đối nhau, và điều này cho $12$ cạnh. Có $8$ tam giác, một tam giác cho mỗi khối lập phương.
:::

::: answer chk:spcc-hyperplanes
1. Chúng là các đường thẳng $x = k + \frac12$ và $y = k + \frac12$ với $k \in \mathbb{Z}$. Ba đường thẳng loại thứ nhất và hai đường thẳng loại thứ hai tách $(0, 0)$ khỏi $(3, -2)$. Một đường đi ngắn nhất theo các cạnh có $5$ cạnh.
2. Cạnh thứ nhất và cạnh thứ ba của hình vuông đối nhau, và hai hướng dọc theo biên ngược nhau. Vậy $a$ song song với $\bar a$, và siêu phẳng đối ngẫu với $a$ chỉ có một phía. Nó là đường tròn ở giữa dải. Cạnh thứ hai và cạnh thứ tư cho một siêu phẳng đối ngẫu với $b$ và $c$. Siêu phẳng này có hai phía và là một đoạn thẳng.
:::

::: answer chk:spcc-raag
1. Từ thứ nhất và từ thứ ba là rút gọn. Trong $a\,c\,a^{-1}$, các chữ cái $a$ và $c$ không được nối với nhau. Trong $a\,d\,b\,a^{-1}$, chữ cái $d$ nằm giữa $a$ và $a^{-1}$ không được nối với $a$. Trong từ thứ hai, $b$ được nối với $a$ và $c$, nên từ này bằng $a\,c$.
2. Các clique có $0$, $1$, $2$, $3$ đỉnh trong $1$, $4$, $4$, $1$ trường hợp. Vậy $\chi(S_\Gamma) = 1 - 4 + 4 - 1 = 0$. Số $m$ lớn nhất là $3$.
:::

::: answer chk:spcc-special
1. Có. Nó là phức Salvetti của hai đỉnh được nối với nhau, và $\Gamma$ là đồ thị này. Trong mặt xuyến, các siêu phẳng của $a$ và $b$ cắt nhau.
2. Không điều kiện nào. Không có hình vuông nào, nên mỗi cạnh có hướng chỉ song song với chính nó. Mỗi cạnh có siêu phẳng riêng của nó, và không có hai siêu phẳng nào cắt nhau. Vậy $A_\Gamma$ là một nhóm tự do với một phần tử sinh cho mỗi cạnh.
:::

::: answer chk:spcc-completion
1. Ba hoán vị là $\tau_a = (0\ 1)(4\ 5)$, $\tau_b = (0\ 5)(1\ 4)(2\ 3)$ và $\tau_c = (1\ 2)(3\ 4)$. Ta có $\tau_a\tau_b = \tau_b\tau_a = (0\ 4)(1\ 5)(2\ 3)$. Các hoán vị $\tau_a$ và $\tau_c$ không giao hoán: $\tau_c\tau_a(0) = 2$ và $\tau_a\tau_c(0) = 1$. Các chữ cái $a$ và $c$ không được nối với nhau.
2. Một đường tròn với hai đỉnh và hai cạnh. Nó là phủ hai lá của đường tròn $S_\Gamma$.
:::

::: answer chk:spcc-agol
1. Hai bước đầu. Kahn và Markovic dùng hình học của $\mathbb{H}^3$, và bước thứ hai dùng việc một mặt cắt $\mathbb{H}^3$ thành hai phần. Bước thứ ba và bước thứ tư đúng với mọi nhóm hyperbolic thuộc loại mà chúng nêu.
2. Theo @thm:spcc-agol, một nhóm con $F$ có chỉ số hữu hạn là nhóm của một phức lập phương đặc biệt compact. Theo @cor:spcc-separable, $F$ là hữu hạn thặng dư. Các nhóm con có chỉ số hữu hạn trong $F$ cũng có chỉ số hữu hạn trong $G$, và giao của chúng là $1$.
:::

::: answer chk:spcc-computing
1. Các từ là $c$, rồi $ca$, $cab$, $cb$, $b$, và từ rỗng. Chữ cái $a^{-1}$ đi ngược qua $b$ và tìm thấy $a$. Chữ cái $c^{-1}$ đi ngược qua $b$ và tìm thấy $c$.
2. Không có mũi tên nào của $v$ kết thúc tại đỉnh này, nên chương trình đi theo các mũi tên từ đó. Không có mũi tên nào, nên đỉnh cuối là đỉnh đầu, và mũi tên mới là một khuyên.
:::

## Bài tập

::: solution exr:spcc-triangle
Với tam giác, $A_\Gamma = \mathbb{Z}^3$, và $S_\Gamma$ là xuyến $(\mathbb{R}/\mathbb{Z})^3$ được tạo bởi một khối lập phương $3$ chiều. Vậy $\chi(S_\Gamma) = 1 - 3 + 3 - 1 = 0$. Với ba đỉnh không có cạnh nào, $A_\Gamma = F_3$, và $S_\Gamma$ gồm ba đường tròn có một điểm chung. Vậy $\chi(S_\Gamma) = 1 - 3 = -2$.
:::

::: solution exr:spcc-euler
Có $5$ đỉnh, $5$ cạnh và không có tam giác nào. Vậy $\chi(S_\Gamma) = 1 - 5 + 5 = 1$. Clique lớn nhất có hai đỉnh, nên số $m$ lớn nhất là $2$ theo @prop:spcc-salvetti.
:::

::: solution exr:spcc-reduce
Chữ cái $b$ được nối với $a$ và $c$, nên từ thứ nhất bằng $a\,c\,a^{-1}c^{-1}$. Từ này là rút gọn.

Trong từ thứ hai, giữa các chữ cái $a$ và $a^{-1}$ có chữ cái $d$, và chữ cái này không được nối với $a$. Giữa các chữ cái $c$ và $c^{-1}$ có chữ cái $a$. Vậy từ này là rút gọn.

Trong từ thứ ba, $c\,b\,c^{-1} = b$ và $a\,b\,a^{-1} = b$. Vậy nó bằng $d\,b\,d^{-1}$, và từ này là rút gọn.

Từ thứ ba liên hợp với $b$. Trong abel hóa $\mathbb{Z}^4$, từ thứ nhất là $0$ và từ thứ hai là $b + d$. Một chữ cái có ảnh là $\pm a$, $\pm b$, $\pm c$ hoặc $\pm d$. Vậy hai từ đầu không liên hợp với một chữ cái nào.
:::

::: solution exr:spcc-corner
Ba cạnh gặp nhau tại góc này, nên mỗi phức liên kết có ba đỉnh. Trong khối lập phương đặc, phức liên kết là một tam giác cùng với phần trong của nó. Nó là phức cờ. Trong bề mặt, mỗi cặp cạnh nằm trên biên của một hình vuông, nên phức liên kết là một tam giác không có phần trong. Ba đỉnh của nó đôi một được nối với nhau, nhưng chúng không phải là các đỉnh của một đơn hình $2$ chiều. Vậy phức liên kết này không phải là phức cờ. Hợp của ba mặt tại góc này có cùng phức liên kết ở đó.
:::

::: solution exr:spcc-abelian
Nếu hai đỉnh bất kỳ được nối với nhau thì các phần tử sinh giao hoán, nên $A_\Gamma$ là abel. Cho $u \neq v$ là hai đỉnh không được nối với nhau. Từ $u\,v\,u^{-1}v^{-1}$ là rút gọn, vì không có phép đổi chỗ nào thực hiện được. Vậy nó không bằng $1$ theo @thm:spcc-normal-form, và $A_\Gamma$ không abel.
:::

::: solution exr:spcc-abelianization
Một đồng cấu từ $A_\Gamma$ đến một nhóm abel $B$ được cho bởi một ánh xạ bất kỳ $V \to B$, vì các hệ thức $[u, v]$ đúng trong $B$ (@thm:pres-dyck). Điều này cũng đúng với các đồng cấu $\mathbb{Z}^{|V|} \to B$, được cho trên cơ sở chính tắc. Lấy ánh xạ $V \to \mathbb{Z}^{|V|}$ đến cơ sở này. Nó cho một toàn ánh $\pi$ từ $A_\Gamma$ có hạt nhân $N$ chứa nhóm con hoán tử. Ngược lại, ánh xạ từ cơ sở đến các phần tử sinh của abel hóa cho một nghịch đảo. Vậy abel hóa là $\mathbb{Z}^{|V|}$.

Số $|V|$ là hạng của nhóm này, nên nó chỉ phụ thuộc vào nhóm $A_\Gamma$. Nếu $A_\Gamma \neq 1$ thì có một đỉnh $v$. Đưa $v$ đến $1$ và các đỉnh khác đến $0$.
:::

::: solution exr:spcc-centre
Một đỉnh được nối với mọi đỉnh khác thì giao hoán với mọi phần tử sinh. Vậy các đỉnh này sinh ra một nhóm con của tâm.

Cho $g \neq 1$ thuộc tâm với một từ rút gọn $w$ có độ dài $n$. Cho $x$ là một chữ cái của $w$ với đỉnh $v$, và cho $u \neq v$ là một đỉnh không được nối với $v$. Ta tìm một mâu thuẫn. Mọi chữ cái có đỉnh $u$ vẫn theo thứ tự cũ trong các phép đổi chỗ, nên $w$ không thể vừa bắt đầu bằng $u$ vừa bắt đầu bằng $u^{-1}$. Đặt $y = u$ nếu $w$ không bắt đầu bằng $u^{-1}$, và $y = u^{-1}$ nếu ngược lại. Khi đó $y^nw$ là rút gọn. Nếu không, lấy hai chữ cái của @lem:spcc-cancel. Vì $w$ và $y^n$ là rút gọn, chữ cái thứ nhất nằm trong $y^n$ và chữ cái thứ hai là $y^{-1}$ trong $w$. Chữ cái thứ nhất là chữ cái cuối của $y^n$, vì $y$ không được nối với chính nó. Vậy có thể chuyển $y^{-1}$ lên đầu của $w$, và $w$ bắt đầu bằng $y^{-1}$. Điều này đã bị loại trừ.

Vì $g$ thuộc tâm, $w\,y^n$ là một từ của cùng phần tử đó với cùng độ dài $2n$. Vậy nó là rút gọn, và $y^nw \sim w\,y^n$ theo @thm:spcc-normal-form. Không có phép đổi chỗ nào đổi chỗ các chữ cái có đỉnh $u$ và $v$ cho nhau. Vậy trong cả hai từ, chữ cái đầu tiên có đỉnh $v$ có cùng số chữ cái có đỉnh $u$ đứng trước nó. Trong $y^nw$, số này ít nhất là $n$. Trong $w\,y^n$, nó không quá $n - 1$, vì các chữ cái này nằm trong $w$. Đây là một mâu thuẫn. Vậy mỗi chữ cái của $w$ thuộc về một đỉnh được nối với mọi đỉnh khác.
:::

::: solution exr:spcc-tree
Một cây không có hình vuông nào. Vậy mỗi cạnh chỉ song song với chính nó, và siêu phẳng của nó gồm các khối giữa của cạnh này. Một khối giữa của $[0, 1]$ là điểm $\frac12$.

Cho mỗi siêu phẳng của $X$ là một điểm. Nếu $X$ có một khối lập phương có số chiều $n \geq 2$ thì nó có một hình vuông. Một khối giữa của một hình vuông là một đoạn thẳng, và các điểm của nó khác nhau trong $X$, có thể trừ hai đầu mút. Vậy một siêu phẳng sẽ chứa nhiều hơn một điểm. Do đó $X$ có số chiều không quá $1$ và là một đồ thị. Một đồ thị liên thông không phải là cây thì chứa một chu trình, và chu trình này không tầm thường trong nhóm cơ bản. Vậy đồ thị đơn liên $X$ là một cây.
:::

::: solution exr:spcc-powers
Cho $X$ là đồ thị gồm một đường tròn có $m$ cạnh và một đường tròn có $n$ cạnh, với một đỉnh chung $x$. Gán cho các cạnh của đường tròn thứ nhất chữ cái $u$ theo một hướng, và cho các cạnh của đường tròn thứ hai chữ cái $v$. Tại mỗi đỉnh, các cạnh có hướng có các chữ cái khác nhau: tại $x$ chúng là $u, u^{-1}, v, v^{-1}$, và tại các đỉnh khác chỉ có hai trong số đó. Các chữ cái chỉ là $u^{\pm1}$ và $v^{\pm1}$, và chúng không được nối với nhau. Vậy tính chất thứ hai của một phép đẳng cự địa phương là rỗng, và $X \to S_\Gamma$ là một phép đẳng cự địa phương.

Nhóm $\pi_1(X, x)$ là tự do hạng $2$, và các phần tử sinh của nó được đưa đến $u^m$ và $v^n$. Ánh xạ này là đơn ánh theo @cor:spcc-embedding. Vậy $u^m$ và $v^n$ sinh ra một nhóm tự do $H$ hạng $2$. Nó tách được theo @cor:spcc-separable.

Nếu $m = n = 1$ thì $H = \langle u, v \rangle$. Cho $m \geq 2$. Đọc $u\,v^k\,u^{-1}$ với $k \neq 0$ từ $x$. Sau chữ cái đầu tiên, đường đi ở một đỉnh khác $x$ của đường tròn thứ nhất, và ở đó không có cạnh nào mang chữ cái $v^{\pm1}$. Vậy từ rút gọn $u\,v^k\,u^{-1}$ không phải là từ của một đường đi khép kín, và nó không thuộc $H$. Do đó các lớp kề $Huv^k$, $k \in \mathbb{Z}$, khác nhau, và $H$ có chỉ số vô hạn trong $\langle u, v \rangle$. Với $n \geq 2$, ta đổi vai trò của $u$ và $v$. Vậy chỉ số hữu hạn chỉ khi $m = n = 1$.
:::

::: solution exr:spcc-free-product
*Một đồ thị không liên thông.* Cho $\Gamma$ là hợp của hai đồ thị khác rỗng $\Gamma_1, \Gamma_2$, không có cạnh nào giữa chúng. Phép trình bày của $A_\Gamma$ là hợp của hai phép trình bày. Vậy $A_\Gamma = A_{\Gamma_1} * A_{\Gamma_2}$, và cả hai nhân tử đều không tầm thường.

*Một đồ thị liên thông.* Nếu $\Gamma$ rỗng hoặc có một đỉnh thì $A_\Gamma$ là $1$ hoặc $\mathbb{Z}$. Nó là abel, nên nó không phải là một tích tự do của hai nhóm không tầm thường. Cho $\Gamma$ liên thông với ít nhất hai đỉnh. Ta sẽ chứng tỏ rằng $A_\Gamma$ có một đầu. Tạm giả sử điều này, và cho $A_\Gamma = G_1 * G_2$ với các nhân tử không tầm thường. Mỗi nhân tử là một thương của $A_\Gamma$, nên nó hữu hạn sinh. Nó không xoắn, nên cấp của nó không phải là $2$. Theo @exr:gend-free-product, nhóm $A_\Gamma$ có vô số đầu, mâu thuẫn.

*Một đầu.* Gọi $C$ là đồ thị Cayley của $A_\Gamma$ với các phần tử sinh $V$, và cho $K$ là một tập hữu hạn các đỉnh. Với $g \in A_\Gamma$ và một cạnh $uv$ của $\Gamma$, đặt $P = g\langle u, v \rangle$. Theo @cor:spcc-subgroups, các đỉnh của $P$ và các cạnh giữa chúng với các chữ cái $u, v$ tạo thành một lưới $\mathbb{Z}^2$. Mọi đỉnh của $P$, trừ hữu hạn đỉnh, nằm trong một phần liên thông của $P \setminus K$, vì bên ngoài một hình vuông lớn thì lưới liên thông. Vậy có đúng một thành phần $E(P)$ của $C \setminus K$ chứa mọi đỉnh của $P$, trừ hữu hạn đỉnh.

Cho $uv$ và $vz$ là hai cạnh của $\Gamma$. Các tập $g\langle u, v \rangle$ và $g\langle v, z \rangle$ có chung tập vô hạn $g\langle v \rangle$. Vậy các thành phần của chúng là một. Đồ thị $\Gamma$ liên thông, nên với $g$ cố định, mọi cạnh cho cùng một thành phần $E(g)$. Mỗi đỉnh $u$ nằm trên một cạnh $uv$, và $g\langle u, v \rangle = gu\langle u, v \rangle$. Vậy $E(g) = E(gu)$, và do đó $E(g) = E$ là như nhau với mọi $g$.

Cho $D$ là một thành phần vô hạn của $C \setminus K$, và cố định một cạnh $uv$. Nếu có một $g \in D$ với $g\langle u, v \rangle \cap K = \emptyset$ thì cả lưới $g\langle u, v \rangle$ nằm trong một thành phần, nên $g \in E$ và $D = E$. Nếu không, mỗi $g \in D$ nằm trong một trong hữu hạn tập $k\langle u, v \rangle$ với $k \in K$. Một trong các tập này chứa vô hạn đỉnh của $D$, và mọi đỉnh của tập đó, trừ hữu hạn đỉnh, nằm trong $E$. Vậy ta lại có $D = E$. Do đó $C \setminus K$ có đúng một thành phần vô hạn với mỗi $K$, và $A_\Gamma$ có một đầu.
:::

::: solution exr:spcc-retract
Cho $g \notin H$. Vì $\rho(g) \in H$, ta có $\rho(g) \neq g$. Vậy $g^{-1}\rho(g) \neq 1$, và có một đồng cấu $q$ từ $G$ đến một nhóm hữu hạn $Q$ với $q(g) \neq q(\rho(g))$. Đặt
$$ \varphi \colon G \to Q \times Q , \qquad \varphi(x) = (q(x), q(\rho(x))) . $$
Với $h \in H$, hai thành phần bằng nhau. Với $g$, chúng khác nhau, nên $\varphi(g) \notin \varphi(H)$. Nghịch ảnh của $\varphi(H)$ là một nhóm con có chỉ số hữu hạn chứa $H$ mà không chứa $g$.

Với một đồ thị con cảm sinh $\Delta$, đặt $\rho(v) = v$ với các đỉnh $v$ của $\Delta$, và $\rho(v) = 1$ với các đỉnh khác. Mỗi hệ thức $[u, v]$ biến thành $1$ hoặc thành một hệ thức của $A_\Delta$, vì $\Delta$ là đồ thị con cảm sinh. Vậy $\rho$ mở rộng thành một đồng cấu $A_\Gamma \to A_\Delta \leq A_\Gamma$ cố định $A_\Delta$. Nhóm $A_\Gamma$ là hữu hạn thặng dư theo @cor:spcc-separable. Vậy $A_\Delta$ tách được.
:::

::: solution exr:spcc-coxeter
*Nhóm lớn hơn.* Với $v \in V$, gọi $\alpha_v$ là ánh xạ $V \to A_\Gamma$ với $\alpha_v(v) = v^{-1}$ và $\alpha_v(u) = u$ với $u \neq v$. Nếu $v$ và $u$ giao hoán thì $v^{-1}$ và $u$ cũng vậy. Vậy $\alpha_v$ mở rộng thành một đồng cấu $A_\Gamma \to A_\Gamma$. Ta có $\alpha_v^2 = \operatorname{id}$ và $\alpha_u\alpha_v = \alpha_v\alpha_u$, như ta kiểm tra được trên các phần tử sinh. Vậy nhóm $E = (\mathbb{Z}/2)^V$ với các phần tử sinh $\varepsilon_v$ tác động lên $A_\Gamma$. Ta có tích nửa trực tiếp $G = A_\Gamma \rtimes E$ với $\varepsilon_vg\varepsilon_v^{-1} = \alpha_v(g)$. Nhóm con $A_\Gamma$ có chỉ số $2^{|V|}$ trong $G$. Ta chứng tỏ rằng $G$ là một nhóm Coxeter vuông góc.

*Nhóm Coxeter.* Cho $W$ có các phần tử sinh $r_v, s_v$ với $v \in V$, với $r_v^2 = s_v^2 = 1$ và các cặp giao hoán sau:

- $r_u$ và $r_v$ với mọi $u \neq v$;
- $r_u$ và $s_v$ với mọi $u \neq v$;
- $s_u$ và $s_v$ nếu $u$ và $v$ được nối với nhau.

*Một ánh xạ $f \colon W \to G$.* Đặt $f(r_v) = \varepsilon_v$ và $f(s_v) = \varepsilon_vv$. Ta kiểm tra các hệ thức. Trước hết, $(\varepsilon_vv)^2 = \varepsilon_vv\varepsilon_v \cdot v = v^{-1}v = 1$. Với $u \neq v$, phần tử $\varepsilon_u$ giao hoán với $\varepsilon_v$ và với $v$, nên nó giao hoán với $\varepsilon_vv$. Nếu $u$ và $v$ được nối với nhau thì $\varepsilon_uu\,\varepsilon_vv = \varepsilon_u\varepsilon_v\,uv = \varepsilon_v\varepsilon_u\,vu = \varepsilon_vv\,\varepsilon_uu$.

*Một ánh xạ $h \colon G \to W$.* Đặt $h(\varepsilon_v) = r_v$ và $h(v) = r_vs_v$. Các $r_v$ có cấp $2$ và giao hoán với nhau. Nếu $u$ và $v$ được nối với nhau thì mỗi phần tử trong $r_u, s_u$ giao hoán với mỗi phần tử trong $r_v, s_v$, nên $r_us_u$ và $r_vs_v$ giao hoán. Tác động cũng được bảo toàn: $r_v(r_vs_v)r_v = s_vr_v = (r_vs_v)^{-1}$, và $r_u$ giao hoán với $r_vs_v$ khi $u \neq v$. Vậy $h$ là một đồng cấu.

*Chúng là nghịch đảo của nhau.* Ta có $f(h(\varepsilon_v)) = \varepsilon_v$ và $f(h(v)) = \varepsilon_v\varepsilon_vv = v$. Ta cũng có $h(f(r_v)) = r_v$ và $h(f(s_v)) = r_vr_vs_v = s_v$. Vậy $G \cong W$, và $A_\Gamma$ là nhóm con của $W$ sinh bởi các phần tử $r_vs_v$. Chỉ số của nó là $2^{|V|}$.

Davis và Januszkiewicz dùng cùng nhóm $W$ và cùng các phần tử $r_vs_v$. Họ chứng minh khẳng định này bằng các phức lập phương của cả hai nhóm.
:::

::: solution exr:spcc-least-index
Một nhóm con có chỉ số $n$ là nhóm con ổn định của một điểm trong một tác động lên $n$ điểm. Vậy chương trình duyệt mọi cặp hoán vị $\tau_a, \tau_b$ của $n = 2, 3, 4$ điểm. Nó tìm một cặp với $\tau_a^2(0) = 0$ và $\tau_b(0) = 0$ mà với cặp đó $w$ dời $0$ đi chỗ khác. Đây là hàm `LeastIndex` trong `examples/G17/cubes/complete.go`, và `TestLeastIndex` đếm các kết quả.

Có $4 + 12 + 36 + 108 + 324 = 484$ từ rút gọn có từ $1$ đến $5$ chữ cái, và $78$ từ trong số đó thuộc $H$.

| Chỉ số nhỏ nhất | Số từ | Ví dụ |
|---|---|---|
| $2$ | $238$ | $a$, $ab$, $a^3$ |
| $3$ | $128$ | $aba^{-1}$, $abab$ |
| $4$ | $40$ | $ab^2a$, $ab^2a^{-1}$ |

Chỉ số là $2$ đúng với các từ có một số lẻ các chữ cái $a^{\pm1}$ và chỉ với các từ đó. Lý do là một nhóm con có chỉ số $2$ là chuẩn tắc, nên nó là hạt nhân của một ánh xạ đến $\mathbb{Z}/2$ với $b \mapsto 0$, và khi đó $a \mapsto 1$. Xét $ab^2a^{-1}$ với ba điểm $0, 1, 2$ và $\tau_b(0) = 0$. Bình phương của $\tau_b$ là ánh xạ đồng nhất. Vậy $w$ cố định $0$, và ta cần bốn điểm.
:::

::: solution exr:spcc-lean-extend
Ánh xạ $f$ cho một song ánh từ phần này đến ảnh của nó. Hai tập này có cùng số phần tử, nên các phần bù của chúng cũng vậy, và `Equiv.extendSubtype` chọn một song ánh giữa các phần bù.

```lean
import Mathlib

example {α : Type*} [Finite α] (p : α → Prop) (f : {x // p x} → α)
    (hf : Function.Injective f) : ∃ σ : Equiv.Perm α, ∀ x : {x // p x}, σ x = f x := by
  classical
  have := Fintype.ofFinite α
  let e : {x // p x} ≃ {y // y ∈ Set.range f} := Equiv.ofInjective f hf
  exact ⟨e.extendSubtype, fun x => e.extendSubtype_apply_of_mem x x.2⟩
```
:::
