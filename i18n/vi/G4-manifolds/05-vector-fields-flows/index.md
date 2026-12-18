---
title: Trường vectơ và dòng
source: content/G4-manifolds/05-vector-fields-flows/index.md
source_hash: "95c09794"
translator: agent
reviewed_by: ""
---

Hãy quay một quả địa cầu quanh trục của nó với tốc độ không đổi. Mỗi điểm của mặt cầu chuyển động dọc theo vĩ tuyến của nó, và tại mỗi thời điểm nó có một vận tốc, là một vectơ tiếp xúc tại điểm đó. Các vận tốc này tạo thành một trường vectơ trên $S^2$: một vectơ tiếp xúc tại mỗi điểm, thay đổi một cách trơn, như trong hình (a) của @fig:vff-opening. Ngược lại, trường cho mỗi điểm biết bước tiếp theo nó đi về đâu. Đi theo các mũi tên trong khoảng thời gian $t$ sẽ dời toàn bộ mặt cầu bằng một ánh xạ $\theta_t$, ở đây là phép quay một góc $t$.

::: figure fig:vff-opening {fig=g4-vff-opening width=1.0}
(a) Trường $(-y, x, 0)$ trên $S^2$, có các mũi tên làm quay mặt cầu quanh trục của nó. Chúng dài ở xích đạo và triệt tiêu tại hai cực. (b) Một trường trên mặt xuyến không đổi theo các góc, $\partial/\partial u + \frac{1}{2} \partial/\partial v$. Nó không có không điểm nào. (c) Mặt xuyến được cắt ra thành một hình vuông, với trường có hệ số góc $\sqrt{2}$ và một đường cong tích phân của nó, đường cong này không bao giờ khép lại.
:::

Chương này làm điều tương tự trên mọi đa tạp trơn. Một trường vectơ là một cách chọn trơn một vectơ tiếp xúc tại mỗi điểm, tức là một lát cắt của phân thớ tiếp xúc ở Chương 2. Trong mỗi bản đồ, các đường cong tích phân của nó là nghiệm của một hệ phương trình vi phân, nên chúng tồn tại và duy nhất theo các định lý của N1 và N3. Gộp lại, chúng tạo thành dòng của trường, một họ các vi phôi $\theta_t$ với $\theta_s \circ \theta_t = \theta_{s + t}$. Trên một đa tạp compact, dòng xác định với mọi thời điểm. Trên mặt xuyến, dòng của một trường hằng có thể quấn trù mật, còn trên đường thẳng, trường $x^2 \, \partial/\partial x$ ném các điểm của nó ra vô cùng trong thời gian hữu hạn.

Hai trường vectơ $X$ và $Y$ có một móc Lie $[X, Y]$, là một trường thứ ba. Nó đo mức độ mà các dòng của $X$ và $Y$ không giao hoán. Đi theo $X$, rồi theo $Y$, rồi lùi lại theo $X$ và lùi lại theo $Y$, mỗi lần trong khoảng thời gian $t$, và bạn trượt khỏi điểm xuất phát một khoảng xấp xỉ $t^2 [X, Y]$. Trên $S^2$, các phép quay quanh ba trục cho các trường mà móc Lie của chúng tuân theo tích có hướng của $\mathbb{R}^3$. Chương kết thúc với định lý hộp dòng: gần một điểm mà tại đó trường khác không, có một bản đồ biến nó thành trường hằng $\partial/\partial x^1$.

## Mục tiêu

Sau chương này, bạn có thể:

- định nghĩa trường vectơ trơn trên một đa tạp, và cho các trường không triệt tiêu tại điểm nào trên $S^1$, $T^2$ và mọi mặt cầu lẻ chiều;
- xem một trường vectơ như một phép lấy đạo hàm của $C^\infty(M)$;
- tìm các đường cong tích phân và dòng của một trường, và chứng minh sự tồn tại, tính duy nhất và tính trơn của chúng từ các định lý về phương trình vi phân;
- quyết định xem một trường có đầy đủ không, và chứng minh rằng mọi trường trên một đa tạp compact đều đầy đủ;
- đẩy tiến các trường bằng vi phôi, và dùng các trường vectơ liên hệ để chuyển dòng giữa các đa tạp;
- tính móc Lie trong tọa độ, và dùng chúng để kiểm tra xem hai dòng có giao hoán không;
- nắn thẳng một trường gần một điểm chính quy bằng định lý hộp dòng;
- tính một dòng bằng phương pháp Runge-Kutta, và đo độ hở của bốn dòng bằng một chương trình.

## Kiến thức cần có

Từ Chương 2, bạn cần ánh xạ trơn và vi phôi (@def:tgt-smooth-map, @def:tgt-diffeomorphism), đạo hàm tại một điểm và không gian tiếp xúc (@def:tgt-derivation, @def:tgt-tangent-space), vi phân và quy tắc dây chuyền (@def:tgt-differential, @thm:tgt-chain-rule), vận tốc của đường cong (@def:tgt-velocity) và phân thớ tiếp xúc (@def:tgt-tangent-bundle). Bạn cũng cần định lý hàm ngược (@thm:tgt-inverse-function). Từ Chương 3, bạn cần đa tạp con nhúng (@def:sie-embedded-submanifold) và đường thẳng trù mật trên mặt xuyến (@prop:sie-dense-line). Từ N1, bạn cần [[initial-value-problem|bài toán giá trị ban đầu]] (@def:solution-ivp). Từ N3, bạn cần sự tồn tại của nghiệm địa phương (@thm:cmap-picard-local), định lý toàn cục cho [[lipschitz-map|ánh xạ Lipschitz]] (@thm:cmap-picard-lindelof) và sự phụ thuộc vào giá trị ban đầu (@thm:cmap-dependence). Từ N2, bạn cần [[vector-field|trường vectơ]] trong $\mathbb{R}^n$ và [[flow-line|đường dòng]] của chúng (@def:vector-field, @def:flow-line). Từ A1, bạn cần [[cross-product|tích có hướng]] (@def:cross-product).
