---
title: Các phương pháp đa bước trong thực hành
source: content/C1-numerical-analysis/11-multistep-methods/07-lmm-practice.md
source_hash: "7beabd83"
translator: agent
reviewed_by: ""
---

Lý thuyết đến đây dùng một bước cố định. Một chương trình còn phải khởi động phương pháp, đổi bước và chọn bậc. Mục này mô tả cách các chương trình làm những việc đó, rồi thử các phương pháp Adams với bước cố định trên bài toán Kepler, so với cặp Dormand-Prince của @sec:osm-step-control.

## Khởi động, đổi bước và đổi bậc

*Các giá trị khởi đầu.* Các giá trị $y_1, \dots, y_{k - 1}$ phải có sai số $O(h^{p})$ (@thm:lmm-order-convergence). Các chương trình của ta tính chúng bằng phương pháp Runge-Kutta cổ điển. Các lần chạy bài toán Kepler dưới đây dùng 8 bước con Runge-Kutta cho mỗi bước khởi đầu, để các sai số khởi đầu luôn nhỏ hơn nhiều so với sai số của phương pháp. Nhiều chương trình tránh dùng một phương pháp thứ hai: chúng khởi đầu bằng phương pháp Adams một bước bậc 1 hoặc 2 với một bước nhỏ, rồi tăng bậc và bước khi các giá trị trước đó tích lũy dần.

*Đổi bước.* Các giá trị trước đó nằm trên một lưới với bước cũ. Để đổi $h$, một chương trình nội suy các giá trị trước đó sang lưới mới, hoặc dùng các hệ số phụ thuộc vào các cỡ bước trước đó. Cách thứ ba lưu chính đa thức nội suy bằng các đạo hàm đã đổi tỉ lệ $h^{j} y^{(j)}/j!$ của nó, tức [vectơ Nordsieck]{.idx}. Khi đó việc đổi $h$ chỉ đổi tỉ lệ các phần tử. Mỗi cách này đều cần cẩn thận: đổi bước thường xuyên có thể làm hỏng tính ổn định không [@hairer1993, Chapter III].

*Đổi bậc.* Các phương pháp Adams mọi bậc dùng cùng các giá trị trước đó, nên một chương trình có thể ước lượng sai số địa phương cho các bậc $p - 1$, $p$ và $p + 1$ bằng mẹo Milne. Rồi nó chọn bậc cho phép bước tiếp theo lớn nhất. Các chương trình của Gear [@gear1971] và những chương trình kế tục chúng đổi bước và đổi bậc theo cách này. Chúng khởi đầu ở bậc 1 và tăng bậc khi nghiệm còn trơn.

## Bài toán Kepler

Một vật chuyển động quanh một tâm hấp dẫn cố định:
$$ q'' = -\frac{q}{\lvert q \rvert^{3}} , \qquad q(0) = (1 - e, 0) , \quad q'(0) = \Big( 0, \sqrt{\tfrac{1 + e}{1 - e}} \Big) , $$ {#eq:lmm-kepler}
với $q \in \mathbb{R}^{2}$ và độ dài Euclid $\lvert q \rvert$. Quỹ đạo là một elip có tâm sai $e$ và chu kỳ $2 \pi$. Viết thành một hệ cấp một, nó có $d = 4$. Nghiệm đúng suy ra từ phương trình Kepler, nên sai số đo được ở mỗi bước. Gần điểm gần nhất, tại $q(0)$, vật chuyển động nhanh nhất, và một bước cố định trở nên quá lớn ở đó trước khi quá lớn ở bất kỳ chỗ nào khác.

@fig:lmm-kepler cho thấy AB4 và cặp PECE bậc 4 trên 10 chu kỳ với $e = 0.5$. Với 400 bước mỗi chu kỳ, sai số lớn nhất của AB4 tăng từ $2.8 \cdot 10^{-3}$ trong chu kỳ đầu đến $1.8 \cdot 10^{-2}$ trong chu kỳ thứ mười. Phần lớn sai số này là sai số pha: vật đến muộn hoặc sớm trên đúng elip. Cặp PECE giữ sai số trong khoảng $1.2 \cdot 10^{-4}$ đến $1.2 \cdot 10^{-3}$, tốt hơn trên mười lần với số lần tính gấp đôi. Với 200 bước mỗi chu kỳ, cả hai đều kém, và sai số PECE tăng nhanh sau chu kỳ thứ tư. Hình (a) cho thấy quỹ đạo AB4 với 100 bước mỗi chu kỳ quay chậm quanh tâm.

::: figure fig:lmm-kepler {fig=c1-lmm-kepler width=0.95}
Bài toán Kepler với $e = 0.5$ trên 10 chu kỳ. (a) Quỹ đạo của AB4 với 100 bước mỗi chu kỳ (màu đen) so với elip đúng (màu xám); quỹ đạo tính được quay chậm. (b) Sai số lớn nhất trong mỗi chu kỳ, trên thang lôgarit, của AB4 và cặp PECE bậc 4 với 200 và 400 bước mỗi chu kỳ. Với 400 bước, sai số PECE luôn dưới $1.2 \cdot 10^{-3}$, và sai số AB4 tăng đến $1.8 \cdot 10^{-2}$.
:::

## Đa bước so với Runge-Kutta

Cặp PECE bậc $p$ tốn hai lần tính cho mỗi bước, cặp Dormand-Prince tốn sáu lần cho mỗi bước được chấp nhận. @fig:lmm-work so sánh sai số trên 10 chu kỳ với số lần tính cho các cặp PECE bậc 2, 4 và 6 với bước cố định. Nó cũng cho thấy Dormand-Prince với điều khiển cỡ bước và các dung sai từ $10^{-5}$ đến $10^{-12}$.

Với $e = 0.2$, quỹ đạo gần với một đường tròn, và một bước cố định phù hợp với nó. Cặp bậc 6 đạt sai số $10^{-8}$ với khoảng 8,000 lần tính; Dormand-Prince cần hơn 15,000 lần. Cặp bậc 4 đứng sau Dormand-Prince, vốn có bậc 5. Với $e = 0.5$, tốc độ tại điểm gần nhất gấp ba lần tốc độ tại điểm xa nhất, và một bước cố định phải đủ nhỏ cho phần nhanh của quỹ đạo. Lúc này Dormand-Prince là tốt nhất trong bốn phương pháp, vì nó đi các bước lớn trên phần chậm. Một chương trình Adams thực thụ sẽ thay đổi bước và bậc và lấy lại phần lớn thiệt hại này.

::: figure fig:lmm-work {fig=c1-lmm-work width=0.95}
Sai số lớn nhất trên 10 chu kỳ của bài toán Kepler theo số lần tính $f$. Cả hai thang đều là thang lôgarit. Các đường cho thấy các cặp PECE bậc 2, 4 và 6 với 100 đến 3,200 bước cố định mỗi chu kỳ. DoPri là Dormand-Prince với điều khiển cỡ bước. (a) Tâm sai 0.2: cặp bậc 6 có đường thấp nhất. (b) Tâm sai 0.5: Dormand-Prince là đường thấp nhất.
:::

Các hình ủng hộ lời khuyên thông thường. Các chương trình Adams bậc cao hiệu quả cho các bài toán trơn với $f$ đắt và một khoảng thời gian dài, như quỹ đạo của các hành tinh, ở đó mỗi lần tính cộng các lực của nhiều vật. Các chương trình Runge-Kutta đơn giản hơn, tự khởi động được, và đổi bước không tốn gì, nên chúng phù hợp với các bài toán có thay đổi đột ngột hoặc có $f$ rẻ. Với các bài toán cứng, cả hai đều chậm, và các phương pháp BDF thay thế chúng. Đó là chủ đề của Chương 12.

::: pitfall pit:lmm-fixed-step
Một phương pháp đa bước với bước cố định không có cách nào phản ứng với một pha nhanh của nghiệm. Trên bài toán Kepler với $e = 0.9$, tốc độ tại điểm gần nhất gấp 19 lần tốc độ tại điểm xa nhất. Vậy một bước phù hợp với phần lớn quỹ đạo là quá lớn ở gần điểm gần nhất. Hãy dùng một chương trình có điều khiển cỡ bước, hoặc ít nhất so sánh hai lần chạy với các bước khác nhau.
:::

::: check chk:lmm-practice
1. AB4 được chạy với 400 bước mỗi chu kỳ trên bài toán Kepler. Nó tính $f$ bao nhiêu lần trong 10 chu kỳ? Còn cặp PECE bậc 4 thì sao?
2. Vì sao một phương pháp Runge-Kutta đổi bước dễ dàng, còn một phương pháp đa bước thì khó?
3. Vì sao các giá trị khởi đầu của một phương pháp bậc 6 phải được tính cẩn thận?
:::
