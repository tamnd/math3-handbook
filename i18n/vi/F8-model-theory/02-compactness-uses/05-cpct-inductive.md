---
title: "Xích và các câu “với mọi, tồn tại”"
source: content/F8-model-theory/02-compactness-uses/05-cpct-inductive.md
source_hash: "f74afb27"
translator: agent
reviewed_by: ""
---

Hợp của một xích các thứ tự trù mật là trù mật: hai điểm cùng nằm trong một cấu trúc của xích, và cấu trúc này có một điểm ở giữa chúng. Còn khi lấy hợp của xích trong @ex:mstr-halved-steps, ta mất đi các điểm kề mà mỗi cấu trúc của xích từng có. Mục này tìm những tiên đề vẫn đúng khi ta chuyển sang hợp.

## Những câu nào được giữ lại

Một *câu $\forall\exists$* có dạng $\forall x \, \exists y \, \theta(x, y)$, trong đó $x$ và $y$ là các bộ biến hữu hạn và $\theta$ không có lượng từ. Một trong hai bộ có thể rỗng. Vậy các câu phổ dụng và các câu tồn tại đều thuộc lớp này.

::: definition def:cpct-inductive-theory (Lý thuyết quy nạp)
Một **lý thuyết quy nạp** là một lý thuyết có cùng các mô hình như một tập câu $\forall\exists$ nào đó.
:::

::: lean def:cpct-inductive-theory
:::

Phần lớn các tiên đề của đại số có dạng này. Các câu “mỗi phần tử có một nghịch đảo”, “mỗi đa thức bậc 3 có một nghiệm” và “giữa hai điểm có một điểm thứ ba” là những ví dụ. Vậy các lý thuyết của nhóm, của trường, của trường đóng đại số và của thứ tự trù mật đều là lý thuyết quy nạp.

::: theorem thm:cpct-chang-los-suszko (Chang, Łoś và Suszko)
Với một $\mathcal{L}$-lý thuyết $T$, các điều kiện sau tương đương.

1. Lý thuyết $T$ là một lý thuyết quy nạp.
2. Hợp của mỗi xích $(\mathfrak{M}_i)_{i \in I}$ gồm các mô hình của $T$, với thứ tự tuyến tính $I$ khác rỗng tùy ý, là một mô hình của $T$.
3. Hợp của mỗi xích $\mathfrak{M}_0 \subseteq \mathfrak{M}_1 \subseteq \mathfrak{M}_2 \subseteq \cdots$ gồm các mô hình của $T$ là một mô hình của $T$.
:::

::: lean thm:cpct-chang-los-suszko
:::

Các cấu trúc của những xích này chỉ là cấu trúc con của nhau. Nếu chúng là cấu trúc con sơ cấp của nhau, thì với mỗi lý thuyết $T$, hợp của một xích các mô hình của $T$ sẽ là một mô hình của $T$ (@thm:mstr-elementary-chain).

Chứng minh của chiều khó cần hai mở rộng, cái này sau cái kia, như trong @fig:cpct-sandwich. Cho $T_{\forall\exists}$ là tập mọi câu $\forall\exists$ suy ra từ $T$.

::: lemma lem:cpct-sandwich (Ở giữa hai bản sao)
Cho $\mathfrak{M}$ là một mô hình của $T_{\forall\exists}$. Khi đó có một mô hình $\mathfrak{N}$ của $T$ và một cấu trúc $\mathfrak{M}'$ với $\mathfrak{M} \subseteq \mathfrak{N} \subseteq \mathfrak{M}'$ và $\mathfrak{M} \preccurlyeq \mathfrak{M}'$.
:::

::: proof
*Cấu trúc $\mathfrak{N}$.* Lấy các tên cho các phần tử của $M$. Cho $\Sigma$ gồm $T$ và mọi câu phổ dụng của $\mathcal{L}(M)$ đúng trong $\mathfrak{M}_M$. Trong một phần hữu hạn của $\Sigma$, các câu thuộc loại thứ hai gộp lại tương đương với một câu $\psi(m)$, với một công thức phổ dụng $\psi(x)$ và một bộ $m$ gồm các phần tử khác nhau. Nếu $T \cup \{\psi(m)\}$ không có mô hình, thì $T \models \forall x \, \neg \psi(x)$ theo @lem:mstr-new-constants. Câu này tương đương với một câu $\forall\exists$, nên nó sẽ đúng trong $\mathfrak{M}$. Nhưng $\mathfrak{M} \models \psi(m)$. Theo tính compact, tập $\Sigma$ có một mô hình. Một câu không có lượng từ tương đương với một câu phổ dụng, nên sơ đồ nguyên tử của $\mathfrak{M}$ đúng trong mô hình này. Theo @prop:mstr-diagram, ta có thể lấy mô hình ấy là một mở rộng $\mathfrak{N}$ của $\mathfrak{M}$.

*Cấu trúc $\mathfrak{M}'$.* Lấy các tên cho các phần tử của $N$, và cho $\Sigma'$ là $\operatorname{Diag}_{\mathrm{el}}(\mathfrak{M}) \cup \operatorname{Diag}(\mathfrak{N})$, trong đó mỗi phần tử của $M$ có cùng một tên trong cả hai tập. Trong một phần hữu hạn, các câu của $\operatorname{Diag}(\mathfrak{N})$ có hội là $\theta(m, n)$ không có lượng từ, trong đó $m$ là một bộ trong $M$ và $n$ là một bộ gồm các phần tử khác nhau của $N \setminus M$. Vậy $\mathfrak{N} \models \exists y \, \theta(m, y)$. Nếu câu này sai trong $\mathfrak{M}$, thì câu phổ dụng $\forall y \, \neg \theta(m, y)$ sẽ thuộc $\Sigma$, và nó sẽ đúng trong $\mathfrak{N}$, mâu thuẫn. Do đó $\mathfrak{M} \models \exists y \, \theta(m, y)$, và có một bộ $n'$ trong $M$ với $\mathfrak{M} \models \theta(m, n')$. Cho các tên của $n$ nhận các giá trị $n'$. Khi đó $\mathfrak{M}$ thỏa mãn phần hữu hạn. Theo tính compact, tập $\Sigma'$ có một mô hình. Theo @prop:mstr-diagram, áp dụng cho $\mathfrak{N}$, ta có thể lấy mô hình ấy là một mở rộng $\mathfrak{M}'$ của $\mathfrak{N}$ trong đó giá trị của mỗi tên là chính phần tử mang tên đó. Sơ đồ sơ cấp của $\mathfrak{M}$ đúng trong mở rộng này, nên $\mathfrak{M} \preccurlyeq \mathfrak{M}'$.
:::

::: lean lem:cpct-sandwich
:::

::: figure fig:cpct-sandwich {fig=f8-cpct-sandwich width=0.95}
Hai xích trong chứng minh. Các phép bao hàm trong đường gấp khúc là những phép bao hàm thông thường. Ở hàng trên, mỗi cấu trúc là một cấu trúc con sơ cấp của cấu trúc tiếp theo. Ở hàng dưới, mọi cấu trúc đều là mô hình của $T$. Cả hai xích kéo dài vô tận, và chúng có cùng một hợp.
:::

::: proof {of=thm:cpct-chang-los-suszko}
*Từ 1 suy ra 2.* Cho $\forall x \, \exists y \, \theta$ là một tiên đề, $\mathfrak{M}$ là hợp và $a$ là một bộ trong $M$. Có một $M_i$ chứa $a$. Có một bộ $b$ trong $M_i$ với $\mathfrak{M}_i \models \theta(a, b)$, và do đó $\mathfrak{M} \models \theta(a, b)$ theo @prop:fol-substructure-qf.

*Từ 2 suy ra 3.* Đây là trường hợp $I = \mathbb{N}$.

*Từ 3 suy ra 1.* Ta chỉ ra rằng mỗi mô hình $\mathfrak{M}$ của $T_{\forall\exists}$ là một mô hình của $T$. Đặt $\mathfrak{M}_0 = \mathfrak{M}$. Khi đã có một mô hình $\mathfrak{M}_i$ của $T_{\forall\exists}$, lấy $\mathfrak{M}_i \subseteq \mathfrak{N}_i \subseteq \mathfrak{M}_{i + 1}$ từ @lem:cpct-sandwich, với $\mathfrak{N}_i \models T$ và $\mathfrak{M}_i \preccurlyeq \mathfrak{M}_{i + 1}$. Khi đó $\mathfrak{M}_{i + 1}$ cũng là một mô hình của $T_{\forall\exists}$, và ta có thể tiếp tục. Hai xích có cùng một hợp $\mathfrak{K}$. Theo điều kiện 3, cấu trúc $\mathfrak{K}$ là một mô hình của $T$, vì nó là hợp của các $\mathfrak{N}_i$. Theo @thm:mstr-elementary-chain ta có $\mathfrak{M} \preccurlyeq \mathfrak{K}$, vì $\mathfrak{K}$ là hợp của các $\mathfrak{M}_i$. Vậy $\mathfrak{M}$ là một mô hình của $T$.
:::

## Hai loại thứ tự

::: example ex:cpct-discrete (Thứ tự trù mật và thứ tự rời rạc)
Các tiên đề của $\operatorname{DLO}$ trong @def:dfn-dlo là những câu phổ dụng hoặc những câu $\forall\exists$. Vậy hợp của một xích các thứ tự trù mật không có điểm đầu mút là một thứ tự trù mật không có điểm đầu mút.

Cho $T$ là lý thuyết của $(\mathbb{Z}, <)$. Trong $\mathbb{Z}$, mỗi điểm có một điểm kề sau, và tiên đề thường dùng để nói điều này là
$$ \forall x \, \exists y \, \bigl( x < y \wedge \forall z \, \neg (x < z \wedge z < y) \bigr) . $$
Các lượng từ của tiên đề này tạo thành ba khối. Ta có thể làm tốt hơn không? Theo @ex:mstr-halved-steps, các thứ tự $2^{-n} \mathbb{Z}$ tạo thành một xích các mô hình của $T$, và hợp của xích này trù mật. Vậy hợp ấy không phải là một mô hình của $T$, và theo định lý, $T$ không phải là một lý thuyết quy nạp. Cũng xích ấy chỉ ra rằng không có tập câu $\forall\exists$ nào trong ngôn ngữ $\{<\}$ mà các mô hình đúng là các thứ tự rời rạc không có điểm đầu mút.
:::

Ta thêm một ký hiệu hàm $S$ chỉ điểm kề sau. Bây giờ tiên đề trở thành $\forall x \, \forall z \, (x < S(x) \wedge \neg (x < z \wedge z < S(x)))$, và nó là phổ dụng. Điều này không mâu thuẫn với xích ở trên. Với $x \in \mathbb{Z}$, điểm kề sau của $x$ trong $\frac{1}{2} \mathbb{Z}$ là $x + \frac{1}{2}$ chứ không phải $x + 1$. Vậy khi ngôn ngữ có $S$, cấu trúc $\mathbb{Z}$ không phải là một cấu trúc con của $\frac{1}{2} \mathbb{Z}$.

::: check chk:cpct-inductive

1. Trong một ngôn ngữ thích hợp, khẳng định nào sau đây viết được thành một câu $\forall\exists$: “có một phần tử nhỏ nhất”, “trước mỗi phần tử chỉ có hữu hạn phần tử”, “mỗi phần tử là một bình phương”?
2. Chứng minh dùng ở chỗ nào việc $\mathfrak{N}$ thỏa mãn các câu phổ dụng có tham số trong $M$, chứ không chỉ thỏa mãn sơ đồ nguyên tử?
3. Lý thuyết của một cấu trúc hữu hạn có phải là một lý thuyết quy nạp không?
:::
