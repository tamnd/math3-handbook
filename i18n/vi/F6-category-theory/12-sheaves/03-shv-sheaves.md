---
title: Bó
source: content/F6-category-theory/12-sheaves/03-shv-sheaves.md
source_hash: "bef30663"
translator: agent
reviewed_by: ""
---

Mục này định nghĩa bó bằng hai điều kiện trên các phủ, và viết hai điều kiện đó thành một bộ cân bằng. Nó chỉ ra rằng các hàm thỏa mãn một điều kiện địa phương tạo thành bó, đưa ra các tiền bó vi phạm từng điều kiện, và mô tả các bó trên các không gian rời rạc, không gian Sierpiński và không gian hữu hạn.

## Tính địa phương và phép dán

Một [[open-cover|phủ]] của một tập mở $U$ là một họ các tập mở $U_i$, đánh chỉ số bởi một tập $I$, có hợp là $U$. Một họ lát cắt $s_i \in F(U_i)$ là tương thích khi $s_i|_{U_i \cap U_j} = s_j|_{U_i \cap U_j}$ với mọi $i, j \in I$, như trong @eq:shv-compatible.

::: definition def:shv-sheaf (Bó)
Một tiền bó $F$ trên một không gian $X$ là một **bó** khi với mỗi tập mở $U$ và mỗi phủ của $U$ bởi các tập mở $U_i$:

1. (tính địa phương) hai lát cắt $s, t \in F(U)$ với $s|_{U_i} = t|_{U_i}$ với mỗi $i$ thì bằng nhau;
2. (phép dán) với mỗi họ tương thích $s_i \in F(U_i)$ có một lát cắt $s \in F(U)$ với $s|_{U_i} = s_i$ với mỗi $i$.

Điều kiện thứ hai là **tiên đề dán**. Các bó trên $X$ tạo thành phạm trù con đầy $\mathsf{Sh}(X)$ của $\mathsf{PSh}(X)$. Một bó nhóm abel là một tiền bó nhóm abel đồng thời là một bó tập hợp.
:::

::: lean def:shv-sheaf
:::

Tính địa phương làm cho lát cắt $s$ của tiên đề dán là duy nhất. Tập rỗng có phủ rỗng, với $I = \varnothing$. Phủ này có đúng một họ, là họ rỗng, và họ đó tương thích. Vậy tính địa phương nói rằng $F(\varnothing)$ có nhiều nhất một phần tử, và phép dán nói rằng nó có ít nhất một phần tử. Một bó có $F(\varnothing)$ là một tập một điểm.

Một phủ chứa chính $U$ không áp đặt điều kiện nào. Nếu $U_k = U$ thì $s|_{U_k} = s$, nên tính địa phương đúng. Một họ tương thích dán được thành $s = s_k$, vì $s_k|_{U_i} = s_k|_{U_k \cap U_i} = s_i|_{U_k \cap U_i} = s_i$.

## Bộ cân bằng

Cố định một phủ của $U$ bởi các tập mở $U_i$. Gọi $e$ là ánh xạ thu hẹp một lát cắt về mỗi $U_i$, và gọi $p$ và $q$ là các ánh xạ thu hẹp phần tử thứ $i$ và phần tử thứ $j$ của một họ về $U_i \cap U_j$:
$$ F(U) \xrightarrow{e} \prod_{i \in I} F(U_i) \rightrightarrows \prod_{(i, j) \in I \times I} F(U_i \cap U_j) , \qquad p((s_k)_k)_{ij} = s_i|_{U_i \cap U_j} , \quad q((s_k)_k)_{ij} = s_j|_{U_i \cap U_j} . $$ {#eq:shv-equalizer}

::: theorem thm:shv-equalizer (Điều kiện bó dưới dạng bộ cân bằng)
Một tiền bó $F$ trên $X$ là một bó đúng khi, với mỗi phủ của mỗi tập mở, ánh xạ $e$ của @eq:shv-equalizer là một bộ cân bằng của $p$ và $q$ (@def:lim-equalizer).
:::

::: proof
Theo @eq:shv-restriction, $p(e(s))_{ij} = (s|_{U_i})|_{U_i \cap U_j} = s|_{U_i \cap U_j} = q(e(s))_{ij}$, nên $p \circ e = q \circ e$. Theo @prop:lim-set, một bộ cân bằng của $p$ và $q$ trong $\mathsf{Set}$ là phép bao hàm của tập các họ $t$ với $p(t) = q(t)$, tức các họ tương thích. Vậy $e$ là một bộ cân bằng đúng khi nó là một song ánh lên tập này. Nó là đơn ánh đúng khi tính địa phương đúng với phủ đó, và ảnh của nó là tập các họ tương thích đúng khi phép dán đúng.
:::

::: lean thm:shv-equalizer
:::

@fig:shv-equalizer vẽ bộ cân bằng này, và kiểm tra nó cho một phủ trên không gian span.

::: figure fig:shv-equalizer {fig=f6-shv-equalizer width=0.95}
Điều kiện bó dưới dạng bộ cân bằng. Bên trái: với một phủ của $U$ bởi các tập mở $U_i$, ánh xạ $e \colon F(U) \to \prod F(U_i)$ thu hẹp một lát cắt về mỗi $U_i$. Hai ánh xạ $p, q \colon \prod F(U_i) \rightrightarrows \prod F(U_i \cap U_j)$ thu hẹp phần tử thứ $i$ và phần tử thứ $j$ về $U_i \cap U_j$. $F$ là một bó khi $e$ là một bộ cân bằng của $p$ và $q$ với mỗi phủ. Bên phải: phủ của $\{a, b\}$ bởi $\{a\}$ và $\{b\}$ trong không gian span. Vì $\{a\} \cap \{b\} = \varnothing$, cả $4$ cặp đều tương thích. Với tiền bó $F$ các tập con mở, $e$ là một song ánh lên các cặp đó. Với tiền bó hằng $P$ có giá trị $\{0, 1\}$, ảnh của $e$ chỉ gồm $2$ cặp $(0, 0)$ và $(1, 1)$.
:::

Hàm tử quên từ các nhóm abel đến các tập là một liên hợp phải, nên nó bảo toàn các bộ cân bằng (@thm:adj-preserves-limits), và một đồng cấu song ánh là một đẳng cấu. Vậy một tiền bó nhóm abel là một bó đúng khi các biểu đồ @eq:shv-equalizer là các bộ cân bằng của nhóm abel.

## Bó các hàm

::: proposition prop:shv-continuous (Bó các ánh xạ và bó các lát cắt)
Cho $X$ và $Y$ là các không gian. Tiền bó $C(-, Y)$ các ánh xạ liên tục trên $X$ là một bó. Với một ánh xạ liên tục $p \colon E \to X$, tiền bó $\Gamma(-, p)$ các lát cắt của $p$ là một bó. Tiền bó $D$ các hàm khả vi trên $\mathbb{R}$ là một bó.
:::

::: proof
Hai ánh xạ trên $U$ trùng nhau trên mỗi $U_i$ thì trùng nhau tại mỗi điểm của $U$, nên tính địa phương đúng. Với một họ tương thích các ánh xạ liên tục $s_i \colon U_i \to Y$, đặt $s(x) = s_i(x)$ với một $i$ bất kỳ có $x \in U_i$. Tính tương thích làm cho giá trị này không phụ thuộc vào $i$. Với một tập mở $W \subseteq Y$, nghịch ảnh $s^{-1}(W)$ là hợp của các tập mở $s_i^{-1}(W)$, nên $s$ liên tục (@def:mcont-continuous). Nếu mỗi $s_i$ là một lát cắt của $p$ thì $p(s(x)) = p(s_i(x)) = x$, nên $s$ là một lát cắt. Nếu mỗi $s_i$ khả vi thì $s$ trùng với $s_i$ trên tập mở $U_i$ quanh $x$, nên $s$ khả vi tại $x$ với $s'(x) = s_i'(x)$.
:::

::: lean prop:shv-continuous
:::

Tiền bó $O$ các tập con mở đẳng cấu với $C(-, S)$, nên nó là một bó. Cùng chứng minh đó đúng cho mỗi lớp hàm được xác định bởi một điều kiện địa phương: hàm trơn, hàm chỉnh hình trên các tập mở của $\mathbb{C}$, và nghiệm của một phương trình vi phân.

::: example ex:shv-non-sheaves (Các tiền bó không phải là bó)
1. *Hàm bị chặn.* Tính địa phương đúng với tiền bó $B$ các hàm liên tục bị chặn trên $\mathbb{R}$, vì các lát cắt của nó là các hàm. Phép dán thất bại với phủ của $\mathbb{R}$ bởi các khoảng $(n - 1, n + 1)$ của @fig:shv-opening.
2. *Hằng.* Cho $|A| \ge 2$. Trên $\mathbb{R}$, phủ $U = (0, 1) \cup (2, 3)$ bằng hai khoảng của nó, và chọn các lát cắt $a \ne b$ của $P_A$ trên hai khoảng đó. Họ này tương thích, vì phần giao là rỗng và $P_A(\varnothing)$ là một điểm. Không phần tử nào của $P_A(U) = A$ thu hẹp về cả hai, nên phép dán thất bại. Trên không gian span, phủ của $\{a, b\}$ bởi $\{a\}$ và $\{b\}$ thất bại theo cùng cách, như trong @fig:shv-equalizer.
3. *Quá nhiều lát cắt.* Trên không gian rời rạc $\{p, q\}$, đặt $F(\{p, q\}) = \{0, 1\}$ và cho $F$ là một điểm trên các tập mở khác. Phép dán đúng, nhưng tính địa phương thất bại với phủ bởi $\{p\}$ và $\{q\}$, vì $0$ và $1$ có cùng các thu hẹp.
:::

Nếu $P_A(\varnothing)$ là $A$ với $|A| \ne 1$ thì riêng phủ rỗng đã đủ làm cho $P_A$ không là bó. Việc $P_A$ với một điểm tại $\varnothing$ có là bó hay không phụ thuộc vào các tập mở liên thông.

::: proposition prop:shv-constant-connected (Khi nào tiền bó hằng là một bó) {lean="none: việc dán các họ hằng tương thích trên một tập mở liên thông bằng lập luận vừa đóng vừa mở và chiều ngược lại với hai tập mở rời nhau, với tiền bó hằng như một hàm tử trên các tập mở, cần hơn 150 dòng"}
Cho $|A| \ge 2$. Tiền bó hằng $P_A$ trên $X$ là một bó đúng khi mỗi tập mở khác rỗng của $X$ là [[top-connected-space|liên thông]].
:::

::: proof
Giả sử mỗi tập mở khác rỗng đều liên thông, và cho $(a_i)$ là một họ tương thích đối với một phủ của $U \ne \varnothing$. Gọi $i$ và $j$ là liên kết khi $U_i \cap U_j \ne \varnothing$, khi đó $a_i = a_j$, và gom các chỉ số liên kết thành các lớp. Hợp của các $U_i$ trong một lớp và hợp của các $U_i$ trong tất cả các lớp còn lại là các tập mở rời nhau, nên vì $U$ liên thông, chỉ có một lớp gồm các tập khác rỗng $U_i$. Vậy mọi $a_i$ với $U_i \ne \varnothing$ đều bằng cùng một $a \in A$, và phần tử này dán chúng lại. Tính địa phương đúng, vì $P_A(U) \to P_A(U_i)$ là ánh xạ đồng nhất khi $U_i \ne \varnothing$. Ngược lại, nếu $U = V \cup W$ với $V$ và $W$ mở, rời nhau và khác rỗng, thì hai phần tử $a \ne b$ trên $V$ và $W$ tạo thành một họ tương thích không dán được.
:::

## Bó trên các không gian nhỏ

Trên một không gian rời rạc, điều kiện bó quy mọi thứ về các điểm.

::: proposition prop:shv-discrete (Bó trên một không gian rời rạc) {lean="none: phép tương đương giữa các bó trên một không gian rời rạc và các họ tập hợp, cùng công thức tích từ việc dán duy nhất, thì dài"}
Cho $X$ là một không gian rời rạc. Thu hẹp về các tập một điểm cho một tương đương từ $\mathsf{Sh}(X)$ đến phạm trù $\mathsf{Set}^X$ các họ tập hợp $(A_x)_{x \in X}$, và một bó có $F(U) \cong \prod_{x \in U} F(\{x\})$.
:::

::: proof
Phủ $U$ bằng các điểm của nó. Các điểm phân biệt có giao rỗng, và $F(\varnothing)$ là một điểm, nên mỗi họ đều tương thích. Điều kiện bó cho phủ này nói rằng $F(U) \to \prod_{x \in U} F(\{x\})$ là một song ánh. Một cấu xạ $\varphi$ giữa các bó được xác định bởi các thành phần $\varphi_{\{x\}}$ của nó, nhờ tính tự nhiên và tính địa phương, và mỗi họ ánh xạ $A_x \to B_x$ cho một cấu xạ $\prod_{x \in U} A_x \to \prod_{x \in U} B_x$. Ngược lại, tiền bó $U \mapsto \prod_{x \in U} A_x$ với các phép chiếu làm ánh xạ thu hẹp là một bó: một họ trên một phủ là tương thích đúng khi nó trùng nhau tại các điểm của các phần giao.
:::

Trên không gian Sierpiński, điểm $0$ chỉ nằm trong tập mở $S$, nên mỗi phủ của $S$ đều chứa $S$. Mỗi phủ của $\{1\}$ đều chứa $\{1\}$. Một phủ chứa toàn bộ tập không áp đặt điều kiện nào, nên chỉ có phủ rỗng của $\varnothing$ là đáng kể.

::: proposition prop:shv-sierpinski (Bó trên không gian Sierpiński) {lean="none: điều kiện bó trên không gian Sierpiński và phép tương đương với phạm trù các mũi tên giữa các tập hợp thì dài"}
Một tiền bó $F$ trên không gian Sierpiński $S$ là một bó đúng khi $F(\varnothing)$ là một điểm. Vậy một bó trên $S$ là một ánh xạ giữa các tập $F(S) \to F(\{1\})$, và $\mathsf{Sh}(S)$ tương đương với phạm trù các ánh xạ giữa các tập, với các hình vuông giao hoán làm cấu xạ.
:::

Chương trình xác nhận điều này. Nó liệt kê $36$ tiền bó trên $S$ có các tập gồm $1$ hoặc $2$ phần tử, và tìm thấy $8$ bó trong số đó, chính là các tiền bó có $F(\varnothing)$ là một tập một điểm.

Trên một không gian hữu hạn, mỗi điểm $x$ có tập mở nhỏ nhất $U_x$, và mỗi tập mở $U$ được phủ bởi các tập $U_x$ với $x \in U$. Điều kiện bó cho phủ này đã xác định $F(U)$.

::: proposition prop:shv-finite (Bó trên một không gian hữu hạn) {lean="none: bó trên một không gian hữu hạn là các hàm tử trên các tập mở nhỏ nhất chứa các điểm, và cả hai chiều cùng phép mở rộng thì dài"}
Cho $X$ là một không gian hữu hạn và $F$ là một bó trên $X$. Với mỗi tập mở $U$, ánh xạ $s \mapsto (s|_{U_x})_{x \in U}$ là một song ánh từ $F(U)$ lên tập các họ $(s_x)_{x \in U}$ với $s_x \in F(U_x)$ và $s_x|_{U_y} = s_y$ với mọi $y \in U_x$. Mỗi hàm tử trên các tập $U_x$ cùng với các phép bao hàm giữa chúng mở rộng theo cách này thành một bó.
:::

::: proof
Theo điều kiện bó, $F(U)$ song ánh với tập các họ tương thích đối với phủ bởi các tập $U_x$. Nếu $y \in U_x$ thì $U_y \subseteq U_x$, nên tính tương thích trên $U_x \cap U_y = U_y$ cho $s_x|_{U_y} = s_y$. Ngược lại, nếu họ thỏa mãn điều kiện này thì $U_x \cap U_y$ được phủ bởi các tập $U_z \subseteq U_x \cap U_y$. Trên đó $s_x|_{U_z} = s_z = s_y|_{U_z}$, nên tính địa phương cho tính tương thích trên $U_x \cap U_y$. Với khẳng định thứ hai, định nghĩa $F(U)$ là tập các họ như vậy, với phép thu hẹp là bỏ bớt các phần tử của họ. Các họ trên một phủ trùng nhau trên các phần giao thì trùng nhau tại mỗi điểm, nên chúng dán được thành một họ. Trên $U_x$, một họ được xác định bởi phần tử của nó tại $x$, nên bó mới có các giá trị đã cho trên các tập $U_x$.
:::

Vậy $F(U)$ là giới hạn của các tập $F(U_x)$ trên $x \in U$. Bó là mở rộng Kan phải (@def:kan-right) của các giá trị của nó trên các tập $U_x$ dọc theo phép bao hàm của chúng vào $\mathsf{Open}(X)^{\mathrm{op}}$.

::: example ex:shv-span (Bó trên không gian span)
Trên không gian span, $U_a = \{a\}$, $U_b = \{b\}$ và $U_c = X$. Theo @prop:shv-finite, một bó được cho bởi hai ánh xạ thu hẹp $F(\{a\}) \leftarrow F(X) \to F(\{b\})$, tức một span tập hợp, và $F(\{a, b\}) \cong F(\{a\}) \times F(\{b\})$. Tiền bó $O$ của @fig:shv-presheaf có $|O(\{a, b\})| = 4 = 2 \cdot 2$. Chương trình liệt kê $904$ tiền bó có các tập gồm $1$ hoặc $2$ phần tử, và $26$ trong số đó là bó.
:::

## Kiểm tra điều kiện bó

Trên một không gian hữu hạn, một chương trình có thể kiểm tra mọi phủ. Hàm `Covers` liệt kê các tập gồm các tập con mở của $U$ có hợp là $U$, và hàm `Families` liệt kê các họ tương thích của một phủ bằng cách chọn lần lượt từng phần tử một.

::: algorithm alg:shv-check (Kiểm tra điều kiện bó trên một không gian hữu hạn)
1. với mỗi tập mở $U$ và mỗi phủ của $U$ bởi các tập mở $U_1, \dots, U_k$
2. | với mỗi $s \in F(U)$, tính họ $(s|_{U_1}, \dots, s|_{U_k})$
3. | nếu hai lát cắt cho cùng một họ, báo rằng tính địa phương thất bại
4. | liệt kê các họ tương thích, chọn $s_i \in F(U_i)$ sao cho nó trùng với $s_1, \dots, s_{i-1}$ trên các phần giao
5. | nếu có nhiều họ tương thích hơn số lát cắt, báo rằng phép dán thất bại
6. báo rằng $F$ là một bó
:::

::: lean alg:shv-check
:::

```go file=examples/F6/sheaf/sheaf.go region=check
seen := map[string]bool{}
for x := 0; x < p.Size[p.Index(u)]; x++ {
    key := make([]int, len(cover))
    for i, v := range cover {
        key[i] = p.Restrict(u, v, x)
    }
    if seen[fmt.Sprint(key)] {
        ok, why = false, fmt.Sprintf("locality fails for the cover %b of %b", cover, u)
        return false
    }
    seen[fmt.Sprint(key)] = true
}
if fams := p.Families(cover); len(fams) != len(seen) {
    ok, why = false, fmt.Sprintf("gluing fails for the cover %b of %b", cover, u)
    return false
}
```

Các họ ở dòng 2 là tương thích, theo chứng minh của @thm:shv-equalizer. Vậy khi chúng phân biệt và có số lượng bằng số họ tương thích, $e$ là một song ánh lên các họ tương thích. Một tập mở có $m$ tập con mở thì có nhiều nhất $2^m$ phủ, và không gian span có tất cả $32$ phủ. Theo @prop:shv-finite, các phủ bởi các tập $U_x$ là đủ đối với một bó, nhưng chương trình kiểm tra mọi phủ, như định nghĩa đòi hỏi.

Chương trình cũng kiểm tra @prop:shv-constant-connected trên tất cả $29$ tôpô trên $3$ điểm. Tiền bó hằng có giá trị $\{0, 1\}$ là một bó trên $16$ tôpô trong số đó, đúng là những tôpô mà trên đó mỗi tập mở khác rỗng đều liên thông.

::: check chk:shv-sheaves
1. Tiền bó các hàm hằng $\mathbb{R} \to \mathbb{R}$ trên $\mathbb{R}$, với một điểm trên $\varnothing$, có là một bó trên không gian $\mathbb{R}$ không?
2. Trên không gian Sierpiński, $F(S) = \{0, 1\}$, $F(\{1\}) = \{0\}$ và $F(\varnothing) = \{0\}$ có là một bó không?
3. Trên không gian span, $F(\{a, b\})$ có bao nhiêu phần tử đối với một bó có $|F(\{a\})| = 2$ và $|F(\{b\})| = 3$?
:::
