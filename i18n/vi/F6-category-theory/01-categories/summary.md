---
title: Tóm tắt
source: content/F6-category-theory/01-categories/summary.md
source_hash: "811615d5"
translator: agent
reviewed_by: ""
---

- Tính chất phổ dụng của nhóm tự do, của vành đa thức, của tích các không gian và của cận trên nhỏ nhất có cùng một dạng: cho trước một số mũi tên, và có thêm một mũi tên tồn tại và duy nhất (@sec:cat-opening).
- Một phạm trù có các vật, các tập hom $\mathcal{C}(X, Y)$ gồm các cấu xạ, một phép hợp thành có tính kết hợp và các cấu xạ đồng nhất $1_X$ (@def:cat-category). Một đẳng thức giữa các cấu xạ hợp thành được vẽ thành một biểu đồ giao hoán (@def:cat-commutative-diagram). Cấu xạ đồng nhất của một vật là duy nhất (@prop:cat-identity-unique).
- Tập, nhóm, nhóm abel, vành, không gian vectơ, môđun, không gian tôpô, tập sắp thứ tự bộ phận và vị nhóm, cùng với các ánh xạ giữa chúng, tạo thành các phạm trù $\mathsf{Set}$, $\mathsf{Grp}$, $\mathsf{Ab}$, $\mathsf{Ring}$, $\mathsf{Vect}_K$, $\mathsf{Mod}_R$, $\mathsf{Top}$, $\mathsf{Pos}$ và $\mathsf{Mon}$. Một cấu xạ mang theo nguồn và đích của nó.
- Một vị nhóm là một phạm trù $\mathsf{B}M$ có một vật, và một tiền thứ tự là một phạm trù có nhiều nhất một cấu xạ giữa hai vật (@prop:cat-thin). Các ước của $12$ cho $6$ vật và $18$ cấu xạ. Các ma trận trên $K$ tạo thành $\mathrm{Mat}_K$, với các số $n$ làm vật. Các phạm trù $\mathsf{1}$, $\mathsf{2}$, $\mathsf{3}$ và cặp song song có lần lượt $1$, $3$, $6$ và $4$ cấu xạ.
- Một đẳng cấu là một cấu xạ có nghịch đảo, và nghịch đảo đó là duy nhất (@def:cat-isomorphism, @prop:cat-inverse-unique). Trong $\mathsf{Top}$ và $\mathsf{Pos}$, một cấu xạ song ánh không nhất thiết là đẳng cấu. Trong một thứ tự bộ phận, các đẳng cấu duy nhất là các cấu xạ đồng nhất (@prop:cat-poset-iso). Một grupoit là một phạm trù trong đó mọi cấu xạ đều là đẳng cấu.
- Một đơn cấu giản ước được bên trái, còn một toàn cấu giản ước được bên phải (@def:cat-mono-epi). Trong các phạm trù gồm các tập có cấu trúc, các đơn cấu là các cấu xạ đơn ánh (@thm:cat-mono-concrete). Các toàn cấu của $\mathsf{Set}$ và $\mathsf{Grp}$ là các cấu xạ toàn ánh (@thm:cat-epi-grp), nhưng $\mathbb{Z} \to \mathbb{Q}$ vừa là đơn cấu vừa là toàn cấu trong $\mathsf{Ring}$ mà không phải là đẳng cấu (@thm:cat-epi-ring), và một ánh xạ có ảnh trù mật là toàn cấu trong $\mathsf{Haus}$.
- Một đơn cấu chẻ có một phép co rút, và một toàn cấu chẻ có một lát cắt (@def:cat-split). Trong $\mathsf{Set}$, mọi toàn ánh đều chẻ ra khi và chỉ khi tiên đề chọn đúng (@prop:cat-split-choice). Một đơn cấu đồng thời là toàn cấu chẻ thì là một đẳng cấu (@thm:cat-split-iso).
- Phạm trù đối $\mathcal{C}^{\mathrm{op}}$ đảo ngược mọi mũi tên. Nếu một phát biểu đúng trong mọi phạm trù thì phát biểu đối ngẫu của nó cũng đúng trong mọi phạm trù (@thm:cat-duality), nên đơn cấu và toàn cấu, phép co rút và lát cắt được chứng minh cùng lúc.
- Phạm trù tích $\mathcal{C} \times \mathcal{D}$, phạm trù lát cắt $\mathcal{C}/X$ gồm các vật trên $X$, và các phạm trù con như $\mathsf{Ab}$ trong $\mathsf{Grp}$ và $\mathsf{Haus}$ trong $\mathsf{Top}$ tạo ra các phạm trù mới từ các phạm trù cũ. Một cấu xạ có là đơn cấu, toàn cấu hay đẳng cấu hay không là tùy thuộc vào phạm trù.
- Các vật của $\mathsf{Set}$ tạo thành một lớp thực sự (@prop:cat-no-set-of-sets). Một phạm trù nhỏ có một tập các vật, và mọi phạm trù trong cuốn sách đều là phạm trù nhỏ địa phương (@def:cat-small). Các vũ trụ, dựng từ các bản số không đạt tới được, và các cấp vũ trụ của Lean làm cho các kích thước trở nên chính xác.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{ob} \mathcal{C}$ | lớp các vật của một phạm trù C | @sec:cat-definition |
| $\mathcal{C}(X, Y)$ | tập hom của một phạm trù C, tức là tập các cấu xạ của nó từ X đến Y, viết là C(X, Y) | @sec:cat-definition |
| $\operatorname{Hom}(X, Y)$ | tập hom của hai vật của một phạm trù, tức là tập các cấu xạ từ X đến Y | @sec:cat-definition |
| $g \circ f$ | hợp thành của hai cấu xạ của một phạm trù, trước là cấu xạ bên phải rồi đến cấu xạ bên trái | @sec:cat-definition |
| $1_X$ | cấu xạ đồng nhất của một vật X, viết là 1_X | @sec:cat-definition |
| $\mathsf{Set}$ | phạm trù các tập và các hàm | @sec:cat-definition |
| $\mathsf{Grp}$ | phạm trù các nhóm và các đồng cấu nhóm | @sec:cat-definition |
| $\mathsf{Ab}$ | phạm trù các nhóm abel và các đồng cấu nhóm | @sec:cat-definition |
| $\mathsf{Ring}$ | phạm trù các vành và các đồng cấu vành | @sec:cat-definition |
| $\mathsf{CRing}$ | phạm trù các vành giao hoán và các đồng cấu vành | @sec:cat-definition |
| $\mathsf{Vect}_K$ | phạm trù các không gian vectơ trên một trường K và các ánh xạ tuyến tính, viết là Vect_K | @sec:cat-definition |
| $\mathsf{Mod}_R$ | phạm trù các môđun trên một vành R và các đồng cấu môđun, viết là Mod_R | @sec:cat-definition |
| $\mathsf{Top}$ | phạm trù các không gian tôpô và các ánh xạ liên tục | @sec:cat-definition |
| $\mathsf{Pos}$ | phạm trù các tập sắp thứ tự bộ phận và các ánh xạ đơn điệu | @sec:cat-definition |
| $\mathsf{Mon}$ | phạm trù các vị nhóm và các đồng cấu vị nhóm | @sec:cat-definition |
| $\mathsf{B}M$ | phạm trù một vật của một vị nhóm M, viết là B M | @sec:cat-small |
| $\mathrm{Mat}_K$ | phạm trù ma trận trên một trường K, viết là Mat_K | @sec:cat-small |
| $\mathsf{1}$ | phạm trù có một vật và một cấu xạ | @sec:cat-small |
| $\mathsf{2}$ | phạm trù có hai vật 0 và 1 và, ngoài các cấu xạ đồng nhất, một cấu xạ từ 0 đến 1 | @sec:cat-small |
| $\mathsf{3}$ | phạm trù của thứ tự 0 < 1 < 2, có sáu cấu xạ | @sec:cat-small |
| $X \cong Y$ | hai vật của một phạm trù đẳng cấu với nhau | @sec:cat-isomorphisms |
| $\mathsf{Haus}$ | phạm trù các không gian Hausdorff và các ánh xạ liên tục | @sec:cat-mono-epi |
| $\mathcal{C}^{\mathrm{op}}$ | phạm trù đối của một phạm trù C, viết là C^op | @sec:cat-constructions |
| $\mathcal{C}/X$ | phạm trù lát cắt của một phạm trù C trên một vật X, viết là C/X | @sec:cat-constructions |
| $\mathsf{FinSet}$ | phạm trù các tập hữu hạn và các hàm | @sec:cat-constructions |
