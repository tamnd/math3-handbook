---
title: "Một phạm trù dẫn xuất quên đi điều gì"
source: content/A10-homological-algebra/13-total-derived-functors/08-tdrf-beyond.md
source_hash: "dd067d64"
translator: agent
reviewed_by: ""
---

## Các cấu xạ triệt tiêu trên các tập nhỏ

Có thể dán các bó: một cấu xạ của các bó được biết khi ta biết nó trên các tập của một phủ mở. Các cấu xạ trong các phạm trù dẫn xuất không có tính chất này.

::: example ex:tdrf-gluing (Không dán được)
Phủ đường tròn bằng hai cung mở $U$ và $V$. Theo @thm:dcat-ext
$$ \operatorname{Hom}_{\mathsf{D}(\mathsf{Sh}(S^1))}(\mathbb{Z}, \mathbb{Z}[1]) = H^1(S^1, \mathbb{Z}) \cong \mathbb{Z} . $$
Cho $\varepsilon$ là một phần tử sinh. Trên cung $U$ nó là một phần tử của $H^1(U, \mathbb{Z}) = 0$, và tương tự trên $V$. Vậy $\varepsilon$ và $0$ bằng nhau trên $U$ và trên $V$, nhưng $\varepsilon \neq 0$.

Các nón của chúng cũng khác nhau. Nón của $0$ là $(\mathbb{Z} \oplus \mathbb{Z})[1]$. Nón của $\varepsilon$ là $\mathcal{E}[1]$, trong đó $0 \to \mathbb{Z} \to \mathcal{E} \to \mathbb{Z} \to 0$ là mở rộng có lớp $-\varepsilon$ (@thm:dcat-ext). Bó này là $\mathbb{Z}^2$ trên mỗi cung, và một vòng đi quanh đường tròn tác động bằng một ma trận có các hàng $(1, 1)$ và $(0, 1)$, sai khác một dấu của phần tử ngoài đường chéo. Vậy hai nón đẳng cấu với nhau trên $U$ và trên $V$. Chúng không đẳng cấu trên đường tròn, vì $H^0(S^1, \mathbb{Z}^2) = \mathbb{Z}^2$ và $H^0(S^1, \mathcal{E}) = \mathbb{Z}$.
:::

@fig:tdrf-gluing cho thấy thông tin bị mất.

::: figure fig:tdrf-gluing {fig=a10-tdrf-gluing width=0.9}
Các cấu xạ $\mathbb{Z} \to \mathbb{Z}[1]$ trên đường tròn. Trên mỗi cung $U$ và $V$ có một đồng luân từ $\varepsilon$ đến $0$. Trên hai phần của phần giao, các đồng luân khác nhau các số nguyên $0$ và $1$, và hiệu này là điều mà phạm trù dẫn xuất quên đi.
:::

Trên mỗi cung, $\varepsilon$ là $0$ vì một lý do, cụ thể là một đồng luân, và phạm trù dẫn xuất chỉ giữ lại sự kiện đó. Việc các nón không có tính hàm tử (@prop:tria-cone-not-functor) là một dạng khác của cùng mất mát này.

## Nâng cấp

Thông tin vẫn còn trong các phức $\operatorname{Hom}^\bullet(A, B)$. Một *phạm trù dg* $\mathcal{C}$ có các vật, một phức $\operatorname{Hom}_{\mathcal{C}}(A, B)$ với mỗi hai vật, và các phép hợp thành có tính kết hợp là các cấu xạ phức $\operatorname{Hom}_{\mathcal{C}}(B, C) \otimes \operatorname{Hom}_{\mathcal{C}}(A, B) \to \operatorname{Hom}_{\mathcal{C}}(A, C)$, cùng với các cấu xạ đồng nhất. Phạm trù đồng luân $H^0(\mathcal{C})$ của nó có cùng các vật và có các nhóm $H^0(\operatorname{Hom}_{\mathcal{C}}(A, B))$ làm các cấu xạ. Nếu $\mathcal{C}$ có các phép dịch chuyển và các nón, thì $H^0(\mathcal{C})$ là một phạm trù tam giác.

::: definition def:tdrf-enhancement (Nâng cấp) {lean="none: Mathlib không có các phạm trù dg và các nâng cấp của chúng"}
Một **nâng cấp dg** của một phạm trù tam giác $\mathcal{T}$ là một phạm trù dg $\mathcal{C}$ có các phép dịch chuyển và các nón, cùng với một tương đương $H^0(\mathcal{C}) \simeq \mathcal{T}$ của các phạm trù tam giác.
:::

Chẳng hạn, lấy các phức $R$-môđun K-nội xạ, với các phức $\operatorname{Hom}^\bullet_R$ giữa chúng. Theo @thm:dcat-unbounded, chúng là một nâng cấp của $\mathsf{D}(R)$. Trong một nâng cấp, nón là một hàm tử trên các cấu xạ đóng bậc $0$, và phép dán thực hiện được khi ta giữ lại các đồng luân [@keller2006].

::: theorem thm:tdrf-lunts-orlov (Lunts và Orlov) {lean="none: phát biểu dùng các phạm trù dg và các nâng cấp của chúng, mà Mathlib không có"}
Cho $k$ là một trường. Phạm trù dẫn xuất $\mathsf{D}(A)$ của một $k$-đại số $A$ có một nâng cấp $k$-tuyến tính, và nó là duy nhất sai khác tựa tương đương. Với một lược đồ tựa xạ ảnh $X$ trên $k$, điều tương tự đúng với phạm trù dẫn xuất của các bó tựa mạch lạc, với các phức hoàn hảo của nó, và với phạm trù dẫn xuất bị chặn của các bó mạch lạc.
:::

Một *tựa tương đương* là một hàm tử của các phạm trù dg có hai tính chất. Nó là một tựa đẳng cấu trên mọi phức cấu xạ, và là một tương đương trên $H^0$. Hai nâng cấp là như nhau nếu một chuỗi các hàm tử như vậy nối chúng. Chứng minh có trong [@luntsorlov2010]. Chúng tôi chỉ dùng định lý này như một thông tin.

Định lý không đúng với mọi phạm trù tam giác. Phạm trù của @exr:tria-no-model không có nâng cấp nào. Rizzardo và Van den Bergh đã tìm được một phạm trù tam giác trên một trường có hai nâng cấp khác nhau [@rizzardovandenbergh2019].

## Các dạng mới hơn

Một nâng cấp là một dạng của một *phạm trù vô cực ổn định*. Nhiều tài liệu hiện đại lấy nó làm khái niệm đầu tiên và thu được phạm trù tam giác từ nó. Toán học cô đặc của Clausen và Scholze làm việc theo cách này. Ở đó phạm trù dẫn xuất của các nhóm abel cô đặc thay cho một phạm trù các nhóm tôpô có tính chất xấu [@scholze2022]. Định lý trung tâm của nó về các không gian vectơ lỏng nói rằng một số nhóm $\operatorname{Ext}^i$ là $0$ [@scholze2021]. Định lý này được kiểm tra trong Lean vào tháng 7 năm 2022 [@commelin2022]. Dự án đó cần các dãy khớp dài và các nhóm $\operatorname{Ext}$ của tập sách này trong Lean.

::: check chk:tdrf-beyond
1. Tìm hai tự đồng cấu khác nhau của $\mathbb{Z} \oplus \mathbb{Z}[1]$ trên đường tròn bằng nhau trên $U$ và trên $V$.
2. Những cấu xạ nào trong một phạm trù dg cho các cấu xạ trong $H^0(\mathcal{C})$?
3. Vì sao @ex:tdrf-gluing không mâu thuẫn với việc dán các bó?
:::
