---
title: Đẳng cấu phạm trù
source: content/F6-category-theory/03-equivalences/02-eqv-isomorphism.md
source_hash: "c239db2b"
translator: agent
reviewed_by: ""
---

Ta xét trước khái niệm giống nhau theo nghĩa ngặt. Đó là khái niệm đẳng cấu của Chương 1, áp dụng trong $\mathsf{Cat}$.

## Định nghĩa

::: definition def:eqv-isomorphism (Đẳng cấu phạm trù)
Một hàm tử $F \colon \mathcal{C} \to \mathcal{D}$ là một **đẳng cấu phạm trù** khi có một hàm tử $G \colon \mathcal{D} \to \mathcal{C}$ với $G \circ F = 1_{\mathcal{C}}$ và $F \circ G = 1_{\mathcal{D}}$. Khi đó $\mathcal{C}$ và $\mathcal{D}$ đẳng cấu với nhau, và ta viết $\mathcal{C} \cong \mathcal{D}$.
:::

::: lean def:eqv-isomorphism
:::

Định nghĩa này cũng có nghĩa với các phạm trù lớn, chẳng hạn $\mathsf{Ab}$, dù $\mathsf{Cat}$ chỉ chứa các phạm trù nhỏ. Các đẳng thức ở đây là đẳng thức giữa các hàm tử: $G(F(X)) = X$ với mỗi vật và $G(F(f)) = f$ với mỗi cấu xạ.

::: proposition prop:eqv-iso-bijective (Đẳng cấu phạm trù là song ánh)
Một hàm tử $F \colon \mathcal{C} \to \mathcal{D}$ là một đẳng cấu phạm trù khi và chỉ khi nó là song ánh trên các vật và đầy đủ và trung thành.
:::

::: proof
Nếu $G$ là một nghịch đảo thì $G$ là ánh xạ ngược của $F$ trên các vật, và $f \mapsto F(f)$ có ánh xạ ngược $g \mapsto G(g)$ trên mỗi tập hom. Ngược lại, cho $F$ là song ánh trên các vật và đầy đủ và trung thành. Gọi $G$ là ánh xạ ngược trên các vật. Với $g \colon Y \to Y'$ trong $\mathcal{D}$, gọi $G(g)$ là cấu xạ duy nhất $f \colon G(Y) \to G(Y')$ với $F(f) = g$. Khi đó $F(G(g' \circ g)) = g' \circ g = F(G(g') \circ G(g))$, và $F$ trung thành, nên $G(g' \circ g) = G(g') \circ G(g)$. Tương tự, $G(1_Y) = 1_{G(Y)}$. Vậy $G$ là một hàm tử, và theo cách dựng, cả hai hợp thành đều là hàm tử đồng nhất.
:::

::: lean prop:eqv-iso-bijective
:::

## Ví dụ

::: proposition prop:eqv-ab-zmod (Nhóm abel là Z-môđun)
Các phạm trù $\mathsf{Ab}$ và $\mathsf{Mod}_{\mathbb{Z}}$ đẳng cấu với nhau.
:::

::: proof
Một nhóm abel $A$ là một $\mathbb{Z}$-môđun với đúng một phép nhân vô hướng: $n a = a + \dots + a$ gồm $n$ số hạng khi $n > 0$, $0 a = 0$, và $(-n) a = -(n a)$. Thật vậy, các tiên đề của môđun buộc $1 a = a$ và $(m + n) a = m a + n a$, và theo quy nạp, các điều này xác định $n a$ với mọi $n$. Ngược lại, phép nhân này thỏa mãn các tiên đề; chẳng hạn $n(a + b) = n a + n b$ đúng vì $A$ giao hoán. Vậy quy tắc biến $A$ thành môđun này là một song ánh từ các nhóm abel đến các $\mathbb{Z}$-môđun, với ánh xạ ngược là ánh xạ quên. Một đồng cấu nhóm $f$ thỏa mãn $f(n a) = n f(a)$, theo quy nạp trên $n$, nên nó là $\mathbb{Z}$-tuyến tính. Một ánh xạ $\mathbb{Z}$-tuyến tính là một đồng cấu. Vậy các tập hom bằng nhau, và ta áp dụng được @prop:eqv-iso-bijective.
:::

::: lean prop:eqv-ab-zmod
:::

::: example ex:eqv-isomorphisms (Thêm các đẳng cấu phạm trù)
1. *Tác động.* Với một nhóm $G$, phạm trù hàm tử $[\mathsf{B}G, \mathsf{Set}]$ đẳng cấu với phạm trù các $G$-tập và các ánh xạ đẳng biến. Một hàm tử là một tác động (@prop:fnt-actions), và một phép biến đổi tự nhiên là một ánh xạ đẳng biến (@ex:fnt-functor-categories). Cả hai phép chuyển đổi đều là song ánh, và chúng giữ nguyên các hợp thành.
2. *Thứ tự.* Cho $P$ và $Q$ là các tập sắp thứ tự bộ phận. Một hàm tử giữa các phạm trù của chúng là một ánh xạ đơn điệu. Nó là một đẳng cấu phạm trù khi và chỉ khi nó là một đẳng cấu thứ tự, tức một song ánh $f$ với $x \le y \iff f(x) \le f(y)$. Điều kiện $\iff$ chính là tính đầy đủ và trung thành: một cấu xạ $f(x) \to f(y)$ chỉ tồn tại khi $x \to y$ tồn tại.
3. *Phạm trù đối.* Với mọi phạm trù, $(\mathcal{C}^{\mathrm{op}})^{\mathrm{op}} = \mathcal{C}$: đảo chiều các mũi tên hai lần cho lại cùng các vật, cấu xạ, nguồn, đích và hợp thành. Ở đây đẳng cấu chính là hàm tử đồng nhất.
4. *Không gian rời rạc.* Phạm trù con đầy của $\mathsf{Top}$ trên các không gian rời rạc đẳng cấu với $\mathsf{Set}$. Một tập có đúng một tôpô rời rạc, và mọi ánh xạ giữa các không gian rời rạc đều liên tục.
:::

## Điều một đẳng cấu không làm được

Một đẳng cấu phạm trù là song ánh trên các vật. Vì vậy nó giữ nguyên số vật, và giữ nguyên số vật trong mỗi lớp vật đẳng cấu. Hai vật đẳng cấu $X \ne X'$ đi đến hai vật đẳng cấu $F(X) \ne F(X')$.

::: proposition prop:eqv-mat-not-iso (Ma trận và không gian không đẳng cấu) {lean="none: thư viện này chỉ có hai bước đầu của chứng minh, chưa có khẳng định rằng hai phạm trù không đẳng cấu"}
Các phạm trù $\mathrm{Mat}_K$ và $\mathsf{FinVect}_K$ không đẳng cấu với nhau.
:::

::: proof
Trong $\mathrm{Mat}_K$, hai vật đẳng cấu thì bằng nhau, vì một ma trận khả nghịch là ma trận vuông. Trong $\mathsf{FinVect}_K$, các không gian $K$ và $\{(x, x) : x \in K\} \subseteq K^2$ khác nhau và đẳng cấu với nhau. Một đẳng cấu phạm trù $F \colon \mathsf{FinVect}_K \to \mathrm{Mat}_K$ sẽ biến chúng thành hai vật khác nhau của $\mathrm{Mat}_K$, và hai vật này đẳng cấu với nhau theo @prop:fnt-preserves-iso. Điều đó không thể xảy ra.
:::

Cùng lập luận đó chỉ ra rằng $\mathsf{FinSet}$ không đẳng cấu với phạm trù con đầy của nó trên các tập $\{0, \dots, n - 1\}$. Trong cả hai trường hợp, sự khác biệt nằm ở các bản sao: một phạm trù giữ nhiều bản sao đẳng cấu của một vật, còn phạm trù kia chỉ giữ một bản sao. Mục tiếp theo đưa ra một khái niệm giống nhau bỏ qua sự khác biệt này.

::: check chk:eqv-isomorphism
1. Hàm tử đồng nhất của một phạm trù có phải là một đẳng cấu phạm trù không? Hợp thành của hai đẳng cấu phạm trù có phải là một đẳng cấu không?
2. Cho $P$ là tập sắp thứ tự bộ phận $\{0, 1\}$ với $0 < 1$, và $Q$ là tập sắp thứ tự bộ phận $\{0, 1\}$ với $1 < 0$. Các phạm trù của chúng có đẳng cấu với nhau không?
3. Vì sao phép nhúng $\mathsf{Ab}$ vào $\mathsf{Grp}$ không phải là một đẳng cấu phạm trù, dù nó đầy đủ và trung thành?
:::
