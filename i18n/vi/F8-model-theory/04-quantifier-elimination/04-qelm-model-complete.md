---
title: "Các phép nhúng sơ cấp"
source: content/F8-model-theory/04-quantifier-elimination/04-qelm-model-complete.md
source_hash: "8f3e75cc"
translator: agent
reviewed_by: ""
---

Theo @prop:qelm-elementary, trong một lý thuyết có tính chất khử lượng từ, mọi phép nhúng giữa các mô hình là sơ cấp. Nhiều hệ quả chỉ cần tính chất này. So với tính chất khử lượng từ, tính chất này ít phụ thuộc hơn vào cách chọn tên cho các tập định nghĩa được, và có một tiêu chuẩn riêng.

## Các lý thuyết đầy đủ theo mô hình

::: definition def:qelm-model-complete (Lý thuyết đầy đủ theo mô hình)
Một **lý thuyết đầy đủ theo mô hình** là một lý thuyết $T$ sao cho $\mathfrak{M} \preccurlyeq \mathfrak{N}$ với mọi mô hình $\mathfrak{M} \subseteq \mathfrak{N}$ của $T$.
:::

Vậy lý thuyết các tập vô hạn và lý thuyết các thứ tự trù mật không có điểm đầu mút là đầy đủ theo mô hình. Lý thuyết của $(\mathbb{Z}, <)$ đầy đủ, nhưng không đầy đủ theo mô hình, vì $2\mathbb{Z} \subseteq \mathbb{Z}$ không phải là sơ cấp. Một lý thuyết đầy đủ theo mô hình cũng không nhất thiết đầy đủ: các tập vô hạn với hai hằng trong phần tự kiểm tra của Mục 4.2 là một ví dụ. Tên gọi này xuất phát từ một dạng tương đương. Một lý thuyết $T$ đầy đủ theo mô hình khi và chỉ khi $T \cup \operatorname{Diag}(\mathfrak{M})$ là một lý thuyết đầy đủ trong $\mathcal{L}(M)$ với mỗi mô hình $\mathfrak{M}$ của $T$. Các mô hình của tập này là các mô hình của $T$ mở rộng $\mathfrak{M}$, nếu không kể tên của các phần tử (@prop:mstr-diagram). Tất cả các mô hình ấy thỏa mãn cùng các câu của $\mathcal{L}(M)$ như $\mathfrak{M}$ khi và chỉ khi mọi mở rộng của $\mathfrak{M}$ thành mô hình của $T$ đều là sơ cấp.

::: proposition prop:qelm-submodel (Một mô hình con chung)
Cho $T$ là một lý thuyết đầy đủ theo mô hình, và cho $\mathfrak{A}$ là một mô hình của $T$ nhúng được vào mỗi mô hình của $T$. Khi đó $T$ đầy đủ.
:::

::: proof
Mỗi mô hình $\mathfrak{M}$ của $T$ chứa một bản sao của $\mathfrak{A}$, và bản sao này là một mô hình của $T$. Vậy bản sao này là một cấu trúc con sơ cấp, và $\mathfrak{M} \equiv \mathfrak{A}$.
:::

Ở đây $\mathfrak{A}$ phải là một mô hình của $T$, khác với trong @prop:qelm-complete.

## Nghiệm trong các mô hình lớn hơn

Cho $\mathfrak{M} \subseteq \mathfrak{N}$. Một công thức tồn tại đúng trong $\mathfrak{M}$ thì đúng trong $\mathfrak{N}$, vì các nhân chứng vẫn còn ở đó. Chiều kia hỏi xem $\mathfrak{M}$ đã có sẵn các nghiệm mà một cấu trúc lớn hơn cung cấp hay chưa. Chỉ cần xét các hệ literal.

::: definition def:qelm-existentially-closed (Cấu trúc đóng tồn tại)
Một **công thức nguyên thủy** là một công thức $\exists y \, \psi(x, y)$, trong đó $\psi$ là một hội các literal và $y$ là một bộ hữu hạn các biến. Cho $\mathfrak{M} \subseteq \mathfrak{N}$. Ta nói rằng $\mathfrak{M}$ *đóng tồn tại trong* $\mathfrak{N}$ nếu với mỗi công thức nguyên thủy $\varphi(x)$ và mỗi bộ $a$ trong $M$, $\mathfrak{N} \models \varphi(a)$ kéo theo $\mathfrak{M} \models \varphi(a)$.

Cho $T$ là một lý thuyết. Một **cấu trúc đóng tồn tại** (existentially closed) đối với $T$, hay một *mô hình đóng tồn tại* của $T$, là một mô hình $\mathfrak{M}$ của $T$ đóng tồn tại trong mỗi mô hình $\mathfrak{N} \supseteq \mathfrak{M}$ của $T$.
:::

Mỗi công thức không có lượng từ tương đương với một tuyển của các hội các literal, và $\exists y$ phân phối qua $\vee$. Vậy khi đó điều kiện này đúng với mọi công thức tồn tại. Với các trường, một công thức nguyên thủy là một hệ hữu hạn, có tham số, gồm các phương trình đa thức và các điều kiện nói rằng hai đa thức có giá trị khác nhau. Trường $\mathbb{Q}$ không đóng tồn tại trong $\mathbb{R}$, vì công thức $\exists y \, (y^2 = 2)$. Thứ tự $(\mathbb{Q}, <)$ đóng tồn tại trong $(\mathbb{R}, <)$. Các tập đóng tồn tại là các tập vô hạn: với một tập có $n$ phần tử, công thức nguyên thủy “có $n + 1$ phần tử khác nhau” sai trong tập ấy nhưng đúng trong một tập lớn hơn.

::: lemma lem:qelm-ec-sandwich (Đóng tồn tại có nghĩa là bị kẹp giữa)
Cho $\mathfrak{M} \subseteq \mathfrak{N}$. Khi đó $\mathfrak{M}$ đóng tồn tại trong $\mathfrak{N}$ khi và chỉ khi có một mở rộng sơ cấp $\mathfrak{M}^*$ của $\mathfrak{M}$ thỏa mãn $\mathfrak{M} \subseteq \mathfrak{N} \subseteq \mathfrak{M}^*$, nếu không kể tên của các phần tử của $\mathfrak{M}^*$ nằm ngoài $M$.
:::

::: proof
Giả sử $\mathfrak{N} \subseteq \mathfrak{M}^*$ và $\mathfrak{M} \preccurlyeq \mathfrak{M}^*$. Một công thức nguyên thủy $\varphi(a)$ với $a$ trong $M$, đúng trong $\mathfrak{N}$, thì đúng trong $\mathfrak{M}^*$, nên đúng trong $\mathfrak{M}$.

Ngược lại, giả sử $\mathfrak{M}$ đóng tồn tại trong $\mathfrak{N}$. *Bước 1, các ký hiệu mới:* một hằng cho mỗi phần tử của $N$. *Bước 2, các câu:* $\Sigma = \operatorname{Diag}_{\mathrm{el}}(\mathfrak{M}) \cup \operatorname{Diag}(\mathfrak{N})$, trong đó mỗi phần tử của $M$ có cùng một tên trong cả hai tập. *Bước 3, một phần hữu hạn:* các câu của $\operatorname{Diag}(\mathfrak{N})$ trong phần này có hội là một hội các literal $\psi(a, b)$, trong đó $a$ là một bộ trong $M$ và $b$ là một bộ gồm các phần tử khác nhau của $N \setminus M$. *Bước 4, một mô hình của phần hữu hạn:* ta có $\mathfrak{N} \models \exists y \, \psi(a, y)$, nên $\mathfrak{M} \models \psi(a, b')$ với một bộ $b'$ nào đó trong $M$. Cho các hằng của $b$ nhận các giá trị $b'$. Khi đó $\mathfrak{M}$ thỏa mãn phần hữu hạn.

Theo tính compact, $\Sigma$ có một mô hình. Theo @prop:mstr-diagram, áp dụng cho $\mathfrak{N}$, ta có thể lấy mô hình ấy là một mở rộng $\mathfrak{M}^*$ của $\mathfrak{N}$ trong đó giá trị của mỗi hằng là chính phần tử mang hằng ấy làm tên. Sơ đồ sơ cấp của $\mathfrak{M}$ đúng trong mở rộng này, nên $\mathfrak{M} \preccurlyeq \mathfrak{M}^*$.
:::

## Tiêu chuẩn Robinson

::: theorem thm:qelm-robinson-test (Tiêu chuẩn Robinson)
Với một $\mathcal{L}$-lý thuyết $T$, các điều kiện sau tương đương.

1. Lý thuyết $T$ đầy đủ theo mô hình.
2. Nếu $\mathfrak{M} \subseteq \mathfrak{N}$ là các mô hình của $T$, thì $\mathfrak{M}$ đóng tồn tại trong $\mathfrak{N}$.
3. Mỗi $\mathcal{L}$-công thức $\varphi(x)$ tương đương modulo $T$ với một công thức phổ dụng $\psi(x)$.
4. Mỗi $\mathcal{L}$-công thức $\varphi(x)$ tương đương modulo $T$ với một công thức tồn tại $\psi(x)$.
:::

::: proof
*Từ 1 suy ra 3.* Cho $\varphi(x)$ là một công thức. Nếu $\mathfrak{M} \subseteq \mathfrak{N}$ là các mô hình của $T$ và $\mathfrak{N} \models \varphi(a)$ với $a$ trong $M$, thì $\mathfrak{M} \models \varphi(a)$, vì $\mathfrak{M} \preccurlyeq \mathfrak{N}$. Theo phần 2 của @thm:cpct-los-tarski, $\varphi$ tương đương modulo $T$ với một công thức phổ dụng.

*Giữa 3 và 4.* Phủ định của một công thức phổ dụng tương đương với một công thức tồn tại. Vậy ta áp dụng điều kiện 3 hoặc 4 cho $\neg \varphi$.

*Từ 3 và 4 suy ra 2.* Một công thức phổ dụng đúng trong $\mathfrak{N}$ tại một bộ trong $M$ thì đúng trong $\mathfrak{M}$. Theo điều kiện 3, điều này đúng với mọi công thức, và do đó đúng với các công thức nguyên thủy.

*Từ 2 suy ra 1.* Cho $\mathfrak{M} \subseteq \mathfrak{N}$ là các mô hình của $T$. Ta dựng một xích
$$ \mathfrak{M} = \mathfrak{M}_0 \subseteq \mathfrak{N}_0 \subseteq \mathfrak{M}_1 \subseteq \mathfrak{N}_1 \subseteq \mathfrak{M}_2 \subseteq \cdots $$
sao cho $\mathfrak{N}_0 = \mathfrak{N}$, và $\mathfrak{M}_i \preccurlyeq \mathfrak{M}_{i + 1}$ và $\mathfrak{N}_i \preccurlyeq \mathfrak{N}_{i + 1}$ với mọi $i$. Khi đó mọi cấu trúc của xích là mô hình của $T$. Giả sử ta đã có $\mathfrak{M}_i \subseteq \mathfrak{N}_i$. Theo điều kiện 2, $\mathfrak{M}_i$ đóng tồn tại trong $\mathfrak{N}_i$. Vậy @lem:qelm-ec-sandwich cho ta một $\mathfrak{M}_{i + 1}$ thỏa mãn $\mathfrak{N}_i \subseteq \mathfrak{M}_{i + 1}$ và $\mathfrak{M}_i \preccurlyeq \mathfrak{M}_{i + 1}$. Bây giờ $\mathfrak{N}_i \subseteq \mathfrak{M}_{i + 1}$ là các mô hình của $T$, và cùng lập luận ấy cho ta $\mathfrak{N}_{i + 1}$.

Gọi $\mathfrak{K}$ là hợp của xích. Cấu trúc này là hợp của xích sơ cấp gồm các $\mathfrak{M}_i$ và cũng là hợp của xích sơ cấp gồm các $\mathfrak{N}_i$. Theo @thm:mstr-elementary-chain, $\mathfrak{M} \preccurlyeq \mathfrak{K}$ và $\mathfrak{N} \preccurlyeq \mathfrak{K}$. Vì $\mathfrak{M} \subseteq \mathfrak{N}$, ta được $\mathfrak{M} \preccurlyeq \mathfrak{N}$ (@prop:lsk-elementary-chain).
:::

@fig:qelm-robinson cho thấy bước từ 2 tới 1.

::: figure fig:qelm-robinson {fig=f8-qelm-robinson width=0.95}
Hai xích trong chứng minh. Đường gấp khúc gồm các phép bao hàm nối hai hàng. Trong mỗi hàng, mỗi cấu trúc là một cấu trúc con sơ cấp của cấu trúc tiếp theo. Cả hai hàng có cùng một hợp $\mathfrak{K}$. Hình vẽ cho thấy các cấu trúc đầu tiên của hai xích vô hạn.
:::

Điều kiện 2 chỉ nói về các công thức nguyên thủy, và đường gấp khúc chuyển điều kiện này sang mọi công thức. Hãy so sánh định lý này với @thm:qelm-test. Để có tính chất khử lượng từ, hai mô hình phải đồng ý với nhau trên mỗi cấu trúc con chung. Để có tính đầy đủ theo mô hình, hai mô hình phải đồng ý với nhau trên một phần chung mà bản thân phần ấy là một mô hình.

## Các định nghĩa dạng tồn tại

Giả sử một lý thuyết có tính chất khử lượng từ sau khi ta thêm một số vị từ. Ta có thể bỏ các vị từ ấy đi không? Nói chung, tính chất khử lượng từ không còn nữa. Tính đầy đủ theo mô hình thì có thể vẫn còn.

::: proposition prop:qelm-drop-names (Bỏ các tên)
Cho $\mathcal{L}'$ là $\mathcal{L}$ cùng với một số vị từ mới. Cho $T$ là một $\mathcal{L}$-lý thuyết, và cho $T'$ là $T$ cùng với một tiên đề $\forall x \, (R(x) \leftrightarrow \rho_R(x))$ cho mỗi vị từ mới $R$, trong đó $\rho_R$ là một $\mathcal{L}$-công thức. Giả sử cả $\rho_R$ và $\neg \rho_R$ đều tương đương modulo $T$ với các $\mathcal{L}$-công thức tồn tại. Nếu $T'$ đầy đủ theo mô hình, thì $T$ đầy đủ theo mô hình.
:::

::: proof
Cho $\mathfrak{M} \subseteq \mathfrak{N}$ là các mô hình của $T$, và cho $a$ là một bộ trong $M$. Các công thức tồn tại truyền từ $\mathfrak{M}$ sang $\mathfrak{N}$. Vậy $\mathfrak{M} \models \rho_R(a)$ kéo theo $\mathfrak{N} \models \rho_R(a)$, và điều tương tự đúng với $\neg \rho_R$. Do đó, với các mở rộng ngôn ngữ của $\mathfrak{M}$ và $\mathfrak{N}$ thành mô hình của $T'$, cái thứ nhất vẫn là một cấu trúc con của cái thứ hai. Vì $T'$ đầy đủ theo mô hình, phép bao hàm là sơ cấp đối với $\mathcal{L}'$, và do đó sơ cấp đối với $\mathcal{L}$.
:::

::: example ex:qelm-real-field (Trường số thực không có thứ tự)
Trong trường $\mathbb{R}$, quan hệ $x \leq y$ tương đương với $\exists z \, (y = x + z^2)$, và phủ định của quan hệ này tương đương với $\exists z \, (z \neq 0 \wedge x = y + z^2)$. Cả hai công thức là công thức tồn tại. Chương 6 chứng minh rằng lý thuyết của trường có thứ tự $\mathbb{R}$ có tính chất khử lượng từ. Nếu ta thừa nhận kết quả này, thì theo mệnh đề, lý thuyết của trường $\mathbb{R}$ đầy đủ theo mô hình. Lý thuyết này không có tính chất khử lượng từ, như Mục 4.1 đã chỉ ra với nửa đường thẳng. Một ví dụ được chứng minh ngay trong chương này là @ex:qelm-integers-without-names.
:::

::: check chk:qelm-model-complete

1. Lý thuyết của thứ tự $([0, 1], <)$ có đầy đủ theo mô hình không? Hãy xét $[0, 1] \subseteq [0, 2]$.
2. Cho $T$ là một lý thuyết đầy đủ theo mô hình và $\mathfrak{M}$ là một mô hình của $T$. Chỉ ra rằng $\mathfrak{M}$ đóng tồn tại trong mỗi mô hình của $T$ chứa $\mathfrak{M}$.
3. Nhóm $\mathbb{Z}$ có đóng tồn tại trong nhóm $\mathbb{Q}$ không?
:::
