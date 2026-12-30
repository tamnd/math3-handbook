---
title: Bộ phân loại vật con
source: content/F10-topos-theory/12-topos-mathlib/04-tmlb-classifier.md
source_hash: "9daea0e0"
translator: agent
reviewed_by: ""
---

Một [[subobject-classifier|bộ phân loại vật con]] là một đơn cấu $\top \colon 1 \to \Omega$ sao cho mỗi đơn cấu là kéo lùi của $\top$ theo đúng một ánh xạ (@def:pshf-classifier). Mathlib phát biểu một dạng hơi khác, và thư viện dựng các bộ phân loại cho các tiền bó và cho các bó. Mục này đọc định nghĩa, chứng minh rằng hai dạng trùng nhau, và liệt kê các thể hiện.

## Cấu trúc `Classifier`

```lean
structure Classifier (C : Type u) [Category.{v} C] where
  Ω₀ : C
  Ω : C
  truth : Ω₀ ⟶ Ω
  mono_truth : Mono truth := by infer_instance
  χ₀ (U : C) : U ⟶ Ω₀
  χ {U X : C} (m : U ⟶ X) [Mono m] : X ⟶ Ω
  isPullback {U X : C} (m : U ⟶ X) [Mono m] : IsPullback m (χ₀ U) (χ m) truth
  uniq {U X : C} (m : U ⟶ X) [Mono m] {χ₀' : U ⟶ Ω₀} {χ' : X ⟶ Ω}
    (hχ' : IsPullback m χ₀' χ' truth) : χ' = χ m
```

Cấu trúc này nằm trong `Subobject/Classifier/Defs.lean`, trong không gian tên `CategoryTheory.Subobject`. Trường `Ω₀` thay cho vật cuối $1$, và `truth` là $\top$. Trường `χ m` là ánh xạ phân loại $\chi_m$ của @def:etop-classifier. Trường `isPullback` nói rằng hình vuông với các cạnh `m`, `χ₀ U`, `χ m` và `truth` là một hình vuông tích thớ. Trường `uniq` nói rằng mỗi ánh xạ có một hình vuông như vậy thì bằng `χ m`. Cấu trúc này không đòi hỏi `Ω₀` là vật cuối, và nó cũng không đòi hỏi các giới hạn hữu hạn. Lớp `HasSubobjectClassifier C` là một mệnh đề: nó nói rằng có một hạng thức của `Classifier C`.

## Hai dạng trùng nhau

Mệnh đề dưới đây nói rằng cấu trúc này là bộ phân loại của tập sách này. Phần thứ ba của nó là tính duy nhất. @prop:pshf-omega-forced chứng minh trực tiếp phần này cho các tiền bó, và Chương 5 chỉ ra rằng $\Omega$ biểu diễn hàm tử $\operatorname{Sub}$ (đoạn văn sau @def:etop-classifier). Các phần mới là phần thứ nhất, phần này bỏ vật cuối khỏi các tiên đề, và phần thứ hai, phần này nói về kích thước.

::: proposition prop:tmlb-classifier-unique (Bộ phân loại là duy nhất) {lean="none: Mathlib có các phần này dưới tên CategoryTheory.Subobject.Classifier.isTerminalΩ₀, CategoryTheory.Subobject.Classifier.representableBy và CategoryTheory.Subobject.Classifier.uniqueUpToIso, và chương này không có liên kết với Lean"}
Cho $\mathcal{E}$ là một phạm trù nhỏ địa phương có các tích thớ.

1. Cho $t \colon \Omega_0 \to \Omega$ là một đơn cấu cùng với dữ liệu và các tiên đề của `Classifier`. Khi đó $\Omega_0$ là vật cuối, và $t$ là một bộ phân loại vật con theo nghĩa của @def:pshf-classifier. Ngược lại, mỗi bộ phân loại vật con cho một hạng thức của `Classifier` với $\Omega_0 = 1$.
2. Nếu $\mathcal{E}$ có một bộ phân loại vật con $\top \colon 1 \to \Omega$, thì với mỗi $X$, $\operatorname{Sub}(X)$ song ánh với tập $\mathcal{E}(X, \Omega)$. Vậy $\mathcal{E}$ là [[well-powered-category|lũy thừa tốt]].
3. Cho $\top \colon 1 \to \Omega$ và $\top' \colon 1' \to \Omega'$ là các bộ phân loại vật con. Có đúng một đẳng cấu $h \colon \Omega \to \Omega'$ với $h \top = \top' u$, trong đó $u \colon 1 \to 1'$ là ánh xạ duy nhất.
:::

::: proof
Phần 1. Cho $Y$ là một vật và cho $f \colon Y \to \Omega_0$ là một ánh xạ. Ánh xạ đồng nhất $1_Y$ là một đơn cấu. Hình vuông với các cạnh $1_Y$, $f$, $t f$ và $t$ giao hoán, và nó là một hình vuông tích thớ vì $t$ là một đơn cấu. Vậy `uniq` cho $t f = \chi_{1_Y}$. Điều này cũng đúng cho `χ₀ Y`, nên $t f = t \chi_0(Y)$. Vì $t$ là một đơn cấu, $f = \chi_0(Y)$. Vậy mỗi $Y$ có đúng một ánh xạ vào $\Omega_0$, và $\Omega_0$ là vật cuối. Khi đó các trường nói rằng mỗi đơn cấu là kéo lùi của $t$ theo đúng một ánh xạ, và đó là @def:pshf-classifier. Để chứng minh chiều ngược lại, lấy $\Omega_0 = 1$ và $\chi_0(U) = {!}$, ánh xạ duy nhất; một ánh xạ vào $1$ là duy nhất, nên mỗi $\chi_0'$ trong `uniq` bằng $\chi_0(U)$.

Phần 2. Theo đoạn văn sau @def:etop-classifier, $A \mapsto \chi_A$ là một song ánh từ $\operatorname{Sub}(X)$ lên $\mathcal{E}(X, \Omega)$, với nghịch đảo $\phi \mapsto \phi^{-1}(\top)$. Vì $\mathcal{E}$ là nhỏ địa phương, $\mathcal{E}(X, \Omega)$ là một tập. Các đơn cấu $\phi^{-1}(\top) \rightarrowtail X$, mỗi $\phi$ cho một đơn cấu, lập thành một tập chứa một phần tử của mỗi vật con. Đây là @def:aft-well-powered.

Phần 3. Theo phần 2 và theo Chương 5, $\Omega$ biểu diễn hàm tử $\operatorname{Sub} \colon \mathcal{E}^{\mathrm{op}} \to \mathsf{Set}$, với phần tử phổ dụng $\top \in \operatorname{Sub}(\Omega)$ (@def:yon-universal-element). Điều này cũng đúng cho $\top'$. Theo @thm:yon-unique, có đúng một $h \colon \Omega \to \Omega'$ với $h^{-1}(\top') = \top$, và $h$ là một đẳng cấu. Điều kiện $h^{-1}(\top') = \top$ nói rằng hình vuông với các cạnh $\top$, $u$, $h$ và $\top'$ là một hình vuông tích thớ. Đặc biệt, hình vuông đó giao hoán, nên $h \top = \top' u$. Ngược lại, cho $k \colon \Omega \to \Omega'$ là một đẳng cấu với $k \top = \top' u$. Cho $x \colon Z \to \Omega$ và $z \colon Z \to 1'$ với $k x = \top' z$. Khi đó $x = k^{-1} \top' z = \top u^{-1} z$, và ánh xạ $u^{-1} z \colon Z \to 1$ là ánh xạ duy nhất vào $1$. Vậy hình vuông của $k$ là một hình vuông tích thớ, $k^{-1}(\top') = \top$, và $k = h$.
:::

Trong Lean, phần 1 là thể hiện `Unique (Y ⟶ c.Ω₀)` và hạng thức `Classifier.isTerminalΩ₀`, với cùng chứng minh. Chiều ngược lại là `Classifier.mkOfTerminalΩ₀`. Với phần 2, Mathlib chứng minh rằng `c.Ω` biểu diễn hàm tử `Subobject.presheaf C`. Kích thước xuất hiện ở đây. Hàm tử này nhận giá trị trong `Type (max u v)`, vì một vật con là một lớp các vật của `C` cùng với các mũi tên. Một phép biểu diễn là một tương đương `(X ⟶ c.Ω) ≃ Subobject X`, và vế trái của nó sống trong `Type v`. Vậy một bộ phân loại buộc mỗi `Subobject X` phải nhỏ đối với `Type v`, và đó là `WellPowered.{v} C` (@exr:tmlb-well-powered). Chiều ngược lại của phần 2 là `hasSubobjectClassifier_iff_isRepresentable`, cho một phạm trù có vật cuối và các tích thớ. Với phần 3, `Classifier.hom c₁ c₂` là `c₂.χ c₁.truth`, tức là ánh xạ $h$ của chứng minh, và `uniqueUpToIso c₁ c₂` là đẳng cấu. Bổ đề `truth_comp_hom` phát biểu $h \top = \top' u$.

## Các thể hiện

Chương 1 dựng tiền bó các sàng $\Omega$ cho các tiền bó trên một phạm trù nhỏ (@thm:pshf-classifier). Mathlib dựng nó trên mỗi phạm trù `C : Type u` với `[Category.{v} C]`, ở cấp `max u v` của @sec:tmlb-sheafification.

```lean
def Presheaf.classifier : Subobject.Classifier (Cᵒᵖ ⥤ Type (max u v))

instance [EssentiallySmall.{w} C] : HasSubobjectClassifier (Cᵒᵖ ⥤ Type w)
```

Ở đây `Ω` là tiền bó các sàng, `Functor.sieves C`, và `truth` chọn sàng cực đại. Chương 3 dựng bó các sàng đóng (@thm:shfs-classifier). Mathlib dựng nó theo cùng cách, với cùng hai cấp.

```lean
def classifier (J : GrothendieckTopology C) :
    Subobject.Classifier (Sheaf J (Type max u v))

instance [EssentiallySmall.{w} C] : HasSubobjectClassifier (Sheaf J (Type w))
```

Hạng thức thứ nhất là `Sheaf.classifier J`, và nó tồn tại cho mỗi site. Cả bốn khai báo nằm trong `Topos/Sheaf.lean`. Các thể hiện chuyển bộ phân loại theo một tương đương với một mô hình nhỏ của `C`, bằng `Classifier.ofEquivalence`. Tại commit `fc4f59e5`, trên máy thử nghiệm của chúng tôi, Lean đã không tìm thấy `HasSubobjectClassifier (Type u)`, mặc dù phạm trù các tập là topos đơn giản nhất. @exr:tmlb-types-classifier dựng thể hiện này.

::: example ex:tmlb-opens-classifier (Bộ phân loại của các bó trên một không gian)
Cho `T : Type u` là một không gian. Các tập mở lập thành `Opens T : Type u`, và kiểu `U ⟶ V` chứa các chứng minh của `U ≤ V`, được nâng lên `Type u`. Vậy $\max(u, u) = u$, và `Sheaf.classifier (Opens.grothendieckTopology T)` là một bộ phân loại của `Sheaf _ (Type u)`, không có điều kiện kích thước nào. Vật `Ω` của nó gửi `U` đến các sàng đóng trên `U`. Theo @ex:shfs-closed-spaces, các sàng này tương ứng với các tập con mở của `U`.
:::

::: check chk:tmlb-classifier
Cho `c : Subobject.Classifier C`. Ánh xạ nào được ký hiệu bởi `c.hom c`, và vì sao nó là ánh xạ đồng nhất của `c.Ω`?
:::
