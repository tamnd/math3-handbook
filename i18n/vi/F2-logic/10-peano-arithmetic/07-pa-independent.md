---
title: Đúng nhưng không chứng minh được trong số học Peano
source: content/F2-logic/10-peano-arithmetic/07-pa-independent.md
source_hash: "9c1411e4"
translator: agent
reviewed_by: ""
---

Mỗi tiên đề của $\mathsf{PA}$ đều đúng trong $\mathfrak{N}$, nên mỗi định lý của $\mathsf{PA}$ đều đúng trong $\mathfrak{N}$. Chiều ngược lại không đúng. Mục này phát biểu ba định lý về $\mathsf{PA}$ và các mô hình của nó, cho thấy điều này từ những góc khác nhau. Chứng minh của chúng vượt quá phạm vi cuốn sách này. Định lý thứ nhất nói về những dãy số tăng trong một thời gian dài trước khi chạm tới $0$.

## Dãy Goodstein

Cho $b \geq 2$. Mỗi $n \geq 1$ là một tổng $d_k b^{e_k} + \dots + d_1 b^{e_1}$ với $e_k > \dots > e_1$ và các chữ số $1 \leq d_i < b$. Nếu ta viết mỗi số mũ $e_i$ theo cùng cách đó, và cả các số mũ của nó nữa, ta được một cách viết $n$ trong đó không có số nào lớn hơn $b$ xuất hiện.

::: definition def:pa-goodstein (Dãy Goodstein)
*Cách viết cơ số $b$ di truyền* của $n$ viết $n$ thành tổng các hạng $d \cdot b^{e}$ với $1 \leq d < b$, và lần lượt viết mỗi số mũ $e$ theo cách viết cơ số $b$ di truyền. Cho $\beta_b(n)$ là số nhận được khi thay mỗi $b$ trong cách viết này bằng $b + 1$. **Dãy Goodstein** bắt đầu từ $m$ là $g_0 = m$ và $g_{k + 1} = \beta_{k + 2}(g_k) - 1$ chừng nào $g_k > 0$. Nó dừng khi chạm tới $0$.
:::

::: example ex:pa-hereditary (Cách viết di truyền)
Trong cơ số $2$, $266 = 2^8 + 2^3 + 2$, và $8 = 2^3$ và $3 = 2 + 1$. Vậy
$$ 266 = 2^{2^{2 + 1}} + 2^{2 + 1} + 2 , \qquad \beta_2(266) = 3^{3^{3 + 1}} + 3^{3 + 1} + 3 = 3^{81} + 84 . $$
Số hạng tiếp theo của dãy Goodstein bắt đầu từ $266$ là $3^{81} + 83$, một số có $39$ chữ số. Trong cơ số $3$, nó là $3^{3^{3 + 1}} + 3^{3 + 1} + 2$.
:::

::: example ex:pa-goodstein-3 (Các dãy Goodstein ngắn)
Bắt đầu từ $3 = 2 + 1$: phép nâng cơ số cho $3 + 1$, nên $g_1 = 3$, trong cơ số $3$ là $3$. Phép nâng cơ số cho $4$, nên $g_2 = 3$, một chữ số trong cơ số $4$. Từ đó cơ số không còn quan trọng nữa, và $g_3 = 2$, $g_4 = 1$, $g_5 = 0$. Dãy bắt đầu từ $2$ là $2, 2, 1, 0$, và từ $1$ là $1, 0$.

Bắt đầu từ $4 = 2^2$, dãy mở đầu bằng $4, 26, 41, 60, 83, 109, 139, 173, 211$. Chẳng hạn, $26 = 2 \cdot 3^2 + 2 \cdot 3 + 2$ trở thành $2 \cdot 4^2 + 2 \cdot 4 + 2 = 42$, và $42 - 1 = 41$.
:::

@fig:pa-goodstein cho thấy các số hạng đầu của các dãy bắt đầu từ $3$ đến $6$ trên thang logarit.

::: figure fig:pa-goodstein {fig=f2-pa-goodstein width=0.95}
$12$ số hạng đầu của các dãy Goodstein bắt đầu từ $3$, $4$, $5$ và $6$, với giá trị trên thang logarit. Dãy bắt đầu từ $3$ chạm tới $0$ sau $5$ bước. Các dãy còn lại vẫn đang tăng ở bước $11$; dãy bắt đầu từ $6$ đã vượt quá hai triệu.
:::

::: algorithm alg:pa-goodstein (Một bước của dãy Goodstein)
Đầu vào: các số $n \geq 0$ và $b \geq 2$. Đầu ra: $\beta_b(n)$.

1. đặt $s = 0$ và $e = 0$
2. chừng nào $n > 0$: cho $d$ là số dư của $n$ khi chia cho $b$, và thay $n$ bằng thương; nếu $d > 0$, cộng $d \cdot (b + 1)^{\beta_b(e)}$ vào $s$, tính $\beta_b(e)$ bằng chính thuật toán này; tăng $e$ thêm $1$
3. trả về $s$
:::

Hàm `Bump` của examples/F2/arith thực hiện thuật toán với các số nguyên có kích thước bất kỳ:

```go file=examples/F2/arith/goodstein.go region=bump
B, B1 := big.NewInt(b), big.NewInt(b+1)
m := new(big.Int).Set(n)
d := new(big.Int)
sum := new(big.Int)
for e := int64(0); m.Sign() > 0; e++ {
    m.QuoRem(m, B, d) // d is the digit of b^e
    if d.Sign() > 0 {
        exp := Bump(big.NewInt(e), b)
        term := new(big.Int).Exp(B1, exp, nil)
        sum.Add(sum, term.Mul(term, d))
    }
}
return sum
```

Các bài kiểm thử kiểm tra rằng các dãy bắt đầu từ $1$, $2$ và $3$ chạm tới $0$ sau $1$, $3$ và $5$ bước, và so sánh các số hạng đầu của dãy bắt đầu từ $4$ với @ex:pa-goodstein-3.

::: theorem thm:pa-goodstein (Định lý Goodstein, phát biểu)
1. Mỗi dãy Goodstein đều chạm tới $0$ [@goodstein1944].
2. Câu của $\mathcal{L}_A$ diễn đạt phần 1 không phải là một định lý của $\mathsf{PA}$ [@kirby1982].
:::

R. Goodstein chứng minh phần 1 bằng các số thứ tự. Thay cơ số $b$ bằng số thứ tự $\omega$ trong cách viết di truyền. Phép nâng cơ số không làm thay đổi số thứ tự, và phép trừ $1$ làm nó nhỏ đi. Các số thứ tự được sắp tốt, nên dãy các số thứ tự không thể giảm mãi, và các số chạm tới $0$. Dãy bắt đầu từ $4$ quả thật chạm tới $0$, nhưng chỉ sau hơn $2^{400\,000\,000}$ bước.

Phần 2 cần một câu diễn đạt phần 1. Hàm gửi $m$ và $k$ tới $g_k$ được tính bởi một chương trình, và Chương 11 chỉ ra rằng mỗi hàm như vậy được định nghĩa bởi một công thức của $\mathcal{L}_A$. Với công thức này, phần 1 trở thành một câu $\forall m \, \exists k \, \gamma(m, k)$. L. Kirby và J. Paris đã chứng minh rằng $\mathsf{PA}$ không chứng minh được câu đó.

## Định lý Paris-Harrington

Định lý Ramsey hữu hạn nói rằng: với mọi $n$, $k$ và $m$, có $N$ với tính chất sau. Với mỗi cách tô các tập con $n$ phần tử của $\{1, \dots, N\}$ bằng $k$ màu, có một tập $H$ gồm $m$ phần tử mà mọi tập con $n$ phần tử của nó đều cùng một màu. $\mathsf{PA}$ chứng minh định lý này. J. Paris và L. Harrington thêm một điều kiện: tập $H$ phải có ít nhất $\min H$ phần tử. Phát biểu mạnh hơn này vẫn đúng, nhờ định lý Ramsey vô hạn và tính compact. Nhưng $\mathsf{PA}$ không chứng minh được nó [@paris1977].

## Định lý Tennenbaum

Một mô hình đếm được của $\mathsf{PA}$ có thể được cho tập nền $\mathbb{N}$. Khi đó $+^{\mathfrak{M}}$ và $\cdot^{\mathfrak{M}}$ là các hàm trên $\mathbb{N}$, và ta có thể hỏi liệu có chương trình nào tính được chúng không. Với $\mathfrak{N}$ thì có. S. Tennenbaum đã chứng minh rằng với các mô hình không chuẩn thì không có chương trình nào làm được.

::: theorem thm:pa-tennenbaum (Định lý Tennenbaum, phát biểu)
Cho $\mathfrak{M}$ là một mô hình không chuẩn của $\mathsf{PA}$ với tập nền $\mathbb{N}$. Khi đó cả $+^{\mathfrak{M}}$ lẫn $\cdot^{\mathfrak{M}}$ đều không tính được [@kaye1991].
:::

Vậy ta có thể chứng minh rằng các mô hình không chuẩn tồn tại, nhưng không thể viết ra một mô hình như vậy dưới dạng một chương trình. Chứng minh dùng nguyên lý tràn để mã hóa một tập mà không chương trình nào quyết định được vào một phần tử không chuẩn duy nhất. F5 định nghĩa các hàm tính được.

Các kết quả này đặt $\mathsf{PA}$ vào một vị trí ở giữa. Nó chứng minh các luật số học mà ta gặp trong thực hành, và nó quyết định mọi câu bị chặn. Nhưng nó không quyết định mọi câu. Định lý Goodstein và định lý Paris-Harrington đúng và không chứng minh được trong $\mathsf{PA}$. Chương 11 chỉ ra rằng đây không phải là khiếm khuyết của riêng các tiên đề này. Mỗi tập tiên đề đúng mà một chương trình có thể liệt kê đều để lại một câu đúng nào đó không được chứng minh.

::: check chk:pa-independent
1. Viết $35$ theo cách viết cơ số $2$ di truyền, và tính $\beta_2(35)$.
2. Tính dãy Goodstein bắt đầu từ $2$, và kiểm tra rằng nó có các số hạng như trong @ex:pa-goodstein-3.
3. Định lý Goodstein đúng trong $\mathfrak{N}$, và $\mathsf{PA}$ không chứng minh nó. Khi đó định lý đầy đủ nói gì về các mô hình của $\mathsf{PA}$?
:::
