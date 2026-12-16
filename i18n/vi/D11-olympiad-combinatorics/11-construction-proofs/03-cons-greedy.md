---
title: Lựa chọn tham lam
source: content/D11-olympiad-combinatorics/11-construction-proofs/03-cons-greedy.md
source_hash: "3eca1b39"
translator: agent
reviewed_by: ""
---

Một phép xây dựng tham lam đưa ra lựa chọn tốt nhất ở mỗi bước và không bao giờ quay lại. Nó nhanh và dễ mô tả. Phần việc nằm ở chứng minh. Ta phải chứng tỏ rằng quy tắc tham lam không bao giờ bị kẹt và kết quả của nó đủ tốt. Đôi khi quy tắc thất bại, và khi đó một ví dụ nhỏ cho thấy chỗ thất bại.

## Phân số Ai Cập

Các thư lại của Ai Cập cổ đại viết phân số thành tổng các phân số đơn vị $1/n$ có mẫu số khác nhau, chẳng hạn $3/4 = 1/2 + 1/4$. Có phải mọi phân số giữa 0 và 1 đều viết được theo cách này không? Trong số các quy tắc trong cuốn Liber Abaci năm 1202 của mình, Leonardo xứ Pisa đưa ra một quy tắc tham lam [@sigler2002]: lấy phân số đơn vị lớn nhất không vượt quá phần còn lại, và lặp lại.

::: proposition prop:cons-egyptian (Phương pháp tham lam cho phân số Ai Cập)
Cho $p$ và $q$ là các số nguyên dương với $p < q$. Phương pháp tham lam viết $p/q$ thành tổng các phân số đơn vị có mẫu số khác nhau, và nó dùng nhiều nhất $p$ phân số như vậy.
:::

::: proof
Cho $r = p/q$ là phần còn lại, ở dạng tối giản, với $0 < r < 1$. Phân số đơn vị lớn nhất $1/n$ với $1/n \le r$ có $n = \lceil q/p \rceil$. Vậy $n - 1 < q/p \le n$, điều này cho

$$
(n - 1) p < q \le np \qquad \text{và} \qquad \frac{1}{n} \le \frac{p}{q} < \frac{1}{n - 1}.
$$ {#eq:cons-ceiling}

Ở đây $n \ge 2$, vì $p < q$. Phần còn lại sau bước này là

$$
\frac{p}{q} - \frac{1}{n} = \frac{np - q}{qn}.
$$

Tử số của nó thỏa mãn $0 \le np - q < p$ theo @eq:cons-ceiling, và việc rút gọn phân số chỉ có thể làm giảm tử số. Vậy tử số của phần còn lại giảm ở mỗi bước. Nó không thể giảm mãi, nên sau nhiều nhất $p$ bước phần còn lại bằng 0 và phương pháp dừng.

Các mẫu số khác nhau. Theo @eq:cons-ceiling, phần còn lại nhỏ hơn

$$
\frac{1}{n - 1} - \frac{1}{n} = \frac{1}{n(n - 1)} \le \frac{1}{n}.
$$

Vậy phân số đơn vị tiếp theo nhỏ hơn $1/n$, và mẫu số của nó lớn hơn $n$. Các mẫu số tăng lên ở mỗi bước.
:::

Tử số là một đơn biến, như trong Chương 3: một số tự nhiên giảm ở mỗi bước. J. J. Sylvester đưa ra chứng minh này năm 1880 [@sylvester1880]. Phía bên trái của @fig:cons-greedy cho thấy phương pháp trên $7/15$. Bước thứ nhất lấy $1/3$ và để lại $2/15$. Bước thứ hai lấy $1/8$, vì $\lceil 15/2 \rceil = 8$, và để lại $1/120$. Vậy $7/15 = 1/3 + 1/8 + 1/120$.

::: figure fig:cons-greedy {fig=d11-cons-greedy}
Trái: phương pháp tham lam viết $7/15$ thành $1/3 + 1/8 + 1/120$. Thanh trên cùng có độ dài 1 với $7/15$ được tô đậm, và bên dưới nó ba phân số đơn vị lấp đầy cùng độ dài đó; phân số cuối cùng là một mảnh rất mỏng. Phải: các đồng xu có giá trị 1, 3 và 4 và số tiền 6. Thuật toán tham lam lấy đồng xu lớn nhất còn vừa và dùng ba đồng xu, $4 + 1 + 1$, nhưng hai đồng xu, $3 + 3$, là đủ.
:::

Chứng minh cho một cận $p$ số hạng, và phương pháp không phải lúc nào cũng dùng ít số hạng hay mẫu số nhỏ. Với $5/121$, phương pháp tham lam cho

$$
\frac{5}{121} = \frac{1}{25} + \frac{1}{757} + \frac{1}{763309} + \frac{1}{873960180913} + \frac{1}{1527612795642093418846225},
$$

trong khi $5/121 = 1/33 + 1/121 + 1/363$ dùng ba số hạng và các mẫu số nhỏ. Phương pháp tham lam chứng minh rằng một cách khai triển tồn tại. Nó không tìm ra cách tốt nhất.

Chương trình trong examples/D11/debruijn chạy phương pháp với các phân số chính xác có kích thước bất kỳ. Phần còn lại r là một phân số a/b ở dạng tối giản, và $\lceil b/a \rceil$ được tính bằng $\lfloor (b + a - 1)/a \rfloor$.

```go file=examples/D11/debruijn/debruijn.go region=greedy
for r.Sign() > 0 {
    a, b := r.Num(), r.Denom()
    n := new(big.Int).Add(b, new(big.Int).Sub(a, big.NewInt(1)))
    n.Quo(n, a) // n = ceil(b/a)
    dens = append(dens, n)
    r.Sub(r, new(big.Rat).SetFrac(big.NewInt(1), n))
}
```

Các kiểm thử chạy nó trên mọi phân số có mẫu số đến 60. Mỗi lần, các mẫu số tăng dần, tổng đúng, và có nhiều nhất $p$ số hạng.

## Khi thuật toán tham lam thất bại

Trả một số tiền bằng các đồng xu, dùng ít đồng xu nhất có thể. Quy tắc tham lam lấy đồng xu lớn nhất còn vừa, hết lần này đến lần khác. Với các đồng xu 1, 3 và 4, số tiền 6 cho thấy sự thất bại: thuật toán tham lam trả $4 + 1 + 1$ với ba đồng xu, nhưng $3 + 3$ dùng hai đồng. Phía bên phải của @fig:cons-greedy cho thấy cả hai cách. Với các đồng xu 1, 2, 5 và 10, thuật toán tham lam luôn tốt nhất, và @exr:cons-coins-best chứng minh điều này bằng một lập luận trao đổi.

Một quy tắc tham lam có thể không tốt nhất nhưng vẫn đủ tốt. [[greedy-coloring|Tô màu tham lam]] của D1 (@alg:greedy-coloring) tô từng đỉnh một, mỗi đỉnh bằng màu nhỏ nhất mà chưa đỉnh kề nào có. Nó có thể dùng nhiều màu hơn cần thiết, nhưng không bao giờ dùng quá $\Delta + 1$ màu, trong đó $\Delta$ là bậc lớn nhất. Sau đây là một ví dụ thứ hai thuộc loại này.

::: example ex:cons-independent (Một tập lớn không có cạnh)
Một tập đỉnh của một đồ thị là độc lập khi không có cạnh nào nối hai đỉnh của nó. Cho một đồ thị có $n$ đỉnh, và cho mỗi đỉnh có bậc nhiều nhất $\Delta$. Khi đó đồ thị có một tập độc lập có ít nhất $n/(\Delta + 1)$ đỉnh.

Quy tắc tham lam: chọn một đỉnh bất kỳ, đưa nó vào tập, và xóa nó cùng các đỉnh kề của nó. Lặp lại chừng nào còn đỉnh. Các đỉnh được chọn là độc lập, vì các đỉnh kề của mỗi đỉnh được chọn đã bị xóa trước lần chọn tiếp theo. Mỗi bước xóa nhiều nhất $\Delta + 1$ đỉnh, nên có ít nhất $n/(\Delta + 1)$ bước, và tập có ít nhất $n/(\Delta + 1)$ đỉnh.
:::

Cận là chặt: một đồ thị gồm $n/(\Delta + 1)$ bản sao của đồ thị đầy đủ $K_{\Delta + 1}$ không có tập độc lập nào lớn hơn, vì mỗi bản sao chứa nhiều nhất một đỉnh của tập. @exr:cons-caro-wei khiến quy tắc tham lam chọn cẩn thận hơn và nhận được một cận tốt hơn khi các bậc khác nhau.

::: check chk:cons-greedy
1. Chạy phương pháp tham lam trên $3/7$.
2. Vì sao @eq:cons-ceiling cho $n \ge 2$?
3. Tìm số tiền nhỏ nhất mà thuật toán tham lam thất bại với các đồng xu 1, 3 và 4.
4. Trong @ex:cons-independent, áp dụng quy tắc cho chu trình $C_6$. Tập có thể có những kích thước nào, tùy theo các lựa chọn, và cận hứa hẹn điều gì?
:::
