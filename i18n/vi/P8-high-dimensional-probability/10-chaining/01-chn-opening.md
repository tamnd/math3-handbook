---
title: "Vô hạn biến ngẫu nhiên"
source: content/P8-high-dimensional-probability/10-chaining/01-chn-opening.md
source_hash: "4082424f"
translator: agent
reviewed_by: ""
---

Cho $(B_t)$ là một [[brownian-motion|chuyển động Brown]]. Giá trị lớn nhất của một quỹ đạo trên $[0, 1]$ có cùng phân phối với $\lvert B_1 \rvert$ (@prop:brown-maximum), nên
$$ \mathbb{E} \max_{0 \le t \le 1} B_t = \mathbb{E} \lvert B_1 \rvert = \sqrt{2/\pi} = 0.798 . $$ {#eq:chn-brownian-max}
Giả sử ta không biết công thức này, và chỉ xét $N$ biến $B_{1/N}, B_{2/N}, \ldots, B_1$. Mỗi biến có phân phối Gauss với phương sai không vượt quá $1$. Vậy @prop:sgv-maximum cho cận $\sqrt{2 \log N}$, bằng $3.72$ với $N = 1000$ và bằng $5.26$ với $N = 10^6$. Cận này tiến tới $\infty$ theo $N$. Các kỳ vọng thật là $0.779$ và $0.797$.

Cận này gần đúng với các biến độc lập, nhưng ở đây $B_{i/N}$ và $B_{(i+1)/N}$ chỉ khác nhau khoảng $1/\sqrt N$.

## Một chuỗi các điểm nhị phân

Cho $D_k$ là tập các bội của $2^{-k}$ trong $[0, 1]$. Mỗi điểm $s = i 2^{-k}$ với $i$ lẻ có điểm cha là $\pi_k(s) = s - 2^{-k}$ trong $D_{k-1}$, và mỗi điểm của $D_{k-1}$ là điểm cha của chính mình. Với $t \in D_m$, ta đi theo các điểm cha cho đến một điểm của $D_0 = \{0, 1\}$: đặt $t_m = t$ và $t_{k-1} = \pi_k(t_k)$. Khi đó
$$ B_t = B_{t_0} + \sum_{k=1}^m ( B_{t_k} - B_{t_{k-1}} ) \le \max(B_0, B_1) + \sum_{k=1}^m \max_{s \in D_k} ( B_s - B_{\pi_k(s)} ) . $$ {#eq:chn-dyadic}
Vế phải không phụ thuộc vào $t$. Bước $k$ có $2^{k-1}$ biến có phương sai $2^{-k}$, cùng với biến $0$. Theo @prop:sgv-maximum, kỳ vọng của giá trị lớn nhất ở bước này không vượt quá $\sqrt{2 \cdot 2^{-k} \log(2^{k-1} + 1)}$. Vì $\mathbb{E} \max(0, B_1) = 1/\sqrt{2\pi}$, với mọi $m$ ta có
$$ \mathbb{E} \max_{t \in D_m} B_t \le \frac{1}{\sqrt{2\pi}} + \sum_{k=1}^\infty \sqrt{2^{1-k} \log(2^{k-1} + 1)} = 4.90 . $$ {#eq:chn-dyadic-bound}
Khi $m \to \infty$, sự hội tụ đơn điệu và tính liên tục của các quỹ đạo cho cùng cận này với giá trị lớn nhất trên $[0, 1]$. Số này lớn hơn giá trị thật sáu lần, nhưng hữu hạn. Ta chỉ dùng hai điều: độ lớn của các gia số, và số điểm mà một lưới cần ở mỗi tỉ lệ.

Với một tập chỉ số tổng quát, các điểm nhị phân được thay bằng các lưới, và các số $2^k$ được thay bằng các số phủ. Một quá trình cần có tính chất gì để một khoảng cách kiểm soát được các gia số của quá trình đó?

::: check chk:chn-opening
1. Các điểm $t_2$, $t_1$ và $t_0$ là những điểm nào, với $t = \frac58 \in D_3$?
2. Cận hợp cho lưới $D_m$ là $\sqrt{2 \log 2^m}$. Với những $m$ nào, cận này lớn hơn $4.90$?
3. Giả sử các biến của bước $k$ có phương sai $1/k^2$ thay cho $2^{-k}$. Cùng chứng minh đó có cho một cận hữu hạn không?
:::
