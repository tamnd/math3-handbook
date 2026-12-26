---
title: "Điều kiện xích và sự bảo toàn các bản số"
source: content/F9-forcing/07-chain-conditions/index.md
source_hash: "acd93dd9"
translator: agent
reviewed_by: ""
---

Forcing có thể phá hủy các bản số. Trong một mở rộng $M[G]$ có thể có một hàm mới từ $\omega$ lên $\omega_1^M$, và khi đó $\omega_1$ cũ là một số thứ tự đếm được. Trong Chương 6, điều kiện xích đếm được đã ngăn việc này. Điều kiện đó dùng được cho poset của Cohen, nhưng nhiều poset khác không thỏa mãn nó. Chương này tìm hiểu xem trong trường hợp tổng quát, những bản số nào vẫn là bản số.

Có hai phương pháp. Phương pháp thứ nhất đếm các phản xích. Nếu mọi phản xích có lực lượng nhỏ hơn $\theta$, thì các bản số từ $\theta$ trở lên được an toàn. Phương pháp thứ hai lấy các cận dưới của các dãy giảm. Nếu mọi dãy ngắn hơn $\kappa$ có cận dưới, thì các bản số không vượt quá $\kappa$ được an toàn. Giữa $\kappa$ và $\theta$ có thể có một khoảng trống, và đôi khi ta muốn có khoảng trống đó.

@fig:pcar-opening cho thấy một poset phá hủy $\omega_1$, và một poset giữ nguyên nó.

::: figure fig:pcar-opening {fig=f9-pcar-opening width=0.95}
Hai poset và số thứ tự $\omega_1^M$. Bên trái: các điều kiện hữu hạn từ $\omega$ đến $\omega_1$ cho một hàm có các giá trị đồng cuối trong $\omega_1^M$, nên $\omega_1^M$ trở thành đếm được. Bên phải: các điều kiện đếm được từ $\omega_1$ đến $2$ điền đầy đoạn dưới $\omega_1^M$ bằng các số không và số một, và $\omega_1^M$ vẫn là một bản số.
:::

Mục 7.1 so sánh hai poset tác động đến $\omega_1$ theo hai cách khác nhau. Mục 7.2 trình bày điều kiện $\theta$-xích, và Mục 7.3 chứng minh điều kiện này cho các poset gồm các hàm bộ phận bằng một bổ đề hệ Δ tổng quát. Mục 7.4 trình bày các poset đóng và các poset phân phối, và thêm nhiều tập con vào một bản số. Mục 7.5 cưỡng bức với hai poset cùng một lúc. Mục 7.6 dùng một cây Suslin để chỉ ra rằng một tích có thể mất điều kiện xích đếm được. Mục 7.7 cố ý loại bỏ các bản số, với phép sụp Lévy là ví dụ chính. Mục 7.8 đưa ra một lý do chung cho việc $\omega_1$ vẫn là bản số trong mọi trường hợp này: poset là thích đáng. Trong Mục 7.9, một chương trình tìm các hệ Δ và lập một bảng các bản số bị mất.

## Mục tiêu

Sau chương này bạn có thể:

- tìm một chặn trên cho các phản xích của một poset, và nói chặn này bảo vệ những bản số nào;
- chứng minh bổ đề hệ Δ cho các tập có lực lượng nhỏ hơn $\kappa$, và kiểm tra các giả thiết của bổ đề khi có GCH và khi không có GCH;
- xác định xem một poset có là $\kappa$-đóng hay không, và nói poset đó không thể thêm những hàm mới nào;
- đưa ra một mô hình mà trong đó $2^{\aleph_0} = \aleph_1$ và $2^{\aleph_1} = \aleph_3$;
- tách một bộ lọc generic trên một tích thành hai bước;
- tìm các bản số của $M[G]$ cho một phép sụp, và biến một bản số không đạt tới được thành $\omega_2$;
- dùng một mô hình con sơ cấp đếm được và một điều kiện chủ để chỉ ra rằng $\omega_1$ và các tập dừng của nó được bảo toàn.

## Kiến thức cần có

Bạn cần các Chương 4 đến 6: các poset và các bộ lọc generic (@def:fpos-generic), các định lý về quan hệ cưỡng bức (@thm:fnam-truth, @thm:fnam-definability), các tên đẹp (@def:fnam-nice-name) và ccc (@def:cnch-ccc). Từ Chương 3, bạn cần các cây Suslin (@thm:gchl-suslin-tree), và từ Chương 1, bạn cần các mô hình con sơ cấp đếm được (@prop:absm-submodels). Từ F3, bạn cần độ đồng cuối (@def:cof-regular), các lũy thừa của các bản số khi có GCH (@prop:cof-gch-powers), các tập dừng (@def:club-stationary) và bổ đề Fodor (@thm:club-fodor).
