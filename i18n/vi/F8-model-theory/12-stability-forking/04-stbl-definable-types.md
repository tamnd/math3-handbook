---
title: "Kiểu định nghĩa được và lý thuyết ổn định"
source: content/F8-model-theory/12-stability-forking/04-stbl-definable-types.md
source_hash: "3dfb0944"
translator: agent
reviewed_by: ""
---

Bây giờ ta giả sử mọi công thức đều ổn định. Khi đó ta biết một kiểu đầy đủ nhờ một danh sách các công thức theo các tham số của nó.

::: definition def:stbl-definable-type (Kiểu định nghĩa được)
Cho $\mathfrak{M} \models T$, $A \subseteq M$ và $p \in S_n(A)$. Kiểu $p$ là một **kiểu định nghĩa được** nếu với mỗi $\mathcal{L}$-công thức $\varphi(x, y)$, có một $\mathcal{L}(A)$-công thức $d_p \varphi(y)$ sao cho với mọi bộ $b$ trong $A$
$$ \varphi(x, b) \in p \quad \text{khi và chỉ khi} \quad \mathfrak{M} \models d_p \varphi(b) . $$
:::

Công thức $d_p \varphi$ không chứa $x$. Nó là một câu hỏi chỉ về tham số. Nếu $A = M$ là một mô hình, thì $d_p \varphi$ là duy nhất, sai khác một phép tương đương: hai công thức như vậy định nghĩa cùng một tập con của $\mathfrak{M}$, nên chúng tương đương trong $\mathfrak{M}$ và trong mỗi mở rộng sơ cấp. Trên một tập $A$ nhỏ hơn, điều này có thể sai, vì điều kiện chỉ nói về các bộ trong $A$.

::: example ex:stbl-classes (Ba loại kiểu và các định nghĩa của chúng)
Cho $E$ là một quan hệ tương đương có vô hạn lớp, tất cả đều vô hạn, trên một tập đếm được $M$. Theo @ex:morr-stable-examples, trong $S_1(M)$ có ba loại kiểu. Sau đây là các định nghĩa của chúng cho hai công thức $x = y$ và $x \mathrel{E} y$.

| Kiểu $p$ | $d_p(x = y)$ | $d_p(x \mathrel{E} y)$ |
|---|---|---|
| kiểu của một phần tử $m \in M$ | $y = m$ | $y \mathrel{E} m$ |
| một phần tử mới trong lớp của $m$ | $y \neq y$ | $y \mathrel{E} m$ |
| một phần tử của một lớp mới | $y \neq y$ | $y \neq y$ |

Có vô hạn đếm được kiểu: mỗi phần tử của $M$ cho một kiểu, mỗi lớp cho một kiểu, và còn thêm một kiểu nữa. @fig:stbl-definable cho thấy loại thứ hai.
:::

::: figure fig:stbl-definable {fig=f8-stbl-definable width=0.72}
Kiểu $p$ của một phần tử mới $a$ trong lớp của $m$. Các lớp là các hàng. Tập được tô màu là định nghĩa: nó gồm các $b \in M$ có $(x \mathrel{E} b) \in p$. Hình vẽ cho thấy bốn lớp, mỗi lớp có vài điểm. Cả số lớp lẫn số điểm của mỗi lớp đều vô hạn.
:::

## Số các kiểu đầy đủ

Nhắc lại từ Mục 10.4 rằng $T$ là $\kappa$-ổn định nếu $\lvert S_1(A) \rvert \leq \kappa$ với mỗi tập con $A$ của một mô hình thỏa mãn $\lvert A \rvert \leq \kappa$.

::: theorem thm:stbl-stable-theories (Các lý thuyết ổn định)
Cho $T$ là một lý thuyết đầy đủ có mô hình vô hạn. Các khẳng định sau tương đương.

1. Lý thuyết $T$ ổn định.
2. Mỗi kiểu $p \in S_n(A)$ định nghĩa được, với mỗi tập con $A$ của một mô hình của $T$ và mỗi $n \geq 1$.
3. Ta có $\lvert S_n(A) \rvert \leq (\lvert A \rvert + \lvert \mathcal{L} \rvert)^{\lvert \mathcal{L} \rvert}$ với mỗi tập con $A$ của một mô hình của $T$ và mỗi $n \geq 1$.
4. Lý thuyết $T$ là $\kappa$-ổn định với một bản số vô hạn $\kappa$ nào đó.
:::

::: proof
*Từ 1 suy ra 2.* Cho $p \in S_n(A)$ và cho $\varphi(x, y)$ là một công thức. Các công thức $\varphi(x, b)$ và $\neg \varphi(x, b)$ thuộc $p$ với $b$ trong $A$ tạo thành một φ-kiểu trên $A$. Theo phần 5 của @thm:stbl-equivalents, φ-kiểu này có một định nghĩa bằng một $\mathcal{L}(A)$-công thức. Công thức đó là $d_p \varphi$.

*Từ 2 suy ra 3.* Một kiểu $p \in S_n(A)$ được xác định bởi hàm đưa mỗi công thức $\varphi(x, y)$ tới $d_p \varphi$. Có nhiều nhất $\lvert \mathcal{L} \rvert$ công thức $\varphi$, và có nhiều nhất $\lvert A \rvert + \lvert \mathcal{L} \rvert$ công thức trên $A$. Vậy có nhiều nhất $(\lvert A \rvert + \lvert \mathcal{L} \rvert)^{\lvert \mathcal{L} \rvert}$ hàm như thế.

*Từ 3 suy ra 4.* Đặt $\kappa = 2^{\lvert \mathcal{L} \rvert}$. Nếu $\lvert A \rvert \leq \kappa$, thì $\lvert S_1(A) \rvert \leq \kappa^{\lvert \mathcal{L} \rvert} = 2^{\lvert \mathcal{L} \rvert \cdot \lvert \mathcal{L} \rvert} = \kappa$, theo @prop:crd-power-laws và @thm:crd-hessenberg.

*Từ 4 suy ra 1.* Giả sử $\varphi(x, y)$ có tính chất thứ tự, và cho $\kappa$ là một bản số vô hạn bất kỳ. Ta tìm một tập $A$ với $\lvert A \rvert \leq \kappa$ sao cho có nhiều hơn $\kappa$ kiểu trên tập này.

Gọi $\mu$ là bản số nhỏ nhất thỏa mãn $2^\mu > \kappa$. Khi đó $\mu$ vô hạn, $\mu \leq \kappa$, và $2^{\lvert \alpha \rvert} \leq \kappa$ với mỗi $\alpha < \mu$. Gọi $I$ là tập mọi hàm $f \colon \mu \to \{0, 1\}$. Ta sắp thứ tự tập này như các từ trong một cuốn từ điển: $f < g$ nếu $f(\alpha) = 0$ và $g(\alpha) = 1$ tại vị trí đầu tiên $\alpha$ mà chúng khác nhau. Gọi $D$ là tập các hàm trong $I$ bằng $0$ kể từ một vị trí $\alpha < \mu$ nào đó. Với mỗi $\alpha$, có nhiều nhất $2^{\lvert \alpha \rvert} \leq \kappa$ hàm như vậy, nên $\lvert D \rvert \leq \mu \cdot \kappa = \kappa$.

Nếu $f < g$, thì có một $d \in D$ nào đó với $f < d \leq g$. Thật vậy, gọi $\alpha$ là vị trí đầu tiên mà $f$ và $g$ khác nhau. Cho $d$ trùng với $g$ ở trước $\alpha$ và tại $\alpha$, và cho $d$ bằng $0$ ở sau $\alpha$. Khi đó $d \in D$, và $f < d$ vì $d(\alpha) = 1$. Nếu $d \neq g$, thì tại vị trí đầu tiên mà chúng khác nhau, $d$ có giá trị $0$, nên $d < g$.

Theo @lem:stbl-staircases, có các bộ $a_f, b_f$ với $f \in I$ trong một mô hình nào đó sao cho $\varphi(a_f, b_g)$ đúng khi và chỉ khi $f < g$. Gọi $A$ là tập các thành phần của mọi $b_d$ với $d \in D$. Khi đó $\lvert A \rvert \leq \kappa$. Với $f < g$, chọn $d \in D$ thỏa mãn $f < d \leq g$. Khi đó $\varphi(a_f, b_d)$ đúng và $\varphi(a_g, b_d)$ sai. Vậy các bộ $a_f$ có các kiểu khác nhau trên $A$, và có $2^\mu > \kappa$ bộ như thế. Theo @lem:morr-stable-tuples, $T$ không $\kappa$-ổn định.
:::

Thứ tự trong chứng minh này có nhiều hơn $\kappa$ điểm, và tập nhỏ $D$ tách các điểm ấy. Với $\kappa = \aleph_0$, ta có $\mu = \aleph_0$, và hình ảnh ở đây chính là hình ảnh của các số thực và các số hữu tỉ.

Theo phần 3, một lý thuyết ổn định là $\kappa$-ổn định với mỗi $\kappa$ thỏa mãn $\kappa^{\lvert \mathcal{L} \rvert} = \kappa$. Một lý thuyết siêu việt hoàn toàn là $\kappa$-ổn định với $\kappa = \lvert \mathcal{L} \rvert$ (@thm:morr-totally-transcendental), nên nó ổn định theo phần 4. Vậy mọi ví dụ có hạng của Chương 10 đều ổn định: các tập vô hạn, các không gian vectơ, các trường đóng đại số, và các quan hệ tương đương có vô hạn lớp vô hạn. Điều ngược lại sai. @exr:stbl-integers chỉ ra rằng $(\mathbb{Z}, +)$ ổn định và không ω-ổn định. Có hai lớp lớn các lý thuyết ổn định đòi hỏi nhiều kiến thức đại số hơn những gì chương này có. Đó là các trường đóng tách được và các môđun trên một vành bất kỳ. Các bài giảng của Chernikov nêu tên cả hai, kèm theo nguồn [@chernikov2015, Ví dụ 2.48].

## Vết của các tập bên ngoài

Cho $\mathfrak{N}$ là một mở rộng sơ cấp của $\mathfrak{M}$ và cho $e$ là một bộ trong $\mathfrak{N}$. Công thức $\varphi(x, e)$ định nghĩa một tập trong $\mathfrak{N}$. Nó cắt ra tập con nào của $\mathfrak{M}$? Nói chung, tập con này là mới. Trong một lý thuyết ổn định thì không phải như vậy.

::: corollary cor:stbl-external (Các tập được định nghĩa từ bên ngoài)
Cho $\varphi(x, y)$ là một công thức ổn định của $T$, cho $\mathfrak{M} \preccurlyeq \mathfrak{N}$ là các mô hình của $T$, và cho $e$ là một bộ trong $\mathfrak{N}$. Khi đó tập $\{a : a \text{ là một bộ trong } M \text{ thỏa mãn } \mathfrak{N} \models \varphi(a, e)\}$ định nghĩa được trong $\mathfrak{M}$ với tham số trong $M$.
:::

::: proof
Theo phần 1 của @prop:stbl-boolean, công thức đối $\varphi^*(y, x)$ ổn định. Bộ $e$ thực hiện đúng một $\varphi^*$-kiểu $p$ trên $M$. Kiểu này chứa $\varphi^*(y, a)$ khi và chỉ khi $\mathfrak{N} \models \varphi(a, e)$. Theo phần 5 của @thm:stbl-equivalents, có một $\mathcal{L}(M)$-công thức $\delta(x)$ sao cho $\varphi^*(y, a) \in p$ khi và chỉ khi $\mathfrak{M} \models \delta(a)$. Vậy $\delta$ định nghĩa tập ấy.
:::

Trong $(\mathbb{Q}, <) \preccurlyeq (\mathbb{R}, <)$, công thức $x < \sqrt{2}$ cắt ra các số hữu tỉ nhỏ hơn $\sqrt{2}$. Tập này không định nghĩa được trong $\mathbb{Q}$. Theo phép khử lượng từ (@thm:dfn-dlo-qe), một tập con định nghĩa được của $\mathbb{Q}$ là một hợp hữu hạn của các điểm và của các khoảng có đầu mút trong $\mathbb{Q} \cup \{-\infty, \infty\}$. Vậy hệ quả này sai với các công thức có tính chất thứ tự.

::: example ex:stbl-curve-type (Một định nghĩa bằng số chiều)
Ta làm việc trong trường $\mathbb{C}$ với $x = (x_1, x_2)$ và cho $\varphi(x, z)$ là $x_1 x_2 = z$. Cho $C \subseteq \mathbb{C}^2$ là một tập định nghĩa được có bậc $1$, và cho $p$ là kiểu trên $\mathbb{C}$ chứa $C$ và có hạng bằng hạng của $C$. Theo phần 1 của @prop:morr-type-formula, có đúng một kiểu như vậy. Kiểu này chứa $\varphi(x, c)$ khi và chỉ khi phần của $C$ có $x_1 x_2 = c$ có cùng hạng với $C$. Điều này cho ta định nghĩa trong mỗi trường hợp.

1. Với điểm $C = \{(a_1, a_2)\}$, định nghĩa là $z = a_1 a_2$.
2. Hypebol $C$ có phương trình $x_1 x_2 = 1$ có hạng $1$. Phần có $x_1 x_2 = c$ là $C$ hoặc rỗng, nên định nghĩa là $z = 1$.
3. Với đường chéo $x_1 = x_2$, phần ấy được cho bởi $x_1^2 = c$. Nó có nhiều nhất hai điểm, nên không có $c$ nào thích hợp, và định nghĩa là $z \neq z$.
4. Với $C = \mathbb{C}^2$ có hạng $2$, mỗi phần $x_1 x_2 = c$ có hạng $1$. Vậy định nghĩa lại là $z \neq z$.

Có một song ánh định nghĩa được giữa hypebol và $\mathbb{C} \setminus \{0\}$, và giữa đường chéo và $\mathbb{C}$. Vậy cả hai có bậc $1$. Mặt phẳng cũng có bậc $1$. Theo @cor:morr-transcendence-degree, kiểu duy nhất trên $\mathbb{C}$ có hạng $2$ là kiểu của hai phần tử độc lập đại số.
:::

::: check chk:stbl-definable-types

1. Cho $\mathfrak{M}$ là một tập vô hạn trong ngôn ngữ rỗng. Nêu $d_p(x = y)$ với mỗi $p \in S_1(M)$.
2. Cho $T$ ổn định trong một ngôn ngữ đếm được. Với một tập đếm được $A$, tập $S_1(A)$ có thể có nhiều nhất bao nhiêu kiểu? Còn với một tập $A$ có cỡ $2^{\aleph_0}$ thì sao?
3. Trong @ex:stbl-curve-type, cho $C$ là đường thẳng $x_1 = 0$. Tìm định nghĩa của $p$ cho $\varphi$.
:::
