---
title: Mở rộng và bậc
source: content/A5-galois-theory/01-field-extensions/02-fext-extensions.md
source_hash: "58a1f4fb"
translator: agent
reviewed_by: ""
---

Trong mỗi trường của @sec:fext-examples, một trường nhỏ hơn nằm bên trong một trường lớn hơn, và trường lớn hơn là một không gian vectơ trên trường nhỏ hơn. Mục này đặt tên cho cặp đó và cho các trường nằm giữa hai đầu của nó.

## Mở rộng trường

::: definition def:fext-extension (Mở rộng trường)
Một **trường con** của một trường $L$ là một tập con $K$ chứa $0$ và $1$ và đóng với phép cộng, phép lấy số đối, phép nhân và phép lấy nghịch đảo của các phần tử khác không. Một **mở rộng trường** $L/K$ là một trường $L$ cùng với một trường con $K$. Ta đọc $L/K$ là “$L$ trên $K$”, và ta gọi $L$ là một mở rộng của $K$.
:::

::: lean def:fext-extension
:::

Dấu gạch chéo không phải là một phép lấy thương. Một trường con là một trường với các phép toán của $L$, và mọi trường con của $L$ đều chứa trường nguyên tố của $L$, một bản sao của $\mathbb{Q}$ hoặc của $\mathbb{F}_p$ (A2, @sec:fld-fields). Vậy mọi trường đều là một mở rộng của trường nguyên tố của nó.

::: example ex:fext-extension-examples (Các mở rộng)
1. $\mathbb{C}/\mathbb{R}$, $\mathbb{R}/\mathbb{Q}$ và $\mathbb{C}/\mathbb{Q}$.
2. $\mathbb{Q}(\sqrt 2)/\mathbb{Q}$, $\mathbb{Q}(\sqrt 2, \sqrt 3)/\mathbb{Q}(\sqrt 2)$ và $\mathbb{Q}(\sqrt[3]{2})/\mathbb{Q}$ của @sec:fext-examples.
3. $\mathbb{F}_4/\mathbb{F}_2$, trong đó $\mathbb{F}_2$ là trường con $\{0, 1\}$ của $\mathbb{F}_4$.
4. Trường $K(x)$ các hàm hữu tỉ $f/g$ với $f, g \in K[x]$ và $g \neq 0$, tức là trường các thương của $K[x]$ (A4, @def:idom-field-of-fractions), là một mở rộng của $K$, trường này nằm bên trong nó dưới dạng các hàm hằng.
5. Không phải là một mở rộng: $\mathbb{Z} \subset \mathbb{Q}$, vì $\mathbb{Z}$ không phải là một trường.
:::

Thường thì trường nhỏ hơn không phải là một tập con của trường lớn hơn mà được gửi vào nó. Trong $\mathbb{F}_2[x]/(x^2 + x + 1)$ các phần tử của $\mathbb{F}_2$ là các lớp của các hằng số, không phải chính các hằng số. Mệnh đề tiếp theo chỉ ra rằng ta không mất gì khi đồng nhất $K$ với ảnh của nó.

::: proposition prop:fext-hom-injective (Đồng cấu giữa các trường là đơn ánh)
Cho $K$ và $L$ là các trường. Mọi đồng cấu vành $\sigma \colon K \to L$ đều là đơn ánh, và ảnh $\sigma(K)$ của nó là một trường con của $L$ đẳng cấu với $K$.
:::

::: proof
Hạt nhân của $\sigma$ là một iđêan của $K$. Một trường chỉ có các iđêan $(0)$ và $K$ (A4, @sec:rng-ideals). Hạt nhân không phải là $K$, vì $\sigma(1) = 1 \neq 0$. Vậy nó là $(0)$, và $\sigma$ là đơn ánh. Ảnh đóng với phép cộng, phép nhân và phép lấy số đối. Nó đóng với phép lấy nghịch đảo vì $\sigma(a)\sigma(a^{-1}) = \sigma(1) = 1$.
:::

::: lean prop:fext-hom-injective
:::

Vậy một đồng cấu $K \to L$ làm $L$ thành một mở rộng của một bản sao của $K$, và ta xem nó là một mở rộng của $K$. Phép dựng của A4, @thm:rquo-adjoin-root, là ví dụ chính: với một $f \in K[x]$ bất khả quy, trường $K[x]/(f)$ là một mở rộng của $K$ trong đó $f$ có một nghiệm.

## Bậc

Một mở rộng $L/K$ làm $L$ thành một không gian vectơ trên $K$: ta cộng các phần tử của $L$, và nhân chúng với các phần tử của $K$. A2 đã định nghĩa [[extension-degree|bậc của mở rộng]] là số chiều $[L : K] = \dim_K L$ (A2, @def:fld-extension-degree).

::: definition def:fext-finite (Mở rộng hữu hạn)
Một mở rộng $L/K$ là một **mở rộng hữu hạn** khi $[L : K]$ hữu hạn. Nếu không, ta viết $[L : K] = \infty$, và mở rộng là vô hạn.
:::

::: lean def:fext-finite
:::

Chữ “hữu hạn” nói về số chiều, không nói về số phần tử: $\mathbb{Q}(\sqrt 2)/\mathbb{Q}$ là một mở rộng hữu hạn của các trường vô hạn.

::: example ex:fext-degrees (Các bậc)
1. $[\mathbb{C} : \mathbb{R}] = 2$, với cơ sở $1$, $i$.
2. $[\mathbb{Q}(\sqrt 2) : \mathbb{Q}] = 2$, $[\mathbb{Q}(\sqrt 2, \sqrt 3) : \mathbb{Q}] = 4$ và $[\mathbb{Q}(\sqrt[3]{2}) : \mathbb{Q}] = 3$, với các cơ sở của @sec:fext-examples.
3. $[\mathbb{F}_4 : \mathbb{F}_2] = 2$, với cơ sở $1$, $\alpha$.
4. $[\mathbb{R} : \mathbb{Q}] = \infty$. A2 đã chứng minh nhiều hơn: mọi cơ sở của $\mathbb{R}$ trên $\mathbb{Q}$ đều không đếm được (A2, @prop:fld-r-over-q).
5. $[K(x) : K] = \infty$, vì các lũy thừa $1, x, x^2, \dots$ độc lập tuyến tính trên $K$.
:::

::: proposition prop:fext-degree-one (Bậc một)
$[L : K] = 1$ khi và chỉ khi $L = K$.
:::

::: proof
Nếu $L = K$, thì $\{1\}$ là một cơ sở. Nếu $[L : K] = 1$, thì $\{1\}$ là một cơ sở, vì $1 \neq 0$ và số chiều là 1. Vậy mọi phần tử của $L$ đều là $c \cdot 1 = c$ với $c \in K$.
:::

::: lean prop:fext-degree-one
:::

A2 đã dùng bậc để đếm các phần tử: một trường hữu hạn $F$ có đặc số $p$ có $p^n$ phần tử, trong đó $n = [F : \mathbb{F}_p]$ (A2, @prop:fld-finite-field-size). Chương 5 chỉ ra rằng một trường có $p^n$ phần tử tồn tại với mỗi số nguyên tố $p$ và mỗi $n \geq 1$.

## Trường trung gian

::: definition def:fext-intermediate (Trường trung gian)
Cho $L/K$ là một mở rộng. Một **trường trung gian** của $L/K$ là một trường con $E$ của $L$ với $K \subseteq E \subseteq L$. Các trường trung gian, được sắp thứ tự theo quan hệ bao hàm, tạo thành **dàn các trường trung gian** của $L/K$.
:::

::: lean def:fext-intermediate
:::

Hai đầu $K$ và $L$ là các trường trung gian. Giao của một tập bất kỳ các trường trung gian lại là một trường trung gian, vì mỗi điều kiện của @def:fext-intermediate đúng trong từng trường của tập đó. Vậy hai trường trung gian $E$ và $F$ có một trường trung gian lớn nhất nằm dưới cả hai, là $E \cap F$. Chúng cũng có một trường trung gian nhỏ nhất nằm trên cả hai, là giao của mọi trường con chứa $E$ và $F$. @sec:fext-tower gọi nó là trường hợp thành $EF$. Hai phép toán này làm tập các trường trung gian thành một dàn, theo nghĩa của [[subgroup-lattice|dàn các nhóm con]] của A3 (A3, @sec:cos-lattice).

::: example ex:fext-sqrt23-lattice (Năm trường trung gian)
Mở rộng $\mathbb{Q}(\sqrt 2, \sqrt 3)/\mathbb{Q}$ có ít nhất năm trường trung gian: $\mathbb{Q}$, $\mathbb{Q}(\sqrt 2)$, $\mathbb{Q}(\sqrt 3)$, $\mathbb{Q}(\sqrt 6)$ và $\mathbb{Q}(\sqrt 2, \sqrt 3)$ (@fig:fext-sqrt2-sqrt3-lattice). Ba trường ở giữa khác nhau. Ví dụ $\sqrt 3 \notin \mathbb{Q}(\sqrt 2)$ theo A2, @ex:fld-tower-sqrt2-sqrt3, và $\sqrt 6 \notin \mathbb{Q}(\sqrt 2)$, vì nếu không thì $\sqrt 3 = \sqrt 6/\sqrt 2$ sẽ nằm trong nó. @exr:fext-sqrt6-sqrt3 xử lý cặp thứ ba. Mỗi trường trong ba trường có bậc 2 trên $\mathbb{Q}$, và @sec:fext-tower chỉ ra rằng mọi trường trung gian khác hai đầu đều có bậc 2. Chương 6 chứng minh rằng không có trường trung gian nào khác.
:::

::: figure fig:fext-sqrt2-sqrt3-lattice {fig=a5-fext-sqrt2-sqrt3-lattice width=0.6}
Năm trường trung gian của $\mathbb{Q}(\sqrt 2, \sqrt 3)/\mathbb{Q}$ dưới dạng một hình thoi, với trường lớn hơn ở trên. Mỗi cạnh là một phép bao hàm bậc 2, được viết trên cạnh. Ba trường của hàng giữa giao nhau tại $\mathbb{Q}$, và hai trường bất kỳ trong chúng sinh ra cả trường.
:::

Không phải dàn các trường trung gian nào cũng nhỏ như vậy. Mở rộng $\mathbb{R}/\mathbb{Q}$ có không đếm được trường trung gian, ví dụ các trường $\mathbb{Q}(t)$ với các số siêu việt $t$ của @sec:fext-algebraic. Chương 4 chứng minh rằng một mở rộng hữu hạn trong đặc số 0 chỉ có hữu hạn trường trung gian. Lý thuyết Galois tính dàn này cho nhiều mở rộng hữu hạn, như ảnh phản chiếu của một dàn các nhóm con.

::: pitfall pit:fext-quotient-slash (Dấu gạch chéo không phải là phép lấy thương)
Ký hiệu $L/K$ trông giống thương $G/H$ của A3 hay $R/I$ của A4, nhưng nó chỉ là một tên gọi cho cặp trường. Một trường không có iđêan nào ngoài $(0)$ và chính nó, nên “$L$ chia cho $K$” không có nghĩa. Bậc $[L : K]$ là một số chiều, và nó không phải là số phần tử của một thương.
:::

::: check chk:fext-extensions
1. $\mathbb{Q}(i)$ có phải là một trường con của $\mathbb{R}$ không? Của $\mathbb{C}$ thì sao?
2. $[\mathbb{C} : \mathbb{C}]$ bằng bao nhiêu? $[\mathbb{Q}(\sqrt 2) : \mathbb{Q}(\sqrt 2)]$ bằng bao nhiêu?
3. Hãy nêu một mở rộng trường bậc 2 trong đó cả hai trường đều hữu hạn.
4. Vì sao $\mathbb{Q}(\sqrt 2) \cap \mathbb{Q}(\sqrt 3) = \mathbb{Q}$?
:::
