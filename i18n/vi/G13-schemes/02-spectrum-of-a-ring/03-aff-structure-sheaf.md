---
title: "Bó cấu trúc"
source: content/G13-schemes/02-spectrum-of-a-ring/03-aff-structure-sheaf.md
source_hash: "6b75ba0c"
translator: agent
reviewed_by: ""
---

## Các hàm trên một tập mở cơ bản

Trên $D(f)$ phần tử $f$ không có không điểm, nên một vành các hàm tốt trên $D(f)$ phải chứa $1/f$. Ứng viên nhỏ nhất là $A_f$, vành các phân thức $a/f^n$ (@def:lclz-away). Nhưng cùng một tập mở có thể là $D(f)$ với nhiều $f$.

::: example ex:aff-half-quarter (Hai tên gọi cho một vành)
Trong $\operatorname{Spec}\mathbb{Z}$ ta có $D(2) = D(4)$, tập mọi điểm trừ $(2)$. Với $f = 2$ các hàm là các phân số $a/2^n$, và với $f = 4$ chúng là các phân số $a/4^n$. Hàm $1/2$ thuộc loại thứ nhất là $2/4$ trong loại thứ hai, và nói chung $a/2^n = 2^n a/4^n$. Vậy cả hai vành là cùng một vành con $\mathbb{Z}[1/2]$ của $\mathbb{Q}$, và hàm $1/2 = 2/4$ trên $D(2)$ có giá trị $1/2 = 2 \in \mathbb{F}_3$ tại $(3)$.
:::

Với một vành tổng quát, không có trường nào chứa mọi phân thức, nên ta phải so sánh $A_f$ và $A_g$ bằng một đồng cấu.

::: lemma lem:aff-basic-inclusion (Bao hàm giữa các tập mở cơ bản)
Cho $f, g \in A$. Các điều sau tương đương.

1. Ta có $D(f) \subseteq D(g)$.
2. Ta có $f^n = bg$ với $n \ge 1$ và $b \in A$ nào đó.
3. Ảnh của $g$ trong $A_f$ là một phần tử khả nghịch.
:::

::: proof
Sự tương đương của 1 và 2 là @exr:prsp-basic-open. Nếu $f^n = bg$ thì $g \cdot b/f^n = 1$ trong $A_f$. Ngược lại, cho $g \cdot b/f^m = 1$ trong $A_f$. Khi đó $f^r(gb - f^m) = 0$ trong $A$ với một $r \ge 0$ nào đó, nên $f^{r + m} = f^r b \cdot g$. Nhân với $f$ nếu $r + m = 0$. Đây là điều kiện 2.
:::

::: lean lem:aff-basic-inclusion
:::

Vậy một hàm có nghịch đảo trên $D(f)$ khi và chỉ khi nó không có không điểm nào ở đó. Điều này gợi ý một định nghĩa hoàn toàn không dùng chữ $f$. Với một tập mở cơ bản $U$, gọi
$$ S(U) = \{ g \in A : U \subseteq D(g) \} $$
là tập các phần tử không có không điểm trên $U$. Nó chứa $1$, và nó đóng với phép nhân, vì $D(gh) = D(g) \cap D(h)$. Với $U' \subseteq U$ ta có $S(U) \subseteq S(U')$. Với một $A$-môđun $M$, ta đặt
$$ \mathcal{O}(U) = S(U)^{-1}A , \qquad M(U) = S(U)^{-1}M . $$ {#eq:aff-values}
Với $U' \subseteq U$, một phân thức $m/g$ với $g \in S(U)$ cũng là một phân thức với $g \in S(U')$. Điều này cho các ánh xạ thu hẹp, và hợp thành của hai thu hẹp là một thu hẹp. Trong định nghĩa này không có sự lựa chọn nào.

::: lemma lem:aff-canonical (Các giá trị là các vành phân thức) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $U = D(f)$. Khi đó $a/f^n \mapsto a/f^n$ là một đẳng cấu vành $A_f \to \mathcal{O}(U)$, và $m/f^n \mapsto m/f^n$ là một đẳng cấu nhóm $M_f \to M(U)$ với mỗi $A$-môđun $M$. Vậy nếu $D(f) = D(g)$ thì có một đẳng cấu $A_f \to A_g$. Đó là đẳng cấu duy nhất tương thích với các đồng cấu từ $A$.
:::

::: proof
Các lũy thừa của $f$ nằm trong $S(U)$, nên ánh xạ $M_f \to M(U)$ được xác định, và với $M = A$ nó là một đồng cấu vành. Cho $g \in S(U)$. Theo @lem:aff-basic-inclusion có $n$ và $b$ với $f^n = bg$. Nếu $m/f^r = 0$ trong $M(U)$ thì $gm = 0$ với một $g \in S(U)$ nào đó. Vậy $f^n m = bgm = 0$, và $m/f^r = 0$ trong $M_f$. Do đó ánh xạ là đơn ánh. Một phân thức $m/g$ trong $M(U)$ bằng $bm/bg = bm/f^n$, nên ánh xạ là toàn ánh.

Nếu $D(f) = D(g) = U$ thì cả $A_f$ và $A_g$ đều đẳng cấu với $\mathcal{O}(U)$. Trong $A_g$ ảnh của $f$ là một phần tử khả nghịch, nên theo @thm:lclz-universal chỉ có một đồng cấu $A_f \to A_g$ tương thích với các đồng cấu từ $A$.
:::

Từ đây ta viết $A_f$ cho $\mathcal{O}(D(f))$. Nếu $f$ lũy linh thì $D(f) = \varnothing$ và $A_f = 0$, đúng như một bó đòi hỏi. Với $D(1) = \operatorname{Spec} A$ ta được chính $A$.

::: example ex:aff-circle (Một hàm với hai công thức)
Cho $k$ là một trường và $A = k[x, y]/(x^2 + y^2 - 1)$, vành của đường tròn. Trong $A$ ta có
$$ x^2 = (1 - y)(1 + y) . $$ {#eq:aff-circle}
Phần tử $1 - y$ bằng không ở đâu? Một iđêan nguyên tố chứa $1 - y$ thì chứa $x^2$, nên nó chứa $x$. Vì $A/(x, 1 - y) = k$, chỉ có một iđêan nguyên tố như vậy, đó là điểm $q = (0, 1)$. Vậy $D(1 - y)$ là đường tròn bỏ đi $q$. Trên tập này ta có hàm $s = x/(1 - y)$. Trên tập nhỏ hơn $D(x)$ ta cũng có $(1 + y)/x$, và theo @eq:aff-circle hai hàm bằng nhau ở đó:
$$ \frac{x}{1 - y} = \frac{1 + y}{x} \in A_{x(1 - y)} . $$
Công thức thứ hai dường như có một cực điểm tại điểm $(0, -1)$. Nhưng ở đó $1 - y$ có giá trị $2$. Nếu $1 + 1 \ne 0$ trong $k$ thì công thức thứ nhất cho thấy $s$ xác định tại $(0, -1)$ và có giá trị $0$.
:::

## Các phân thức trùng nhau thì dán được

Ta đến với định lý chính của mục này. Trước hết là một trường hợp với các số. Các số nguyên $6$, $10$ và $15$ không có ước nguyên tố chung nào, nên các tập $D(6)$, $D(10)$ và $D(15)$ phủ $\operatorname{Spec}\mathbb{Z}$. Hệ thức
$$ 1 = 6 + 10 - 15 $$ {#eq:aff-partition}
làm cho phủ này điều mà một [[partition-of-unity|phân hoạch đơn vị]] làm trên một đa tạp. Nó viết hàm $1$ thành tổng của ba hàm, mỗi hàm bằng không bên ngoài một trong các tập đó (@fig:aff-basis). Bây giờ cho các phân số $a_1/6$, $a_2/10$ và $a_3/15$ bằng nhau xem như các số hữu tỉ. Nếu $b$ là giá trị chung thì $a_1 = 6b$, $a_2 = 10b$ và $a_3 = 15b$, nên
$$ a_1 + a_2 - a_3 = (6 + 10 - 15) b = b . $$
Vậy $b$ là một số nguyên, và hệ thức tính được nó từ các tử số. Với $42/6$, $70/10$ và $105/15$, hệ thức cho $b = 42 + 70 - 105 = 7$.

::: figure fig:aff-basis {fig=g13-aff-basis width=0.95}
Một phân hoạch đơn vị trên $\operatorname{Spec}\mathbb{Z}$. Mỗi hàng cho thấy các giá trị của một hạng tử của $1 = 6 + 10 - 15$ tại các số nguyên tố đầu tiên. Một hạng tử bằng không tại các số nguyên tố nằm ngoài tập mở cơ bản của nó. Tại mỗi số nguyên tố có ít nhất một hạng tử khác không, và các giá trị trong một cột có tổng bằng $1$.
:::

::: theorem thm:aff-exact (Các phân thức trùng nhau trên các phần giao thì dán được) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $A$ là một vành, cho $f_1, \dots, f_n \in A$ sinh ra iđêan đơn vị, và cho $M$ là một $A$-môđun. Khi đó dãy
$$ 0 \to M \xrightarrow{\ \alpha\ } \prod_{i = 1}^n M_{f_i} \xrightarrow{\ \beta\ } \prod_{i, j = 1}^n M_{f_i f_j} $$ {#eq:aff-exact}
là khớp. Ở đây $\alpha(m) = (m/1)_i$, và $\beta$ gửi $(m_i)_i$ đến họ các hiệu $m_i - m_j$ trong $M_{f_i f_j}$.
:::

::: proof
*Các lũy thừa.* Với mỗi $N \ge 1$, các lũy thừa $f_1^N, \dots, f_n^N$ cũng sinh ra iđêan đơn vị. Nếu không thì có một iđêan tối đại chứa mọi $f_i^N$. Iđêan này nguyên tố, nên nó chứa mọi $f_i$, và điều đó không thể xảy ra. Vậy ta có một hệ thức
$$ 1 = c_1 f_1^N + \dots + c_n f_n^N , \qquad c_i \in A . $$ {#eq:aff-relation}

*Tính đơn ánh.* Cho $m \in M$ với $m/1 = 0$ trong $M_{f_i}$ với mọi $i$. Với mỗi $i$ có một số mũ $N_i$ sao cho $f_i^{N_i} m = 0$. Lấy $N \ge 1$ không nhỏ hơn mọi $N_i$. Khi đó @eq:aff-relation cho $m = \sum_i c_i f_i^N m = 0$.

*Hợp thành bằng không.* Các ảnh của $m/1$ trong $M_{f_i f_j}$, từ $M_{f_i}$ và từ $M_{f_j}$, đều là $m/1$.

*Dán.* Cho $(m_i)_i$ nằm trong hạt nhân của $\beta$. Ta viết $m_i = a_i/f_i^r$ với $a_i \in M$ và với cùng một số mũ $r \ge 1$ cho mọi $i$. Điều này làm được, vì $a/f^s = f^{r - s}a/f^r$ với $r \ge s$. Đẳng thức $a_i/f_i^r = a_j/f_j^r$ trong $M_{f_i f_j}$ nói rằng một lũy thừa của $f_i f_j$ triệt tiêu $f_j^r a_i - f_i^r a_j$. Chỉ có hữu hạn cặp, nên một số mũ $N$ dùng được cho tất cả các cặp:
$$ (f_i f_j)^N (f_j^r a_i - f_i^r a_j) = 0 \quad \text{với mọi } i, j . $$ {#eq:aff-agree}
Đặt $g_i = f_i^{N + r}$ và $b_i = f_i^N a_i$. Khi đó $m_i = b_i/g_i$, và @eq:aff-agree nói rằng
$$ g_j b_i = g_i b_j \quad \text{với mọi } i, j . $$
Lấy một hệ thức $1 = \sum_j c_j g_j$ từ @eq:aff-relation, và đặt
$$ m = \sum_j c_j b_j . $$ {#eq:aff-glued}
Với mỗi $i$ ta được $g_i m = \sum_j c_j g_i b_j = \sum_j c_j g_j b_i = b_i$. Vậy $m/1 = b_i/g_i = m_i$ trong $M_{f_i}$, và $\alpha(m) = (m_i)_i$.
:::

Chứng minh này dùng ba lần việc chỉ có hữu hạn $f_i$. Số mũ $N$ của phần đầu và các số mũ chung của phần cuối cần đến điều đó, và tổng trong @eq:aff-glued phải là hữu hạn. Trong @exr:aff-infinite-cover bạn chứng minh định lý cho các họ vô hạn.

## Bó

::: theorem thm:aff-structure-sheaf (Bó cấu trúc của một phổ) {lean="none: thư viện này chưa phát biểu các lát cắt trên các tập mở cơ sở"}
Cho $A$ là một vành và $X = \operatorname{Spec} A$.

1. Có một bó vành $\mathcal{O}_X$ trên $X$ với $\mathcal{O}_X(D(f)) = A_f$ với mọi $f \in A$, và với các ánh xạ thu hẹp giữa các vành này tương thích với các đồng cấu từ $A$. Bó này là duy nhất sai khác một đẳng cấu duy nhất. Nói riêng, $\Gamma(X, \mathcal{O}_X) = A$.
2. Cho $x \in X$ là điểm ứng với iđêan nguyên tố $\mathfrak{p}$. Thớ $\mathcal{O}_{X,x}$ của bó này là $A_{\mathfrak{p}}$. Vậy $(X, \mathcal{O}_X)$ là một không gian vành địa phương, và các trường thặng dư cùng các giá trị của nó là các trường và các giá trị trong @def:aff-residue-field.
:::

::: proof
1. Các tập mở cơ bản tạo thành một cơ sở $\mathcal{B}$ đóng với các giao hữu hạn. Trên $\mathcal{B}$ ta có các vành $\mathcal{O}(U)$ của @eq:aff-values cùng với các ánh xạ thu hẹp của chúng. Theo @thm:lrs-basis, chỉ cần chứng tỏ rằng đây là một bó vành trên $\mathcal{B}$ theo nghĩa của @def:lrs-basis-sheaf.

*Rút về các phủ hữu hạn.* Mỗi $D(f)$ là tựa compact. Vậy mỗi phủ của một phần tử của $\mathcal{B}$ bằng các phần tử của $\mathcal{B}$ có một phủ con hữu hạn, và theo @prop:lrs-finite-covers ta chỉ cần kiểm tra các phủ hữu hạn.

*Các phủ hữu hạn.* Cho $D(f) = D(f_1) \cup \dots \cup D(f_n)$. Một iđêan nguyên tố chứa mọi $f_i$ thì chứa $f$. Vậy $f$ nằm trong căn của $(f_1, \dots, f_n)$ (@cor:prsp-radical-primes), và ta có $f^r = \sum_i d_i f_i$ với $r \ge 1$ và $d_i \in A$. Trong $A_f$ điều này cho $1 = \sum_i (d_i/f^r) f_i$, nên các ảnh của các $f_i$ sinh ra iđêan đơn vị của $A_f$. Ta áp dụng @thm:aff-exact cho vành $A_f$, cho $A_f$ như một môđun trên chính nó và cho các ảnh này. Địa phương hóa của $A_f$ tại $f_i$ là $A_{f f_i}$, và đó là $\mathcal{O}(D(f f_i)) = \mathcal{O}(D(f_i))$ vì $D(f_i) \subseteq D(f)$. Tương tự, địa phương hóa tại $f_i f_j$ là $\mathcal{O}(D(f_i) \cap D(f_j))$. Các phép đồng nhất hóa này tương thích với các đồng cấu từ $A$, nên các ánh xạ trong dãy đến từ các ánh xạ thu hẹp. Vậy dãy khớp @eq:aff-exact nói điều sau: một họ các hàm $s_i \in \mathcal{O}(D(f_i))$ có các thu hẹp lên các phần giao bằng nhau thì đến từ đúng một hàm trong $\mathcal{O}(D(f))$. Đây là điều kiện của một bó trên $\mathcal{B}$. Trường hợp $n = 0$ là phủ rỗng của $D(f) = \varnothing$, khi đó $f$ lũy linh và $A_f = 0$ có một phần tử.

2. Theo @thm:lrs-basis, thớ tại $x$ là đối giới hạn của các vành $A_f$ với $f \notin \mathfrak{p}$. Mỗi $f$ như vậy là một phần tử khả nghịch trong $A_{\mathfrak{p}}$, nên có các đồng cấu $A_f \to A_{\mathfrak{p}}$ tương thích với các thu hẹp, và chúng cho một đồng cấu $\mathcal{O}_{X,x} \to A_{\mathfrak{p}}$. Nó là toàn ánh, vì $a/s$ với $s \notin \mathfrak{p}$ đến từ $A_s$. Nó là đơn ánh: nếu $a/f^n$ được gửi đến $0$ thì $sa = 0$ với một $s \notin \mathfrak{p}$ nào đó. Vậy $a/f^n$ là $0$ trong $A_{sf}$, và $D(sf)$ chứa $x$. Do đó mầm tại $x$ là $0$.

Vành $A_{\mathfrak{p}}$ là vành địa phương với iđêan tối đại $\mathfrak{p}A_{\mathfrak{p}}$ (@prop:lclz-local). Trường thặng dư của nó là $\kappa(x)$, và lớp của mầm của $f \in A$ trong đó là $f(x)$.
:::

Cùng chứng minh đó dùng được cho một môđun. Khi thay $\mathcal{O}(U)$ bằng $M(U)$, nó cho một bó nhóm abel trên $X$ với các giá trị $M_f$ trên các tập $D(f)$ và với các thớ $M_{\mathfrak{p}}$ tại các điểm. Với vành của một đa tạp afin, đẳng thức $\Gamma(X, \mathcal{O}_X) = A$ là @thm:mrat-affine-regular của G7: một hàm chính quy tại mọi điểm là một đa thức.

::: definition def:aff-affine-scheme (Bó cấu trúc và lược đồ afin)
Bó $\mathcal{O}_X$ của @thm:aff-structure-sheaf là **bó cấu trúc của một phổ** $X = \operatorname{Spec} A$. Từ đây $\operatorname{Spec} A$ có nghĩa là không gian vành địa phương $(\operatorname{Spec} A, \mathcal{O}_{\operatorname{Spec} A})$. Một **lược đồ afin** là một không gian vành địa phương đẳng cấu với $\operatorname{Spec} A$ với một vành $A$ nào đó. Một *cấu xạ giữa các lược đồ afin* là một cấu xạ giữa các không gian vành địa phương.
:::

::: lean def:aff-affine-scheme
:::

Với vành không, ta được không gian rỗng, và vành các hàm duy nhất của không gian này là vành không. Vậy không gian rỗng với vành này là một lược đồ afin, $\operatorname{Spec} 0 = \varnothing$. Một trường $k$ cho một điểm với vành $k$. Các trường đẳng cấu cho các lược đồ đẳng cấu, nhưng $\operatorname{Spec}\mathbb{Q}$ và $\operatorname{Spec}\mathbb{R}$ khác nhau, dù mỗi không gian chỉ là một điểm.

::: proposition prop:aff-basic-affine (Các tập mở cơ bản là afin)
Cho $X = \operatorname{Spec} A$ và $f \in A$. Không gian con mở $(D(f), \mathcal{O}_X|_{D(f)})$ đẳng cấu với $\operatorname{Spec} A_f$.
:::

::: proof
Phép lấy iđêan co theo $A \to A_f$ là một song ánh từ $\operatorname{Spec} A_f$ đến tập các iđêan nguyên tố không chứa $f$ (@thm:lclz-prime-correspondence), tức là $D(f)$. Nó liên tục (@prop:prsp-functorial). Tập mở cơ bản của $a/f^n$ trong $\operatorname{Spec} A_f$ là tập mở cơ bản của $a/1$, vì $f$ là một phần tử khả nghịch. Ảnh của tập này là $D(a) \cap D(f) = D(af)$, một tập mở. Vậy song ánh này là một phép đồng phôi.

Các tập $D(g)$ với $D(g) \subseteq D(f)$ tạo thành một cơ sở của $D(f)$ đóng với các giao. Trên cơ sở này hai bó có các giá trị $\mathcal{O}_X(D(g)) = A_g$ và $(A_f)_g = A_{fg}$. Vì $D(fg) = D(g)$, chúng đẳng cấu chính tắc với nhau theo @lem:aff-canonical, và các đẳng cấu đó tương thích với các thu hẹp. Theo @thm:lrs-basis hai bó đẳng cấu với nhau.
:::

::: lean prop:aff-basic-affine
:::

::: pitfall pit:aff-section-formula (Một hàm trên một tập mở không nhất thiết là một phân thức)
Trên $D(f)$ mỗi hàm là một phân thức $a/f^n$. Trên một tập mở $U$ khác, một hàm là một họ phân thức trên một phủ của $U$ bằng các tập mở cơ bản, bằng nhau trên các phần giao. Vậy hãy tìm một phủ trước, rồi mới mô tả $\mathcal{O}_X(U)$ bằng các phân thức. Trong @prop:aff-punctured có một ví dụ.
:::

::: check chk:aff-structure-sheaf
1. Với những $n$ nào ta có $D(n) = D(12)$ trong $\operatorname{Spec}\mathbb{Z}$? Viết $5/18$ thành một phân số có mẫu số là một lũy thừa của $12$.
2. Tìm các vành $\mathcal{O}_X(D(2))$ và $\mathcal{O}_X(D(3))$ với $X = \operatorname{Spec}\mathbb{Z}/12$. Kiểm tra rằng $\mathbb{Z}/12$ là tích của chúng.
3. Các phân số $a_1/4$ và $a_2/9$ bằng nhau xem như các số hữu tỉ. Tìm một công thức cho số nguyên mà cả hai cùng biểu diễn.
4. Trong chứng minh của @thm:aff-exact, phần nào không còn đúng với $f_1 = 2$ trong $\mathbb{Z}$ và $n = 1$?
:::
