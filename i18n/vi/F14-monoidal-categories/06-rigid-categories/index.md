---
title: Phạm trù đóng, cứng và pivotal
source: content/F14-monoidal-categories/06-rigid-categories/index.md
source_hash: "8bcce483"
translator: agent
reviewed_by: ""
---

Hãy lấy một sợi của một biểu đồ dây, uốn nó xuống rồi uốn lên lại, và kéo hai đầu của nó. Nếu sợi ấy là một không gian vectơ hữu hạn chiều thì nó trở nên thẳng. Chỉ một thao tác này đã chứa công thức $v = \sum_i e^i(v) \, e_i$, chuyển vị của một ma trận, vết và việc chuyển một trạng thái lượng tử. Với những vật nào của một phạm trù monoidal thì một sợi có thể uốn cong?

::: figure fig:rgpv-zigzag {fig=f14-rgpv-zigzag width=0.95}
Hai đẳng thức zigzag cho một vật $X$ và vật đối ngẫu trái $X^*$ của nó. Một chỗ quay ở phía trên là $\operatorname{coev} \colon I \to X \otimes X^*$, và một chỗ quay ở phía dưới là $\operatorname{ev} \colon X^* \otimes X \to I$. Bên trái: sợi của $X$ được kéo thẳng. Bên phải: điều tương tự cho sợi của $X^*$.
:::

Một vật có một cặp chỗ quay như vậy thì có một *vật đối ngẫu*. Trong các không gian vectơ, đó là các không gian hữu hạn chiều; trong các môđun, đó là các môđun xạ ảnh hữu hạn sinh; và trong các hàm tử, đó là các hàm tử liên hợp. Nếu mỗi vật đều có đối ngẫu thì phạm trù là *cứng*, và tích tensor là khớp theo mỗi biến.

Một vòng khép kín cần thêm một lựa chọn nữa. Một sợi quay hai lần theo cùng một chiều mang vật đối ngẫu kép $X^{**}$, và để khép kín nó, ta phải đồng nhất $X^{**}$ với $X$. Một lựa chọn như vậy cho ta các vết và các số chiều. Trong mục cuối, chỉ còn lại các sợi uốn cong. Chúng lập thành một đại số, và đại số này chứa các biểu diễn của các nhóm bện.

## Mục tiêu

Sau chương này, bạn có thể:

- tìm vật đối ngẫu của một vật, hoặc chứng minh rằng vật đó không có đối ngẫu;
- uốn cong và kéo thẳng các sợi trong một phép tính, và tính đối tác (mate) của một cấu xạ;
- chứng minh rằng một phép biến đổi tự nhiên monoidal là khả nghịch trên mỗi vật có đối ngẫu;
- chứng minh tính khớp của tích tensor, và chứng minh rằng vật đơn vị là vật đơn;
- nhận ra một phạm trù abel có một vật sinh xạ ảnh như một phạm trù các môđun;
- giải thích phép viễn tải một trạng thái lượng tử bằng một đẳng thức zigzag;
- tính các vết và các số chiều, có dấu và với các đặc trưng;
- viết các cặp ghép phẳng thành các từ dạng chuẩn, và kiểm tra quan hệ bện cho chúng.

## Kiến thức cần có

Bạn cần các biểu đồ dây (@thm:strd-value), các hàm tử monoidal và các phép biến đổi giữa chúng (@def:mnct-monoidal-transformation), và các phép bện của Chương 5 (@eq:brcr-hexagons). Từ F6 ta dùng [[adjunction|các cặp liên hợp]] (@thm:adj-unit-counit), [[closed-monoidal-category|phạm trù monoidal đóng]] (@def:mcc-closed) và [[abelian-category|phạm trù abel]] (@def:abc-abelian). Từ A6 ta dùng [[projective-module|môđun xạ ảnh]] (@thm:proj-equivalent). Mục cuối đếm bằng các số Catalan (@def:catalan-number).
