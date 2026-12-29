---
title: "Bài tập"
source: content/D15-randomized-algorithms/02-balls-into-bins/exercises.md
source_hash: "f472c8a1"
translator: agent
reviewed_by: ""
---

::: exercise exr:bins-empty-twenty {level=1}
Bỏ $m = 20$ viên bi vào $n = 20$ hộp. Dùng @prop:bins-empty để tìm số hộp rỗng kỳ vọng, và so sánh nó với $n/e$. Từ @exr:bins-one-minus-x, hãy giải thích vì sao trung bình này nhỏ hơn $n/e$. Trong lần chạy của @ex:bins-twenty với một lựa chọn, bao nhiêu hộp vẫn rỗng?
:::

::: exercise exr:bins-pairs {level=1}
Bỏ $m$ viên bi vào $n$ hộp. Chứng minh rằng số cặp viên bi kỳ vọng ở cùng một hộp là $\binom{m}{2}/n$. Tìm giá trị với $m = n = 20$, và so sánh nó với lần chạy của @ex:bins-twenty. Với $23$ người và $365$ ngày, tìm số cặp kỳ vọng trùng ngày sinh. Vì sao số này lớn hơn xác suất $0.5073$ của @sec:bins-opening?
:::

::: exercise exr:bins-thousand-coins {level=1}
Tung $N = 1000$ đồng xu cân đối, và gọi $X$ là số mặt ngửa. Hãy chặn $\mathbb{P}(X \ge 600)$ bằng @thm:bins-chernoff, bằng phần 1 của @cor:bins-chernoff-forms và bằng bất đẳng thức Hoeffding (@thm:hoeffding). Giá trị chính xác là $1.36423 \cdot 10^{-10}$. Cận nào tốt nhất, và vì sao?
:::

::: exercise exr:bins-one-minus-x {level=1}
Chứng minh rằng $1 - x \le e^{-x}$ với mọi số thực $x$. Suy ra rằng $(1 - \frac{1}{n})^n \le e^{-1}$ và $(1 - \frac{1}{n})^m \le e^{-m/n}$ với mọi số nguyên $n \ge 1$ và $m \ge 0$. Cũng chứng minh rằng $(1 - \frac{1}{n})^{n-1} \ge e^{-1}$ với $n \ge 2$.
:::

::: exercise exr:bins-median-good {level=1}
Cho $z_1, \dots, z_{2k+1}$ là các số thực, và giả sử hơn $k$ số trong chúng nằm trong đoạn $[\theta - \varepsilon, \theta + \varepsilon]$. Chứng minh rằng trung vị của chúng nằm trong đoạn này. Cho ví dụ năm số trong đó đúng hai số nằm trong $[-1, 1]$ và trung vị thì không.
:::

::: exercise exr:bins-chernoff-half {level=2}
Cho $\varphi(\delta) = (1 + \delta)\ln(1 + \delta) - \delta$, như trong @sec:bins-chernoff.

1. Chứng minh rằng $\varphi(\delta) < \delta^2/2$ với mọi $\delta > 0$. Vậy cận của @thm:bins-chernoff không bao giờ nhỏ bằng $e^{-\delta^2\mu/2}$.
2. Chứng minh rằng $\varphi(\delta) \ge \delta^2/(2 + \delta)$ với mọi $\delta \ge 0$. Suy ra rằng $\mathbb{P}(X \ge (1 + \delta)\mu) \le e^{-\delta^2\mu/(2 + \delta)}$ với mọi $\delta > 0$, và so sánh cận này với phần 1 của @cor:bins-chernoff-forms.
:::

::: exercise exr:bins-two-to-minus-r {level=2}
Cho $X$ và $\mu > 0$ như trong @thm:bins-chernoff, và đặt $R = c\mu$ với $c > 1$.

1. Từ @thm:bins-chernoff, chứng minh trong một dòng rằng $\mathbb{P}(X \ge R) \le 2^{-R}$ đã đúng khi $c \ge 2e$, một điều kiện yếu hơn điều kiện trong phần 2 của @cor:bins-chernoff-forms.
2. Chứng minh rằng cận của @thm:bins-chernoff với $\mu_H = \mu$ nhiều nhất là $2^{-R}$ khi và chỉ khi $c\ln(c/2) - c + 1 \ge 0$. Tìm $c$ nhỏ nhất như vậy đến ba chữ số thập phân.
:::

::: exercise exr:bins-bounded-chernoff {level=2}
Cho $X_1, \dots, X_N$ là các biến ngẫu nhiên độc lập nhận giá trị trong đoạn $[0, 1]$, không chỉ trong $\{0, 1\}$. Đặt $X = X_1 + \dots + X_N$ và $\mu = \mathbb{E}X > 0$. Dùng tính lồi của $x \mapsto e^{tx}$ để chứng minh rằng $\mathbb{E}[e^{tX_i}] \le 1 + \mathbb{E}[X_i](e^t - 1)$ với mọi số thực $t$. Suy ra rằng @thm:bins-chernoff và cả ba phần của @cor:bins-chernoff-forms đúng cho $X$.
:::

::: exercise exr:bins-heavy {level=2}
Cho $n \ge 3$, và cho $m$ là một số nguyên với $n\ln n \le m \le 2n\ln n$. Bỏ $m$ viên bi vào $n$ hộp như trong @def:bins-model. Dùng phần 2 của @cor:bins-chernoff-forms để chứng minh rằng tải lớn nhất nhỏ hơn $12\ln n$ với xác suất ít nhất là $1 - n^{-3}$. Vậy với các $m$ này, tải lớn nhất nhiều nhất là một hằng số nhân với tải trung bình $m/n$.
:::

::: exercise exr:bins-coupon-lower {level=2}
Cho $T$ là thời gian của @prop:bins-coupon-tail với $n \ge 1$ hộp. Viết $T = T_1 + \dots + T_n$, trong đó $T_i$ là số viên bi được bỏ trong lúc có đúng $i - 1$ hộp không rỗng. Chứng minh rằng các $T_i$ độc lập, và $T_i$ có phân phối hình học với tham số $(n - i + 1)/n$. Dùng @prop:dl-geometric-mean-variance và @thm:variance-of-sum để chứng minh $\operatorname{Var}T < \pi^2 n^2/6$. Sau đó dùng @thm:chebyshev-inequality để chứng minh rằng với mọi $c > 0$
$$ \mathbb{P}(T \le n\ln n - cn) \le \frac{\pi^2}{6c^2} . $$
:::

::: exercise exr:bins-compute {level=2 compute=true}
Viết một chương trình bỏ $n$ viên bi vào $n$ hộp với một lựa chọn và với hai lựa chọn, khi hòa thì lấy hộp được chọn đầu tiên. Với mỗi quy tắc, hãy thực hiện $10^4$ lần chạy cho $n = 10^3$ và $100$ lần chạy cho $n = 10^6$. Vậy mỗi quy tắc bỏ nhiều nhất $10^8$ viên bi. Ghi lại tỷ lệ các lần chạy ứng với mỗi tải lớn nhất, và nêu bộ sinh cùng hạt giống của bạn. So sánh các kết quả với @prop:bins-max-load-upper, @cor:bins-max-load-lower và @ex:bins-million.
:::

::: exercise exr:bins-poisson-increasing {level=2}
Cho $m \ge 1$ là một số nguyên, và cho $S$ có phân phối $\operatorname{Poisson}(m)$. Viết $a_k = \mathbb{P}(S = k)$.

1. Chứng minh rằng $a_{m+j}/a_{m-1-j} = \prod_{i=1}^{j} m^2/(m^2 - i^2)$ với $0 \le j \le m - 1$.
2. Suy ra rằng $\mathbb{P}(S \ge m) \ge \frac{1}{2}$.
3. Chứng minh phần 2 của @thm:bins-poisson khi $g$ không giảm.
:::

::: exercise exr:bins-two-n {level=2}
Bỏ $m = 2n$ viên bi vào $n \ge 3$ hộp với hai lựa chọn và một quy tắc phá hòa bất kỳ. Sửa chứng minh của @thm:bins-two-choices để chứng minh rằng tải lớn nhất nhiều nhất là $\lceil \log_2\log_2 n \rceil + 23$ với xác suất ít nhất là $1 - 2600\ln^4 n/n^2$. Bắt đầu các tầng tại $i = 22$ với $\beta_{22} = n/(4e)$, và dùng @eq:bins-step với $2n$ viên bi.
:::

::: exercise exr:bins-lower-constants {level=3}
Bài tập này chứng minh bất đẳng thức $k! \le n/(2e\ln n)$ với $n$ lớn, từ đó suy ra điều kiện @eq:bins-lower-condition trong chứng minh của @cor:bins-max-load-lower. Đặt $L = \ln n$, $\ell = \ln L$, $x = L/\ell$ và $k = \lceil x \rceil$, và giả sử $\ell \ge 3$, nghĩa là $n \ge e^{e^3}$.

1. Dùng cận $m! \le e\sqrt{m}(m/e)^m$ từ chứng minh của @thm:bins-poisson và $k \le x + 1$ để chứng minh $\ln k! \le (x + 1)\ln(x + 1) - x + \frac{1}{2}\ln(x + 1)$.
2. Chứng minh rằng $k! \le n/(2e\ln n)$ suy ra từ $x(1 + \ln\ell) \ge 2.5\ell + 3.2$.
3. Chứng minh bất đẳng thức này với mọi $\ell \ge 3$.
4. Chứng minh của @cor:bins-max-load-lower kiểm tra @eq:bins-lower-condition tại $n$ đầu tiên của mỗi khoảng các $n$ có cùng một $k$. Bằng một chương trình, hãy tìm $n$ đầu tiên của các khoảng ứng với $k = 4, 5, 6, 7$, và tìm mọi $n \ge 3$ mà tại đó @eq:bins-lower-condition sai.
:::

::: exercise exr:bins-left {level=3}
Cho $n \ge 4$ là số chẵn, và chia các hộp thành nửa trái $\{1, \dots, n/2\}$ và nửa phải. Mỗi viên bi chọn đều một hộp trong mỗi nửa, mọi lựa chọn độc lập, và đi vào hộp đã chọn có tải nhỏ hơn. Khi hòa, nó đi vào hộp bên trái. Chứng minh rằng @thm:bins-two-choices đúng cho quy tắc này, với cùng cận đó. Dùng bất đẳng thức $ab \le ((a + b)/2)^2$.
:::

::: exercise exr:bins-abku-lower {level=4}
Bài tập này chứng minh cận dưới cho hai lựa chọn, theo Azar, Broder, Karlin và Upfal [@azaretal1999]. Cho $n \ge 2^{13}$ là một lũy thừa của $2$. Bỏ $n$ viên bi vào $n$ hộp với hai lựa chọn như trong @def:bins-two-choices, với một quy tắc phá hòa bất kỳ. Chứng minh rằng tải lớn nhất ít nhất là $\log_2\log_2 n - 4$ với xác suất ít nhất là $1 - \log_2\log_2 n/n^2$. Dùng các bước sau.

1. Đặt $t_i = n(1 - 2^{-i})$, sao cho giai đoạn $i$ gồm các viên bi $t_i + 1, \dots, t_{i+1}$, tức là $n/2^{i+1}$ viên bi. Đặt $\gamma_0 = n$ và $\gamma_{i+1} = \gamma_i^2/(2^{i+3}n)$. Chứng minh rằng $\gamma_i = n\,2^{-(4 \cdot 2^i - i - 4)}$ và $\gamma_{i+1} \le \gamma_i/8$.
2. Gọi $F_i$ là biến cố $\nu_i(t_i) \ge \gamma_i$. Chứng minh rằng một viên bi mà cả hai hộp nó chọn có tải ít nhất là $i$, nhưng không phải cả hai có tải ít nhất là $i + 1$, nhận độ cao $i + 1$ với mọi quy tắc phá hòa. Suy ra rằng trên $F_i$, trong khi $\nu_{i+1}(t-1) < \gamma_{i+1}$, viên bi $t$ của giai đoạn $i$ nhận độ cao $i + 1$ với xác suất ít nhất là $q_i = (\gamma_i/n)^2/2$, khi biết quá khứ.
3. Định nghĩa các biến chỉ thị $Z_t$ cho các viên bi của giai đoạn $i$ sao cho $\mathbb{P}(Z_t = 1 \mid \text{quá khứ}) \ge q_i$ luôn đúng, và sao cho $F_i$ cùng với $\sum_t Z_t \ge \gamma_{i+1}$ kéo theo $F_{i+1}$. Áp dụng @lem:bins-domination cho $1 - Z_t$.
4. Chứng minh rằng phân phối nhị thức của bước 3 có trung bình $2\gamma_{i+1}$, và dùng phần 3 của @cor:bins-chernoff-forms để chứng minh $\mathbb{P}(F_i \setminus F_{i+1}) \le e^{-\gamma_{i+1}/4}$.
5. Gọi $i_1$ là số $i$ lớn nhất với $\gamma_i \ge 8\ln n$. Chứng minh $i_1 \ge \log_2\log_2 n - 4$, và hoàn thành chứng minh.
:::

::: exercise exr:bins-lean {level=2 lean=true}
Trong Lean, hãy chứng minh rằng $(1 - \frac{1}{n})^n \le e^{-1}$ với mọi số tự nhiên $n \ge 1$, tức là bất đẳng thức của @exr:bins-one-minus-x. Bạn có thể tìm một bổ đề của Mathlib, hoặc chứng minh nó từ $x + 1 \le e^x$.

```lean
import Mathlib.Tactic

theorem one_sub_inv_pow_le (n : ℕ) (hn : 1 ≤ n) :
    (1 - 1 / (n : ℝ)) ^ n ≤ Real.exp (-1) := by
  sorry
```
:::

## Cùng trao đổi

- Một người bạn nói rằng tải trung bình $m/n$ là tất cả những gì quan trọng khi chọn cỡ cho một bảng băm. Dùng @prop:bins-max-load-upper, @cor:bins-max-load-lower và các lần chạy của @ex:bins-million để giải thích điều mà trung bình không cho biết.
- Chứng minh của @thm:bins-two-choices cho cận $11$ với $n = 10^6$, nhưng các lần chạy cho thấy $4$. Chứng minh có vô dụng trong thực tế không? Nó cho biết điều gì mà các lần chạy không thể cho biết?
- *Dạy lại cho người khác.* Hãy giải thích bốn bước trong kế hoạch của @thm:bins-two-choices trên bảng trong mười phút. Trước hết hãy chỉ ra vì sao một viên bi vượt lên trên mức $i$ với xác suất $(\nu_i/n)^2$, rồi vì sao các bình phương làm cho số tầng nhỏ như vậy.
- Dự án: chạy Always-Go-Left của @sec:bins-known với $d = 2, 3, 4$ và quy tắc đều với cùng $d$, cho $n = 10^4$, $10^5$ và $10^6$, có ghi hạt giống. So sánh các tải lớn nhất với $\ln\ln n/(d\ln\varphi_d)$ và $\ln\ln n/\ln d$, và cho biết các hằng số cộng có vẻ là bao nhiêu.
