---
title: "Hai đầu của đồ thị"
source: content/S17-functions-and-graphs/10-polynomial-graphs/01-pgr-ends.md
source_hash: "d5b9a5b2"
translator: agent
reviewed_by: ""
---

Ở xa gốc tọa độ, đồ thị của một đa thức trông giống đồ thị của hạng tử cao nhất của nó. Trong mục này ta nói điều đó một cách chính xác. Ta tìm một số mà vượt quá nó các hạng tử còn lại không thể làm đổi dấu, và ta đọc hai đầu của đồ thị từ bậc và dấu của hệ số cao nhất.

## Các đầu vào lớn

Lấy $p(x) = x^3 - 4x^2 + x + 6$. Với $x = 10$ các hạng tử là $1000$, $-400$, $10$ và $6$. Với $x = 100$ chúng là $1\,000\,000$, $-40\,000$, $100$ và $6$. Lập phương thắng: tổng chia cho lập phương bằng $0.616$ với $x = 10$ và khoảng $0.96$ với $x = 100$, và thương này càng gần 1 khi $x$ tăng. Bổ đề sau cho biết hạng tử cao nhất thắng đến mức nào.

::: lemma lem:pgr-tail (Hạng tử cao nhất thắng)
Cho $p(x) = a_n x^n + a_{n - 1} x^{n - 1} + \dots + a_1 x + a_0$ với $n \ge 1$ và $a_n \ne 0$. Gọi $C$ là số lớn nhất trong các số $\left|\frac{a_k}{a_n}\right|$ với $k = 0, 1, \dots, n - 1$, và gọi $R$ là số lớn hơn trong hai số 1 và $2nC$. Khi đó với mọi $x$ có $|x| \ge R$,
$$ p(x) = a_n x^n \big(1 + r(x)\big) \quad \text{với} \quad |r(x)| \le \tfrac12. $$
Vậy $p(x)$ cùng dấu với $a_n x^n$, và $|p(x)| \ge \frac12 |a_n| \, |x|^n$.
:::

::: proof
Cho $|x| \ge R$. Khi đó $x \ne 0$, và ta có thể đặt nhân tử $a_n x^n$ ra ngoài:
$$ p(x) = a_n x^n \left(1 + \frac{a_{n - 1}}{a_n} \cdot \frac1x + \frac{a_{n - 2}}{a_n} \cdot \frac1{x^2} + \dots + \frac{a_0}{a_n} \cdot \frac1{x^n}\right). $$
Gọi tổng đứng sau số 1 là $r(x)$. Nó có $n$ số hạng dạng $\frac{a_k}{a_n} \cdot \frac{1}{x^{n - k}}$ với $n - k \ge 1$. Vì $|x| \ge 1$, ta có $|x|^{n - k} \ge |x|$, nên mỗi số hạng có giá trị tuyệt đối không quá $\frac{C}{|x|}$. Theo bất đẳng thức tam giác, $|r(x)| \le \frac{nC}{|x|}$. Vì $|x| \ge 2nC$, số này không quá $\frac12$. Khi đó $1 + r(x)$ nằm giữa $\frac12$ và $\frac32$. Nó dương, nên $p(x)$ cùng dấu với $a_n x^n$, và $|p(x)| = |a_n x^n| \, |1 + r(x)| \ge \frac12 |a_n| \, |x|^n$.
:::

Với $p(x) = x^3 - 4x^2 + x + 6$ ta được $C = 6$ và $R = 2 \cdot 3 \cdot 6 = 36$. Cận này rất rộng rãi: $p$ đã dương ngay khi $x > 3$. Nhưng nó đúng với mọi đa thức, và nó không cần hình vẽ nào.

## Dáng điệu ở hai đầu

Ta nói $p(x)$ dần tới vô cùng khi $x$ dần tới vô cùng nếu $p(x)$ trở nên lớn hơn mọi số cho trước với mọi $x$ đủ lớn. Bằng ký hiệu, $p(x) \to \infty$ khi $x \to \infty$. Tương tự, $p(x) \to -\infty$ có nghĩa là $p(x)$ trở nên nhỏ hơn mọi số âm cho trước.

::: definition def:pgr-end-behaviour (Dáng điệu ở hai đầu)
Dáng điệu ở hai đầu của một hàm số $f$ mô tả các giá trị của nó khi $x$ dương và lớn, và khi $x$ âm và có giá trị tuyệt đối lớn. Với một đa thức, nó cho biết ở mỗi đầu $f(x) \to \infty$ hay $f(x) \to -\infty$.
:::

**Dáng điệu ở hai đầu** là một khẳng định về hai đầu của đồ thị: ở đầu phải đồ thị hướng lên hay hướng xuống, và ở đầu trái đồ thị hướng lên hay hướng xuống.

::: theorem thm:pgr-ends (Hai đầu của một đa thức)
Cho $p$ có bậc $n \ge 1$ và hệ số cao nhất $a_n$.

1. Nếu $a_n > 0$, thì $p(x) \to \infty$ khi $x \to \infty$. Nếu $a_n < 0$, thì $p(x) \to -\infty$ khi $x \to \infty$.
2. Nếu $n$ chẵn, đầu trái đi cùng hướng với đầu phải. Nếu $n$ lẻ, đầu trái đi ngược hướng.
:::

::: proof
Gọi $R$ là số trong @lem:pgr-tail. Với $x \ge R$ số $x^n$ dương, nên $p(x)$ cùng dấu với $a_n$. Ngoài ra $|p(x)| \ge \frac12 |a_n| x^n \ge \frac12 |a_n| x$, vì $x \ge 1$. Với mọi số $M > 0$ cho trước, số này lớn hơn $M$ với mọi $x$ lớn hơn cả $R$ lẫn $\frac{2M}{|a_n|}$. Điều này chứng minh phần 1.

Với $x \le -R$, dấu của $x^n$ là $+$ khi $n$ chẵn và $-$ khi $n$ lẻ. Vậy $p(x)$ cùng dấu với $a_n$ khi $n$ chẵn, và trái dấu khi $n$ lẻ. Bất đẳng thức $|p(x)| \ge \frac12 |a_n| \, |x|$ lại làm cho $|p(x)|$ lớn tùy ý. Điều này chứng minh phần 2.
:::

@fig:pgr-ends cho thấy bốn trường hợp. Một đa thức bậc lẻ hướng lên ở một đầu và hướng xuống ở đầu kia. Một đa thức bậc chẵn đi cùng một hướng ở cả hai đầu.

::: figure fig:pgr-ends {fig=s17-pgr-ends width=1}
Bốn kiểu dáng điệu ở hai đầu. (a) Bậc chẵn, hệ số cao nhất dương: hướng lên ở cả hai đầu. (b) Bậc chẵn, hệ số cao nhất âm: hướng xuống ở cả hai đầu. (c) Bậc lẻ, hệ số cao nhất dương: đầu trái hướng xuống, đầu phải hướng lên. (d) Bậc lẻ, hệ số cao nhất âm: đầu trái hướng lên, đầu phải hướng xuống.
:::

::: corollary cor:pgr-odd-root (Bậc lẻ cho một lần đổi dấu)
Một đa thức bậc lẻ nhận một giá trị dương và một giá trị âm.
:::

::: proof
Theo @thm:pgr-ends, các giá trị ở hai đầu trái dấu nhau khi $|x|$ lớn.
:::

Trong Mục 3 ta sẽ thấy rằng một lần đổi dấu cho một nghiệm. Vậy mọi đa thức bậc lẻ đều có một nghiệm thực. Một đa thức bậc chẵn có thể không có nghiệm thực nào: $x^2 + 1$ không có nghiệm.

## Hạng tử cao nhất của một tích

Một đa thức thường được cho dưới dạng tích của các nhân tử. Ta không cần khai triển nó để tìm dáng điệu ở hai đầu.

::: proposition prop:pgr-leading-product (Hạng tử cao nhất của một tích)
Hạng tử cao nhất của một tích các đa thức khác đa thức không là tích các hạng tử cao nhất của chúng.
:::

::: proof
Cho $p = a x^m + (\text{các hạng tử bậc thấp hơn})$ và $q = b x^k + (\text{các hạng tử bậc thấp hơn})$ với $a \ne 0$ và $b \ne 0$. Khi ta nhân ra, hạng tử $ab x^{m + k}$ đến từ hai hạng tử cao nhất. Mọi tích khác của một hạng tử của $p$ với một hạng tử của $q$ đều có bậc nhỏ hơn $m + k$. Vì $ab \ne 0$, hạng tử cao nhất của $pq$ là $ab x^{m + k}$. Với nhiều nhân tử hơn, ta dùng bước này lặp đi lặp lại.
:::

::: example ex:pgr-ends-examples (Đọc hai đầu)
(a) $p(x) = -2x^3 + x^2 + 5$. Bậc là 3 và $a_3 = -2 < 0$. Vậy $p(x) \to -\infty$ khi $x \to \infty$ và $p(x) \to \infty$ khi $x \to -\infty$: đầu trái hướng lên, đầu phải hướng xuống.

(b) $q(x) = (1 - x)(x + 2)^2$. Các hạng tử cao nhất của các nhân tử là $-x$ và $x^2$, nên hạng tử cao nhất của $q$ là $-x^3$. Hai đầu giống như ở (a).

(c) $r(x) = x^2(3 - x)(2x - 1)^3$. Hạng tử cao nhất là $x^2 \cdot (-x) \cdot (2x)^3 = -8x^6$. Bậc chẵn và hệ số cao nhất âm: hướng xuống ở cả hai đầu.
:::

## Nhìn từ xa

@fig:pgr-zoom cho thấy $p(x) = x^3 - 4x^2 + x + 6 = (x + 1)(x - 2)(x - 3)$ và đường bậc ba $y = x^3$ trong hai khung nhìn. Gần gốc tọa độ chúng khác nhau nhiều: $p$ có ba nghiệm và hai chỗ đổi chiều. Trong một khung nhìn lớn hơn nhiều, hai đồ thị gần như trùng nhau. @lem:pgr-tail cho ta lý do: ở đó $p(x)$ nằm giữa $\frac12 x^3$ và $\frac32 x^3$, và thật ra gần $x^3$ hơn nhiều.

::: figure fig:pgr-zoom {fig=s17-pgr-zoom width=1}
(a) Gần gốc tọa độ, $y = (x + 1)(x - 2)(x - 3)$ (nét liền) và $y = x^3$ (nét đứt) trông khác nhau. (b) Trong khung nhìn từ $-40$ đến $40$, với các giá trị tính bằng nghìn, hai đồ thị gần như là cùng một đường cong.
:::

::: pitfall pit:pgr-ends-middle (Hai đầu không cho biết phần giữa)
Dáng điệu ở hai đầu không cho biết gì về phần giữa của đồ thị. Các đa thức $x^4$ và $x^4 - 10x^2 + 9 = (x^2 - 1)(x^2 - 9)$ có cùng hai đầu: hướng lên ở cả hai đầu. Đa thức thứ nhất có một nghiệm, là 0. Đa thức thứ hai có bốn nghiệm, $\pm 1$ và $\pm 3$, và nó hai lần lặn xuống dưới trục $x$. Để vẽ phần giữa ta cần các nghiệm, và các mục tiếp theo.
:::

::: check chk:pgr-ends
1. Cho biết dáng điệu ở hai đầu của $5 - 3x + x^4$, của $7x - 2x^5$ và của $(2 - x)^3 (x + 1)$.
2. Với $p(x) = 2x^3 - 6x^2 + 4$, hãy tìm các số $C$ và $R$ của @lem:pgr-tail. Bổ đề cho biết gì về dấu của $p(-7)$?
3. Một đa thức hướng lên ở cả hai đầu. Bậc của nó có thể là 5 không? Nó có thể không có nghiệm thực nào không? Hãy cho một ví dụ hoặc một lý do.
:::
