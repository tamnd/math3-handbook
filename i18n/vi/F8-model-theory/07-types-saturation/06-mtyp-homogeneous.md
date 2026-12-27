---
title: "Các mô hình thuần nhất và phổ dụng"
source: content/F8-model-theory/07-types-saturation/06-mtyp-homogeneous.md
source_hash: "74e3175c"
translator: agent
reviewed_by: ""
---

Các mô hình bão hòa có thêm hai tính chất. Các ánh xạ sơ cấp bộ phận tới những mô hình này mở rộng được lên các miền xác định lớn hơn, và nhờ đó các mô hình này chứa một bản sao của mỗi mô hình nhỏ hơn của cùng lý thuyết. Mục này chứng minh rằng hai mô hình bão hòa có cùng cỡ của cùng một lý thuyết đầy đủ thì đẳng cấu, và rằng tính bão hòa chính là hai tính chất trên gộp lại.

## Mở rộng các ánh xạ sơ cấp bộ phận

Chương 1 đã mở rộng một ánh xạ sơ cấp bộ phận, nhưng khi đó cấu trúc đích phải lớn thêm (@thm:mstr-extend-map). Nếu cấu trúc đích đủ bão hòa, thì cấu trúc ấy không cần lớn thêm.

::: lemma lem:mtyp-extend-one (Thêm một phần tử)
Cho $\mathfrak{N}$ là một cấu trúc $\kappa$-bão hòa, và $f \colon A \to N$ là một ánh xạ sơ cấp bộ phận từ $\mathfrak{M}$ tới $\mathfrak{N}$ với $\lvert A \rvert < \kappa$. Khi đó với mỗi $b \in M$, có một $c \in N$ sao cho $f \cup \{(b, c)\}$ là sơ cấp bộ phận.
:::

::: proof
Nếu $b \in A$, lấy $c = f(b)$. Trong trường hợp còn lại, đặt $p = \operatorname{tp}^{\mathfrak{M}}(b/A)$, và gọi $f(p)$ là tập các công thức $\varphi(x, f(a))$ với $\varphi(x, a) \in p$, trong đó $\varphi(x, y)$ là một $\mathcal{L}$-công thức và $a$ là một bộ trong $A$. Mỗi phần hữu hạn của $f(p)$ đến từ hữu hạn thành viên của $p$, có hội là một công thức $\varphi(x, a) \in p$. Khi đó $\mathfrak{M} \models \exists x \, \varphi(x, a)$, nên $\mathfrak{N} \models \exists x \, \varphi(x, f(a))$, vì $f$ là sơ cấp bộ phận. Vậy $f(p)$ là một kiểu bộ phận trên $f(A)$. Kiểu này là đầy đủ, vì $p$ chứa $\varphi(x, a)$ hoặc $\neg \varphi(x, a)$ với mỗi $\varphi$. Vì $\lvert f(A) \rvert < \kappa$, có một $c \in N$ thực hiện $f(p)$. Bây giờ cho $\psi(x, a)$ là một công thức về $b$ và một bộ $a$ trong $A$. Khi đó $\mathfrak{M} \models \psi(b, a)$ khi và chỉ khi $\psi(x, a) \in p$, khi và chỉ khi $\psi(x, f(a)) \in f(p)$, khi và chỉ khi $\mathfrak{N} \models \psi(c, f(a))$. Vậy $f \cup \{(b, c)\}$ là sơ cấp bộ phận.
:::

::: lemma lem:mtyp-extend-many (Cả một tập)
Cho $\mathfrak{N}$ là một cấu trúc $\kappa$-bão hòa, $f \colon A \to N$ là một ánh xạ sơ cấp bộ phận từ $\mathfrak{M}$ tới $\mathfrak{N}$ với $\lvert A \rvert < \kappa$, và $A \subseteq B \subseteq M$ với $\lvert B \rvert \leq \kappa$. Khi đó $f$ mở rộng được thành một ánh xạ sơ cấp bộ phận $g \colon B \to N$. Nếu $\lvert M \rvert \leq \kappa$, thì $f$ mở rộng được thành một phép nhúng sơ cấp từ $\mathfrak{M}$ vào $\mathfrak{N}$.
:::

::: proof
Liệt kê $B \setminus A$ thành $(b_\alpha)_{\alpha < \mu}$ với $\mu \leq \kappa$. Bằng đệ quy theo $\alpha \leq \mu$, ta định nghĩa các ánh xạ sơ cấp bộ phận $f_\alpha$ có miền xác định $A \cup \{b_\beta : \beta < \alpha\}$, sao cho mỗi ánh xạ mở rộng các ánh xạ trước đó. Đặt $f_0 = f$. Với $\alpha < \mu$, miền xác định của $f_\alpha$ có cỡ không vượt quá $\lvert A \rvert + \lvert \alpha \rvert < \kappa$, nên @lem:mtyp-extend-one cho ta $f_{\alpha + 1}$. Tại một số thứ tự giới hạn $\alpha$, lấy $f_\alpha$ là hợp của các ánh xạ trước đó. Hợp này là sơ cấp bộ phận, vì mỗi bộ hữu hạn trong miền xác định của $f_\alpha$ nằm trong miền xác định của một ánh xạ trước đó. Khi đó ta lấy $g = f_\mu$. Một ánh xạ sơ cấp bộ phận có miền xác định $M$ là một phép nhúng sơ cấp.
:::

## Các mô hình thuần nhất và phổ dụng

::: definition def:mtyp-homogeneous (Mô hình thuần nhất và mô hình phổ dụng)
Cho $\mathfrak{M}$ là một $\mathcal{L}$-cấu trúc và $\kappa$ là một bản số vô hạn.

1. Cấu trúc $\mathfrak{M}$ là *$\kappa$-thuần nhất* nếu với mỗi ánh xạ sơ cấp bộ phận $f \colon A \to M$ từ $\mathfrak{M}$ tới $\mathfrak{M}$ thỏa mãn $\lvert A \rvert < \kappa$ và mỗi $b \in M$, có một $c \in M$ sao cho $f \cup \{(b, c)\}$ là sơ cấp bộ phận. Cấu trúc này là một **mô hình thuần nhất** nếu tính chất ấy đúng với mỗi $f$ như vậy thỏa mãn $\lvert A \rvert < \lvert M \rvert$.
2. Cấu trúc $\mathfrak{M}$ là một **mô hình phổ dụng** nếu mỗi $\mathcal{L}$-cấu trúc $\mathfrak{N} \equiv \mathfrak{M}$ thỏa mãn $\lvert N \rvert \leq \lvert M \rvert$ có một phép nhúng sơ cấp vào $\mathfrak{M}$.
:::

::: pitfall pit:mtyp-two-homogeneous (Hai nghĩa của từ thuần nhất)
Chương 9 gọi một cấu trúc là siêu thuần nhất (ultrahomogeneous) nếu mỗi đẳng cấu giữa các cấu trúc con hữu hạn sinh mở rộng được thành một tự đẳng cấu. Một số sách gọi tính chất này là thuần nhất (homogeneous). Khái niệm ấy nói về các ánh xạ bảo toàn các công thức không có lượng từ, còn khái niệm của ta nói về các ánh xạ bảo toàn mọi công thức. Trong một ngôn ngữ chỉ có ký hiệu quan hệ và với một lý thuyết có tính chất khử lượng từ, hai loại ánh xạ này trùng nhau khi miền xác định hữu hạn. Với các lý thuyết khác, hai khái niệm có thể khác nhau.
:::

Một ánh xạ sơ cấp bộ phận từ một mô hình thuần nhất tới chính mô hình ấy, có miền xác định nhỏ hơn mô hình, mở rộng được thành một tự đẳng cấu, nhờ một phép tiến lùi có độ dài $\lvert M \rvert$.

::: proposition prop:mtyp-homogeneous-automorphism (Tự đẳng cấu của một mô hình thuần nhất)
Cho $\mathfrak{M}$ là một mô hình thuần nhất vô hạn và $f \colon A \to M$ là một ánh xạ sơ cấp bộ phận từ $\mathfrak{M}$ tới $\mathfrak{M}$ với $\lvert A \rvert < \lvert M \rvert$. Khi đó $f$ mở rộng được thành một tự đẳng cấu của $\mathfrak{M}$.
:::

::: proof
Đặt $\lambda = \lvert M \rvert$ và liệt kê $M$ thành $(m_\alpha)_{\alpha < \lambda}$. Bằng đệ quy, ta định nghĩa các ánh xạ sơ cấp bộ phận $f_\alpha$ với $\alpha \leq \lambda$, sao cho mỗi ánh xạ mở rộng các ánh xạ trước đó, và $\operatorname{dom} f_\alpha$ gồm $A$ và nhiều nhất hai phần tử nữa cho mỗi $\beta < \alpha$. Đặt $f_0 = f$, và tại các số thứ tự giới hạn, ta lấy hợp. Giả sử đã có $f_\alpha$ với $\alpha < \lambda$. Miền xác định của ánh xạ này có cỡ nhỏ hơn $\lambda$: miền ấy hữu hạn nếu $\lambda = \aleph_0$, và có cỡ không vượt quá $\lvert A \rvert + \lvert \alpha \rvert + \aleph_0 < \lambda$ trong trường hợp còn lại. Tính thuần nhất mở rộng $f_\alpha$ thành một ánh xạ $h$ có $m_\alpha$ trong miền xác định. Ánh xạ ngược $h^{-1}$ là sơ cấp bộ phận từ $\mathfrak{M}$ tới $\mathfrak{M}$, với miền xác định có cỡ nhỏ hơn $\lambda$. Tính thuần nhất mở rộng $h^{-1}$ thành một ánh xạ $k$ có $m_\alpha$ trong miền xác định. Đặt $f_{\alpha + 1} = k^{-1}$. Ánh xạ này mở rộng $f_\alpha$, và $m_\alpha$ nằm trong cả miền xác định lẫn tập giá trị của $f_{\alpha + 1}$. Ánh xạ $f_\lambda$ là sơ cấp bộ phận từ $M$ lên toàn bộ $M$, nên là một tự đẳng cấu.
:::

::: theorem thm:mtyp-homogeneous-universal (Bão hòa nghĩa là thuần nhất và phổ dụng)
Cho $\mathfrak{M}$ là một $\mathcal{L}$-cấu trúc với $\lvert M \rvert \geq \lvert \mathcal{L} \rvert$. Khi đó $\mathfrak{M}$ là bão hòa khi và chỉ khi $\mathfrak{M}$ là thuần nhất và phổ dụng.
:::

::: proof
Đặt $\lambda = \lvert M \rvert$. Bản số này vô hạn, vì $\lvert \mathcal{L} \rvert$ vô hạn.

*Từ bão hòa suy ra thuần nhất và phổ dụng.* Tính thuần nhất chính là @lem:mtyp-extend-one với $\mathfrak{N} = \mathfrak{M}$ và $\kappa = \lambda$. Cho $\mathfrak{N} \equiv \mathfrak{M}$ với $\lvert N \rvert \leq \lambda$. Ánh xạ rỗng là sơ cấp bộ phận từ $\mathfrak{N}$ tới $\mathfrak{M}$, và @lem:mtyp-extend-many với $A = \emptyset$, $B = N$ và $\kappa = \lambda$ cho ta một phép nhúng sơ cấp từ $\mathfrak{N}$ vào $\mathfrak{M}$.

*Từ thuần nhất và phổ dụng suy ra bão hòa.* Cho $A \subseteq M$ với $\lvert A \rvert < \lambda$ và $p \in S_1(A)$. Theo @prop:mtyp-realize, có một $c$ trong một mở rộng sơ cấp $\mathfrak{N}'$ của $\mathfrak{M}$ thực hiện $p$. Vì $\lvert A \cup \{c\} \rvert + \lvert \mathcal{L} \rvert \leq \lambda \leq \lvert N' \rvert$, @thm:mstr-downward cho ta $\mathfrak{N} \preccurlyeq \mathfrak{N}'$ với $A \cup \{c\} \subseteq N$ và $\lvert N \rvert = \lambda$. Khi đó $\mathfrak{N} \equiv \mathfrak{N}' \equiv \mathfrak{M}$, nên tính phổ dụng cho ta một phép nhúng sơ cấp $g \colon \mathfrak{N} \to \mathfrak{M}$. Với một bộ $a$ trong $A$, ta có
$$ \mathfrak{M} \models \varphi(a) \iff \mathfrak{N}' \models \varphi(a) \iff \mathfrak{N} \models \varphi(a) \iff \mathfrak{M} \models \varphi(g(a)) . $$
Vậy ánh xạ $h \colon g(a) \mapsto a$ trên $g(A)$ là sơ cấp bộ phận từ $\mathfrak{M}$ tới $\mathfrak{M}$, và $\lvert g(A) \rvert < \lambda$. Tính thuần nhất cho ta một $d \in M$ sao cho $h \cup \{(g(c), d)\}$ là sơ cấp bộ phận. Cho $\varphi(x, a) \in p$. Khi đó $\mathfrak{N} \models \varphi(c, a)$, nên $\mathfrak{M} \models \varphi(g(c), g(a))$, và do đó $\mathfrak{M} \models \varphi(d, a)$. Vậy $d$ thực hiện $p$.
:::

## Tính duy nhất của các mô hình bão hòa

::: theorem thm:mtyp-saturated-unique (Tính duy nhất của mô hình bão hòa)
Cho $\mathfrak{M}$ và $\mathfrak{N}$ là hai mô hình bão hòa vô hạn thỏa mãn $\mathfrak{M} \equiv \mathfrak{N}$ và $\lvert M \rvert = \lvert N \rvert$. Khi đó $\mathfrak{M} \cong \mathfrak{N}$. Hơn nữa, mỗi ánh xạ sơ cấp bộ phận $f \colon A \to N$ từ $\mathfrak{M}$ tới $\mathfrak{N}$ thỏa mãn $\lvert A \rvert < \lvert M \rvert$ mở rộng được thành một đẳng cấu.
:::

::: proof
Chứng minh của @prop:mtyp-homogeneous-automorphism vẫn dùng được với hai cấu trúc. Đặt $\lambda = \lvert M \rvert$. Liệt kê $M$ thành $(m_\alpha)_{\alpha < \lambda}$ và $N$ thành $(n_\alpha)_{\alpha < \lambda}$. Ở bước $\alpha$, ta mở rộng $f_\alpha$ tới $m_\alpha$ bằng @lem:mtyp-extend-one với cấu trúc đích $\mathfrak{N}$. Sau đó ta mở rộng ánh xạ ngược, một ánh xạ sơ cấp bộ phận từ $\mathfrak{N}$ tới $\mathfrak{M}$, tới $n_\alpha$ bằng cùng bổ đề ấy với cấu trúc đích $\mathfrak{M}$, rồi lại lấy ánh xạ ngược. Hợp của các ánh xạ là một ánh xạ sơ cấp bộ phận từ $M$ lên toàn bộ $N$, nên là một đẳng cấu. Với phần thứ nhất, ta bắt đầu từ ánh xạ rỗng, là sơ cấp bộ phận vì $\mathfrak{M} \equiv \mathfrak{N}$.
:::

Định lý giải thích @thm:ulpr-isomorphic-ch. Dưới giả thuyết continuum, hai siêu lũy thừa ở đó có $\aleph_1$ phần tử, là $\aleph_1$-bão hòa theo @thm:ulpr-countable-saturation, và thỏa mãn cùng các câu. Vậy cả hai là bão hòa và có cỡ $\aleph_1$, nên đẳng cấu với nhau. @fig:mtyp-back-forth cho thấy các bước đầu tiên của phép tiến lùi.

::: figure fig:mtyp-back-forth {fig=f8-mtyp-back-forth width=0.9}
Ba bước của phép tiến lùi giữa hai mô hình bão hòa. Một bước tiến lấy phần tử tiếp theo của $\mathfrak{M}$ và tìm trong $\mathfrak{N}$ một phần tử tương ứng thực hiện ảnh của kiểu của phần tử ấy. Một bước lùi làm tương tự, xuất phát từ $\mathfrak{N}$. Hình vẽ cho thấy các giai đoạn hữu hạn; cách xây dựng thật có $\lvert M \rvert$ bước và lấy hợp tại các số thứ tự giới hạn.
:::

## Các mô hình thuần nhất đếm được

Khi các mô hình đếm được, các kiểu trên tập rỗng quyết định các mô hình thuần nhất.

::: proposition prop:mtyp-homogeneous-unique (Các mô hình thuần nhất đếm được)
Cho $\mathfrak{M}$ và $\mathfrak{N}$ là hai mô hình thuần nhất đếm được. Giả sử với mỗi $n \geq 1$, các kiểu $\operatorname{tp}(a)$ của các bộ $a \in M^n$ là đúng các kiểu $\operatorname{tp}(b)$ của các bộ $b \in N^n$. Khi đó $\mathfrak{M} \cong \mathfrak{N}$.
:::

::: proof
*Trường hợp hữu hạn.* Cho $M = \{m_1, \dots, m_k\}$ với các $m_i$ đôi một khác nhau. Kiểu của $m = (m_1, \dots, m_k)$ chứa công thức $\forall y \, (y = x_1 \vee \dots \vee y = x_k)$, và được một bộ $b$ thực hiện trong $\mathfrak{N}$. Khi đó $N = \{b_1, \dots, b_k\}$, và $m_i \mapsto b_i$ là một ánh xạ sơ cấp bộ phận từ $M$ lên toàn bộ $N$, nên là một đẳng cấu. Nếu $N$ hữu hạn, thì $M$ hữu hạn, theo cùng lập luận ấy.

*Trường hợp vô hạn.* Một ánh xạ $a \mapsto b$ giữa hai bộ hữu hạn là sơ cấp bộ phận từ $\mathfrak{M}$ tới $\mathfrak{N}$ khi và chỉ khi $\operatorname{tp}(a) = \operatorname{tp}(b)$. Ánh xạ rỗng là sơ cấp bộ phận: một câu đúng trong $\mathfrak{M}$ thuộc mỗi $\operatorname{tp}(a)$, và các kiểu này được thực hiện trong $\mathfrak{N}$.

*Bước tiến.* Cho $\operatorname{tp}(a) = \operatorname{tp}(b)$ và $c \in M$. Có một bộ $(b', d')$ trong $N$ thực hiện $\operatorname{tp}(a, c)$. Khi đó $\operatorname{tp}(b') = \operatorname{tp}(a) = \operatorname{tp}(b)$, nên $b' \mapsto b$ là sơ cấp bộ phận từ $\mathfrak{N}$ tới $\mathfrak{N}$, với miền xác định hữu hạn. Vì $\mathfrak{N}$ thuần nhất, ánh xạ này mở rộng được bằng $d' \mapsto d$ với một $d \in N$ nào đó. Khi đó $\operatorname{tp}(b, d) = \operatorname{tp}(b', d') = \operatorname{tp}(a, c)$.

*Bước lùi.* Giả thiết đối xứng theo $\mathfrak{M}$ và $\mathfrak{N}$, nên cùng lập luận ấy, với tính thuần nhất của $\mathfrak{M}$, mở rộng ánh xạ sao cho tập giá trị chứa thêm một phần tử cho trước của $N$.

Ta liệt kê $M$ và $N$, rồi luân phiên dùng bước tiến và bước lùi cho phần tử đầu tiên chưa được xét. Hợp của các ánh xạ hữu hạn là sơ cấp bộ phận từ $M$ lên toàn bộ $N$, nên là một đẳng cấu.
:::

Giả thiết chỉ đòi hỏi về các kiểu trên $\emptyset$, và Chương 8 đếm các kiểu này.

::: check chk:mtyp-homogeneous

1. Chỉ ra rằng mỗi tập vô hạn, trong ngôn ngữ rỗng, là một mô hình thuần nhất.
2. Trong chứng minh của @thm:mtyp-homogeneous-universal, vì sao ta lấy $\mathfrak{N}$ có cỡ không vượt quá $\lvert M \rvert$?
3. Cho $\mathfrak{M} = (\mathbb{Q}, <)$ và $f \colon \{0, 1\} \to \mathbb{Q}$ với $f(0) = 5$ và $f(1) = 7$. Ánh xạ $f$ có phải là sơ cấp bộ phận không? Mở rộng $f$ tới $\frac{1}{2}$ và tới $3$.
:::
