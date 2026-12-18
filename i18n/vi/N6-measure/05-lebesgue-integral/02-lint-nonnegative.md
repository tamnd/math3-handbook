---
title: Hàm không âm
source: content/N6-measure/05-lebesgue-integral/02-lint-nonnegative.md
source_hash: "e344eaa4"
translator: agent
reviewed_by: ""
---

Một hàm như $f(x) = x$ trên $[0, 1]$ nhận vô hạn giá trị, nên nó không phải hàm đơn giản. Nhưng có nhiều hàm đơn giản nằm dưới nó, và tích phân của chúng là những ước lượng dưới của diện tích dưới $f$. Trong @fig:lint-sup, ba hàm như vậy tăng dần để lấp đầy diện tích. Tích phân của $f$ là ước lượng dưới tốt nhất trong số này.

::: figure fig:lint-sup {fig=n6-lint-sup width=0.8}
Hàm $f(x) = 1 + \sin(3x)/2 + x/4$ trên $[0, 3]$ và các hàm bậc thang $\varphi_1 \le \varphi_2 \le \varphi_3$ của @thm:mfn-simple-approx nằm dưới nó, vẽ đậm dần khi $n$ tăng. Mỗi hàm bậc thang lấp đầy thêm một phần diện tích dưới $f$. Tích phân của chúng khoảng $2.77$, $4.07$ và $4.27$, còn diện tích dưới $f$ khoảng $4.44$.
:::

## Định nghĩa

::: definition def:lint-nonnegative (Tích phân của một hàm không âm)
Cho $f : X \to [0, \infty]$ đo được trên một không gian độ đo $(X, \mathcal{A}, \mu)$. **Tích phân theo μ** của $f$ là
$$ \int f \, d\mu = \sup \Big\{ \int \varphi \, d\mu : \varphi \text{ đơn giản}, \ 0 \le \varphi \le f \Big\} \in [0, \infty] . $$
:::

Ta cũng viết $\int_X f \, d\mu$ hoặc $\int f(x) \, d\mu(x)$, và với độ đo Lebesgue thì viết $\int f \, dm$ hoặc $\int f(x) \, dx$. Nếu $f$ là hàm đơn giản thì cận trên đúng đạt được tại $\varphi = f$, theo phần 3 của @prop:lint-well-defined, nên hai định nghĩa trùng nhau. Hai quy tắc suy ra ngay. Nếu $0 \le f \le g$ thì mỗi hàm đơn giản $\varphi \le f$ cũng nằm dưới $g$, nên $\int f \, d\mu \le \int g \, d\mu$. Với một hằng số $c > 0$, các hàm đơn giản nằm dưới $cf$ là các hàm $c\varphi$ với $\varphi \le f$, nên $\int cf \, d\mu = c \int f \, d\mu$.

Định nghĩa ở dạng này khó dùng: cận trên đúng chạy trên một họ lớn. Định lý sau nói rằng chỉ một dãy là đủ.

## Bổ đề chính

::: theorem thm:lint-simple-increasing (Các hàm đơn giản tăng đạt tới tích phân)
Cho $\varphi_1 \le \varphi_2 \le \dots$ là các hàm đơn giản với $\varphi_n \ge 0$, và cho $\varphi_n(x) \to f(x)$ với mỗi $x \in X$. Khi đó
$$ \int \varphi_n \, d\mu \uparrow \int f \, d\mu . $$
:::

::: proof
Hàm $f$ đo được theo @thm:mfn-limits. Các tích phân $\int \varphi_n$ tăng và không vượt quá $\int f$, nên chúng có một giới hạn $L \le \int f$.

Cho chiều ngược lại, cố định một hàm đơn giản $\psi$ với $0 \le \psi \le f$ và một số $t \in (0, 1)$. Đặt $E_n = \{x : \varphi_n(x) \ge t \psi(x)\}$. Các tập này đo được, và chúng tăng theo $n$, vì các $\varphi_n$ tăng. Hợp của chúng là $X$. Thật vậy, nếu $\psi(x) = 0$ thì $x \in E_1$. Nếu $\psi(x) > 0$ thì $t \psi(x) < \psi(x) \le f(x)$, và $\varphi_n(x) \to f(x)$, nên $\varphi_n(x) \ge t \psi(x)$ với $n$ đủ lớn.

Vì $\varphi_n \ge t \psi \mathbf{1}_{E_n}$, các phần 2 và 3 của @prop:lint-well-defined cho
$$ \int \varphi_n \, d\mu \ge t \int \psi \mathbf{1}_{E_n} \, d\mu = t \, \nu(E_n) , $$
trong đó $\nu(E) = \int \psi \mathbf{1}_E \, d\mu$ là độ đo của @sec:lint-simple. Theo tính liên tục của $\nu$ (@thm:salg-continuity), $\nu(E_n) \to \nu(X) = \int \psi \, d\mu$. Vậy $L \ge t \int \psi \, d\mu$. Cho $t \to 1$, rồi lấy cận trên đúng theo $\psi$: $L \ge \int f \, d\mu$.
:::

Số $t < 1$ là quan trọng. Không có nó, các tập $\{\varphi_n \ge \psi\}$ không nhất thiết tăng tới $X$: với $\varphi_n = (1 - \frac1n) \mathbf{1}_{[0, 1]}$ và $\psi = \mathbf{1}_{[0, 1]}$, mỗi tập này đều bỏ sót $[0, 1]$.

Với các hàm bậc thang của @thm:mfn-simple-approx, định lý cho một cách tính. Với $f(x) = x$ trên $[0, 1]$, hàm bậc thang $\varphi_n$ có giá trị $k 2^{-n}$ trên $[k 2^{-n}, (k + 1) 2^{-n})$ với $0 \le k < 2^n$, nên
$$ \int \varphi_n \, dm = \sum_{k=0}^{2^n - 1} \frac{k}{2^n} \cdot \frac{1}{2^n} = \frac{(2^n - 1) 2^n}{2 \cdot 4^n} = \frac{1 - 2^{-n}}{2} \to \frac12 . $$
Vậy $\int_{[0, 1]} x \, dx = \frac12$, như trong N1, và các tổng tiến tới nó từ phía dưới, đúng như định lý nói.

## Tính cộng tính

Cận trên đúng trong @def:lint-nonnegative không cho thấy ngay rằng tích phân của một tổng bằng tổng các tích phân. Bổ đề chính cho thấy điều đó.

::: theorem thm:lint-additive (Tính cộng tính)
Cho $f, g : X \to [0, \infty]$ đo được. Khi đó $\int (f + g) \, d\mu = \int f \, d\mu + \int g \, d\mu$.
:::

::: proof
Gọi $\varphi_n$ và $\psi_n$ là các hàm bậc thang của $f$ và $g$ theo @thm:mfn-simple-approx. Các hàm đơn giản $\varphi_n + \psi_n$ tăng và tiến tới $f + g$ tại mỗi điểm. Dùng @thm:lint-simple-increasing ba lần và phần 2 của @prop:lint-well-defined,
$$ \int (f + g) \, d\mu = \lim_n \int (\varphi_n + \psi_n) \, d\mu = \lim_n \int \varphi_n \, d\mu + \lim_n \int \psi_n \, d\mu = \int f \, d\mu + \int g \, d\mu . $$
:::

Bằng quy nạp, tích phân của một tổng hữu hạn các hàm đo được không âm bằng tổng các tích phân của chúng. Chương 6 đi từ tổng hữu hạn tới chuỗi, và từ các hàm bậc thang tới một dãy tăng bất kỳ. Đó là định lý hội tụ đơn điệu, và chứng minh của nó bắt đầu từ @thm:lint-simple-increasing.

::: check chk:lint-nonnegative
1. Tính $\int \varphi_n \, dm$ cho các hàm bậc thang của $f(x) = 2x$ trên $[0, 1]$, và giới hạn của chúng.
2. Cho $f \ge 0$ đo được với $\int f \, d\mu = 0$, và cho $g$ đo được với $0 \le g \le f$. Tìm $\int g \, d\mu$.
3. Cho $\varphi_n = \mathbf{1}_{[0, n]}$ trên $\mathbb{R}$. @thm:lint-simple-increasing nói gì về $\int \mathbf{1}_{[0, \infty)} \, dm$?
:::
