---
title: Tập hyperbolic và móng ngựa Smale
source: content/N10-dynamical-systems/09-horseshoe/index.md
source_hash: "b2590498"
translator: agent
reviewed_by: ""
---

Lấy một hình vuông, kéo nó ra gấp ba lần chiều rộng, ép nó lại còn một phần ba chiều cao, uốn dải dài thành hình một chiếc móng ngựa và đặt nó trở lại ngang qua hình vuông. @fig:hors-opening cho thấy kết quả. Hai chân của móng ngựa cắt hình vuông theo hai dải nằm ngang, và chúng đến từ hai dải thẳng đứng. Một điểm ở lại trong hình vuông trong một bước tới và một bước lùi thì nằm trong một trong bốn ô, nơi một dải thẳng đứng gặp một dải nằm ngang. Đặt tên mỗi ô bằng hai ký hiệu: dải mà điểm đang ở trong đó, và dải mà nó đến từ đó. Lặp lại cách dựng này với nhiều bước hơn, và các điểm ở lại mãi mãi tạo thành một tập Cantor, mỗi điểm được đặt tên bằng một dãy ký hiệu vô hạn theo cả hai chiều.

::: figure fig:hors-opening {fig=n10-hors-opening panels=2 width=1.0}
Ánh xạ móng ngựa của @def:hors-horseshoe. (a) Hình vuông đơn vị $S$ với các dải thẳng đứng $V_0$ và $V_1$ và dải giữa nằm giữa chúng. (b) Ảnh $f(S)$: các dải nằm ngang $H_0 = f(V_0)$ và $H_1 = f(V_1)$ nằm trong $S$, và chỗ uốn, ảnh của dải giữa, nằm ở ngoài. Bốn ô $V_i \cap H_j$ chứa các điểm ở lại trong $S$ trong một bước tới và một bước lùi. Một ô được ghi nhãn $s_{-1} s_0$, với $s_{-1} = j$ và $s_0 = i$.
:::

Smale đưa ra ánh xạ này và chứng minh rằng nó là phép dịch hai phía của Chương 8 dưới một dạng khác [@smale1965]. Ánh xạ này khả nghịch và được cho bằng một hình vẽ đơn giản. Thế nhưng nó có một quỹ đạo tuần hoàn với mọi chu kỳ, một quỹ đạo trù mật, và các quỹ đạo tách xa nhau dù chúng bắt đầu gần nhau tới đâu. Tất cả những điều này còn đúng sau các thay đổi nhỏ của ánh xạ, vì ánh xạ giãn theo một hướng và co theo một hướng khác tại mọi điểm của tập Cantor. Một tập như vậy là một tập hyperbolic, khái niệm mở rộng các điểm bất động hyperbolic của Chương 2 và 3 sang các tập có động lực phức tạp. Cùng chiếc móng ngựa đó xuất hiện trong ánh xạ Hénon với các giá trị lớn của tham số, gần mọi điểm đồng luân hoành của Chương 3, và trong các dòng ba chiều.

## Mục tiêu

Sau chương này bạn có thể:

- dựng ánh xạ móng ngựa của một hình vuông, và mô tả tập bất biến của nó như tích của hai tập Cantor;
- mã hóa các điểm của tập bất biến bằng các dãy hai phía, và chứng minh rằng phép mã hóa là một phép liên hợp với phép dịch hai phía;
- định nghĩa các tập hyperbolic, chứng minh một tập là hyperbolic bằng các nón bất biến, và nhận ra ánh xạ con mèo là một vi phôi Anosov;
- phát biểu các đa tạp ổn định và không ổn định địa phương của một tập hyperbolic, cấu trúc tích địa phương và tính giãn cách của nó;
- chứng minh rằng ánh xạ Hénon có một móng ngựa với $a$ lớn, bằng một ánh xạ co trên các dãy, và rằng móng ngựa còn tồn tại dưới các nhiễu nhỏ;
- tính các quỹ đạo tuần hoàn của móng ngựa Hénon từ mã của chúng, và các ô của tập bất biến của nó bằng số học khoảng;
- giải thích tại sao một điểm đồng luân hoành cho một móng ngựa, và các móng ngựa xuất hiện ở đâu trong các dòng.

## Kiến thức cần có

Từ Chương 2 bạn cần các điểm bất động hyperbolic và các ánh xạ tuyến tính hyperbolic (@def:hgr-hyperbolic-fixed-point, @def:hgr-hyperbolic-linear), chuẩn thích nghi (@thm:hgr-adapted-norm) và ánh xạ Hénon (@ex:hgr-henon). Từ Chương 3 bạn cần các nón (@def:stm-cone), định lý đa tạp không ổn định (@thm:stm-unstable-manifold), các điểm đồng luân và tính hoành (@def:stm-homoclinic-point, @def:stm-transverse, @prop:stm-homoclinic-accumulates) và định lý Melnikov (@thm:stm-melnikov). Từ Chương 4 bạn cần ánh xạ con mèo và các ánh xạ giãn cách (@def:sst-cat-map, @def:sst-expansive, @prop:sst-expansive). Từ Chương 8 bạn cần phép dịch và phép dịch hai phía (@thm:symb-shift, @prop:symb-two-sided). Từ N3 bạn cần tập Cantor (@def:cpt-cantor-set, @thm:cpt-cantor-set) và nguyên lý ánh xạ co (@thm:cmap-banach).
