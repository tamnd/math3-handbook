---
title: "Bài tập"
source: content/F10-topos-theory/01-presheaf-categories/exercises.md
source_hash: "d4c91a33"
translator: agent
reviewed_by: ""
---

::: exercise exr:pshf-chain-four {level=1}
Liệt kê các sàng trên mỗi giai đoạn của xích $[4]$. Hãy đọc giai đoạn $3$ là ngày đầu tiên, và cho biết ý nghĩa của mỗi giá trị chân lý tại giai đoạn này. Hạn chế mỗi giá trị ấy về giai đoạn $1$.
:::

::: exercise exr:pshf-triangle-regular {level=1}
Tam giác của @ex:pshf-classify có 18 đồ thị con. Chỉ ra rằng đúng 8 đồ thị con trong số đó thỏa mãn $\neg\neg A = A$. Hãy dùng mô tả của $\neg\neg A$ sau @fig:pshf-negation.
:::

::: exercise exr:pshf-endomap {level=1}
Cho $\mathbb{N}$ là vị nhóm các số tự nhiên với phép cộng. Chỉ ra rằng một tiền bó trên $\mathbb{N}$ là một tập $X$ cùng một ánh xạ $\sigma \colon X \to X$. Hãy mô tả $\mathsf{y}(\ast)$ theo cách này và vẽ nó.
:::

::: exercise exr:pshf-omega-global {level=1}
Tìm các phần tử toàn cục của $\Omega$ với các đồ thị. Kiểm tra rằng chúng tương ứng với các đồ thị con của $1$.
:::

::: exercise exr:pshf-omega-endomap {level=2}
Với vị nhóm $\mathbb{N}$ của @exr:pshf-endomap, chỉ ra rằng có một song ánh giữa $\Omega(\ast)$ và $\{0, 1, 2, \dots\} \cup \{\infty\}$. Tìm tác động của $1 \in \mathbb{N}$ lên nó. Với một tập con $A$ của $X$ có $\sigma(A) \subseteq A$, $\chi_A(x)$ đo điều gì?
:::

::: exercise exr:pshf-opens {level=2}
Cho $U$ và $V$ là hai tập mở của một không gian, không tập nào nằm trong tập kia. Đếm các sàng trên mỗi vật của tập sắp thứ tự bộ phận $\{U \cap V, U, V, U \cup V\}$.
:::

::: exercise exr:pshf-no-complement {level=2}
1. Chỉ ra rằng đồ thị con của $\mathsf{y}(E)$ chỉ gồm một đỉnh $s$ không có phần bù trong $\operatorname{Sub}(\mathsf{y}(E))$.
2. Chỉ ra rằng trong một đại số Heyting bất kỳ, một phần bù của $a$, nếu tồn tại, là $\neg a$.
:::

::: exercise exr:pshf-peirce {level=2}
Cho $P = \mathsf{y}(1)$ trên xích $[2]$. Tìm các tiền bó con $A$ và $B$ với $((A \Rightarrow B) \Rightarrow A) \Rightarrow A \ne P$. Vậy luật Peirce không đúng.
:::

::: exercise exr:pshf-power-vertex {level=2}
Với các đồ thị, hãy tính vật tập lũy thừa $P\mathsf{y}(V)$. Chỉ ra rằng nó là đồ thị $K(\{0, 1\})$ của Mục 1.9.
:::

::: exercise exr:pshf-groupoid-sum {level=2}
Cho $\mathcal{C}$ là một grupoit và $P$ là một tiền bó trên $\mathcal{C}$. Chỉ ra rằng $P$ là một đối tích của các tiền bó con, mỗi tiền bó con là ảnh của một ánh xạ $\mathsf{y}(c) \to P$.
:::

::: exercise exr:pshf-triple-negation {level=2}
Chỉ ra rằng $\neg\neg\neg a = \neg a$ trong mỗi đại số Heyting.
:::

::: exercise exr:pshf-exp-gsets {level=2 compute=true}
Cho $G = \mathbb{Z}/3$, cho $\mathsf{y} = \mathsf{y}(\ast)$, và cho $2$ là một tập có hai phần tử với tác động tầm thường. Hãy dùng `Exponential` và `Nat` của `examples/F10/sieves` để tìm cỡ của $2^{\mathsf{y}}$, $\mathsf{y}^2$, $\mathsf{y}^1$ và $\mathsf{y}^{\mathsf{y}}$, và số các phần tử toàn cục của chúng. Giải thích mỗi số bằng tay.
:::

::: exercise exr:pshf-lean-sieves {level=2 lean=true}
Mathlib có các sàng dưới tên `CategoryTheory.Sieve`, và một tiền thứ tự là một phạm trù. Với một sàng $S$ trên $x$, cho $D(S)$ là tập các $y \le x$ mà mũi tên từ $y$ tới $x$ nằm trong $S$. Chứng minh trong Lean rằng $D(S)$ là một tập dưới nằm trong $\{y : y \le x\}$ và rằng $D(S)$ xác định $S$. Sau đó chứng minh rằng mỗi tập dưới như thế là $D(S)$ với một sàng $S$ nào đó.
:::

::: exercise exr:pshf-finite-distributive {level=3}
Cho $L$ là một dàn phân phối hữu hạn. Cho $J$ là tập các phần tử *bất khả quy theo hợp* của nó: các phần tử $j \ne 0$ sao cho $j = a \vee b$ kéo theo $j = a$ hoặc $j = b$.

1. Chỉ ra rằng $L$ là một đại số Heyting.
2. Chỉ ra rằng $a \mapsto \{ j \in J : j \le a \}$ là một đẳng cấu từ $L$ lên dàn các tập dưới của $J$.
3. Suy ra rằng $L$ đẳng cấu với $\operatorname{Sub}(1)$ với các tiền bó trên $J$.
:::

::: exercise exr:pshf-de-morgan {level=3}
Xét điều kiện sau trên $\mathcal{C}$: với hai mũi tên bất kỳ $f \colon d \to c$ và $f' \colon d' \to c$ có các mũi tên $g$ và $g'$ với $fg = f'g'$. Chỉ ra rằng điều kiện này đúng khi và chỉ khi $\neg A \vee \neg\neg A = P$ với mọi tiền bó $P$ trên $\mathcal{C}$ và mọi $A \subseteq P$. Những ví dụ xuyên suốt nào thỏa mãn điều kiện này?
:::

::: exercise exr:pshf-slice-exponential {level=3}
Cho $P$ là một tiền bó trên $\mathcal{C}$, và cho $\pi \colon \operatorname{el}(P) \to \mathcal{C}$ đưa $(c, x)$ tới $c$. Chỉ ra rằng $\pi^*(Y^X) \cong (\pi^* Y)^{\pi^* X}$ với mọi tiền bó $X$ và $Y$ trên $\mathcal{C}$. Qua @thm:pshf-slice, $\pi^*$ đưa $X$ tới phép chiếu $X \times P \to P$.
:::

::: exercise exr:pshf-monoid-truth {level=3}
Cho $M$ là một vị nhóm. Chỉ ra rằng tiền bó cuối trên $M$ có đúng hai tiền bó con. Sau đó chỉ ra rằng với mỗi $n \ge 2$ có một vị nhóm có đúng $n$ giá trị chân lý tại giai đoạn duy nhất của nó. Hãy thử $\{0, 1, \dots, k\}$ với tích $\max(a, b)$.
:::

::: exercise exr:pshf-cauchy {level=4 source=moerdijkvanoosten2007}
Một tiền bó $X$ là *xạ ảnh* khi với mỗi toàn cấu $p \colon Y \to Z$, mỗi ánh xạ $X \to Z$ bằng $p u$ với một $u \colon X \to Y$ nào đó. Nó là *không phân tích được* khi nó không phải là vật đầu và mỗi đẳng cấu $X \cong U + V$ có $U$ hoặc $V$ là vật đầu. Một mũi tên lũy đẳng $e = ee$ *chẻ* khi $e = ip$ với $pi = 1$. Bài tập này chỉ ra rằng $\mathsf{PSh}(\mathcal{C})$ xác định $\mathcal{C}$ khi mọi mũi tên lũy đẳng của $\mathcal{C}$ đều chẻ.

1. Chỉ ra rằng mỗi $\mathsf{y}(c)$ là xạ ảnh và không phân tích được.
2. Chỉ ra rằng một co rút của một tiền bó xạ ảnh không phân tích được là xạ ảnh và không phân tích được.
3. Cho $X$ là xạ ảnh và không phân tích được. Hãy dùng toàn cấu từ đối tích của các $\mathsf{y}(c)$ lấy trên mọi phần tử $x \in X(c)$ để chỉ ra rằng $X$ là một co rút của một $\mathsf{y}(c)$ nào đó.
4. Cho $X$ là một co rút của $\mathsf{y}(c)$, và giả sử mọi mũi tên lũy đẳng của $\mathcal{C}$ đều chẻ. Chỉ ra rằng $X \cong \mathsf{y}(d)$ với một $d$ nào đó.
5. Kết luận: nếu mọi mũi tên lũy đẳng đều chẻ trong $\mathcal{C}$ và trong $\mathcal{D}$, và $\mathsf{PSh}(\mathcal{C}) \simeq \mathsf{PSh}(\mathcal{D})$, thì $\mathcal{C} \simeq \mathcal{D}$.
:::

## Cùng trao đổi

- Với các đồ thị, “cạnh nằm trong $A$” và “cả hai đầu mút của cạnh nằm trong $A$” là hai giá trị chân lý khác nhau. Hãy giải thích cho một người bạn vì sao, dựa vào @fig:pshf-omega-graph.
- Luật bài trung không đúng với các tập lớn dần nhưng đúng với các $G$-tập. Điều gì ở thời gian phá vỡ luật ấy, và điều gì ở tính đối xứng giữ được nó?
- *Giảng lại.* Hãy dẫn một người bạn đi qua sổ tên của Mục 1.1. Hãy để người bạn tìm $\Omega$ cho ba ngày trước khi bạn cho xem @ex:pshf-sieves.
- Dự án: Liệt kê mọi đồ thị có nhiều nhất hai đỉnh và hai cạnh. Với mỗi đồ thị, hãy đếm các đồ thị con của nó và các đồ thị con với $\neg\neg A = A$ bằng gói của Mục 1.4. Hãy tìm một quy tắc cho số thứ hai.
