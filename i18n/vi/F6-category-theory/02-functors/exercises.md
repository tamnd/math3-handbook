---
title: Bài tập
source: content/F6-category-theory/02-functors/exercises.md
source_hash: "ad3fba72"
translator: agent
reviewed_by: ""
---

::: exercise exr:fnt-forget-faithful {level=1}
Chứng minh rằng hàm tử quên $U \colon \mathsf{Grp} \to \mathsf{Set}$ là trung thành nhưng không đầy. Nó có đơn ánh trên các vật không, tức là hai nhóm khác nhau có thể có cùng một tập nền hay không?
:::

::: exercise exr:fnt-monotone {level=1}
Cho $P$ và $Q$ là hai tập sắp thứ tự bộ phận, xem như các phạm trù. Chứng minh rằng một hàm tử $P \to Q$ chính là một ánh xạ đơn điệu $P \to Q$. Những ánh xạ đơn điệu nào là hàm tử đầy?
:::

::: exercise exr:fnt-mod-two {level=1}
Với một nhóm abel $A$, đặt $2A = \{2a : a \in A\}$. Chứng minh rằng $A \mapsto A/2A$ là một hàm tử $\mathsf{Ab} \to \mathsf{Ab}$: hãy cho biết nó làm gì với một đồng cấu, và kiểm tra các luật. Nó biến $\mathbb{Z}$, $\mathbb{Z}/6$ và $\mathbb{Z}/2 \times \mathbb{Z}/4$ thành gì?
:::

::: exercise exr:fnt-identity-constant {level=1}
Cho $\mathcal{C}$ và $\mathcal{D}$ là hai phạm trù và $D$ là một vật của $\mathcal{D}$. Hãy kiểm tra các luật của một hàm tử cho hàm tử đồng nhất $1_{\mathcal{C}}$ và cho hàm tử hằng có giá trị $D$. Khi nào hàm tử hằng là trung thành?
:::

::: exercise exr:fnt-split-mono {level=2}
Cho $F \colon \mathcal{C} \to \mathcal{D}$ là một hàm tử và $m$ là một đơn cấu chẻ của $\mathcal{C}$ (@def:cat-split). Chứng minh rằng $F(m)$ là một đơn cấu chẻ. Sau đó chứng minh rằng một hàm tử đầy đủ và trung thành phản ánh đẳng cấu: nếu $F(f)$ là một đẳng cấu thì $f$ cũng là một đẳng cấu.
:::

::: exercise exr:fnt-pi0 {level=2}
Chứng minh chi tiết rằng $\pi_0 \colon \mathsf{Top} \to \mathsf{Set}$ là một hàm tử: kiểm tra rằng $\pi_0(f)$ được xác định tốt, và kiểm tra hai luật. Sau đó dùng $\pi_0$ để chứng minh rằng $\mathbb{R}^2$ và $\mathbb{R}^2 \setminus L$, với $L$ là một đường thẳng, không đồng phôi.
:::

::: exercise exr:fnt-discrete {level=2}
Cho $\mathcal{I}$ là một phạm trù rời rạc và $F, G \colon \mathcal{I} \to \mathcal{D}$ là hai hàm tử. Chứng minh rằng mọi họ cấu xạ $\alpha_i \colon F(i) \to G(i)$ đều là một phép biến đổi tự nhiên. Sau đó cho $\mathcal{I}$ có hai vật và $\mathcal{D} = \mathsf{Set}$, và đếm các phép biến đổi tự nhiên từ $F$ đến $G$ khi $F$ nhận các giá trị $\{0, 1\}$, $\{0\}$ còn $G$ nhận các giá trị $\{0, 1, 2\}$, $\{0, 1\}$.
:::

::: exercise exr:fnt-singleton {level=2}
Chứng minh rằng các ánh xạ tập một phần tử $\eta_X \colon X \to \mathcal{P}(X)$ là tự nhiên từ $1_{\mathsf{Set}}$ đến hàm tử tập lũy thừa hiệp biến. Sau đó chứng minh rằng không có phép biến đổi tự nhiên nào theo chiều ngược lại, từ $\mathcal{P}$ đến $1_{\mathsf{Set}}$. (Hãy xét tập rỗng.)
:::

::: exercise exr:fnt-ab-full {level=2}
Chứng minh rằng phép nhúng $\mathsf{Ab} \to \mathsf{Grp}$ là đầy đủ và trung thành. Hàm tử quên $\mathsf{CRing} \to \mathsf{Ring}$ có đầy không? Hàm tử quên $\mathsf{Ring} \to \mathsf{Ab}$ có đầy không?
:::

::: exercise exr:fnt-count-nats {level=2 compute=true}
Cho $F \colon \mathsf{2} \to \mathsf{FinSet}$ gửi $0$ đến $\{0, 1, 2\}$, gửi $1$ đến $\{0, 1\}$, và gửi mũi tên $0 \to 1$ đến ánh xạ $u$ với $u(0) = u(1) = 0$ và $u(2) = 1$. Cho $G$ gửi $0$ và $1$ đến $\{0, 1\}$ và gửi mũi tên đến ánh xạ đồng nhất.

1. Liệt kê các phép biến đổi tự nhiên từ $F$ đến $G$. Một phép biến đổi tự nhiên là một cặp ánh xạ $a_0$, $a_1$ với $G(u) \circ a_0 = a_1 \circ u$.
2. Đếm bằng tay các phép biến đổi tự nhiên từ $F$ đến $F$, bằng cách chia chúng theo $a_1$.
3. Kiểm tra cả hai đáp số bằng hàm `SetNats` của gói `functors`.
:::

::: exercise exr:fnt-lean-iso {level=2 lean=true}
Trong Mathlib, một hàm tử `F : C ⥤ D` tác động lên một cấu xạ `f` thành `F.map f`, và các luật là `F.map_id` và `F.map_comp`. Hãy chứng minh một nửa của @prop:fnt-preserves-iso:

```lean
import Mathlib.CategoryTheory.Iso
open CategoryTheory

example {C D : Type*} [Category C] [Category D] (F : C ⥤ D) {X Y : C} (f : X ⟶ Y) [IsIso f] :
    F.map f ≫ F.map (inv f) = 𝟙 (F.obj X) := by
  sorry
```

Sau đó phát biểu và chứng minh nửa còn lại, với `F.map (inv f) ≫ F.map f`. Mathlib có toàn bộ mệnh đề dưới tên `Functor.map_isIso`.
:::

::: lean exr:fnt-lean-iso
:::

::: exercise exr:fnt-no-dual-fields {level=3}
Cho $K$ là một trường có nhiều hơn $3$ phần tử. Hãy chứng minh @thm:fnt-no-natural-dual trên $K$ thay cho $\mathbb{Q}$: chứng minh rằng có $c \in K$ với $c \neq 0$ và $c^2 \neq 1$, và dùng ánh xạ $x \mapsto cx$ của $K$. Chứng minh dùng kích thước của $K$ ở chỗ nào?
:::

::: exercise exr:fnt-mono-components {level=3}
Cho $\alpha \colon F \Rightarrow G$ là một cấu xạ của $[\mathcal{C}, \mathcal{D}]$ sao cho mỗi thành phần $\alpha_X$ là một đơn cấu của $\mathcal{D}$. Chứng minh rằng $\alpha$ là một đơn cấu của $[\mathcal{C}, \mathcal{D}]$. Sau đó phát biểu và chứng minh mệnh đề đối ngẫu cho toàn cấu.
:::

::: exercise exr:fnt-whiskering {level=3}
Cho $\alpha \colon F \Rightarrow G$ với $F, G \colon \mathcal{C} \to \mathcal{D}$, và $\beta \colon H \Rightarrow K$ với $H, K \colon \mathcal{D} \to \mathcal{E}$.

1. Chứng minh rằng $\beta \ast \alpha = K\alpha \circ \beta F = \beta G \circ H\alpha$.
2. Chứng minh rằng $\beta \ast \alpha$ là tự nhiên.
3. Suy ra @thm:fnt-interchange từ phần 1 và tính tự nhiên của $\delta$, bằng cách viết cả hai vế qua các phép ghép râu.
:::

::: exercise exr:fnt-transpose-inverse {level=3}
Cho $n \ge 1$, và xét hàm tử $\mathrm{GL}_n \colon \mathsf{CRing} \to \mathsf{Grp}$.

1. Chứng minh @prop:fnt-determinant với $n = 2$ bằng cách tính trực tiếp với các phần tử của ma trận.
2. Chứng minh rằng các ánh xạ $A \mapsto (A^{\mathsf T})^{-1}$ tạo thành một đẳng cấu tự nhiên từ $\mathrm{GL}_n$ đến chính nó.
3. Chứng minh rằng các ánh xạ $A \mapsto A^{\mathsf T}$ không phải là đồng cấu nhóm khi $n \ge 2$ và $R \neq 0$, nên chúng không phải là các thành phần của một phép biến đổi tự nhiên từ $\mathrm{GL}_n$ đến chính nó.
:::

::: exercise exr:fnt-identity-nats {level=3}
1. Cho $n \in \mathbb{Z}$. Chứng minh rằng các ánh xạ $a \mapsto na$ tạo thành một phép biến đổi tự nhiên từ hàm tử đồng nhất của $\mathsf{Ab}$ đến chính nó.
2. Chứng minh rằng mọi phép biến đổi tự nhiên $\alpha$ từ hàm tử đồng nhất của $\mathsf{Ab}$ đến chính nó đều có dạng này, với $n = \alpha_{\mathbb{Z}}(1)$. (Dùng đồng cấu $\mathbb{Z} \to A$ gửi $1$ đến $a$.)
3. Chứng minh rằng trong $\mathsf{Grp}$, cùng lập luận đó chỉ để lại các ánh xạ $g \mapsto g^n$. Chứng minh rằng $g \mapsto g^n$ là đồng cấu của mọi nhóm chỉ khi $n = 0$ và $n = 1$. (So sánh $(ab)^n$ và $a^n b^n$ trong nhóm tự do sinh bởi $a$ và $b$.) Với những $n$ nào nó là một đồng cấu của $S_3$?
:::

::: exercise exr:fnt-character-dual {level=4 source=eilenbergmaclane1945}
Trong số các ví dụ đầu tiên về đẳng cấu tự nhiên của Eilenberg và Mac Lane có những ví dụ cho nhóm, với nhóm các đặc trưng thay cho không gian đối ngẫu [@eilenbergmaclane1945]. Với một nhóm abel hữu hạn $A$, đặt $\widehat{A} = \operatorname{Hom}(A, \mathbb{Q}/\mathbb{Z})$, một nhóm abel với phép cộng theo từng điểm.

1. Chứng minh rằng $A \mapsto \widehat{A}$ là một hàm tử phản biến từ các nhóm abel hữu hạn đến chính chúng.
2. Chứng minh rằng các ánh xạ $A \to \widehat{\widehat{A}}$, $a \mapsto (\chi \mapsto \chi(a))$, tạo thành một phép biến đổi tự nhiên đi ra từ hàm tử đồng nhất. Chứng minh rằng mỗi ánh xạ đó là một đẳng cấu, bằng cách tính $\widehat{A}$ cho một nhóm cyclic và dùng A3, Chương 8.
3. Chứng minh, như trong @thm:fnt-no-natural-dual, rằng không có họ đẳng cấu $A \to \widehat{A}$ nào là tự nhiên đối với các đẳng cấu của các nhóm abel hữu hạn. (Dùng $\mathbb{Z}/5$ và $x \mapsto 2x$.)
:::

::: exercise exr:fnt-center-category {level=4 source=maclane1998}
Tâm của một phạm trù $\mathcal{C}$ là lớp các phép biến đổi tự nhiên từ $1_{\mathcal{C}}$ đến $1_{\mathcal{C}}$ [@maclane1998].

1. Chứng minh rằng tâm là một vị nhóm đối với phép hợp thành dọc, và vị nhóm này giao hoán. (Dùng @thm:fnt-interchange với cả bốn hàm tử đều bằng $1_{\mathcal{C}}$.)
2. Chứng minh rằng tâm của $\mathsf{B}G$ là tâm của nhóm $G$.
3. Cho $R$ là một vành giao hoán. Chứng minh rằng tâm của $\mathsf{Mod}_R$ song ánh với $R$, qua phép nhân với một phần tử của $R$, như trong @exr:fnt-identity-nats.
:::

## Cùng trao đổi

- Eilenberg và Mac Lane nói rằng họ định nghĩa phạm trù để định nghĩa hàm tử, và định nghĩa hàm tử để định nghĩa phép biến đổi tự nhiên. Hãy thảo luận với một người bạn xem ví dụ song đối ngẫu của @thm:fnt-double-dual có đủ là lý do để xây dựng cả lý thuyết hay không.
- A2 nói rằng đẳng cấu $V \to V^{*}$ “phụ thuộc vào cơ sở”. @thm:fnt-no-natural-dual nói rằng nó không tự nhiên. Đây có phải là cùng một phát biểu không? Hãy tìm một trường hợp mà một ánh xạ phụ thuộc vào một lựa chọn nhưng vẫn tự nhiên.
- Hãy dạy hàm tử $\pi_0$ cho một người biết thành phần liên thông đường nhưng chưa biết phạm trù. Trước hết, yêu cầu họ chứng minh rằng đường tròn và đường thẳng không đồng phôi. Sau đó cho họ thấy @prop:fnt-preserves-iso, áp dụng cho $\pi_0$ của hai không gian sau khi bỏ đi một điểm, làm được cùng việc đó như thế nào.
- Một tác động nhóm là một hàm tử $\mathsf{B}G \to \mathsf{Set}$. Hãy thảo luận xem những khái niệm nào của A3, Chương 4, chẳng hạn quỹ đạo, nhóm con ổn định và điểm bất động, có thể phát biểu chỉ bằng hàm tử và phép biến đổi tự nhiên.
- Một dự án nhỏ: dựng các nhóm cấp không quá $8$ bằng gói `functors`. Với mỗi nhóm $G$, đếm các phép biến đổi tự nhiên từ hàm tử đồng nhất của $\mathsf{B}G$ đến chính nó, và so sánh với cấp của tâm.
