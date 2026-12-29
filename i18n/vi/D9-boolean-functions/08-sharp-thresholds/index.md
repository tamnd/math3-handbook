---
title: "Ngưỡng sắc: Russo-Margulis và Friedgut-Kalai"
source: content/D9-boolean-functions/08-sharp-thresholds/index.md
source_hash: "e8a4c02a"
translator: agent
reviewed_by: ""
---

Xét một tính chất của một tập ngẫu nhiên, và giả sử tính chất đó càng dễ xảy ra khi mỗi phần tử càng dễ có mặt. Chương này hỏi tính chất đó xuất hiện nhanh đến mức nào. Công thức Margulis-Russo nói rằng độ dốc của $\mu_p(A)$ là tổng độ ảnh hưởng của $A$ tại $p$. Định lý Kahn-Kalai-Linial, được chứng minh lại cho các bit lệch, làm cho độ ảnh hưởng này lớn khi mọi tọa độ đóng vai trò như nhau. Hai kết quả này cùng cho định lý Friedgut-Kalai: một tính chất tăng có đủ tính đối xứng thì có ngưỡng sắc, nếu xác suất tới hạn của nó không quá nhỏ. Ta áp dụng định lý cho đồ thị ngẫu nhiên. Ở đó nó chỉ ra rằng mỗi tính chất tăng với $\ln(1/p_c) = o(\ln n)$ xuất hiện trong một khoảng ngắn của $p$. Tam giác cho thấy không thể bỏ điều kiện về $p_c$, và tính liên thông cho thấy điều kiện đó không phải là điều kiện cần. @fig:shth-curves cho thấy cả hai trên các mẫu của $G(n, p)$. Hai mục cuối phát biểu những điều đã biết về nguyên nhân của một ngưỡng thô.

::: figure fig:shth-curves {fig=d9-shth-curves width=0.85}
Tỉ lệ các mẫu có tính chất, trong $1000$ mẫu của $G(n, p)$, theo $p/p_c$, trong đó $p_c$ là trung vị của các mẫu. Các đường cong nét liền, nét đứt và nét chấm ứng với $n = 20$, $100$ và $500$. (a) Đồ thị chứa một tam giác. Các đường cong nằm gần một đường cong giới hạn, đó là đường cong nét gạch chấm $1 - 2^{-x^3}$ màu mực, nằm khuất sau chúng. (b) Đồ thị liên thông. Các đường cong dốc dần khi $n$ tăng.
:::

## Mục tiêu

Học xong chương này, bạn có thể:

- tìm các điểm $p_t$, xác suất tới hạn và cửa sổ của một tập trên trên các bit lệch, và so sánh cửa sổ với $\lambda_c = \min(p_c, 1 - p_c)$;
- khai triển một hàm trong cơ sở Fourier lệch $p$, và viết các độ ảnh hưởng lệch qua các hệ số của nó;
- chứng minh công thức Margulis-Russo, và dùng nó để chỉ ra rằng không có tập trên nào tăng chậm hơn một hàm độc tài theo thang $\operatorname{logit}(p)$;
- chứng minh định lý Kahn-Kalai-Linial cho các bit lệch và định lý Friedgut-Kalai, và áp dụng chúng cho các tính chất đồ thị;
- chỉ ra rằng tam giác có ngưỡng thô còn tính liên thông có ngưỡng sắc, và phát biểu các định lý của Friedgut và của Bourgain về ngưỡng thô.

## Kiến thức cần có

Từ D4, bạn cần đồ thị ngẫu nhiên $G(n, p)$ (@def:gnp-model) và phép ghép cặp đơn điệu của nó (@prop:gnp-monotone-coupling). Bạn cần phân phối Poisson của số các chu trình ngắn (@prop:gnp-cycles-poisson), ngưỡng của tính liên thông (@thm:gnp-connectivity) và bất đẳng thức Harris (@thm:corr-harris). Bạn cần xác suất tới hạn cùng định lý Park-Pham (@def:kkc-critical, @thm:kkc-park-pham). Từ cuốn sách này, bạn cần các độ ảnh hưởng của Chương 2 (@def:infl-influence, @prop:infl-product, @def:infl-tribes) và cận siêu co cho các bit lệch của Chương 6 (@prop:hypc-biased-noise). Chương 7 chỉ cần cho một phép so sánh. Về giải tích, bạn cần định lý giá trị trung bình (@thm:mean-value).
