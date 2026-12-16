---
title: Phương trình tuyến tính hệ số biến thiên và định thức Wronski
source: content/N4-ordinary-differential-equations/05-variable-coefficients/index.md
source_hash: "b2cddf19"
translator: agent
reviewed_by: ""
---

Một đứa trẻ trên xích đu không nhận được cú đẩy nào từ bên ngoài. Em đứng lên gần điểm thấp nhất và ngồi xuống gần các điểm cao nhất, hai lần trong mỗi lần đu trọn vẹn, và xích đu lên cao hơn. @fig:lvar-opening vẽ một mô hình của điều này: một bộ dao động có độ cứng thay đổi với tần số gấp đôi tần số của chính nó. Phương trình là tuyến tính, nhưng hệ số của nó phụ thuộc vào thời gian, và các phương pháp của Chương 2 không áp dụng được.

::: figure fig:lvar-opening {fig=n4-lvar-opening width=0.9}
Nghiệm của $y'' + (1 - 0.2\cos 2t) y = 0$ với $y(0) = 1$ và $y'(0) = 0$, với $0 \le t \le 60$ (nét liền). Độ cứng $1 - 0.2\cos 2t$ thay đổi với chu kỳ $\pi$, bằng một nửa chu kỳ $2\pi$ của dao động tự do (nét đứt). Biên độ tăng như $e^{0.05 t}$, được thể hiện bằng đường bao mảnh. Đây là cộng hưởng tham số.
:::

Chương này nghiên cứu $\mathbf{x}' = A(t)\mathbf{x} + \mathbf{b}(t)$ với các hệ số liên tục. Nói chung không có công thức cho các nghiệm, nhưng tập nghiệm có cùng cấu trúc như với hệ số hằng. Các nghiệm tồn tại chừng nào các hệ số còn tồn tại. Các nghiệm của hệ thuần nhất tạo thành một không gian vectơ có số chiều $n$, và một ma trận cơ bản chứa một cơ sở. Định thức của nó, định thức Wronski, tuân theo công thức Abel, và hệ cưỡng bức được giải bằng biến thiên hằng số như trước. Với các phương trình cấp hai, một nghiệm đã biết cho ta nghiệm thứ hai, và các phương trình Euler-Cauchy đưa được về hệ số hằng.

Hai mục cuối xét các hệ số tuần hoàn. Định lý Floquet đưa một hệ như vậy về một hệ hệ số hằng bằng một phép đổi tọa độ tuần hoàn, và các trị riêng của một ma trận, ma trận đơn đạo, quyết định tính ổn định. Với phương trình Hill $y'' + Q(t)y = 0$, ma trận này thu về một con số, vết của nó. Một chương trình tính vết này cho phương trình Mathieu và vẽ các miền mà ở đó chiếc xích đu của @fig:lvar-opening không ổn định.

## Mục tiêu

Sau chương này bạn có thể:

- chứng minh rằng một hệ tuyến tính với các hệ số liên tục có nghiệm trên toàn bộ khoảng, và chặn các nghiệm đó;
- chứng minh rằng các nghiệm tạo thành một không gian có số chiều $n$, và làm việc với các ma trận cơ bản và ma trận nghiệm chính;
- tính các định thức Wronski, dùng công thức Abel, và quyết định các nghiệm có tạo thành một hệ nghiệm cơ bản hay không;
- giải các phương trình cưỡng bức bằng biến thiên hằng số, cả với các phương trình cấp hai hệ số biến thiên;
- tìm nghiệm thứ hai bằng phương pháp hạ bậc, và giải các phương trình Euler-Cauchy;
- phát biểu và chứng minh định lý Floquet, và quyết định tính ổn định của một hệ tuần hoàn từ các nhân tử của nó;
- quyết định tính ổn định của phương trình Hill từ vết của ma trận đơn đạo của nó, và tính biểu đồ ổn định của phương trình Mathieu.

## Kiến thức cần có

Từ N1, Chương 17, bạn cần các phương trình tuyến tính cấp một. Từ A1, bạn cần định thức, ma trận nghịch đảo và quy tắc Cramer, và từ A2 là dạng Jordan và các lũy thừa của một khối Jordan (@cor:jor-complex, @prop:jor-power, @cor:jor-stability). Chương 2 đã cho hàm mũ ma trận, hệ đồng hành và biến thiên hằng số cho hệ số hằng (@thm:lsys-variation-constants, @thm:lsys-order-n-basis). Chương 3 đã cho nghiệm cực đại và các trường tăng trưởng tuyến tính (@thm:exu-maximal, @prop:exu-linear-growth). Chương 4 đã cho bất đẳng thức Grönwall và đạo hàm của một định thức dọc theo một nghiệm (@thm:dep-gronwall, @lem:dep-det).
