---
title: Lời giải
source: content/S24-precalculus/10-area-rectangles/solutions.md
source_hash: "f843f101"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:are-rectangles
1. $\Delta x = \frac12$, nên $L_4 = \frac12(0 + \frac12 + 1 + \frac32) = 1.5$ và $R_4 = \frac12(\frac12 + 1 + \frac32 + 2) = 2.5$. Tam giác có diện tích 2, bằng trung bình cộng của hai tổng.
2. $\Delta x = 1$, nên $L_2 = f(0) + f(1) = 1 + 2 = 3$ và $R_2 = f(1) + f(2) = 2 + 9 = 11$. Hàm số đồng biến, nên $R_2$ lớn hơn diện tích.
3. Khoảng cách là $\frac{(8 - 0) \cdot 2}{n} = \frac{16}{n}$, không quá $0.01$ khi $n \ge 1600$.
4. $\frac1x$ nghịch biến, nên tổng trái lớn hơn: $L_2 = 1 + \frac12 = 1.5$ và $R_2 = \frac12 + \frac13 = 0.833$.
:::

::: answer chk:are-sums
1. $\frac{27}{3} = 9$, và $\frac{27 - 8}{3} = \frac{19}{3}$.
2. $\frac{16 - 1}{4} = \frac{15}{4}$.
3. $x^2 = 2x + 3$ cho $x = -1$ và $x = 3$. Độ rộng là 4, nên diện tích là $\frac{4^3}{6} = \frac{32}{3}$.
4. Lấy $c = 3$ và $t = 2$ trong @prop:are-stretch: diện tích từ 3 đến 6 bằng diện tích từ 1 đến 2.
:::

::: answer chk:are-midpoint-trapezoid
1. $\Delta x = 1$ và các điểm giữa là $\frac12$ và $\frac32$, nên $M_2 = \frac18 + \frac{27}{8} = 3.5$. $T_2 = \frac02 + 1 + \frac82 = 5$. Diện tích 4 nằm giữa chúng: $M_2$ nhỏ quá $0.5$ và $T_2$ lớn quá $1$.
2. $T_4 = 1 \cdot \left(\frac32 + 5 + 6 + 6 + \frac42\right) = 20.5$.
3. $\frac{1}{12n^2} < 10^{-6}$ khi $n^2 > 83\,333.3$, nên $n \ge 289$.
4. Đồ thị là một đường thẳng, nên @prop:are-lines áp dụng được. $M_1 = 5 \cdot f(2.5) = 5 \cdot 6 = 30$, bằng diện tích hình thang $\frac{1 + 11}{2} \cdot 5$.
:::

::: answer chk:are-distance
1. $20 \cdot 30 + 25 \cdot 40 = 1600$ mét. Đồ thị có hai khúc nằm ngang, ở độ cao 20 và 25.
2. Với $\Delta t = 5$, $L_3 = 5(2 + 3 + 5) = 50$ và $R_3 = 5(3 + 5 + 6) = 70$. Quãng đường nằm giữa 50 m và 70 m.
3. Vận tốc âm cho đến $t = 2$, với một tam giác có diện tích $\frac12 \cdot 2 \cdot 2 = 2$ ở dưới trục, và dương sau đó, với một tam giác có diện tích $\frac12 \cdot 4 \cdot 4 = 8$ ở trên. Độ thay đổi vị trí là $8 - 2 = 6$ m, và quãng đường đi được là $8 + 2 = 10$ m.
4. Vận tốc bằng 0 tại $t = 2$, nên quả bóng lên cao $\frac12 \cdot 2 \cdot 20 = 20$ m. Từ $t = 2$ đến $4$ vận tốc âm, với diện tích $\frac12 \cdot 2 \cdot 20 = 20$. Tại $t = 4$ quả bóng trở lại độ cao ban đầu.
:::

::: answer chk:are-area-function
1. $A(x) = 3(x - 1)$ với $x \ge 1$, một hình chữ nhật. $A(x) = x^2$, một tam giác có đáy $x$ và chiều cao $2x$.
2. $\frac{81}{4} - \frac{16}{4} = \frac{65}{4}$.
3. $\frac{(x + h)^2 - x^2}{2h} = \frac{2xh + h^2}{2h} = x + \frac{h}{2}$, dần tới $x$.
4. $A(2) = 12 - 8 = 4$, nên vật ở cách điểm xuất phát 4 đơn vị về phía trước. Hệ số góc của dây cung từ 2 đến $2 + h$ là $\frac{A(2 + h) - 4}{h} = -3h - h^2$, dần tới 0. Vậy vận tốc tại $x = 2$ bằng 0: vật dừng lại trong chốc lát, rồi $A$ giảm, nên nó lùi lại.
:::

## Bài tập

::: solution exr:are-four-sums
$\Delta x = \frac12$ và các giá trị tại $0, \frac12, 1, \frac32, 2$ là $1, 1.25, 2, 3.25, 5$. Vậy $L_4 = \frac12(1 + 1.25 + 2 + 3.25) = 3.75$ và $R_4 = \frac12(1.25 + 2 + 3.25 + 5) = 5.75$. $T_4 = 4.75$, và với các điểm giữa $\frac14, \frac34, \frac54, \frac74$, $M_4 = \frac12(1.0625 + 1.5625 + 2.5625 + 4.0625) = 4.625$. Diện tích là $\frac83 + 2 = \frac{14}{3} = 4.667$. Hàm số đồng biến và đồ thị của nó uốn lên trên, nên $L_4$ và $M_4$ nằm dưới diện tích, còn $R_4$ và $T_4$ nằm trên.
:::

::: solution exr:are-line
$R_n = \frac{b}{n} \sum_{k=1}^{n} \frac{kb}{n} = \frac{b^2}{n^2} \cdot \frac{n(n + 1)}{2} = \frac{b^2}{2}\left(1 + \frac1n\right)$ theo @prop:gau-first-n. Tổng trái là tổng phải bỏ đi số hạng cuối $\frac{b}{n} \cdot b$, nên $L_n = \frac{b^2}{2}\left(1 + \frac1n\right) - \frac{b^2}{n} = \frac{b^2}{2}\left(1 - \frac1n\right)$. Cả hai dần tới $\frac{b^2}{2}$, diện tích của tam giác có đáy $b$ và chiều cao $b$.
:::

::: solution exr:are-how-many
(a) Khoảng cách là $\frac{e - 1}{n} \le 0.001$ khi $n \ge 1719$. (b) Hàm số nghịch biến, và khoảng cách là $\frac{(1 - 0.1) \cdot 9}{n} = \frac{8.1}{n}$, nên $n \ge 8100$. (c) Khoảng cách là $\frac{(8 - 1) \cdot 1}{n} = \frac7n$, nên $n \ge 7000$.
:::

::: solution exr:are-areas
(a) $\frac{6^3}{3} = 72$. (b) $\frac{2^4}{4} = 4$. (c) Tam giác dưới $y = x$ bỏ đi miền dưới $x^2$: $\frac12 - \frac13 = \frac16$. (d) Mỗi tổng của $3x^2 + 2$ bằng 3 lần tổng tương ứng của $x^2$ cộng $2 \cdot 1$, vì các số hạng $2\,\Delta x$ cộng lại bằng 2. Theo @thm:sql-rules các tổng dần tới $3 \cdot \frac13 + 2 = 3$, và định lý kẹp cho diện tích bằng 3.
:::

::: solution exr:are-segment
(a) $x^2 = x + 2$ cho $x = -1$ và $x = 2$, nên độ rộng là 3 và diện tích là $\frac{27}{6} = \frac92$. (b) $x^2 = 4$ cho $x = \pm 2$, nên diện tích là $\frac{4^3}{6} = \frac{32}{3}$.
:::

::: solution exr:are-braking
Tốc độ giảm, nên trên mỗi khoảng 2 giây nó nằm giữa hai số đọc ở hai đầu. Vậy quãng đường nằm giữa $R_4 = 2(26 + 20 + 12 + 0) = 116$ m và $L_4 = 2(30 + 26 + 20 + 12) = 176$ m. Tổng hình thang cho $T_4 = 146$ m. Các cận chỉ đúng nếu tốc độ giảm suốt giữa các lần đọc.
:::

::: solution exr:are-negative
Cho $a < 0 < b$. Phép đối xứng qua trục $y$ biến miền dưới $x^2$ từ $a$ đến 0 thành miền từ 0 đến $-a$, nên diện tích của nó là $\frac{(-a)^3}{3} = -\frac{a^3}{3}$. Cộng thêm diện tích từ 0 đến $b$ ta được $\frac{b^3}{3} - \frac{a^3}{3}$. Cho $a < b \le 0$. Phép đối xứng biến miền từ $a$ đến $b$ thành miền từ $-b$ đến $-a$, với $0 \le -b < -a$. Diện tích của nó là $\frac{(-a)^3 - (-b)^3}{3} = \frac{b^3 - a^3}{3}$.
:::

::: solution exr:are-sqrt-exact
Hình chữ nhật $[0, 4] \times [0, 2]$ có diện tích 8. Đồ thị của $y = \sqrt x$ cắt nó thành miền dưới đồ thị và miền gồm các điểm với $0 \le y \le 2$ và $0 \le x \le y^2$. Khi đổi vai trò của $x$ và $y$, miền thứ hai là miền dưới $y^2$ từ 0 đến 2, có diện tích $\frac83$. Vậy diện tích dưới $\sqrt x$ là $8 - \frac83 = \frac{16}{3}$.
:::

::: solution exr:are-signed-cube
Đồ thị nằm dưới trục từ $-1$ đến 0 và nằm trên trục từ 0 đến 2. Phần ở dưới là ảnh của miền dưới $x^3$ từ 0 đến 1 qua phép đối xứng tâm tại gốc tọa độ, nên nó có diện tích $\frac14$. Phần ở trên có diện tích $\frac{16}{4} = 4$. Diện tích có dấu là $4 - \frac14 = \frac{15}{4}$, bằng $\frac{16 - 1}{4}$. Tổng diện tích là $4 + \frac14 = \frac{17}{4}$.
:::

::: solution exr:are-sketch
Với $0 \le x \le 2$, miền là một hình thang có hai cạnh song song 2 và $2 - x$ và độ rộng $x$, nên $A(x) = \frac{(2 + 2 - x)\,x}{2} = 2x - \frac{x^2}{2}$. Với $2 < x \le 4$, một tam giác có diện tích $\frac{(x - 2)^2}{2}$ nằm dưới trục, nên lại có $A(x) = 2 - \frac{(x - 2)^2}{2} = 2x - \frac{x^2}{2}$. Đồ thị là một vòm parabol. $A$ tăng trên $[0, 2]$, nơi $f > 0$ cộng thêm diện tích, và giảm trên $[2, 4]$, nơi $f < 0$ trừ bớt diện tích. Nó lớn nhất tại $x = 2$, với $A(2) = 2$, và $A(4) = 0$.
:::

::: hint exr:are-simpson
Tính cả hai vế với từng lũy thừa trong bốn lũy thừa. Với phần cuối, lưu ý rằng diện tích, các tổng và quy tắc đều tương thích với phép nhân một hàm số với một số và phép cộng các hàm số.
:::

::: solution exr:are-simpson
Với $f = 1$: $\frac b6(1 + 4 + 1) = b$. Với $f = x$: $\frac b6\left(0 + 2b + b\right) = \frac{b^2}{2}$. Với $f = x^2$: $\frac b6\left(0 + b^2 + b^2\right) = \frac{b^3}{3}$. Với $f = x^3$: $\frac b6\left(0 + \frac{b^3}{2} + b^3\right) = \frac{b^4}{4}$. Cả bốn đều khớp với @thm:are-powers. Với $f = px^3 + qx^2 + rx + s$, mọi tổng trái hay tổng phải của $f$ đều bằng $p$ lần tổng của $x^3$ cộng $q$ lần tổng của $x^2$, và cứ thế. Theo @thm:sql-rules, diện tích của $f$ là $p\frac{b^4}{4} + q\frac{b^3}{3} + r\frac{b^2}{2} + sb$. Quy tắc $\frac b6\left(f(0) + 4f\left(\frac b2\right) + f(b)\right)$ tách ra theo cùng cách ấy, nên nó cho cùng một số.
:::

::: hint exr:are-fourth
Viết tổng phải thành $\frac{b^5}{n^5}$ nhân với tổng các lũy thừa bậc bốn, và chia mỗi thừa số của công thức cho $n$.
:::

::: solution exr:are-fourth
$R_n = \frac{b}{n} \sum_{k=1}^{n} \frac{k^4 b^4}{n^4} = \frac{b^5}{30}\left(1 + \frac1n\right)\left(2 + \frac1n\right)\left(3 + \frac3n - \frac{1}{n^2}\right)$, dần tới $\frac{b^5}{30} \cdot 1 \cdot 2 \cdot 3 = \frac{b^5}{5}$. Tổng trái là $L_n = R_n - \frac{b^5}{n}$, có cùng giới hạn. Theo @prop:are-between và định lý kẹp, diện tích là $\frac{b^5}{5}$. Với $b = 2$ và $b = 1$, điều này cho diện tích $\frac{31}{5}$ của @ex:are-fourth-power.
:::

::: hint exr:are-log3
Đồ thị của $\frac1x$ uốn lên trên, nên @sec:are-midpoint-trapezoid cho bạn biết tổng nào quá nhỏ.
:::

::: solution exr:are-log3
$\Delta x = \frac12$. Các điểm giữa là $1.25, 1.75, 2.25, 2.75$, nên $M_4 = \frac12(0.8 + 0.5714 + 0.4444 + 0.3636) = 1.0898$. Các đầu mút cho $T_4 = \frac12\left(\frac12 + \frac23 + \frac12 + \frac25 + \frac16\right) = 1.1167$. Đồ thị uốn lên trên, nên $M_4 \le \ln 3 \le T_4$, và quả thật $\ln 3 = 1.0986$. Miền từ 1 đến 9 gồm miền từ 1 đến 3 và miền từ 3 đến 9. Theo @prop:are-stretch với $c = 3$ và $t = 3$, miền thứ hai có cùng diện tích với miền thứ nhất.
:::

::: hint exr:are-harmonic
$H_n$ là tổng trái của $\frac1x$ trên $[1, n + 1]$ với các dải có độ rộng 1, và $H_n - 1$ là tổng phải trên $[1, n]$.
:::

::: solution exr:are-harmonic
Hàm số $\frac1x$ nghịch biến, nên theo @prop:are-between tổng trái trên $[1, n + 1]$ ít nhất bằng diện tích: $H_n \ge \ln(n + 1)$. Nó lớn hơn hẳn, vì hình chữ nhật đầu tiên nhô lên trên đường cong. Tổng phải trên $[1, n]$ nhiều nhất bằng diện tích: $\frac12 + \dots + \frac1n \le \ln n$, nên $H_n \le 1 + \ln n$. Cho trước một mức $M$, ta có $\ln(n + 1) > M$ khi $n + 1 > e^M$, nên $H_n \to \infty$. Với $n = 1000$: $6.909 < H_{1000} \le 7.908$. Thực ra $H_{1000} = 7.485$.
:::

::: hint exr:are-circle
Hàm số nghịch biến trên $[0, 1]$ từ 1 xuống 0, nên khoảng cách giữa các tổng là $\frac1n$, và với $\pi$ nó là $\frac4n$.
:::

::: solution exr:are-circle
Các giá trị tại $\frac14, \frac12, \frac34, 1$ là $0.9682, 0.8660, 0.6614, 0$. Vậy $R_4 = \frac14 \cdot 2.4956 = 0.6239$ và $L_4 = R_4 + \frac14 = 0.8739$. Nhân với 4 ta được $2.496 < \pi < 3.496$. Khoảng cách với $\pi$ là $\frac4n \le 0.01$ khi $n \ge 400$. Đồ thị uốn xuống dưới, nên tổng điểm giữa quá lớn nhưng gần hơn nhiều: $4M_4 = 3.184$ và $4M_{20} = 3.1454$. Ở đây sai số của nó co lại chậm hơn $\frac{1}{n^2}$, vì đường tròn có một tiếp tuyến thẳng đứng tại $x = 1$.
:::

::: hint exr:are-exp
Tổng phải là $h\left(e^h + e^{2h} + \dots + e^{nh}\right)$, một cấp số nhân có công bội $e^h$. Với giới hạn, @prop:enum-chord kẹp $e^h$ và $\frac{e^h - 1}{h}$.
:::

::: solution exr:are-exp
Với $h = \frac1n$, $R_n = h \sum_{k=1}^{n} e^{kh} = h\,e^h \cdot \frac{e^{nh} - 1}{e^h - 1} = (e - 1) \cdot \frac{h\,e^h}{e^h - 1}$, vì $e^{nh} = e$. Theo @prop:enum-chord, với $n \ge 2$, $1 + h < e^h < \frac{1}{1 - h}$, nên $e^h \to 1$ theo định lý kẹp. Ngoài ra $1 < \frac{e^h - 1}{h} < \frac{1}{1 - h}$, nên $\frac{e^h - 1}{h} \to 1$. Theo @thm:sql-rules, $R_n \to (e - 1) \cdot \frac{1}{1} = e - 1$. Tổng trái là $R_n - (e - 1)h$, có cùng giới hạn, nên diện tích là $e - 1$. Hàm diện tích từ 0 là $e^x - 1$, và theo @thm:are-slope-height hệ số góc của nó tại $x$ là $e^x$, độ cao của đường cong.
:::
