---
title: "Tóm tắt"
source: content/A10-homological-algebra/12-derived-categories/summary.md
source_hash: "cfbe4725"
translator: agent
reviewed_by: ""
---

- Phạm trù dẫn xuất $\mathsf{D}(\mathcal{A})$ là thương Verdier của $\mathsf{K}(\mathcal{A})$ theo các phức acyclic (@def:dcat-derived-category). Các cấu xạ của nó là các mái $A \leftarrow W \to B$, và $Q(f) = 0$ đúng khi $f$ phân tích qua một phức acyclic (@prop:dcat-roofs).
- Mọi dãy khớp ngắn các phức cho một tam giác phân biệt. Cấu xạ thứ ba của nó là $-\delta$ trên đối đồng điều (@thm:dcat-triangulated).
- $\mathcal{A}$ là phạm trù con đầy gồm các phức chỉ có đối đồng điều ở bậc $0$ (@thm:dcat-embedding).
- $\operatorname{Ext}^n(A, B) \cong \operatorname{Hom}_{\mathsf{D}(\mathcal{A})}(A, B[n])$. Tích Yoneda là phép hợp thành, và cấu xạ thứ ba của một mở rộng $\xi$ là $-c(\xi)$ (@thm:dcat-ext).
- Không cần mái cho các cấu xạ vào một phức vật nội xạ bị chặn dưới. Vậy $\mathsf{D}^+(\mathcal{A})$ là $\mathsf{K}^+(\operatorname{Inj}\mathcal{A})$ nếu có đủ vật nội xạ (@thm:dcat-injectives).
- Trên một vành Noether, một phức bị chặn có đối đồng điều hữu hạn sinh đẳng cấu với một phức bị chặn gồm các môđun hữu hạn sinh (@prop:dcat-finitely-generated).
- Mọi phức môđun có một giải thức K-xạ ảnh và một giải thức K-nội xạ, nhờ các ống lồng (@thm:dcat-unbounded). Một phức có các số hạng tự do không nhất thiết K-xạ ảnh (@ex:dcat-not-k-projective).
- Trên một vành di truyền, mỗi phức là tổng của các môđun đối đồng điều đã dịch chuyển của nó, nhưng không theo một cách tự nhiên (@thm:dcat-hereditary). Nói chung, một phức có đối đồng điều ở các bậc $0$ và $m$ có một lớp trong $\operatorname{Ext}^{m+1}$, và lớp này quyết định câu hỏi đó (@prop:dcat-two-degrees).
- Tim của một t-cấu trúc là phạm trù abel (@thm:dcat-heart). Một phạm trù có thể có nhiều tim (@prop:dcat-tilt).
- Một phức môđun là hoàn hảo đúng khi nó là compact (@thm:dcat-perfect). Trên một vành Noether có chiều toàn cục hữu hạn, điều này nghĩa là đối đồng điều toàn phần của nó hữu hạn sinh (@prop:dcat-perfect-finite).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\mathsf{D}(\mathcal{A})$ | phạm trù dẫn xuất của một phạm trù abel | @sec:dcat-definition |
| $\mathsf{D}^b(\mathcal{A})$ | phần có đối đồng điều bị chặn, tương tự với $+$ và $-$ cho một cận | @sec:dcat-definition |
| $\mathsf{D}(R)$ | phạm trù dẫn xuất của các môđun trái trên một vành $R$ | @sec:dcat-definition |
| $\mathsf{K}^+(\operatorname{Inj}\mathcal{A})$ | phạm trù đồng luân của các phức vật nội xạ bị chặn dưới | @sec:dcat-injectives |
| $\mathsf{mod}_R$ | phạm trù các $R$-môđun trái hữu hạn sinh | @sec:dcat-injectives |
| $e(X)$ | lớp của một phức $X$ có hai vật đối đồng điều | @sec:dcat-hereditary |
| $\mathcal{T}^{\le 0}$ | nửa trái của một t-cấu trúc trên một phạm trù tam giác | @sec:dcat-t-structures |
| $\mathcal{T}^{\ge 1}$ | nửa phải của một t-cấu trúc trên một phạm trù tam giác | @sec:dcat-t-structures |
| $tG$ | nhóm con xoắn của một nhóm abel $G$ | @sec:dcat-t-structures |
