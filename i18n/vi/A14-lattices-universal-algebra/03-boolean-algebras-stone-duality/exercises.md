---
title: "Bài tập"
source: content/A14-lattices-universal-algebra/03-boolean-algebras-stone-duality/exercises.md
source_hash: "ce273831"
translator: agent
reviewed_by: ""
---

::: exercise exr:stn-atoms {level=1}
Cho $A$ là một đại số Boole. Chứng minh rằng $p \in A$ là một nguyên tử khi và chỉ khi $\widehat{p}$ có đúng một điểm. Chứng minh rằng một điểm $U$ của $S(A)$ là cô lập khi và chỉ khi $U = \mathord{\uparrow} p$ với một nguyên tử $p$ nào đó.
:::

::: exercise exr:stn-finite {level=1}
Cho $A$ là một đại số Boole hữu hạn có $n$ nguyên tử. Chứng minh rằng $S(A)$ là một không gian rời rạc có $n$ điểm.
:::

::: exercise exr:stn-empty {level=1}
Chứng minh rằng không gian Stone của đại số một phần tử là rỗng và $\operatorname{Clop} \varnothing$ là đại số một phần tử. Kiểm tra @thm:stn-recover với $X = \varnothing$.
:::

::: exercise exr:stn-cofinite-map {level=1}
Cho $h \colon \operatorname{FC}(\mathbb{N}) \to \{0, 1\}$ biến các tập đối hữu hạn thành $1$ và các tập hữu hạn thành $0$. Chứng minh rằng $h$ là một đồng cấu. Tìm $h^*$, lọc $h^{-1}(1)$ và tập đóng ứng với lọc đó trong $S(\operatorname{FC}(\mathbb{N}))$. Kiểm tra phần (4) của @thm:stn-maps với $h$.
:::

::: exercise exr:stn-metrizable {level=2}
Cho $X$ là một không gian Boole với $\operatorname{Clop} X$ đếm được. Chứng minh rằng $X$ khả mêtric. Chứng minh cả chiều ngược lại.
:::

::: exercise exr:stn-cylinders {level=2}
Chứng minh rằng mỗi tập con vừa mở vừa đóng của $2^{\mathbb{N}}$ là hợp của một tập các trụ $[t]$, trong đó mọi từ $t$ có cùng độ dài. Cho $h \colon 2^{\mathbb{N}} \to C$ là phép đồng phôi của @thm:tych-cantor-cube. Chứng minh rằng $h([t])$ là một mảnh mức $n$ của @ex:stn-cantor-clopen với mỗi từ $t$ có độ dài $n$.
:::

::: exercise exr:stn-subalgebras {level=2}
Cho $D$ là một đại số con của một đại số Boole $A$, và cho $U \sim V$ nghĩa là $U \cap D = V \cap D$, với $U, V \in S(A)$.

1. Chứng minh rằng $\sim$ là một tập con đóng của $S(A) \times S(A)$, và không gian thương $S(A) / {\sim}$ đồng phôi với $S(D)$.
2. Cho $X$ là một không gian Boole và $E$ là một quan hệ tương đương trên $X$ sao cho $X / E$ là một không gian Boole. Chứng minh rằng các tập vừa mở vừa đóng mà mỗi tập là một hợp của các lớp của $E$ lập thành một đại số con, và đại số con này cho lại $E$ theo phần 1.
3. Tìm quan hệ $\sim$ cho $\operatorname{FC}(\mathbb{N}) \subseteq \mathcal{P}(\mathbb{N})$.
:::

::: exercise exr:stn-generated {level=2}
Cho các phần tử $g_1, \dots, g_n$ sinh ra một đại số Boole $B$. Với $\epsilon \in \{0, 1\}^n$, cho $m_\epsilon = g_1^{\epsilon_1} \wedge \dots \wedge g_n^{\epsilon_n}$, trong đó $g^1 = g$ và $g^0 = g'$. Chứng minh rằng các phần tử khác không $m_\epsilon$ là các nguyên tử của $B$, và $B$ có nhiều nhất $2^{2^n}$ phần tử. Chứng minh rằng đẳng thức xảy ra khi và chỉ khi $B$ tự do trên $g_1, \dots, g_n$.
:::

::: exercise exr:stn-intervals {level=2}
Cho $Q = \mathbb{Q} \cap [0, 1)$. Chứng minh rằng các hợp hữu hạn của các tập $Q \cap [a, b)$ với $a, b \in \mathbb{Q}$ lập thành một đại số con đếm được không có nguyên tử của $\mathcal{P}(Q)$. Không gian Stone của nó là gì?
:::

::: exercise exr:stn-compute {level=2 compute=true}
Với mỗi đại số Boole $\mathcal{P}(\{1, \dots, n\})$ với $n = 1, 2, 3, 4$, liệt kê mọi siêu lọc bằng cách duyệt qua mọi tập con của đại số. Kiểm tra rằng có $n$ siêu lọc và mỗi siêu lọc là siêu lọc chính. Dùng gói `examples/A14/stone`.
:::

::: exercise exr:stn-nonprincipal {level=2}
Chứng minh rằng một đại số Boole vô hạn có một siêu lọc không chính.
:::

::: exercise exr:stn-ro-reals {level=3}
Chứng minh rằng $\operatorname{RO}(\mathbb{R})$ là một đại số Boole đầy đủ không có nguyên tử, có cùng lực lượng với $\mathbb{R}$. Suy ra rằng nó không đẳng cấu với tập lũy thừa nào, và không gian Stone của nó là cực không liên thông và không có điểm cô lập.
:::

::: exercise exr:stn-ed-zero-dim {level=3}
1. Chứng minh rằng một không gian Hausdorff compact cực không liên thông $X$ là không chiều, và suy ra rằng $\operatorname{Clop} X$ đầy đủ.
2. Suy ra rằng, sai khác một phép đẳng cấu, các đại số Boole đầy đủ chính là các đại số $\operatorname{Clop} X$ của các không gian Hausdorff compact cực không liên thông.
3. Trong $\beta \mathbb{N} = S(\mathcal{P}(\mathbb{N}))$, cho $O$ mở và $a = \{n : \mathord{\uparrow} \{n\} \in O\}$. Chứng minh rằng bao đóng của $O$ là $\widehat{a}$.
:::

::: exercise exr:stn-completion {level=3}
Cho $A$ là một đại số Boole. Chứng minh rằng $a \mapsto \widehat{a}$ là một đồng cấu đơn ánh từ $A$ vào $\operatorname{RO}(S(A))$, và mỗi phần tử khác không của $\operatorname{RO}(S(A))$ chứa một $\widehat{a}$ khác rỗng. Chứng minh rằng ánh xạ là toàn ánh khi $A$ đầy đủ.
:::

::: exercise exr:stn-chains {level=4 source=burrissankappanavar1981}
Cho $C$ là một xích có ít nhất hai phần tử, với tôpô thứ tự (@def:tsp-order-topology). Chứng minh rằng $C$ là một không gian Boole khi và chỉ khi $C$ là một dàn đại số (@def:ltc-compact). Ta viết $p \prec q$ khi $p < q$ và không có phần tử nào nằm thực sự giữa $p$ và $q$.

1. Chứng minh rằng $C$ là một không gian Hausdorff, và nó compact khi và chỉ khi nó là một dàn đầy đủ.
2. Cho $C$ đầy đủ. Chứng minh rằng $k \in C$ là một phần tử compact khi và chỉ khi $k = 0$ hoặc $p \prec k$ với ít nhất một $p$.
3. Cho $C$ đầy đủ. Chứng minh rằng $C$ là dàn đại số khi và chỉ khi với mọi $a < b$ có $p \prec q$ với $a \le p < q \le b$. Chứng minh rằng điều này đúng khi và chỉ khi $C$ không chiều.
:::

::: exercise exr:stn-lean {level=2 lean=true}
Trong Lean, các tập con của một kiểu lập thành đại số Boole `Set α`. Chứng minh rằng các nguyên tử của nó là các tập một phần tử.

```lean
example {α : Type*} (s : Set α) : IsAtom s ↔ ∃ x, s = {x} := by
  sorry
```
:::

## Cùng trao đổi

- Chứng minh tính compact trong @thm:stn-stone-space dùng bổ đề siêu lọc, và bổ đề này dựa trên bổ đề Zorn. Với những đại số nào của chương này, bạn có thể liệt kê mọi siêu lọc mà không cần bổ đề đó?
- Ánh xạ đối ngẫu của @ex:stn-inclusion-dual ép toàn bộ $\beta \mathbb{N} \setminus \mathbb{N}$ thành một điểm. Hãy thảo luận những đại số con nào của $\mathcal{P}(\mathbb{N})$ sẽ giữ lại nhiều hơn phần đó.
- *Dạy lại cho người khác.* Giải thích trên bảng đen vì sao mỗi tập con vừa mở vừa đóng của tập Cantor là một hợp hữu hạn của các mảnh. Sau đó giải thích vì sao tập Cantor là không gian của mỗi đại số Boole đếm được, không có nguyên tử và có $0 \ne 1$.
- Dự án: Mở rộng gói để liệt kê các đại số con của $\mathcal{P}(\{1, \dots, n\})$ với $n \le 5$. Kiểm tra rằng số các đại số con bằng số phân hoạch của một tập có $n$ phần tử, như @exr:stn-subalgebras dự đoán.
