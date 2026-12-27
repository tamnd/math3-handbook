---
title: "Các trường và các thứ tự bão hòa"
source: content/F8-model-theory/07-types-saturation/08-mtyp-examples.md
source_hash: "d6ecbda2"
translator: agent
reviewed_by: ""
---

Bây giờ ta xác định xem các ví dụ xuyên suốt có bão hòa không. Với các trường đóng đại số, câu trả lời nằm ở bậc siêu việt. Đường thẳng thực và trường số thực không bão hòa, và các phần tử vô cùng bé cho thấy lý do.

## Các trường đóng đại số

::: proposition prop:mtyp-acf-saturated (Các trường đóng đại số bão hòa)
Cho $K$ là một trường đóng đại số có trường nguyên tố $F$, và $B$ là một cơ sở siêu việt của $K$ trên $F$. Khi đó $\lvert K \rvert = \max(\aleph_0, \lvert B \rvert)$, và $K$ là bão hòa khi và chỉ khi $B$ vô hạn. Nói riêng, mỗi trường đóng đại số không đếm được là bão hòa.
:::

::: proof
*Cỡ của trường.* Trường $F(B)$ gồm các thương của những đa thức trên $F$ theo hữu hạn phần tử của $B$, nên $\lvert F(B) \rvert \leq \max(\aleph_0, \lvert B \rvert)$. Mỗi phần tử của $K$ là một nghiệm của một đa thức khác không trên $F(B)$, và mỗi đa thức như vậy có hữu hạn nghiệm. Vậy $\lvert K \rvert \leq \max(\aleph_0, \lvert B \rvert)$. Ngược lại, $B \subseteq K$, và $K$ vô hạn, vì một trường hữu hạn $\{c_1, \dots, c_m\}$ không chứa nghiệm nào của $(x - c_1) \cdots (x - c_m) + 1$.

*Trường hợp $B$ hữu hạn.* Khi đó $K$ đếm được, và $B$ là một tập tham số hữu hạn. Kiểu tổng quát trên $B$, ứng với iđêan $(0)$ của $F(B)[x]$, không được thực hiện, vì $K$ đại số trên $F(B)$. Vậy $K$ không bão hòa.

*Trường hợp $B$ vô hạn.* Khi đó $\lvert B \rvert = \lvert K \rvert$. Cho $A \subseteq K$ với $\lvert A \rvert < \lvert K \rvert$, gọi $k$ là trường con sinh bởi $A$, và cho $p \in S_1(A)$. Mỗi phần tử của $k$ định nghĩa được trên $A$, nên $p$ mở rộng được thành đúng một kiểu trên $k$, và chỉ cần thực hiện kiểu này. Theo @prop:mtyp-prime-ideals, iđêan của kiểu này là $(f)$ với $f$ bất khả quy, hoặc là $(0)$. Trong trường hợp thứ nhất, một nghiệm của $f$ trong $K$ thực hiện kiểu ấy. Trong trường hợp thứ hai, ta cần một phần tử của $K$ siêu việt trên $k$. Lấy $S \subseteq A$ là một cơ sở siêu việt của $k$ trên $F$ (@thm:aclo-degree-invariant). Khi đó $\lvert S \rvert < \lvert B \rvert$: nếu $A$ hữu hạn thì $S$ hữu hạn, còn nếu $A$ vô hạn thì $\lvert S \rvert \leq \lvert A \rvert < \lvert K \rvert$. Nếu $K$ đại số trên $k$, thì $K$ sẽ đại số trên $F(S)$. Khi đó $S$ sẽ là một cơ sở siêu việt của $K$ trên $F$, có cùng cỡ với $B$ theo @thm:aclo-degree-invariant, mâu thuẫn.
:::

Vậy $\mathbb{C}$ là bão hòa. Theo @thm:mtyp-saturated-unique, sai khác một đẳng cấu, đó là mô hình bão hòa duy nhất của $\operatorname{ACF}_0$ có cỡ $2^{\aleph_0}$. Trường $\overline{\mathbb{Q}}$ không bão hòa, còn một bao đóng đại số của $\mathbb{Q}(t_1, t_2, \dots)$, với các phần tử siêu việt độc lập $t_i$, là mô hình bão hòa đếm được của $\operatorname{ACF}_0$. Bài tập 13 chỉ ra rằng $\overline{\mathbb{Q}}$ là thuần nhất, nên trường này không phổ dụng theo @thm:mtyp-homogeneous-universal.

## Đường thẳng thực và trường số thực

::: proposition prop:mtyp-real-not-saturated (Các số thực không bão hòa)

1. Thứ tự $(\mathbb{R}, <)$ là $\aleph_0$-bão hòa và không phải là $\aleph_1$-bão hòa, nên không bão hòa.
2. Trường sắp thứ tự $\mathbb{R}$ không phải là $\aleph_0$-bão hòa.
:::

::: proof
1. Cho $A \subseteq \mathbb{R}$ là một tập hữu hạn. Theo @prop:mtyp-cuts, mỗi kiểu trên $A$ là kiểu của một phần tử của $A$ hoặc là một lát cắt của $A$. Một lát cắt của một tập hữu hạn được thực hiện: giữa hai điểm kề nhau của $A$ nhờ tính trù mật, và ở ngoài hai đầu của $A$ vì $\mathbb{R}$ không có điểm đầu mút. Bây giờ đặt $A = \{0\} \cup \{1/n : n \geq 1\}$, một tập đếm được. Tập $\{0 < x\} \cup \{x < 1/n : n \geq 1\}$ là một kiểu bộ phận trên $A$, nhưng không số thực nào thỏa mãn tập này. Theo @lem:mtyp-one-variable, $\mathbb{R}$ không phải là $\aleph_1$-bão hòa. Vì $\lvert \mathbb{R} \rvert > \aleph_0$, thứ tự này không bão hòa.

2. Tập $\Pi$ của Mục 7.1 là một kiểu bộ phận trên tập rỗng, và không số thực nào thỏa mãn tập này.
:::

Trường sắp thứ tự $\mathbb{R}$ là một mô hình của $\operatorname{RCF}$, và trường này có những mở rộng sơ cấp thực hiện $\Pi$ và kiểu tiếp theo đây.

::: example ex:mtyp-infinitesimal (Một số vô cùng bé trên trường số thực)
Bây giờ ta lấy tập $\Sigma_0$ của Mục 7.1 trên $\mathbb{R}$: đặt $\Sigma_0(x) = \{0 < x\} \cup \{x < r : r \in \mathbb{R}, r > 0\}$ trong trường sắp thứ tự $\mathbb{R}$. Đây là một kiểu bộ phận. Ta chỉ ra rằng $\Sigma_0$ là tập con của đúng một kiểu đầy đủ $0^+$. Cho $\varphi(x)$ là một công thức trên $\mathbb{R}$. Theo @cor:rcfm-line, $\varphi(\mathbb{R})$ là một hợp hữu hạn của các điểm và các khoảng. Vậy với một số thực $\delta > 0$ nào đó, khoảng $(0, \delta)$ là tập con của $\varphi(\mathbb{R})$ hoặc rời với $\varphi(\mathbb{R})$. Trong trường hợp thứ nhất, mỗi kiểu đầy đủ chứa $\Sigma_0$ thì chứa $0 < x < \delta$, và do đó chứa $\varphi$; trong trường hợp thứ hai, kiểu ấy chứa $\neg \varphi$.

Với một đa thức khác không $f = a_k x^k + a_{k+1} x^{k+1} + \dots$ trên $\mathbb{R}$ với $a_k \neq 0$, công thức $0 < f(x)$ thuộc $0^+$ khi và chỉ khi $a_k > 0$. Thật vậy, $f(x) = x^k (a_k + x g(x))$, và $a_k + x g(x)$ có cùng dấu với $a_k$ trên một khoảng $(0, \delta)$ nào đó. Vậy với một phần tử $\varepsilon$ thực hiện $0^+$, dấu của $f(\varepsilon)$ là dấu của hệ số khác không thấp nhất.
:::

::: check chk:mtyp-examples

1. Bao đóng đại số của $\mathbb{F}_p(t)$ có bão hòa không? Bao đóng đại số của $\mathbb{F}_p(t_1, t_2, \dots)$ có bão hòa không?
2. Nêu một kiểu bộ phận trên một tập đếm được mà $(\mathbb{R}, <)$ bỏ qua và không mô tả một phần tử vô cùng bé.
3. Với một phần tử $\varepsilon$ thực hiện $0^+$, số nào lớn hơn: $\varepsilon^2$ hay $\varepsilon^3$?
:::
