---
title: Phép lặp nghịch đảo và phép lặp thương Rayleigh
source: content/C1-numerical-analysis/09-eigenvalue-computation/03-evc-inverse.md
source_hash: "de825ba8"
translator: agent
reviewed_by: ""
---

Phương pháp lũy thừa chỉ tìm trị riêng có độ lớn lớn nhất, và tìm chậm nếu $\lambda_2$ có độ lớn gần bằng. Một phép dịch và một phép nghịch đảo sửa được cả hai nhược điểm. Nếu $A v = \lambda v$ và $\sigma$ không là trị riêng, thì $(A - \sigma I)^{-1} v = (\lambda - \sigma)^{-1} v$. Trị riêng của $A$ gần $\sigma$ nhất trở thành trị riêng trội của $(A - \sigma I)^{-1}$, và nó càng trội hơn khi $\sigma$ càng đến gần.

## Phép lặp nghịch đảo

**Phép lặp nghịch đảo** là phương pháp lũy thừa áp dụng cho $(A - \sigma I)^{-1}$ (@alg:inverse-iteration). Ta phân tích $A - \sigma I = PLU$ một lần, theo Chương 7, và mỗi bước giải hai hệ tam giác:

```go file=examples/C1/eigen/eigen.go region=inverse
y := luSolve(b, p, x) // solve (A - sigma I) y = x_k
x = unit(y)           // x_{k+1} = y / ||y||
rq = append(rq, Rayleigh(A, x))
```

::: proposition prop:evc-inverse-rate (Tốc độ của phép lặp nghịch đảo) {lean="none: chứng minh cần khai triển các bước lặp theo một cơ sở vectơ riêng và các cận của góc, và nó dài"}
Cho $A$ chéo hóa được, cho $\lambda_j$ là trị riêng gần $\sigma$ nhất và $\lambda_k$ là trị riêng gần thứ nhì, với $\lvert \lambda_j - \sigma \rvert < \lvert \lambda_k - \sigma \rvert$, và cho $x_0$ có một thành phần khác không theo $v_j$. Khi đó phép lặp nghịch đảo hội tụ đến đường thẳng của $v_j$, với
$$ \sin \angle(x_m, v_j) \le C \, \Bigl\lvert \frac{\lambda_j - \sigma}{\lambda_k - \sigma} \Bigr\rvert^{m} . $$ {#eq:evc-inverse-rate}
Nếu $A$ đối xứng thực, cận @eq:evc-power-tan đúng cho tang với tỉ số này, và sai số của thương Rayleigh giảm theo bình phương của nó.
:::

::: proof
Ma trận $(A - \sigma I)^{-1}$ có các vectơ riêng của $A$ và các trị riêng $(\lambda_i - \sigma)^{-1}$. Giá trị có độ lớn lớn nhất là $(\lambda_j - \sigma)^{-1}$, và giá trị kế tiếp là $(\lambda_k - \sigma)^{-1}$; tỉ số của chúng là tỉ số trong phát biểu. Áp dụng @thm:evc-power-rate, và với thương thì áp dụng @thm:evc-rayleigh-symmetric.
:::

@fig:evc-inverse vẽ tỉ số theo $\sigma$ cho một ma trận có các trị riêng 1, 2 và 4. Tỉ số bằng không tại mỗi trị riêng và bằng 1 ở chính giữa hai trị riêng. Một phép dịch nằm trong một phần mười khoảng cách cho hệ số khoảng 0.1 mỗi bước.

::: figure fig:evc-inverse {fig=c1-evc-inverse width=0.8}
Tốc độ $\lvert \lambda_j - \sigma \rvert / \lvert \lambda_k - \sigma \rvert$ của phép lặp nghịch đảo theo phép dịch $\sigma$, với các trị riêng 1, 2 và 4 (các chấm màu nhấn). Các chấm rỗng là các tốc độ đo được từ các lần chạy phép lặp nghịch đảo tại $\sigma = 0.3, 1.8, 2.6, 4.5$.
:::

## Phép giải gần suy biến

Một phép dịch tốt làm $A - \sigma I$ gần suy biến, và Chương 7 cảnh báo rằng các hệ như vậy được giải với sai số lớn. Ở đây sai số không gây hại. Nghiệm $y$ của $(A - \sigma I) y = x$ có thành phần $c_j / (\lambda_j - \sigma)$ theo $v_j$, thành phần này lớn, và các thành phần khác có cỡ bình thường. Tính ổn định ngược của bộ giải (@thm:dls-wilkinson) nói rằng $\hat y$ tính được là nghiệm chính xác của $(A + E - \sigma I) \hat y = x$, với $\lVert E \rVert$ cỡ $u \lVert A \rVert$ khi hệ số tăng trưởng vừa phải. Vậy $\hat y$ là một bước chính xác của phép lặp nghịch đảo cho $A + E$. Sai số lớn trong $\hat y$ nằm theo hướng của $v_j$, và nó thay đổi độ dài của $\hat y$, không thay đổi hướng của nó [@wilkinson1965]. Vì chỉ hướng là quan trọng, bước này tốt như một bước chính xác, và một trị riêng biết với độ chính xác đầy đủ cho vectơ riêng của nó sau một hoặc hai bước (@exr:evc-inverse-exact).

## Phép lặp thương Rayleigh

Phép lặp nghịch đảo với một phép dịch cố định hội tụ tuyến tính. Phép dịch tốt nhất là chính trị riêng, và ước lượng tốt nhất có sẵn của nó là thương Rayleigh của vectơ hiện tại. **Phép lặp thương Rayleigh** thay đổi phép dịch ở mỗi bước:

```go file=examples/C1/eigen/eigen.go region=rqi
s := Rayleigh(A, x) // the shift is the Rayleigh quotient of x_k
sigma = append(sigma, s)
b := shifted(A, s)
p := lu(b)
x = unit(luSolve(b, p, x)) // x_{k+1} solves (A - sigma_k I) y = x_k, scaled
```

Mỗi bước cần một phép phân tích mới, tốn $\frac{2}{3} n^{3}$ flop với một ma trận đầy nhưng chỉ $O(n)$ với một ma trận ba đường chéo. Với các ma trận đối xứng, sự hội tụ là bậc ba.

::: theorem thm:evc-rqi-cubic (Sự hội tụ bậc ba của phép lặp thương Rayleigh) {lean="none: chứng minh dài: một cận của thương Rayleigh và một phép quy nạp trên góc của các bước lặp"}
Cho $A$ đối xứng thực với một trị riêng đơn $\lambda_j$, vectơ riêng đơn vị $v_j$, và khoảng cách $g = \min_{i \ne j} \lvert \lambda_i - \lambda_j \rvert$, và đặt $M = 2(\lambda_{\max} - \lambda_{\min})/g$. Đặt $\theta_k = \angle(x_k, v_j)$ với các vectơ lặp của phép lặp thương Rayleigh, và giả sử $M \tan^{2} \theta_0 < 1$. Khi đó mọi phép dịch $\sigma_k$ nằm trong khoảng cách $g/2$ từ $\lambda_j$, và chừng nào không có $\sigma_k$ nào bằng $\lambda_j$,
$$ \tan \theta_{k + 1} \le M \tan^{3} \theta_k . $$ {#eq:evc-rqi-cubic}
:::

::: proof
Viết $x_k = \sum_i c_i v_i$ với $\lVert x_k \rVert = 1$, và giả sử $M \tan^{2} \theta_k < 1$. Theo @thm:evc-rayleigh-symmetric,
$$ \lvert \sigma_k - \lambda_j \rvert \le (\lambda_{\max} - \lambda_{\min}) \sin^{2} \theta_k \le \tfrac{g}{2} M \tan^{2} \theta_k < \tfrac{g}{2} , $$
nên $\lvert \lambda_i - \sigma_k \rvert \ge g/2$ với $i \ne j$. Vectơ tiếp theo là một bội của $\sum_i c_i (\lambda_i - \sigma_k)^{-1} v_i$, nên
$$ \tan \theta_{k + 1} = \frac{\bigl( \sum_{i \ne j} c_i^{2} (\lambda_i - \sigma_k)^{-2} \bigr)^{1/2}}{\lvert c_j \rvert \, \lvert \lambda_j - \sigma_k \rvert^{-1}} \le \frac{\lvert \lambda_j - \sigma_k \rvert}{g/2} \tan \theta_k \le \frac{2 (\lambda_{\max} - \lambda_{\min}) \sin^{2} \theta_k}{g} \tan \theta_k , $$
và vế phải nhiều nhất là $M \tan^{3} \theta_k$. Khi đó $M \tan^{2} \theta_{k + 1} \le (M \tan^{2} \theta_k)^{3} < 1$, và quy nạp theo $k$ hoàn tất chứng minh.
:::

Ostrowski chứng minh tốc độ bậc ba trong một loạt bài báo bắt đầu từ năm 1957 [@ostrowski1957]. Vậy số chữ số đúng của vectơ tăng gấp ba sau mỗi bước, và số chữ số đúng của trị riêng, vốn nhiều gấp đôi, cũng tăng gấp ba. @fig:evc-rqi so sánh hai phương pháp trên một ma trận ba đường chéo $5 \times 5$. Phép lặp nghịch đảo với phép dịch cố định $2.6$ thu được hệ số 4 mỗi bước trong trị riêng. Phép lặp thương Rayleigh cần hai bước để tìm đúng trị riêng và sau đó đạt độ chính xác đầy đủ trong ba bước nữa.

::: figure fig:evc-rqi {fig=c1-evc-rqi width=0.8}
Sai số $\lvert R(x_k) - 3 \rvert$ với ma trận ba đường chéo có đường chéo $1, \dots, 5$ và các phần tử ngoài đường chéo bằng 1, từ $x_0 = (1, 1, 0, 0, 0)$. Màu đen: phép lặp nghịch đảo với $\sigma = 2.6$, tốc độ $(0.4/0.81)^{2} \approx 0.25$. Màu nhấn: phép lặp thương Rayleigh; chấm rỗng nghĩa là sai số bằng 0 trong dấu phẩy động.
:::

Với một ma trận không đối xứng, thương Rayleigh chỉ chính xác ở bậc một, và phép lặp hội tụ bậc hai gần một trị riêng đơn. Định lý mang tính địa phương. Từ một điểm khởi đầu kém, phép lặp hội tụ với hầu hết mọi $x_0$, nhưng đến một trị riêng khó dự đoán [@parlett1998].

::: pitfall pit:evc-rqi-target
Đừng dùng phép lặp thương Rayleigh để tìm một trị riêng cụ thể từ một điểm khởi đầu thô. Nó có thể hội tụ nhanh đến một trị riêng khác. Trước hết hãy chạy vài bước phép lặp nghịch đảo với một phép dịch cố định gần mục tiêu, hoặc dùng phép chia đôi (Mục 5) để định vị nó.
:::

::: check chk:evc-inverse
1. Các trị riêng là $1, 2, 4$ và $\sigma = 2.2$. Phép lặp nghịch đảo tìm vectơ riêng nào, và với tốc độ nào?
2. Vì sao việc $A - \sigma I$ có điều kiện xấu lại vô hại trong phép lặp nghịch đảo?
3. Trong phép lặp thương Rayleigh, $\tan\theta_0 = 10^{-2}$ và $M = 10$. Hãy chặn $\tan\theta_2$.
:::
