---
title: Xấp xỉ gần tốt nhất trong thực tế
source: content/C1-numerical-analysis/04-best-approximation/06-bap-near-best.md
source_hash: "bd1c7a05"
translator: agent
reviewed_by: ""
---

Thuật toán Remez cho đa thức tốt nhất, nhưng nó phi tuyến và mỗi bước giải một hệ đầy và tìm các điểm cực trị. Phép nội suy tại các điểm Chebyshev tốn một tổng, hoặc một FFT. Phương pháp rẻ này mất bao nhiêu độ chính xác? @fig:bap-near-best trả lời cho hai hàm: gần như không mất gì.

::: figure fig:bap-near-best {fig=c1-bap-near-best width=0.95}
Sai số tốt nhất $E_n(f)$ (các chấm) và sai số lớn nhất của đa thức nội suy tại các điểm Chebyshev (các chấm rỗng, được nối với nhau), trên thang lũy thừa của mười. Các hàm là $e^{x}$ với $n = 1, \dots, 12$ (màu đen) và hàm Runge với $n$ chẵn đến $40$ (màu nhấn). Trong cả hai trường hợp, hai sai số chênh nhau khoảng 2 lần hoặc ít hơn.
:::

## Cận gần tốt nhất

::: proposition prop:bap-near-best (Phép nội suy Chebyshev là gần tốt nhất) {lean="none: thư viện này chỉ có cận trên theo hằng số Lebesgue, chưa có cận trên theo logarit"}
Cho $p_n$ nội suy $f \in C[-1, 1]$ tại các điểm Chebyshev $\cos(j\pi/n)$, $j = 0, \dots, n$. Khi đó
$$ \lVert f - p_n \rVert_\infty \le \Bigl( 2 + \frac{2}{\pi} \log(n + 1) \Bigr) E_n(f) . $$ {#eq:bap-near-best}
:::

::: proof
Theo bất đẳng thức Lebesgue (@thm:itp-lebesgue), áp dụng với xấp xỉ minimax $p^*$, ta có $\lVert f - p_n \rVert_\infty \le (1 + \Lambda_n) E_n(f)$. Với các điểm Chebyshev, $\Lambda_n \le \frac{2}{\pi} \log(n + 1) + 1$, cận được dẫn trong @sec:itp-runge từ [@trefethen2019, Chapter 15].
:::

Thừa số này bằng $4.9$ với $n = 100$, $6.4$ với $n = 1000$ và nhỏ hơn $10$ với $n \le 10^{5}$. Vậy phép nội suy Chebyshev mất chưa đến một chữ số thập phân so với đa thức tốt nhất cùng bậc, với mọi hàm liên tục $f$. Trong thực tế, sự mất mát còn nhỏ hơn nữa. Ví dụ Go của gói in ra $E_n(e^{x})$, sai số của đa thức nội suy và tỉ số của chúng:

```text
1  2.7880e-01  5.5760e-01  2.000
2  4.5017e-02  7.8526e-02  1.744
3  5.5284e-03  1.0880e-02  1.968
4  5.4667e-04  1.0660e-03  1.950
5  4.5206e-05  8.9592e-05  1.982
6  3.2109e-06  6.3634e-06  1.982
7  1.9983e-07  3.9737e-07  1.989
8  1.1064e-08  2.2030e-08  1.991
```

Tỉ số tiến đến 2. Lý do nằm trong chứng minh của @thm:bap-analytic-decay. Khi các hệ số giảm nhanh, $f - f_n$ gần với $a_{n + 1} T_{n + 1}$, hàm này dao động đều, nên $E_n(f) \approx \lvert a_{n + 1} \rvert$. Tại các nút, $T_{n + 1}$ có các giá trị của $T_{n - 1}$, nên $f - p_n$ gần với $a_{n + 1} (T_{n + 1} - T_{n - 1})$, và giá trị lớn nhất của hàm này gần với $2 \lvert a_{n + 1} \rvert$. Một phản ví dụ: với các điểm cách đều, cùng lập luận đó cho thừa số $1 + \Lambda_n$ với $\Lambda_n$ tăng như $2^{n}$, nên cận vô dụng khi $n$ vượt quá khoảng $20$.

## Cần bao nhiêu điểm?

@thm:bap-analytic-decay cho một quy tắc chọn bậc. Nếu $f$ giải tích bên trong $E_\rho$, sai số của $p_n$ vào khoảng $\rho^{-n}$, nên một độ chính xác tương đối $\varepsilon$ cần
$$ n \approx \frac{\log(1/\varepsilon)}{\log \rho} . $$ {#eq:bap-degree}
Với hàm Runge và $\varepsilon = 10^{-16}$, điều này cho $n \approx 185$, và đa thức nội suy bậc 182 là đa thức đầu tiên có sai số dưới $10^{-15}$. Với $e^{x}$, đa thức nội suy bậc 14 đã có sai số $8.9 \cdot 10^{-16}$. Với $\lvert x \rvert$, sai số giảm như $1/n$, và 16 chữ số sẽ cần khoảng $10^{15}$ điểm. Những hàm như vậy được chia tại điểm xấu, và mỗi mảnh là trơn.

## Tính toán với đa thức nội suy Chebyshev

Khi $f$ đã được thay bằng $p_n = \sum_{k = 0}^{n} c_k T_k$ trên $[-1, 1]$, nhiều phép toán trở thành phép toán trên các hệ số.

*Giá trị.* Thuật toán Clenshaw tính giá trị của tổng mà không cần tính các $T_k$. Đặt $b_{n + 1} = b_{n + 2} = 0$ và $b_k = c_k + 2x \, b_{k + 1} - b_{k + 2}$ với $k = n, \dots, 1$; khi đó $p_n(x) = c_0 + x \, b_1 - b_2$. Để thấy điều này, viết $c_k = b_k - 2x b_{k + 1} + b_{k + 2}$ trong tổng và dùng @eq:bap-chebyshev-rec: tổng rút gọn dần, và chỉ còn lại các số hạng với $T_0$ và $T_1$ [@clenshaw1955].

```go file=examples/C1/approx/approx.go region=clenshaw
var b1, b2 float64
for k := len(c) - 1; k >= 1; k-- {
    b1, b2 = c[k]+2*x*b1-b2, b1
}
return c[0] + x*b1 - b2
```

*Tích phân.* Từ $T_k(\cos \theta) = \cos k\theta$, ta tìm được $\int_{-1}^{1} T_k \, dx = 2/(1 - k^2)$ với $k$ chẵn và $0$ với $k$ lẻ. Vậy $\int_{-1}^{1} p_n \, dx = \sum_{k \text{ chẵn}} 2 c_k/(1 - k^2)$. Với $e^{x}$ và $n = 14$, điều này cho $2.350402387287603$, với sai số $4.4 \cdot 10^{-16}$. Đây là cầu phương Clenshaw-Curtis, chủ đề của một mục trong Chương 6.

*Nghiệm.* Các không điểm thực của $f$ trong $[-1, 1]$ được xấp xỉ bởi các không điểm của $p_n$. Chúng là các trị riêng nằm trong $[-1, 1]$ của một ma trận $n \times n$ dựng từ các $c_k$, gọi là ma trận đồng hành Chebyshev (colleague matrix); Chương 9 tính trị riêng.

*Remez so với nội suy.* Thuật toán Remez tốn $O(n^3)$ phép toán ở mỗi bước cho hệ đầy, và nhiều hơn nữa cho việc tìm các điểm cực trị; đa thức nội suy tốn $O(n \log n)$ phép toán với FFT của Chương 5. Xấp xỉ tốt nhất đáng với chi phí của nó khi một đa thức được tính một lần và được dùng để tính giá trị hàng tỉ lần. Một ví dụ là thư viện toán học của một máy tính, nơi một cận đều cho sai số là một phần của đặc tả. Để tính toán với các hàm, đa thức nội suy là công cụ tốt hơn.

::: pitfall pit:bap-near-best-factor
"Gần tốt nhất" là một phát biểu so với $E_n(f)$, không phải một lời hứa về sai số nhỏ. Với $\lvert x \rvert$, cả $E_n$ và sai số của đa thức nội suy đều giảm như $1/n$. Hãy ước lượng độ lớn của $E_n(f)$ trước, từ tốc độ giảm của các hệ số $c_k$, và chọn $n$ từ đó.
:::

::: check chk:bap-near-best
1. Tính $p(x) = 1 + 2T_1(x) + 3T_2(x)$ tại $x = \frac{1}{2}$ bằng thuật toán Clenshaw, và kiểm tra kết quả bằng $T_2 = 2x^2 - 1$.
2. Một hàm giải tích bên trong $E_2$. Bậc khoảng bao nhiêu cho 12 chữ số đúng?
3. Tính $\int_{-1}^{1} T_2 \, dx$ từ công thức ở trên và tính trực tiếp.
:::
