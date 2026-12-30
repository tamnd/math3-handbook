---
title: Hàm tử, site và ánh xạ giữa các site
source: content/F10-topos-theory/12-topos-mathlib/06-tmlb-functors.md
source_hash: "3bc3e19c"
translator: agent
reviewed_by: ""
---

Chương 7 liên hệ các site bằng các hàm tử có hai tính chất. Chương đó gọi một hàm tử vào một topos là liên tục khi nó gửi các phủ thành các họ toàn cấu đồng thời. Mục này đọc bốn tính chất của các hàm tử giữa các site trong Mathlib, và một trong các tên của chúng có nghĩa khác ở đó. Trước hết, mục này tìm các vật hàm của Chương 1 và Chương 3 trong thư viện. Sau đó, nó phát biểu bốn tính chất bằng các thuật ngữ của tập sách này, và nó so sánh [[comparison-lemma|bổ đề so sánh]] với dạng của bổ đề đó trong thư viện. Cuối cùng, nó đề xuất một cấu trúc cho các [[geometric-morphism|cấu xạ hình học]].

## Vật hàm

F6 chứng minh rằng $\mathsf{PSh}(\mathcal{C})$ là [[cartesian-closed-category|đóng Descartes]] (@thm:mcc-presheaf-ccc), và @prop:shfs-exponential chứng minh điều tương tự cho các bó. Mathlib phát biểu cả hai bằng lớp `MonoidalClosed` cho cấu trúc monoidal Descartes. Tại commit này, phép tìm kiếm của chúng tôi không tìm thấy lớp riêng nào có tên `CartesianClosed`.

```lean
example (C : Type u) [Category.{v} C] : MonoidalClosed (Cᵒᵖ ⥤ Type (max u v)) :=
  inferInstance

noncomputable example (C : Type u) [SmallCategory C] (J : GrothendieckTopology C) :
    MonoidalClosed (Sheaf J (Type u)) :=
  inferInstance
```

Thể hiện thứ nhất là `FunctorToTypes.monoidalClosed`, trong tệp `Monoidal/Closed/FunctorToTypes.lean`. Thể hiện thứ hai đến từ tệp `Sites/CartesianClosed.lean`. Nó đúng cho giá trị trong mỗi phạm trù $\mathcal{A}$ có các tích hữu hạn, nếu các tiền bó nhận giá trị trong $\mathcal{A}$ là đóng Descartes và phép bó hóa tồn tại. Khác với Chương 3, chứng minh này không kiểm tra điều kiện bó cho $F^P$. Nó dùng sự kiện các bó lập thành một phạm trù con phản xạ có hàm tử phản xạ bảo toàn các tích hữu hạn. Các cấp khớp với các cấp của Mục 12.3: các giá trị nằm ở `max u v`, hoặc ở `u` với một site nhỏ.

## Bốn cái tên

Cho $(\mathcal{C}, J)$ và $(\mathcal{D}, K)$ là các site, và cho $u \colon \mathcal{C} \to \mathcal{D}$ là một hàm tử. Với một sàng $S$ trên $c$, cho $u_! S$ là sàng trên $u c$ sinh bởi các mũi tên $u(g)$, $g \in S$. Với một sàng $R$ trên $u c$, cho $u^\ast R$ là sàng trên $c$ gồm các mũi tên $f$ với $u(f) \in R$.

::: definition def:tmlb-cocontinuous (Hàm tử đối liên tục) {lean="none: Mathlib có khái niệm này dưới tên CategoryTheory.Functor.IsCocontinuous, và chương này không có liên kết với Lean"}
Hàm tử $u$ là một **hàm tử đối liên tục giữa các site** nếu $u^\ast R \in J(c)$ với mọi vật $c$ của $\mathcal{C}$ và mọi $R \in K(u c)$. Một tên khác là *nâng phủ*.
:::

Từ “đối liên tục” ở đây mang nghĩa của SGA 4, không mang nghĩa “bảo toàn các đối giới hạn”. Bốn tính chất có các tên sau trong Mathlib.

1. `CoverPreserving J K u`: $u_! S \in K(u c)$ với mọi $S \in J(c)$. Đây là tính chất 2 của một [[morphism-of-sites|cấu xạ site]] (@def:gmor-site-morphism). Trong Lean, $u_! S$ là `S.functorPushforward u`.
2. `u.IsCocontinuous J K`: điều kiện của @def:tmlb-cocontinuous. Tệp `Sites/CoverLifting.lean` giữ tên cũ trong tên tệp. Trong Lean, $u^\ast R$ là `R.functorPullback u`.
3. `u.IsContinuous J K`: với mỗi bó tập hợp $F$ trên $(\mathcal{D}, K)$, tiền bó $F u^{\mathrm{op}}$ là một bó trên $(\mathcal{C}, J)$. Lean đòi hỏi điều này cho các bó trong vũ trụ `max u₁ v₁ u₂ v₂`, và bổ đề `op_comp_isSheaf_of_types` mở rộng nó cho mọi vũ trụ.
4. `u.IsDenseSubsite J K`: xem bên dưới.

Từ “liên tục” của Mục 7.5 là một tính chất của một hàm tử $A \colon \mathcal{C} \to \mathcal{E}$ vào một topos, không phải của một hàm tử giữa các site. Hai nghĩa gặp nhau như sau. Theo `CoverPreserving.of_isContinuous`, một hàm tử liên tục giữa các site thì bảo toàn phủ. Chiều ngược lại sai, theo một ví dụ của SGA 4 mà chuỗi tài liệu của bổ đề trích dẫn. Bổ đề `isContinuous_iff_coverPreserving` cho chiều ngược lại khi `u` là `RepresentablyFlat`. Lớp đó đòi hỏi, với mỗi $d$, phạm trù `StructuredArrow d u` là đối lọc. Đây là phạm trù các phần tử của $\mathcal{D}(d, u(-))$, nên lớp này nói rằng $\mathsf{y} u \colon \mathcal{C} \to \mathsf{PSh}(\mathcal{D})$ là phẳng tại từng giai đoạn. Các giới hạn và đối giới hạn hữu hạn của các tiền bó được tính tại từng giai đoạn, nên $\mathsf{y} u$ là phẳng. Hàm tử $\mathbf{a}$ bảo toàn các giới hạn và đối giới hạn hữu hạn, nên khi đó $\mathbf{a} \mathsf{y} u$ là phẳng. Vậy một hàm tử phẳng theo biểu diễn và bảo toàn phủ là một cấu xạ site. Chứng minh của @prop:gmor-site-morphism chỉ ra rằng $\mathbf{a} \mathsf{y} u$ là liên tục theo nghĩa của Mục 7.5.

Với một phép liên hợp $F \dashv G$ giữa các phạm trù của hai site, bổ đề `Adjunction.isCocontinuous_iff_coverPreserving` nói rằng $F$ là đối liên tục khi và chỉ khi $G$ bảo toàn phủ. Máy thử nghiệm của chúng tôi đã biên dịch cả hai bổ đề dưới dạng trên.

## Bổ đề so sánh

Chương 3 định nghĩa một [[dense-subsite|site con trù mật]] bằng một phạm trù con đầy $\mathcal{D}$ của $\mathcal{C}$ và tôpô cảm sinh $J_{\mathcal{D}}$ (@def:shfs-dense-subsite). Mathlib cho phép một hàm tử $G \colon \mathcal{C} \to \mathcal{D}$ không nhất thiết là một phép bao hàm. Lưu ý rằng các chữ cái đổi vai trò: bây giờ site nhỏ là nguồn.

```lean
class IsDenseSubsite : Prop where
  isCoverDense' : G.IsCoverDense K := by infer_instance
  isLocallyFull' : G.IsLocallyFull K := by infer_instance
  isLocallyFaithful' : G.IsLocallyFaithful K := by infer_instance
  functorPushforward_mem_iff : ∀ {X : C} {S : Sieve X}, S.functorPushforward G ∈ K _ ↔ S ∈ J _
```

Lớp `IsCoverDense` đòi hỏi rằng với mỗi vật $U$ của $\mathcal{D}$, các mũi tên vào $U$ phân tích qua một $G(c)$ nào đó lập thành một sàng phủ. Với phép bao hàm của một phạm trù con đầy, đây là tính trù mật của Chương 3. Phép bao hàm là đầy đủ và trung thành, nên hai điều kiện địa phương đúng. Trường cuối nói rằng $S \in J(c)$ khi và chỉ khi $G_! S$ là phủ, và đó là định nghĩa của $J_{\mathcal{D}}$. Vậy các site con trù mật của Chương 3 là các trường hợp riêng của lớp này.

Phép tương đương là `IsDenseSubsite.sheafEquiv`. Phần đầu của tệp chứa nó trích dẫn *Elephant*, C2.2. Phép tương đương này cho $\mathsf{Sh}(\mathcal{C}, J; \mathcal{A}) \simeq \mathsf{Sh}(\mathcal{D}, K; \mathcal{A})$ cho các bó nhận giá trị trong một phạm trù $\mathcal{A}$. Điều kiện là $\mathcal{A}$ có các giới hạn mà mở rộng Kan phải theo $G^{\mathrm{op}}$ cần. Nó không đòi hỏi site nhỏ. Khi $\mathcal{A}$ là các tập của một vũ trụ cố định, điều kiện này đúng khi các phạm trù `StructuredArrow X G.op` là nhỏ. Vậy @thm:shfs-comparison, phần 2, là một trường hợp đặc biệt. Với phần 1, định nghĩa `Functor.inducedTopology` lấy tôpô mịn nhất trên $\mathcal{C}$ làm cho $G$ liên tục. Bổ đề `mem_inducedTopology_iff_of_isCoverDense` nói rằng, với một hàm tử như trên, $S$ là phủ khi và chỉ khi $G_! S$ là phủ. Đây là $J_{\mathcal{D}}$.

## Một cấu trúc cho các cấu xạ hình học

Tại commit `fc4f59e5`, phép tìm kiếm của chúng tôi không tìm thấy cấu trúc nào cho các cấu xạ hình học. Định nghĩa của Chương 7 chuyển trực tiếp sang Lean (@def:gmor-geometric-morphism). Đây là một đề xuất, và máy thử nghiệm của chúng tôi đã biên dịch nó.

```lean
structure GeometricMorphism (F : Type u₁) [Category.{v₁} F]
    (E : Type u₂) [Category.{v₂} E] where
  inverseImage : E ⥤ F
  directImage : F ⥤ E
  adj : inverseImage ⊣ directImage
  lex : PreservesFiniteLimits inverseImage

namespace GeometricMorphism

variable {F : Type u₁} [Category.{v₁} F] {E : Type u₂} [Category.{v₂} E]

@[ext]
structure Hom (f g : GeometricMorphism F E) where
  app : f.inverseImage ⟶ g.inverseImage
```

Cấu trúc thứ hai biến một phép biến đổi $f \Rightarrow g$ thành một phép biến đổi tự nhiên $f^\ast \Rightarrow g^\ast$, như trong Chương 7, và thể hiện `Category (GeometricMorphism F E)` hợp thành chúng. Đoạn mã thử cũng định nghĩa cấu xạ đồng nhất và phép hợp thành: `comp g f` có ảnh ngược `g.inverseImage ⋙ f.inverseImage`, phép liên hợp `g.adj.comp f.adj`, và chứng minh `comp_preservesFiniteLimits`. Cấu trúc này không đòi hỏi topos. Đó là một lựa chọn: định nghĩa có nghĩa với mọi cặp phạm trù, và một lớp về sau có thể thêm các tiên đề của topos.

Một đề xuất như vậy còn để ngỏ hai quyết định. Thứ nhất, các topos và các cấu xạ hình học lập thành một 2-phạm trù, và Mathlib có các song phạm trù, nên cấu trúc này nên cho một song phạm trù. Thứ hai, ảnh trực tiếp được xác định bởi ảnh ngược sai khác một đẳng cấu duy nhất. Một cấu trúc lấy cả hai hàm tử làm dữ liệu có nhiều hạng thức hơn số cấu xạ mà toán học có. Với đề xuất này, định lý của @prop:tmlb-point phát biểu được: với một site nhỏ, `GeometricMorphism (Type u) (Sheaf J (Type u))` tương đương với `(Point.{u} J)ᵒᵖ`. @exr:tmlb-points-equiv yêu cầu phát biểu này.

::: check chk:tmlb-functors
Phép bao hàm từ các tập con mở của một tập mở $U$ vào các tập mở của một không gian $X$ là một hàm tử giữa các site. Nó có bảo toàn phủ không? Nó có đối liên tục không?
:::
