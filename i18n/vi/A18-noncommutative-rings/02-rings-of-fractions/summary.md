---
title: "Tóm tắt"
source: content/A18-noncommutative-rings/02-rings-of-fractions/summary.md
source_hash: "cf63d4c2"
translator: agent
reviewed_by: ""
---

- Một tập nhân $S$ của một vành $R$ là một tập mẫu số trái nếu $S$ thỏa điều kiện Ore trái, $s' r = r' s$, và thuận nghịch trái (@def:oreq-denominator-set). Khi đó và chỉ khi đó, $R$ có một vành các thương trái $S^{-1} R$, với các phần tử $s^{-1} r$ (@thm:oreq-localization). Vành này có tính chất phổ dụng, và hạt nhân của nó là tập các $r$ có $s r = 0$ với một $s \in S$ nào đó.
- Hữu hạn thương có một mẫu số chung bên trái (@prop:oreq-common-denominator). Thứ tự của các thừa số quan trọng ở mọi bước: $r s^{-1}$ trở thành $s'^{-1} r'$ nhờ điều kiện Ore.
- Cũng các cặp đó cho $S^{-1} M$ với một môđun trái $M$. Các iđêan trái của $S^{-1} R$ đến từ các iđêan trái của $R$, nên $S^{-1} R$ là Noether trái khi $R$ là Noether trái, và $S^{-1}$ là khớp (@prop:oreq-ideals). Điều này cũng đúng khi $S$ chứa ước của không.
- Một miền có một vành chia các thương trái khi và chỉ khi $R a \cap R b \neq 0$ với mọi $a, b$ khác không (@thm:oreq-ore). Mọi miền Noether trái đều có tính chất này (@prop:oreq-noetherian-domain).
- Trong một miền trên một trường, hai phần tử có $R a \cap R b = 0$, hoặc có $a R \cap b R = 0$, sinh ra một đại số tự do (@thm:oreq-jategaonkar).
- Đại số Weyl $A_n(k)$ có một vành chia các thương $D_n(k)$. Tâm của nó là $k$ trong đặc số $0$ (@prop:oreq-weyl-centre). Với một miền là Ore về cả hai phía, thương trái và thương phải cho cùng một vành chia (@prop:oreq-left-right).
- Vành $K[t; \sigma]$ với $K = k(s)$ và $\sigma(s) = s^2$ là Ore trái nhưng không phải là Ore phải (@prop:oreq-one-sided). Các phần tử $t$ và $s t$ sinh ra một đại số tự do, nên $k\langle x, y \rangle$ nằm trong một vành chia, dù nó không phải là Ore (@thm:oreq-free-embeds).
- Malcev tìm ra một miền không nằm trong vành chia nào (@thm:oreq-malcev).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $S^{-1} R$ | vành các thương trái của $R$ đối với một tập mẫu số trái $S$ | @sec:oreq-localization |
| $s^{-1} r$ | thương trái có mẫu số $s \in S$ và tử số $r \in R$ | @sec:oreq-localization |
| $S^{-1} M$ | môđun các thương trái của một $R$-môđun trái $M$ | @sec:oreq-modules |
| $D_n(k)$ | vành chia các thương trái của đại số Weyl $A_n(k)$ | @sec:oreq-weyl-division-ring |
| $K[t; \sigma]$ | các tổng $\sum a_i t^i$ với $a_i \in K$ và $t a = \sigma(a) t$ | @sec:oreq-free-embeds |
