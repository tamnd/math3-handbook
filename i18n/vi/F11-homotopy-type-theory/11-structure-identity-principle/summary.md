---
title: "Tóm tắt"
source: content/F11-homotopy-type-theory/11-structure-identity-principle/summary.md
source_hash: "73d802ca"
translator: agent
reviewed_by: ""
---

- Một tiền phạm trù có một kiểu các vật, các tập hợp cấu xạ, các cấu xạ đồng nhất và các cấu xạ hợp thành với các luật thông thường (@def:sipr-precategory). Cấu xạ hợp thành $g \circ f$ áp dụng $f$ trước. Việc là một đẳng cấu là một mệnh đề, và $a \cong b$ là một tập hợp (@prop:sipr-isomorphism-property).
- Quy nạp đường cho $\mathrm{idtoiso} : (a = b) \to (a \cong b)$, với $\mathrm{idtoiso}(p \bullet q) = \mathrm{idtoiso}(q) \circ \mathrm{idtoiso}(p)$ và các luật vận chuyển của @lem:sipr-idtoiso-laws. Tiền phạm trù là một phạm trù đơn trị khi $\mathrm{idtoiso}$ là một tương đương (@def:sipr-univalent-category). Khi đó các vật của nó tạo thành một $1$-kiểu, và việc là đơn trị là một mệnh đề (@prop:sipr-objects-level).
- Các tập hợp của $\mathcal{U}_i$ tạo thành một phạm trù đơn trị, theo tiên đề đơn trị cho $\mathcal{U}_i$ (@thm:sipr-sets-univalent). Tiền phạm trù $\mathbf{B}G$ của một nhóm không tầm thường và tiền phạm trù $\mathcal{F}$ các tập hữu hạn theo kích thước không đơn trị (@ex:sipr-univalent-examples).
- Một khái niệm cấu trúc chuẩn cho một tập hợp $P(x)$ các cấu trúc trên mỗi vật và một mệnh đề $H_{\alpha\beta}(f)$ nói rằng $f$ bảo toàn chúng. Nó đòi hỏi rằng $H_{\alpha\beta}(1_x)$ và $H_{\beta\alpha}(1_x)$ cho $\alpha = \beta$ (@def:sipr-notion-of-structure). Nguyên lý đồng nhất cấu trúc: trên một phạm trù đơn trị, các vật có cấu trúc tạo thành một phạm trù đơn trị (@thm:sipr-principle). Không thể bỏ điều kiện chuẩn.
- Các nhóm đẳng cấu thì bằng nhau, và $(G = G') \simeq (G \cong G')$ (@cor:sipr-groups). Điều tương tự đúng với các magma, các vị nhóm, các tập sắp thứ tự bộ phận và các không gian tôpô (@ex:sipr-more-structures). Các nhóm cấp $4$ tạo thành một $1$-kiểu có hai thành phần liên thông, với $2$ và $6$ vòng (@ex:sipr-order-four).
- Nếu $\mathcal{B}$ đơn trị thì $\mathrm{Fun}(\mathcal{A}, \mathcal{B})$ cũng vậy (@thm:sipr-functors-univalent). Một hàm tử đầy đủ và trung thành, đồng thời toàn ánh cốt yếu, đi ra từ một phạm trù đơn trị là một tương đương, không cần tiên đề chọn (@thm:sipr-fully-faithful). Với $\mathcal{F} \to \mathsf{FinSet}$, không thể dựng được nghịch đảo (@prop:sipr-skeleton).
- Bổ đề Yoneda đúng cho các tiền phạm trù (@lem:sipr-yoneda). Các tiền bó đẳng cấu theo nghĩa tồn tại thuần túy với các tiền bó biểu diễn được tạo thành một bổ sung đầy đủ Rezk $\widehat{\mathcal{A}}$, ở vũ trụ cao hơn một bậc (@prop:sipr-rezk). Ahrens, North, Shulman và Tsementzis mở rộng nguyên lý cho các cấu trúc bậc cao (@sec:sipr-known).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathcal{A}_0$ | kiểu các vật của một tiền phạm trù $\mathcal{A}$ | @sec:sipr-precategories |
| $\mathrm{hom}(a, b)$ | tập hợp các cấu xạ từ $a$ tới $b$ trong một tiền phạm trù | @sec:sipr-precategories |
| $\mathrm{isIso}(f)$ | kiểu các nghịch đảo của một cấu xạ $f$ cùng với hai đường, một mệnh đề | @sec:sipr-precategories |
| $\mathsf{Set}_i$ | tiền phạm trù các tập hợp trong $\mathcal{U}_i$ và các ánh xạ giữa chúng | @sec:sipr-precategories |
| $\mathbf{B}G$ | tiền phạm trù có một vật và có các phần tử của một nhóm $G$ làm các cấu xạ | @sec:sipr-precategories |
| $\mathcal{F}$ | tiền phạm trù có các vật $\mathbb{N}$ và có các ánh xạ $\mathrm{Fin}(m) \to \mathrm{Fin}(n)$ làm các cấu xạ | @sec:sipr-precategories |
| $\mathrm{idtoiso}$ | ánh xạ $(a = b) \to (a \cong b)$ đưa $\mathrm{refl}_a$ tới $1_a$ | @sec:sipr-univalent |
| $\mathrm{isotoid}$ | nghịch đảo $(a \cong b) \to (a = b)$ của $\mathrm{idtoiso}$ trong một phạm trù đơn trị | @sec:sipr-univalent |
| $\mathrm{isUnivalent}(\mathcal{A})$ | mệnh đề nói rằng $\mathrm{idtoiso}$ là một tương đương với mọi vật của $\mathcal{A}$ | @sec:sipr-univalent |
| $H_{\alpha\beta}(f)$ | mệnh đề nói rằng $f$ bảo toàn cấu trúc từ $\alpha$ tới $\beta$ | @sec:sipr-principle |
| $\mathsf{Str}_{(P, H)}(\mathcal{A})$ | tiền phạm trù các vật của $\mathcal{A}$ cùng với các cấu trúc theo khái niệm $(P, H)$ | @sec:sipr-principle |
| $\mathrm{Group}_4$ | kiểu các nhóm trong $\mathcal{U}_0$ có tập nền tương đương với $\mathrm{Fin}(4)$ theo nghĩa tồn tại thuần túy | @sec:sipr-algebra |
| $\mathrm{Fun}(\mathcal{A}, \mathcal{B})$ | tiền phạm trù các hàm tử từ $\mathcal{A}$ tới $\mathcal{B}$ và các phép biến đổi tự nhiên | @sec:sipr-functors |
| $\mathsf{FinSet}$ | tiền phạm trù các tập hữu hạn trong $\mathcal{U}_0$ và mọi ánh xạ giữa chúng | @sec:sipr-equivalences |
| $\mathrm{PSh}(\mathcal{A})$ | tiền phạm trù $\mathrm{Fun}(\mathcal{A}^{\mathrm{op}}, \mathsf{Set}_i)$ các tiền bó trên $\mathcal{A}$ | @sec:sipr-rezk |
| $\mathsf{y}$ | phép nhúng Yoneda $\mathcal{A} \to \mathrm{PSh}(\mathcal{A})$ | @sec:sipr-rezk |
| $\widehat{\mathcal{A}}$ | bổ sung đầy đủ Rezk của $\mathcal{A}$, gồm các tiền bó đẳng cấu theo nghĩa tồn tại thuần túy với các tiền bó biểu diễn được | @sec:sipr-rezk |
