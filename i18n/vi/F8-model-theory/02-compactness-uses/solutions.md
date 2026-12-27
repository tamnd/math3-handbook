---
title: "Lời giải"
source: content/F8-model-theory/02-compactness-uses/solutions.md
source_hash: "8cd8b367"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cpct-opening
1. Ba câu cho ba đỉnh, và ba câu cho mỗi cạnh trong ba cạnh. Tổng cộng là $3 + 9 = 12$.
2. “Không”. Các câu cho phép một đỉnh có hai màu. Chứng minh gán cho một đỉnh như vậy màu nhỏ nhất trong các màu của nó.
3. Toàn bộ đồ thị có một cách tô 3 màu theo @thm:cpct-de-bruijn-erdos. Nó không có cách tô 2 màu, vì một cách tô như vậy sẽ cho một cách tô 2 màu của đồ thị con hữu hạn. Vậy ba là số màu nhỏ nhất.
:::

::: answer chk:cpct-method
1. Chúng bảo đảm rằng các phần tử khác nhau của $X$ có các giá trị khác nhau trong mô hình. Nếu không có chúng, mô hình có thể cho $c_x$ và $c_y$ cùng một giá trị với những $x$ và $y$ không so sánh được. Khi đó không có $x <' y$ mà cũng không có $y <' x$, và thứ tự trên $X$ không phải là tuyến tính.
2. Nếu một cặp mới $(u, w)$ có $u = w$, thì $y \leq w = u \leq x$, nên $y \leq x$, nhưng $x$ và $y$ không so sánh được. Quan hệ này cũng bắc cầu. Nếu $(u, w)$ là cặp mới và $w < w'$, thì $y \leq w'$ và $(u, w')$ là cặp mới. Trường hợp $u' < u$ tương tự. Hai cặp mới $(u, w)$ và $(w, w')$ không thể nối tiếp nhau, vì điều này cho $y \leq w \leq x$.
3. Với $A \neq B$, cho $n$ là số nhỏ nhất thuộc đúng một trong hai tập. Đặt $A$ trước $B$ nếu $n \in B$. Đây là thứ tự của các dãy gồm các số không và số một theo vị trí đầu tiên mà chúng khác nhau, nên nó là tuyến tính. Nếu $A \subseteq B$ và $A \neq B$, thì $n \in B$, nên $A$ đứng trước $B$.
:::

::: answer chk:cpct-ordered-groups
1. “Không”. Phần tử $(0, 1)$ không phải là phần tử đơn vị, nhưng hai lần phần tử này là $(0, 0)$. Vậy nhóm này có một phần tử xoắn khác phần tử đơn vị.
2. Hai. Hoặc $1 > 0$, và khi đó mọi số tự nhiên $n \geq 1$ đều dương theo tính chất 1 của @lem:cpct-cone, hoặc $-1 > 0$, và khi đó thứ tự là thứ tự ngược lại.
3. Mọi cặp có $n > 0$, và các cặp $(m, 0)$ có $m > 0$. Ở đây đường thẳng là $n = 0$. Nó chứa các điểm khác của nhóm, và một nửa các điểm ấy là dương. Vậy một đường thẳng qua gốc tọa độ không mô tả hoàn toàn được thứ tự.
:::

::: answer chk:cpct-universal
1. Trong $\{\cdot, {}^{-1}, 1\}$ lý thuyết này là phổ dụng: các tiên đề là những đẳng thức có “với mọi” đứng trước. Trong $\{\cdot\}$ thì không. Trong ngôn ngữ này, tập $\mathbb{N}$ là một cấu trúc con của nhóm cộng $\mathbb{Z}$, và nó không phải là một nhóm.
2. Mọi tập khác rỗng. Mỗi tập khác rỗng là một tập con của một tập vô hạn, nên nó là một mô hình của $T_\forall$ theo @thm:cpct-universal-part.
3. “Có”. Cho $\mathfrak{K}$ là một mô hình của $T_\forall$. Đây là một cấu trúc con của một mô hình $\mathfrak{N}$ của $T$. Vì $T$ đầy đủ, ta có $\mathfrak{N} \equiv \mathfrak{M}$. Theo @cor:mstr-common-extension, có một phép nhúng sơ cấp từ $\mathfrak{N}$ vào một mở rộng sơ cấp của $\mathfrak{M}$. Hạn chế phép nhúng ấy trên $\mathfrak{K}$.
:::

::: answer chk:cpct-inductive
1. Tính chất thứ nhất, với một hằng $c$ cho phần tử nhỏ nhất: $\forall x \, (c = x \vee c < x)$. Trong ngôn ngữ chỉ có $<$, nó có dạng $\exists\forall$. Tính chất thứ ba là $\forall x \, \exists y \, (y \cdot y = x)$. Tính chất thứ hai hoàn toàn không phải là một câu bậc nhất. Theo tính compact, nếu với mỗi $n$ một lý thuyết có một mô hình trong đó một phần tử nào đó có ít nhất $n$ phần tử đứng trước, thì lý thuyết ấy cũng có một mô hình với một phần tử có vô hạn phần tử đứng trước.
2. Trong nửa thứ hai của chứng minh của @lem:cpct-sandwich. Nếu $\forall y \, \neg \theta(m, y)$ đúng trong $\mathfrak{M}$, thì câu này thuộc $\Sigma$ và do đó đúng trong $\mathfrak{N}$, trái với $\mathfrak{N} \models \theta(m, n)$. Sơ đồ nguyên tử không chứa câu này.
3. “Có”. Giả sử cấu trúc có $n$ phần tử. Mọi mô hình của lý thuyết $T$ của nó có $n$ phần tử. Trong một xích các mô hình như vậy, mọi cấu trúc của xích có cùng một miền, và một cấu trúc con có cùng miền thì chính là cấu trúc ấy. Vậy hợp là một cấu trúc của xích. Khi đó @thm:cpct-chang-los-suszko áp dụng được.
:::

::: answer chk:cpct-joint
1. Trong $\mathcal{L}_2$. Hợp của các $\mathfrak{N}_i$ phải là một mô hình của $T_2$, và @thm:mstr-elementary-chain chỉ cho điều này với một xích sơ cấp trong toàn bộ ngôn ngữ của $T_2$.
2. Khi đó $T_0$ là một lý thuyết đầy đủ trong ngôn ngữ chung. Mọi câu của $T_1$ và của $T_2$ đều suy ra từ $T_0$, vì mỗi $T_i$ có một mô hình và mô hình này thỏa mãn $T_0$. Vậy mỗi mô hình của $T_0$ là một mô hình của $T_1 \cup T_2$, và định lý không nói gì mới.
3. “Có”. Ngôn ngữ chung là rỗng. Cho $T_0$ nói rằng miền là vô hạn. Trong ngôn ngữ rỗng, lý thuyết này đầy đủ, vì hai tập vô hạn đếm được bất kỳ đẳng cấu với nhau, và mỗi mô hình vô hạn có một cấu trúc con sơ cấp vô hạn đếm được. Thêm $T_0$ vào $T_1$ và vào $T_2$, rồi dùng @thm:cpct-robinson.
:::

::: answer chk:cpct-beth
1. Câu $\forall x \, \neg P(x)$, tức là chính $\sigma$. Câu này chỉ dùng ký hiệu chung $P$, và một tập con của tập rỗng thì rỗng.
2. Ngôn ngữ $\mathcal{L} \cup \{R, c\}$ cho vế trái và $\mathcal{L} \cup \{R', c\}$ cho vế phải. Phần chung là $\mathcal{L} \cup \{c\}$.
3. Trong $(\mathbb{N}, <)$ thì “có”: đẳng thức $x = 0$ tương đương với $\forall y \, \neg (y < x)$. Trong $(\mathbb{Z}, <, 0)$ thì “không”: ánh xạ $x \mapsto x + 1$ là một tự đẳng cấu của $(\mathbb{Z}, <)$ không giữ cố định $0$. Vậy cùng một thứ tự có hai cách mở rộng ngôn ngữ thành mô hình của lý thuyết, một cách với giá trị $0$ và một cách với giá trị $1$ của hằng.
:::

::: answer chk:cpct-ramsey
1. Chữ số này là $0$ nếu $x$ và $y$ cùng chẵn hoặc cùng lẻ. Vậy tập các số chẵn là một tập thuần nhất vô hạn cho chữ số $0$. Với chữ số $1$ thì không có tập nào như vậy: trong ba số luôn có hai số cùng tính chẵn lẻ.
2. Ở hai chỗ: với $k = 1$, và khi có một màu $d$ bằng $d_i$ với vô hạn $i$. Bước từ $X_i$ sang $X_{i + 1}$ cũng dùng điều đó, qua giả thiết quy nạp.
3. Đặt các điểm trên một đường tròn. Tô năm cặp điểm kề nhau bằng một màu và năm cặp còn lại bằng màu thứ hai. Các cạnh của mỗi màu tạo thành một chu trình có năm đỉnh, và chu trình này không có tam giác.
:::

::: answer chk:cpct-indiscernibles
1. Trong $(\mathbb{Q}, <)$ thì “có”, vì dãy tăng. Trong $(\mathbb{Q}, <, +)$ thì “không”: công thức $x_1 + x_1 = x_2$ đúng với $(1, 2)$ và sai với $(1, 3)$.
2. “Có”, vì mỗi $\mathcal{L}(A')$-công thức là một $\mathcal{L}(A)$-công thức. Không phần tử $a_i$ nào của dãy thuộc $A$: nếu có, công thức $x = a_i$ sẽ có một tham số trong $A$ và sẽ đúng với $a_i$. Khi đó công thức ấy đúng với mọi phần tử của dãy, và các phần tử này bằng nhau.
3. Với mỗi $\varphi_s$, màu của một tập có $k$ phần tử phải quyết định chân trị của $\varphi_s$ trên $n_s$ phần tử đầu tiên của tập ấy. Nếu $k < n_s$, thì không có những phần tử như vậy.
:::

## Bài tập

::: solution exr:cpct-coprime
1. Tập các số nguyên tố. Hai số nguyên tố khác nhau không có ước nguyên tố chung. Trong một cách tô màu, các đỉnh của tập vô hạn này đều phải có màu khác nhau, nên hữu hạn màu là không đủ.
2. Tập $k + 1$ số nguyên tố đầu tiên $2, 3, 5, \dots$ với mọi cạnh giữa chúng.
3. Với mỗi $n \geq 1$, lấy một tập $V_n$ gồm $n$ đỉnh và nối mọi cặp trong tập ấy. Cho các $V_n$ rời nhau, không có cạnh nào giữa chúng. Một tập trong đó mọi cặp đều được nối là một tập con của một $V_n$, nên nó hữu hạn. Một cách tô $k$ màu là không thể có trên $V_{k + 1}$.
:::

::: solution exr:cpct-five-cycle
1. Với $i = 1, \dots, 5$, lấy $P_1(c_i) \vee P_2(c_i) \vee P_3(c_i)$. Với mỗi cạnh $\{i, j\}$ và mỗi màu $s \leq 3$, lấy $\neg (P_s(c_i) \wedge P_s(c_j))$. Có $5 + 5 \cdot 3 = 20$ câu.
2. Có 30 cách. Cho $a_n$ là số cách tô 3 màu của một chu trình có $n$ đỉnh. Trên một đường đi có $n$ đỉnh, có $3 \cdot 2^{n - 1}$ cách tô. Trong một số cách, đỉnh đầu và đỉnh cuối có màu khác nhau, và đó là các cách tô của chu trình. Trong các cách còn lại, hai đầu có cùng màu. Dán hai đầu lại với nhau, ta được các cách tô của chu trình có $n - 1$ đỉnh. Vậy $a_n = 3 \cdot 2^{n - 1} - a_{n - 1}$ với $n \geq 4$. Từ $a_3 = 6$ ta được $a_4 = 24 - 6 = 18$ và $a_5 = 48 - 18 = 30$.
3. Cho $\mathfrak{M}$ là một mô hình. Giá trị của $c_1$ thuộc $P_1$ hoặc thuộc $P_2$, chẳng hạn thuộc $P_1$. Khi đó $c_2$ không thuộc $P_1$, nên $c_2$ thuộc $P_2$. Tương tự, $c_3$ thuộc $P_1$, còn $c_4$ thuộc $P_2$ và $c_5$ thuộc $P_1$. Nhưng $\{5, 1\}$ là một cạnh, nên $c_5$ và $c_1$ không cùng thuộc $P_1$. Trường hợp kia cũng như vậy, với hai màu đổi chỗ cho nhau.
:::

::: solution exr:cpct-two-orders
1. Theo thứ tự từ điển: $(-1, 2) < (0, 0) < (0, 1) < (1, -1) < (1, 0)$. Với $\alpha = \sqrt{2}$, ta so sánh các số $m\sqrt{2} + n$. Các số ấy là $0$ với $(0, 0)$, khoảng $0.41$ với $(1, -1)$, khoảng $0.59$ với $(-1, 2)$, $1$ với $(0, 1)$, và khoảng $1.41$ với $(1, 0)$. Vậy
$$ (0, 0) < (1, -1) < (-1, 2) < (0, 1) < (1, 0) . $$

2. Thứ tự từ điển có phần tử dương nhỏ nhất là $(0, 1)$. Thứ tự kia không có phần tử nào như vậy. Các số $(\sqrt{2} - 1)^k$ với $k \geq 1$ có dạng $m\sqrt{2} + n$ với các số nguyên $m, n$, chúng dương, và chúng tiến tới $0$.
3. Mỗi số vô tỉ $\alpha$ cho một thứ tự $P_\alpha$. Nếu $\alpha < \beta$ là hai số vô tỉ, thì có một số hữu tỉ $\frac{p}{q}$ với $\alpha < \frac{p}{q} < \beta$ và $q \geq 1$. Phần tử $(q, -p)$ có $q\alpha - p < 0 < q\beta - p$. Vậy phần tử này thuộc $P_\beta$ và không thuộc $P_\alpha$. Các số vô tỉ khác nhau cho các thứ tự khác nhau, và tập các số vô tỉ không đếm được.
:::

::: solution exr:cpct-universal-axioms
*Thứ tự bộ phận*: $\forall x \, \neg (x < x)$ và $\forall x \, \forall y \, \forall z \, (x < y \wedge y < z \to x < z)$.

*Đồ thị không có tam giác*: $\forall x \, \neg E(x, x)$, $\forall x \, \forall y \, (E(x, y) \to E(y, x))$, và $\forall x \, \forall y \, \forall z \, \neg (E(x, y) \wedge E(y, z) \wedge E(z, x))$.

*Đồ thị có một cách tô 2 màu*: hai tiên đề đầu tiên của đồ thị, và với mỗi số lẻ $n \geq 3$, câu
$$ \gamma_n = \forall x_1 \cdots \forall x_n \, \neg \bigl( E(x_1, x_2) \wedge \dots \wedge E(x_{n - 1}, x_n) \wedge E(x_n, x_1) \bigr) . $$
Câu này nói rằng không có hành trình khép kín nào có độ dài lẻ $n$. Dọc theo một hành trình, màu của một cách tô 2 màu thay đổi ở mỗi bước, nên các tiên đề đúng trong một đồ thị có một cách tô 2 màu. Ngược lại, giả sử các tiên đề đúng. Trong mỗi thành phần liên thông, chọn một đỉnh $v$, và tô màu $w$ theo tính chẵn lẻ của khoảng cách từ $w$ đến $v$. Nếu hai láng giềng $w$ và $w'$ có cùng tính chẵn lẻ, thì hành trình ngắn nhất từ $v$ đến $w$, hành trình ngắn nhất từ $w'$ đến $v$ và cạnh ấy sẽ cho một hành trình khép kín có độ dài lẻ. Độ dài này ít nhất là 3, vì một đồ thị không có hành trình khép kín nào có độ dài 1.

Chỉ trong trường hợp cuối cùng, một danh sách hữu hạn là không đủ. Giả sử một danh sách hữu hạn có các mô hình là các đồ thị này, và cho $\varphi$ là hội của danh sách ấy. Theo tính compact, câu $\varphi$ suy ra từ các tiên đề của đồ thị và hữu hạn câu trong các $\gamma_n$, chẳng hạn các câu có $n \leq N$. Lấy một chu trình có số đỉnh $m > N$ là số lẻ. Một hành trình khép kín không đi vòng quanh chu trình thì có số bước theo hai chiều bằng nhau, nên độ dài của nó là chẵn. Vì vậy một hành trình khép kín có độ dài lẻ phải đi vòng quanh, và độ dài của nó ít nhất là $m$. Vậy chu trình thỏa mãn các tiên đề của đồ thị và $\gamma_n$ với $n \leq N$, và nó thỏa mãn $\varphi$. Nhưng nó không có cách tô 2 màu.
:::

::: solution exr:cpct-marriage
1. *Trường hợp hữu hạn.* Ta dùng quy nạp theo cỡ của một tập hữu hạn $B_0$ các chàng trai, cho mọi tập cô gái cùng một lúc. Khẳng định là: nếu với mỗi $k$, bất kỳ $k$ chàng trai nào trong $B_0$ gộp lại cũng quen ít nhất $k$ cô gái trong tập các cô gái, thì có một đơn ánh $f$ trên $B_0$ sao cho $b$ quen $f(b)$. Với $B_0 = \emptyset$ thì không có gì phải làm.

   Trước hết, giả sử bất kỳ $k$ chàng trai nào trong $B_0$ cũng quen ít nhất $k + 1$ cô gái, với $1 \leq k < \lvert B_0 \rvert$. Cho một chàng trai $b$ cưới một cô gái $g$ bất kỳ mà chàng quen. Bất kỳ $k$ chàng trai nào trong số còn lại cũng quen ít nhất $k$ cô gái khác $g$. Vậy giả thiết quy nạp áp dụng được cho họ, khi bỏ cô gái $g$.

   Trong trường hợp còn lại, có một tập $S$ gồm $s$ chàng trai, với $1 \leq s < \lvert B_0 \rvert$, gộp lại quen đúng $s$ cô gái. Theo giả thiết quy nạp, ta có thể cho các chàng trai trong $S$ cưới vợ, và việc này dùng hết $s$ cô gái ấy. Lấy $k$ chàng trai trong $B_0 \setminus S$. Cùng với $S$, họ quen ít nhất $s + k$ cô gái, nên họ quen ít nhất $k$ cô gái ngoài $s$ cô gái kia. Giả thiết quy nạp áp dụng được cho $B_0 \setminus S$ và các cô gái còn lại.

   *Trường hợp vô hạn.* Cho $G$ là tập các cô gái.

   *Bước 1.* Lấy các hằng $c_b$ với $b \in B$ và $d_g$ với $g \in G$, và một vị từ hai ngôi $R$. Đọc $R(c_b, d_g)$ là “chàng trai $b$ cưới $g$”.

   *Bước 2.* Cho $g_1, \dots, g_r$ là tất cả các cô gái mà $b$ quen, với $r \geq 1$ theo trường hợp $k = 1$. Cho $\Sigma$ chứa câu $R(c_b, d_{g_1}) \vee \dots \vee R(c_b, d_{g_r})$, với mỗi $b \in B$. Với $b \neq b'$ và mỗi $g \in G$, cho $\Sigma$ chứa $\neg (R(c_b, d_g) \wedge R(c_{b'}, d_g))$.

   *Bước 3.* Một phần hữu hạn chỉ nhắc tới hữu hạn chàng trai. Cho $B_0$ là tập các chàng trai này.

   *Bước 4.* Cho $f$ là ánh xạ trên $B_0$ từ trường hợp hữu hạn. Lấy miền $B \cup G$ (sau khi làm cho hai tập rời nhau), cho mỗi hằng gọi tên phần tử của nó, và cho $R$ là tập các cặp $(b, f(b))$ với $b \in B_0$. Phần hữu hạn ấy đúng.

   Theo tính compact, tập $\Sigma$ có một mô hình $\mathfrak{M}$. Với $b \in B$, chọn cô gái đầu tiên $g$ trong danh sách của $b$ có $\mathfrak{M} \models R(c_b, d_g)$. Nhờ loại câu thứ hai, hai chàng trai không bao giờ chọn cùng một cô gái.
2. Bất kỳ $k$ chàng trai nào cũng quen ít nhất $k$ cô gái: nếu không có $b_0$, họ quen đúng $k$ cô gái, và nếu có $b_0$, họ quen vô hạn cô gái. Nhưng các chàng trai $b_i$ với $i \geq 1$ phải cưới $g_i$, nên không còn cô gái nào cho $b_0$. Điều kiện “chàng trai $b_0$ cưới một trong các cô gái $g_1, g_2, \dots$” không phải là một câu bậc nhất, nên Bước 2 thất bại.
:::

::: solution exr:cpct-tiles
1. Cho $t_1, \dots, t_r$ là các loại gạch. Lấy một hằng $c_{x, y}$ cho mỗi ô $(x, y) \in \mathbb{Z}^2$, và một vị từ một ngôi $T_j$ cho mỗi loại gạch, đọc là “ô này có viên gạch $t_j$”. Cho $\Sigma$ chứa các câu sau với mỗi ô $(x, y)$. Câu thứ nhất là tuyển $T_1(c_{x,y}) \vee \dots \vee T_r(c_{x,y})$. Với $i \neq j$, lấy $\neg (T_i(c_{x,y}) \wedge T_j(c_{x,y}))$. Lấy $\neg (T_i(c_{x,y}) \wedge T_j(c_{x+1,y}))$ nếu cạnh phải của $t_i$ và cạnh trái của $t_j$ có màu khác nhau. Lấy $\neg (T_i(c_{x,y}) \wedge T_j(c_{x,y+1}))$ nếu cạnh trên của $t_i$ và cạnh dưới của $t_j$ có màu khác nhau.

   Một phần hữu hạn chỉ nhắc tới hữu hạn ô. Các ô này thuộc một hình vuông gồm $n \times n$ ô với một $n$ nào đó. Một cách lát hình vuông này cho một mô hình của phần hữu hạn. Miền là $\mathbb{Z}^2$, mỗi hằng gọi tên ô của nó, và $T_j$ là tập các ô của hình vuông có viên gạch $t_j$. Theo tính compact, tập $\Sigma$ có một mô hình, và mô hình này đặt đúng một viên gạch lên mỗi ô của mặt phẳng sao cho các cạnh chạm nhau có cùng màu. F2 chứng minh điều tương tự bằng các biến mệnh đề (@prop:psc-tiling).
2. “Có”. Một phần tư mặt phẳng chứa một hình vuông gồm $n \times n$ ô với mỗi $n$. Vậy mỗi hình vuông đều lát được, và phần 1 áp dụng được.
3. Với mỗi $n \in \mathbb{N}$, lấy viên gạch có màu $n$ ở cạnh trái, màu $n + 1$ ở cạnh phải, và một màu cố định ở cạnh trên và cạnh dưới. Các hàng của một hình vuông độc lập với nhau, và một hàng gồm $n$ ô có thể có các viên gạch $0, 1, \dots, n - 1$. Trong một hàng của mặt phẳng, số này giảm 1 sau mỗi bước sang trái. Một dãy các số tự nhiên không thể giảm như vậy mãi mãi.
:::

::: solution exr:cpct-tree-path
Cho $L_n$ là tập hữu hạn các đỉnh cách gốc một khoảng $n$. Với các đỉnh $u$ và $v$, viết $u \leq v$ nếu $u$ thuộc đường đi từ gốc đến $v$. Cây là vô hạn và mọi $L_n$ đều hữu hạn, nên có những đỉnh cách gốc xa tùy ý. Nếu có $v \in L_n$, thì có một đỉnh trong mỗi $L_m$ với $m \leq n$. Vậy không $L_n$ nào rỗng.

*Bước 1.* Lấy một hằng $c_v$ cho mỗi đỉnh và một vị từ một ngôi $P$, đọc là “đỉnh $v$ thuộc đường đi”.

*Bước 2.* Với mỗi $n$, cho $\Sigma$ chứa tuyển của mọi $P(c_v)$ với $v \in L_n$. Tuyển này hữu hạn. Với mọi $u, v$ mà không có $u \leq v$ và cũng không có $v \leq u$, cho $\Sigma$ chứa $\neg (P(c_u) \wedge P(c_v))$.

*Bước 3.* Một phần hữu hạn chỉ nhắc tới các tuyển cho các mức đến một $N$ nào đó.

*Bước 4.* Chọn $w \in L_N$. Cho miền là tập mọi đỉnh, cho $c_v$ gọi tên $v$, và cho $P$ là tập mọi $v \leq w$. Có một đỉnh như vậy ở mỗi mức cho đến $N$, và hai đỉnh bất kỳ trong số đó so sánh được. Vậy phần hữu hạn đúng.

Theo tính compact, tập $\Sigma$ có một mô hình $\mathfrak{M}$. Cho $Q$ là tập các $v$ có $\mathfrak{M} \models P(c_v)$. Ở mỗi mức có một đỉnh thuộc $Q$. Hai đỉnh khác nhau ở cùng một mức không so sánh được, nên có đúng một đỉnh như vậy, gọi là $v_n$. Các đỉnh $v_n$ và $v_{n + 1}$ so sánh được, nên $v_n$ thuộc đường đi từ gốc đến $v_{n + 1}$, và hai đỉnh này được nối bởi một cạnh. Vậy $v_0, v_1, v_2, \dots$ là một đường đi vô hạn từ gốc.

Nếu các mức không hữu hạn, thì điều này sai. Nối gốc với vô hạn đỉnh $w_1, w_2, \dots$, và cho một đường đi có độ dài $n$ bắt đầu ở $w_n$. Mỗi đường đi từ gốc đều hữu hạn.
:::

::: solution exr:cpct-free-orderable
Cho $F(X)$ là nhóm tự do trên tập $X$. Theo @prop:cpct-order-local, chỉ cần sắp thứ tự mỗi nhóm con hữu hạn sinh $H$ của $F(X)$. Hữu hạn phần tử sinh của $H$ là những từ có hữu hạn chữ cái. Cho $Y \subseteq X$ là một tập hữu hạn khác rỗng chứa các chữ cái này. (Nếu $X$ rỗng, thì nhóm là tầm thường và không có gì phải làm.)

Khi đó $H$ là một nhóm con của nhóm con $F'$ của $F(X)$ sinh bởi $Y$. Nhóm $F'$ này là một nhóm tự do trên $Y$. Thật vậy, mỗi phần tử của nhóm tự do trên $Y$ có một từ rút gọn duy nhất với các chữ cái thuộc $Y$ và nghịch đảo của chúng (@thm:pres-reduced-unique). Cũng từ ấy là rút gọn trong $F(X)$, nên đồng cấu $F(Y) \to F(X)$ giữ nguyên các chữ cái là đơn ánh, và ảnh của nó là $F'$. Vậy $F'$ đẳng cấu với $F_n$, trong đó $n = \lvert Y \rvert \geq 1$. Theo giả thiết, nhóm $F'$ sắp thứ tự được, và nhóm con $H$ của nó sắp thứ tự được với cùng thứ tự ấy.
:::

::: solution exr:cpct-finite-degree
Giả sử một lý thuyết $T$ trong $\{E\}$ có các mô hình đúng là các đồ thị này. Thêm một hằng mới $c$, và với mỗi $n \geq 1$ thêm câu
$$ \delta_n = \exists y_1 \cdots \exists y_n \, \Bigl( \bigwedge_{i < j} y_i \neq y_j \wedge \bigwedge_{i} E(c, y_i) \Bigr) . $$
Một phần hữu hạn của $T \cup \{\delta_1, \delta_2, \dots\}$ chỉ chứa các $\delta_n$ có $n \leq N$ với một $N$ nào đó. Lấy đồ thị có một tâm và $N$ đỉnh khác, tất cả được nối với tâm, và cho $c$ gọi tên tâm. Đồ thị này hữu hạn, nên nó là một mô hình của $T$, và nó thỏa mãn phần hữu hạn. Theo tính compact, có một mô hình của mọi câu này. Giá trị của $c$ có ít nhất $n$ láng giềng với mỗi $n$, nên có vô hạn láng giềng. Nhưng đồ thị ấy là một mô hình của $T$, mâu thuẫn.

Với một $d$ cố định, có các tiên đề: các tiên đề của đồ thị và câu “với mọi $x, y_1, \dots, y_{d + 1}$: nếu $x$ được nối với mọi $y_i$, thì hai trong các $y_i$ bằng nhau”. Các tiên đề này thậm chí là phổ dụng. Số $d$ là cố định trong câu, và điều này tạo ra sự khác biệt.
:::

::: solution exr:cpct-left-order
Tích là $(m, n)(p, q) = (m + p, (-1)^p n + q)$. Giả sử cả hai thừa số thuộc $P$. Khi đó $m, p \geq 0$. Nếu $m + p > 0$, thì tích thuộc $P$. Nếu $m = p = 0$, thì tích là $(0, n + q)$ với $n, q > 0$, và nó thuộc $P$. Vậy $P$ đóng đối với phép nhân.

Với $(m, n) \neq (0, 0)$, đúng một trong hai phần tử, phần tử ấy hoặc nghịch đảo của nó, thuộc $P$. Nghịch đảo là $(-m, -(-1)^m n)$. Nếu $m \neq 0$, thì đúng một trong hai số $m$ và $-m$ là dương. Nếu $m = 0$, thì nghịch đảo là $(0, -n)$, và đúng một trong hai số $n$ và $-n$ là dương.

Vậy quan hệ $x^{-1}y \in P$ là một thứ tự tuyến tính. Hai phần tử khác nhau so sánh được theo đúng một chiều, vì $y^{-1}x$ là nghịch đảo của $x^{-1}y$. Quan hệ này bắc cầu, vì $x^{-1}z = (x^{-1}y)(y^{-1}z)$. Phép nhân bên trái giữ nguyên thứ tự này, vì $(ux)^{-1}(uy) = x^{-1}y$.

Với phần cuối, lấy $x = 1$, $y = b$ và $u = a$. Ta có $b = (0, 1) \in P$, nên $1 < b$. Nhưng $(ba)^{-1}(1 \cdot a) = a^{-1}b^{-1}a = b = (0, 1)$ thuộc $P$, vì $a^{-1}ba = b^{-1}$. Vậy $ba < a$, tức là $yu < xu$.
:::

::: solution exr:cpct-divisible
1. Các tiên đề là các tiên đề của nhóm abel, vốn là phổ dụng trong $\{+, -, 0\}$, và $\forall x \, \exists y \, (ny = x)$ với mỗi $n \geq 1$. Đây là các câu $\forall\exists$, nên lý thuyết này là quy nạp. Nó đóng đối với hợp của xích theo @thm:cpct-chang-los-suszko. Nó không phải là phổ dụng, vì nhóm chia được $\mathbb{Q}$ có cấu trúc con $\mathbb{Z}$, và nhóm này không chia được. Theo chiều dễ của @thm:cpct-los-tarski, điều này không thể xảy ra với một lý thuyết phổ dụng.
2. Trong hợp của một xích các nhóm xoắn, mỗi phần tử thuộc một nhóm của xích, nên nó có cấp hữu hạn. Nhưng không có lý thuyết nào như vậy. Giả sử $T$ có các mô hình là các nhóm abel xoắn. Thêm một hằng $c$ và các câu $nc \neq 0$ với $n \geq 1$. Một phần hữu hạn chỉ chứa các câu có $n < N$ với một $N$ nào đó. Phần này đúng trong $\mathbb{Z}/N$ nếu $c$ có giá trị $1$. Theo tính compact, có một mô hình của $T$ với một phần tử $c$ có cấp vô hạn, mâu thuẫn. Vậy một lớp có thể đóng đối với hợp của xích mà không phải là lớp các mô hình của một lý thuyết.
:::

::: solution exr:cpct-many-colors
Cho cặp $\{x, y\}$ với $x < y$ màu $x$. Các màu là mọi số tự nhiên. Với $x < y < z$, các cặp $\{x, y\}$ và $\{y, z\}$ có hai màu khác nhau là $x$ và $y$. Vậy không tập ba phần tử nào là thuần nhất.

Trong chứng minh của @cor:cpct-finite-ramsey, bước thứ hai thất bại. Câu “ít nhất một trong các vị từ $P_1, P_2, \dots$ đúng với bộ này” sẽ là một tuyển của vô hạn công thức. Nếu ta bỏ câu ấy, thì mô hình có thể có những cặp không có màu nào. Định lý vô hạn, mà chứng minh dựa vào, cũng sai, như ví dụ cho thấy.
:::

::: solution exr:cpct-integers
1. Cho $(a_i)_{i \in I}$ là một dãy không phân biệt được vô hạn trong $(\mathbb{Z}, +)$, và cho $n \geq 1$. Chỉ có $n$ số dư trong phép chia cho $n$. Vậy có $i < j$ trong $I$ sao cho $a_i$ và $a_j$ thuộc cùng một lớp modulo $n$. Công thức $\exists z \, (x_1 = x_2 + nz)$, trong đó $nz$ là tổng của $n$ số hạng $z$, đúng với $(a_i, a_j)$. Vậy nó đúng với $(a_{i'}, a_{j'})$ với mọi $i' < j'$. Do đó $a_{i'} - a_{j'}$ chia hết cho mỗi $n \geq 1$, và hiệu này là $0$.
2. Dùng @thm:cpct-indiscernibles với $\mathfrak{M} = (\mathbb{Z}, +)$, $b_n = n$, $A = \emptyset$ và $I = \mathbb{N}$. Công thức $x_1 \neq x_2$ đúng với mọi cặp tăng lấy từ $(b_n)$, nên các $a_i$ đôi một khác nhau. Mở rộng sơ cấp $\mathfrak{N}$ là một nhóm abel trong đó mỗi phần tử thuộc một trong $n$ lớp modulo $n$, vì có một câu nói lên điều này, và câu ấy đúng trong $\mathbb{Z}$. Vậy lập luận của phần 1 lại dùng được. Các hiệu $a_i - a_j$ chia hết cho mọi số nguyên $n \geq 1$. Trong $\mathfrak{N}$, một phần tử như vậy không nhất thiết là $0$.
:::

::: solution exr:cpct-no-universal
Trong một mô hình của $\sigma$, phần tử $f(x)$ là một nhân chứng cho $\exists y \, R(x, y)$, nên $\sigma \models \tau$. Ngôn ngữ của $\sigma$ là $\{R, f\}$ và ngôn ngữ của $\tau$ là $\{R\}$, nên một câu nội suy là một câu trong $\{R\}$.

Giả sử $\theta$ là một câu nội suy phổ dụng. Lấy $\mathbb{N}$, cho $R$ là quan hệ $<$, và cho $f(x) = x + 1$. Khi đó $\sigma$ đúng, nên $\theta$ đúng trong $(\mathbb{N}, <)$. Tập $\{0\}$ là một cấu trúc con trong ngôn ngữ $\{R\}$, và $\theta$ là phổ dụng, nên $\theta$ đúng trong cấu trúc con này. Từ $\theta \models \tau$ suy ra $\tau$ đúng trong $\{0\}$. Nhưng không có $y$ nào trong $\{0\}$ với $0 < y$. Đây là một mâu thuẫn. Vậy $\theta$ cần một lượng từ tồn tại, mặc dù $\sigma$ là phổ dụng. Ký hiệu hàm $f$ che giấu lượng từ này. Chẳng hạn, chính $\tau$ là một câu nội suy.
:::

::: solution exr:cpct-positive
1. Cho $h \colon \mathfrak{M} \to \mathfrak{N}$ là một đồng cấu toàn ánh. Ta chỉ ra với mỗi công thức dương $\varphi(x)$ và mỗi bộ $a$ trong $M$: từ $\mathfrak{M} \models \varphi(a)$ suy ra $\mathfrak{N} \models \varphi(h(a))$. Ta dùng quy nạp. Với các công thức nguyên tử, đây là định nghĩa của đồng cấu. Các bước cho $\wedge$ và $\vee$ là trực tiếp. Nếu $\mathfrak{M} \models \exists y \, \varphi(a, y)$ với một nhân chứng $b$, thì $h(b)$ là một nhân chứng trong $\mathfrak{N}$. Nếu $\mathfrak{M} \models \forall y \, \varphi(a, y)$, lấy $c \in N$. Vì $h$ là toàn ánh, ta có $c = h(b)$ với một $b \in M$ nào đó. Từ $\mathfrak{M} \models \varphi(a, b)$ suy ra $\mathfrak{N} \models \varphi(h(a), c)$. Các câu là trường hợp bộ rỗng. So sánh với @exr:fol-homomorphism-positive cho các ánh xạ song ánh.
2. Nếu có các tiên đề dương, thì theo phần 1, ảnh của một nhóm abel không xoắn qua một đồng cấu toàn ánh sẽ không xoắn. Nhưng $\mathbb{Z} \to \mathbb{Z}/2$ là toàn ánh, còn $\mathbb{Z}/2$ có một phần tử xoắn khác $0$.
3. *Bước 1.* Lấy các tên của các phần tử của $N$, và một hằng mới $d_m$ cho mỗi $m \in M$.

   *Bước 2.* Cho $\Sigma$ là hợp của $\operatorname{Diag}_{\mathrm{el}}(\mathfrak{N})$ và tập mọi $\theta(d_m)$, trong đó $\theta(x)$ là một công thức nguyên tử và $m$ là một bộ trong $M$ với $\mathfrak{M} \models \theta(m)$.

   *Bước 3.* Trong một phần hữu hạn, hữu hạn câu thuộc loại thứ hai có hội là $\psi(d_m)$, trong đó $m$ là một bộ gồm các phần tử khác nhau của $M$ và $\psi$ là dương.

   *Bước 4.* Câu $\exists x \, \psi(x)$ là dương và đúng trong $\mathfrak{M}$. Theo giả thiết, câu ấy đúng trong $\mathfrak{N}$. Cho $d_m$ giá trị là một nhân chứng trong $N$. Khi đó $\mathfrak{N}_N$ thỏa mãn phần hữu hạn.

   Theo tính compact, tập $\Sigma$ có một mô hình. Theo @prop:mstr-diagram, ta có thể lấy mô hình ấy là một mở rộng sơ cấp $\mathfrak{N}'$ của $\mathfrak{N}$. Cho $h(m)$ là giá trị của $d_m$. Các công thức nguyên tử $f(x) = y$, $c = y$ và $R(x)$ có mặt trong số các $\theta$. Vậy $h$ giữ các hàm, các hằng và các quan hệ, và $h$ là một đồng cấu từ $\mathfrak{M}$ đến $\mathfrak{N}'$.
:::

::: solution exr:cpct-upward
Vì $M$ vô hạn, có một dãy $(b_n)_{n \in \mathbb{N}}$ gồm các phần tử khác nhau của $M$. Dùng @thm:cpct-indiscernibles với $A = M$ và với $I = \kappa$ theo thứ tự của nó như một số thứ tự. Định lý cho $\mathfrak{N} \succcurlyeq \mathfrak{M}$ và một dãy $(a_i)_{i < \kappa}$ không phân biệt được trên $M$. Công thức $x_1 \neq x_2$ đúng với mọi cặp tăng lấy từ $(b_n)$. Vậy các $a_i$ đôi một khác nhau.

Không $a_i$ nào thuộc $M$. Giả sử $a_i = m \in M$. Khi đó $\mathcal{L}(M)$-công thức $x_1 = m$ đúng với $a_i$, nên nó đúng với mọi phần tử của dãy. Vậy các phần tử ấy đều bằng nhau, mâu thuẫn.

Còn phải làm cho mô hình nhỏ lại. Đặt $X = M \cup \{a_i : i < \kappa\}$. Khi đó $\lvert X \rvert = \kappa$, vì $\lvert M \rvert \leq \kappa$. Ta có $\lvert X \rvert + \lvert \mathcal{L} \rvert \leq \kappa \leq \lvert N \rvert$. Theo @thm:mstr-downward, có $\mathfrak{K} \preccurlyeq \mathfrak{N}$ với $X \subseteq K$ và $\lvert K \rvert = \kappa$. Với một công thức $\varphi$ và một bộ $m$ trong $M$, ta có $\mathfrak{M} \models \varphi(m)$ khi và chỉ khi $\mathfrak{N} \models \varphi(m)$, và điều này đúng khi và chỉ khi $\mathfrak{K} \models \varphi(m)$. Vậy $\mathfrak{M} \preccurlyeq \mathfrak{K}$. Trong $\mathfrak{K}$, các công thức đúng với các $a_i$ cũng là các công thức đúng với chúng trong $\mathfrak{N}$. Vậy dãy này cũng không phân biệt được trên $M$ trong $\mathfrak{K}$.
:::

::: solution exr:cpct-lyndon
1. Đưa các phép phủ định vào trong bằng các quy tắc cho $\neg \neg$, $\neg (\alpha \wedge \beta)$, $\neg (\alpha \vee \beta)$, $\neg \forall$ và $\neg \exists$. Mỗi quy tắc giữ nguyên tính chẵn lẻ của số phép phủ định ở trên mỗi lần xuất hiện của $P$. Cuối cùng, các phép phủ định chỉ đứng trước các công thức nguyên tử, và không có phép phủ định nào trước một công thức $P(t)$. Vậy câu được tạo thành từ các công thức $P(t)$, và từ các công thức nguyên tử và phủ định của công thức nguyên tử không có $P$, bằng $\wedge, \vee, \forall, \exists$. Ta chỉ ra bằng quy nạp: nếu một công thức như vậy đúng với một bộ và tập $P$, thì nó đúng với cùng bộ ấy và một tập $P$ lớn hơn. Với $P(t)$, điều này đúng vì tập đã lớn lên, còn các công thức không có $P$ thì không thay đổi. Các bước cho $\wedge, \vee, \forall, \exists$ giữ tính chất này, vì miền vẫn như cũ.
2. Trong phần này, “dương” nghĩa là một câu $P$-dương của ngôn ngữ $\{P\}$. Hội và tuyển của các câu dương là dương. Cho $\Theta^+$ là tập mọi câu dương suy ra từ $\sigma$.

   *Mô hình $\mathfrak{N}$.* Giả sử $\Theta^+ \cup \{\neg \theta\}$ không có mô hình. Theo tính compact, câu $\theta$ suy ra từ hữu hạn câu trong $\Theta^+$, có hội là $\theta^+$. (Với hội rỗng, lấy $\forall x \, (x = x)$.) Khi đó $\sigma \models \theta^+$ và $\theta^+ \models \theta \models \tau$. Vậy $\theta^+$ là một câu nội suy dương, trái với giả thiết. Vậy có một mô hình $\mathfrak{N}$ của $\Theta^+ \cup \{\neg \theta\}$.

   *Mô hình $\mathfrak{M}$.* Cho $\Delta$ là tập các câu $\neg \rho$, trong đó $\rho$ dương và sai trong $\mathfrak{N}$. Giả sử $\{\sigma\} \cup \Delta$ không có mô hình. Khi đó $\sigma \models \rho_1 \vee \dots \vee \rho_r$ với một số câu $\rho_i$ như vậy. (Với $r = 0$, lấy tuyển chỉ gồm một câu $\exists x \, (x \neq x)$, vốn dương và sai trong $\mathfrak{N}$.) Tuyển này dương, nên nó thuộc $\Theta^+$ và đúng trong $\mathfrak{N}$. Nhưng mỗi $\rho_i$ đều sai trong $\mathfrak{N}$, mâu thuẫn. Vậy $\{\sigma\} \cup \Delta$ có một mô hình $\mathfrak{M}$. Một câu dương đúng trong $\mathfrak{M}$ không thể sai trong $\mathfrak{N}$.

   *Đếm được.* Ta có thể giả sử $\mathcal{L}_1$ chỉ chứa $P$ và hữu hạn ký hiệu của $\sigma$. Theo @thm:mstr-downward, ta có thể thay một $\mathfrak{M}$ vô hạn và một $\mathfrak{N}$ vô hạn bằng các cấu trúc con sơ cấp đếm được. Cùng những câu ấy đúng trong chúng, nên mọi tính chất vẫn giữ nguyên.
3. Với mỗi $n$, câu “có ít nhất $n$ phần tử” và phủ định của nó không chứa $P$, nên cả hai đều dương. Vậy $\mathfrak{M}$ và $\mathfrak{N}$ thỏa mãn cùng những câu trong số này. Cả hai hữu hạn với cùng số phần tử, hoặc cả hai vô hạn đếm được. Cho $p$ và $p'$ là cỡ của $P^{\mathfrak{M}}$ và của phần bù của nó trong $M$. Cho $q$ và $q'$ là cỡ của $P^{\mathfrak{N}}$ và của phần bù của nó trong $N$.

   Câu “tập $P$ có ít nhất $n$ phần tử” là dương. Vậy $p \leq q$. Câu “có nhiều nhất $n$ phần tử không thuộc $P$” có thể viết là
   $$ \exists x_1 \cdots \exists x_n \, \forall y \, (P(y) \vee y = x_1 \vee \dots \vee y = x_n) , $$
   với $n \geq 1$, và là $\forall y \, P(y)$ với $n = 0$. Câu này cũng dương. Vậy $q' \leq p'$.

   Ta muốn có một đơn ánh $u \colon P^{\mathfrak{M}} \to P^{\mathfrak{N}}$ và một đơn ánh $v \colon N \setminus P^{\mathfrak{N}} \to M \setminus P^{\mathfrak{M}}$ sao cho hai phần còn lại, tức là $P^{\mathfrak{N}}$ bỏ đi ảnh của $u$ và $M \setminus P^{\mathfrak{M}}$ bỏ đi ảnh của $v$, có cùng cỡ. Khi đó một song ánh giữa hai phần còn lại, ánh xạ $u$, và ánh xạ ngược của $v$ cùng nhau tạo thành một song ánh $h \colon M \to N$. Song ánh này đưa $P^{\mathfrak{M}}$ vào $P^{\mathfrak{N}}$, nhờ $u$. Có bốn trường hợp.

   - Nếu $M$ và $N$ hữu hạn, thì $p + p' = q + q'$, và với mỗi cách chọn $u$ và $v$, các phần còn lại có cỡ bằng nhau, là $q - p$ và $p' - q'$.
   - Nếu $N$ vô hạn và $q$ hữu hạn, thì $q'$ vô hạn, và $p'$ cũng vậy. Phần còn lại của $u$ có $q - p$ phần tử. Vì $q'$ và $p'$ đều vô hạn đếm được, ta có thể chọn $v$ sao cho còn lại đúng $q - p$ phần tử.
   - Nếu $M$ vô hạn và $p'$ hữu hạn, thì $p$ và $q$ vô hạn, còn $q'$ hữu hạn. Phần còn lại của $v$ có $p' - q'$ phần tử, và ta chọn $u$ sao cho còn lại đúng $p' - q'$ phần tử.
   - Nếu $q$ và $p'$ đều vô hạn, ta chọn $u$ và $v$ sao cho còn lại vô hạn phần tử ở cả hai phía. Điều này làm được, vì một tập vô hạn đếm được chứa một tập con vô hạn có phần bù vô hạn.
4. Chuyển cấu trúc của $\mathfrak{M}$ sang tập $N$ bằng song ánh $h$. Kết quả là một $\mathcal{L}_1$-cấu trúc $\mathfrak{M}'$ trên $N$ đẳng cấu với $\mathfrak{M}$, nên $\sigma$ đúng trong cấu trúc này. Vị từ $P$ của nó là $h(P^{\mathfrak{M}})$, một tập con của $P^{\mathfrak{N}}$. Thay tập này bằng tập lớn hơn $P^{\mathfrak{N}}$ và giữ mọi ký hiệu khác. Theo phần 1, câu $\sigma$ vẫn đúng. Vậy $\theta$ đúng trong cấu trúc mới. Nhưng $\theta$ chỉ chứa ký hiệu $P$, và thu hẹp về $\{P\}$ là $\mathfrak{N}$, nơi $\neg \theta$ đúng. Đây là một mâu thuẫn. Vậy có một câu nội suy $P$-dương.
:::

::: solution exr:cpct-lean-coloring
Bốn bước hiện rõ trong chứng minh: ngôn ngữ và các câu đến trước, `W` là tập các đỉnh trong phần hữu hạn, và cấu trúc trên `V` là mô hình của nó. Nếu đồ thị không có đỉnh nào, thì không có gì để tô màu.

```lean
import Mathlib.ModelTheory.Satisfiability
import Mathlib.Combinatorics.SimpleGraph.Coloring.Vertex

open FirstOrder Language

universe u

/-- A constant for each vertex. -/
inductive ColorFun (V : Type u) : ℕ → Type u
  | vertex (v : V) : ColorFun V 0

/-- A unary relation for each color. -/
inductive ColorRel (k : ℕ) : ℕ → Type
  | color (i : Fin k) : ColorRel k 1

/-- The language with a constant for each vertex and `k` unary relations. -/
abbrev colorLang (V : Type u) (k : ℕ) : Language.{u, 0} := ⟨ColorFun V, ColorRel k⟩

/-- The sentence "the vertex `v` has the color `i`". -/
def hasColor {V : Type u} {k : ℕ} (v : V) (i : Fin k) : (colorLang V k).Sentence :=
  Relations.formula₁ (L := colorLang V k) (.color i)
    (Constants.term (L := colorLang V k) (.vertex v))

/-- One sentence for each vertex, and one for each edge and each color. -/
noncomputable def colorAxiom {V : Type u} (G : SimpleGraph V) (k : ℕ) :
    V ⊕ ({e : V × V // G.Adj e.1 e.2} × Fin k) → (colorLang V k).Sentence
  | .inl v => BoundedFormula.iSup (hasColor v)
  | .inr (e, i) => ∼(hasColor e.1.1 i ⊓ hasColor e.1.2 i)

theorem colorable_of_finite {V : Type u} (G : SimpleGraph V) (k : ℕ)
    (h : ∀ s : Finset V, (G.induce (s : Set V)).Colorable k) : G.Colorable k := by
  classical
  rcases isEmpty_or_nonempty V with hV | hV
  · exact ⟨SimpleGraph.Coloring.mk isEmptyElim (fun {v} => isEmptyElim v)⟩
  let T : (colorLang V k).Theory := Set.range (colorAxiom G k)
  have sat : T.IsSatisfiable := by
    rw [Theory.isSatisfiable_iff_isFinitelySatisfiable]
    intro T₀ hT₀
    change _ ⊆ Set.range _ at hT₀
    rw [← Set.image_univ] at hT₀
    obtain ⟨J, -, rfl⟩ := Finset.subset_set_image_iff.mp hT₀
    -- the finitely many vertices that occur in the finite part
    let W : Finset V := J.biUnion fun
      | .inl v => {v}
      | .inr (e, _) => {e.1.1, e.1.2}
    obtain ⟨C⟩ := h W
    let _ : (colorLang V k).Structure V := {
      funMap := fun | .vertex v, _ => v
      RelMap := fun | .color i, x => ∃ hv : x 0 ∈ W, C ⟨x 0, hv⟩ = i }
    have key (v : V) (i : Fin k) :
        V ⊨ (hasColor v i : (colorLang V k).Sentence) ↔ ∃ hv : v ∈ W, C ⟨v, hv⟩ = i := by
      simp only [hasColor, Sentence.Realize, Formula.realize_rel₁, Term.realize_constants]
      rfl
    have : V ⊨ (↑(J.image (colorAxiom G k)) : (colorLang V k).Theory) := by
      refine ⟨fun φ hφ => ?_⟩
      obtain ⟨j, hj, rfl⟩ := Finset.mem_image.mp (Finset.mem_coe.mp hφ)
      rcases j with v | ⟨e, i⟩
      · have hv : v ∈ W := Finset.mem_biUnion.mpr ⟨_, hj, by simp⟩
        exact BoundedFormula.realize_iSup.mpr ⟨C ⟨v, hv⟩, (key v _).mpr ⟨hv, rfl⟩⟩
      · intro hh
        obtain ⟨h1, h2⟩ := BoundedFormula.realize_inf.mp hh
        obtain ⟨hv, hv'⟩ := (key e.1.1 i).mp h1
        obtain ⟨hw, hw'⟩ := (key e.1.2 i).mp h2
        exact C.valid (v := ⟨e.1.1, hv⟩) (w := ⟨e.1.2, hw⟩) e.2 (hv'.trans hw'.symm)
    exact Theory.Model.isSatisfiable V
  obtain ⟨M⟩ := sat
  have ex (v : V) : ∃ i : Fin k, M ⊨ (hasColor v i : (colorLang V k).Sentence) :=
    BoundedFormula.realize_iSup.mp (M.is_model.realize_of_mem _ ⟨.inl v, rfl⟩)
  choose c hc using ex
  refine ⟨SimpleGraph.Coloring.mk c fun {v w} hvw heq => ?_⟩
  exact M.is_model.realize_of_mem _ ⟨.inr (⟨(v, w), hvw⟩, c v), rfl⟩
    (BoundedFormula.realize_inf.mpr ⟨hc v, heq ▸ hc w⟩)
```
:::
