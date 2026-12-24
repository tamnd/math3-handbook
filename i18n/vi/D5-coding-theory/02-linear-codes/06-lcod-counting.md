---
title: "Đếm các mã tuyến tính"
source: content/D5-coding-theory/02-linear-codes/06-lcod-counting.md
source_hash: "26bd96c6"
translator: agent
reviewed_by: ""
---

Nếu biết có bao nhiêu mã $[n, k]_q$ chứa một từ cho trước, ta có thể chọn một mã ngẫu nhiên và tính khả năng để nó có một từ trọng số nhỏ. Chương 4 chứng minh theo cách này rằng có các mã tuyến tính tốt.

## Số các mã

Một mã tuyến tính độ dài $n$ và số chiều $k$ là một không gian con, và D2 đã đếm các không gian con. D2 phát biểu phép đếm cho trường $\mathbb{F}_p$ với $p$ nguyên tố (@thm:qan-subspace-count).

::: theorem thm:lcod-count (Số các mã tuyến tính) {lean="none: Mathlib không có hệ số nhị thức Gauss, cũng không có phép đếm các không gian con có số chiều cho trước"}
Với $0 \le k \le n$, số các mã $[n, k]_q$ là hệ số nhị thức Gauss
$$ \binom{n}{k}_q = \frac{(q^n - 1)(q^n - q) \cdots (q^n - q^{k-1})}{(q^k - 1)(q^k - q) \cdots (q^k - q^{k-1})} . $$ {#eq:lcod-count}
:::

::: proof
Chứng minh của D2 chỉ dùng số phần tử của trường. Ta lặp lại nó với $q$. Chọn lần lượt các vectơ độc lập $v_1, v_2, \dots$ của $\mathbb{F}_q^n$. Sau $i$ vectơ, không gian sinh bởi chúng có $q^i$ vectơ, mỗi cách chọn $i$ hệ số trong $\mathbb{F}_q$ cho một vectơ. Vectơ tiếp theo phải nằm ngoài không gian này, nên có $q^n - q^i$ cách chọn. Vậy $\mathbb{F}_q^n$ có $N(n, k) = (q^n - 1)(q^n - q) \cdots (q^n - q^{k-1})$ dãy gồm $k$ vectơ độc lập. Mỗi dãy là một cơ sở có thứ tự của đúng một không gian con có số chiều $k$. Mỗi không gian con như vậy đẳng cấu với $\mathbb{F}_q^k$, nên nó có $N(k, k)$ cơ sở có thứ tự. Số các không gian con là $N(n, k)/N(k, k)$. Theo @def:qan-gaussian-binomial, đây là giá trị của $\binom{n}{k}_q$ tại số $q$, sau khi ta giản ước $q^i$ và $q - 1$ trong các thừa số.
:::

::: example ex:lcod-1395 (Các mã nhị phân [6,3])
Với $q = 2$, $n = 6$ và $k = 3$, số đếm là $(63 \cdot 62 \cdot 60)/(7 \cdot 6 \cdot 4) = 234\,360/168 = 1395$. Chương trình của ta tìm được cùng số này bằng cách tìm kiếm trên mọi bộ ba từ khác không. @fig:lcod-count cho thấy các số này với mọi $k$. Chúng đối xứng, vì $C \mapsto C^{\perp}$ là một song ánh từ các mã $[n, k]_q$ đến các mã $[n, n - k]_q$ (@prop:lcod-double-dual).
:::

::: figure fig:lcod-count {fig=d5-lcod-count width=0.85}
Số các mã tuyến tính nhị phân độ dài 6 với mỗi số chiều $k$.
:::

## Một mã ngẫu nhiên chứa một từ cho trước

Lấy ngẫu nhiên một trong $\binom{n}{k}_q$ mã, mỗi mã với cùng xác suất. Đây là một [[finite-probability-space|không gian xác suất hữu hạn]] có các điểm là các mã.

::: proposition prop:lcod-random-contains (Một từ cho trước trong một mã ngẫu nhiên) {lean="none: dựa trên thm:lcod-count"}
Cho $1 \le k \le n$, và cho $C$ là một mã $[n, k]_q$ ngẫu nhiên phân phối đều. Với mọi $v \in \mathbb{F}_q^n$ khác không,
$$ \mathbb{P}(v \in C) = \frac{q^k - 1}{q^n - 1} . $$ {#eq:lcod-random-contains}
:::

::: proof
Trước hết ta chỉ ra rằng mọi từ khác không nằm trong cùng một số mã. Cho $u$ và $v$ khác không. Mở rộng mỗi từ thành một cơ sở của $\mathbb{F}_q^n$. Ánh xạ tuyến tính $T$ đưa cơ sở thứ nhất vào cơ sở thứ hai là khả nghịch, và $T(u) = v$. Ánh xạ $C \mapsto T(C)$ là một song ánh của tập các mã $[n, k]_q$, với nghịch đảo $C \mapsto T^{-1}(C)$. Nó đưa các mã chứa $u$ lên các mã chứa $v$. Vậy cả hai tập có cùng kích thước $N$.

Bây giờ đếm các cặp $(v, C)$ có $v \in C$ và $v \ne 0$ bằng hai cách. Đặt $M = \binom{n}{k}_q$. Mỗi mã có $q^k - 1$ từ khác không, nên có $M (q^k - 1)$ cặp. Mỗi từ trong $q^n - 1$ từ khác không nằm trong $N$ mã, nên có $(q^n - 1) N$ cặp. Vậy $\mathbb{P}(v \in C) = N/M = (q^k - 1)/(q^n - 1)$.
:::

Với các mã nhị phân $[6, 3]$, xác suất là $7/63 = 1/9$, nên mỗi từ khác không nằm trong $1395/9 = 155$ mã.

::: example ex:lcod-random-distance (Một mã ngẫu nhiên độ dài 100)
Cho $C$ là một mã nhị phân $[100, 50]$ ngẫu nhiên. Quả cầu bán kính 10 có $V_2(100, 10) \approx 1.94 \cdot 10^{13}$ từ (@thm:chan-ball-volume). Theo tính tuyến tính của [[expectation-finite|kỳ vọng]], số trung bình các từ mã khác không có trọng số không quá 10 là $(V_2(100, 10) - 1)(2^{50} - 1)/(2^{100} - 1) \approx 0.017$. Theo bất đẳng thức Markov (@prop:dp-markov), xác suất để có ít nhất một từ như vậy không vượt quá $0.017$. Vậy hơn 98% các mã này có $d \ge 11$ và sửa được 5 lỗi.
:::

## Một ma trận sinh ngẫu nhiên

Rút một ma trận dễ hơn rút một không gian con: chọn $kn$ phần tử độc lập và phân phối đều trong $\mathbb{F}_q$. Các hàng có thể phụ thuộc, nhưng mỗi thông điệp khác không riêng lẻ được đưa đến một từ phân phối đều.

::: proposition prop:lcod-random-generator (Một ma trận sinh ngẫu nhiên)
Cho $G$ là một ma trận cỡ $k \times n$ ngẫu nhiên phân phối đều trên $\mathbb{F}_q$, và cho $m \in \mathbb{F}_q^k$ khác không. Khi đó $mG$ có phân phối đều trên $\mathbb{F}_q^n$: ta có $\mathbb{P}(mG = x) = q^{-n}$ với mọi $x \in \mathbb{F}_q^n$.
:::

::: proof
Cho $m_i \ne 0$. Cố định mọi hàng của $G$ trừ hàng $i$ theo một cách bất kỳ, và gọi phần của chúng trong tổng là $z = \sum_{l \ne i} m_l g_l$. Khi đó $mG = x$ đúng khi và chỉ khi $g_i = m_i^{-1}(x - z)$. Vậy với mỗi cách chọn các hàng còn lại, đúng một trong $q^n$ giá trị của $g_i$ thỏa mãn. Số ma trận có $mG = x$ là $q^{(k-1)n}$, trong tổng số $q^{kn}$.
:::

::: lean prop:lcod-random-generator
:::

Hai mô hình này gần nhau. Ma trận ngẫu nhiên có hạng $k$ với xác suất
$$ \frac{N(n, k)}{q^{kn}} = \prod_{i=0}^{k-1} \bigl( 1 - q^{i-n} \bigr) , $$ {#eq:lcod-full-rank}
với số $N(n, k)$ trong chứng minh của @thm:lcod-count. Với $k = 50$, $n = 100$ và $q = 2$, xác suất này lớn hơn $1 - 2^{-50}$. Khi biết hạng là $k$, mã là một mã $[n, k]_q$ phân phối đều, vì mỗi mã có $N(k, k)$ ma trận sinh. Với $k = n$, tích này là xác suất để một ma trận vuông khả nghịch. Với $q = 2$, nó giảm từ $1/2$ xuống $0.2888$ khi $n$ tăng.

::: check chk:lcod-counting
1. Có bao nhiêu mã $[3, 1]_3$? Liệt kê các mã nhị phân $[3, 2]$ qua các ma trận kiểm tra của chúng.
2. Xác suất để một mã nhị phân $[10, 5]$ ngẫu nhiên chứa $1111111111$ là bao nhiêu?
3. Với những $k$ nào thì một mã $[n, k]_q$ ngẫu nhiên chứa một từ khác không cho trước với xác suất 1?
:::
