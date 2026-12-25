---
title: "Nhóm Artin vuông góc"
source: content/G17-geometric-group-theory/11-cube-complexes/04-spcc-raag.md
source_hash: "c46803e0"
translator: agent
reviewed_by: ""
---

Trong chương này, $\Gamma$ là một đồ thị hữu hạn với tập đỉnh $V$, không có khuyên và không có cạnh bội.

::: definition def:spcc-raag (Nhóm Artin vuông góc)
**Nhóm Artin vuông góc** của $\Gamma$ là
$$ A_\Gamma = \langle V \mid [u, v] \text{ với mỗi cạnh } uv \text{ của } \Gamma \rangle . $$
:::

Vậy các đỉnh được nối với nhau thì giao hoán. Trong các sơ đồ của nhóm Coxeter, quy ước lại khác: ở đó hai phần tử sinh giao hoán nếu chúng *không* được nối với nhau.

::: example ex:spcc-raags (Bốn đồ thị)
1. Nếu mọi đỉnh được nối với nhau thì $A_\Gamma = \mathbb{Z}^n$ với $n = |V|$. Nếu không có cạnh nào thì $A_\Gamma$ là nhóm tự do $F_n$.
2. Cho $\Gamma$ là một hình vuông với các đỉnh $a, b, c, d$ theo thứ tự này. Khi đó $a$ và $c$ sinh ra một nhóm tự do, $b$ và $d$ cũng vậy, và mỗi phần tử trong $a, c$ giao hoán với mỗi phần tử trong $b, d$. Các hệ thức là các hệ thức của một tích, nên $A_\Gamma = F_2 \times F_2$.
3. Nếu $\Gamma$ là hợp của hai đồ thị $\Gamma_1$, $\Gamma_2$ mà không có cạnh nào giữa chúng, thì $A_\Gamma = A_{\Gamma_1} * A_{\Gamma_2}$.
4. Nhóm $A$ của Mục 11.1 là $A_\Gamma$ với đường đi có bốn đỉnh.
:::

## Từ rút gọn

Một *chữ cái* là $v$ hoặc $v^{-1}$ với $v \in V$. Hai chữ cái *được nối với nhau* nếu các đỉnh của chúng được nối với nhau, nên $v$ không được nối với $v^{-1}$ hay với chính nó. Một *phép đổi chỗ* đổi chỗ hai chữ cái đứng cạnh nhau của một từ mà được nối với nhau. Ta viết $w \sim w'$ nếu các phép đổi chỗ dẫn từ $w$ đến $w'$. Một từ là *rút gọn* nếu không có các phép đổi chỗ nào dẫn đến một từ có hai chữ cái $y\,y^{-1}$ đứng cạnh nhau, trong đó $y$ là một chữ cái.

::: lemma lem:spcc-cancel (Một phép giản ước đến từ đâu)
Một từ $w$ không rút gọn khi và chỉ khi $w = p\,y\,u\,y^{-1}q$ với các từ $p, u, q$ và một chữ cái $y$ được nối với mỗi chữ cái của $u$.
:::

::: proof
Nếu $w$ có dạng này, ta chuyển $y^{-1}$ sang trái qua $u$ bằng các phép đổi chỗ. Bây giờ giả sử các phép đổi chỗ dẫn từ $w$ đến một từ có hai chữ cái $y\,y^{-1}$ đứng cạnh nhau. Ta theo dõi hai chữ cái này ngược trở lại $w$. Một phép đổi chỗ không bao giờ đổi chỗ hai chữ cái có cùng đỉnh, nên $y$ đứng trước $y^{-1}$ trong $w$. Một chữ cái nằm giữa chúng trong $w$ đã rời khỏi chỗ này, nên nó đã được đổi chỗ với $y$ hoặc với $y^{-1}$, và nó được nối với $y$.
:::

::: theorem thm:spcc-normal-form (Dạng chuẩn tắc)
1. Mỗi từ có thể được biến đổi thành một từ rút gọn bằng các phép đổi chỗ và các phép giản ước hai chữ cái $y\,y^{-1}$ đứng cạnh nhau.
2. Hai từ rút gọn cho cùng một phần tử của $A_\Gamma$ khi và chỉ khi các phép đổi chỗ dẫn từ từ này đến từ kia.
3. Các từ rút gọn của $g$ là các từ ngắn nhất của $g$. Nói riêng, một từ rút gọn khác rỗng thì không bằng $1$.
:::

Vậy với một thứ tự cố định của các chữ cái, mỗi $g$ có một *dạng chuẩn tắc*: từ đầu tiên theo thứ tự từ điển trong các từ rút gọn của nó.

::: proof
1\. Nếu một từ không rút gọn thì các phép đổi chỗ dẫn đến hai chữ cái đứng cạnh nhau giản ước được. Từ trở nên ngắn hơn, nên quá trình này kết thúc.

2\. Các phép đổi chỗ không làm thay đổi phần tử. Với chiều ngược lại, cho $R$ là tập các lớp $[w]$ của các từ rút gọn theo quan hệ $\sim$. Ta cho $A_\Gamma$ tác động lên $R$. Ta nói $w$ *bắt đầu bằng* một chữ cái $x$ nếu $w \sim xu$ với một từ $u$ nào đó.

*Bỏ một chữ cái.* Cho $v \in V$. Trong một phép đổi chỗ, các chữ cái có đỉnh $v$ vẫn theo thứ tự cũ. Vậy nếu $w \sim w'$ và ta xóa khỏi cả hai từ chữ cái đầu tiên có đỉnh $v$, thì các kết quả lại tương đương. Nói riêng, $xu \sim xu'$ kéo theo $u \sim u'$.

*Tác động của một chữ cái $x$.* Cho $w$ là một từ rút gọn. Nếu $w \sim x^{-1}u$, đặt $x \cdot [w] = [u]$. Kết quả này không phụ thuộc vào $u$, như ta đã thấy, và $u$ là rút gọn. Nếu $w$ không bắt đầu bằng $x^{-1}$, đặt $x \cdot [w] = [xw]$. Ta chứng tỏ rằng $xw$ là rút gọn. Nếu không, $xw = p\,y\,u\,y^{-1}q$ như trong @lem:spcc-cancel. Từ $p$ là rỗng, vì $w$ là rút gọn. Vậy $y = x$ và $w = u\,x^{-1}q \sim x^{-1}u\,q$, mâu thuẫn.

*Nghịch đảo.* Ta có $x^{-1} \cdot (x \cdot [w]) = [w]$. Trong trường hợp thứ nhất, $u$ không bắt đầu bằng $x$, vì $x^{-1}u$ là rút gọn. Vậy $x^{-1} \cdot [u] = [x^{-1}u] = [w]$. Trong trường hợp thứ hai, $x^{-1} \cdot [xw] = [w]$. Vậy $x$ tác động như một song ánh, và $x^{-1}$ tác động như nghịch đảo của nó.

*Các hệ thức.* Cho $x$ và $y$ là hai chữ cái được nối với nhau. Ta chứng tỏ rằng $x \cdot (y \cdot [w]) = y \cdot (x \cdot [w])$.

- Cho $w$ không bắt đầu bằng $x^{-1}$ và cũng không bắt đầu bằng $y^{-1}$. Nếu $yw \sim x^{-1}u$, ta bỏ khỏi cả hai từ chữ cái đầu tiên có đỉnh là đỉnh của $y$. Điều này chứng tỏ rằng $w$ bắt đầu bằng $x^{-1}$, mâu thuẫn. Vậy $x \cdot (y \cdot [w]) = [xyw]$. Tương tự, vế kia là $[yxw]$, và hai lớp này bằng nhau.
- Cho $w \sim x^{-1}u$, và cho $w$ không bắt đầu bằng $y^{-1}$. Khi đó $u$ không bắt đầu bằng $y^{-1}$, vì $x^{-1}y^{-1} \sim y^{-1}x^{-1}$. Vậy $y \cdot (x \cdot [w]) = [yu]$. Ở vế kia, $yw \sim yx^{-1}u \sim x^{-1}yu$, nên $x \cdot (y \cdot [w]) = [yu]$. Trường hợp đổi vai trò của $x$ và $y$ cũng tương tự.
- Cho $w \sim x^{-1}u \sim y^{-1}u'$. Ta bỏ khỏi hai từ cuối chữ cái đầu tiên có đỉnh là đỉnh của $y$. Ta được $u' \sim x^{-1}u_0$ với một từ $u_0$. Vậy $y \cdot [w] = [x^{-1}u_0]$ và $x \cdot (y \cdot [w]) = [u_0]$. Ta cũng có $x^{-1}u \sim y^{-1}x^{-1}u_0 \sim x^{-1}y^{-1}u_0$, nên $u \sim y^{-1}u_0$. Do đó $y \cdot (x \cdot [w]) = [u_0]$.

Theo @thm:pres-dyck, nhóm $A_\Gamma$ tác động lên $R$. Cho $w = x_1 \cdots x_k$ là một từ rút gọn. Không có đoạn cuối $x_{i+1} \cdots x_k$ nào bắt đầu bằng $x_i^{-1}$, nên phần tử $w$ đưa lớp của từ rỗng đến $[w]$. Nếu hai từ rút gọn cho cùng một phần tử thì các lớp của chúng bằng nhau.

3\. Theo phần 1, mỗi từ của $g$ dẫn đến một từ rút gọn của $g$ không dài hơn nó. Theo phần 2, mọi từ rút gọn của $g$ có cùng độ dài. Từ rỗng là từ duy nhất trong lớp của nó.
:::

::: corollary cor:spcc-subgroups (Nhóm con và phần tử xoắn)
1. Cho $\Delta$ là một đồ thị con cảm sinh của $\Gamma$: một số đỉnh, cùng với mọi cạnh của $\Gamma$ giữa chúng. Nhóm con của $A_\Gamma$ sinh bởi các đỉnh của $\Delta$ là $A_\Delta$.
2. Nhóm $A_\Gamma$ không có phần tử cấp hữu hạn nào khác $1$.
:::

::: proof
1\. Phép nhúng chính tắc của các đỉnh cho một đồng cấu $A_\Delta \to A_\Gamma$. Lấy một từ rút gọn của một phần tử khác $1$. Hai chữ cái của nó được nối với nhau trong $\Delta$ khi và chỉ khi chúng được nối với nhau trong $\Gamma$. Vậy từ này cũng rút gọn đối với $\Gamma$, và ảnh không bằng $1$.

2\. Cho $g \neq 1$. Các phần tử liên hợp có cùng cấp, nên ta giả sử $g$ là một phần tử có các từ rút gọn ngắn nhất trong lớp liên hợp của nó. Cho $w$ là một từ rút gọn của $g$. Ta chứng tỏ rằng $w^k$ là rút gọn với mọi $k \geq 1$. Khi đó $g^k \neq 1$.

Giả sử $w^k = p\,y\,u\,y^{-1}q$ như trong @lem:spcc-cancel. Hai chữ cái này không nằm trong cùng một bản sao của $w$. Nếu có cả một bản sao nằm giữa chúng thì $u$ chứa chữ cái $y$, nhưng $y$ không được nối với chính nó. Vậy chúng nằm trong hai bản sao kề nhau, với $y$ ở vị trí $m$ của $w$ và $y^{-1}$ ở vị trí $n$. Nếu $n > m$ thì $u$ chứa vị trí $m$ của bản sao thứ hai, lại là một chữ cái $y$. Vậy $n < m$, và $w = t\,y^{-1}r\,y\,s$ với mọi chữ cái của $s$ và $t$ được nối với $y$. Khi đó $w \sim y^{-1}\,t\,r\,s\,y$. Vậy $g$ liên hợp với phần tử cho bởi $t\,r\,s$, và phần tử này có một từ ngắn hơn. Đây là một mâu thuẫn.
:::

## Phức Salvetti

Cho $(\mathbb{R}/\mathbb{Z})^V$ là xuyến với một đường tròn cho mỗi đỉnh của $\Gamma$. Nó là một phức lập phương với một đỉnh $o$ và một khối lập phương cho mỗi tập con $\sigma \subseteq V$. Các điểm của khối lập phương mở có tọa độ trong $(0, 1)$ với $v \in \sigma$ và tọa độ $0$ với các đỉnh khác. Một *clique* của $\Gamma$ là một tập các đỉnh đôi một được nối với nhau. Tập rỗng và các tập gồm một đỉnh là các clique.

::: definition def:spcc-salvetti (Phức Salvetti)
**Phức Salvetti** $S_\Gamma$ là hợp của các khối lập phương của $(\mathbb{R}/\mathbb{Z})^V$ ứng với các clique của $\Gamma$.
:::

Nó có một khuyên $v$ cho mỗi $v \in V$, một hình vuông cho mỗi cạnh và một khối lập phương $3$ chiều cho mỗi tam giác của $\Gamma$. Nếu $c_k$ là số clique có $k$ đỉnh thì đặc trưng Euler là $\chi(S_\Gamma) = \sum_k (-1)^kc_k$. Với đường đi có bốn đỉnh, số này là $1 - 4 + 3 = 0$, và @fig:spcc-salvetti cho thấy phức liên kết của đỉnh.

::: proposition prop:spcc-salvetti (Các tính chất của phức Salvetti)
1. Ta có $\pi_1(S_\Gamma) = A_\Gamma$, và khuyên $v$ cho phần tử sinh $v$.
2. Phức $S_\Gamma$ có độ cong không dương. Phủ phổ dụng $X_\Gamma$ của nó là một không gian CAT(0) co rút được, và $A_\Gamma$ tác động lên đó một cách hình học.
3. Nhóm $A_\Gamma$ có một nhóm con $\mathbb{Z}^m$ khi và chỉ khi $\Gamma$ có một clique với $m$ đỉnh.
:::

::: figure fig:spcc-salvetti {fig=g17-spcc-salvetti width=0.8}
Phức liên kết của đỉnh của $S_\Gamma$ với đường đi có các đỉnh $a, b, c, d$. Nó có hai đỉnh cho mỗi đỉnh của $\Gamma$ và bốn cạnh cho mỗi cạnh của $\Gamma$, nên có $8$ đỉnh và $12$ cạnh. Mỗi cạnh của $\Gamma$ cho một vòng gồm bốn cạnh, và không có tam giác nào.
:::

::: proof
1\. Các hình vuông được dán theo các từ $[u, v]$ với các cạnh $uv$. Vậy khẳng định này là @prop:cw-presentation, vì các ô có số chiều ít nhất là $3$ không làm thay đổi nhóm (@thm:cw-two-skeleton).

2\. Các cạnh có hướng bắt đầu tại $o$ là $v^+$ (khuyên $v$) và $v^-$ (khuyên ngược của nó) với $v \in V$. Một góc của khối lập phương ứng với $\sigma$ là một cách chọn một dấu $\varepsilon_v$ cho mỗi $v \in \sigma$. Nó cho đơn hình với các đỉnh $v^{\varepsilon_v}$, $v \in \sigma$. Vậy các đỉnh của một đơn hình khác nhau, và chúng xác định $\sigma$ và các dấu. Phức liên kết là một phức đơn hình. Hai đỉnh $u^\varepsilon$ và $v^\delta$ được nối với nhau khi và chỉ khi $u$ và $v$ được nối với nhau trong $\Gamma$. Do đó một tập các đỉnh đôi một được nối với nhau có không quá một dấu cho mỗi đỉnh của $\Gamma$, và các đỉnh này của $\Gamma$ tạo thành một clique. Vậy nó là tập các đỉnh của một đơn hình, và phức liên kết là phức cờ. Bây giờ ta dùng @cor:spcc-cover. Không gian $S_\Gamma$ là compact, nên tác động là hình học theo @cor:qiso-universal-cover.

3\. Một clique $\Delta$ với $m$ đỉnh cho $A_\Delta = \mathbb{Z}^m$, theo @cor:spcc-subgroups. Ngược lại, cho $\mathbb{Z}^m \leq A_\Gamma$. Theo @prop:catz-geometric, các phần tử của nó là nửa đơn. Vậy theo @thm:catz-flat-torus, có một phép nhúng đẳng cự của $E^m$ vào $X_\Gamma$. Gọi $F$ là ảnh của nó. Trong các khối lập phương có phần trong gặp $F$, cho $C$ có số chiều lớn nhất $k$, và cho $z \in F$ là một điểm trong phần trong của $C$. Gần $z$, không gian $X_\Gamma$ gồm các điểm trong phần trong của $C$ và của các khối lập phương có $C$ là một mặt. Các khối lập phương loại sau không gặp $F$. Vậy một hình cầu nhỏ của $F$ quanh $z$ nằm trong $C$, và nó là một hình cầu của $E^m$ được nhúng đẳng cự vào $E^k$. Do đó $m \leq k$. Khối lập phương $C$ ứng với một clique có $k$ đỉnh, và $m$ đỉnh trong số đó tạo thành một clique.
:::

Các cạnh và các hình vuông của $X_\Gamma$ tạo thành phức Cayley của phép trình bày (@thm:wmet-cayley-complex). Một đường đi theo các cạnh trong đó là một từ, và theo @thm:spcc-normal-form nó ngắn nhất có thể khi và chỉ khi từ này là rút gọn. Trong @lem:spcc-cancel, các cạnh $y$ và $y^{-1}$ cắt cùng một siêu phẳng, vì mỗi chữ cái của $u$ mang $y$ đi dọc theo một hình vuông. Đây là một chiều của phần thứ hai của @thm:spcc-hyperplanes cho $X_\Gamma$.

::: check chk:spcc-raag
1. Trong nhóm của đường đi $a, b, c, d$, những từ nào trong các từ $a\,c\,a^{-1}$, $b\,a\,c\,b^{-1}$, $a\,d\,b\,a^{-1}$ là rút gọn?
2. Cho $\Gamma$ là một tam giác có thêm một đỉnh được nối với một đỉnh của tam giác. Tính $\chi(S_\Gamma)$ và số $m$ lớn nhất với $\mathbb{Z}^m \leq A_\Gamma$.
:::
