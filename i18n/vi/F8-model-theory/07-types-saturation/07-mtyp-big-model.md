---
title: "Mô hình lớn"
source: content/F8-model-theory/07-types-saturation/07-mtyp-big-model.md
source_hash: "7742a5ea"
translator: agent
reviewed_by: ""
---

Nhiều lập luận cần một mô hình chứa mọi mô hình nhỏ của một lý thuyết và có nhiều tự đẳng cấu. Mục này xây dựng một mô hình như vậy và cố định một quy ước cho việc dùng mô hình ấy. Khi đó bao đóng định nghĩa được và bao đóng đại số trở thành các câu hỏi về tự đẳng cấu.

## Một mô hình có nhiều tự đẳng cấu

::: theorem thm:mtyp-big-model (Mô hình lớn)
Cho $\mathfrak{M}$ là một $\mathcal{L}$-cấu trúc và $\kappa \geq \lvert \mathcal{L} \rvert$ là một bản số. Khi đó có một mở rộng sơ cấp $\mathfrak{U}$ của $\mathfrak{M}$ với ba tính chất sau.

1. Cấu trúc $\mathfrak{U}$ là $\kappa^+$-bão hòa.
2. Mỗi ánh xạ sơ cấp bộ phận $f \colon A \to U$ từ $\mathfrak{U}$ tới $\mathfrak{U}$ thỏa mãn $\lvert A \rvert \leq \kappa$ mở rộng được thành một tự đẳng cấu của $\mathfrak{U}$.
3. Mỗi $\mathfrak{N} \equiv \mathfrak{M}$ thỏa mãn $\lvert N \rvert \leq \kappa$ có một phép nhúng sơ cấp vào $\mathfrak{U}$.
:::

::: proof
*Xích.* Nếu $M$ hữu hạn, lấy $\mathfrak{U} = \mathfrak{M}$. Giả sử $M$ vô hạn. Bằng đệ quy, với $\alpha < \kappa^+$, đặt $\mathfrak{M}_0 = \mathfrak{M}$, lấy $\mathfrak{M}_{\alpha + 1}$ là một mở rộng sơ cấp $\lvert M_\alpha \rvert^+$-bão hòa của $\mathfrak{M}_\alpha$, và lấy hợp tại các số thứ tự giới hạn. Bước kế tiếp thực hiện được theo @thm:mtyp-saturated-exists với bản số $\lvert M_\alpha \rvert + \lvert \mathcal{L} \rvert$. Gọi $\mathfrak{U}$ là hợp của xích. Đây là một mở rộng sơ cấp của mỗi $\mathfrak{M}_\alpha$ (@thm:mstr-elementary-chain). Một tập con của $U$ có cỡ không vượt quá $\kappa$ là tập con của một $M_\alpha$ nào đó, vì $\kappa^+$ là chính quy (@thm:cof-successor-regular).

*Tính chất 1.* Cho $A \subseteq U$ với $\lvert A \rvert \leq \kappa$, và $p \in S_1(A)$. Khi đó $A \subseteq M_\alpha$ với một $\alpha$ nào đó, và $\lvert A \rvert < \lvert M_\alpha \rvert^+$. Theo @rem:mtyp-extension-types, $p$ là một kiểu trong $\mathfrak{M}_\alpha$, nên $\mathfrak{M}_{\alpha + 1}$ thực hiện $p$.

*Tính chất 2.* Chọn $\beta_0 < \kappa^+$ sao cho $A \cup f(A) \subseteq M_{\beta_0}$. Với $\eta < \kappa^+$, đặt $\beta_{\eta + 1} = \beta_\eta + 2$, và với một số thứ tự giới hạn $\eta$, lấy $\beta_\eta$ là cận trên đúng của các số trước đó; cận này nhỏ hơn $\kappa^+$ nhờ tính chính quy. Ta xây dựng các ánh xạ sơ cấp bộ phận $f_\eta$ từ $\mathfrak{U}$ tới $\mathfrak{U}$, sao cho mỗi ánh xạ mở rộng các ánh xạ trước đó, và có miền xác định cùng tập giá trị là tập con của $M_{\beta_\eta}$. Đặt $f_0 = f$, và lấy hợp tại các số thứ tự giới hạn. Vì $\mathfrak{M}_\beta \preccurlyeq \mathfrak{U}$ với mỗi $\beta$, một ánh xạ giữa các tập con của các $M_\beta$ là sơ cấp bộ phận trong $\mathfrak{U}$ khi và chỉ khi ánh xạ ấy là sơ cấp bộ phận giữa các $\mathfrak{M}_\beta$.

Giả sử đã có $f_\eta$, và đặt $\beta = \beta_\eta$. Miền xác định của $f_\eta$ có cỡ không vượt quá $\lvert M_\beta \rvert$, và $\mathfrak{M}_{\beta + 1}$ là $\lvert M_\beta \rvert^+$-bão hòa. Theo @lem:mtyp-extend-many, $f_\eta$ mở rộng được thành một ánh xạ sơ cấp bộ phận $g \colon M_\beta \to M_{\beta + 1}$. Tương tự, $g^{-1}$ mở rộng được thành một ánh xạ sơ cấp bộ phận $h \colon M_{\beta + 1} \to M_{\beta + 2}$. Đặt $f_{\eta + 1} = h^{-1}$. Miền xác định của ánh xạ này chứa $M_\beta$, tập giá trị là $M_{\beta + 1} \supseteq M_\beta$, và cả hai tập là tập con của $M_{\beta_{\eta + 1}}$. Vì $\beta_\eta \geq \eta$, mỗi $M_\alpha$ là tập con của một $M_{\beta_\eta}$ nào đó. Vậy hợp của mọi $f_\eta$ là một ánh xạ sơ cấp bộ phận từ $U$ lên toàn bộ $U$, tức là một tự đẳng cấu.

*Tính chất 3.* Ánh xạ rỗng từ $\mathfrak{N}$ tới $\mathfrak{U}$ là sơ cấp bộ phận, vì $\mathfrak{N} \equiv \mathfrak{M} \equiv \mathfrak{U}$. Áp dụng @lem:mtyp-extend-many với bản số $\kappa^+$.
:::

::: definition def:mtyp-big-model (Quy ước về mô hình lớn)
Cố định một lý thuyết đầy đủ $T$ có mô hình vô hạn và một bản số $\kappa \geq \lvert \mathcal{L} \rvert$ không nhỏ hơn cỡ của mỗi tập mà lập luận cần tới. Một **mô hình lớn** của $T$ là một mô hình $\mathbb{U}$ có các tính chất của @thm:mtyp-big-model đối với $\kappa$. Một tập là *nhỏ* nếu có cỡ không vượt quá $\kappa$. Một *mô hình* là một cấu trúc con sơ cấp nhỏ của $\mathbb{U}$, và các tập tham số là các tập con nhỏ của $U$.
:::

Theo tính chất 3, mỗi mô hình của $T$ có cỡ không vượt quá $\kappa$ đẳng cấu với một mô hình theo nghĩa này. Trong $\mathbb{U}$, mỗi kiểu trên một tập nhỏ được thực hiện, và khi hai bộ có cùng kiểu trên một tập nhỏ $A$, có một tự đẳng cấu trên $A$ đưa bộ này tới bộ kia. Quy ước cấm một vài bước. Tập $U$ không nhỏ, nên ta không lấy các kiểu trên $U$ và không đòi hỏi $\mathbb{U}$ thực hiện các kiểu ấy. Cho $p$ là một kiểu trên một tập nhỏ, và giả sử mỗi công thức của $p$ có vô hạn nghiệm. Khi đó tập $R$ gồm mọi phần tử thực hiện $p$ cũng không nhỏ: nếu $R$ nhỏ, thì $p \cup \{x \neq r : r \in R\}$ sẽ được thực hiện. Nếu một lập luận cần một tập lớn hơn, thì lập luận ấy cần một $\kappa$ lớn hơn, được chọn ngay từ đầu. Chương 12 dùng quy ước này từ Mục 12.5 trở đi, và cuốn sách dự kiến F19 cũng vậy.

## Bao đóng và tự đẳng cấu

Gọi $\operatorname{Aut}(\mathbb{U}/A)$ là nhóm các tự đẳng cấu của $\mathbb{U}$ giữ cố định từng phần tử của $A$. *Quỹ đạo* của một bộ $b$ trên $A$ là tập các ảnh $\sigma(b)$ với $\sigma \in \operatorname{Aut}(\mathbb{U}/A)$.

::: theorem thm:mtyp-automorphisms (Bao đóng qua các tự đẳng cấu)
Cho $A \subseteq U$ là một tập nhỏ và $b$ là một bộ trong $\mathbb{U}$.

1. Quỹ đạo của $b$ trên $A$ là tập các bộ trong $\mathbb{U}$ thực hiện $\operatorname{tp}(b/A)$.
2. Một phần tử $b$ thuộc $\operatorname{dcl}(A)$ khi và chỉ khi mỗi $\sigma \in \operatorname{Aut}(\mathbb{U}/A)$ giữ cố định $b$.
3. Một phần tử $b$ thuộc $\operatorname{acl}(A)$ khi và chỉ khi quỹ đạo của $b$ trên $A$ là hữu hạn.
4. Cho $X \subseteq U^n$ là một tập định nghĩa được với tham số, và giả sử $\sigma(X) = X$ với mỗi $\sigma \in \operatorname{Aut}(\mathbb{U}/A)$. Khi đó $X$ định nghĩa được trên $A$. Ngược lại, mỗi $\sigma$ như vậy ánh xạ một tập định nghĩa được trên $A$ lên chính tập ấy.
:::

::: proof
1. Một tự đẳng cấu trên $A$ bảo toàn các công thức trên $A$, nên $\sigma(b)$ thực hiện $\operatorname{tp}(b/A)$. Ngược lại, nếu $c$ thực hiện kiểu này, thì ánh xạ đồng nhất trên $A$ cùng với $b \mapsto c$ là sơ cấp bộ phận theo @prop:mtyp-same-type. Miền xác định của ánh xạ ấy là nhỏ, nên ánh xạ ấy mở rộng được thành một tự đẳng cấu theo tính chất 2.

2. Nếu $b$ là nghiệm duy nhất của $\varphi(x, a)$ với $a$ trong $A$, thì $\sigma(b)$ cũng là một nghiệm, nên $\sigma(b) = b$. Ngược lại, cho $b \notin \operatorname{dcl}(A)$, và đặt $\Sigma(x) = \operatorname{tp}(b/A) \cup \{x \neq b\}$. Mỗi phần hữu hạn là hệ quả của $\{\varphi, x \neq b\}$ với một $\varphi \in \operatorname{tp}(b/A)$ nào đó. Vì $\varphi$ không định nghĩa $\{b\}$, công thức này có một nghiệm khác. Vậy $\Sigma$ là một kiểu bộ phận trên tập nhỏ $A \cup \{b\}$, và có một $c$ thực hiện $\Sigma$ (@lem:mtyp-one-variable). Theo phần 1, có một $\sigma$ đưa $b$ tới $c \neq b$.

3. Nếu $b$ thuộc một tập hữu hạn được định nghĩa bởi $\varphi(x, a)$ trên $A$, thì quỹ đạo của $b$ là tập con của tập ấy. Ngược lại, cho $b \notin \operatorname{acl}(A)$ và $m \geq 1$. Gọi $\Sigma_m(x_1, \dots, x_m)$ là tập công thức nói rằng mỗi $x_i$ thực hiện $\operatorname{tp}(b/A)$ và các $x_i$ đôi một khác nhau. Mỗi phần hữu hạn chỉ liên quan tới một $\varphi \in \operatorname{tp}(b/A)$, và $\varphi$ có vô hạn nghiệm, vì $b \notin \operatorname{acl}(A)$. Vậy $\Sigma_m$ là một kiểu bộ phận trên $A$, và kiểu này được thực hiện. Do đó, với mỗi $m$, có ít nhất $m$ phần tử thực hiện $\operatorname{tp}(b/A)$, và quỹ đạo là vô hạn theo phần 1.

4. Chiều ngược lại đúng, vì $\sigma$ và $\sigma^{-1}$ bảo toàn các công thức trên $A$. Giả sử $X$ được định nghĩa bởi $\varphi(x, e)$. Nếu $a \in X$ và $a'$ thực hiện $\operatorname{tp}(a/A)$, thì $a' = \sigma(a)$ với một $\sigma \in \operatorname{Aut}(\mathbb{U}/A)$ nào đó theo phần 1, nên $a' \in X$. Do đó với $a \in X$, tập $\operatorname{tp}(a/A) \cup \{\neg \varphi(x, e)\}$ không được thực hiện. Các tham số của tập này tạo thành một tập nhỏ, nên theo @lem:mtyp-one-variable, đó không phải là một kiểu bộ phận. Vậy có một $\theta_a \in \operatorname{tp}(a/A)$ mà từ đó suy ra $\varphi(x, e)$ trong $\mathbb{U}$. Bây giờ, tập $\{\varphi(x, e)\} \cup \{\neg \theta_a : a \in X\}$ không được thực hiện: một bộ $c$ thực hiện tập này sẽ thuộc $X$ và thỏa mãn $\neg \theta_c$, nhưng $\theta_c \in \operatorname{tp}(c/A)$. Tập này cũng không phải là một kiểu bộ phận. Vậy có $a_1, \dots, a_k \in X$ sao cho từ $\varphi(x, e)$ suy ra $\theta_{a_1} \vee \dots \vee \theta_{a_k}$. Công thức này là một công thức trên $A$ và định nghĩa $X$.
:::

Chứng minh của phần 4 là chứng minh của @thm:mtyp-separation ở bên trong $\mathbb{U}$. @fig:mtyp-orbits cho thấy các quỹ đạo của phần 1.

::: figure fig:mtyp-orbits {fig=f8-mtyp-orbits width=0.8}
Một tập nhỏ $A$ và vài quỹ đạo của $\operatorname{Aut}(\mathbb{U}/A)$. Một điểm của $\operatorname{dcl}(A)$ là một quỹ đạo có một phần tử, một điểm của $\operatorname{acl}(A)$ nằm trong một quỹ đạo hữu hạn, và các quỹ đạo còn lại là vô hạn. Một tập định nghĩa được trên $A$ là một hợp các quỹ đạo. Hình vẽ chỉ vẽ hữu hạn điểm của mỗi quỹ đạo vô hạn.
:::

::: example ex:mtyp-root-two-closure (Căn bậc hai của hai trong hai trường)
*Trường sắp thứ tự $\mathbb{R}$.* Số $\sqrt{2}$ là nghiệm duy nhất của $x \cdot x = 1 + 1 \wedge 0 < x$, nên $\sqrt{2} \in \operatorname{dcl}(\emptyset)$. Mỗi tự đẳng cấu của một mô hình của $\operatorname{RCF}$ giữ cố định số này.

*Trường $\mathbb{C}$.* Theo @ex:mtyp-square-root, $\operatorname{tp}(\sqrt{2}) = \operatorname{tp}(-\sqrt{2})$. Một công thức trên $\emptyset$ mà $\sqrt{2}$ thỏa mãn thì $-\sqrt{2}$ cũng thỏa mãn, nên không công thức nào định nghĩa $\{\sqrt{2}\}$, và $\sqrt{2} \notin \operatorname{dcl}(\emptyset)$. Số này thuộc $\operatorname{acl}(\emptyset)$, vì là một nghiệm của $x \cdot x = 1 + 1$. Trong một mô hình lớn của $\operatorname{ACF}_0$, quỹ đạo của $\sqrt{2}$ trên $\emptyset$ là $\{\sqrt{2}, -\sqrt{2}\}$.
:::

Chương 12 cũng dùng các phần tử ảo, tức là các lớp của những quan hệ tương đương định nghĩa được. Các tự đẳng cấu của $\mathbb{U}$ tác động lên các phần tử này. Phần 2 và phần 3 cũng đúng với lớp của $b$ theo $E$: trong các chứng minh, thay $x \neq b$ bằng $\neg E(x, b)$ và thay $x_i \neq x_j$ bằng $\neg E(x_i, x_j)$.

::: check chk:mtyp-big-model

1. Vì sao chính tập $U$ không phải là một tập tham số trong quy ước?
2. Trong một mô hình lớn của $T_\infty$, quỹ đạo của một phần tử $b \notin A$ trên một tập nhỏ $A$ là gì?
3. Trong chứng minh của tính chất 2, vì sao dãy các $\beta_\eta$ tăng thêm $2$ ở mỗi bước?
:::
