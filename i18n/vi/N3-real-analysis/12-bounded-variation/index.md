---
title: Biến phân bị chặn và tích phân Riemann-Stieltjes
source: content/N3-real-analysis/12-bounded-variation/index.md
source_hash: "81dd63cc"
translator: agent
reviewed_by: ""
---

Đồ thị của một hàm số đi lên đi xuống được bao xa? Với hàm số trong @fig:bv-opening, đồ thị đi lên tổng cộng $3.79$ và đi xuống $2.29$, nên nó đi được $6.08$ theo phương thẳng đứng. Số này là biến phân toàn phần của hàm số. Nó hữu hạn với các hàm đơn điệu, với các hàm Lipschitz và với hiệu của chúng, và nó vô hạn với một số hàm liên tục, chẳng hạn $x \sin(1/x)$ gần $0$.

::: figure fig:bv-opening {fig=n3-bv-opening width=0.85}
Hàm số $f(x) = \sin(\pi x) + x/2$ trên $[0, 3]$. Nó tăng trên hai khoảng, thêm $1.26$ và $2.53$, và giảm trên hai khoảng, bớt $1.53$ và $0.76$. Cột bên phải xếp chồng các lần tăng và các lần giảm. Tổng của chúng, $6.08$, là biến phân toàn phần của $f$. Các lần tăng trừ đi các lần giảm cho $f(3) - f(0) = 1.5$.
:::

Các hàm có biến phân toàn phần hữu hạn là các hàm có biến phân bị chặn. Camille Jordan phát hiện rằng chúng đúng là các hiệu của hai hàm tăng. Vậy chúng có chung các tính chất của hàm đơn điệu: chúng có giới hạn một phía ở mọi điểm và có nhiều nhất đếm được bước nhảy. Dù vậy, một hàm đơn điệu vẫn có thể kỳ lạ. Hàm Cantor tăng từ $0$ đến $1$ và liên tục, nhưng nó là hằng số trên các khoảng có tổng độ dài bằng $1$.

Nửa sau của chương lấy tích phân theo những hàm như thế. Một tích phân Riemann-Stieltjes $\int f \, d\alpha$ gán cho mỗi mảnh $[x_{i-1}, x_i]$ của một phân hoạch trọng số là lượng tăng $\alpha(x_i) - \alpha(x_{i-1})$ thay cho độ dài. Một hàm bậc thang $\alpha$ biến tích phân thành một tổng hữu hạn, và một hàm trơn $\alpha$ biến nó thành $\int f \alpha' \, dx$. Vậy tổng và tích phân trở thành hai trường hợp của cùng một khái niệm. Tích phân tồn tại khi $f$ liên tục và $\alpha$ có biến phân bị chặn. Nó tuân theo một công thức tích phân từng phần, công thức này chứa phép lấy tổng từng phần của Abel. Chương kết thúc với một định lý của Frigyes Riesz: mọi phiếm hàm tuyến tính bị chặn trên $C[a, b]$ là một tích phân theo một hàm có biến phân bị chặn.

## Mục tiêu

Sau chương này, bạn có thể:

- tính biến phân toàn phần của một hàm số, và xác định một hàm có biến phân bị chặn hay không;
- viết một hàm có biến phân bị chặn thành hiệu của hai hàm tăng, và tách một hàm tăng thành các bước nhảy của nó và một phần liên tục;
- mô tả hàm Cantor, và giải thích vì sao nó liên tục và tăng nhưng là hằng số trên phần lớn đoạn $[0, 1]$;
- tính các tích phân Riemann-Stieltjes với các hàm tích phân theo là hàm bậc thang hoặc hàm trơn, và chứng minh rằng chúng tồn tại với các hàm liên tục và các hàm tích phân theo có biến phân bị chặn;
- dùng công thức tích phân từng phần cho tích phân Riemann-Stieltjes để tính tổng của chuỗi và để chứng minh định lý giá trị trung bình thứ hai;
- biểu diễn một phiếm hàm tuyến tính dương trên $C[a, b]$ thành một tích phân Riemann-Stieltjes.

## Kiến thức cần có

Từ N1, bạn cần phân hoạch, tổng trên và tổng dưới, tổng Riemann và tích phân Riemann (@def:ri-partition, @def:lower-sum, @def:upper-sum, @def:riemann-sum, @def:mesh, @def:riemann-integrable, @thm:riemann-sums-converge, @thm:integral-properties), các giới hạn một phía của hàm đơn điệu (@prop:cont-monotone-one-sided, @prop:monotone-discontinuities-countable). Bạn cũng cần định lý giá trị trung bình (@thm:mean-value) và định lý cơ bản của giải tích (@thm:ftc-second). Từ các chương trước, bạn cần tính liên tục đều trên tập compact (@thm:mcont-heine-cantor), ánh xạ Lipschitz (@def:mcont-lipschitz) và tập Cantor (@def:cpt-cantor-set). Bạn cũng cần không gian $C[a, b]$ với chuẩn max (@cor:cmpl-continuous-functions), ánh xạ tuyến tính bị chặn (@def:nsp-bounded-operator, @def:nsp-operator-norm) và nguyên lý ánh xạ co (@thm:cmap-banach).
