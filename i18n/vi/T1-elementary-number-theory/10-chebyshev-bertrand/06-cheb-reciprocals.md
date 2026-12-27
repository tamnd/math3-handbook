---
title: Tổng các nghịch đảo của các số nguyên tố
source: content/T1-elementary-number-theory/10-chebyshev-bertrand/06-cheb-reciprocals.md
source_hash: "6b582116"
translator: agent
reviewed_by: ""
---

Các số chính phương thưa thớt trong các số nguyên, và $\sum 1/n^2$ hội tụ. Các số nguyên tố dày hơn nhiều. Năm 1737, Euler chứng tỏ rằng tổng các $1/p$ trên các số nguyên tố là vô hạn, và viết rằng nó hành xử như lôgarit của $\sum 1/n$ [@euler1737]. Chứng minh dưới đây theo ý tưởng của ông, với một cận tường minh.

::: proposition prop:cheb-reciprocals (Sự phân kỳ của Euler) {lean="none: thư viện này có sự phân kỳ của tổng các nghịch đảo của các số nguyên tố, nhưng không có cận dưới log log x trừ 1"}
Với mọi số thực $x \geq 2$,
$$
\sum_{p \leq x} \frac{1}{p} > \log \log x - 1 .
$$
Vậy tổng các $1/p$ trên mọi số nguyên tố phân kỳ.
:::

::: proof
Đặt $P(x) = \prod_{p \leq x} (1 - 1/p)^{-1}$. Mỗi nhân tử là một chuỗi hình học, $(1 - 1/p)^{-1} = \sum_{k \geq 0} p^{-k}$. Nhân hữu hạn chuỗi này với nhau. Mỗi số hạng của tích là $1/m$ với một số $m$ mà các ước nguyên tố của nó đều không vượt quá $x$. Theo tính phân tích duy nhất (@thm:fundamental-theorem-arithmetic), mỗi số $m$ như vậy xuất hiện đúng một lần. Mọi $m \leq x$ đều là số như vậy, nên theo @lem:arf-harmonic,
$$
P(x) \geq \sum_{m \leq x} \frac{1}{m} > \log x .
$$
Với $0 \leq t \leq 1/2$,
$$
-\log(1 - t) = t + \frac{t^2}{2} + \frac{t^3}{3} + \cdots \leq t + \frac{t^2}{2}(1 + t + t^2 + \cdots) = t + \frac{t^2}{2(1 - t)} \leq t + t^2 .
$$
Lấy lôgarit của $P(x)$ và áp dụng điều này với $t = 1/p$:
$$
\log \log x < \log P(x) = \sum_{p \leq x} -\log\Big(1 - \frac1p\Big) \leq \sum_{p \leq x} \frac1p + \sum_{p \leq x} \frac{1}{p^2} .
$$
Tổng cuối nhỏ hơn $\sum_{n \geq 2} \frac{1}{n(n - 1)} = 1$, điều này chứng minh cận.
:::

@fig:cheb-reciprocals so sánh tổng với $\log \log x$. Hiệu số ổn định nhanh. Nó bằng $0.342$ tại $x = 10$, $0.276$ tại $x = 100$ và $0.2615$ tại $x = 10^6$.

::: figure fig:cheb-reciprocals {fig=t1-cheb-reciprocals width=0.85}
Tổng $\sum_{p \leq x} 1/p$ với $x \leq 10^6$, trên thang lôgarit theo $x$, so với $\log \log x + 0.2615$ (đường cong liền) và cận dưới $\log \log x - 1$ của @prop:cheb-reciprocals (nét đứt).
:::

Năm 1874, Mertens chứng minh rằng hiệu số có giới hạn [@mertens1874]:
$$
\sum_{p \leq x} \frac{1}{p} = \log \log x + M + E(x), \qquad |E(x)| \leq \frac{c}{\log x} ,
$$
với một hằng số $c$ và hằng số Meissel-Mertens $M = 0.2614972\ldots$. Tổng tăng chậm đến mức nó lần đầu vượt quá 3 tại số nguyên tố $5195977$, và chỉ vượt qua 4 ở gần $x = 2 \cdot 10^{18}$.

Mệnh đề này cho một chứng minh thứ hai rằng có vô hạn số nguyên tố. Nó còn nói nhiều hơn: các số nguyên tố không thưa như các số chính phương, cũng không thưa như các lũy thừa của 2. Năm 1938, Erdős tìm ra một chứng minh cho sự phân kỳ chỉ dùng phép đếm các số nguyên [@erdos1938]. @exr:cheb-erdos-reciprocals đi theo chứng minh đó.

::: check chk:cheb-reciprocals
1. Tính $\sum_{p \leq 30} 1/p$ và so sánh nó với $\log \log 30 - 1$ và $\log \log 30 + M$.
2. Chứng tỏ rằng $\prod_{p \leq x}(1 - 1/p) < 1/\log x$ với $x \geq 2$.
3. Vì sao $\sum_{p} 1/p^2$ hội tụ?
:::
