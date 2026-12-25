---
title: "Iđêan phân và sự phân tích"
source: content/A7-commutative-algebra/10-valuations-dedekind/05-dede-fractional.md
source_hash: "e58afde0"
translator: agent
reviewed_by: ""
---

Để phân tích các iđêan, ta muốn chia cho chúng. Một thương như $\tfrac12 P$ không còn nằm trong vành, nên ta cho phép có mẫu số. Trong mục này, $A$ là một miền nguyên có trường các thương $K$.

::: definition def:dede-fractional (Iđêan phân)
Một **iđêan phân** của $A$ là một $A$-môđun con $I$ của $K$ sao cho $aI \subseteq A$ với một $a \in A$ khác không nào đó. Nó là iđêan phân chính khi $I = \alpha A$ với một $\alpha \in K$ nào đó.
:::

::: lean def:dede-fractional
:::

Một iđêan của $A$ là một iđêan phân, với $a = 1$. Một môđun con hữu hạn sinh của $K$ là một iđêan phân: hãy lấy một mẫu số chung. Nếu $A$ là vành Noether thì điều ngược lại cũng đúng, vì $I \cong aI$ là một iđêan của $A$. Tích $IJ$ là tập các tổng hữu hạn của các tích $\alpha\beta$ với $\alpha \in I$ và $\beta \in J$. Tích, tổng và giao của hai iđêan phân cũng là iđêan phân.

::: definition def:dede-invertible (Iđêan khả nghịch)
Một iđêan phân $I$ là một **iđêan khả nghịch** khi có một iđêan phân $J$ với $IJ = A$.
:::

::: lean def:dede-invertible
:::

Với một iđêan phân khác không $I$, đặt
$$ I^{-1} = \{\beta \in K : \beta I \subseteq A\} . $$ {#eq:dede-inverse}
Đây là một iđêan phân, vì $\alpha I^{-1} \subseteq A$ với mỗi $\alpha \in I$ khác không, và một bội thích hợp của $\alpha$ là một phần tử khác không của $A \cap I$. Ta luôn có $II^{-1} \subseteq A$. Nếu $IJ = A$, thì $J = I^{-1}$: ta có $J \subseteq I^{-1}$, và $I^{-1} = I^{-1}IJ \subseteq AJ = J$. Chẳng hạn, trong $\mathbb{Z}[\sqrt{-5}]$, đẳng thức $P^2 = (2)$ cho $P^{-1} = \tfrac12 P$.

::: lemma lem:dede-invertible (Iđêan khả nghịch hữu hạn sinh và xạ ảnh)
Cho $I$ là một iđêan phân khả nghịch của $A$. Khi đó $I$ là một $A$-môđun xạ ảnh hữu hạn sinh.
:::

::: proof
Vì $1 \in II^{-1}$, có các $\alpha_i \in I$ và $\beta_i \in I^{-1}$ với $\alpha_1\beta_1 + \dots + \alpha_n\beta_n = 1$. Với $\alpha \in I$, ta có $\alpha = \sum_i (\alpha\beta_i)\alpha_i$ với $\alpha\beta_i \in A$. Vậy các $\alpha_i$ sinh ra $I$. Các ánh xạ $I \to A^n$, $\alpha \mapsto (\alpha\beta_i)_i$, và $A^n \to I$, $(c_i)_i \mapsto \sum_i c_i\alpha_i$, có hợp thành là ánh xạ đồng nhất của $I$. Vậy $I$ là một hạng tử trực tiếp của $A^n$, và nó xạ ảnh (A6, @thm:proj-equivalent).
:::

::: lean lem:dede-invertible
:::

Ngược lại, một iđêan phân khác không $I$ mà xạ ảnh thì khả nghịch. Mọi đồng cấu $f \colon I \to A$ là phép nhân với một phần tử của $I^{-1}$, vì $f(\alpha)/\alpha$ như nhau với mọi $\alpha \in I$ khác không. Vậy một cơ sở đối ngẫu (A6, @exr:proj-dual-basis) cho $\alpha_i \in I$ và $\beta_i \in I^{-1}$ với $\sum_i \alpha_i\beta_i = 1$.

::: theorem thm:dede-invertible (Miền Dedekind qua các iđêan khả nghịch)
Một miền nguyên $A$ là một miền Dedekind khi và chỉ khi mọi iđêan phân khác không của $A$ đều khả nghịch.
:::

::: proof
*Từ Dedekind suy ra khả nghịch.* Cho $I \ne 0$ là một iđêan phân. Vì $A$ là vành Noether, $I$ được sinh bởi các phần tử $\alpha_1, \dots, \alpha_n$ nào đó, mà ta lấy khác không. Giả sử iđêan $II^{-1}$ khác $A$. Khi đó nó nằm trong một iđêan tối đại $\mathfrak{m}$, và $\mathfrak{m} \ne 0$ vì $II^{-1} \ne 0$. Vậy $A_{\mathfrak{m}}$ là một DVR theo @prop:dede-local. Sắp các phần tử sinh sao cho $v_{\mathfrak{m}}(\alpha_1)$ là giá trị nhỏ nhất. Khi đó $\alpha_i/\alpha_1 \in A_{\mathfrak{m}}$ với mọi $i$. Với một mẫu số chung, $\alpha_i/\alpha_1 = a_i/s$ với $a_i \in A$ và $s \in A \setminus \mathfrak{m}$. Vậy $(s/\alpha_1)\alpha_i = a_i \in A$ với mọi $i$, tức là $s/\alpha_1 \in I^{-1}$. Do đó $s = \alpha_1 \cdot (s/\alpha_1) \in II^{-1} \subseteq \mathfrak{m}$, mâu thuẫn.

*Từ khả nghịch suy ra Dedekind.* Mọi iđêan khác không đều hữu hạn sinh theo @lem:dede-invertible, nên $A$ là vành Noether.

Cho $\alpha \in K$ nguyên trên $A$. Khi đó $I = A[\alpha]$ là một $A$-môđun hữu hạn sinh, nên nó là một iđêan phân khác không, và $I^2 = I$ vì nó là một vành. Nhân với $I^{-1}$, ta được $I = A$. Vậy $\alpha \in A$, và $A$ đóng nguyên.

Cho $\mathfrak{p}$ là một iđêan nguyên tố khác không và $\mathfrak{m} \supseteq \mathfrak{p}$ là một iđêan tối đại. Khi đó $J = \mathfrak{m}^{-1}\mathfrak{p} \subseteq \mathfrak{m}^{-1}\mathfrak{m} = A$ là một iđêan, và $\mathfrak{p} = \mathfrak{m}J$. Vì $\mathfrak{p}$ là nguyên tố, $\mathfrak{m} \subseteq \mathfrak{p}$ hoặc $J \subseteq \mathfrak{p}$. Trong trường hợp thứ hai, $\mathfrak{m}^{-1}\mathfrak{p} \subseteq \mathfrak{p}$, và nhân với $\mathfrak{p}^{-1}$, ta được $\mathfrak{m}^{-1} \subseteq A$. Khi đó $A = \mathfrak{m}\mathfrak{m}^{-1} \subseteq \mathfrak{m}$, điều này sai. Vậy $\mathfrak{p} = \mathfrak{m}$ là tối đại, và $\dim A \le 1$.
:::

::: lean thm:dede-invertible
:::

Vậy các iđêan phân khác không của một miền Dedekind tạo thành một nhóm abel dưới phép nhân. Trong nhóm này, chứa nghĩa là chia hết: với các iđêan khác không $I \subseteq J$, ta có $I = JC$ với iđêan $C = J^{-1}I \subseteq A$.

## Sự phân tích duy nhất các iđêan

::: theorem thm:dede-factorization (Sự phân tích duy nhất các iđêan)
Cho $A$ là một miền Dedekind.

1. Mọi iđêan khác không của $A$ là một tích $\mathfrak{p}_1 \cdots \mathfrak{p}_r$ các iđêan nguyên tố khác không với $r \ge 0$, và các nhân tử là duy nhất sai khác thứ tự.
2. Mọi iđêan phân khác không là $I = \prod_{\mathfrak{p}} \mathfrak{p}^{n_{\mathfrak{p}}}$ lấy trên các iđêan nguyên tố khác không, với các $n_{\mathfrak{p}} \in \mathbb{Z}$ duy nhất, trong đó chỉ hữu hạn số khác $0$. Ở đây $n_{\mathfrak{p}} = v_{\mathfrak{p}}(I)$, trong đó
$$ v_{\mathfrak{p}}(I) = \min\{v_{\mathfrak{p}}(\alpha) : \alpha \in I, \ \alpha \ne 0\} . $$ {#eq:dede-ideal-valuation}
:::

::: lean thm:dede-factorization
:::

Tích rỗng là $A$. Với một trường, $A$ là iđêan phân khác không duy nhất, và định lý không nói gì thêm.

::: proof
1. *Sự tồn tại.* Giả sử có iđêan khác không nào đó không phải là một tích như vậy. Vì $A$ là vành Noether, trong các iđêan ấy có một iđêan tối đại, là $I$. Vì $A$ là tích rỗng, $I \ne A$, nên $I \subseteq \mathfrak{m}$ với một iđêan tối đại $\mathfrak{m} \ne 0$. Khi đó $I \subseteq \mathfrak{m}^{-1}I \subseteq A$. Nếu $\mathfrak{m}^{-1}I = I$, nhân với $I^{-1}\mathfrak{m}$ ta được $A = \mathfrak{m}$, điều này sai. Vậy $\mathfrak{m}^{-1}I$ lớn hơn $I$, và nó là một tích các iđêan nguyên tố khác không. Khi đó $I = \mathfrak{m} \cdot \mathfrak{m}^{-1}I$ cũng vậy, mâu thuẫn.

   *Tính duy nhất.* Cho $\mathfrak{p}_1 \cdots \mathfrak{p}_r = \mathfrak{q}_1 \cdots \mathfrak{q}_s$. Nếu $r = 0$, tích là $A$, nên $s = 0$. Nếu $r > 0$, tích khác $A$, nên $s > 0$. Khi đó $\mathfrak{p}_1$ chứa $\mathfrak{q}_1 \cdots \mathfrak{q}_s$, nên nó chứa một $\mathfrak{q}_j$ nào đó. Cả hai đều tối đại, nên $\mathfrak{p}_1 = \mathfrak{q}_j$. Nhân với $\mathfrak{p}_1^{-1}$ rồi dùng quy nạp theo $r$.

2. Chọn $a \in A$ khác không với $aI \subseteq A$. Khi đó $I = (aI)(a)^{-1}$ là thương của hai tích các iđêan nguyên tố, theo phần 1. Hai cách viết $I$ như vậy trở thành hai tích bằng nhau trong phần 1 sau khi nhân với một tích chung các iđêan nguyên tố. Vậy các số mũ là duy nhất. Với công thức, địa phương hóa tại $\mathfrak{p}$. Với một iđêan nguyên tố $\mathfrak{q} \ne \mathfrak{p}$, ta có $\mathfrak{q} \not\subseteq \mathfrak{p}$, nên $\mathfrak{q}A_{\mathfrak{p}} = A_{\mathfrak{p}}$. Do đó $IA_{\mathfrak{p}} = (\mathfrak{p}A_{\mathfrak{p}})^{n_{\mathfrak{p}}} = \{\alpha \in K : v_{\mathfrak{p}}(\alpha) \ge n_{\mathfrak{p}}\}$. Các phần tử của $I$ sinh ra $IA_{\mathfrak{p}}$ trên $A_{\mathfrak{p}}$, nên giá trị nhỏ nhất trên $I$ là $n_{\mathfrak{p}}$.
:::

Với một $\alpha \in K$ khác không, ta có $v_{\mathfrak{p}}(\alpha A) = v_{\mathfrak{p}}(\alpha)$, nên $v_{\mathfrak{p}}(\alpha) \ne 0$ chỉ với hữu hạn $\mathfrak{p}$. Các số mũ biến số học của các iđêan thành số học của các số nguyên. Với các iđêan phân khác không $I$ và $J$ và với mọi iđêan nguyên tố khác không $\mathfrak{p}$:
$$ v_{\mathfrak{p}}(IJ) = v_{\mathfrak{p}}(I) + v_{\mathfrak{p}}(J), \quad v_{\mathfrak{p}}(I + J) = \min(v_{\mathfrak{p}}(I), v_{\mathfrak{p}}(J)), \quad v_{\mathfrak{p}}(I \cap J) = \max(v_{\mathfrak{p}}(I), v_{\mathfrak{p}}(J)) . $$ {#eq:dede-exponents}
Ngoài ra $I \subseteq J$ đúng khi và chỉ khi $v_{\mathfrak{p}}(I) \ge v_{\mathfrak{p}}(J)$ với mọi $\mathfrak{p}$, vì cả hai đều nói rằng $IJ^{-1}$ là một iđêan của $A$. Từ đó suy ra các quy tắc cho $I + J$ và $I \cap J$, vì đây là iđêan phân nhỏ nhất chứa cả hai và iđêan phân lớn nhất nằm trong cả hai.

Trong $\mathbb{Z}[\sqrt{-5}]$, định lý này giải thích @eq:dede-six. Iđêan $(6)$ là $P^2QQ'$ theo một cách duy nhất, và @fig:dede-factorization cho thấy hai cách phân tích số $6$ nhóm cùng bốn nhân tử ấy như thế nào.

::: figure fig:dede-factorization {fig=a7-dede-factorization width=0.8}
Hai cây cho $(6)$ trong $\mathbb{Z}[\sqrt{-5}]$. Đi lên từ bốn nhân tử nguyên tố $P, P, Q, Q'$ ở giữa, chúng được nhóm thành $(2) = P^2$ và $(3) = QQ'$. Đi xuống, chúng được nhóm thành $(1 + \sqrt{-5}) = PQ$ và $(1 - \sqrt{-5}) = PQ'$. Cả hai cách nhóm đều kết thúc ở $(6)$.
:::

## Xấp xỉ và hai phần tử sinh

::: proposition prop:dede-crt (Thặng dư cho trước và định giá cho trước)
Cho $A$ là một miền Dedekind và $\mathfrak{p}_1, \dots, \mathfrak{p}_r$ là các iđêan nguyên tố khác không và khác nhau.

1. Với các $a_i \in A$ và các số nguyên $n_i \ge 0$, có $a \in A$ với $a \equiv a_i \pmod{\mathfrak{p}_i^{n_i}}$ với mọi $i$.
2. Cho $I$ là một iđêan phân khác không. Khi đó có $\alpha \in I$ khác không với $v_{\mathfrak{p}_i}(\alpha) = v_{\mathfrak{p}_i}(I)$ với mọi $i$.
:::

::: proof
1. Các $\mathfrak{p}_i$ là các iđêan tối đại khác nhau, nên các lũy thừa $\mathfrak{p}_i^{n_i}$ đôi một nguyên tố cùng nhau (A4, @lem:rcrt-coprime-product). Áp dụng định lý phần dư Trung Hoa (A4, @thm:rcrt-crt).
2. Sau khi nhân $I$ với một phần tử khác không của $A$, ta có thể giả sử $I \subseteq A$. Thêm vào danh sách các iđêan nguyên tố chia hết $I$, và đặt $n_i = v_{\mathfrak{p}_i}(I)$. Nếu danh sách rỗng, thì $I = A$, và $\alpha = 1$ thỏa yêu cầu. Nếu không, chọn $a_i \in \mathfrak{p}_i^{n_i}$ với $a_i \notin \mathfrak{p}_i^{n_i + 1}$. Điều này làm được, vì hai lũy thừa đó khác nhau theo sự phân tích duy nhất. Theo phần 1, có $\alpha \in A$ với $\alpha \equiv a_i \pmod{\mathfrak{p}_i^{n_i + 1}}$ với mọi $i$. Khi đó $\alpha$ nằm trong $\mathfrak{p}_i^{n_i}$ và không nằm trong $\mathfrak{p}_i^{n_i + 1}$, nên $\alpha \ne 0$ và $v_{\mathfrak{p}_i}(\alpha) = n_i$. Tại mọi iđêan nguyên tố khác, $v_{\mathfrak{p}}(\alpha) \ge 0 = v_{\mathfrak{p}}(I)$. Vậy $\alpha A \subseteq I$.
:::

::: lean prop:dede-crt
:::

::: proposition prop:dede-two-generators (Hai phần tử sinh)
Cho $A$ là một miền Dedekind, $I$ là một iđêan phân khác không và $\alpha \in I$ khác không. Khi đó có $\beta \in I$ với $I = \alpha A + \beta A$.
:::

::: proof
Chỉ có hữu hạn iđêan nguyên tố $\mathfrak{p}$ với $v_{\mathfrak{p}}(\alpha) \ne v_{\mathfrak{p}}(I)$. Theo @prop:dede-crt, có $\beta \in I$ với $v_{\mathfrak{p}}(\beta) = v_{\mathfrak{p}}(I)$ tại mỗi iđêan đó. Theo @eq:dede-exponents, $v_{\mathfrak{p}}(\alpha A + \beta A) = \min(v_{\mathfrak{p}}(\alpha), v_{\mathfrak{p}}(\beta)) = v_{\mathfrak{p}}(I)$ tại mọi iđêan nguyên tố khác không $\mathfrak{p}$. Vậy hai iđêan bằng nhau.
:::

::: lean prop:dede-two-generators
:::

Phần tử sinh thứ nhất được chọn tự do. Trong @fig:dede-two-generators, nó là $3 \in Q$.

::: figure fig:dede-two-generators {fig=a7-dede-two-generators width=0.62}
Iđêan $Q = (3, 1 + \sqrt{-5})$ dưới dạng một dàn các điểm tô đặc, với hai phần tử sinh được đánh dấu bằng mũi tên. Các bội của $3$ trong vành được khoanh tròn. Chúng tạo thành dàn $3\mathbb{Z}[\sqrt{-5}]$, có chỉ số $3$ trong $Q$, và phần tử sinh thứ hai nằm ngoài dàn này.
:::

## Iđêan dưới dạng dàn

Cho $d$ là một số nguyên không phải là số chính phương. Một iđêan khác không của $\mathbb{Z}[\sqrt d]$ là một dàn con của $\mathbb{Z} \oplus \mathbb{Z}\sqrt d$ có chỉ số hữu hạn. Theo A4, @prop:snf-sublattice-count, sau khi đổi chỗ hai tọa độ, nó có đúng một cơ sở $a$, $b + c\sqrt d$ với $a, c > 0$ và $0 \le b < a$, và chỉ số của nó là $ac$. Ta gọi đó là dạng Hermite $[a, b, c]$. Chẳng hạn, $P = [2, 1, 1]$, $Q = [3, 1, 1]$, $Q' = [3, 2, 1]$ và $(2) = [2, 0, 2]$. Bốn tích của các phần tử cơ sở sinh ra tích của hai iđêan trên $\mathbb{Z}$, nên máy tính có thể kiểm tra $P^2 = (2)$ bằng các phép biến đổi hàng.

::: algorithm alg:dede-lattice (Tích các iđêan của $\mathbb{Z}[\sqrt d]$)
Đầu vào: các iđêan khác không $I$ và $J$ ở dạng Hermite. Đầu ra: dạng Hermite của $IJ$.

```go file=examples/A7/dedekind/dedekind.go region=product
w := []Elem{ // the products of the basis elements
    {i.A * j.A, 0},
    {i.A * j.B, i.A * j.C},
    {j.A * i.B, j.A * i.C},
    {i.B*j.B + d*i.C*j.C, i.B*j.C + i.C*j.B},
}
return hermite(w, d) // row operations give the Hermite form
```
:::

::: check chk:dede-fractional
1. Tìm $Q^{-1}$ trong $\mathbb{Z}[\sqrt{-5}]$ dưới dạng một bội của một iđêan.
2. Trong $\mathbb{Z}$, viết iđêan phân $\tfrac{12}{5}\mathbb{Z}$ thành một tích các lũy thừa của các iđêan nguyên tố.
3. Trong miền nguyên $k[x, y]$, tìm $I^{-1}$ với $I = (x, y)$. Iđêan $I$ có khả nghịch không?
:::
