---
title: "Bài tập"
source: content/G14-cohomology-of-schemes/04-finiteness-and-vanishing/exercises.md
source_hash: "cda47e6c"
translator: agent
reviewed_by: ""
---

Trong các bài tập này, $k$ là một trường, và $C_d$ là đường cong $(s^d : s^{d-1}t : st^{d-1} : t^d)$ của Mục 4.1.

::: exercise exr:sfin-not-finite {level=1}
Đặt $U = \mathbb{A}^2_k \setminus \{0\}$. Chỉ ra rằng $H^0(\mathbb{A}^1_k, \mathcal{O})$ và $H^1(U, \mathcal{O}_U)$ có số chiều vô hạn trên $k$. Chỉ ra rằng $H^1(U, \mathcal{O}_U)$ thậm chí không phải là một môđun hữu hạn trên $k[x, y] = H^0(U, \mathcal{O}_U)$. Giả thiết nào của @thm:sfin-serre bị thiếu?
:::

::: exercise exr:sfin-skyscraper {level=1}

1. Cho $P$ là một điểm đóng của một lược đồ riêng $X$ trên $k$. Tìm $\chi(X, \kappa(P))$.
2. Cho $Z = V_+(F) \subset \mathbb{P}^1_k$ với một dạng $F$ bậc $d \geq 1$. Tìm $\chi(\mathcal{O}_Z)$ từ một dãy khớp. So sánh các điểm của $Z$ với $F = x_0^2$, với $F = x_0x_1$ và, trên $k = \mathbb{R}$, với $F = x_0^2 + x_1^2$.
:::

::: exercise exr:sfin-plane-curve {level=1}
Cho $C \subset \mathbb{P}^2_k$ là một đường cong phẳng bậc $d \geq 1$. Chỉ ra rằng $H^1(\mathcal{O}_C(m)) = 0$ khi và chỉ khi $m \geq d - 2$. Suy ra rằng bó $\mathcal{O}_C$ trên $\mathbb{P}^2_k$ có chỉ số chính quy $d - 1$.
:::

::: exercise exr:sfin-disjoint-lines {level=1}
Cho $X \subset \mathbb{P}^3_k$ là hợp của $r \geq 1$ đường thẳng, trong đó không có hai đường nào cắt nhau. Tìm $p_a(X)$. Với những $r$ nào thì một đường cong phẳng bậc $r$ có cùng giống số học đó?
:::

::: exercise exr:sfin-regularity-basic {level=1}
Cho $n \geq 1$. Tìm chỉ số chính quy trên $\mathbb{P}^n_k$ của $\mathcal{O}(a)$ với $a \in \mathbb{Z}$, của $\kappa(P)$ với một điểm đóng $P$, và của $\mathcal{O}_L$ với một đường thẳng $L$. Chỉ số chính quy của $\mathcal{F}(a)$ là gì nếu $\mathcal{F}$ có chỉ số chính quy $r$?
:::

::: exercise exr:sfin-regularity-intersection {level=2}
Cho $X \subset \mathbb{P}^3_k$ là một giao đầy đủ kiểu $(a, b)$. Chỉ ra rằng $\operatorname{reg}\mathcal{I}_X = a + b - 1$. Điều này nói gì khi $a = 1$? Iđêan của $X$ có các phần tử sinh ở những bậc nào?
:::

::: exercise exr:sfin-punctured-cone {level=2}
Cho $X \subseteq \mathbb{P}^n_k$ là một lược đồ con đóng khác rỗng với $n \geq 1$. Đặt $T = S/I$, trong đó $I$ là iđêan bão hòa của $X$. *Nón thủng* $U$ là $\operatorname{Spec} T$ bỏ đi điểm mà tại đó mọi $x_j$ đều bằng $0$.

1. Chỉ ra rằng $H^i(U, \mathcal{O}_U) \cong \bigoplus_{m \in \mathbb{Z}}H^i(X, \mathcal{O}_X(m))$ với mọi $i \geq 0$.
2. Với $X = C_4$, tìm số chiều của $H^0(U, \mathcal{O}_U)/T$, và một phần tử sinh ra môđun này.
3. Môđun $H^0(U, \mathcal{O}_U)$ có phải là một $T$-môđun hữu hạn không, nếu $X$ là một điểm hữu tỉ?
:::

::: exercise exr:sfin-five-points {level=2}
Cho $\Gamma \subset \mathbb{P}^2_k$ là một tập gồm năm điểm hữu tỉ, trong đó không có bốn điểm nào nằm trên một đường thẳng, với cấu trúc rút gọn và bó iđêan $\mathcal{I}$ của nó.

1. Cho $P \in \Gamma$. Tìm một tích của hai dạng tuyến tính sao cho tích đó bằng $0$ tại bốn điểm còn lại và khác $0$ tại $P$.
2. Tìm $h^1(\mathcal{I}(m))$ với mọi $m$, và tìm $\operatorname{reg}\mathcal{I}$.
3. Chỉ ra rằng $(1 : 0 : 0)$, $(0 : 1 : 0)$, $(0 : 0 : 1)$, $(1 : 1 : 1)$, $(1 : 1 : 0)$ lập thành một tập như vậy trên mỗi trường $k$.
4. Chỉ ra rằng $h^1(\mathcal{I}(2)) > 0$ đối với năm điểm trong đó có bốn điểm nằm trên một đường thẳng.
:::

::: exercise exr:sfin-projections {level=2}
Cho $d \geq 4$ và $2 \leq a \leq d - 2$. Cho $C \subset \mathbb{P}^{d-1}_k$ là ảnh của $\mathbb{P}^1_k$ qua ánh xạ có các tọa độ $s^{d-e}t^e$ với $0 \leq e \leq d$, $e \neq a$. Đây là một phép chiếu của đường cong hữu tỉ chuẩn tắc từ một điểm.

1. Chỉ ra rằng ánh xạ này là một phép nhúng đóng.
2. Chỉ ra rằng $h^1(\mathcal{I}_C(m))$ là $1$ với $m = 1$ và là $0$ với mọi $m$ khác. Vậy $C$ không chuẩn tắc xạ ảnh, với mỗi $d$.
3. Tìm $\operatorname{reg}\mathcal{I}_C$. So sánh với $C_d$.
:::

::: exercise exr:sfin-euler-tensor {level=2}
Cho $X$ là một lược đồ riêng trên $k$ và $\mathcal{E}$ là một bó tự do địa phương hạng $r$ trên $X$.

1. Cho $\mathcal{F}$ là một bó mạch lạc có giá hữu hạn. Chỉ ra rằng $\chi(\mathcal{F} \otimes \mathcal{E}) = r \cdot h^0(\mathcal{F})$.
2. Cho $X$ là một đường cong nguyên và $\mathcal{L} \to \mathcal{M}$ là một cấu xạ khác không giữa các bó khả nghịch. Chỉ ra rằng cấu xạ này là đơn ánh, và $\chi(\mathcal{M} \otimes \mathcal{E}) - \chi(\mathcal{L} \otimes \mathcal{E}) = r(\chi(\mathcal{M}) - \chi(\mathcal{L}))$.
3. Phần 1 có đúng với mỗi bó mạch lạc $\mathcal{E}$ có hạng $r$ tại điểm tổng quát của $X = \mathbb{P}^1_k$ không?
:::

::: exercise exr:sfin-global-functions {level=2}
Cho $X$ là một lược đồ riêng khác rỗng trên $k$ và $B = H^0(X, \mathcal{O}_X)$.

1. Chỉ ra rằng $X$ là liên thông khi và chỉ khi vành $B$ là địa phương.
2. Giả sử $B$ là một trường tách được trên $k$, và cho $\bar{k}$ là một bao đóng đại số của $k$. Chỉ ra rằng $X_{\bar{k}}$ có đúng $[B : k]$ thành phần liên thông.
3. Cho $k = \mathbb{R}$. Tìm $B$ đối với $\mathbb{P}^1_{\mathbb{C}}$, xem như một lược đồ trên $\mathbb{R}$, và đối với đường cong $X = V_+(x_0^2 + x_1^2) \subset \mathbb{P}^2_{\mathbb{R}}$. Cả hai đều là nguyên. Mô tả cả hai trên $\mathbb{C}$.
:::

::: exercise exr:sfin-monomial-curves {level=2 compute=true}
Cho $0 < a < b < d$ là các số không có ước chung lớn hơn $1$, và cho $C \subset \mathbb{P}^3_k$ là ảnh của $(s : t) \mapsto (s^d : s^{d-a}t^a : s^{d-b}t^b : t^d)$ với cấu trúc rút gọn. Trên mảnh $x_0 \neq 0$, vành của $C$ được sinh, như một không gian vectơ, bởi các đơn thức $u^e$ trong đó $e$ là một tổng của các số lấy từ $\{a, b, d\}$. Trên mảnh $x_3 \neq 0$, điều tương tự đúng với $\{d - b, d - a, d\}$.

1. Tìm một quy tắc cho biết với những số mũ $e$ nào thì đơn thức $s^{md-e}t^e$ là một lát cắt của $\mathcal{O}_C(m)$, và một quy tắc cho $H^1(\mathcal{O}_C(m))$.
2. Tính $h^1(\mathcal{I}_C(m))$, $p_a(C)$ và $\operatorname{reg}\mathcal{I}_C$ đối với mọi đường cong như vậy có bậc $5$ và $6$.
3. Những đường cong nào trong số này không có khoảng hở? Nhóm nào quyết định chỉ số chính quy?
:::

::: exercise exr:sfin-ample-descends {level=3}
Cho $A$ là một vành Noether, $X$ là một lược đồ riêng trên $A$, $f : X' \to X$ là một cấu xạ hữu hạn toàn ánh và $\mathcal{L}$ là một bó khả nghịch trên $X$ sao cho $f^\ast\mathcal{L}$ là dồi dào. Chỉ ra rằng $\mathcal{L}$ là dồi dào, theo các bước sau.

1. Quy về trường hợp $X$ và $X'$ là nguyên, và $\mathcal{L}|_Z$ là dồi dào với mỗi lược đồ con đóng $Z$ của $X$ có tập nền khác $X$.
2. Cho $\mathcal{I} \neq 0$ là một bó iđêan mạch lạc trên $X$, và đặt $r = [K(X') : K(X)]$. Dựng một bó mạch lạc $\mathcal{G}$ trên $X'$ và một cấu xạ $\varphi : f_\ast\mathcal{G} \to \mathcal{I}^{\oplus r}$ đến tổng trực tiếp của $r$ bản sao của $\mathcal{I}$, sao cho $\varphi$ là một đẳng cấu tại điểm tổng quát của $X$.
3. Chỉ ra rằng $H^1(X, \mathcal{I} \otimes \mathcal{L}^m) = 0$ với mọi $m$ đủ lớn, và hoàn thành chứng minh.
:::

::: exercise exr:sfin-quasi-coherent {level=3}
Đặt $\mathcal{F} = \bigoplus_{a \geq 0}\mathcal{O}(-a)$ trên $\mathbb{P}^n_k$, $n \geq 1$.

1. Chỉ ra rằng $\mathcal{F}$ là tựa mạch lạc, và $H^n(\mathcal{F}(m)) \neq 0$ với mọi $m$. Bước nào trong chứng minh của @thm:sfin-serre không dùng được?
2. Cho $\mathcal{F}$ là một bó tựa mạch lạc trên $\mathbb{P}^1_k$ có thớ tại điểm tổng quát là hữu hạn chiều trên $K(\mathbb{P}^1_k)$. Chỉ ra rằng $H^1(\mathcal{F}(m)) = 0$ với mọi $m$ đủ lớn.
3. Chỉ ra rằng phần 2 là sai trên $\mathbb{P}^2_k$, kể cả khi thớ tại điểm tổng quát bằng $0$.
:::

::: exercise exr:sfin-general-line {level=3}
Cho $\mathcal{F}$ là một bó mạch lạc $m$-chính quy trên $\mathbb{P}^n_k$, $n \geq 1$. Cho $H = V_+(h)$ là một siêu phẳng sao cho phép nhân với $h$ là đơn ánh $\mathcal{F}(-1) \to \mathcal{F}$.

1. Chỉ ra rằng $\mathcal{F}|_H$ là $m$-chính quy trên $H \cong \mathbb{P}^{n-1}_k$. Chỉ ra rằng một siêu phẳng $H$ như vậy tồn tại nếu $k$ là vô hạn.
2. Cho $\mathcal{I}$ là bó iđêan của một tập $\Gamma$ gồm $r \geq 1$ điểm hữu tỉ của $\mathbb{P}^2_k$. Chỉ ra rằng $1 \leq \operatorname{reg}\mathcal{I} \leq r$. Chỉ ra rằng $\mathcal{I}|_L$ có chỉ số chính quy $0$ nếu đường thẳng $L$ không cắt $\Gamma$.
3. Giả sử $L$ chứa đúng $c$ điểm của $\Gamma$. Chỉ ra rằng $\operatorname{reg}\mathcal{I} \geq c$. Tìm $\operatorname{reg}\mathcal{I}$ nếu mọi điểm của $\Gamma$ nằm trên một đường thẳng.
:::

::: exercise exr:sfin-class-group {level=3}
Cho $X$ là một lược đồ Noether. Gọi $G(X)$ là nhóm abel có một phần tử sinh $[\mathcal{F}]$ với mỗi lớp đẳng cấu các bó mạch lạc trên $X$, và có hệ thức $[\mathcal{F}] = [\mathcal{F}'] + [\mathcal{F}'']$ với mỗi dãy khớp $0 \to \mathcal{F}' \to \mathcal{F} \to \mathcal{F}'' \to 0$.

1. Chỉ ra rằng các lớp $[\mathcal{O}_Z]$ của các lược đồ con đóng nguyên $Z$ sinh ra $G(X)$.
2. Cho $X$ là nguyên. Chỉ ra rằng hạng tại điểm tổng quát cho ta một đồng cấu toàn ánh $G(X) \to \mathbb{Z}$, và các lớp $[\mathcal{O}_Z]$ với $Z \neq X$ sinh ra hạt nhân của nó.
3. Chỉ ra rằng $G(\operatorname{Spec}\mathbb{Z}) \cong \mathbb{Z}$ qua hạng.
4. Chỉ ra rằng $G(\mathbb{P}^1_k) \cong \mathbb{Z}^2$ qua hạng và $\chi$. Tìm $[\mathcal{O}(m)]$ trong cơ sở $[\mathcal{O}]$, $[\kappa(Q)]$ với một điểm hữu tỉ $Q$.
:::

::: exercise exr:sfin-low-degree {level=4}
Cho $k$ là đóng đại số và $d \in \{3, 4, 5\}$. Cho $C \subset \mathbb{P}^3_k$ là một đường cong nguyên không nằm trong một mặt phẳng nào. Giả sử có một mặt phẳng $H$ sao cho lược đồ $\Gamma = C \cap H$ là rút gọn và có đúng $d$ điểm, trong đó không có ba điểm nào nằm trên một đường thẳng. Gọi $\mathcal{I}$ là bó iđêan của $C$, và đặt $a_m = h^1(\mathcal{I}(m))$.

1. Chỉ ra rằng $\mathcal{I}$ là $(d - 1)$-chính quy khi và chỉ khi $a_{d-2} = 0$. Chỉ ra rằng $a_1 \leq d - 3$ và $a_1 \geq a_2 \geq a_3 \geq \cdots$.
2. Chỉ ra rằng $a_{d-2} = 0$ với $d = 3$ và $d = 4$.
3. Cho $d = 5$ và $a_3 \neq 0$. Chỉ ra rằng $C$ là lược đồ con của một giao đầy đủ $X$ kiểu $(2, 3)$, và bó iđêan của $C$ trong $X$ là $\mathcal{O}_L(-5)$ với một đường thẳng $L$ sao cho $C \cap L$ có độ dài $5$. Suy ra một mâu thuẫn.
4. Vậy $\operatorname{reg}\mathcal{I} \leq d - 1$. Nêu một đường cong bậc $d$ có $\operatorname{reg}\mathcal{I} = d - 1$ với mỗi $d \geq 3$.
:::

::: exercise exr:sfin-lean {level=2 lean=true}
Chứng minh trong Lean 4 rằng, với mỗi dãy khớp hữu hạn $0 \to V_0 \to V_1 \to \dots \to V_n \to 0$ gồm các không gian vectơ, tổng đan dấu của các số chiều là $0$. Phát biểu thứ nhất giúp ta: các tổng riêng đếm ảnh của ánh xạ cuối cùng.

```lean
import Mathlib.LinearAlgebra.FiniteDimensional.Lemmas
import Mathlib.Algebra.Exact.Basic
import Mathlib.Algebra.BigOperators.Intervals

open Module

variable {K : Type*} [Field K] (V : ℕ → Type*) [∀ i, AddCommGroup (V i)]
  [∀ i, Module K (V i)] [∀ i, FiniteDimensional K (V i)]

theorem alternating_partial_sum (d : ∀ i, V i →ₗ[K] V (i + 1))
    (h0 : Function.Injective (d 0)) (hd : ∀ i, Function.Exact (d i) (d (i + 1))) (n : ℕ) :
    ∑ i ∈ Finset.range (n + 1), (-1 : ℤ) ^ i * finrank K (V i) =
      (-1) ^ n * finrank K (LinearMap.range (d n)) := by
  sorry

theorem alternating_sum_eq_zero (d : ∀ i, V i →ₗ[K] V (i + 1))
    (h0 : Function.Injective (d 0)) (hd : ∀ i, Function.Exact (d i) (d (i + 1))) (n : ℕ)
    (hn : Subsingleton (V (n + 1))) :
    ∑ i ∈ Finset.range (n + 1), (-1 : ℤ) ^ i * finrank K (V i) = 0 := by
  sorry
```
:::

## Cùng trao đổi

1. Các định lý của chương này là sai trên $\mathbb{A}^1_k$. Trong những chứng minh nào ta cần đến một lược đồ xạ ảnh hoặc riêng, và ở bước nào?
2. Chỉ số chính quy là một con số cho vô hạn nhóm. Số này trả lời những câu hỏi nào về một đường cong, và không trả lời những câu hỏi nào?
3. Hai đường cong có cùng bậc và cùng giống số học có thể có các khoảng hở khác nhau. Hãy tìm các ví dụ trong chương này.

Dự án: mở rộng chương trình cho các đường cong đơn thức trong $\mathbb{P}^4_k$. Với mỗi bậc đến $8$, tìm chỉ số chính quy lớn nhất trong số các đường cong đó. So sánh nó với bậc, và phỏng đoán một cận.
