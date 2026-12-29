---
title: "Bài tập"
source: content/F11-homotopy-type-theory/06-higher-inductive-types/exercises.md
source_hash: "793d59d4"
translator: agent
reviewed_by: ""
---

::: exercise exr:hits-circle-double {level=1}
Định nghĩa $d : S^1 \to S^1$ nhờ đệ quy, với $d(\mathrm{base}) \equiv \mathrm{base}$ và một đường $\mathrm{ap}_d(\mathrm{loop}) = \mathrm{loop} \bullet \mathrm{loop}$. Sau đó hãy tìm một đường từ $\mathrm{ap}_d(\mathrm{loop}^{-1})$ tới một đường có được bằng cách nối các bản sao của $\mathrm{loop}^{-1}$.
:::

::: exercise exr:hits-suspension-small {level=1}
Chứng minh $\Sigma \mathbf{0} \simeq \mathbf{2}$ với hai ánh xạ và hai đồng luân. Sau đó chứng minh rằng $\Sigma \mathbf{1}$ co rút được, với tâm $\mathrm{N}$.
:::

::: exercise exr:hits-pushout-empty {level=1}
Cho $B, C : \mathcal{U}_i$. Chứng minh rằng đối tích thớ của $B \leftarrow \mathbf{0} \rightarrow C$ tương đương với $B + C$.
:::

::: exercise exr:hits-pushout-identity {level=1}
Cho $f : A \to B$. Chứng minh rằng $\mathrm{inl} : B \to B \sqcup^A_{f, \mathrm{id}} A$ là một tương đương. Hãy dùng các ánh xạ đi ra và @lem:hits-contract-base.
:::

::: exercise exr:hits-join-small {level=1}
Chứng minh $A * \mathbf{0} \simeq A$, và chứng minh rằng $A * \mathbf{1}$ co rút được.
:::

::: exercise exr:hits-cofiber-unit {level=2}
Cho $!_A : A \to \mathbf{1}$. Chứng minh rằng đối thớ của $!_A$ là $\Sigma A$, và đối thớ của $\mathrm{id}_A$ co rút được.
:::

::: exercise exr:hits-wedge-maps {level=2}
Cho $(A, a_0)$, $(B, b_0)$ và $(C, c_0)$ là các kiểu có điểm gốc. Chứng minh $(A \vee B \to_\bullet C) \simeq (A \to_\bullet C) \times (B \to_\bullet C)$.
:::

::: exercise exr:hits-interval-funext {level=2}
Gọi $I$ là đối tích thớ của $\mathbf{1} \leftarrow \mathbf{1} \rightarrow \mathbf{1}$, với các điểm $0 := \mathrm{inl}(\star)$ và $1 := \mathrm{inr}(\star)$ và đường $\mathrm{seg} := \mathrm{glue}(\star)$.

1. Chứng minh rằng $I$ co rút được.
2. Cho $f, g : A \to B$ và $H : f \sim g$. Hãy dùng đệ quy trên $I$ và các quy tắc của nó trên các điểm để dựng một đường $f = g$. Không dùng tính ngoại diên của hàm và không dùng tính đơn trị.
:::

::: exercise exr:hits-pushout-cobase {level=2}
Cho $f : A \to B$ là một tương đương và $g : A \to C$. Chứng minh rằng $\mathrm{inr} : C \to B \sqcup^A C$ là một tương đương.
:::

::: exercise exr:hits-circle-families {level=2}
Chứng minh $(S^1 \to \mathcal{U}_i) \simeq \sum_{X : \mathcal{U}_i} (X \simeq X)$. Sau đó cho $X : \mathcal{U}_i$ và $e : X \simeq X$, và chứng minh rằng $\prod_{z : S^1} P_{(X, e)}(z)$ tương đương với $\sum_{x : X} (e(x) = x)$.
:::

::: exercise exr:hits-cycles {level=2 compute=true}
Gọi $\sigma$ là hoán vị của @ex:hits-two-cycles, và $T := \sum_{z : S^1} P_{(\mathrm{Fin}(5), \sigma)}(z)$. Chứng minh rằng với $x, y : \mathrm{Fin}(5)$, có một đường $(\mathrm{base}, x) = (\mathrm{base}, y)$ trong $T$ khi $x$ và $y$ nằm trong cùng một chu trình, và có một ánh xạ $((\mathrm{base}, x) = (\mathrm{base}, y)) \to \mathbf{0}$ khi chúng không nằm trong cùng một chu trình. Sau đó hãy dùng chương trình trong examples/F11/pushouts để đếm, với các hoán vị ngẫu nhiên, số chu trình và số thành phần liên thông của đồ thị của xuyến ánh xạ.
:::

::: exercise exr:hits-join-graph {level=2 compute=true}
Hãy vẽ $\mathrm{Fin}(m) * \mathrm{Fin}(n)$ như một đồ thị, giống như trong @ex:hits-join-fin. Hãy đếm các đỉnh và các cạnh, và chứng minh rằng với $m, n \ge 1$, đồ thị có $(m - 1)(n - 1)$ chu trình độc lập. Kiểm tra số đếm này bằng chương trình với $m, n \le 5$. Phép đếm này nói về hình vẽ, và nó không chứng minh định lý nào của lý thuyết kiểu.
:::

::: exercise exr:hits-euler {level=2 compute=true}
Giả sử $A$, $B$ và $C$ là các phức tế bào hữu hạn, và hai ánh xạ là các ánh xạ tế bào. Trong tôpô, đối tích thớ đồng luân của $B \leftarrow A \rightarrow C$ là trụ ánh xạ kép. Chứng minh $\chi(B \sqcup^A C) = \chi(B) + \chi(C) - \chi(A)$ với đặc trưng Euler. Từ đó hãy tính $\chi(\Sigma A)$ và $\chi(A * B)$, và kiểm tra các giá trị cho các mặt cầu bằng chương trình. Đây là một phát biểu về các phức hữu hạn, và nó không chứng minh định lý nào của lý thuyết kiểu.
:::

::: exercise exr:hits-join-assoc {level=3}
Chứng minh $A * B \simeq B * A$ với hai ánh xạ và hai đồng luân. Sau đó chứng minh $(A * B) * C \simeq A * (B * C)$ nhờ @cor:hits-yoneda-data. Hãy lấy làm dữ liệu ba ánh xạ đi vào $Y$, ba họ đường giữa các giá trị của chúng, và một họ đường giữa các đường.
:::

::: exercise exr:hits-cofiber-wedge {level=2}
Cho $(A, a_0)$ và $(B, b_0)$ là các kiểu có điểm gốc. Chứng minh rằng đối thớ của $\mathrm{inl} : A \to A \vee B$ tương đương với $B$.
:::

::: exercise exr:hits-betti-joins {level=2 compute=true}
Hãy dựng các phức tế bào hữu hạn cho $S^1 * S^1$, $S^1 * \mathbf{2}$ và $S^1 * \mathrm{Fin}(3)$ bằng trụ ánh xạ kép, và tính các số Betti hữu tỉ của chúng bằng chương trình. So sánh với @cor:hits-join-circles và @prop:hits-join-two. Các số này thuộc về các mô hình hữu hạn, và chúng không chứng minh định lý nào của lý thuyết kiểu.
:::

::: exercise exr:hits-lean-pushout {level=2 lean=true}
Trong Lean, hãy dựng đối tích thớ của $\mathbf{1} \leftarrow \mathbf{2} \rightarrow \mathbf{1}$ như một thương của `Unit ⊕ Unit`, và chứng minh rằng hai phần tử bất kỳ của nó đều bằng nhau. So sánh với @ex:hits-two-poles, @thm:hits-circle-suspension và @prop:hits-loop-nontrivial.

```lean
def r : Unit ⊕ Unit → Unit ⊕ Unit → Prop :=
  fun x y => ∃ _b : Bool, x = Sum.inl () ∧ y = Sum.inr ()

example : ∀ p q : Quot r, p = q := by
  sorry
```
:::

## Cùng trao đổi

- Hãy giải thích cho một người bạn vì sao một chiếc nhẫn được dán từ hai chiếc que là một đường tròn, còn một tập hợp được dán từ hai điểm dọc theo hai phương trình là một điểm.
- Quy tắc trên các điểm của một kiểu quy nạp bậc cao đúng theo phán đoán, còn quy tắc trên các đường chỉ đúng nhờ một đường. Hãy thảo luận điều gì sẽ thay đổi trong @sec:hits-flattening nếu cả hai quy tắc là các phán đoán, như trong @sec:hits-known.
- *Dạy lại cho người khác.* Hãy giải thích @cor:hits-flattening-circle với @fig:hits-mapping-torus. Để người nghe chọn một hoán vị của năm điểm, và dự đoán các đường tròn của không gian toàn phần.
- Dự án: Mở rộng chương trình trong examples/F11/pushouts cho xuyến, như đối tích thớ đồng luân của $S^1 \vee S^1 \leftarrow S^1 \rightarrow \mathbf{1}$, trong đó ánh xạ bên trái chạy dọc theo vòng $a \bullet b \bullet a^{-1} \bullet b^{-1}$. Hãy tính các số Betti $1, 2, 1$ của nó.
