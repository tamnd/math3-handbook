---
title: Phạm trù mới từ phạm trù cũ
source: content/F6-category-theory/01-categories/06-cat-constructions.md
source_hash: "57e9064f"
translator: agent
reviewed_by: ""
---

Nhóm có nhóm con, tích và thương, và mỗi cách dựng tạo ra nhóm mới từ các nhóm cũ. Phạm trù cũng có các cách dựng. Mục này đưa ra bốn cách: phạm trù đối, tích của hai phạm trù, phạm trù lát cắt trên một vật, và các phạm trù con. Cách thứ nhất còn cho một quy tắc giúp giảm một nửa công việc trong phần còn lại của cuốn sách.

## Phạm trù đối

::: definition def:cat-opposite (Phạm trù đối)
Cho $\mathcal{C}$ là một phạm trù. **Phạm trù đối** $\mathcal{C}^{\mathrm{op}}$ có cùng các vật như $\mathcal{C}$ và có các tập hom $\mathcal{C}^{\mathrm{op}}(X, Y) = \mathcal{C}(Y, X)$. Ký hiệu $f^{\mathrm{op}} \colon Y \to X$ là cấu xạ của $\mathcal{C}^{\mathrm{op}}$ cho bởi $f \colon X \to Y$. Hợp thành là $f^{\mathrm{op}} \circ g^{\mathrm{op}} = (g \circ f)^{\mathrm{op}}$, và cấu xạ đồng nhất của $X$ là $1_X^{\mathrm{op}}$.
:::

::: lean def:cat-opposite
:::

Các tiên đề của $\mathcal{C}^{\mathrm{op}}$ là các tiên đề của $\mathcal{C}$ đọc theo chiều ngược lại. Chẳng hạn, tính kết hợp trong $\mathcal{C}^{\mathrm{op}}$ là
$$ f^{\mathrm{op}} \circ (g^{\mathrm{op}} \circ h^{\mathrm{op}}) = (h \circ g \circ f)^{\mathrm{op}} = (f^{\mathrm{op}} \circ g^{\mathrm{op}}) \circ h^{\mathrm{op}} . $$
Lấy phạm trù đối hai lần thì được lại $\mathcal{C}$: $(\mathcal{C}^{\mathrm{op}})^{\mathrm{op}} = \mathcal{C}$.

::: example ex:cat-opposite (Các phạm trù đối)
1. Phạm trù đối của phạm trù của một tiền thứ tự $\le$ là phạm trù của thứ tự ngược $\ge$. @fig:cat-opposite vẽ $\mathsf{3}$ và $\mathsf{3}^{\mathrm{op}}$.
2. Phạm trù đối của $\mathsf{B}M$ là $\mathsf{B}$ của vị nhóm đối $M^{\mathrm{op}}$, có phép nhân $a * b = ba$. Với một nhóm $G$, ánh xạ $g \mapsto g^{-1}$ đặt $G^{\mathrm{op}}$ tương ứng với $G$, vì $(gh)^{-1} = h^{-1} g^{-1}$.
3. Phạm trù đối của $\mathrm{Mat}_K$ biến một ma trận $A \colon m \to n$ thành $A^{\mathrm{op}} \colon n \to m$. Phép chuyển vị $A \mapsto A^{T}$ cũng đi từ $n$ đến $m$, và $(BA)^T = A^T B^T$. Vậy $\mathrm{Mat}_K^{\mathrm{op}}$ có cùng hình dạng với $\mathrm{Mat}_K$.
4. Một cấu xạ $X \to Y$ của $\mathsf{Set}^{\mathrm{op}}$ là một hàm $Y \to X$. Phạm trù này không có cùng hình dạng với $\mathsf{Set}$. Chương 3 chứng minh rằng $\mathsf{FinSet}^{\mathrm{op}}$ có hình dạng của phạm trù các đại số Boole hữu hạn, bằng cách gửi $X$ đến tập lũy thừa của nó.
:::

::: figure fig:cat-opposite {fig=f6-cat-opposite width=0.85}
Phạm trù $\mathsf{3}$ và phạm trù đối của nó. Bên trái: $a \colon 0 \to 1$, $b \colon 1 \to 2$ và $b \circ a$. Bên phải: cùng các vật, với mọi mũi tên bị đảo chiều; hợp thành của $b^{\mathrm{op}}$ rồi đến $a^{\mathrm{op}}$ là $a^{\mathrm{op}} \circ b^{\mathrm{op}} = (b \circ a)^{\mathrm{op}}$. Chương trình kiểm tra rằng đảo chiều mọi mũi tên của $\mathsf{3}$ cho phạm trù của thứ tự $2 < 1 < 0$.
:::

## Tính đối ngẫu

Một phát biểu về phạm trù là một phát biểu dựng từ các vật, cấu xạ, nguồn, đích, hợp thành và cấu xạ đồng nhất. *Phát biểu đối ngẫu* của nó là phát biểu ta nhận được khi đảo chiều mọi mũi tên: ta đổi chỗ nguồn với đích và thay mỗi hợp thành $g \circ f$ bằng $f \circ g$. Chẳng hạn:

| Phát biểu | Phát biểu đối ngẫu |
| --- | --- |
| $f$ là một đơn cấu | $f$ là một toàn cấu |
| $f$ là một đơn cấu chẻ | $f$ là một toàn cấu chẻ |
| $f$ là một đẳng cấu | $f$ là một đẳng cấu |
| $r$ là một phép co rút của $m$ | $s$ là một lát cắt của $e$ |
| tam giác $h = g \circ f$ giao hoán | tam giác $h = f \circ g$ giao hoán |

Một phát biểu $S$ đúng với một cấu xạ $f^{\mathrm{op}}$ trong $\mathcal{C}^{\mathrm{op}}$ khi và chỉ khi phát biểu đối ngẫu của nó đúng với $f$ trong $\mathcal{C}$. Chẳng hạn, $f^{\mathrm{op}}$ là một đơn cấu của $\mathcal{C}^{\mathrm{op}}$ khi và chỉ khi $f$ là một toàn cấu của $\mathcal{C}$, vì $f^{\mathrm{op}} \circ g^{\mathrm{op}} = f^{\mathrm{op}} \circ h^{\mathrm{op}}$ có nghĩa là $g \circ f = h \circ f$.

::: theorem thm:cat-duality (Nguyên lý đối ngẫu) {lean="none: nguyên lý nói về mọi mệnh đề trong ngôn ngữ của phạm trù, và Lean không có cách biểu diễn các mệnh đề như vậy, chỉ có chính phạm trù đối"}
Nếu một phát biểu về phạm trù đúng trong mọi phạm trù thì phát biểu đối ngẫu của nó cũng đúng trong mọi phạm trù.
:::

::: proof
Giả sử $S$ đúng trong mọi phạm trù, và cho $\mathcal{C}$ là một phạm trù. Khi đó $S$ đúng trong $\mathcal{C}^{\mathrm{op}}$. Một phát biểu trong $\mathcal{C}^{\mathrm{op}}$ chính là phát biểu đối ngẫu trong $\mathcal{C}$. Vậy phát biểu đối ngẫu của $S$ đúng trong $\mathcal{C}$.
:::

Quy tắc này là **nguyên lý đối ngẫu**. Do đó mỗi chứng minh chỉ dùng các tiên đề của phạm trù chứng minh được hai định lý. @thm:cat-split-iso đã dùng nó ở dòng cuối. Các sự kiện của @sec:cat-mono-epi rằng một đơn cấu chẻ là một đơn cấu, và rằng $m$ là một đơn cấu khi $m' \circ m$ là đơn cấu, có các đối ngẫu về toàn cấu mà không cần chứng minh mới. Ở Chương 5, đối ngẫu của giới hạn là đối giới hạn, và ở Chương 6, đối ngẫu của liên hợp trái là liên hợp phải.

Nguyên lý chỉ áp dụng cho các phát biểu đúng trong mọi phạm trù. Phát biểu “mọi toàn cấu của $\mathsf{Set}$ đều chẻ ra” nói về một phạm trù cụ thể, và đối ngẫu của nó, “mọi đơn cấu của $\mathsf{Set}$ đều chẻ ra”, là sai, do ánh xạ $\varnothing \to \{0\}$.

## Tích của hai phạm trù

::: definition def:cat-product-category (Phạm trù tích)
Cho $\mathcal{C}$ và $\mathcal{D}$ là các phạm trù. **Phạm trù tích** $\mathcal{C} \times \mathcal{D}$ có các vật là các cặp $(X, Y)$ với $X$ thuộc $\mathcal{C}$ và $Y$ thuộc $\mathcal{D}$, và có các cấu xạ $(X, Y) \to (X', Y')$ là các cặp $(f, g)$ với $f \colon X \to X'$ trong $\mathcal{C}$ và $g \colon Y \to Y'$ trong $\mathcal{D}$. Phép hợp thành và các cấu xạ đồng nhất được lấy theo từng tọa độ: $(f', g') \circ (f, g) = (f' \circ f, g' \circ g)$ và $1_{(X, Y)} = (1_X, 1_Y)$.
:::

::: lean def:cat-product-category
:::

::: example ex:cat-product-category (Các phạm trù tích)
1. Với các tiền thứ tự $P$ và $Q$, tích $P \times Q$ là phạm trù của tiền thứ tự với $(p, q) \le (p', q')$ khi $p \le p'$ và $q \le q'$.
2. Phạm trù $\mathsf{2} \times \mathsf{2}$ có bốn vật, $(0, 0)$, $(0, 1)$, $(1, 0)$ và $(1, 1)$, và $9$ cấu xạ. Nó là một hình vuông giao hoán: hai đường đi từ $(0, 0)$ đến $(1, 1)$ cho cùng một cấu xạ. Vậy một hình vuông giao hoán trong một phạm trù $\mathcal{C}$ là một hình ảnh của $\mathsf{2} \times \mathsf{2}$ trong $\mathcal{C}$.
3. Với các nhóm $G$ và $H$, $\mathsf{B}G \times \mathsf{B}H$ là $\mathsf{B}(G \times H)$.
4. Một cấu xạ của $\mathsf{Grp} \times \mathsf{Set}$ là một cặp gồm một đồng cấu và một hàm. Chương 2 dùng các tích như vậy cho các ánh xạ hai biến, chẳng hạn $(G, S) \mapsto$ tập các ánh xạ $S \to G$.
:::

## Phạm trù lát cắt

Một họ các tập đánh chỉ số bởi $X$ là một tập $A$ cùng với một ánh xạ $p \colon A \to X$: thành viên có chỉ số $x$ là thớ $p^{-1}(x)$. Một ánh xạ giữa các họ phải tôn trọng các chỉ số. Phạm trù lát cắt diễn đạt điều này bằng các mũi tên.

::: definition def:cat-slice (Phạm trù lát cắt)
Cho $X$ là một vật của một phạm trù $\mathcal{C}$. **Phạm trù lát cắt** $\mathcal{C}/X$ có các vật là các cấu xạ $p \colon A \to X$ của $\mathcal{C}$. Một cấu xạ từ $p \colon A \to X$ đến $q \colon B \to X$ là một cấu xạ $f \colon A \to B$ của $\mathcal{C}$ với $q \circ f = p$. Phép hợp thành và các cấu xạ đồng nhất là của $\mathcal{C}$.
:::

::: lean def:cat-slice
:::

Điều kiện $q \circ f = p$ nói rằng một tam giác giao hoán (@fig:cat-slice, hình (a)). Nếu $f$ và $f'$ là các cấu xạ của $\mathcal{C}/X$ từ $p$ đến $q$ và từ $q$ đến $r$, thì $r \circ (f' \circ f) = (r \circ f') \circ f = q \circ f = p$, nên hợp thành lại là một cấu xạ của $\mathcal{C}/X$.

::: example ex:cat-slice (Các phạm trù lát cắt)
1. $\mathsf{Set}/X$ là phạm trù các họ tập đánh chỉ số bởi $X$. Một cấu xạ $f$ từ $p$ đến $q$ biến thớ $p^{-1}(x)$ vào thớ $q^{-1}(x)$, với mỗi $x$.
2. $\mathsf{Top}/X$ là phạm trù các không gian trên $X$. @fig:cat-slice cho thấy $\mathbb{R}$ trên đường tròn $S^1$ qua $t \mapsto e^{2\pi i t}$, và $S^1$ trên chính nó qua $z \mapsto z^2$. Ánh xạ $t \mapsto e^{\pi i t}$ là một cấu xạ giữa chúng, vì $(e^{\pi i t})^2 = e^{2 \pi i t}$. Các không gian phủ nằm trong phạm trù này.
3. Với một tập sắp thứ tự bộ phận $P$ và một phần tử $x$, lát cắt $P/x$ là phạm trù của các phần tử $y \le x$, với thứ tự của $P$. Có nhiều nhất một mũi tên $y \to x$, nên một vật của $P/x$ là một phần tử nằm dưới $x$.
4. Với một trường $K$, lát cắt $\mathsf{CRing}/K$ có các vật là các vành cùng với một đồng cấu vào $K$. Một đồng cấu $\mathbb{Z}[t] \to K$ là một cách chọn một phần tử của $K$, theo (A4, @prop:pring-universal).
:::

::: figure fig:cat-slice {fig=f6-cat-slice width=1}
Phạm trù lát cắt. (a) Một cấu xạ $f$ từ $p \colon A \to X$ đến $q \colon B \to X$ là một mũi tên với $q \circ f = p$. (b) Đường thẳng xem như một không gian trên đường tròn, qua $t \mapsto e^{2 \pi i t}$, được vẽ thành một đường xoắn ốc nằm trên đường tròn. (c) Đường tròn trên chính nó qua $z \mapsto z^2$. Ánh xạ $f(t) = e^{\pi i t}$ là một cấu xạ từ (b) đến (c). Chương trình kiểm tra $(e^{\pi i t})^2 = e^{2 \pi i t}$ tại nhiều điểm.
:::

Phạm trù lát cắt có vật $1_X \colon X \to X$, và mỗi vật $p \colon A \to X$ có đúng một cấu xạ đến nó, đó chính là $p$. Chương 5 gọi một vật như vậy là vật cuối.

## Phạm trù con

::: definition def:cat-subcategory (Phạm trù con và phạm trù con đầy)
Một **phạm trù con** $\mathcal{D}$ của một phạm trù $\mathcal{C}$ gồm một lớp các vật của $\mathcal{C}$ và, với mỗi hai vật trong đó, một tập con $\mathcal{D}(X, Y) \subseteq \mathcal{C}(X, Y)$. Chúng phải thỏa mãn một điều kiện: $\mathcal{D}$ chứa các cấu xạ đồng nhất của các vật của nó và các hợp thành của các cấu xạ hợp thành được của nó. Nó là một **phạm trù con đầy** khi $\mathcal{D}(X, Y) = \mathcal{C}(X, Y)$ với mọi vật $X$ và $Y$ của $\mathcal{D}$.
:::

::: lean def:cat-subcategory
:::

Một phạm trù con là một phạm trù với phép hợp thành của $\mathcal{C}$. Một phạm trù con đầy được xác định chỉ bởi các vật của nó.

::: example ex:cat-subcategories (Các phạm trù con)
1. $\mathsf{Ab}$ là một phạm trù con đầy của $\mathsf{Grp}$, vì một đồng cấu giữa các nhóm abel là một đồng cấu nhóm. $\mathsf{CRing}$ là một phạm trù con đầy của $\mathsf{Ring}$, và $\mathsf{Grp}$ là một phạm trù con đầy của $\mathsf{Mon}$.
2. $\mathsf{Haus}$ là một phạm trù con đầy của $\mathsf{Top}$, và $\mathsf{FinSet}$, gồm các tập hữu hạn và mọi hàm giữa chúng, là một phạm trù con đầy của $\mathsf{Set}$.
3. Các tập và các hàm đơn ánh tạo thành một phạm trù con của $\mathsf{Set}$ không đầy.
4. Lõi của một phạm trù, gồm các vật và các đẳng cấu của nó, là một phạm trù con không đầy, trừ khi phạm trù đó là một grupoit.
5. $\mathsf{Grp}$ không phải là một phạm trù con của $\mathsf{Set}$. Một nhóm là một tập cùng với một phép nhân, không phải là một tập. Chương 2 liên hệ chúng bằng một hàm tử quên phép nhân.
:::

::: pitfall pit:cat-mono-in-subcategory (Câu trả lời phụ thuộc vào phạm trù)
Một cấu xạ của một phạm trù con $\mathcal{D}$ có thể là một toàn cấu của $\mathcal{D}$ mà không là toàn cấu của $\mathcal{C}$, vì $\mathcal{D}$ có ít cặp $g$, $h$ để thử hơn. Phép nhúng $\mathbb{Q} \to \mathbb{R}$ là một toàn cấu của $\mathsf{Haus}$ nhưng không phải của $\mathsf{Top}$. Tương tự, một đẳng cấu của $\mathcal{C}$ giữa các vật của $\mathcal{D}$ không nhất thiết nằm trong $\mathcal{D}$, trừ khi $\mathcal{D}$ đầy. Hãy luôn nêu tên phạm trù khi bạn gọi một cấu xạ là đơn cấu, toàn cấu hay đẳng cấu.
:::

::: check chk:cat-constructions
1. Phát biểu đối ngẫu của phát biểu “$g \circ f$ là một đơn cấu, nên $f$ là một đơn cấu” là gì?
2. Phạm trù $\mathsf{2} \times \mathsf{3}$ có bao nhiêu cấu xạ?
3. Trong phạm trù các ước của $12$, hãy liệt kê các vật của lát cắt trên $6$.
:::
