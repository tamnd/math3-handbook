---
title: "Số chiều của một đa tạp"
source: content/G7-algebraic-varieties/04-dimension-of-varieties/02-vdim-definition.md
source_hash: "dfdd91d1"
translator: agent
reviewed_by: ""
---

## Xích các tập bất khả quy

Trong một không gian vectơ có số chiều $n$ một xích dài nhất các không gian con gồm một điểm, một đường thẳng, một mặt phẳng, và cứ thế, với $n$ bước thực sự. Với các đa tạp ta lấy các tập đóng bất khả quy ở vị trí của các không gian con (@fig:vdim-chain).

::: definition def:vdim-dimension (Số chiều của một đa tạp)
Cho $X$ là một đa tạp khác rỗng, afin, xạ ảnh hoặc tựa xạ ảnh. Khi đó **số chiều của đa tạp** $X$ là số $r$ lớn nhất sao cho có một xích
$$ Z_0 \subsetneq Z_1 \subsetneq \dots \subsetneq Z_r $$ {#eq:vdim-chain}
gồm các tập con đóng bất khả quy của $X$. Ta viết $\dim X = r$, và đặt $\dim \emptyset = -1$. Nếu mọi thành phần bất khả quy của $X$ có cùng số chiều $r$ thì $X$ có **số chiều thuần** $r$.
:::

::: lean def:vdim-dimension
:::

Một đa tạp có số chiều thuần $1$ là một *đường cong*, và một đa tạp có số chiều thuần $2$ là một *mặt*. Với một tập con đóng $Y$ của một đa tạp bất khả quy $X$ số $\dim X - \dim Y$ là *đối chiều* của $Y$ trong $X$.

::: figure fig:vdim-chain {fig=g7-vdim-chain width=0.75}
Một xích có độ dài $3$ trong $\mathbb{A}^3$: một điểm trên một đường cong, đường cong trên một mặt, mặt trong không gian. Cả bốn tập đều bất khả quy.
:::

Ta chưa biết rằng độ dài của các xích bị chặn, hay rằng một xích không thể làm mịn thêm là một xích dài nhất. Trước hết là hai sự kiện.

- Một tập đóng bất khả quy trong $X$ nằm trong một thành phần của $X$. Vậy $\dim X$ là số lớn nhất trong các số chiều của các thành phần.
- Một đa tạp bất khả quy có số chiều $0$ là một điểm, vì các điểm là đóng. Vậy $\dim X = 0$ có nghĩa là $X$ hữu hạn và khác rỗng.

Trên $\mathbb{A}^1$ các tập đóng là đường thẳng và các tập hữu hạn. Vậy $\dim \mathbb{A}^1 = 1$. Với mặt phẳng ta có thể dùng @prop:avar-plane-closed. Với nhiều biến hơn ta cần đại số.

## Bậc siêu việt

Nếu $X$ là afin thì các tập con đóng bất khả quy của $X$ tương ứng với các iđêan nguyên tố của $k[X]$, và thứ tự bị đảo ngược (@thm:avar-dictionary). Vậy $\dim X$ là [[krull-dimension|chiều Krull]] của vành $k[X]$.

::: theorem thm:vdim-trdeg (Số chiều và trường hàm) {lean="none: Mathlib has the Krull dimension and the transcendence degree, but no function field of a quasi-projective variety that would connect them, and no catenary property of these chains"}
Cho $X$ là một đa tạp tựa xạ ảnh bất khả quy.

1. Số chiều của $X$ là bậc siêu việt của trường hàm của nó: $\dim X = \operatorname{trdeg}_k k(X)$.
2. Mọi xích @eq:vdim-chain gồm các tập con đóng bất khả quy của $X$ mà không thể thêm tập nào vào đều có độ dài $\dim X$.
3. Một tập con mở khác rỗng của $X$ có cùng số chiều với $X$. Các đa tạp bất khả quy song hữu tỉ có cùng số chiều.
:::

::: proof
*Các đa tạp afin.* Cho $X$ là afin. Khi đó $k[X]$ là một miền nguyên hữu hạn sinh trên $k$ với trường các thương $k(X)$. Mọi xích tối đại gồm các iđêan nguyên tố của nó có độ dài $\operatorname{trdeg}_k k(X)$ (A7, @thm:nlst-dimension). Điều này chứng minh 1 và 2.

*Từ $X$ đến một tập mở afin.* Cho $U \subseteq X$ là mở. Nếu $Z \subseteq X$ là đóng và bất khả quy và gặp $U$ thì $Z \cap U$ bất khả quy và trù mật trong $Z$. Vậy $Z$ là bao đóng của $Z \cap U$ trong $X$. Ngược lại, bao đóng $\overline{W}$ của một tập con đóng bất khả quy $W$ của $U$ là bất khả quy, và $\overline{W} \cap U = W$. Do đó $Z \mapsto Z \cap U$ là một song ánh
$$ \{ Z \subseteq X \text{ bất khả quy, đóng}, \ Z \cap U \ne \emptyset \} \longrightarrow \{ W \subseteq U \text{ bất khả quy, đóng} \} , $$ {#eq:vdim-open-chains}
và nó giữ các bao hàm theo cả hai chiều.

*Trường hợp tổng quát.* Xét một xích @eq:vdim-chain trong $X$, và chọn một tập mở afin $U$ chứa một điểm của $Z_0$ (@prop:mrat-affine-basis). Mọi $Z_i$ gặp $U$, nên các $Z_i \cap U$ lập thành một xích có cùng độ dài trong $U$. Nếu không thể thêm gì vào xích thứ nhất thì không thể thêm gì vào xích thứ hai. Theo trường hợp afin độ dài nhiều nhất là $\operatorname{trdeg}_k k(U)$, với đẳng thức nếu không thể thêm gì. Mà $k(U) = k(X)$ (@prop:mrat-function-field). Điều này chứng minh 1 và 2. Phần 3 suy ra từ 1, vì các tập con mở và các đa tạp song hữu tỉ có cùng trường hàm (@cor:mrat-birational).
:::

Bậc siêu việt là số lớn nhất các hàm độc lập đại số. Vậy số chiều là số các tọa độ có thể chuyển động tự do.

::: example ex:vdim-first-dimensions (Những số chiều đầu tiên)
1. Ta có $k(\mathbb{A}^n) = k(\mathbb{P}^n) = k(x_1, \dots, x_n)$, nên $\mathbb{A}^n$ và $\mathbb{P}^n$ có số chiều $n$. Một không gian con tuyến tính $\mathbb{P}(W)$ với $\dim W = d + 1$ đẳng cấu với $\mathbb{P}^d$ và có số chiều $d$.
2. Đường bậc ba xoắn đẳng cấu với $\mathbb{P}^1$ (@prop:mrat-veronese), nên nó là một đường cong.
3. Nhóm $\mathrm{GL}_n(k)$ là một tập con mở khác rỗng của $\mathbb{A}^{n^2}$, nên số chiều của nó là $n^2$.
4. Đa tạp $V(xz, yz)$ có các thành phần có số chiều $2$ và $1$. Vậy số chiều của nó là $2$, và nó không có số chiều thuần. Tập con mở $z \ne 0$ của nó có số chiều $1$.
:::

Phần 4 là một lời cảnh báo. Nếu $X$ khả quy thì một tập con mở $U \subseteq X$ có cùng số chiều với $X$ chỉ khi nó gặp một thành phần có số chiều lớn nhất. Trong mọi trường hợp $\dim U \le \dim X$ theo @eq:vdim-open-chains. Với bao đóng xạ ảnh không có vấn đề như vậy. Các thành phần của $\overline{X}$ là các bao đóng của các thành phần của một đa tạp afin $X$ (@exr:pvar-closure-irreducible), nên $\dim \overline{X} = \dim X$.

Nếu $X$ bất khả quy và $Y \subsetneq X$ là đóng thì $\dim Y < \dim X$ (@exr:vdim-proper-subset). Ta thường dùng điều này: một tập con đóng có cùng số chiều là tất cả.

## Tích và nón

::: proposition prop:vdim-product (Số chiều của một tích) {lean="none: Mathlib has no product of quasi-projective varieties with its Zariski topology, so the dimension of a product has no statement there"}
Cho $X$ và $Y$ là các đa tạp tựa xạ ảnh khác rỗng. Khi đó $\dim(X \times Y) = \dim X + \dim Y$. Nếu $X$ và $Y$ bất khả quy thì $X \times Y$ bất khả quy.
:::

::: proof
Cho $X$ và $Y$ bất khả quy, và cho $W, W' \subseteq X \times Y$ là mở và khác rỗng. Khi đó $W$ gặp $U \times V$ và $W'$ gặp $U' \times V'$ với các tập mở afin nào đó $U, U' \subseteq X$ và $V, V' \subseteq Y$. Tập $P = (U \cap U') \times (V \cap V')$ khác rỗng, và nó mở trong hai tập $U \times V$ và $U' \times V'$. Các tập này bất khả quy theo @thm:avar-product. Vậy $W \cap P$ và $W' \cap P$ là các tập con mở khác rỗng của tập bất khả quy $P$, và chúng gặp nhau. Do đó $X \times Y$ bất khả quy. Công thức cho số chiều là @exr:vdim-product.
:::

::: lemma lem:vdim-cone (Số chiều của nón) {lean="none: Mathlib does not compare the Krull dimension of the Zariski topology on P^n with that of the affine cone in k^(n + 1)"}
Cho $X \subseteq \mathbb{P}^n$ là một đa tạp xạ ảnh, và cho $C(X) \subseteq \mathbb{A}^{n + 1}$ là nón afin của nó, tức là hợp của $\{ 0 \}$ và các đường thẳng thuộc về các điểm của $X$. Khi đó $\dim C(X) = \dim X + 1$.
:::

::: proof
Với $X = \emptyset$ nón là $\{ 0 \}$, và cả hai vế bằng $0$. Cho $X \ne \emptyset$. Các thành phần của $C(X)$ là các nón trên các thành phần của $X$, vì một đa tạp xạ ảnh bất khả quy khi và chỉ khi nón của nó bất khả quy (@exr:pvar-irreducible-cone). Vậy ta có thể giả sử rằng $X$ bất khả quy. Chọn các tọa độ sao cho $X$ có một điểm với $x_0 \ne 0$, và cho $X_0$ là tập các điểm này, với tư cách một tập con của $\mathbb{A}^n$. Ánh xạ
$$ X_0 \times (\mathbb{A}^1 \setminus \{ 0 \}) \to C(X) , \qquad (a, \lambda) \mapsto (\lambda, \lambda a_1, \dots, \lambda a_n) $$
là một đẳng cấu lên tập con mở khác rỗng $x_0 \ne 0$ của $C(X)$. Vậy $\dim C(X) = \dim X_0 + 1 = \dim X + 1$ theo @thm:vdim-trdeg và @prop:vdim-product.
:::

::: check chk:vdim-definition
1. Viết một xích các tập đóng bất khả quy có độ dài $2$ trong nón $V(xz - y^2) \subseteq \mathbb{A}^3$. Có thể làm mịn nó không?
2. Số chiều của $V(xy, xz) \subseteq \mathbb{A}^3$ và của tập con mở $x \ne 0$ của nó là gì?
3. Cho $f_1, \dots, f_m \in k[x_1, \dots, x_n]$. Chứng tỏ rằng bao đóng của ảnh của $(f_1, \dots, f_m) : \mathbb{A}^n \to \mathbb{A}^m$ có số chiều $\operatorname{trdeg}_k k(f_1, \dots, f_m)$.
:::
