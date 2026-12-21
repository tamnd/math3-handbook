---
title: "Đếm điểm và hạng"
source: content/T4-elliptic-curves/12-bsd-modularity/01-bsdm-heuristic.md
source_hash: "20b2aeae"
translator: agent
reviewed_by: ""
---

Cho $E$ là một đường cong eliptic trên $\mathbb{Q}$, cho bởi một phương trình Weierstrass tối tiểu với các hệ số nguyên và biệt thức $\Delta$. Với một số nguyên tố $p \nmid \Delta$, đường cong có rút gọn tốt tại $p$ (@def:tors-good-reduction), và ta viết
$$ N_p = \#\tilde{E}(\mathbb{F}_p) = p + 1 - a_p $$
cho số điểm của đường cong rút gọn, với $a_p$ là vết Frobenius của Chương 6. Chặn Hasse cho $|a_p| \le 2\sqrt{p}$ (@thm:ecff-hasse), nên $N_p/p$ nằm giữa $(1 - 1/\sqrt{p})^2$ và $(1 + 1/\sqrt{p})^2$.

## Các tích của Birch và Swinnerton-Dyer

Các điểm hữu tỉ của $E$ rút gọn thành các điểm của $\tilde{E}(\mathbb{F}_p)$. Vậy một đường cong có nhiều điểm hữu tỉ có thể, tính trung bình, có nhiều hơn $p + 1$ một chút số điểm modulo $p$. Birch và Swinnerton-Dyer kiểm tra điều này bằng máy tính. Với một cận $X$, họ lập
$$ P_E(X) = \prod_{p \le X, \ p \nmid \Delta} \frac{N_p}{p} . $$ {#eq:bsdm-partial-product}
Nếu mỗi nhân tử trung bình bằng $1$, tích sẽ bị chặn. Thay vào đó, các tính toán của họ cho thấy dáng điệu
$$ P_E(X) \approx C_E \, (\log X)^r , $$ {#eq:bsdm-heuristic}
trong đó $r$ là hạng của $E(\mathbb{Q})$ (@def:mord-rank) và $C_E$ là một hằng số [@birch1965]. Chưa ai chứng minh được @eq:bsdm-heuristic cho bất kỳ đường cong nào. Ta xem nó như một thí nghiệm, và Mục 12.3 biến nó thành một giả thuyết chính xác.

Ta kiểm tra nó trên bốn đường cong lấy từ các bảng của Cremona [@cremona1997].

| Nhãn | Phương trình | $\Delta$ | Hạng | Các phần tử sinh của $E(\mathbb{Q})$ theo môđun phần xoắn |
|---|---|---|---|---|
| 11a3 | $y^2 + y = x^3 - x^2$ | $-11$ | 0 | không có; $E(\mathbb{Q})$ có cấp 5 |
| 37a | $y^2 + y = x^3 - x$ | $37$ | 1 | $(0, 0)$ |
| 389a | $y^2 + y = x^3 + x^2 - 2x$ | $389$ | 2 | $(-1, 1)$, $(0, 0)$ |
| 5077a | $y^2 + y = x^3 - 7x + 6$ | $5077$ | 3 | $(2, 0)$, $(1, 0)$, $(0, 2)$ |

Mỗi biệt thức bằng $\pm$ một số nguyên tố, nên mỗi đường cong có một số nguyên tố xấu. Các hạng và các phần tử sinh là của [@cremona1997]. Mục 12.3 chứng tỏ rằng regulator của các điểm được liệt kê khác 0, nên các điểm này độc lập.

Với 37a, Chương 6 đã tìm được $a_2 = -2$, $a_3 = -3$, $a_5 = -2$, $a_7 = -1$ và $a_{11} = -5$. Cả năm số đều âm, nên $N_p > p + 1$ với các số nguyên tố này, và các nhân tử đầu tiên của @eq:bsdm-partial-product là $5/2$, $7/3$, $8/5$, $9/7$ và $17/11$.

## Tính a_p cho nhiều số nguyên tố

Với $X = 10^6$, ta cần $a_p$ cho 78498 số nguyên tố nhỏ hơn $10^6$. Đếm bằng ký hiệu Legendre tốn $O(p \log p)$ cho mỗi số nguyên tố, còn cấp của các điểm cho cách nhanh hơn nhiều, như trong Chương 6.

::: algorithm alg:bsdm-ap (Vết $a_p$ cho một số nguyên tố)
Đầu vào: một phương trình Weierstrass tối tiểu với các hệ số nguyên; một số nguyên tố $p$.
1. nếu $p < 1000$ hoặc $p \mid \Delta$: đếm các điểm bằng ký hiệu Legendre (@alg:ecff-count; với $p = 2$ thì thử bốn cặp $(x, y)$) và trả về $p + 1 - N_p$
2. chuyển sang mô hình $y^2 = x^3 - 27c_4x - 54c_6$ trên $\mathbb{F}_p$
3. $L \gets 1$
4. với tối đa mười điểm $P$ của mô hình này:
5. | tìm $M$ trong khoảng Hasse với $MP = O$ (@alg:ecff-order)
6. | $d \gets$ cấp của $P$, tìm từ $M$ bằng cách bỏ đi các ước nguyên tố
7. | $L \gets \operatorname{lcm}(L, d)$
8. | nếu có đúng một bội $m$ của $L$ nằm trong $[p + 1 - 2\sqrt{p}, \, p + 1 + 2\sqrt{p}]$: trả về $p + 1 - m$
9. đếm các điểm như ở bước 1, và trả về $p + 1 - N_p$
:::

Với $p \ge 5$, mô hình ở bước 2 đẳng cấu với $E$ trên $\mathbb{F}_p$ (Chương 2), nên nó có $N_p$ điểm. Vậy $N_p$ là một bội của $L$ trong khoảng Hasse. Khi khoảng đó chứa đúng một bội của $L$, bội đó là $N_p$. Hiếm khi phải đến bước 9. Hàm `Trace` của `examples/T4/lseries` cài đặt thuật toán này.

Hàm `Partial` tính các tích dưới dạng tổng các lôgarit, nhờ đó giữ được độ chính xác.

::: algorithm alg:bsdm-partial-product (Các tích của Birch và Swinnerton-Dyer)
Đầu vào: một phương trình Weierstrass tối tiểu; các cận $X_1 < X_2 < \dots < X_k$.
1. $s \gets 0$, $i \gets 1$
2. với mỗi số nguyên tố $p \le X_k$, theo thứ tự tăng dần:
3. | khi $i \le k$ và $p > X_i$: ghi lại $P_E(X_i) = e^s$, và $i \gets i + 1$
4. | nếu $p \nmid \Delta$: $s \gets s + \log((p + 1 - a_p)/p)$, với $a_p$ tính bằng @alg:bsdm-ap
5. ghi lại $e^s$ cho các cận $X_i$ còn lại
:::


## Các con số

Chương trình cho các giá trị sau của $P_E(X)$.

| Đường cong | Hạng | $X = 10^3$ | $X = 10^4$ | $X = 10^5$ | $X = 10^6$ |
|---|---|---|---|---|---|
| 11a3 | 0 | 5.73 | 6.24 | 6.12 | 6.27 |
| 37a | 1 | 45.68 | 74.75 | 92.32 | 107.05 |
| 389a | 2 | 328.6 | 637.9 | 828.0 | 1148.7 |
| 5077a | 3 | 1829.6 | 3096.5 | 6800.7 | 11603.2 |

Tích của 11a3 dao động quanh 6, còn các tích khác tăng nhanh hơn khi hạng cao hơn. Từ $X = 10^3$ đến $X = 10^6$, số $\log X$ tăng gấp đôi. Theo @eq:bsdm-heuristic, khi đó $P_E$ phải tăng khoảng $2^r$ lần, tức là 1, 2, 4 và 8. Bảng cho thấy các hệ số 1.09, 2.34, 3.50 và 6.34.

Các hệ số này dao động, như @fig:bsdm-opening cho thấy. Một độ đo ổn định hơn là hệ số góc bình phương tối thiểu của các điểm $(\log\log X, \log P_E(X))$. Với 61 cận cách đều nhau theo $\log X$ từ $10^3$ đến $10^6$, các hệ số góc là $-0.027$, $1.042$, $1.970$ và $3.089$, gần với các hạng (@exr:bsdm-compute).

## Hướng tới một hàm L

Ta viết $N_p/p$ theo $a_p$:
$$ \frac{N_p}{p} = 1 - \frac{a_p}{p} + \frac{1}{p} = \bigl(1 - a_p p^{-s} + p^{1 - 2s}\bigr)\Big|_{s = 1} . $$ {#eq:bsdm-np-over-p}
Vậy $1/P_E(X)$ là một tích riêng phần của các nhân tử $(1 - a_p p^{-s} + p^{1 - 2s})^{-1}$ tại $s = 1$. Lấy trên mọi số nguyên tố, các nhân tử này cho hàm L của Mục 12.2. Nếu $P_E(X)$ tăng như $(\log X)^r$, thì $L(E, s)$ phải triệt tiêu tại $s = 1$, với cấp cao hơn khi $r$ lớn hơn. Tích này không hội tụ tại $s = 1$, nên đây chỉ là một gợi ý.

::: check chk:bsdm-heuristic
1. Hãy tìm nhân tử $N_p/p$ của $P_E(X)$ cho 37a tại $p = 13$, nơi $a_{13} = -2$.
2. Nhân tử $N_2/2$ có thể nhận những giá trị nào với một đường cong có rút gọn tốt tại 2?
3. Nếu $P_E(10^3) = 5$ và hạng bằng 2, thì @eq:bsdm-heuristic dự đoán gì cho $P_E(10^6)$?
:::
