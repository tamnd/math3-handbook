---
title: "Đồ thị của một lôgarit"
source: content/S18-exponentials-and-logarithms/07-logarithms/04-logd-graphs.md
source_hash: "ab7d5f72"
translator: agent
reviewed_by: ""
---

Với một cơ số $b$ cố định, mọi số dương $x$ đều có một lôgarit $\log_b x$. Vậy lôgarit là một hàm số của $x$, và nó có một đồ thị. Trong mục này ta vẽ đồ thị đó như ảnh đối xứng của đồ thị của $b^x$.

## Lôgarit như một hàm số ngược

::: definition def:logd-function (Hàm số lôgarit)
Cho $b > 0$ với $b \ne 1$. **Hàm số lôgarit** cơ số $b$ là hàm số $x \mapsto \log_b x$, với tập xác định gồm mọi số $x > 0$.
:::

Theo @thm:expf-shape hàm số $f(x) = b^x$ là đơn ánh, và theo @thm:expf-range tập giá trị của nó là tập hợp mọi số dương. Vậy $f$ có [[inverse-of-function|hàm số ngược]] $f^{-1}$, với tập xác định gồm mọi số dương (@def:finv-inverse). Với $y > 0$, $f^{-1}(y)$ là số $x$ với $b^x = y$, và đó là $\log_b y$. Vậy hàm số lôgarit là hàm số ngược của hàm số mũ.

::: theorem thm:logd-inverse (Lôgarit là hàm số ngược của lũy thừa)
Cho $b > 0$ với $b \ne 1$, và cho $f(x) = b^x$. Khi đó $f^{-1}(x) = \log_b x$ với mọi $x > 0$, và:

1. [[function-domain|tập xác định]] của $\log_b$ là tập hợp mọi số dương;
2. [[function-range|tập giá trị]] của $\log_b$ là tập hợp mọi số thực;
3. đồ thị của $y = \log_b x$ là ảnh đối xứng của đồ thị của $y = b^x$ qua đường thẳng $y = x$;
4. khi $b > 1$ hàm số $\log_b$ đồng biến, và khi $0 < b < 1$ nó nghịch biến.
:::

::: proof
Khẳng định đầu tiên là lập luận ở trên. Tập xác định của $f^{-1}$ là tập giá trị của $f$, tức là tập hợp mọi số dương theo @thm:expf-range. Tập giá trị của $f^{-1}$ là tập xác định của $f$, tức là tập hợp mọi số thực: mọi số thực $t$ đều là lôgarit $\log_b b^t$ (@prop:logd-cancel). Phần 3 là @thm:finv-mirror. Với phần 4, $f$ đồng biến khi $b > 1$ (@thm:expf-shape) và nghịch biến khi $0 < b < 1$, và hàm số ngược của một hàm số đồng biến hoặc nghịch biến có cùng tính chất đó (@prop:finv-increasing).
:::

@fig:logd-mirror cho thấy phép đối xứng với cơ số 2. Điểm $(3, 8)$ trên đồ thị của $2^x$ trở thành điểm $(8, 3)$ trên đồ thị của $\log_2 x$. Điểm $(0, 1)$ trở thành $(1, 0)$. Tiệm cận ngang $y = 0$ của $2^x$ ở đầu bên trái trở thành một đường thẳng đứng $x = 0$ ở phía dưới.

::: figure fig:logd-mirror {fig=s18-logd-mirror width=0.6}
Đồ thị của $y = 2^x$ và $y = \log_2 x$ đối xứng nhau qua đường nét đứt $y = x$. Các điểm $(0, 1)$, $(1, 2)$ và $(2, 4)$ trên đồ thị thứ nhất ứng với các điểm $(1, 0)$, $(2, 1)$ và $(4, 2)$ trên đồ thị thứ hai.
:::

Phần 4 có ích cho các bất đẳng thức. Khi $b > 1$ và $0 < u < v$ ta có $\log_b u < \log_b v$, còn khi $0 < b < 1$ thứ tự bị đảo lại. Chẳng hạn, $\log_2 5 < \log_2 8 = 3$, và $\log_{1/2} 5 > \log_{1/2} 8 = -3$.

## Tiệm cận và sự tăng chậm

::: proposition prop:logd-asymptote (Đi xuống dọc trục y, đi lên chậm chạp)
Cho $b > 1$, và cho $n$ là một số tự nhiên. Khi đó $\log_b x < -n$ với mọi $x$ thỏa mãn $0 < x < b^{-n}$, và $\log_b x > n$ với mọi $x > b^n$.
:::

::: proof
Cho $0 < x < b^{-n}$. Vì $\log_b$ đồng biến (@thm:logd-inverse), $\log_b x < \log_b b^{-n} = -n$. Tương tự, $x > b^n$ cho $\log_b x > \log_b b^n = n$.
:::

Vậy ở gần trục $y$, đồ thị của $\log_b x$ đi xuống thấp hơn mọi số. Trục $y$ là một [[vertical-asymptote|tiệm cận đứng]] của đồ thị, chỉ từ phía bên phải, vì tập xác định không chứa $x \le 0$ nào (so sánh với @def:rfn-vertical). Ở phía bên phải, đồ thị đi lên cao hơn mọi số, nên nó không có tiệm cận ngang. Nhưng nó đi lên chậm. Để đạt độ cao $n$, đồ thị của $\log_2 x$ phải đi ra tới $x = 2^n$. @fig:logd-slow cho thấy $\log_2 x$ chỉ bằng 10 tại $x = 1024$. Lôgarit thập phân chỉ bằng 6 tại một triệu.

::: figure fig:logd-slow {fig=s18-logd-slow width=1}
Sự tăng chậm của lôgarit. (a) Đồ thị của $y = \log_2 x$ với $0 < x \le 1100$. Nó chỉ đạt độ cao 10 tại $x = 1024$. (b) Gần trục $y$ cũng đồ thị đó đi xuống rất dốc, qua $\left(\frac{1}{2}, -1\right)$ và $\left(\frac{1}{16}, -4\right)$. Nó đạt $-10$ tại $x = \frac{1}{1024}$.
:::

::: pitfall pit:logd-ceiling
Một học sinh nhìn @fig:logd-slow và nói: “Đồ thị của $\log_2 x$ bằng phẳng dần, nên nó luôn ở dưới một mức trần nào đó, chẳng hạn 12.” Điều này sai. Theo @prop:logd-asymptote, $\log_2 x > 12$ với mọi $x > 2^{12} = 4096$, và tương tự với mọi độ cao. Tăng chậm không có nghĩa là có mức trần.
:::

## Họ các lôgarit

@fig:logd-family cho thấy các lôgarit cơ số 2, $e$, 10 và $\frac{1}{2}$. Mọi đồ thị đều đi qua $(1, 0)$, vì $\log_b 1 = 0$, và qua $(b, 1)$, vì $\log_b b = 1$. Cơ số càng lớn thì đồ thị càng thoải khi $x > 1$.

::: figure fig:logd-family {fig=s18-logd-family width=0.85}
Đồ thị của $y = \log_2 x$, $y = \ln x$, $y = \log x$ và $y = \log_{1/2} x$. Tất cả đều đi qua $(1, 0)$. Đồ thị của $\log_{1/2} x$ là ảnh đối xứng của đồ thị của $\log_2 x$ qua trục $x$.
:::

::: proposition prop:logd-flip (Cơ số 1/b)
Cho $b > 0$ với $b \ne 1$. Khi đó $\log_{1/b} x = -\log_b x$ với mọi $x > 0$.
:::

::: proof
Đặt $t = -\log_b x$. Khi đó $\left(\frac{1}{b}\right)^t = b^{-t} = b^{\log_b x} = x$, theo @prop:logd-cancel. Vậy $t$ là số mũ biến $\frac{1}{b}$ thành $x$, tức là $t = \log_{1/b} x$.
:::

Vậy đồ thị của $\log_{1/b} x$ là ảnh của đồ thị của $\log_b x$ qua [[reflection-x-axis|phép đối xứng qua trục hoành]] (@thm:tr-mirror-x). Đặc biệt, mọi hàm số lôgarit với cơ số nằm giữa 0 và 1 đều nghịch biến, với cùng tập xác định, tập giá trị và tiệm cận.

## Đồ thị được dịch chuyển

Các phép dịch chuyển của S17 tác động lên lôgarit như lên mọi đồ thị. Đồ thị của $y = \log_2 (x - 3)$ là đồ thị của $\log_2 x$ được dịch sang phải 3 đơn vị. Tập xác định của nó là $x > 3$, và tiệm cận đứng của nó là đường thẳng $x = 3$.

::: example ex:logd-shift
Tìm tập xác định, tiệm cận và hai điểm của $g(x) = \log_2 (x - 3) + 1$.

Lôgarit cần $x - 3 > 0$, nên tập xác định là $x > 3$, và tiệm cận là đường thẳng $x = 3$. Tại $x = 4$, $g(4) = \log_2 1 + 1 = 1$. Tại $x = 7$, $g(7) = \log_2 4 + 1 = 3$. Đồ thị là đồ thị của $\log_2 x$ được dịch sang phải 3 đơn vị và lên trên 1 đơn vị (@fig:logd-shift). Nó cắt trục $x$ ở đâu? Ta cần $\log_2 (x - 3) = -1$, nên $x - 3 = \frac{1}{2}$ và $x = 3.5$.
:::

::: figure fig:logd-shift {fig=s18-logd-shift width=0.85}
Đồ thị của $y = \log_2 x$ và đồ thị được dịch chuyển $y = \log_2 (x - 3) + 1$, với tiệm cận $x = 3$. Các điểm $(1, 0)$ và $(4, 2)$ chuyển thành $(4, 1)$ và $(7, 3)$. Đồ thị được dịch chuyển cắt trục $x$ tại $x = 3.5$.
:::

::: check chk:logd-graphs
1. Cho biết tập xác định và tập giá trị của $y = \log_5 x$. Đồ thị của nó đi qua điểm nào có độ cao 1?
2. Số nào lớn hơn, $\log_3 10$ hay $\log_3 9$? Số nào lớn hơn, $\log_{1/3} 10$ hay $\log_{1/3} 9$?
3. Tìm tập xác định và tiệm cận của $y = \log (x + 2)$.
4. Với những $x$ nào thì $\log_2 x > 20$?
:::
