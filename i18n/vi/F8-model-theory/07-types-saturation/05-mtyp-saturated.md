---
title: "Các mô hình bão hòa"
source: content/F8-model-theory/07-types-saturation/05-mtyp-saturated.md
source_hash: "aebe2105"
translator: agent
reviewed_by: ""
---

Đường thẳng hữu tỉ bỏ qua lát cắt tại $\sqrt{2}$, còn trong đường thẳng thực, lát cắt ấy được thực hiện. Một mô hình bão hòa là một mô hình thực hiện mọi kiểu trên mọi tập nhỏ so với mô hình.

## Định nghĩa

::: definition def:mtyp-saturated (Mô hình bão hòa)
Cho $\kappa$ là một bản số vô hạn và $\mathfrak{M}$ là một $\mathcal{L}$-cấu trúc.

1. Cấu trúc $\mathfrak{M}$ là *$\kappa$-bão hòa* nếu với mỗi $A \subseteq M$ thỏa mãn $\lvert A \rvert < \kappa$, mỗi $p \in S_1(A)$ được thực hiện trong $\mathfrak{M}$.
2. Cấu trúc $\mathfrak{M}$ là một **mô hình bão hòa** nếu với mỗi $A \subseteq M$ thỏa mãn $\lvert A \rvert < \lvert M \rvert$, mỗi $p \in S_1(A)$ được thực hiện trong $\mathfrak{M}$.
:::

Khi $\mathfrak{M}$ vô hạn, điều kiện thứ hai nói rằng $\mathfrak{M}$ là $\lvert M \rvert$-bão hòa. Một cấu trúc hữu hạn thực hiện mỗi kiểu trên mỗi tập con của cấu trúc ấy (Bài tập 4). Vậy một cấu trúc hữu hạn là bão hòa và là $\kappa$-bão hòa với mỗi $\kappa$, và định nghĩa không đặt điều kiện nào lên cấu trúc này. Một cấu trúc $\kappa$-bão hòa là $\lambda$-bão hòa với mỗi $\lambda \leq \kappa$ vô hạn. Một cấu trúc vô hạn đếm được là bão hòa khi và chỉ khi cấu trúc ấy là $\aleph_0$-bão hòa. Chương 8 xét xem khi nào có những mô hình như vậy.

::: example ex:mtyp-saturated-first (Những mô hình bão hòa đầu tiên)
*Các tập vô hạn.* Cho $\mathfrak{M}$ là một tập vô hạn và $A \subseteq M$ với $\lvert A \rvert < \lvert M \rvert$. Theo @ex:mtyp-sets-spaces, các kiểu trên $A$ là các kiểu của các phần tử của $A$ và kiểu $p_A$ của một phần tử nằm ngoài $A$. Vì $M \setminus A \neq \emptyset$, mỗi kiểu trong số đó được thực hiện. Vậy mỗi tập vô hạn là bão hòa.

*Đường thẳng hữu tỉ.* Cấu trúc $(\mathbb{Q}, <)$ là bão hòa: một tập có cỡ nhỏ hơn $\aleph_0$ là hữu hạn, và mỗi kiểu trên một tập hữu hạn được thực hiện trong $\mathbb{Q}$ theo Bài tập 5. Cấu trúc này không phải là $\aleph_1$-bão hòa, vì bỏ qua kiểu $+\infty$ trên $\mathbb{Q}$.

*Các siêu tích.* Cho $\mathcal{L}$ đếm được và $U$ là một siêu lọc không đầy đủ đếm được. Theo @thm:ulpr-countable-saturation, mỗi siêu tích theo $U$ thực hiện mỗi kiểu bộ phận trên mỗi tập tham số đếm được. Vậy siêu tích ấy là $\aleph_1$-bão hòa. Đây là tên gọi mà Chương 3 đã hứa.
:::

## Một biến là đủ

Định nghĩa nói về các kiểu theo một biến. Các kiểu ấy cũng đủ cho các bộ và cho các kiểu bộ phận.

::: lemma lem:mtyp-one-variable (Từ một biến tới nhiều biến)
Cho $\mathfrak{M}$ là một cấu trúc $\kappa$-bão hòa và $A \subseteq M$ với $\lvert A \rvert < \kappa$. Khi đó với mỗi $n \geq 1$:

1. mỗi $p \in S_n(A)$ được thực hiện trong $\mathfrak{M}$;
2. mỗi kiểu bộ phận trên $A$ theo $n$ biến được thực hiện trong $\mathfrak{M}$.
:::

::: proof
1. Ta quy nạp theo $n$; trường hợp $n = 1$ chính là định nghĩa. Cho $p(x, y) \in S_{n+1}(A)$ với $x = (x_1, \dots, x_n)$ và thêm một biến $y$. Gọi $p'(x)$ là tập các công thức của $p$ mà trong đó $y$ không tự do. Tập này là một kiểu bộ phận và là đầy đủ, nên $p' \in S_n(A)$. Theo giả thiết quy nạp, có một $b \in M^n$ thực hiện $p'$. Đặt
$$ q(y) = \{\psi(b, y) : \psi(x, y) \in p\} , $$
một tập công thức trên $A \cup \{b_1, \dots, b_n\}$. Mỗi phần hữu hạn của $q$ đến từ các công thức $\psi_1, \dots, \psi_k \in p$, và hội $\psi$ của chúng thuộc $p$. Khi đó $\exists y \, \psi$ thuộc $p$, vì $\psi \wedge \neg \exists y \, \psi$ không có nghiệm. Vậy $\exists y \, \psi \in p'$, và $\mathfrak{M} \models \exists y \, \psi(b, y)$. Do đó $q$ là một kiểu bộ phận. Kiểu này là đầy đủ, vì mỗi công thức trên $A \cup \{b_1, \dots, b_n\}$ theo $y$ có dạng $\chi(b, y)$ với $\chi(x, y)$ là một công thức trên $A$, và $\chi$ hoặc $\neg \chi$ thuộc $p$. Tập $A \cup \{b_1, \dots, b_n\}$ có cỡ nhỏ hơn $\kappa$, vì $\kappa$ vô hạn. Vậy có một $c \in M$ thực hiện $q$, và $(b, c)$ thực hiện $p$.

2. Mỗi kiểu bộ phận trên $A$ là tập con của một kiểu đầy đủ trên $A$, như đã chỉ ra sau @prop:mtyp-realize. Áp dụng phần 1 cho kiểu đầy đủ này.
:::

## Sự tồn tại của các mở rộng bão hòa

::: theorem thm:mtyp-saturated-exists (Các mở rộng sơ cấp bão hòa)
Cho $\kappa \geq \lvert \mathcal{L} \rvert$ là một bản số, và $\mathfrak{M}$ là một $\mathcal{L}$-cấu trúc với $\lvert M \rvert \leq 2^\kappa$. Khi đó $\mathfrak{M}$ có một mở rộng sơ cấp $\mathfrak{N}$ là $\kappa^+$-bão hòa và thỏa mãn $\lvert N \rvert \leq 2^\kappa$.
:::

::: proof
*Một bước.* Cho $\mathfrak{M}'$ là một cấu trúc với $\lvert M' \rvert \leq 2^\kappa$. Gọi $I$ là tập các cặp $(A, p)$ thỏa mãn $A \subseteq M'$, $\lvert A \rvert \leq \kappa$ và $p \in S_1^{\mathfrak{M}'}(A)$. Một tập con có cỡ không vượt quá $\kappa$ là ảnh của một ánh xạ từ $\kappa$, hoặc là tập rỗng. Vậy có nhiều nhất $(2^\kappa)^\kappa + 1 = 2^{\kappa \cdot \kappa} = 2^\kappa$ tập $A$ như vậy (@prop:crd-power-laws). Với mỗi tập $A$ trong số đó, $\mathcal{L}(A)$ có nhiều nhất $\kappa$ công thức, nên có nhiều nhất $2^\kappa$ tập công thức trên $A$. Do đó $\lvert I \rvert \leq 2^\kappa \cdot 2^\kappa = 2^\kappa$. Theo phần 2 của @prop:mtyp-realize, có một mở rộng sơ cấp $\mathfrak{M}''$ của $\mathfrak{M}'$ thực hiện mỗi $p$ với $(A, p) \in I$, và
$$ \lvert M'' \rvert \leq \lvert M' \rvert + \lvert \mathcal{L} \rvert + \lvert I \rvert \leq 2^\kappa . $$

*Xích.* Bằng đệ quy siêu hạn (@thm:tfr-recursion), ta định nghĩa $\mathfrak{M}_\alpha$ với $\alpha < \kappa^+$. Đặt $\mathfrak{M}_0 = \mathfrak{M}$ và $\mathfrak{M}_{\alpha + 1} = (\mathfrak{M}_\alpha)''$, được chọn theo bước trên. Với một số thứ tự giới hạn $\lambda$, lấy $\mathfrak{M}_\lambda$ là hợp của các $\mathfrak{M}_\alpha$ với $\alpha < \lambda$. Theo @thm:mstr-elementary-chain và quy nạp, ta có $\mathfrak{M}_\alpha \preccurlyeq \mathfrak{M}_\beta$ với $\alpha < \beta$. Mỗi $\mathfrak{M}_\alpha$ có cỡ không vượt quá $2^\kappa$: tại một số thứ tự giới hạn $\lambda < \kappa^+$, hợp ấy có nhiều nhất $\lvert \lambda \rvert \leq \kappa$ thành viên, nên có cỡ không vượt quá $\kappa \cdot 2^\kappa = 2^\kappa$ (@thm:crd-union-bound). Gọi $\mathfrak{N}$ là hợp của mọi $\mathfrak{M}_\alpha$ với $\alpha < \kappa^+$. Khi đó $\mathfrak{M} \preccurlyeq \mathfrak{N}$, và $\lvert N \rvert \leq \kappa^+ \cdot 2^\kappa = 2^\kappa$, vì $\kappa < 2^\kappa$ theo @thm:cantor-power-set, và do đó $\kappa^+ \leq 2^\kappa$.

*Tính bão hòa.* Cho $A \subseteq N$ với $\lvert A \rvert \leq \kappa$, và $p \in S_1^{\mathfrak{N}}(A)$. Mỗi $a \in A$ nằm trong một $M_{\alpha_a}$ nào đó. Tập các $\alpha_a$ có cỡ không vượt quá $\kappa$, và $\kappa^+$ là chính quy (@thm:cof-successor-regular). Vậy tập này bị chặn bởi một $\alpha < \kappa^+$ nào đó, và $A \subseteq M_\alpha$. Theo @rem:mtyp-extension-types, $p \in S_1^{\mathfrak{M}_\alpha}(A)$. Vậy $\mathfrak{M}_{\alpha + 1}$ thực hiện $p$, và $\mathfrak{N}$ cũng thực hiện $p$.
:::

Nếu xích chỉ có độ dài $\omega$, thì một tập đếm được $A$ có thể lấy một phần tử từ mỗi $M_m$, và không $M_m$ nào chứa $A$. Tính chính quy của $\kappa^+$ ngăn khả năng này.

::: corollary cor:mtyp-saturated-size (Hai hệ quả)

1. Với mỗi cấu trúc $\mathfrak{M}$ và mỗi $\kappa$ vô hạn, $\mathfrak{M}$ có một mở rộng sơ cấp $\kappa$-bão hòa.
2. Cho $\kappa \geq \lvert \mathcal{L} \rvert$ với $2^\kappa = \kappa^+$. Mỗi cấu trúc vô hạn $\mathfrak{M}$ thỏa mãn $\lvert M \rvert \leq \kappa^+$ có một mở rộng sơ cấp bão hòa có cỡ $\kappa^+$.
:::

::: proof
1. Đặt $\lambda = \lvert M \rvert + \lvert \mathcal{L} \rvert + \kappa$. Khi đó $\lvert M \rvert \leq \lambda < 2^\lambda$, và @thm:mtyp-saturated-exists cho ta một mở rộng sơ cấp $\lambda^+$-bão hòa. Mở rộng này là $\kappa$-bão hòa, vì $\kappa < \lambda^+$.

2. Định lý cho ta một cấu trúc $\kappa^+$-bão hòa $\mathfrak{N} \succcurlyeq \mathfrak{M}$ với $\lvert N \rvert \leq 2^\kappa = \kappa^+$. Giả sử $\lvert N \rvert \leq \kappa$. Tập $\{x \neq a : a \in N\}$ là một kiểu bộ phận trên $N$, vì $N$ vô hạn, và $\lvert N \rvert < \kappa^+$. Theo @lem:mtyp-one-variable, kiểu này được thực hiện trong $\mathfrak{N}$, vô lý. Vậy $\lvert N \rvert = \kappa^+$, và $\mathfrak{N}$ là $\lvert N \rvert$-bão hòa.
:::

Giả thuyết continuum là trường hợp $\kappa = \aleph_0$ của đẳng thức $2^\kappa = \kappa^+$. Vậy dưới giả thuyết continuum, mỗi cấu trúc vô hạn có cỡ không vượt quá $\aleph_1$ trong một ngôn ngữ đếm được có một mở rộng sơ cấp bão hòa có cỡ $\aleph_1$. Khi không có một giả thiết như vậy, có thể không có mô hình bão hòa nào có một cỡ cho trước. Một thứ tự trù mật $\aleph_1$-bão hòa không có điểm đầu mút chứa một bản sao của $\mathbb{Q}$ và thực hiện mỗi lát cắt trong số $2^{\aleph_0}$ lát cắt của bản sao này (Bài tập 6). Vậy nếu $2^{\aleph_0} > \aleph_1$, thì không thứ tự trù mật nào không có điểm đầu mút và có cỡ $\aleph_1$ là bão hòa.

Chương 8 chỉ ra rằng một lý thuyết đầy đủ có một mô hình bão hòa đếm được khi và chỉ khi mỗi $S_n(T)$ là đếm được. Chương 11 đưa ra các mô hình bão hòa ở mỗi cỡ chính quy không đếm được cho những lý thuyết mà chương ấy nghiên cứu, và Mục 7.8 tìm các trường đóng đại số bão hòa.

@fig:mtyp-chain cho thấy xích trong chứng minh.

::: figure fig:mtyp-chain {fig=f8-mtyp-chain width=0.9}
Xích $\mathfrak{M}_0 \preccurlyeq \mathfrak{M}_1 \preccurlyeq \cdots$ có độ dài $\kappa^+$ trong chứng minh của @thm:mtyp-saturated-exists. Một tập $A$ có cỡ $\kappa$ là tập con của miền của một $\mathfrak{M}_\alpha$, và một kiểu trên $A$ được thực hiện trong $\mathfrak{M}_{\alpha + 1}$. Hình vẽ cho thấy vài bước trong số $\kappa^+$ bước và một bước giới hạn.
:::

::: check chk:mtyp-saturated

1. Tập vô hạn $\mathbb{N}$, trong ngôn ngữ rỗng, có phải là $\aleph_1$-bão hòa không?
2. Trong chứng minh của @thm:mtyp-saturated-exists, cận $\kappa \geq \lvert \mathcal{L} \rvert$ được dùng ở đâu?
3. Cho $\mathfrak{M}$ là một cấu trúc $\aleph_0$-bão hòa. Chỉ ra rằng mỗi kiểu bộ phận theo hai biến trên một tập hữu hạn được thực hiện trong $\mathfrak{M}$.
:::
