---
title: "Phủ hữu hạn bằng phép bổ sung"
source: content/G17-geometric-group-theory/11-cube-complexes/06-spcc-completion.md
source_hash: "66cbafdd"
translator: agent
reviewed_by: ""
---

Một phức hữu hạn với một phép đẳng cự địa phương đến $S_\Gamma$ là một phủ bị thiếu một số phần. Ta thêm các cạnh còn thiếu mà không thêm đỉnh mới. Cách này cho các thương hữu hạn của $A_\Gamma$ được dựng riêng cho một phần tử cho trước. Một ví dụ nằm trong @fig:spcc-completion.

::: definition def:spcc-separable (Nhóm con tách được)
Một nhóm con $H$ của một nhóm $G$ là một **nhóm con tách được** nếu với mỗi $g \in G \setminus H$ có một nhóm con $K$ có chỉ số hữu hạn trong $G$ với $H \leq K$ và $g \notin K$.
:::

Cho $K$ là một nhóm con như vậy. Tác động của $G$ lên tập hữu hạn $G/K$ là một đồng cấu $\varphi$ đến một nhóm hữu hạn. Các phần tử của $H$ cố định lớp kề $K$ còn $g$ thì không, nên $\varphi(g) \notin \varphi(H)$. Ngược lại, một đồng cấu $\varphi$ đến một nhóm hữu hạn với $\varphi(g) \notin \varphi(H)$ cho $K = \varphi^{-1}(\varphi(H))$. Vậy $H$ tách được khi và chỉ khi với mỗi $g \notin H$, các thương hữu hạn có thể chứng tỏ rằng $g \notin H$. Nhóm con tầm thường tách được khi và chỉ khi $G$ là hữu hạn thặng dư (@def:wmet-residually-finite).

## Phép bổ sung

::: theorem thm:spcc-completion (Phép bổ sung)
Cho $X$ là một phức lập phương compact với $N$ đỉnh và một phép đẳng cự địa phương $\varphi \colon X \to S_\Gamma$. Khi đó $X$ là một phức con của một không gian phủ liên thông $\bar S$ của $S_\Gamma$ với $N$ lá. Mọi đỉnh của $\bar S$ nằm trong $X$, và ánh xạ phủ mở rộng $\varphi$.
:::

::: figure fig:spcc-completion {fig=g17-spcc-completion width=1.0}
(a) Một phức $X$ gồm hai hình vuông với sáu đỉnh, ứng với đường đi $a, b, c$, và các chữ cái trên các cạnh của nó. (b), (c), (d) Lần lượt ba chữ cái. Các mũi tên nét liền nằm trong $X$, và các mũi tên nét đứt khép kín mỗi đường dài nhất. Một đường chỉ có một đỉnh nhận một khuyên. Mỗi chữ cái trở thành một hoán vị của sáu đỉnh.
:::

::: proof
*Các mũi tên riêng phần.* Gọi $P$ là tập các đỉnh của $X$. Với một chữ cái $x$, đặt $\sigma_x(p) = q$ nếu có một cạnh với chữ cái $x$ đi từ $p$ đến $q$. Theo tính chất thứ nhất của một phép đẳng cự địa phương, $\sigma_x$ là một ánh xạ từ một phần của $P$ đến $P$. Nó là đơn ánh, và nghịch đảo của nó là $\sigma_{x^{-1}}$. Với $v \in V$, các mũi tên của $v$ tạo thành các chu trình và các đường. Một *đường $v$* là một dãy dài nhất $p_0, \dots, p_k$ với $\sigma_v(p_{i-1}) = p_i$ mà không phải là một chu trình. Vậy không có mũi tên nào của $v$ kết thúc tại $p_0$ hay bắt đầu tại $p_k$. Trường hợp $k = 0$ là một đỉnh không có mũi tên nào của $v$. Đặt
$$ \tau_v(p) = \sigma_v(p) \ \text{ nếu giá trị này xác định,} \qquad \tau_v(p_k) = p_0 \ \text{ với mỗi đường } v\text{ gồm } p_0, \dots, p_k . $$
Khi đó $\tau_v$ là một hoán vị của $P$. Cho $u$ và $v$ được nối với nhau. Ta chứng tỏ rằng $\tau_u\tau_v = \tau_v\tau_u$.

*Các hình vuông.* Cho $x$ là $u$ hoặc $u^{-1}$, và cho $y$ là $v$ hoặc $v^{-1}$. Nếu $\sigma_x(p)$ và $\sigma_y(p)$ xác định thì theo tính chất thứ hai, hai cạnh này là hai cạnh của một hình vuông. Hai cạnh đối có cùng chữ cái. Vậy $\sigma_y\sigma_x(p)$ và $\sigma_x\sigma_y(p)$ xác định và bằng nhau.

*Từ các đường đến các đường.* Cho $O$ là một chu trình hoặc một đường của $v$, và cho $\sigma_x(p)$ xác định với một $p \in O$. Theo bước trước, nó xác định với các đỉnh kề của $p$ trong $O$, nên nó xác định trên toàn bộ $O$. Hơn nữa, $\sigma_x$ đưa các mũi tên của $v$ đến các mũi tên của $v$. Do đó $\sigma_x(O)$ nằm trong một chu trình hoặc một đường $O'$. Điều này cũng đúng với $\sigma_{x^{-1}}$ và $O'$. Vậy $\sigma_x \colon O \to O'$ là một song ánh bảo toàn các mũi tên theo cả hai chiều. Một đường được đưa đến một đường có cùng độ dài, đỉnh đầu đến đỉnh đầu và đỉnh cuối đến đỉnh cuối. Vậy ta có
$$ \sigma_x\tau_v = \tau_v\sigma_x \ \text{ trên } O , \qquad \text{và miền xác định của } \sigma_x \text{ là một hợp các tập } O . $$ {#eq:spcc-orbits}

*Các mũi tên mới của $u$.* Cho $p_0, \dots, p_k$ là một đường $u$. Theo @eq:spcc-orbits với $x = u$, ta có $\sigma_u\tau_v(p_{i-1}) = \tau_v(p_i)$. Đỉnh $p_k$ không thuộc miền xác định của $\sigma_u$. Miền này là một hợp các tập $O$, nên nó không chứa $\tau_v(p_k)$. Tương tự, $\tau_v(p_0)$ không thuộc miền xác định của $\sigma_{u^{-1}}$. Vậy $\tau_v(p_0), \dots, \tau_v(p_k)$ lại là một đường $u$, và ta có
$$ \tau_u\tau_v(p_k) = \tau_v(p_0) = \tau_v\tau_u(p_k) . $$
Tại mọi đỉnh khác, $\tau_u = \sigma_u$, và @eq:spcc-orbits cho khẳng định này.

*Phủ.* Theo @thm:pres-dyck, nhóm $A_\Gamma$ tác động lên $P$ từ bên phải với $p \cdot v = \tau_v(p)$. Lấy một khối lập phương $[0, 1]^\sigma$ cho mỗi $p \in P$ và mỗi clique $\sigma$ của $\Gamma$. Dán góc của nó có các tọa độ $\varepsilon_v \in \{0, 1\}$ vào đỉnh $p \cdot \prod_{v \in \sigma} v^{\varepsilon_v}$, trong đó thứ tự không quan trọng. Dán các mặt của nó theo hướng $v$ vào các khối lập phương của $p$ và của $p \cdot v$ ứng với clique $\sigma \setminus \{v\}$. Đây là một phức lập phương $\bar S$, và khi bỏ $p$ đi ta được một ánh xạ $\bar S \to S_\Gamma$. Tại mỗi đỉnh của $\bar S$, mỗi góc của một khối lập phương của $S_\Gamma$ có đúng một nâng. Vậy ánh xạ này là một phủ với $|P| = N$ lá.

*Phép nhúng.* Một khối lập phương của $X$ có các chữ cái $v \in \sigma$ đôi một được nối với nhau. Nó có đúng một góc $p$ mà từ đó các cạnh của nó bắt đầu với các chữ cái $v$ chứ không phải $v^{-1}$. Đưa nó đến khối lập phương của $\bar S$ ứng với $p$ và $\sigma$. Hai khối lập phương của $X$ có cùng $p$ và $\sigma$ thì có cùng các cạnh tại $p$, nên chúng bằng nhau, vì phức liên kết của $p$ là một phức đơn hình. Do đó $X$ là một phức con của $\bar S$. Nó liên thông và chứa mọi đỉnh, nên $\bar S$ liên thông.
:::

Bước về các hình vuông đã dùng việc ảnh trên các phức liên kết là đầy đủ. Không có điều này, các mũi tên đã khép kín không nhất thiết giao hoán.

## Tách một phần tử khỏi một nhóm con

Để tách $g$ khỏi $H$, ta cần một phức chứa một đường đi của $g$. Ta thêm từng cạnh một.

::: lemma lem:spcc-attach (Thêm một cạnh)
Cho $\varphi \colon X \to S_\Gamma$ là một phép đẳng cự địa phương với $X$ compact. Cho $q$ là một đỉnh của $X$ và $z$ là một chữ cái sao cho không có cạnh nào với chữ cái $z$ bắt đầu tại $q$. Khi đó $X$ là một phức con của một phức lập phương compact $X'$ với một phép đẳng cự địa phương đến $S_\Gamma$ mở rộng $\varphi$. Trong $X'$ có một cạnh với chữ cái $z$ bắt đầu tại $q$, và $X$ là một co rút biến dạng của $X'$.
:::

::: proof
Lấy các khối lập phương của $X$ mà mọi chữ cái đều được nối với $z$, cùng với tất cả các đỉnh. Gọi $Z$ là thành phần chứa $q$ của phức con này. Dán $Z \times [0, 1]$ vào $X$ dọc theo $Z \times \{0\} = Z$. Đây là $X'$. Các cạnh $\{p\} \times [0, 1]$ nhận chữ cái $z$, và các cạnh trong $Z \times \{1\}$ mang các chữ cái cũ của chúng. Khi đẩy $[0, 1]$ về $0$, ta co rút $X'$ về $X$.

Không có cạnh nào của $X$ với chữ cái $z$ bắt đầu tại một đỉnh $p$ của $Z$. Nếu có, bước về các hình vuông trong chứng minh trước, áp dụng dọc theo một đường đi trong $Z$ từ $p$ đến $q$, cho một cạnh như vậy tại $q$. Hơn nữa, $z^{\pm1}$ không được nối với $z$, nên nó không phải là một chữ cái của $Z$. Vậy tại mỗi đỉnh của $X'$, các cạnh khác nhau có các chữ cái khác nhau.

Cho hai cạnh có hai chữ cái được nối với nhau bắt đầu tại một đỉnh của $X'$. Nếu cả hai nằm trong $X$ thì chúng là hai cạnh của một hình vuông của $X$. Nếu một cạnh là cạnh mới tại $p \in Z$ thì cạnh kia là một cạnh $f$ của $X$ có chữ cái được nối với $z$. Vậy $f$ nằm trong $Z$, và cả hai là cạnh của $f \times [0, 1]$. Tại một đỉnh $(p, 1)$, hai cạnh của $Z \times \{1\}$ có hai chữ cái được nối với nhau là hai cạnh của một hình vuông. Lý do là điều này đúng trong $X$ và hình vuông đó nằm trong $Z$. Cạnh quay về $p$ và một cạnh $f \times \{1\}$ là hai cạnh của $f \times [0, 1]$.

Các phức liên kết mới là phức cờ: phức liên kết của $(p, 1)$ là một nón trên phức liên kết của $p$ trong $Z$. Phức liên kết của $p$ trong $X'$ là phức liên kết trong $X$ được dán thêm một nón như vậy. Phức liên kết của $p$ trong $Z$ là một phức con cảm sinh của phức liên kết trong $X$.
:::

::: corollary cor:spcc-separable (Các nhóm con tách được)
Cho $X$ là một phức lập phương compact với một phép đẳng cự địa phương $\varphi \colon X \to S_\Gamma$, và cho $x$ là một đỉnh.

1. Nhóm con $H = \varphi_*\pi_1(X, x)$ tách được trong $A_\Gamma$.
2. Nhóm $A_\Gamma$ là hữu hạn thặng dư. Vậy mỗi nhóm con của nó là hữu hạn thặng dư, chẳng hạn nhóm cơ bản của một phức lập phương đặc biệt compact.
:::

::: proof
1\. Cho $g \notin H$, và cho $w$ là một từ của $g$. Ta đọc $w$ từ $x$. Nếu thiếu một cạnh, ta thêm cạnh đó bằng @lem:spcc-attach. Sau hữu hạn bước, ta có một phức compact $Y \supseteq X$ với một phép đẳng cự địa phương đến $S_\Gamma$ và một đường đi theo các cạnh với từ $w$ từ $x$ đến một đỉnh $y$. Vì $X$ là một co rút biến dạng của $Y$, ảnh của $\pi_1(Y, x)$ vẫn là $H$. Vì $g \notin H$, đường đi này không khép kín, nên $y \neq x$. Bây giờ ta bổ sung $Y$ bằng @thm:spcc-completion, và gọi $K$ là nhóm con ổn định của $x$ trong tác động của $A_\Gamma$ lên tập hữu hạn các đỉnh. Chỉ số của nó hữu hạn. Nó chứa $H$, vì các từ của các vòng trong $Y$ dẫn từ $x$ đến $x$. Hơn nữa, $x \cdot g = y$, nên $g \notin K$.

2\. Cho $X$ là một đỉnh. Khi đó $H = 1$. Một nhóm con của một nhóm hữu hạn thặng dư là hữu hạn thặng dư, bằng cách thu hẹp các đồng cấu.
:::

Phủ phổ dụng của $X$ là một phức con lồi của $X_\Gamma$ mà $H$ tác động lên với một thương compact. Vì vậy các nhóm con này được gọi là *đối compact lồi (convex cocompact)*. Trong một nhóm tự do, mỗi nhóm con hữu hạn sinh đều thuộc loại này.

::: example ex:spcc-free (Nhóm tự do)
Cho $\Gamma$ không có cạnh nào, nên $A_\Gamma = F_n$ và $S_\Gamma$ là một bó $n$ đường tròn. Cho $H$ sinh bởi hữu hạn từ. Lấy một đường đi khép kín cho mỗi từ, tất cả đều bắt đầu tại $x$. Nếu hai cạnh có cùng chữ cái bắt đầu tại một đỉnh, dán chúng với nhau. Các từ của các đường đi khép kín tại $x$ vẫn cho $H$. Lý do là một đường đi nhảy từ điểm cuối của $e$ đến điểm cuối của $e'$ có thể đi vòng theo $\bar e\,e'$, với từ $y^{-1}y$. Số cạnh giảm đi, nên quá trình này kết thúc với một đồ thị hữu hạn có tính chất thứ nhất của một phép đẳng cự địa phương, còn tính chất thứ hai là rỗng. Vậy mỗi nhóm con hữu hạn sinh của một nhóm tự do đều tách được.
:::

::: example ex:spcc-ab (Một phép bổ sung trong nhóm tự do)
Cho $H = \langle a^2, b \rangle \leq F_2$. Phức $X$ của nó có hai đỉnh $0$ và $1$, các mũi tên $0 \to 1 \to 0$ của $a$ và khuyên $b$ tại $0$.

1. *Bổ sung $X$.* Chỉ thiếu mũi tên của $b$ tại $1$. Nó trở thành một khuyên, nên $\tau_a = (0\ 1)$ và $\tau_b = \operatorname{id}$. Nhóm con ổn định $K$ của $0$ gồm các từ có một số chẵn các chữ cái $a^{\pm1}$. Nó có chỉ số $2$, chứa $H$ và không chứa $ab$. Vậy $ab \notin H$.
2. *Chỉ số của $H$ là vô hạn.* Với $k \neq l$, từ rút gọn $a\,b^{k-l}a^{-1}$ rời khỏi $X$ tại đỉnh $1$. Theo @cor:spcc-embedding, nó không thuộc $H$, nên các lớp kề $Hab^k$ khác nhau.
3. *Một chỉ số lớn hơn.* Phần tử $aba^{-1}$ không thuộc $H$. Nhưng một nhóm con $K \geq H$ có chỉ số $2$ là chuẩn tắc và chứa $b$, nên nó chứa $aba^{-1}$. Ta đọc từ này: $a$ dẫn đến $1$, rồi ta thêm một mũi tên của $b$ từ $1$ đến $2$ và một mũi tên của $a$ từ $3$ đến $2$. Phép bổ sung có $\tau_a = (0\ 1)(2\ 3)$ và $\tau_b = (1\ 2)$. Nó có chỉ số $4$, và từ này dẫn từ $0$ đến $3$. Chỉ số nhỏ nhất là $3$, với $\tau_a = (0\ 1)$ và $\tau_b = (1\ 2)$.
:::

::: check chk:spcc-completion
1. Trong @fig:spcc-completion (b), (c) và (d), viết ba hoán vị thành các tích của các chu trình. Kiểm tra rằng các hoán vị của $a$ và $b$ giao hoán với nhau. Các hoán vị của $a$ và $c$ có giao hoán không?
2. Cho $X$ là một đường đi gồm một cạnh với chữ cái $a$ và $\Gamma$ là một đỉnh. Phép bổ sung là gì?
:::
