---
title: "Tính toán"
source: content/N23-special-functions-asymptotics-approximation/09-bessel-functions/09-bsfn-computing.md
source_hash: "f04ab5d1"
translator: agent
reviewed_by: ""
---

N4 tính $J_n(x)$ bằng chuỗi với $x$ nhỏ và bằng truy hồi lùi với mọi $x$ khác, và cảnh báo không nên dùng truy hồi tiến (@alg:frob-bessel, @pit:frob-forward-recurrence). Với khai triển Hankel, ta có phương pháp thứ ba. Mục này cho một quy tắc để chọn giữa các phương pháp trước khi phép tính bắt đầu, một chứng minh rằng cách đi lùi là đúng đắn, và các không điểm với độ chính xác đầy đủ. Các con số là kết quả của gói Go `examples/N23/bessel`.

## Ba phương pháp cho một hàm

Giả sử mục tiêu là một sai số tuyệt đối khoảng $10^{-14}$, trong số học với 53 chữ số nhị phân, trong đó một phép toán có sai số tương đối $2^{-53} \approx 1.1 \cdot 10^{-16}$. Đối với chuỗi và khai triển Hankel, ta biết các số hạng, nên có thể nói trước điều gì sẽ xảy ra:

1. *Chuỗi.* Chuỗi là tốt nếu $2^{-53}$ nhân với số hạng lớn nhất của nó không vượt quá $10^{-14}$. Đây là sai số làm tròn của số hạng ấy. Phần bị bỏ đi không gây vấn đề gì, vì chuỗi hội tụ.
2. *Khai triển Hankel.* Theo @prop:bsfn-hankel-bound, sai số sau $\ell$ số hạng không vượt quá $\sqrt{2/(\pi x)} \, |a_\ell(n)| \, x^{-\ell}$ nếu $\ell \ge n - \frac12$ và $\ell \ge 1$. Khai triển là tốt nếu số này không vượt quá $10^{-14}$ với một $\ell$ nào đó, và nếu $2^{-53}$ nhân với mỗi số hạng đứng trước số hạng ấy cũng không vượt quá $10^{-14}$.
3. *Truy hồi lùi.* Ta dùng cách này nếu cả hai cách trên đều không tốt.

@fig:bsfn-regions cho thấy lựa chọn của quy tắc.

::: figure fig:bsfn-regions {fig=n23-bsfn-regions width=0.85}
Ba phương pháp cho $J_n(x)$ với mục tiêu $10^{-14}$, được tính theo quy tắc trong bài với $0 \le n \le 40$ và $0 < x \le 60$. Ở phía dưới đường nét đứt $n = x$, truy hồi tiến cũng dùng được, nếu biết $J_0(x)$ và $J_1(x)$.
:::

Với $n = 0$, chuỗi là tốt cho đến $x = 7.69$, và khai triển Hankel là tốt từ $x = 14.39$ trở đi. Con số thứ hai tăng gần như $n^2$ với $n$ lớn, vì các số hạng có $k < n$ lúc đầu trở nên lớn rồi triệt tiêu nhau. Trong chương trình, phép thử cho khai triển Hankel chạy cùng lúc với phép lấy tổng. Ở đây `a` là $a_k(\nu) x^{-k}$, `c` là $\sqrt{2/(\pi x)}$, và `h` là tổng cho $H_\nu^{(1)}$.

```go file=examples/N23/bessel/bessel.go region=hankel
a, h, big := 1.0, complex(1, 0), 1.0
ik := complex(0, 1)
for k := 1.0; ; k++ {
    a *= (4*nu*nu - (2*k-1)*(2*k-1)) / (8 * k * x) // a_k(nu) / x^k
    if k >= math.Abs(nu)-0.5 && c*math.Abs(a) <= Tol {
        break // the bound holds and is small enough
    }
    if c*big*unit > Tol || k > 2*x+math.Abs(nu) {
        return 0, 0, false
    }
    h += ik * complex(a, 0)
    ik *= complex(0, 1)
    big = math.Max(big, math.Abs(a))
}
```

Quy tắc chỉ tính đến một lần làm tròn, còn một tổng có nhiều lần. Vì vậy ta đã so sánh chương trình với các hàm Bessel trong thư viện chuẩn của Go, tại $6642$ điểm với $0 \le n \le 40$ và $0 < x < 60$. Hiệu lớn nhất là $3.6 \cdot 10^{-14}$. Nếu $n$ và $x$ đều lớn thì không phương pháp nào trong ba phương pháp là nhanh. Khi đó người ta dùng các khai triển đúng đều với $n$ lớn, và @sec:sdpt-examples cho thấy trường hợp đơn giản nhất của chúng. Dạng tổng quát có trong [@olver2026, Mục 10.20].

## Tại sao cách đi lùi là đúng đắn

Cố định $x > 0$. Phương pháp bắt đầu tại một cấp $N$ với $f_{N+1} = 0$ và $f_N = 1$, dùng $f_{k-1} = \frac{2k}{x} f_k - f_{k+1}$ lùi xuống đến $f_0$, và trả về
$$ \frac{f_n}{S_N} , \qquad S_N = f_0 + 2 f_2 + 2 f_4 + \cdots \quad (\text{mọi cấp cho đến } N) . $$
Tên của phương pháp là *thuật toán Miller* [@olver2026, Mục 3.6]. Điểm xuất phát là sai, vì $J_{N+1}(x)$ khác 0. Ta chứng minh rằng trong số học chính xác, $f_n/S_N \to J_n(x)$ khi $N \to \infty$.

Các dãy $J_k = J_k(x)$ và $Y_k = Y_k(x)$ đều thỏa mãn hệ thức truy hồi (@eq:bsfn-three-term, @rem:bsfn-second). Theo @eq:bsfn-second-wronskian và @eq:bsfn-derivative
$$ J_{k+1} Y_k - J_k Y_{k+1} = \frac{2}{\pi x} . $$ {#eq:bsfn-step-wronskian}
Với $k$ lớn, số hạng đầu tiên của chuỗi chiếm phần chủ yếu, nên $J_k > 0$ và $J_k \to 0$. Ta chia cho $J_k J_{k+1}$. Các thương $r_k = Y_k/J_k$ thỏa mãn $r_{k+1} = r_k - \frac{2}{\pi x J_k J_{k+1}}$, nên chúng giảm đến $-\infty$, kể từ một cấp nào đó trở đi. Vì thế nghiệm với $f_{N+1} = 0$ là
$$ f_k = c_N \Big( J_k - \frac{Y_k}{r_{N+1}} \Big) , \qquad c_N \ne 0 . $$ {#eq:bsfn-miller}
Với $k$ cố định, số hạng thứ hai tiến tới 0. Lấy $K$ với $r_K < 0$ và $J_k > 0$ với mọi $k \ge K$, sao cho $r_k$ giảm kể từ $K$. Với $K \le k \le N$, ta có $|r_k| \le |r_{N+1}|$, nên số hạng thứ hai có môđun không vượt quá $J_k$. Tổng $\sum_k |J_k|$ hữu hạn. Do đó trong tổng $S_N/c_N$ ta có thể lấy giới hạn từng số hạng, và
$$ \frac{S_N}{c_N} \to J_0 + 2 J_2 + 2 J_4 + \cdots = 1 . $$
Đẳng thức cuối là @eq:bsfn-generating với $t = 1$. Điều này chứng minh khẳng định. Sai số do điểm xuất phát sai, không kể thừa số $S_N/c_N$, là sai số tương đối $r_n/r_{N+1}$, và sai số này giảm cực kỳ nhanh theo $N$.

Đó là những gì ta đã chứng minh. Về các sai số làm tròn trên đường đi, ta chỉ tường thuật những gì đã thấy. Lý do của các kết quả tốt vẫn là lý do ấy: một sai số ở cấp $k$ bắt đầu một hỗn hợp mới của hai nghiệm, và phần của nó theo $Y_k$ tắt dần trên đường đi lùi.

::: example ex:bsfn-ten (Mười bước theo cả hai chiều)
Giá trị đúng là $J_{10}(1) = 2.6306151236875 \cdot 10^{-10}$. Đi lùi từ cấp $N$, trong số học với 53 chữ số nhị phân, chương trình cho:

| $N$ | $f_{10}/S_N$ | sai số tương đối | $r_{10}/r_{N+1}$ |
| --- | --- | --- | --- |
| 10 | $2.6246083461 \cdot 10^{-10}$ | $2.3 \cdot 10^{-3}$ | $2.3 \cdot 10^{-3}$ |
| 12 | $2.6306151053 \cdot 10^{-10}$ | $7.0 \cdot 10^{-9}$ | $7.0 \cdot 10^{-9}$ |
| 14 | $2.6306151236874 \cdot 10^{-10}$ | $1.2 \cdot 10^{-14}$ | $1.1 \cdot 10^{-14}$ |
| 16 | $2.6306151236875 \cdot 10^{-10}$ | $9 \cdot 10^{-17}$ | $1.1 \cdot 10^{-20}$ |

Đi tiến từ $J_0(1)$ và $J_1(1)$, ta được $1.2 \cdot 10^{-9}$. N4 được $-6.9 \cdot 10^{-9}$ trong cùng một số học. Hai lần xuất phát chỉ khác nhau ở chữ số nhị phân cuối cùng của $J_1(1)$.
:::

::: pitfall pit:bsfn-upward (Sự mất chính xác khi đi tiến được biết trước)
Truy hồi tiến thất bại ngay cả khi mỗi bước đều chính xác, do việc làm tròn điểm xuất phát. Giả sử $J_1(x)$ có sai số $\varepsilon$ và mọi thứ khác đều chính xác. Sai số $e_n$ thỏa mãn hệ thức truy hồi với $e_0 = 0$ và $e_1 = \varepsilon$, nên theo @eq:bsfn-step-wronskian
$$ e_n = - \frac{\pi x}{2} \big( J_0(x) Y_n(x) - Y_0(x) J_n(x) \big) \, \varepsilon . $$
Với $x = 1$, thừa số là $2$ tại $n = 2$, là $3090$ tại $n = 6$ và là $1.46 \cdot 10^8$ tại $n = 10$. Một sai số làm tròn $\varepsilon = 5 \cdot 10^{-17}$ cho $7 \cdot 10^{-9}$, gấp 28 lần $J_{10}(1)$. Các bước cẩn thận hơn cũng không giúp ích. Với $n \le x$, thừa số là vô hại: với mọi số nguyên $0 \le n \le x \le 60$, thừa số không vượt quá $2.2$. Vậy hãy nhìn vào $n$ và $x$ trước khi chọn chiều.
:::

Đối với $Y_n$, cách đi tiến là tốt, vì $Y_n$ là nghiệm tăng. Quy tắc này cũng đúng đối với các hàm biến dạng: đi tiến đối với $K_n$ và đi lùi đối với $I_n$. Đối với $I_\nu$ khi $\nu > -1$, chuỗi luôn luôn tốt, vì mọi số hạng của nó là dương. Đối với $K_\nu$, chương trình dùng quy tắc hình thang trong @eq:bsfn-macdonald. Ở đây đó là một phương pháp tuyệt vời, vì hàm dưới dấu tích phân giảm như $e^{-x \cosh t}$.

## Các không điểm

Phương pháp Newton (@alg:newton) cho một không điểm của $J_\nu$ không cần hàm mới nào, vì $J_\nu' = \frac\nu x J_\nu - J_{\nu+1}$. Tại một không điểm $j$ của $J_\nu$, phương trình Bessel cho $J_\nu''(j) = -J_\nu'(j)/j$. Vậy nếu điểm xuất phát có sai số nhỏ $e$ thì sai số tiếp theo là khoảng $-\frac{e^2}{2j}$. Hai số hạng của khai triển McMahon (@thm:bsfn-mcmahon) cho một điểm xuất phát tốt:

| không điểm | xuất phát | bước 1 | bước 2 | bước 3 |
| --- | --- | --- | --- | --- |
| $j_{0,1} = 2.4048255576958$ | $4.4 \cdot 10^{-3}$ | $-4.1 \cdot 10^{-6}$ | $-3.5 \cdot 10^{-12}$ | dưới $10^{-20}$ |
| $j_{2,1} = 5.1356223018407$ | $2.1 \cdot 10^{-2}$ | $-4.6 \cdot 10^{-5}$ | $-2.1 \cdot 10^{-10}$ | dưới $10^{-20}$ |
| $j_{5,1} = 8.7714838159600$ | $0.23$ | $-5.7 \cdot 10^{-3}$ | $-1.8 \cdot 10^{-6}$ | $-1.8 \cdot 10^{-13}$ |

Các cột cho giá trị xấp xỉ trừ không điểm. Định lý McMahon dành cho $\nu$ cố định và $k \to \infty$, nên không hứa hẹn gì với $k = 1$. Ta đã thử các cấp $\nu = -0.9, -0.8, \dots, 15$ và $k = 1, \dots, 40$. Trong mọi trường hợp, phương pháp tìm được không điểm có đúng số thứ tự, sau nhiều nhất 6 bước. Với $\nu = 20$ và $k = 1$ thì không: phương pháp đi đến $j_{20,5} = 41.413$ thay vì $j_{20,1} = 25.417$. Với các cấp lớn hơn, tính xen kẽ trong @prop:bsfn-interlacing cho một cách an toàn. Khoảng từ $j_{\nu-1,k}$ đến $j_{\nu-1,k+1}$ chứa một không điểm của $J_\nu$, và đó là $j_{\nu,k}$. Vậy ta đi lên từ một cấp nhỏ theo các bước bằng 1, và trong mỗi khoảng, phương pháp Newton chạy cùng với phép chia đôi để bảo vệ.

## Tình hình các câu hỏi về không điểm

Đây là tình hình vào ngày 27 tháng 12 năm 2026. Một câu hỏi nổi tiếng về các không điểm là giả thuyết Pólya cho đĩa. Giả thuyết nói rằng với mỗi $\lambda > 0$, có nhiều nhất $\frac{\lambda^2}{4}$ số trong các số $j_{|n|,k}$ với $n \in \mathbb{Z}$ và $k \ge 1$ không vượt quá $\lambda$. Số $\frac{\lambda^2}{4}$ là số hạng chính của phép đếm với $\lambda$ lớn. Filonov, Levitin, Polterovich và Sher đã chứng minh giả thuyết này, cả cho các hình cầu trong mọi số chiều [@filonovlevitinpolterovichsher2023]. Hai bản thảo trong ba tháng gần đây, chưa qua phản biện, bàn về các không điểm. Bản thứ nhất là của Árpád Baricz và Dhivya Prabhu K ([arXiv:2610.09779](https://arxiv.org/abs/2610.09779), phiên bản ngày 7 tháng 10 năm 2026). Họ nói rằng với mỗi $t > 0$, tổng $\sum_k j_{\nu,k}^2 e^{-t j_{\nu,k}^2}$ đơn điệu theo $\nu$. Từ đó họ được một giả thuyết của Ismail và Miller năm 1982 về các thương của các hàm $I_\nu$. Bản thứ hai là của Speciel ([arXiv:2612.31902](https://arxiv.org/abs/2612.31902), phiên bản ngày 16 tháng 12 năm 2026). Bản này công bố một chứng minh ngắn của giả thuyết Pólya cho đĩa, và một chứng minh của công thức Rayleigh (@cor:bsfn-rayleigh) từ cùng một ý tưởng. Ta không kiểm tra các chứng minh này.

::: check chk:bsfn-computing
1. Quy tắc chọn phương pháp nào cho $J_0(50)$, cho $J_{40}(10)$ và cho $J_{30}(35)$? Dùng @fig:bsfn-regions.
2. Bạn cần $J_0(30), J_1(30), \dots, J_{20}(30)$. Bạn có thể dùng hệ thức truy hồi theo chiều nào?
3. Có bao nhiêu số trong các số $j_{|n|,k}$ với $n \in \mathbb{Z}$ không vượt quá 4, và cận Pólya nói gì?
:::
