---
title: Đổi chỗ hai lần
source: content/F14-monoidal-categories/05-braided-categories/01-brcr-opening.md
source_hash: "a14f952c"
translator: agent
reviewed_by: ""
---

Ba người đứng thành một hàng, $A$, $B$ và $C$, và họ muốn đứng theo thứ tự $C$, $B$, $A$. Trong mỗi bước, hai người đứng cạnh nhau đổi chỗ cho nhau. Một cách là đổi chỗ hai người đầu, rồi hai người cuối, rồi lại hai người đầu. Một cách khác bắt đầu với hai người cuối. Hai cách có cho cùng một kết quả không?

## Vectơ

Với các không gian vectơ, câu trả lời là có. Đặt $\sigma(v \otimes w) = w \otimes v$. Nếu bắt đầu ở bên trái, $u \otimes v \otimes w$ đi tới $v \otimes u \otimes w$, tới $v \otimes w \otimes u$ rồi tới $w \otimes v \otimes u$. Nếu bắt đầu ở bên phải, ta đi qua $u \otimes w \otimes v$ và $w \otimes u \otimes v$ tới cùng vectơ $w \otimes v \otimes u$. Vậy hai ánh xạ là một. Ta cũng có $\sigma \circ \sigma = 1$. Vậy với các phép đổi chỗ này, một ánh xạ chỉ phụ thuộc vào thứ tự cuối cùng của các nhân tử.

Bây giờ giả sử các vectơ có bậc 0 hoặc 1, và ta dùng quy tắc dấu $\sigma(v \otimes w) = (-1)^{\lvert v \rvert \lvert w \rvert} \, w \otimes v$ (@prop:mcc-graded-symmetric). Trong cả hai cách, mỗi cặp vectơ đổi thứ tự đúng một lần. Vậy cả hai cách cho dấu $(-1)^{\lvert u \rvert \lvert v \rvert + \lvert u \rvert \lvert w \rvert + \lvert v \rvert \lvert w \rvert}$. Chúng lại cho cùng kết quả, và ta lại có $\sigma \circ \sigma = 1$.

## Sợi dây

Bây giờ $A$, $B$ và $C$ cầm các sợi dây được buộc vào trần nhà, và mọi bước được làm theo cùng một cách: người đến từ bên trái đi qua phía trước. Trong cả hai cách, mỗi cặp giao nhau một lần. Sợi dây của $A$ luôn nằm phía trước hai sợi kia, và sợi dây của $B$ nằm phía trước sợi dây của $C$. Vậy các sợi dây nằm trong ba lớp, và ta có thể đẩy hình này thành hình kia. Hai cách cho cùng kết quả. @fig:brcr-yang-baxter trong mục sau cho thấy cả hai hình.

Nhưng theo @fig:brcr-double-swap, một phép đổi chỗ làm hai lần không phải là phép đồng nhất. Vậy bây giờ kết quả không chỉ phụ thuộc vào thứ tự cuối cùng. Và nếu trong một số bước, người đến từ bên trái đi qua phía sau, thì hai cách có thể khác nhau. Trong @ex:brcr-reverse ta chứng minh điều này cho một cặp hình.

Vậy ta có ba câu hỏi.

1. Những phép đổi chỗ $\sigma_{A, B} \colon A \otimes B \to B \otimes A$ nào thỏa hai lục giác của F6? @sec:brcr-braidings tìm chúng trên các không gian phân bậc.
2. Với các hình có chỗ giao cắt, khi nào hai hình là như nhau? @sec:brcr-braid-group và @sec:brcr-symmetric-group trả lời câu hỏi này bằng một nhóm cho các sợi dây và một nhóm cho các phép đổi chỗ.
3. Hai lục giác đã đủ chưa? Đó là định lý nhất quán trong @sec:brcr-coherence.

Ba mục cuối dùng các câu trả lời này.

## Cách đọc một hình

Ta cố định các quy tắc ở đây, vì các sách quy ước khác nhau.

- Một hình được đọc từ trên xuống dưới, như trong Chương 3. Vậy trong $g \circ f$, phần $f$ ở trên cùng.
- Trong hình của phép bện $\sigma_{A, B} \colon A \otimes B \to B \otimes A$, sợi của $A$ đi từ góc trên bên trái xuống góc dưới bên phải, và nó nằm *trên* sợi của $B$. Sợi nằm dưới được vẽ với một khoảng hở.
- Trong hình của $\sigma_{A, B}^{-1} \colon B \otimes A \to A \otimes B$, sợi đi từ góc trên bên trái nằm *dưới* sợi kia.

::: check chk:brcr-opening
1. Trong một hình của $\sigma_{B, A} \circ \sigma_{A, B}$, sợi nào nằm phía trước ở chỗ giao cắt trên, và sợi nào ở chỗ giao cắt dưới?
2. Bốn vectơ bậc 1 được xếp lại theo thứ tự ngược bằng quy tắc dấu. Bạn nhận được dấu nào?
3. Cần ít nhất bao nhiêu phép đổi chỗ của hai người đứng cạnh nhau để đảo ngược một hàng bốn người?
:::
