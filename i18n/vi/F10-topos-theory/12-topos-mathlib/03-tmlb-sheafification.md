---
title: Bó hóa và kích thước
source: content/F10-topos-theory/12-topos-mathlib/03-tmlb-sheafification.md
source_hash: "7de38f46"
translator: agent
reviewed_by: ""
---

Chương 3 dựng [[associated-sheaf-on-site|bó liên kết]] bằng hai [[plus-construction|bước cộng]], và chương đó dùng giả thiết site là nhỏ (@thm:shfs-sheafification). Mathlib không đòi hỏi một site nhỏ. Thư viện ghi lại các kích thước bằng các cấp vũ trụ, và thể hiện của phép bó hóa đòi hỏi các cấp này khớp với nhau. Mục này đọc thể hiện đó, phát biểu những gì nó cần, và chỉ ra lỗi xuất hiện khi thiếu nó.

## Lớp `HasSheafify`

Các bó là một phạm trù con đầy, với phép bao hàm `sheafToPresheaf J A`. [[sheafification|Phép bó hóa]] là một [[adjunction|liên hợp]] trái của phép bao hàm, liên hợp trái này [[left-exact-functor|bảo toàn các giới hạn hữu hạn]], và Mathlib đòi hỏi sự tồn tại của nó bằng một lớp.

```lean
class HasSheafify : Prop where
  isRightAdjoint : HasWeakSheafify J A
  isLeftExact : PreservesFiniteLimits ((sheafToPresheaf J A).leftAdjoint)
```

Lớp `HasWeakSheafify J A` nói rằng phép bao hàm có một liên hợp trái. Khi có một thể hiện của `HasSheafify J A`, hàm tử `presheafToSheaf J A` là bó liên kết $\mathbf{a}$, và `sheafificationAdjunction J A` là phép liên hợp $\mathbf{a} \dashv i$ của @thm:shfs-sheafification. Như với `HasLimit` (@def:ctml-has-limit), lớp này là một mệnh đề, và Lean chọn liên hợp trái bằng tiên đề chọn. Phép dựng cộng của Chương 3 là `J.plusObj P` trong `Sites/Plus.lean`, và `Sites/ConcreteSheafification.lean` chứng minh rằng `plusPlusSheaf J D` là một liên hợp trái của phép bao hàm. Tệp `Sites/LeftExact.lean` chứng minh rằng nó bảo toàn các giới hạn hữu hạn.

## Phép dựng cộng cần gì

Cố định một phạm trù `C : Type u` với `[Category.{v} C]` và một tôpô `J`. Các cấp $u$ và $v$ là **các cấp vũ trụ của site**: các vật sống trong `Type u`, và mỗi tập cấu xạ sống trong `Type v`. Một [[covering-sieve|sàng phủ]] của `X` là một hạng thức của `J.Cover X`, và Mathlib sắp thứ tự các sàng này theo phép bao hàm. Phép dựng cộng lấy đối giới hạn của $\operatorname{Match}(S, P)$ trên các sàng phủ $S$ (@sec:shfs-plus). Vì vậy kích thước của phạm trù chỉ số quyết định đối giới hạn đó có tồn tại trong phạm trù giá trị hay không.

::: proposition prop:tmlb-small-site (Phép bó hóa trên một site nhỏ) {lean="none: Mathlib có một thể hiện như vậy cho các kiểu, không có tên đặt riêng, trong tệp Sites/LeftExact, và chương này không có liên kết với Lean"}
Cho `C : Type u` với `[Category.{v} C]`, cho $J$ là một tôpô trên `C`, và cho $w$ là một cấp vũ trụ với $u \le w$ và $v \le w$.

1. Với mỗi vật $c$, các sàng phủ của $c$ cùng với phép bao hàm ngược lập thành một tiền thứ tự [[filtered-category|lọc]]. Kiểu nền của nó sống trong vũ trụ $\max(u, v)$.
2. Với mỗi tiền bó $P \colon$ `Cᵒᵖ ⥤ Type w`, mỗi tập $\operatorname{Match}(S, P)$ và mỗi tập $P^+(c)$ sống trong `Type w`.
3. Do đó $P \mapsto P^{++}$ là một hàm tử từ các tiền bó nhận giá trị trong `Type w` đến các bó nhận giá trị trong `Type w`. Nó là một liên hợp trái của phép bao hàm, và nó bảo toàn các giới hạn hữu hạn.
:::

::: proof
Phần 1. Sàng $\top_c$ là phủ, và giao của hai sàng phủ là phủ và nằm trong cả hai sàng đó (@prop:gtop-saturation). Vậy tiền thứ tự này là lọc, như trong @sec:shfs-plus. Một sàng là một vị từ trên các mũi tên vào $c$, và các mũi tên này lập thành kiểu các cặp `(Y, f)` với `Y : C` và `f : Y ⟶ c`. Kiểu này sống trong $\max(u, v)$, nên các sàng và các sàng phủ lập thành các kiểu trong $\max(u, v)$.

Phần 2. Một họ tương thích trên $S$ là một họ $(x_f)_{f \in S}$ với $x_f \in P(\operatorname{dom} f)$. Vậy $\operatorname{Match}(S, P)$ là một tập con của một tích các tập trong `Type w`, được đánh chỉ số bởi một kiểu trong $\max(u, v)$. Tích này sống trong $\max(u, v, w) = w$. Theo @prop:lim-filtered-set, $P^+(c)$ là một thương của hợp rời các tập $\operatorname{Match}(S, P)$ trên các sàng phủ $S$. Kiểu chỉ số sống trong $\max(u, v) \le w$, nên hợp rời và thương sống trong `Type w`.

Phần 3. Chứng minh của @thm:shfs-sheafification dùng site ở hai chỗ. Nó cần đối giới hạn trên các sàng phủ, và phần 2 cho đối giới hạn này trong `Type w`. Phần 4 của định lý đó cần @thm:lim-filtered-commute cho đối giới hạn này. Định lý đó đòi hỏi một phạm trù chỉ số lọc và nhỏ đối với các tập đang xét. Theo phần 1, phạm trù chỉ số sống trong $\max(u, v) \le w$, nên nó nhỏ đối với `Type w`. Với hai sự kiện này, chứng minh của Chương 3 áp dụng được nguyên văn.
:::

Mathlib phát biểu phần 3 ở cấp $w = \max(u, v)$, cấp nhỏ nhất mà mệnh đề cho phép.

```lean
instance : HasSheafify J (Type (max u v)) := by
  infer_instance
```

Với một site nhỏ, `C : Type u` với `[SmallCategory C]`, các cấp $u$ và $v$ bằng nhau, và từ thể hiện này ta có phép bó hóa cho `Type u`. Máy thử nghiệm của chúng tôi đã biên dịch `example : HasSheafify J (Type u) := inferInstance` cho một site nhỏ, và phép liên hợp `sheafificationAdjunction J (Type u)`.

Với giá trị trong một phạm trù `D`, thể hiện trong `Sites/LeftExact.lean` đòi hỏi lần lượt từng dữ kiện của chứng minh. Phạm trù `D` phải là một phạm trù cụ thể, với một hàm tử quên `forget D` vào `Type t`. Với mỗi sàng phủ, `D` phải có giới hạn đóng vai trò của $\operatorname{Match}(S, P)$, một bộ đa cân bằng, và hàm tử quên phải bảo toàn giới hạn đó. Với mỗi vật `X`, `D` phải có các đối giới hạn dạng `(J.Cover X)ᵒᵖ`, và hàm tử quên phải bảo toàn chúng. Hàm tử quên phải phản ánh đẳng cấu; nhờ đó mỗi ánh xạ là song ánh trên các tập nền đều là một đẳng cấu. Cuối cùng, `D` phải có các giới hạn hữu hạn, hàm tử quên phải bảo toàn các giới hạn, và mỗi `(J.Cover X)ᵒᵖ` phải nhỏ đối với `Type t`. Điều kiện cuối, `Small.{t, max u v} (J.Cover X)ᵒᵖ`, thay cho “site là nhỏ”. Nó chỉ đòi hỏi các sàng phủ của mỗi vật lập thành một tập có cỡ của các giá trị. @fig:tmlb-universes cho thấy những cấp nào đạt.

::: figure fig:tmlb-universes {fig=f10-tmlb-universes width=0.95}
Các cấp vũ trụ của một site và thể hiện của phép bó hóa cho các bó các kiểu, tại commit `fc4f59e5` của Mathlib. Một site có các vật trong `Type` $u$, các cấu xạ trong `Type` $v$, và các giá trị trong `Type` $w$. Lean tìm thấy thể hiện khi $w \ge \max(u, v)$. Trên một site lớn, với các vật trong `Type (u+1)` và các cấu xạ trong `Type u`, Lean không tìm thấy thể hiện cho giá trị trong `Type u`. Một site có phạm trù tương đương với một phạm trù nhỏ thì sửa được điều này.
:::

## Một site lớn

Điều kiện về các cấp không phải là một khiếm khuyết của thư viện. Trên một site lớn, bó liên kết có thể không tồn tại. Waterhouse cho một ví dụ trên phạm trù đối của phạm trù mọi đại số trên một vành $R$, với tôpô phẳng (fpqc) [@waterhouse1975, Theorem 5.5]. Với một $R$-đại số $A$ và một iđêan nguyên tố $\mathfrak{p}$, cho $\kappa(\mathfrak{p})$ là trường các thương của $A/\mathfrak{p}$. Ta coi một bản số là tập các số thứ tự nhỏ hơn nó. Cho $F(A)$ là tập các hàm hằng địa phương $f$ từ $\operatorname{Spec} A$ vào các số thứ tự sao cho $f(\mathfrak{p}) < \# \kappa(\mathfrak{p})$ với mọi $\mathfrak{p}$. Với một trường $B$, tập này có số phần tử bằng số phần tử của $B$. Khi đó $F$ là một hàm tử không có bó hóa. Chứng minh so sánh $F$ với các bó $L_n$ gồm các hàm hằng địa phương vào một bản số $n$. Ánh xạ $F \to L_n$ gửi các giá trị không nhỏ hơn $n$ về $0$. Với mỗi $A$ cho trước, có một $n$ làm cho $F(A) \to L_n(A)$ là đơn ánh. Nếu $F$ có một bó hóa $G$, thì ánh xạ này sẽ phân tích qua $G(A)$, nên $F(A) \to G(A)$ sẽ là đơn ánh.

Bây giờ cho $A$ là một trường và $B$ là một trường mở rộng của nó. Các phần tử của $F(B)$ là các hàm hằng, nên hai ánh xạ $F(B) \to F(B \otimes_A B)$ trùng nhau. Do đó mỗi phần tử của $F(B)$ cho một họ tương thích trong $G$ đối với phủ của $\operatorname{Spec} A$ bởi $\operatorname{Spec} B$. Vậy sẽ có một đơn ánh từ toàn bộ $F(B)$ vào $G(A)$. Nhưng $F(B)$ có lực lượng bằng lực lượng của $B$, và lực lượng này không bị chặn. Waterhouse cũng lưu ý rằng một vũ trụ cố định buộc $G$ phải tồn tại, nhưng $G(A)$ lớn lên cùng với vũ trụ [@waterhouse1975, Remark (c)].

Trong Lean, site lớn của đoạn mã thử là `C : Type (u + 1)` với `[Category.{u} C]`. Phạm trù của mọi kiểu `Type u` là một phạm trù như vậy. Thể hiện cho `Type (u + 1)` tồn tại, vì $u + 1 = \max(u + 1, u)$. Thể hiện cho `Type u` không suy ra được từ thư viện. Nếu `C` tương đương với một phạm trù nhỏ, bổ đề `hasSheafifyEssentiallySmallSite` trong `Sites/Equivalence.lean` cho thể hiện đó. Bổ đề này chuyển bài toán sang một mô hình nhỏ của `C`, và máy thử nghiệm của chúng tôi đã biên dịch nó với thể hiện `[EssentiallySmall.{u} C]`.

::: example ex:tmlb-missing (Một thể hiện bị thiếu và cách sửa)
Trên một site nhỏ, ta yêu cầu phép bó hóa cho các tiền bó nhóm.

```lean
import Mathlib.CategoryTheory.Sites.LeftExact
import Mathlib.Algebra.Category.Grp.Limits

variable {C : Type u} [SmallCategory C] (J : GrothendieckTopology C)

example : HasSheafify J GrpCat.{u} := inferInstance
```

Tại commit `fc4f59e5`, Lean trả lời như sau, rồi đưa ra một gợi ý.

```text
error(lean.synthInstanceFailed): failed to synthesize instance of type class
  HasSheafify J GrpCat
```

Chúng tôi đã thử từng điều kiện của thể hiện trong một `example` riêng. Chỉ có điều kiện `HasColimitsOfShape (J.Cover X)ᵒᵖ GrpCat.{u}` không đạt. Tệp `Algebra/Category/Grp/FilteredColimits.lean` dựng một đối nón đối giới hạn cho mỗi biểu đồ lọc nhỏ gồm các nhóm, `GrpCat.FilteredColimits.colimitCoconeIsColimit`, nhưng tệp đó không phát biểu thể hiện nào. Cách sửa là nhập tệp này và biến đối nón đó thành một thể hiện.

```lean
noncomputable instance (X : C) : HasColimitsOfShape (J.Cover X)ᵒᵖ GrpCat.{u} :=
  ⟨fun F => HasColimit.mk ⟨_, GrpCat.FilteredColimits.colimitCoconeIsColimit.{u, u} F⟩⟩

example : HasSheafify J GrpCat.{u} := inferInstance
```

Trường hợp giao hoán thì khác: khi nhập `Algebra/Category/Grp/Colimits.lean`, Lean đã tìm thấy `HasSheafify J AddCommGrpCat.{u}` mà không cần trợ giúp.
:::

::: check chk:tmlb-sheafification
Một site có `C : Type 2` và `[Category.{0} C]`. Với những cấp `w` nào thì Lean tìm thấy `HasSheafify J (Type w)` nhờ các thể hiện của mục này?
:::
