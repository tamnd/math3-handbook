---
title: "Vành Artin"
source: content/A7-commutative-algebra/03-noetherian-artinian/04-nart-artinian.md
source_hash: "feb980d3"
translator: agent
reviewed_by: ""
---

A4 đã gặp những vành Artin đầu tiên: các vành hữu hạn, và các đại số hữu hạn chiều trên một trường, như $k[x]/(f)$ (A4, @prop:noeth-artinian-examples). A4 cũng chứng minh rằng một miền nguyên Artin là một trường (A4, @prop:noeth-artinian-domain). Mục này chứng minh rằng phổ của một vành Artin là một tập hữu hạn gồm các điểm đóng.

::: proposition prop:nart-primes-maximal (Các iđêan nguyên tố đều tối đại)
Trong một vành Artin, mọi iđêan nguyên tố đều tối đại. Vậy một vành Artin khác không có số chiều $0$.
:::

::: proof
Cho $\mathfrak{p}$ là một iđêan nguyên tố của vành Artin $A$. Các iđêan của $A/\mathfrak{p}$ tương ứng với các iđêan của $A$ chứa $\mathfrak{p}$, nên các xích giảm trong $A/\mathfrak{p}$ đều dừng. Do đó $A/\mathfrak{p}$ là một miền nguyên Artin, nên là một trường theo A4, @prop:noeth-artinian-domain, và $\mathfrak{p}$ là tối đại. Một xích iđêan nguyên tố $\mathfrak{p}_0 \subsetneq \mathfrak{p}_1$ sẽ làm cho $\mathfrak{p}_0$ là một iđêan tối đại nằm trong một iđêan thực sự, điều này không thể xảy ra. Vậy $\dim A = 0$ theo @def:prsp-krull-dimension.
:::

::: lean prop:nart-primes-maximal
:::

@exr:nart-primes-maximal cho một chứng minh trực tiếp, từ xích $(x) \supseteq (x^2) \supseteq \cdots$ trong $A/\mathfrak{p}$.

::: proposition prop:nart-finite-maximal (Hữu hạn iđêan tối đại)
Một vành Artin chỉ có hữu hạn iđêan tối đại.
:::

::: proof
Xét tập mọi giao hữu hạn $\mathfrak{m}_1 \cap \dots \cap \mathfrak{m}_n$ của các iđêan tối đại của $A$. Theo điều kiện tối tiểu, tập này có một phần tử tối tiểu $\mathfrak{m}_1 \cap \dots \cap \mathfrak{m}_n$. Với mọi iđêan tối đại $\mathfrak{m}$, giao $\mathfrak{m} \cap \mathfrak{m}_1 \cap \dots \cap \mathfrak{m}_n$ thuộc tập này và không nhỏ hơn thực sự, nên nó bằng $\mathfrak{m}_1 \cap \dots \cap \mathfrak{m}_n$. Khi đó $\mathfrak{m} \supseteq \mathfrak{m}_1 \cap \dots \cap \mathfrak{m}_n \supseteq \mathfrak{m}_1 \mathfrak{m}_2 \cdots \mathfrak{m}_n$. Vì $\mathfrak{m}$ là nguyên tố, nó chứa một $\mathfrak{m}_i$ nào đó, và khi đó $\mathfrak{m} = \mathfrak{m}_i$.
:::

::: lean prop:nart-finite-maximal
:::

Vì mọi iđêan nguyên tố đều tối đại, căn Jacobson của một vành Artin, tức là giao của các iđêan tối đại, là giao của mọi iđêan nguyên tố. Theo @thm:prsp-nilradical, nó là căn lũy linh. A6 đã chứng minh rằng nó lũy linh (A6, @thm:jrad-artinian-nilpotent). Ta ghi lại ba sự kiện này.

::: corollary cor:nart-artinian-radical (Căn của một vành Artin)
Cho $A$ là một vành Artin với các iđêan tối đại $\mathfrak{m}_1, \dots, \mathfrak{m}_r$. Khi đó
$$ \operatorname{nil}(A) = \mathfrak{m}_1 \cap \dots \cap \mathfrak{m}_r , $$ {#eq:nart-radical}
iđêan này lũy linh, và $(\mathfrak{m}_1 \mathfrak{m}_2 \cdots \mathfrak{m}_r)^N = 0$ với một $N \ge 1$ nào đó.
:::

::: proof
Hai khẳng định đầu đã được chứng minh ở trên. Với khẳng định thứ ba, lấy $N$ sao cho $\operatorname{nil}(A)^N = 0$, và dùng $\mathfrak{m}_1 \cdots \mathfrak{m}_r \subseteq \mathfrak{m}_1 \cap \dots \cap \mathfrak{m}_r$.
:::

::: lean cor:nart-artinian-radical
:::

Vậy $\operatorname{Spec} A$ là một tập hữu hạn $\{\mathfrak{m}_1, \dots, \mathfrak{m}_r\}$. Mỗi điểm đều đóng, vì $V(\mathfrak{m}_i) = \{\mathfrak{m}_i\}$ theo @eq:prsp-closure-point. Một tập hữu hạn có mọi điểm đều đóng thì mọi tập con của nó đều đóng, nên tôpô là rời rạc.

::: example ex:nart-spec-eight (Một vành có số chiều $8$ trên $\mathbb{Q}$)
Cho $A = \mathbb{Q}[x]/(f)$ với $f = x^3 (x - 1) (x^2 + 1)^2$, một không gian vectơ trên $\mathbb{Q}$ có số chiều $8$. Các iđêan nguyên tố của $A$ tương ứng với các iđêan nguyên tố của $\mathbb{Q}[x]$ chứa $f$. Đó là $(x)$, $(x - 1)$ và $(x^2 + 1)$, sinh bởi các nhân tử bất khả quy của $f$. Các trường thặng dư là $\mathbb{Q}$, $\mathbb{Q}$ và $\mathbb{Q}(i)$. Căn lũy linh là $(x (x - 1)(x^2 + 1))/(f)$, và lập phương của nó bằng $0$, vì $3$ là số mũ lớn nhất trong $f$.
:::

@fig:nart-spec-artinian vẽ phổ này. Phía trên mỗi điểm có một con số, là độ dài của vành địa phương tại đó, mà @sec:nart-structure và @sec:nart-local sẽ giải thích. Các số mũ $3$, $1$, $2$ của $f$ trở lại thành các độ dài này. Riêng phổ thì không thấy được chúng: phổ vẫn như vậy với $\mathbb{Q}[x]/(x (x - 1)(x^2 + 1))$, một tích của ba trường.

::: figure fig:nart-spec-artinian {fig=a7-nart-spec-artinian width=0.9}
Phổ của $\mathbb{Q}[x]/(x^3 (x - 1)(x^2 + 1)^2)$: ba điểm đóng. Cột chấm phía trên một điểm có số chấm bằng độ dài của vành địa phương tại đó. Chấm lớn hơn tại $(x^2 + 1)$ đánh dấu trường thặng dư $\mathbb{Q}(i)$ bậc $2$.
:::

Riêng số chiều $0$ không làm cho một vành là Artin. Vành $A = k[x_1, x_2, \dots]/(x_1^2, x_2^2, \dots)$ của @sec:nart-opening có một iđêan nguyên tố duy nhất $(x_1, x_2, \dots)$, nên số chiều của nó là $0$. Căn lũy linh của nó không lũy linh (@sec:nart-noetherian), và @cor:nart-artinian-radical một lần nữa cho thấy nó không Artin. Cái nó thiếu là điều kiện Noether.

::: check chk:nart-artinian
1. Tìm các iđêan tối đại và căn lũy linh của $\mathbb{Z}/360$, và $N$ nhỏ nhất sao cho $\operatorname{nil}^N = 0$.
2. Theo @prop:nart-primes-maximal, vì sao $\mathbb{Z}$ không Artin?
3. Tìm phổ của $\mathbb{F}_2[x]/(x^4 - 1)$.
:::
