---
title: "Tóm tắt"
source: content/N4-ordinary-differential-equations/12-poincare-bendixson/summary.md
source_hash: "f5462069"
translator: agent
reviewed_by: ""
---

- Một quỹ đạo tuần hoàn là quỹ đạo của một nghiệm tuần hoàn không hằng (@def:pbt-periodic-orbit). Một chu trình giới hạn là một quỹ đạo tuần hoàn không có quỹ đạo tuần hoàn nào khác ở gần, và nó có thể hút hoặc đẩy (@def:pbt-limit-cycle). Hệ tuyến tính không có chu trình giới hạn nào. Hệ @eq:pbt-polar có đường tròn đơn vị là một chu trình giới hạn hút (@ex:pbt-polar), và phương trình van der Pol @eq:pbt-van-der-pol có một chu trình giới hạn gần đường tròn bán kính $2$ (@fig:pbt-opening).
- Tập giới hạn $\omega$ của một nghiệm là tập các điểm mà nghiệm quay lại gần vào những thời điểm muộn tùy ý (@def:pbt-omega-limit, @eq:pbt-omega-intersection). Với một nghiệm nằm trong một tập compact, tập này khác rỗng, compact, liên thông và bất biến, và nghiệm tiến tới nó (@thm:pbt-limit-set). Trong mặt phẳng, nó có thể là một điểm, một chu trình, hoặc một chu trình của các điểm yên ngựa (@fig:pbt-omega).
- Một đoạn cắt ngang là một đoạn mà trường cắt qua, tất cả theo cùng một chiều (@def:pbt-transversal). Ở gần nó, dòng là một hộp dòng (@lem:pbt-flow-box). Theo định lý đường cong Jordan, các lần cắt liên tiếp của một nghiệm trên đoạn đó là đơn điệu (@thm:pbt-monotone), nên một tập giới hạn hoặc một quỹ đạo tuần hoàn gặp đoạn đó nhiều nhất một lần (@prop:pbt-one-crossing).
- Định lý Poincaré-Bendixson: nếu một nghiệm ở lại trong một tập compact và tập giới hạn $\omega$ của nó không chứa điểm cân bằng nào thì tập giới hạn này là một quỹ đạo tuần hoàn (@thm:pbt-poincare-bendixson). Khi có hữu hạn điểm cân bằng, một tập giới hạn là một điểm cân bằng, một quỹ đạo tuần hoàn, hoặc các điểm cân bằng được nối với nhau bởi các quỹ đạo (@cor:pbt-general).
- Một miền bẫy là một tập compact mà dòng không rời khỏi (@def:pbt-trapping); chỉ cần kiểm tra trên biên của nó (@lem:pbt-boundary). Một miền bẫy mà mọi điểm cân bằng của nó đều đẩy thì chứa một quỹ đạo tuần hoàn (@thm:pbt-trapping). Điều này cho các chu trình của một hình vành khăn (@ex:pbt-annulus), của mô hình đường phân của Sel'kov (@ex:pbt-glycolysis) và, cùng với các ước lượng năng lượng trong mặt phẳng Liénard, của phương trình van der Pol với mọi $\mu > 0$ (@prop:pbt-van-der-pol).
- Ánh xạ Poincaré của một quỹ đạo tuần hoàn đưa một điểm của một đoạn cắt ngang tới lần cắt tiếp theo của nó (@def:pbt-poincare-map). Đạo hàm của ánh xạ tại quỹ đạo là hàm mũ của tích phân divergence dọc theo quỹ đạo (@thm:pbt-cycle-stability, @eq:pbt-multiplier), và chu trình hút khi đạo hàm này nhỏ hơn $1$. Định lý Liénard cho một chu trình hút duy nhất với một lớp phương trình chứa phương trình van der Pol (@prop:pbt-lienard). @alg:pbt-poincare-map tính ánh xạ và điểm bất động của nó.
- Khi $\mu$ lớn, chu trình van der Pol là một dao động hồi phục, với các pha chậm dọc theo đường bậc ba và các bước nhảy nhanh, và có chu kỳ gần với $(3 - 2\ln 2)\mu$ (@fig:pbt-relaxation).
- Định lý không còn đúng trên mặt xuyến, nơi một quỹ đạo có thể trù mật, và trong ba chiều, nơi các nghiệm bị chặn có thể hỗn loạn, như với hệ Lorenz (@sec:pbt-next).
