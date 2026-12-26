---
title: Hai định lý vượt ra ngoài cuốn sách này
source: content/A3-groups/10-solvable-nilpotent/06-solv-outlook.md
source_hash: "912073ed"
translator: agent
reviewed_by: ""
---

Cấp của một nhóm thường quyết định nhóm đó có giải được hay không. Các nhóm cấp $p^n$ là lũy linh, và các nhóm cấp $pq$ và $p^2 q$ là giải được (@cor:solv-pq). Nhóm nhỏ nhất không giải được là $A_5$, có cấp $60 = 2^2 \cdot 3 \cdot 5$, với ba thừa số nguyên tố. Hai định lý giải thích quy luật này. Ta phát biểu chúng cùng với nguồn của chúng, và ta không chứng minh chúng: cả hai chứng minh đều cần lý thuyết biểu diễn nhóm hoặc nhiều hơn thế nữa.

## Một nhóm đơn giải được

Trước hết là một sự kiện nhỏ nối nhóm giải được với nhóm đơn.

::: lemma lem:solv-simple (Nhóm đơn giải được)
Một nhóm đơn giải được là nhóm cyclic cấp nguyên tố.
:::

::: proof
Cho $G$ là đơn và giải được. Nếu $G' = G$, thì $G^{(i)} = G$ với mọi $i$, và $G \neq \{e\}$, trái với @prop:solv-derived-criterion. Vậy $G'$ là một nhóm con chuẩn tắc khác $G$, và tính đơn cho $G' = \{e\}$. Khi đó $G$ là abel, và một nhóm đơn abel là nhóm cyclic cấp nguyên tố (@sec:alt-simplicity).
:::

::: lean lem:solv-simple
:::

Vậy để chỉ ra rằng các nhóm có một cấp nào đó là giải được, bạn cần biết rằng không có nhóm đơn không abel nào có cấp chia hết cấp đó. Theo @prop:solv-composition, một nhóm hữu hạn giải được khi và chỉ khi không nhân tử hợp thành nào của nó là một nhóm đơn không abel.

## Định lý Burnside

::: theorem thm:solv-burnside (Định lý Burnside)
Cho $p$ và $q$ là các số nguyên tố, và cho $G$ là một nhóm cấp $p^a q^b$. Khi đó $G$ giải được.
:::

Burnside chứng minh định lý này năm 1904 [@burnside1904] bằng các đặc trưng của biểu diễn nhóm. Tập A8 phát triển các đặc trưng này và chứng minh định lý. Nói chung các nhóm cấp $p^a q^b$ không có một nhóm con chuẩn tắc hiển nhiên nào, và các phép đếm Sylow của Chương 5 không đủ. Cùng với @lem:solv-simple và @thm:solv-closure, định lý nói rằng cấp của một nhóm đơn hữu hạn không abel có ít nhất ba thừa số nguyên tố phân biệt. Cấp 60 của $A_5$ có ba thừa số nguyên tố 2, 3 và 5.

## Định lý Feit-Thompson

::: theorem thm:solv-feit-thompson (Định lý Feit-Thompson)
Mọi nhóm hữu hạn cấp lẻ đều giải được.
:::

Feit và Thompson chứng minh định lý này năm 1963 [@feitthompson1963]. Bài báo của họ dài 255 trang. Cùng với @lem:solv-simple, định lý nói rằng mọi nhóm đơn hữu hạn không abel đều có cấp chẵn, và do đó chứa một phần tử cấp 2. Burnside đã phỏng đoán điều này. Sự phân loại các nhóm đơn hữu hạn (@sec:jh-simple) nghiên cứu một nhóm đơn qua các tâm hóa tử của các phần tử cấp 2 của nó, và định lý bảo đảm rằng các phần tử như vậy tồn tại.

Hai định lý cho một phép thử nhanh với nhiều cấp. Một nhóm cấp $3^4 \cdot 5^3$ giải được theo định lý nào cũng được. Một nhóm cấp $3 \cdot 5 \cdot 7 \cdot 11$ giải được theo định lý Feit-Thompson. Một nhóm cấp $2^{10} \cdot 3^5$ giải được theo định lý Burnside. Với các cấp nhỏ hơn 60, các bài tập (@exr:solv-below-sixty) hoàn tất việc đếm bằng các định lý Sylow.

::: check chk:solv-outlook
1. Theo hai định lý, những cấp nào trong các cấp 100, 105, 120 và 225 buộc nhóm phải giải được?
2. Hãy chỉ ra rằng một nhóm đơn không abel có cấp nhỏ hơn 200 có cấp chia hết cho 2 và cho hai số nguyên tố khác.
3. Vì sao một nhóm đơn cấp 60 không mâu thuẫn với định lý nào trong hai định lý?
:::
