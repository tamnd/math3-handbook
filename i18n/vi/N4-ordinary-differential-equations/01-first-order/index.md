---
title: Phương trình cấp một và các phương pháp giải
source: content/N4-ordinary-differential-equations/01-first-order/index.md
source_hash: "44332e5e"
translator: agent
reviewed_by: ""
---

Một phương trình cấp một $y' = f(t, y)$ cho hệ số góc của đường cong chưa biết tại mỗi điểm của mặt phẳng. N1 đã giải hai lớp phương trình như vậy bằng công thức, các phương trình tách biến và các phương trình tuyến tính, và vẽ trường hệ số góc cho phần còn lại. Phần lớn các phương trình không có công thức cho nghiệm của chúng. Ngay cả khi đó, trường hệ số góc vẫn cho biết nhiều điều về chúng. Trong @fig:foe-opening, trường của $y' = y^2 - t$ chia các nghiệm thành hai loại. Các nghiệm loại thứ nhất rẽ xuống rồi đi theo nửa dưới của parabol $t = y^2$ mãi mãi. Các nghiệm loại thứ hai rẽ lên và rời khỏi hình trong thời gian hữu hạn. Một nghiệm, vẽ bằng màu nhấn, ngăn cách hai loại.

::: figure fig:foe-opening {fig=n4-foe-opening width=0.8}
Trường hướng của $y' = y^2 - t$, parabol $t = y^2$ nơi hệ số góc bằng $0$ (nét đứt), và bảy nghiệm. Các nghiệm nằm dưới đường cong màu nhấn rơi vào vùng dọc theo $y = -\sqrt{t}$ và ở lại đó. Các nghiệm nằm trên nó đi ra vô cực trong thời gian hữu hạn. Đường cong màu nhấn bắt đầu tại $y(0) = 0.7290$ và đi theo $y = \sqrt{t}$.
:::

Chương này tập hợp các phương pháp cho phương trình cấp một. Một số phương pháp cho công thức. Một phương trình vi phân toàn phần là điều kiện để một hàm không đổi dọc theo nghiệm, nên các nghiệm của nó là các đường mức của một hàm thế, như trong N2. Một phép thế biến một phương trình đẳng cấp thành một phương trình tách biến, và một phương trình Bernoulli thành một phương trình tuyến tính. Một phương trình Riccati như $y' = y^2 - t$ trở thành một phương trình tuyến tính cấp hai. Điều này giải thích nghiệm ngăn cách trong @fig:foe-opening, nghiệm này đến từ hàm Airy.

Các phương pháp khác cho một hình vẽ thay cho một công thức. Các đường đẳng tà tổ chức trường hướng. Với một phương trình ôtônôm $y' = f(y)$, toàn bộ hành vi của các nghiệm nằm trên một đường thẳng, đường pha, với các điểm cân bằng là các điểm được đánh dấu trên đó. Khi $f$ phụ thuộc vào một tham số, các điểm cân bằng có thể xuất hiện, nhập lại và biến mất. Đó là các rẽ nhánh, và chúng giải thích tại sao một ngư trường có thể sụp đổ khi sản lượng đánh bắt tăng lên một chút. Mục cuối giải phương trình bằng một chương trình, với phương pháp Runge-Kutta cổ điển. Các chương sau dùng phương pháp này cho mọi hình vẽ được tính bằng máy.

## Mục tiêu

Sau chương này bạn có thể:

- lập một phương trình cấp một từ một mô hình làm nguội, pha trộn, rơi hoặc tăng trưởng, và phân biệt nghiệm tổng quát với một nghiệm riêng;
- phác họa các nghiệm từ các đường đẳng tà, và nhốt các nghiệm giữa các hàng rào;
- kiểm tra một phương trình có phải là phương trình vi phân toàn phần không, tìm hàm thế của nó, và tìm một thừa số tích phân chỉ phụ thuộc vào một biến;
- giải các phương trình đẳng cấp, Bernoulli và Riccati bằng một phép thế;
- vẽ đường pha của một phương trình ôtônôm và quyết định những điểm cân bằng nào hút;
- tìm các rẽ nhánh yên-nút, rẽ nhánh trao đổi ổn định và rẽ nhánh chĩa ba của một họ, và vẽ biểu đồ rẽ nhánh của nó;
- giải một phương trình bằng phương pháp Euler, phương pháp Heun và phương pháp Runge-Kutta, và so sánh sai số của chúng.

## Kiến thức cần có

Từ N1, Chương 17, bạn cần trường hướng, các phương trình tách biến và tuyến tính, định lý Picard-Lindelöf và các phương pháp Euler và Heun (@def:ode-first-order, @def:solution-ivp, @prop:ode-separable, @thm:linear-first-order, @thm:picard-lindelof, @alg:euler-method, @alg:heun-method). Từ N2, bạn cần đạo hàm riêng, định lý Schwarz, định lý hàm ẩn hai biến và các trường bảo toàn cùng bổ đề Poincaré (@thm:schwarz, @thm:implicit-function-two-variables, @def:conservative-field, @thm:poincare-lemma). Từ N3, bạn cần sự phụ thuộc liên tục của nghiệm vào giá trị ban đầu của nó (@thm:cmap-dependence). Chương 3 chứng minh lại các kết quả tồn tại của chương này cho các hệ, và Chương 4 phân tích sai số của các phương pháp trong @sec:foe-numerics.
