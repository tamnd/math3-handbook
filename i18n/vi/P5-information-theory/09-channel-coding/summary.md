---
title: "Tóm tắt"
source: content/P5-information-theory/09-channel-coding/summary.md
source_hash: "52a6b710"
translator: agent
reviewed_by: ""
---

- Hai từ là điển hình đồng thời nếu cả hai từ và cặp của chúng có gần đúng xác suất mà các entropy gợi ý. Một cặp thật hầu như luôn vượt qua phép thử này. Hai từ độc lập vượt qua phép thử với xác suất khoảng $2^{-n I(X; Y)}$ (@thm:ccth-joint-aep).
- *Định lý mã hóa kênh.* Mỗi tốc độ $R < C$ đều đạt được với các sai số lớn nhất dần tới 0 (@thm:ccth-coding). Cùng với phần đảo, $C$ là cận trên đúng của các tốc độ đạt được (@cor:ccth-capacity). Mã được lấy ngẫu nhiên, và nửa xấu hơn của mã bị bỏ đi.
- Với một lần dùng, tồn tại một mã có sai số trung bình không vượt quá $\mathbb{E} \, 2^{-\max(0, \, i(X; Y) - t)}$, trong đó $t = \log \frac{M - 1}2$ (@thm:ccth-one-shot). Với $n$ lần dùng, từ đó suy ra $\log M \ge nC - \sqrt{nV} \, Q^{-1}(\delta) - a \sqrt n$ (@cor:ccth-dispersion).
- *Cận Gallager.* Sai số không vượt quá $2^{-n E_r(R)}$, và $E_r(R) > 0$ với mỗi $R < C$ (@thm:ccth-gallager, @prop:ccth-exponent-positive).
- Các mã tuyến tính đạt tới dung lượng của kênh nhị phân đối xứng (@thm:ccth-linear). Chứng minh chỉ cần các cặp từ độc lập.
- Một bước của mã phân cực biến hai kênh xóa thành một kênh tệ hơn và một kênh tốt hơn. Sau nhiều bước, gần như mọi kênh đều vô dụng hoặc gần như hoàn hảo. Mã dùng các kênh tốt đạt tới dung lượng với $O(N \log N)$ bước (@thm:ccth-polar-bec).
- *Sự tách.* Một nguồn với tốc độ entropy $H < C$ có thể được gửi bằng một mã nguồn và một mã kênh không biết gì về nhau. Với một nguồn dừng có $\overline H > C$, không có phương pháp nào thành công (@thm:ccth-separation). Với các từ ngắn và với các mạng, một phương pháp chung có thể thắng.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $A_\varepsilon^n$ | tập các cặp từ điển hình đồng thời | @sec:ccth-joint |
| $i(x; y)$ | mật độ thông tin $\log \frac{W(y \mid x)}{q(y)}$ | @sec:ccth-one-shot |
| $V(p, W)$ | phương sai của $i(X; Y)$ ứng với phân phối đầu vào $p$ | @sec:ccth-one-shot |
| $V$ | độ phân tán của kênh, tức là $V(p, W)$ nhỏ nhất trên các phân phối tốt nhất $p$ | @sec:ccth-one-shot |
| $Q^{-1}(\delta)$ | số mà một biến chuẩn tắc vượt quá với xác suất $\delta$ | @sec:ccth-one-shot |
| $M^*(n, \delta)$ | kích thước lớn nhất của một mã độ dài $n$ có sai số trung bình không vượt quá $\delta$ | @sec:ccth-one-shot |
| $E_0(\rho, p)$ | hàm Gallager | @sec:ccth-exponent |
| $E_r(R)$ | số mũ của mã hóa ngẫu nhiên | @sec:ccth-exponent |
| $T_n(u)$ | phép biến đổi phân cực của một từ $u$ gồm $2^n$ bit | @sec:ccth-polar |
| $Z_n(i)$ | xác suất để vị trí $i$ bị mất | @sec:ccth-polar |
| $\overline H$ | tốc độ entropy của một nguồn dừng | @sec:ccth-separation |
