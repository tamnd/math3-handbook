---
title: Tích phân bội
source: content/N2-multivariable-calculus/10-multiple-integrals/index.md
source_hash: "813f6dc7"
translator: agent
reviewed_by: ""
---

Một cái lều dựng trên một mảnh đất hình vuông, và mái của nó là đồ thị của một hàm $f(x, y)$ trên hình vuông đó. Bên trong có bao nhiêu không khí? Trong N1, diện tích dưới một đồ thị có được từ các hình chữ nhật mỏng. Ở đây, thể tích dưới một đồ thị có được từ các cột mỏng. Chia hình vuông thành các hình vuông nhỏ, đặt trên mỗi hình vuông nhỏ một cột có chiều cao là một giá trị của $f$ tại đó, rồi cộng thể tích các cột. @fig:mult-riemann-boxes vẽ mười sáu cột dưới một mái cong. Khi các hình vuông nhỏ dần, tổng thể tích các cột tiến tới một số, đó là tích phân của $f$ trên hình vuông.

::: figure fig:mult-riemann-boxes {fig=n2-riemann-boxes width=0.6}
Tổng dưới của $f(x, y) = 2.2 - (x^2 + y^2)/4$ trên $[0, 2] \times [0, 2]$ với phân hoạch thành 16 hình vuông bằng nhau. Trên mỗi hình vuông, cột có chiều cao là giá trị nhỏ nhất của $f$ trên hình vuông đó, tức giá trị tại đỉnh xa gốc tọa độ nhất. Các cột nằm dưới đồ thị. Tổng thể tích của chúng là $L(f, P) = 5.05$, và tích phân bằng $8.8 - 8/3 \approx 6.133$.
:::

Định nghĩa là bản sao của định nghĩa trong N1, Chương 10, với các hộp thay cho các khoảng. Phần việc mới nằm ở hai chỗ. Thứ nhất, một miền của mặt phẳng như hình tròn không phải là một hộp, và mép của nó cong. Để lấy tích phân trên miền đó, ta mở rộng hàm bằng 0 lên một hộp, và ta phải chứng minh rằng các bước nhảy trên mép không gây hại. Chúng không gây hại khi mép nhỏ theo một nghĩa chính xác: nó có thể tích không. Thứ hai, một định nghĩa bằng tổng không phải là cách để tính toán. Định lý Fubini tính một tích phân kép bằng hai tích phân một biến, lần lượt cái này sau cái kia, và khi đó định lý cơ bản của giải tích áp dụng được cho từng tích phân.

Chương này định nghĩa tích phân trên một hộp và chứng minh rằng các hàm liên tục là khả tích. Nó định nghĩa các tập có thể tích không và tích phân trên một miền có mép có thể tích không. Nó chứng minh định lý Fubini trên một hộp với đầy đủ chi tiết, và mở rộng định lý cho các miền nằm giữa hai đồ thị, nơi thứ tự lấy tích phân trở thành một lựa chọn. Sau đó nó tính diện tích, thể tích, khối lượng và khối tâm. Hai mục ngắn cho thấy máy tính tìm một tích phân bội như thế nào, bằng các công thức tích và bằng các điểm ngẫu nhiên, và điều gì xảy ra khi miền hoặc hàm không bị chặn. Chương kết thúc với những gì tích phân Lebesgue thay đổi.

## Mục tiêu

Sau chương này bạn có thể:

- định nghĩa tích phân của một hàm bị chặn trên một hộp bằng tổng dưới và tổng trên, và chứng minh rằng các hàm liên tục là khả tích;
- chứng minh rằng một tập có thể tích không, và lấy tích phân trên một miền có mép có thể tích không;
- chứng minh định lý Fubini trên một hộp, và tính tích phân kép và tích phân bội ba như các tích phân lặp;
- mô tả một miền bằng các bất đẳng thức theo hai thứ tự, và đổi thứ tự lấy tích phân;
- tính diện tích, thể tích, khối lượng, khối tâm và mômen quán tính;
- ước lượng một tích phân bội bằng một công thức tích và bằng các điểm ngẫu nhiên, và so sánh sai số của chúng;
- giải thích vì sao hai tích phân lặp của một hàm không bị chặn có thể khác nhau.

## Kiến thức cần có

Từ N1 bạn cần tích phân Riemann định nghĩa bằng tổng dưới và tổng trên (@def:lower-sum, @def:upper-sum, @def:riemann-integral, @thm:riemann-criterion), định lý cơ bản của giải tích (@thm:ftc-second), tích phân suy rộng (@def:improper-integral) và tích phân Gauss (@thm:gaussian-integral). Từ tập này bạn cần các tập compact (@thm:heine-borel), định lý giá trị cực trị (@thm:extreme-value-rn), tính liên tục đều (@thm:uniform-continuity-rn) và biên của một tập (@def:boundary). Với @sec:mult-cubature, bạn cần phương sai của một biến ngẫu nhiên từ P1 (@def:variance).
