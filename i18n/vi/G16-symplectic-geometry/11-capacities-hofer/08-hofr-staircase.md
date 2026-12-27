---
title: "Ellipsoid trong hình cầu"
source: content/G16-symplectic-geometry/11-capacities-hofer/08-hofr-staircase.md
source_hash: "6a31e937"
translator: agent
reviewed_by: ""
---

Chương 10 đã hỏi một hình cầu phải lớn đến đâu để chứa được một ảnh symplectic của một tập cho trước. Với một ellipsoid ở số chiều $4$ câu trả lời đã biết, và nó có một hình dạng bất ngờ: một cầu thang vô hạn. Mục này phát biểu kết quả của McDuff và Schlenk và tính các bậc đầu tiên.

## Hàm nhúng

Với $a \ge 1$ cho
$$ s(a) = \inf\{ \mu > 0 : E(1, a) \text{ nhúng được vào } E(\mu, \mu) \} . $$ {#eq:hofr-embedding-function}
Ở đây $E(\mu, \mu) = \{ \pi|z_1|^2 + \pi|z_2|^2 < \mu \}$ là hình cầu có dung lượng $\mu$. Ta có ngay ba cận.

* Quan hệ bao hàm $E(1, a) \subseteq E(a, a)$ cho $s(a) \le a$.
* Mỗi dung lượng cho $s(a) \ge 1$, vì $c(E(1, a)) = 1$ theo @prop:hofr-ellipsoid.
* Một phép nhúng symplectic giữ nguyên thể tích, và $\operatorname{vol} E(a_1, a_2) = \frac12 a_1a_2$. Vậy $\frac12 a \le \frac12\mu^2$, và $s(a) \ge \sqrt a$.

Các dung lượng của @sec:hofr-capacities chỉ thấy trục nhỏ hơn, nên chúng cho ít hơn thể tích. Để đi xa hơn ta cần một danh sách bất biến tinh hơn.

## Các danh sách dung lượng

Với $a, b > 0$ cho $N(a, b) = (N_0, N_1, N_2, \dots)$ là các số $ia + jb$ với các số nguyên $i, j \ge 0$, theo thứ tự tăng dần và có lặp lại. Vậy $N(1, 1) = (0, 1, 1, 2, 2, 2, 3, \dots)$, trong đó mỗi $d$ xuất hiện $d + 1$ lần. Hutchings định nghĩa một dãy các bất biến symplectic của các miền trong $\mathbb{R}^4$, gọi là các dung lượng ECH, chúng đơn điệu dưới các phép nhúng. Với ellipsoid $E(a, b)$ chúng là các số $N_k(a, b)$ [@hutchings2011]. McDuff chứng minh rằng các số này quyết định câu hỏi đối với các ellipsoid [@mcduff2011]. Theo ký hiệu của ta, hai kết quả này cho
$$ s(a) = \sup_{k \ge 1} \frac{N_k(1, a)}{N_k(1, 1)} . $$ {#eq:hofr-ech}
Ta chỉ dùng bất đẳng thức $\ge$. Đó là tính đơn điệu của các dung lượng ECH, cùng với $N_k(\mu, \mu) = \mu N_k(1, 1)$.

::: example ex:hofr-first-step (Bậc đầu tiên)
Cho $1 \le a \le 2$. Danh sách $N(1, a)$ bắt đầu bằng $0, 1, a$, nên $N_2(1, a) = a$, trong khi $N_2(1, 1) = 1$. Vậy $s(a) \ge a$, và phép bao hàm cho $s(a) = a$. Với $2 \le a \le 4$ số hạng $k = 2$ cho $s(a) \ge 2$. Vậy $E(1, 3)$ không nhúng được vào một hình cầu có dung lượng nhỏ hơn $2$, mặc dù thể tích cho phép $\sqrt3 = 1.732$. Hình cầu $E(2, 2)$ không chứa $E(1, 3)$. Việc có một phép nhúng vào hình cầu này với $a \le 4$ là một phần của định lý dưới đây.
:::

## Cầu thang

Cho $g_0 = g_1 = 1$ và $g_{n+2} = 3g_{n+1} - g_n$. Điều này cho các số Fibonacci có chỉ số lẻ, $1, 1, 2, 5, 13, 34, \dots$. Cho
$$ a_n = \Bigl( \frac{g_{n+1}}{g_n} \Bigr)^2 , \qquad b_n = \frac{g_{n+2}}{g_n} , \qquad \tau = \frac{1 + \sqrt5}{2} . $$ {#eq:hofr-stair-corners}
Vậy $a_0 = 1$, $b_0 = 2$, $a_1 = 4$, $b_1 = 5$, $a_2 = \frac{25}{4}$, $b_2 = \frac{13}{2}$, và $a_n$ và $b_n$ tăng dần đến $\tau^4 = 6.854$.

::: theorem thm:hofr-staircase (McDuff và Schlenk) {lean="none: the proof uses ECH capacities and embeddings that are not in Mathlib"}
Hàm $s$ của @eq:hofr-embedding-function có dạng sau [@mcduffschlenk2012].

1. Trên $[a_n, b_n]$ ta có $s(a) = a/\sqrt{a_n}$, và trên $[b_n, a_{n+1}]$ ta có $s(a) = \sqrt{a_{n+1}}$.
2. Trên $[\tau^4, 7]$ ta có $s(a) = \frac13(a + 1)$.
3. Trên $[7, \frac{289}{36}]$ ta có $s(a) = \sqrt a$ trừ trên một số hữu hạn đoạn đóng. Trên mỗi đoạn này hàm $s$ tuyến tính từng khúc.
4. Với $a \ge \frac{289}{36}$ ta có $s(a) = \sqrt a$.
:::

Vậy $s(a) = 2$ trên $[2, 4]$, $s(a) = \frac a2$ trên $[4, 5]$, $s(a) = \frac52$ trên $[5, \frac{25}{4}]$, và cứ thế tiếp tục. Hình dạng này là **cầu thang Fibonacci** (Fibonacci staircase). Mỗi bậc có một phần nghiêng và một phần phẳng, và các góc $(a_{n+1}, \sqrt{a_{n+1}})$ nằm trên đồ thị của cận theo thể tích $\sqrt a$. Từ $\frac{289}{36}$ trở lên chỉ có thể tích cản trở một phép nhúng.

Chương trình dưới đây tính vế phải của @eq:hofr-ech với $k \le K$, cho $a = m/100$, chỉ dùng các số nguyên. Một $K$ hữu hạn cho một cận dưới của $s(a)$.

```go file=examples/G16/capacities/capacities.go region=ech
// Terms returns the K+1 smallest numbers i*p + j*q with i, j >= 0, in
// increasing order and with repetitions, for integers 0 < p <= q.
func Terms(p, q, K int) []int {
    for L := q; ; L *= 2 {
        var v []int
        for j := 0; j*q <= L; j++ {
            for i := 0; i*p+j*q <= L; i++ {
                v = append(v, i*p+j*q)
            }
        }
        if len(v) > K { // all terms up to L are in v
            sort.Ints(v)
            return v[:K+1]
        }
    }
}

// LowerBound returns the largest quotient N_k(1, a) / N_k(1, 1) for
// 1 <= k <= K and a = m/100, m >= 100, as a fraction num/den, and the
// first k where it occurs.
func LowerBound(m, K int) (num, den, arg int) {
    n, b := Terms(100, m, K), Terms(1, 1, K)
    num, den = 0, 1
    for k := 1; k <= K; k++ {
        if n[k]*den > num*100*b[k] {
            num, den, arg = n[k], 100*b[k], k
        }
    }
    return num, den, arg
}
```

Trên máy thử nghiệm của chúng tôi, $K = 4000$ cho các giá trị chính xác của phần 1 và phần 2 trên lưới $a = 1, 1.05, \dots, 7$. Nó cho $s(8) \ge \frac{17}{6}$, lớn hơn $\sqrt8$, với $k = 27$. Với $a = 8.5$ nó chỉ cho $\frac{169}{58}$, với $k = 3915$, nhỏ hơn cận theo thể tích $\sqrt{8.5} = 2.9155$. Vậy ở gần cuối cầu thang, một danh sách hữu hạn thấy được ít hơn thể tích.

@fig:hofr-staircase cho thấy kết quả. Các bậc ngắn dần và tụ lại tại $\tau^4$.

::: figure fig:hofr-staircase {fig=g16-hofr-staircase width=0.95}
(a) Hàm $s$ trên $[1, 7]$ theo @thm:hofr-staircase, nét liền, cận theo thể tích $\sqrt a$, nét đứt, và các cận dưới từ @eq:hofr-ech với $K = 4000$ trên $[7, 9]$, các chấm. Một số chấm nằm dưới đường cong nét đứt, ở đó thể tích cho cận tốt hơn. (b) Phần $6 \le a \le 7$, với các góc $a_2 = 6.25$, $a_3 = 6.76$ và $a_4 = 6.84$ và một đường thẳng đứng chấm chấm tại $\tau^4$.
:::

Trong @sec:hofr-capacities, @ex:hofr-ellipsoid-2-12 cho giá trị $5$ với $E(2, 12) = \sqrt2\,E(1, 6)$. Hệ số $\sqrt2$ làm mọi diện tích tăng gấp đôi, nên giá trị này là $2s(6) = 2 \cdot \frac52$. Ở các số chiều cao hơn người ta biết ít hơn nhiều, và @sec:hofr-viterbo trở lại câu hỏi tổng quát về việc một dung lượng so với thể tích thì như thế nào.

::: check chk:hofr-staircase
1. Viết $N(1, 4)$ đến $N_6$, và tìm $N_5(1, a)/N_5(1, 1)$ với $4 \le a \le 5$.
2. Kiểm tra rằng $\frac13(\tau^4 + 1) = \tau^2 = \sqrt{a_\infty}$, trong đó $a_\infty = \lim a_n$.
3. $s$ có liên tục tại $a = 2$ không? Nó có khả vi tại đó không?
:::
