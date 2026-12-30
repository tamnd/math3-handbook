---
title: "Vành nguyên tố và vành nửa nguyên tố"
source: content/A18-noncommutative-rings/03-prime-semiprime-rings/index.md
source_hash: "30bc38c4"
translator: agent
reviewed_by: ""
---

Trong một vành giao hoán, ta kiểm tra một iđêan nguyên tố bằng các phần tử: $ab \in P$ buộc $a \in P$ hoặc $b \in P$. Trong một vành ma trận, phép thử này không đúng với iđêan $0$, dù tích của hai iđêan khác không không bao giờ bằng $0$. Vì vậy, ta kiểm tra một iđêan nguyên tố của một vành không giao hoán bằng các iđêan, hoặc bằng các tích $arb$ có thừa số ở giữa tự do. Giao của mọi iđêan nguyên tố là căn nguyên tố. Căn này là nil. Trong một vành Noether trái, nó lũy linh và chứa mọi iđêan một phía nil, theo định lý Levitzki. Với các vành Artin trái, nó là căn Jacobson của A6. @fig:prsr-opening cho thấy hai sự kiện đầu tiên trong $M_2(\mathbb{Z})$.

::: figure fig:prsr-opening {fig=a18-prsr-opening width=0.9}
Bên trái: các ma trận đơn vị cơ sở $E_{11}$ và $E_{22}$ có tích bằng $0$, nhưng $E_{11} E_{12} E_{22} = E_{12}$. Bên phải: các iđêan của $M_2(\mathbb{Z})$ nhân với nhau như các iđêan của $\mathbb{Z}$, chẳng hạn $M_2(2\mathbb{Z}) \, M_2(3\mathbb{Z}) = M_2(6\mathbb{Z})$. Tích của các iđêan khác không không bao giờ bằng $0$.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- kiểm tra một iđêan có nguyên tố hay không bằng các iđêan hoặc bằng dạng phần tử $aRb \subseteq P$, và tìm các iđêan nguyên tố của các vành ma trận và của các vành tam giác;
- dùng các m-hệ (m-system) để mô tả căn nguyên tố, và quyết định một vành có nửa nguyên tố hay không;
- chứng minh rằng một vành Noether trái chỉ có hữu hạn iđêan nguyên tố tối tiểu và có căn nguyên tố lũy linh;
- chứng minh định lý Levitzki bằng bổ đề Utumi;
- so sánh căn nguyên tố, căn nil trên và căn Jacobson, và đưa ra các vành trong đó chúng khác nhau;
- tính căn nguyên tố của $M_n(R)$ và của $R[t]$ từ căn nguyên tố của $R$.

## Kiến thức cần có

Bạn cần [[ideal|iđêan]], [[quotient-ring|vành thương]] và [[prime-ideal|iđêan nguyên tố]] của các vành giao hoán từ A4 (@def:rquo-prime-ideal, @thm:rquo-correspondence), và các điều kiện dây chuyền (@thm:noeth-equivalent, @prop:noeth-fg-module). Từ A2, bạn cần [[zorns-lemma|bổ đề Zorn]] (@thm:fld-zorn). Từ A6, bạn cần các iđêan của vành ma trận (@prop:artw-matrix-ideals), cùng với [[nil-ideal|iđêan nil]] và [[nilpotent-ideal|iđêan lũy linh]] (@def:jrad-nil-ideal). Bạn cũng cần [[jacobson-radical|căn Jacobson]] (@prop:jrad-nil-in-radical, @thm:jrad-artinian-nilpotent, @thm:jrad-semisimple-quotient) và [[opposite-ring|vành đối]] (@def:lmod-opposite-ring). Từ Chương 1, bạn cần quy ước về các điều kiện dây chuyền bên trái và bên phải (@sec:weya-noetherian).
