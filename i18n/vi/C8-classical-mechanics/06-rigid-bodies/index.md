---
title: "Vật rắn"
source: content/C8-classical-mechanics/06-rigid-bodies/index.md
source_hash: "58cea503"
translator: agent
reviewed_by: ""
---

Giữ một cuốn sách đóng lại bằng một sợi dây chun rồi ném nó sao cho nó quay quanh một trong ba trục của nó. Quanh trục dài nhất nó quay êm, và quanh trục xuyên qua hai bìa nó cũng vậy. Quanh trục thứ ba thì không: cuốn sách lật trong không trung, như trong @fig:rigb-opening. Bạn không thể ngăn điều này bằng một cú ném cẩn thận hơn. Vì sao?

::: figure fig:rigb-opening {fig=c8-rigb-opening width=1.0}
Một chiếc hộp được ném quanh trục giữa của nó (mũi tên), tại bốn thời điểm. Mũi tên được gắn cố định trong hộp và lúc xuất phát ở gần hướng thẳng đứng của mômen động lượng. Sau thời gian $T_f$ giữa hai lần lật nó chỉ xuống dưới, mặc dù không lực nào lật chiếc hộp.
:::

Các vị trí của một vật quay quanh một điểm cố định lập thành nhóm $SO(3)$. Một chuyển động là một đường cong trong nhóm này, và vận tốc của nó là một vectơ, gọi là vận tốc góc. Vật có thể đo vectơ này, và một người quan sát trong không gian cũng vậy, và họ tìm ra hai câu trả lời khác nhau. Trong hệ quy chiếu của vật, chuyển động tự do tuân theo ba phương trình do Euler tìm ra. Chúng có hai hằng số, và hai hằng số này trả lời câu hỏi về cuốn sách. Khi có trọng lực, vật trở thành một con quay. Khi đó các đối xứng của Chương 5 cho đủ hằng số với con quay đối xứng, và chúng cho biết nó phải quay nhanh đến mức nào để đứng thẳng.

## Mục tiêu

Sau chương này, bạn có thể:

- mô tả vị trí của một vật rắn bằng một phép quay, và bằng các góc Euler ở nơi chúng dùng được;
- chuyển qua lại giữa vận tốc góc trong vật và trong không gian;
- tính một tensor quán tính, và chuyển nó sang một điểm cố định khác;
- suy ra các phương trình Euler và dùng hai tích phân của chúng;
- quyết định những phép quay nào của một vật tự do là ổn định, và tính thời gian giữa hai lần lật;
- rút gọn con quay đối xứng về một bậc tự do, và tìm tốc độ mà ở đó nó đứng thẳng;
- tính một phép quay sao cho kết quả vẫn là một phép quay.

## Kiến thức cần có

Từ G4 bạn cần [[lie-group|các nhóm Lie]]: đa tạp $SO(3)$ (@thm:smf-so3), đại số Lie của nó dưới dạng tích có hướng (@prop:lgp-so3-cross), công thức Rodrigues (@prop:lgp-rodrigues) và các quaternion đơn vị (@thm:lgp-su2-so3). Từ A1 bạn cần [[principal-axes|các trục chính]] (@cor:principal-axes). Từ N2 bạn cần [[moment-of-inertia|mômen quán tính]] (@def:moment-of-inertia) và [[centre-of-mass|khối tâm]] (@def:centre-of-mass). Từ N4 bạn cần tính ổn định (@def:lyap-stable), các định lý của Lyapunov và Chetaev (@thm:lyap-stability, @thm:lyap-chetaev) và chuyển động trong một giếng thế (@prop:phpl-period). Từ tập này bạn cần [[angular-momentum|mômen động lượng]] (@def:nwtn-angular-momentum), [[natural-mechanical-system|các hệ tự nhiên]] (@def:lagm-natural-system) và [[dalembert-principle|nguyên lý d’Alembert]] (@thm:lagm-dalembert). Từ tập này bạn cũng cần định lý Noether (@thm:symn-noether).
