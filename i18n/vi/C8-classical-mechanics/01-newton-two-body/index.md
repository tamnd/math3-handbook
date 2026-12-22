---
title: "Các phương trình Newton và bài toán hai vật"
source: content/C8-classical-mechanics/01-newton-two-body/index.md
source_hash: "0dac769f"
translator: agent
reviewed_by: ""
---

Vì sao các hành tinh chuyển động trên các đường elip với mặt trời ở một tiêu điểm? Hãy cho một vật xuất phát ở khoảng cách $1$ từ một tâm hút nó với lực $1/r^2$, và đẩy nó theo phương ngang với tốc độ $1.2$. Một máy tính theo dõi chuyển động từng bước, và các bước rơi trên một đường elip, như trong @fig:nwtn-opening. Chương này chứng minh rằng chúng buộc phải như vậy.

::: figure fig:nwtn-opening {fig=c8-nwtn-opening width=0.8}
Quỹ đạo xuyên suốt của chương. Một khối lượng đơn vị xuất phát tại $\mathbf{x}_0 = (1, 0)$ với vận tốc $\mathbf{v}_0 = (0, 1.2)$ trong trường $-\mathbf{x}/\lvert \mathbf{x} \rvert^3$. Các chấm là các bước của phương pháp Runge-Kutta. Đường cong là đường elip $r = 1.44/(1 + 0.44 \cos\theta)$ với tiêu điểm $F$ tại tâm. Các chấm nằm trên nó với sai số $10^{-6}$.
:::

Các phương trình Newton là một hệ phương trình vi phân cấp hai, và N4 cho một chuyển động duy nhất với mỗi trạng thái ban đầu. Trong một trường xuyên tâm, mômen động lượng giữ chuyển động trong một mặt phẳng, và năng lượng rút gọn nó về một bậc tự do. Hai vật chuyển động như một vật quanh một tâm cố định. Với lực $1/r^2$, vectơ Runge-Lenz cho quỹ đạo mà không cần phép tích phân nào.

## Mục tiêu

Sau chương này, bạn có thể:

- mô tả các hệ quy chiếu quán tính và nhóm Galileo, và nói tính bất biến Galileo buộc định luật của lực phải thế nào;
- viết các phương trình Newton cho một hệ điểm, và chứng minh sự bảo toàn động lượng, mômen động lượng và năng lượng toàn phần;
- tìm chu kỳ của một chuyển động có một bậc tự do, chẳng hạn của con lắc;
- rút gọn một chuyển động trong một trường xuyên tâm về mặt phẳng và về một bậc tự do bằng thế năng hiệu dụng;
- rút gọn bài toán hai vật về một bài toán xuyên tâm bằng khối lượng rút gọn;
- giải bài toán Kepler bằng phương trình Binet và bằng vectơ Runge-Lenz, và chứng minh ba định luật Kepler;
- tính các yếu tố của một quỹ đạo từ một vị trí và một vận tốc, và tính vị trí tại một thời điểm cho trước từ phương trình Kepler.

## Kiến thức cần có

Từ N4 bạn cần định lý Picard-Lindelöf (@thm:exu-picard-lindelof), dòng của một hệ ôtônôm (@def:exu-flow) và các [[first-integral|tích phân đầu]] (@def:exu-first-integral). Bạn cũng cần phương pháp ở @alg:foe-rk4. Từ N4, Chương 11, bạn cần các hệ bảo toàn trong mặt phẳng (@def:phpl-conservative), tích phân năng lượng (@thm:phpl-energy) và chu kỳ của một quỹ đạo đóng (@prop:phpl-period). Từ N2 bạn cần [[centre-of-mass|khối tâm]] (@def:centre-of-mass) và các [[conservative-field|trường bảo toàn]] (@def:conservative-field, @thm:conservative-iff-path-independent). Từ A1 bạn cần [[cross-product|tích có hướng]] và các quy tắc của nó (@def:cross-product, @prop:cross-rules). Từ S24 bạn cần [[eccentricity|tâm sai]] và phương trình cực của một đường conic (@thm:fdx-eccentricity, @thm:plr-conic).
