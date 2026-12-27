---
title: "Ít kiểu"
source: content/F8-model-theory/10-morley-rank/04-morr-omega-stable.md
source_hash: "e349abc1"
translator: agent
reviewed_by: ""
---

Mục 10.3 đã mô tả một kiểu có hạng bằng một công thức. Do đó một lý thuyết mà mỗi công thức đều có hạng thì có ít kiểu. Mục này cũng chứng minh chiều ngược lại: một công thức không có hạng tạo ra một cây, và cây ấy tạo ra quá nhiều kiểu.

::: definition def:morr-omega-stable (Lý thuyết ω-ổn định và lý thuyết siêu việt hoàn toàn)
Cho $T$ là một lý thuyết đầy đủ có mô hình vô hạn.

1. Cho $\kappa$ là một bản số vô hạn. Lý thuyết $T$ là *$\kappa$-ổn định* nếu $\lvert S_1(A) \rvert \leq \kappa$ với mỗi mô hình $\mathfrak{M}$ của $T$ và mỗi $A \subseteq M$ thỏa mãn $\lvert A \rvert \leq \kappa$. Một **lý thuyết ω-ổn định** là một lý thuyết $\aleph_0$-ổn định.
2. Lý thuyết $T$ là một **lý thuyết siêu việt hoàn toàn** (totally transcendental) nếu mỗi công thức với tham số trong một mô hình của $T$ có hạng Morley khác $\infty$.
:::

Một cấu trúc được gọi là ω-ổn định nếu lý thuyết của nó là ω-ổn định. Định nghĩa này đếm các kiểu theo một biến. Như vậy là đủ.

::: lemma lem:morr-stable-tuples (Từ một biến tới nhiều biến)
Cho $T$ là một lý thuyết $\kappa$-ổn định, $\mathfrak{M} \models T$ và $A \subseteq M$ với $\lvert A \rvert \leq \kappa$. Khi đó $\lvert S_n(A) \rvert \leq \kappa$ với mỗi $n \geq 1$.
:::

::: proof
Ta quy nạp theo $n$. Giả sử khẳng định đúng với $n$. Theo @prop:mtyp-realize, có một mở rộng sơ cấp $\mathfrak{N}$ của $\mathfrak{M}$ thực hiện mỗi $p \in S_n(A)$. Với mỗi $p$, chọn một bộ $b_p$ thực hiện $p$. Cho $q(x, y) \in S_{n+1}(A)$, trong đó $x$ có độ dài $n$, và gọi $p \in S_n(A)$ là tập các công thức trong $q$ không chứa $y$. Nếu $\theta_1, \dots, \theta_m \in q$, thì công thức $\exists y \, (\theta_1 \wedge \dots \wedge \theta_m)$ thuộc $p$, nên $b_p$ thỏa mãn công thức này. Vậy các công thức $\theta(b_p, y)$ với $\theta \in q$ tạo thành một kiểu bộ phận. Chúng tạo thành một kiểu đầy đủ $q^* \in S_1(A \cup b_p)$, vì với mỗi $\theta(x, y)$, công thức $\theta$ hoặc $\neg \theta$ thuộc $q$. Cặp $(p, q^*)$ xác định $q$. Có nhiều nhất $\kappa$ kiểu $p$, và với mỗi $p$ có nhiều nhất $\kappa$ kiểu $q^*$. Vậy $\lvert S_{n+1}(A) \rvert \leq \kappa \cdot \kappa = \kappa$.
:::

::: theorem thm:morr-totally-transcendental (Hạng và số các kiểu)
Cho $T$ là một $\mathcal{L}$-lý thuyết đầy đủ có mô hình vô hạn.

1. Nếu $T$ siêu việt hoàn toàn, thì $\lvert S_n(A) \rvert \leq \max(\lvert A \rvert, \lvert \mathcal{L} \rvert)$ với mỗi $n \geq 1$ và mỗi tập con $A$ của một mô hình của $T$. Vậy $T$ là $\kappa$-ổn định với mỗi $\kappa \geq \lvert \mathcal{L} \rvert$.
2. Nếu $T$ không siêu việt hoàn toàn, thì có một tập con đếm được $A$ của một mô hình và một $n \geq 1$ sao cho $\lvert S_n(A) \rvert \geq 2^{\aleph_0}$. Vậy $T$ không ω-ổn định.
3. Cho $\mathcal{L}$ đếm được. Khi đó $T$ là ω-ổn định khi và chỉ khi $T$ siêu việt hoàn toàn, và trong trường hợp đó $T$ là $\kappa$-ổn định với mỗi $\kappa$ vô hạn.
:::

::: proof
*Phần 1.* Với $p \in S_n(A)$, chọn một công thức $\varphi_p \in p$ có hạng $\operatorname{MR}(p)$ và bậc $\operatorname{MD}(p)$. Giả sử $\varphi_p = \varphi_q$. Cả hai kiểu đều chứa công thức này, và đều có hạng bằng hạng của nó. Theo phần 1 của @prop:morr-type-formula, hai kiểu bằng nhau. Vậy $p \mapsto \varphi_p$ là đơn ánh. Số các $\mathcal{L}(A)$-công thức không vượt quá $\max(\lvert A \rvert, \lvert \mathcal{L} \rvert)$.

*Phần 2.* Cho $\varphi$ là một công thức theo $n$ biến có hạng $\infty$. Ta có thể lấy các tham số của nó trong một mô hình $\aleph_0$-bão hòa $\mathfrak{M}$. Các số thứ tự là hạng của một tập con định nghĩa được của $M^n$ tạo thành một tập, nên có một số thứ tự $\beta$ lớn hơn tất cả các số thứ tự ấy. Vậy một tập con định nghĩa được của $M^n$ có hạng ít nhất là $\beta$ thì có hạng $\infty$.

Giả sử $\operatorname{MR}(X) = \infty$. Khi đó $\operatorname{MR}(X) \geq \beta + 1$, nên $X$ chứa hai tập định nghĩa được rời nhau có hạng ít nhất là $\beta$. Cả hai có hạng $\infty$. Vậy $X$ là hợp rời của hai tập định nghĩa được có hạng $\infty$: một trong hai tập này và phần bù của nó trong $X$. Ta áp dụng điều này nhiều lần liên tiếp, bắt đầu với $\varphi_\emptyset = \varphi$. Nhờ đó, với mỗi xâu nhị phân hữu hạn $s$, ta được một công thức $\varphi_s$ có hạng $\infty$, sao cho $\varphi_s$ tương đương với $\varphi_{s0} \vee \varphi_{s1}$ và không phần tử nào thỏa mãn cả $\varphi_{s0}$ lẫn $\varphi_{s1}$. @fig:morr-tree cho thấy cây này.

Gọi $A$ là tập các tham số của mọi $\varphi_s$. Tập này đếm được. Với một dãy nhị phân vô hạn $f$, gọi $f|k$ là xâu gồm $k$ số hạng đầu tiên của $f$. Mỗi công thức $\varphi_{f|k}$ với $k \in \mathbb{N}$ có nghiệm và kéo theo các công thức đứng trước nó, tức là $\varphi_{f|j}$ với $j \leq k$. Vậy chúng tạo thành một kiểu bộ phận, và kiểu này là tập con của một $p_f \in S_n(A)$ nào đó. Nếu $f \neq g$, gọi $k$ là vị trí đầu tiên mà hai dãy khác nhau, và đặt $s = f|k = g|k$. Khi đó $p_f$ và $p_g$ chứa hai công thức $\varphi_{s0}$ và $\varphi_{s1}$, mỗi kiểu chứa một công thức. Vậy $p_f \neq p_g$, và có $2^{\aleph_0}$ kiểu. Theo @lem:morr-stable-tuples, $T$ không ω-ổn định.

*Phần 3* suy ra từ phần 1 và phần 2, với $\lvert \mathcal{L} \rvert = \aleph_0$.
:::

::: figure fig:morr-tree {fig=f8-morr-tree width=0.85}
Cây các công thức xuất phát từ một công thức có hạng $\infty$. Mỗi công thức là tuyển của hai công thức ở ngay dưới nó, và hai công thức này loại trừ nhau. Cây có vô hạn đếm được công thức và có $2^{\aleph_0}$ đường đi vô hạn. Đường đi được đánh dấu ứng với một kiểu. Hình vẽ dừng sau ba mức.
:::

Chương 12 nghiên cứu các lý thuyết chỉ $\kappa$-ổn định với một số $\kappa$.

::: example ex:morr-stable-examples (Bốn lý thuyết)

1. *Các trường đóng đại số.* Cho $A$ là một tập con đếm được của một trường đóng đại số, và gọi $k$ là trường con sinh bởi $A$. Khi đó $k$ đếm được, và $k[x]$ cũng vậy. Một iđêan nguyên tố của $k[x]$ là $0$ hoặc được sinh bởi một đa thức bất khả quy. Vậy $S_1(k)$ đếm được, theo @prop:mtyp-prime-ideals. Mỗi kiểu trên $A$ mở rộng được thành một kiểu trên $k$, nên $S_1(A)$ đếm được. Các lý thuyết $\operatorname{ACF}_0$ và $\operatorname{ACF}_p$ là ω-ổn định. Vậy chúng siêu việt hoàn toàn, và mỗi tập định nghĩa được đều có hạng.
2. *Một quan hệ tương đương có vô hạn lớp vô hạn.* Cho $A$ là một tập đếm được. Theo một kiểu trên $A$, $x$ là một phần tử của $A$, hoặc là một phần tử mới trong lớp của một $a \in A$ nào đó, hoặc là một phần tử không thuộc lớp nào như vậy. Như trong @ex:morr-classes, không có kiểu nào khác, nên lý thuyết này ω-ổn định.
3. *Các thứ tự trù mật.* Tập $S_1(\mathbb{Q})$ có $2^{\aleph_0}$ phần tử (@exr:mtyp-count-cuts), nên lý thuyết của $(\mathbb{Q}, <)$ không ω-ổn định. Theo phần 1 của định lý, có một công thức không có hạng, phù hợp với @ex:morr-dense-order.
4. *Một ngôn ngữ không đếm được.* Cho $\mathcal{L}$ có các hằng $c_i$ với $i \in \mathbb{R}$, và cho $T$ nói rằng các hằng này khác nhau. Giống như trong một tập không có cấu trúc, mọi hạng đều hữu hạn (Mục 10.7), nên $T$ siêu việt hoàn toàn. Nhưng $S_1(\emptyset)$ chứa $2^{\aleph_0}$ kiểu $x = c_i$, và $T$ không ω-ổn định. Trong một ngôn ngữ không đếm được, chỉ có một chiều đúng, theo phần 2.
:::

Để chỉ ra rằng một lý thuyết không ω-ổn định, hãy tìm một cây, chẳng hạn từ các lớp kề của một dãy giảm các nhóm định nghĩa được, như @exr:morr-integers làm với $(\mathbb{Z}, +)$.

::: pitfall pit:morr-unstable-definable (Một công thức xấu là đủ)
Tính ω-ổn định là một tính chất của tất cả các tập định nghĩa được cùng một lúc. Trường $\mathbb{C}$ cùng với một vị từ cho $\mathbb{R}$ không ω-ổn định. Thứ tự của $\mathbb{R}$ định nghĩa được trong cấu trúc này, và theo @exr:morr-orders, như vậy là đủ: $x < y$ khi và chỉ khi $y - x$ là bình phương khác không của một phần tử của $\mathbb{R}$.
:::

::: check chk:morr-omega-stable

1. Chỉ ra trực tiếp từ định nghĩa rằng lý thuyết của một tập vô hạn trong ngôn ngữ rỗng là $\kappa$-ổn định với mỗi $\kappa$ vô hạn. Có bao nhiêu $1$-kiểu trên một tập $A$?
2. Cho $T$ là ω-ổn định. Chỉ ra rằng $T$ nhỏ theo nghĩa của @def:omty-small-theory nếu ngôn ngữ của nó đếm được.
:::
