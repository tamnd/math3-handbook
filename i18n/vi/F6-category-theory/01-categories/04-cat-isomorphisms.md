---
title: Đẳng cấu và grupoit
source: content/F6-category-theory/01-categories/04-cat-isomorphisms.md
source_hash: "c24b22d8"
translator: agent
reviewed_by: ""
---

Mỗi cuốn sách trước có khái niệm “giống nhau” riêng của nó: một song ánh giữa các tập, một đẳng cấu nhóm, một đẳng cấu tuyến tính, một phép đồng phôi. Mỗi khái niệm là một ánh xạ có ánh xạ ngược cùng loại. Mục này phát biểu khái niệm đó một lần, chỉ bằng các mũi tên, rồi xét các phạm trù trong đó mọi mũi tên đều khả nghịch.

## Đẳng cấu

::: definition def:cat-isomorphism (Đẳng cấu)
Cho $\mathcal{C}$ là một phạm trù. Một cấu xạ $f \colon X \to Y$ là một *đẳng cấu* khi có một cấu xạ $g \colon Y \to X$ với $g \circ f = 1_X$ và $f \circ g = 1_Y$. Một $g$ như vậy là một *nghịch đảo* của $f$. Hai vật $X$ và $Y$ có một đẳng cấu $X \to Y$ được gọi là hai vật **đẳng cấu trong một phạm trù**, và ta viết $X \cong Y$.
:::

::: lean def:cat-isomorphism
:::

Hai đẳng thức nói rằng một cặp tam giác giao hoán, một tam giác tại $X$ và một tam giác tại $Y$. Cả hai đều cần thiết. Trong $\mathsf{Set}$, phép nhúng $f \colon \{0\} \to \{0, 1\}$ và ánh xạ hằng $g \colon \{0, 1\} \to \{0\}$ thỏa mãn $g \circ f = 1_{\{0\}}$, nhưng $f \circ g$ không phải là ánh xạ đồng nhất.

::: proposition prop:cat-inverse-unique (Nghịch đảo là duy nhất)
Một đẳng cấu $f \colon X \to Y$ có đúng một nghịch đảo. Ta viết nó là $f^{-1}$.
:::

::: proof
Cho $g$ và $g'$ là các nghịch đảo của $f$. Khi đó
$$ g = g \circ 1_Y = g \circ (f \circ g') = (g \circ f) \circ g' = 1_X \circ g' = g' . $$
:::

::: lean prop:cat-inverse-unique
:::

Chứng minh chỉ dùng các tiên đề, nên nó đúng trong mọi phạm trù. Chứng minh trong A3 rằng mỗi phần tử của một nhóm có duy nhất một nghịch đảo chính là trường hợp của $\mathsf{B}G$. Cùng kiểu tính toán đó cho các quy tắc về cấu xạ hợp thành.

::: proposition prop:cat-iso-compose (Hợp thành của các đẳng cấu)
Cho $f \colon X \to Y$ và $g \colon Y \to Z$ là các đẳng cấu. Khi đó $1_X$ là một đẳng cấu, $f^{-1}$ là một đẳng cấu với nghịch đảo $f$, và $g \circ f$ là một đẳng cấu với nghịch đảo $f^{-1} \circ g^{-1}$. Vậy $\cong$ là một quan hệ tương đương trên các vật của $\mathcal{C}$.
:::

::: proof
Cấu xạ đồng nhất là nghịch đảo của chính nó, vì $1_X \circ 1_X = 1_X$. Các đẳng thức cho $f^{-1}$ là các đẳng thức cho $f$ đọc theo chiều ngược lại. Với cấu xạ hợp thành,
$$ (f^{-1} \circ g^{-1}) \circ (g \circ f) = f^{-1} \circ (g^{-1} \circ g) \circ f = f^{-1} \circ f = 1_X , $$
và tương tự $(g \circ f) \circ (f^{-1} \circ g^{-1}) = 1_Z$.
:::

::: lean prop:cat-iso-compose
:::

## Đẳng cấu trong các phạm trù của các cuốn sách trước

::: example ex:cat-iso-concrete (Đẳng cấu của các tập có cấu trúc)
1. Trong $\mathsf{Set}$, các đẳng cấu là các song ánh, vì một hàm có hàm ngược khi và chỉ khi nó là song ánh (F1).
2. Trong $\mathsf{Grp}$, các đẳng cấu là các đồng cấu song ánh. Hàm ngược của một đồng cấu song ánh $f$ cũng là một đồng cấu (A3): $f^{-1}(ab) = f^{-1}(f(f^{-1}(a)) f(f^{-1}(b))) = f^{-1}(a) f^{-1}(b)$. Điều này cũng đúng trong $\mathsf{Ring}$, trong $\mathsf{Vect}_K$ và trong $\mathsf{Mod}_R$.
3. Trong $\mathsf{Top}$, các đẳng cấu là các phép đồng phôi (G1, @def:tmap-homeomorphism).
4. Trong $\mathrm{Mat}_K$, các đẳng cấu là các ma trận vuông khả nghịch. Một ma trận $A \colon m \to n$ có nghịch đảo thì có $m = n$, vì nó cho một đẳng cấu tuyến tính $K^m \to K^n$, nên $m \cong n$ chỉ khi $m = n$.
5. Trong $\mathsf{B}M$, các đẳng cấu là các phần tử khả nghịch của vị nhóm $M$. Trong $\mathsf{B}(\mathbb{N}, +)$ chỉ có $0$ là đẳng cấu, và trong $\mathsf{B}(\mathbb{Z}, \cdot)$ chỉ có $1$ và $-1$.
:::

Các ý 1 và 2 che giấu một sự khác biệt. Trong $\mathsf{Grp}$, một cấu xạ là đẳng cấu khi và chỉ khi nó là song ánh. Trong $\mathsf{Top}$, điều này không còn đúng.

::: pitfall pit:cat-bijective-not-iso (Một cấu xạ song ánh không nhất thiết là đẳng cấu)
Trong $\mathsf{Top}$, ánh xạ $w(t) = (\cos 2\pi t, \sin 2\pi t)$ từ $[0, 1)$ vào đường tròn $S^1$ là một song ánh liên tục, nhưng ánh xạ ngược của nó không liên tục (G1, @ex:tmap-wrap). Vậy $w$ không phải là một đẳng cấu của $\mathsf{Top}$. Trong $\mathsf{Pos}$, ánh xạ đồng nhất từ tập $\{0, 1\}$ với chỉ $0 \le 0$ và $1 \le 1$ đến xích $0 < 1$ là đơn điệu và song ánh, nhưng ánh xạ ngược của nó không đơn điệu. Là một đẳng cấu là một tính chất của cấu xạ trong phạm trù của nó. Đó không phải là một tính chất của hàm nền.
:::

Trong một phạm trù mỏng, hễ có một mũi tên theo chiều ngược lại thì nghịch đảo tự động có.

::: proposition prop:cat-poset-iso (Đẳng cấu trong một tiền thứ tự)
Trong phạm trù của một tiền thứ tự, $x \cong y$ khi và chỉ khi $x \le y$ và $y \le x$. Trong phạm trù của một thứ tự bộ phận, các đẳng cấu duy nhất là các cấu xạ đồng nhất.
:::

::: proof
Nếu $x \le y$ và $y \le x$ thì các hợp thành của hai mũi tên là các mũi tên $x \to x$ và $y \to y$. Trong một phạm trù mỏng, đó là các cấu xạ đồng nhất, nên hai mũi tên là nghịch đảo của nhau. Ngược lại, một đẳng cấu $x \to y$ và nghịch đảo của nó cho $x \le y$ và $y \le x$. Trong một thứ tự bộ phận, hai quan hệ này cho $x = y$ theo tính phản đối xứng, và mũi tên duy nhất $x \to x$ là $1_x$.
:::

::: lean prop:cat-poset-iso
:::

Vậy trong các ước của $12$, các đẳng cấu duy nhất là $6$ cấu xạ đồng nhất. Phép thử `TestDivisorsOf12` kiểm tra điều này bằng hàm `Inverse` của `fincat`; hàm này tìm trong tập hom theo chiều ngược lại một cấu xạ thỏa mãn cả hai đẳng thức của @def:cat-isomorphism. Trong tiền thứ tự chia hết trên $\mathbb{Z}$, các vật $n$ và $-n$ đẳng cấu với nhau nhưng không bằng nhau.

## Grupoit

::: definition def:cat-groupoid (Grupoit)
Một **grupoit** là một phạm trù trong đó mọi cấu xạ đều là đẳng cấu.
:::

::: lean def:cat-groupoid
:::

::: example ex:cat-groupoids (Các grupoit)
1. Với một nhóm $G$, phạm trù $\mathsf{B}G$ là một grupoit, vì mỗi phần tử có một nghịch đảo. Ngược lại, nếu $\mathsf{B}M$ là một grupoit thì vị nhóm $M$ là một nhóm. Một grupoit có một vật là một nhóm.
2. Mọi phạm trù rời rạc đều là grupoit, vì các cấu xạ đồng nhất là đẳng cấu.
3. Một quan hệ tương đương $\sim$ trên một tập là một tiền thứ tự, và phạm trù của nó là một grupoit theo @prop:cat-poset-iso, vì $x \sim y$ kéo theo $y \sim x$.
4. Các tập hữu hạn và các song ánh giữa chúng tạo thành một grupoit. Hai tập hữu hạn đẳng cấu với nhau trong grupoit này khi và chỉ khi chúng có cùng số phần tử, nên các lớp vật đẳng cấu của nó là các số tự nhiên.
5. Với một phạm trù $\mathcal{C}$ bất kỳ, các vật của $\mathcal{C}$ và các đẳng cấu của nó tạo thành một grupoit, theo @prop:cat-iso-compose. Đó là *lõi* của $\mathcal{C}$. Grupoit ở ý 4 là lõi của phạm trù các tập hữu hạn.
:::

Phép thử `TestCyclicGroup` dựng $\mathsf{B}(\mathbb{Z}/3)$ của @fig:cat-monoid và tìm một nghịch đảo cho mỗi cấu xạ trong ba cấu xạ của nó.

Một grupoit là một nhóm có nhiều vật. Trong một grupoit, mỗi vật $X$ có nhóm $\mathcal{C}(X, X)$ gồm các đẳng cấu từ nó vào chính nó, gọi là *nhóm tự đẳng cấu* của nó. Nếu $f \colon X \to Y$ là một đẳng cấu thì $g \mapsto f \circ g \circ f^{-1}$ là một đẳng cấu nhóm từ $\mathcal{C}(X, X)$ đến $\mathcal{C}(Y, Y)$. Vậy trong một grupoit mà mọi vật đều đẳng cấu với nhau, mọi nhóm tự đẳng cấu đều đẳng cấu với nhau, giống như các nhóm con liên hợp của một nhóm.

Grupoit xuất hiện trong tôpô. Các điểm của một không gian và các đường đi giữa chúng, lấy sai khác đồng luân (G1, @def:fsp-homotopy), tạo thành một grupoit, gọi là grupoit cơ bản. Nhóm tự đẳng cấu của một điểm là nhóm cơ bản tại điểm đó.

::: check chk:cat-isomorphisms
1. Trong $\mathsf{B}(\mathbb{Z}/6, \cdot)$, phạm trù của vị nhóm nhân của $\mathbb{Z}/6$, những cấu xạ nào là đẳng cấu?
2. Ánh xạ $x \mapsto x^3$ có phải là một đẳng cấu của $\mathsf{Set}$ từ $\mathbb{R}$ đến $\mathbb{R}$ không? Của $\mathsf{Top}$? Của $\mathsf{Vect}_{\mathbb{R}}$?
3. Hãy cho một cấu xạ $f$ và một cấu xạ $g$ với $g \circ f = 1$ nhưng $f \circ g \neq 1$ trong $\mathsf{B}\,\mathsf{Set}(\mathbb{N}, \mathbb{N})$.
:::
