---
title: "Giảm phương sai"
source: content/C13-monte-carlo-methods/03-variance-reduction/index.md
source_hash: "066a86ee"
translator: agent
reviewed_by: ""
---

Sai số của Monte Carlo là $\sigma/\sqrt{n}$. Chương 1 đã cho thấy rằng khó vượt được tốc độ $n^{-1/2}$, nhưng hằng số $\sigma$ thì ta thay đổi được. Chương này thay đổi nó. Ta ghép mỗi điểm với ảnh đối xứng của nó, trừ đi một hàm có kỳ vọng đã biết, và cắt không gian thành các tầng. Ta cũng trải các điểm ra đều theo từng tọa độ, và tính chính xác một phần của tính ngẫu nhiên. Với mỗi phương pháp, ta chứng minh khi nào nó có ích, và ta đo nó có ích đến mức nào.

::: figure fig:vred-opening {fig=c13-vred-opening width=0.95}
Ba trăm giá trị ước lượng của $\int_0^1 e^x \, dx$ bằng mỗi phương pháp trong bốn phương pháp, mỗi giá trị ước lượng dùng bốn giá trị của $f$. Đường nét đứt là $e - 1$. Các hàng, từ trên xuống, là Monte Carlo thô, hai cặp đối nghịch, bốn điểm với biến điều khiển $x$, và một điểm trong mỗi tầng của bốn tầng. Hạt giống của bộ sinh của NumPy là $3100$ cộng với số thứ tự của hàng. Độ xê dịch theo chiều dọc không có ý nghĩa gì.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- chứng minh rằng các cặp đối nghịch không bao giờ làm hại một hàm đơn điệu theo từng tọa độ, bằng bất đẳng thức Harris;
- tìm hệ số điều khiển tốt nhất, và chứng minh rằng hệ số tính từ mẫu cho cùng một phân phối giới hạn;
- chọn một cách phân tầng và cách phân bổ của nó, và chứng minh tốc độ $n^{-1/2 - 1/d}$ khi lấy một điểm trong mỗi hình lập phương;
- dùng một mẫu siêu lập phương Latin, và chứng minh công thức phương sai của nó cho các hàm cộng tính;
- dùng phép lấy điều kiện và số ngẫu nhiên chung, và chọn giữa các phương pháp cho một hàm dưới dấu tích phân cho trước.

## Kiến thức cần có

Bạn cần các kết quả sau.

- Từ Chương 1: [[monte-carlo-estimator|ước lượng Monte Carlo]] thô, phương sai nhân chi phí (@def:mcin-work-normalized-variance) và các quy tắc ngẫu nhiên hóa của @def:mcin-randomized-rule.
- Từ P1: các quy tắc tính [[variance|phương sai]] và [[covariance|hiệp phương sai]] (@prop:jd-covariance-rules, @thm:variance-of-sum), các cặp đối nghịch trong một biến (@prop:sim-antithetic), và các bất đẳng thức Markov và Chebyshev (@thm:markov-inequality, @thm:chebyshev-inequality).
- Từ N6: định lý Fubini (@thm:fub-fubini).
- Từ P3: phân phối tích của các biến độc lập (@prop:indep-product-law), luật mạnh số lớn (@prop:slaw-iid-truncation), định lý giới hạn trung tâm (@thm:chf-clt), bổ đề Slutsky (@thm:wconv-slutsky) và [[conditional-expectation|kỳ vọng có điều kiện]] như dự đoán tốt nhất (@prop:cexp-best-predictor).
