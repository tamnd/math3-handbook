---
title: Những gì N3 đã làm và những gì còn lại
source: content/N6-measure/01-riemann-not-enough/02-riem-n3.md
source_hash: "179d24e5"
translator: agent
reviewed_by: ""
---

N3 đã gặp các ví dụ của @sec:riem-limits và đã sửa chữa tích phân trên một khoảng. Mục này nhắc lại những gì nó đã làm và những gì nó không cho ta.

## Phủ các số hữu tỉ

Hãy bắt đầu bằng một phép tính. Đặt một khoảng mở quanh mỗi gai của @fig:riem-rational-spikes, có tâm tại $r_n$ và độ dài $\varepsilon 2^{-n-1}$. Với $\varepsilon = \frac1{10}$, năm khoảng đầu tiên có độ dài
$$ 0.025, \quad 0.0125, \quad 0.00625, \quad 0.003125, \quad 0.0015625 , $$
và dù ta lấy bao nhiêu khoảng, tổng vẫn không quá $\frac{\varepsilon}{2} = 0.05$. Vì $\varepsilon$ tùy ý, các số hữu tỉ của $[0, 1]$ có [[measure-zero|độ đo không]] theo nghĩa của N3: với mỗi $\varepsilon > 0$ chúng nằm trong một hợp các khoảng mở $I_1, I_2, \dots$ với $\sum_k |I_k| < \varepsilon$ (@def:leb-measure-zero).

Cùng một cách phủ dùng được cho mọi danh sách.

::: proposition prop:riem-rationals-null (Các tập đếm được có độ đo không)
Mọi tập [[countable-set|đếm được]] $A \subseteq \mathbb{R}$ đều có độ đo không. Đặc biệt, tập $\mathbb{Q}$ của mọi số hữu tỉ, và tập $\mathbb{Q} \cap [0, 1]$, có độ đo không.
:::

::: proof
Nếu $A$ hữu hạn hoặc rỗng, liệt kê các điểm của nó là $a_1, \dots, a_m$; nếu không, liệt kê chúng là $a_1, a_2, \dots$ (@def:countable). Cho $\varepsilon > 0$, và gọi $I_n$ là khoảng mở độ dài $\varepsilon 2^{-n-1}$ có tâm tại $a_n$. Khi đó $A \subseteq \bigcup_n I_n$ và $\sum_n |I_n| \le \varepsilon \sum_{n \ge 1} 2^{-n-1} = \frac{\varepsilon}{2} < \varepsilon$. Tập $\mathbb{Q}$ đếm được (@thm:rationals-countable), và tập con $\mathbb{Q} \cap [0, 1]$ của nó cũng vậy.
:::

Danh sách $r_1, r_2, \dots$ của @fig:riem-rational-spikes sắp các số hữu tỉ của $[0, 1]$ theo mẫu số của chúng, và chương trình `slices` dựng danh sách theo đúng thứ tự này.

::: algorithm alg:riem-rationals (Các số hữu tỉ của đoạn đơn vị theo mẫu số)
1. cho một mẫu số lớn nhất $Q$
2. bắt đầu danh sách với $0 = \frac01$ và $1 = \frac11$
3. với $q = 2, \dots, Q$
4. | với $p = 1, \dots, q - 1$
5. | | nếu $\gcd(p, q) = 1$, thêm $\frac{p}{q}$ vào danh sách
6. trả về danh sách
:::

```go file=examples/N6/slices/slices.go region=rationals
rs := []Frac{{0, 1}, {1, 1}}
for q := 2; q <= qmax; q++ {
    for p := 1; p < q; p++ {
        if gcd(p, q) == 1 {
            rs = append(rs, Frac{p, q})
        }
    }
}
return rs
```

Phép kiểm thử của gói kiểm tra rằng $Q = 8$ cho $23$ số hữu tỉ không lặp lại. Nó cũng kiểm tra rằng cách phủ trong chứng minh, được tính bởi `Cover`, có tổng độ dài nhỏ hơn $\varepsilon / 2$ và đặt mỗi $r_n$ vào bên trong khoảng của nó.

Một khoảng $[a, b]$ với $a < b$ không có độ đo không (@thm:leb-interval-not-null), còn [[cantor-set|tập Cantor]] không đếm được thì có (@ex:leb-cantor-null): độ đo không nói về kích thước, không phải về việc đếm.

## Tiêu chuẩn Lebesgue

Kết quả đầu tiên của N3 giải thích các ví dụ là tiêu chuẩn Lebesgue: một hàm bị chặn trên $[a, b]$ khả tích Riemann khi và chỉ khi các điểm gián đoạn của nó lập thành một tập có độ đo không (@thm:leb-criterion). Hàm Dirichlet gián đoạn trên $[0, 1]$, còn $\mathbf 1_S$ và hàm $V'$ của Volterra gián đoạn trên tập Cantor béo $S$. Ngược lại, [[thomae-function|hàm Thomae]] gián đoạn đúng tại các số hữu tỉ, một tập có độ đo không theo @prop:riem-rationals-null, và nó khả tích.

Tiêu chuẩn này cũng gợi ý một cách chữa. Nếu giá trị của một hàm trên một tập có độ đo không không nên có ý nghĩa gì, thì $D$, vốn bằng $0$ trừ trên tập không $\mathbb{Q} \cap [0, 1]$, nên có tích phân bằng $0$.

## Tích phân Riesz

Sau đó N3 đã dựng một tích phân trong đó điều này xảy ra. Một hàm bậc thang $\varphi$ có tích phân $\sum_i c_i (x_i - x_{i-1})$ (@def:leb-step-function). Một hàm trên là giới hạn hầu khắp nơi của một dãy tăng các hàm bậc thang có tích phân bị chặn. Một hàm là [[lebesgue-integrable|khả tích Lebesgue]] nếu nó là hiệu của hai hàm trên, với hiệu các tích phân của chúng là tích phân của nó (@def:leb-integrable, @def:leb-integral). Với một hàm khả tích Riemann, tích phân mới trùng với tích phân cũ (@thm:leb-riemann-agree).

Với tích phân này, cả ba ví dụ của @sec:riem-limits đều được sửa chữa. Hàm Dirichlet bằng $0$ [[almost-everywhere|hầu khắp nơi]], nên nó khả tích với tích phân $0$. Hàm chỉ thị $\mathbf 1_S$ bằng $1 - u$ với hàm trên $u = \lim (1 - \varphi_k)$, nên nó khả tích với tích phân $1 - \frac12 = \frac12$. N3 đã phát biểu định lý hội tụ đơn điệu và định lý hội tụ bị chặn (@thm:leb-monotone-convergence, @thm:leb-dominated-convergence) và tính đầy đủ của $L^1$ (@thm:leb-l1-complete); Chương 6 và 8 chứng minh chúng.

## Những gì còn lại

Tích phân Riesz được dựng từ các hàm bậc thang trên một khoảng, và điều đó giới hạn nó theo bốn cách.

1. Kích thước của các tập. N3 chỉ quyết định được một tập có độ đo không hay không.
2. Các không gian khác, như mặt cầu hay không gian các lần tung đồng xu.
3. Các độ đo khác, như độ đo đếm hay độ đo $dF$ của một hàm tăng.
4. Một lý thuyết tổng quát: các định lý giới hạn, định lý Fubini và phép vi phân cho mọi độ đo.

Phần còn lại của chương này hỏi khái niệm kích thước tự nhiên nhất trên $\mathbb{R}$ sẽ là gì, và nhận ra rằng nó không thể được định nghĩa trên mọi tập.

::: check chk:riem-n3
1. Phủ tập $\{1, \frac12, \frac13, \dots\}$ bằng các khoảng mở có tổng độ dài nhỏ hơn $\frac1{100}$.
2. Tập các số trong $[0, 1]$ có khai triển thập phân hữu hạn có độ đo không hay không?
3. Hàm Thomae bằng $0$ tại các số vô tỉ. Tích phân Riemann của nó trên $[0, 1]$ bằng bao nhiêu, và vì sao?
:::
