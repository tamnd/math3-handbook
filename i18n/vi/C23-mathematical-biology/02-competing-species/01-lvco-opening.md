---
title: Hai loài Paramecium
source: content/C23-mathematical-biology/02-competing-species/01-lvco-opening.md
source_hash: "b6aa46c5"
translator: agent
reviewed_by: ""
---

Gause nuôi hai loài trùng lông, *Paramecium caudatum* và *Paramecium aurelia*, trong những ống $5 \text{ cm}^3$ chứa một môi trường muối và vi khuẩn làm thức ăn. Ông thay môi trường mỗi ngày, và ông đếm các tế bào trong một mẫu $0.5 \text{ cm}^3$ [@gause1934, pages 97 to 99]. Tế bào của *P. aurelia* nhỏ hơn, nên ông đếm thể tích chứ không đếm tế bào: trung bình một tế bào *P. aurelia* có thể tích bằng 0.39 thể tích của một tế bào *P. caudatum* [@gause1934, page 100]. Hai loài ăn cùng một thức ăn có thể cùng sống trong một ống không?

## Các ống nghiệm cho thấy gì

Khi sống riêng, mỗi loài tăng theo một đường cong hình chữ S tới một mức ổn định. Theo số tế bào, Gause viết rằng mức của *P. aurelia* "is considerably higher than that of *P. caudatum*" (cao hơn đáng kể so với mức của *P. caudatum*). Theo thể tích, *P. aurelia* "only slightly surpasses *P. caudatum*" (chỉ vượt *P. caudatum* một chút) [@gause1934, page 101]. Ở trang ấy, ông không cho một con số riêng nào cho các mức này. Trong một môi trường nuôi chung, ban đầu hai loài cùng tăng. Đến ngày thứ tám, tổng thể tích của hai loài vào khoảng 210 theo đơn vị của Gause, đó là tổng lớn nhất mà thức ăn có thể nuôi [@gause1934, page 102]. Sau đó *P. caudatum* giảm dần, và *P. aurelia* chiếm chỗ của nó. Gause báo cáo rằng "the process of competition under our conditions has always resulted in one species being entirely displaced by another" (trong các điều kiện của chúng tôi, quá trình cạnh tranh luôn dẫn tới việc một loài bị loài kia thay thế hoàn toàn) [@gause1934, page 103].

Hai loài ăn cùng một loại vi khuẩn trong cùng một ống. Một mô hình phải giải thích vì sao một loài thắng, và nó cũng phải nói khi nào hai loài có thể cùng tồn tại, vì nhiều loài vẫn cùng tồn tại.

## Một mô hình với hai hệ số cạnh tranh

Gọi $x$ và $y$ là cỡ của hai loài. Trong phương trình logistic @eq:popu-logistic của Chương 1, tốc độ tăng trưởng bình quân đầu cá thể của một loài giảm theo một đường thẳng khi cỡ của chính loài ấy tăng. Ta cho nó giảm cả khi cỡ của loài kia tăng:
$$ x' = r_1 x \Big( 1 - \frac{x + \alpha_{12} y}{K_1} \Big) , \qquad y' = r_2 y \Big( 1 - \frac{y + \alpha_{21} x}{K_2} \Big) . $$ {#eq:lvco-raw}
Ở đây $r_1, r_2 > 0$ là tốc độ tăng trưởng của các quần thể nhỏ, và $K_1, K_2 > 0$ là sức chứa của mỗi loài khi sống riêng. Các số $\alpha_{12}, \alpha_{21} > 0$ đổi một cá thể của loài kia thành số cá thể của chính loài mình có cùng tác động. Đây là mô hình cạnh tranh Lotka-Volterra.

Ta đo mỗi loài theo đơn vị là sức chứa của chính nó, và đo thời gian theo đơn vị $1/r_1$. Đặt $u = x/K_1$, $v = y/K_2$ và $s = r_1 t$. Khi đó @eq:lvco-raw trở thành
$$ \frac{du}{ds} = u (1 - u - a v) , \qquad \frac{dv}{ds} = \rho v (1 - v - b u) , $$ {#eq:lvco-scaling}
với các số
$$ a = \alpha_{12} \frac{K_2}{K_1} , \qquad b = \alpha_{21} \frac{K_1}{K_2} , \qquad \rho = \frac{r_2}{r_1} . $$
Sáu số của @eq:lvco-raw rút lại còn ba. Số $a$ là tác động của loài thứ hai, khi nó ở sức chứa của nó, lên loài thứ nhất, tính theo tỉ lệ với sức chứa của loài thứ nhất. Ví dụ, $\alpha_{12} = 0.5$, $K_1 = 100$ và $K_2 = 300$ cho $a = 1.5$: một quần thể của loài thứ hai ở sức chứa của nó dùng nhiều thức ăn hơn lượng mà loài thứ nhất cần ở sức chứa của nó.

## Hai số quyết định điều gì

@sec:lvco-two-competitors chứng minh rằng $a$ và $b$ quyết định kết cục với mọi điểm xuất phát có $x, y > 0$, và $\rho$ không đóng vai trò gì. Có bốn trường hợp.

| Trường hợp | Kết cục |
| --- | --- |
| $a < 1 < b$ | loài thứ nhất thắng, và $(x, y) \to (1, 0)$ |
| $b < 1 < a$ | loài thứ hai thắng, và $(x, y) \to (0, 1)$ |
| $a < 1$ và $b < 1$ | cả hai loài cùng tồn tại, tại điểm cân bằng trong |
| $a > 1$ và $b > 1$ | điểm xuất phát quyết định loài nào thắng |

Trong trường hợp thứ ba, mỗi loài gây hại cho chính nó nhiều hơn cho loài kia. Trong trường hợp thứ tư, mỗi loài gây hại cho loài kia nhiều hơn cho chính nó, và một đường cong qua điểm cân bằng trong chia các điểm xuất phát thành hai phần. Vậy mô hình cho phép ba khả năng: một loài luôn thắng, cả hai loài cùng tồn tại, hoặc loài đến trước thắng. Trong các ống của Gause, *P. aurelia* thắng. Với $x$ là *P. caudatum*, điều này khớp với hàng thứ hai, và nó cũng khớp với hàng thứ tư khi điểm xuất phát có lợi cho *P. aurelia*. Các trang nói ở trên không cho các số $a$ và $b$.

Cùng câu hỏi ấy cho nhiều loài dẫn tới phần còn lại của chương. @sec:lvco-planar-monotone cho thấy vì sao mặt phẳng lại đơn giản như vậy đối với các loài cạnh tranh. @sec:lvco-exclusion đếm số loại thức ăn. @sec:lvco-averages và @sec:lvco-lyapunov xét $n$ loài có tương tác tuyến tính. @sec:lvco-rosenzweig-macarthur chuyển sang một vật săn mồi và con mồi của nó, còn @sec:lvco-may-leonard chuyển sang ba loài cạnh tranh theo một vòng tròn, nơi mặt phẳng không còn giúp được nữa.

## Các mô hình bỏ qua điều gì

Các mô hình của chương này chỉ giữ cỡ của các loài. Chúng bỏ qua:

- không gian, nên mọi cá thể gặp mọi cá thể khác với cùng một tốc độ (Chương 9 thêm không gian vào);
- tuổi và giai đoạn phát triển, mà Chương 3 thêm vào;
- sự ngẫu nhiên, điều quan trọng khi một loài hiếm, như Chương 1 đã cho thấy cho một loài;
- độ trễ trong phản ứng của sự tăng trưởng với thức ăn, mà Chương 1 đã xét cho một loài;
- sự thay đổi của chính các loài, do tiến hóa, và sự thay đổi của các điều kiện, do mùa.

::: check chk:lvco-opening
1. Lấy @eq:lvco-raw với $r_1 = 2$, $r_2 = 1$, $K_1 = 200$, $K_2 = 100$, $\alpha_{12} = 1$ và $\alpha_{21} = 3$. Tính $a$, $b$ và $\rho$, và đọc ra trường hợp từ bảng.
2. Dùng quy tắc dây chuyền để kiểm tra rằng $u = x/K_1$, $v = y/K_2$ và $s = r_1 t$ biến @eq:lvco-raw thành @eq:lvco-scaling.
3. Trong mô hình đã đổi thang đo, cỡ của hai loài tại bốn điểm cân bằng $(0, 0)$, $(1, 0)$, $(0, 1)$ và điểm cân bằng trong là bao nhiêu, theo đơn vị của @eq:lvco-raw?
:::
