---
title: Điểm và thớ
source: content/F10-topos-theory/12-topos-mathlib/05-tmlb-points.md
source_hash: "2a63d10b"
translator: agent
reviewed_by: ""
---

Một [[point-of-topos|điểm]] của một topos là một cấu xạ hình học từ $\mathsf{Set}$ (@def:gmor-point). Phép tìm kiếm của chúng tôi không tìm thấy cấu xạ hình học trong Mathlib, và thư viện định nghĩa một điểm của một site bằng hàm tử mà Chương 7 gắn với điểm đó. Mục này đọc định nghĩa, chứng minh rằng nó cho các điểm của Chương 7, và đọc các họ điểm bảo thủ (conservative family).

## Cấu trúc `Point`

Tệp `Sites/Point/Basic.lean` định nghĩa một điểm của một site `(C, J)` nhận giá trị trong `Type w`.

```lean
structure Point where
  fiber : C ⥤ Type w
  isCofiltered : IsCofiltered fiber.Elements := by infer_instance
  initiallySmall : InitiallySmall.{w} fiber.Elements := by infer_instance
  jointly_surjective {X : C} (R : Sieve X) (h : R ∈ J X) (x : fiber.obj X) :
    ∃ (Y : C) (f : Y ⟶ X) (_ : R f) (y : fiber.obj Y), fiber.map f y = x
```

Trường `fiber` là một hàm tử hiệp biến $A \colon \mathcal{C} \to \mathsf{Set}$, và ta gọi nó là thớ của điểm. Kiểu `fiber.Elements` là phạm trù các phần tử $\operatorname{el}(A)$ của nó (@sec:gmor-flat), với các vật $(c, a)$, $a \in A(c)$. Lớp `IsCofiltered` đòi hỏi ba điều. Thứ nhất, $\operatorname{el}(A)$ khác rỗng. Thứ hai, với bất kỳ hai vật nào cũng có một vật chung ở trên chúng, với các mũi tên đến cả hai. Thứ ba, với bất kỳ hai mũi tên song song nào cũng có một mũi tên cân bằng chúng. Đây là điều kiện “$\operatorname{el}(A)^{\mathrm{op}}$ là lọc” của Chương 7. Trường cuối nói rằng mỗi phần tử của $A(X)$ đến từ một phần tử của $A(Y)$ theo một mũi tên $f \colon Y \to X$ nào đó của mỗi sàng phủ. Trường `initiallySmall` nói về kích thước. Nó đòi hỏi một phạm trù trong `Type w` cùng với một hàm tử đầu từ phạm trù đó đến $\operatorname{el}(A)$.

Một cấu xạ giữa các điểm đi theo chiều ngược lại. Tệp `Sites/Point/Category.lean` định nghĩa `Hom Φ₁ Φ₂` là một phép biến đổi tự nhiên `Φ₂.fiber ⟶ Φ₁.fiber`.

## Các điểm của Chương 7

::: proposition prop:tmlb-point (Các điểm của một site nhỏ) {lean="none: Mathlib có cấu trúc này dưới tên CategoryTheory.GrothendieckTopology.Point, phép tìm kiếm của chúng tôi không tìm thấy phép so sánh nào với các cấu xạ hình học, và chương này không có liên kết với Lean"}
Cho `C : Type w` với `[SmallCategory C]`, cho $J$ là một tôpô trên `C`, và cho $A \colon \mathcal{C} \to \mathsf{Set}$ là một hàm tử nhận giá trị trong `Type w`.

1. Lớp `IsCofiltered A.Elements` đúng khi và chỉ khi $A$ là một [[flat-functor|hàm tử phẳng]] (@def:gmor-flat).
2. Trường `jointly_surjective` đúng khi và chỉ khi $A$ là liên tục theo nghĩa của Mục 7.5.
3. Lớp `InitiallySmall.{w} A.Elements` đúng với mọi $A$.

Vậy các điểm `Point.{w} J` là các hàm tử phẳng liên tục $\mathcal{C} \to \mathsf{Set}$, và phạm trù `Point.{w} J` là phạm trù đối của $\mathsf{Flat}_J(\mathcal{C}, \mathsf{Set})$. Theo @thm:gmor-continuous, nó tương đương với $\mathsf{Pt}(\mathsf{Sh}(\mathcal{C}, J))^{\mathrm{op}}$.
:::

::: proof
Phần 1. Theo @thm:gmor-filtering, $A$ là phẳng khi và chỉ khi $\operatorname{el}(A)$ là đối lọc. Phạm trù `A.Elements` có các vật $(c, a)$ và các mũi tên $f \colon c \to d$ với $A(f) a = b$, như trong Mục 7.3. Ba điều kiện của `IsCofiltered` là ba điều kiện của một phạm trù lọc cho $\operatorname{el}(A)^{\mathrm{op}}$, đọc theo chiều ngược lại.

Phần 2. Cho $S \in J(c)$. Tính liên tục đòi hỏi các ánh xạ $A(g) \colon A(\operatorname{dom} g) \to A(c)$, với $g \in S$, là toàn cấu đồng thời. Trong $\mathsf{Set}$, một họ các ánh xạ vào $Z$ là toàn cấu đồng thời khi và chỉ khi mỗi phần tử của $Z$ nằm trong một ảnh nào đó. Giả sử $z$ không nằm trong ảnh nào. Khi đó ánh xạ $Z \to \{0, 1\}$ chỉ bằng $1$ tại $z$ và ánh xạ hằng $0$ trùng nhau sau mỗi ánh xạ của họ, nhưng chúng khác nhau. Chiều ngược lại là rõ ràng. Vậy tính liên tục nói rằng: với mỗi $x \in A(c)$, có $g \colon d \to c$ trong $S$ và $y \in A(d)$ sao cho $A(g) y = x$. Đây là `jointly_surjective` với $R = S$.

Phần 3. Các vật của `A.Elements` là các cặp `(c, a)` với `c : C` và `a : A.obj c`, nên chúng lập thành một kiểu trong `Type w`. Các mũi tên từ $(c, a)$ đến $(d, b)$ là các mũi tên $c \to d$ có một tính chất, nên chúng lập thành một kiểu trong `Type w`. Vậy bản thân phạm trù này là nhỏ đối với `Type w`, và hàm tử đồng nhất của nó là hàm tử đầu. Đây là bổ đề `initiallySmall_of_essentiallySmall`.

Khẳng định cuối suy ra từ ba phần trên. Một cấu xạ `Φ₁ ⟶ Φ₂` là một phép biến đổi $A_2 \Rightarrow A_1$ giữa các thớ, nên `Point.{w} J` là phạm trù đối của $\mathsf{Flat}_J(\mathcal{C}, \mathsf{Set})$. @thm:gmor-continuous với $\mathcal{E} = \mathsf{Set}$ cho $\mathsf{Pt}(\mathsf{Sh}(\mathcal{C}, J)) \simeq \mathsf{Flat}_J(\mathcal{C}, \mathsf{Set})$.
:::

Phần 3 đúng, nhưng Lean không tự tìm ra nó. Trên máy thử nghiệm của chúng tôi, giá trị mặc định `by infer_instance` của trường này đã thất bại với một site nhỏ, và hạng thức `initiallySmall_of_essentiallySmall _` đã điền vào trường đó. Trên một site lớn, trường này mang nội dung thật sự. Thớ của một tiền bó $P$ tại điểm là đối giới hạn của $P(c)$ trên $\operatorname{el}(A)^{\mathrm{op}}$, `Φ.presheafFiber`. Nếu $\operatorname{el}(A)$ có một phạm trù con đầu nhỏ, thì đối giới hạn này tồn tại trong mỗi phạm trù có các đối giới hạn cỡ `w`. Vậy trường này thay “site là nhỏ” bằng một điều kiện yếu hơn, đủ cho thớ của tiền bó.

::: example ex:tmlb-space-point (Điểm của một không gian tại một phần tử)
Cho `X : Type u` là một không gian và `x : X`. Tệp `Topology/Sheaves/Points.lean` định nghĩa `Opens.pointGrothendieckTopology x`. Thớ của điểm này gửi một tập mở $U$ đến một tập có một phần tử nếu $x \in U$, và đến tập rỗng nếu ngược lại. Nếu $U$ được phủ bởi một họ và $x \in U$, thì $x$ nằm trong một phần tử $U_1$ của họ. Phần tử của thớ tại $U$ đến từ phần tử tại $U_1$ (@fig:tmlb-point). Điều kiện đối lọc đúng vì $x \in U \cap V$ khi $x \in U$ và $x \in V$. Thớ của bó tại điểm này là thớ thông thường tại $x$.
:::

::: figure fig:tmlb-point {fig=f10-tmlb-point width=0.9}
Điểm của một không gian tại một phần tử $p$. Bên trái: khoảng mở $U = (0, 3)$, phủ bởi $U_1 = (0, 2)$ và $U_2 = (1, 3)$, và $p = 1/2$. Bên phải: thớ $F$ của điểm là một tập có một phần tử tại $U$ và tại $U_1$, hai tập chứa $p$, và là tập rỗng tại $U_2$. Phần tử $\ast$ của $F(U)$ đến từ $F(U_1)$, như trường `jointly_surjective` đòi hỏi. Chương trình kiểm tra phủ và phép nâng.
:::

## Các họ điểm bảo thủ

Một lớp các điểm tách các ánh xạ nếu bất kỳ hai ánh xạ nào có cùng thớ tại mỗi điểm thì bằng nhau. Topos có [[enough-points|đủ điểm]] nếu tất cả các điểm tách các ánh xạ (@def:gmor-enough-points). Mathlib dùng các đẳng cấu thay cho các ánh xạ. Một họ `P` các điểm là bảo thủ, `IsConservativeFamilyOfPoints P`, nếu các hàm tử thớ `Φ.sheafFiber` trên `Sheaf J (Type w)`, với `Φ` trong `P`, đồng thời phản ánh đẳng cấu. Lớp `HasEnoughPoints.{w} J` đòi hỏi một họ bảo thủ nhỏ đối với `Type w`.

Hai dạng này trùng nhau. Chương 7 chứng minh rằng một lớp tách các ánh xạ thì phản ánh đẳng cấu. Ngược lại, giả sử một lớp phản ánh đẳng cấu, và cho $f, g \colon X \to Y$ có các thớ bằng nhau. Cho $e$ là bộ cân bằng của chúng. Mỗi hàm tử thớ bảo toàn các bộ cân bằng, nên thớ của $e$ là bộ cân bằng của hai ánh xạ bằng nhau, tức là một đẳng cấu. Vậy $e$ là một đẳng cấu, và $f = g$. Điều kiện kích thước là @cor:gmor-set-of-points: với một site nhỏ, một tập các điểm là đủ. Với ba tôpô, Mathlib có một thể hiện của `HasEnoughPoints`. Với `⊥` trên một phạm trù nhỏ, thư viện dùng các điểm `pointBot X` của @prop:gmor-points-presheaf. Với tôpô của một không gian, thư viện dùng các điểm của @ex:tmlb-space-point, và với site étale nhỏ của một lược đồ, thư viện dùng các điểm hình học. Tệp `Sites/Point/Over.lean` chuyển tính có đủ điểm từ `J` sang mỗi site lát cắt `J.over X`.

::: check chk:tmlb-points
Với một không gian `X`, những phần tử `x` và `y` nào cho một cấu xạ `pointGrothendieckTopology x ⟶ pointGrothendieckTopology y`? Hãy dùng chiều của `Hom`.
:::
