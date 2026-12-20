---
title: Khoảng cách p-adic
source: content/N3-real-analysis/01-metric-spaces/05-ms-p-adic.md
source_hash: "525c8818"
translator: agent
reviewed_by: ""
---

Trên đường thẳng, hai số nguyên gần nhau khi hiệu của chúng nhỏ. Lý thuyết số thường dùng một khái niệm khác: hai số nguyên gần nhau khi hiệu của chúng chia hết cho một lũy thừa bậc cao của một số nguyên tố $p$ cố định. Trong hệ cơ số 10, các số 1984 và 3984 có ba chữ số cuối trùng nhau, vì $10^3$ chia hết hiệu của chúng. Với một số nguyên tố thay cho 10, ý tưởng này cho một mêtric trên các số hữu tỉ không giống bất kỳ mêtric nào trước đây.

## Định giá p-adic và giá trị tuyệt đối p-adic

Cố định một số nguyên tố $p$ (@def:prime). Theo định lý cơ bản của số học (@thm:fundamental-theorem-arithmetic), mỗi số nguyên khác không $n$ viết được dưới dạng $n = p^k m$ với một số nguyên $k \ge 0$ và một số nguyên $m$ không chia hết cho $p$. Ta viết $v_p(n) = k$, số mũ của $p$ trong $n$. Với một số hữu tỉ khác không $x = a/b$ với các số nguyên $a$ và $b$, ta đặt
$$ v_p(x) = v_p(a) - v_p(b) . $$
Số này không phụ thuộc vào cách chọn $a$ và $b$. Nếu $a/b = c/d$ thì $ad = bc$, nên $v_p(a) + v_p(d) = v_p(b) + v_p(c)$ theo tính duy nhất của phân tích, và điều này chính là $v_p(a) - v_p(b) = v_p(c) - v_p(d)$. Số nguyên $v_p(x)$ là [định giá p-adic]{.idx} của $x$: số mũ của $p$ trong $x$, số này âm khi $p$ chia hết mẫu số.

::: definition def:ms-p-adic (Giá trị tuyệt đối p-adic)
**Giá trị tuyệt đối p-adic** của một số hữu tỉ $x$ là
$$ |x|_p = p^{-v_p(x)} \quad \text{với } x \ne 0 , \qquad |0|_p = 0 . $$
**Khoảng cách p-adic** của hai số hữu tỉ $x$ và $y$ là $|x - y|_p$.
:::

::: lean def:ms-p-adic
:::

Vậy một số hữu tỉ là nhỏ theo nghĩa $p$-adic khi tử số của nó chia hết cho một lũy thừa bậc cao của $p$. Các lũy thừa $p, p^2, p^3, \dots$ có $|p^n|_p = p^{-n}$, dần tới 0, trong khi phân số $1/p^n$ có giá trị tuyệt đối lớn $p^n$.

::: example ex:ms-p-adic-values (Một vài giá trị tuyệt đối p-adic)
1. $12 = 2^2 \cdot 3$, nên $|12|_2 = \tfrac14$, $|12|_3 = \tfrac13$, và $|12|_p = 1$ với mỗi số nguyên tố $p \ge 5$.
2. $-\tfrac{63}{550} = -\tfrac{3^2 \cdot 7}{2 \cdot 5^2 \cdot 11}$, nên giá trị tuyệt đối 3-adic của nó là $\tfrac19$, giá trị tuyệt đối 5-adic của nó là $25$, và giá trị tuyệt đối 2-adic của nó là $2$.
3. Khoảng cách 2-adic của 1984 và 3984 là $|{-2000}|_2 = 2^{-4}$, vì $2000 = 2^4 \cdot 5^3$. Khoảng cách 5-adic của chúng là $5^{-3}$, và khoảng cách 3-adic của chúng là 1.
:::

Giá trị tuyệt đối $p$-adic có chung các quy tắc của giá trị tuyệt đối thông thường, với một bất đẳng thức tam giác mạnh hơn.

::: proposition prop:ms-p-adic-rules (Các quy tắc của giá trị tuyệt đối p-adic)
Với mọi số hữu tỉ $x$ và $y$:

1. $|x|_p \ge 0$, và $|x|_p = 0$ chỉ khi $x = 0$;
2. $|xy|_p = |x|_p \, |y|_p$;
3. $|x + y|_p \le \max(|x|_p, |y|_p)$, với dấu bằng khi $|x|_p \ne |y|_p$.
:::

::: proof
Quy tắc 1 đúng theo định nghĩa. Với quy tắc 2, cho $x$ và $y$ khác không. Nhân các phân số cho thấy $v_p(xy) = v_p(x) + v_p(y)$, và khi đó $p^{-v_p(xy)} = p^{-v_p(x)} p^{-v_p(y)}$.

Với quy tắc 3, trường hợp $x$, $y$ hay $x + y$ bằng 0 là trực tiếp, nên cho cả ba khác không. Viết $x = p^k a/b$ và $y = p^l c/d$ với các số nguyên $a$, $b$, $c$ và $d$ không chia hết cho $p$, và cho $k \le l$. Khi đó
$$ x + y = p^k \, \frac{ad + p^{l-k} bc}{bd} . $$
Tử số $ad + p^{l-k} bc$ là một số nguyên và $p$ không chia hết $bd$, nên $v_p(x + y) \ge k = \min(v_p(x), v_p(y))$. Đây chính là bất đẳng thức. Nếu $k < l$ thì $p$ chia hết $p^{l-k} bc$ nhưng không chia hết $ad$, nên nó không chia hết tử số, và $v_p(x + y) = k$. Đó là trường hợp dấu bằng.
:::

::: lean prop:ms-p-adic-rules
:::

Theo quy tắc 3, với $x - y$ và $y - z$ thay cho $x$ và $y$,
$$ |x - z|_p \le \max\big(|x - y|_p, |y - z|_p\big) \le |x - y|_p + |y - z|_p . $$
Vậy khoảng cách $p$-adic là một mêtric trên $\mathbb{Q}$, và bất đẳng thức tam giác của nó đúng ở dạng mạnh hơn với giá trị lớn nhất.

::: example ex:ms-2-adic-series (Một chuỗi hội tụ về $-1$)
Các tổng riêng của $1 + 2 + 4 + 8 + \cdots$ là $s_n = 1 + 2 + \dots + 2^{n-1} = 2^n - 1$. Trên đường thẳng, chúng tăng không bị chặn. Theo khoảng cách 2-adic,
$$ |s_n - (-1)|_2 = |2^n|_2 = 2^{-n} \to 0 . $$
Vậy các tổng riêng tiến gần $-1$ tùy ý theo khoảng cách 2-adic. Công thức $1 + r + r^2 + \dots = 1/(1 - r)$ của chuỗi hình học cho $-1$ khi $r = 2$, và theo mêtric này công thức đó đúng. Dãy nào hội tụ phụ thuộc vào mêtric, ở đây theo một cách cực đoan.
:::

## Không gian siêu mêtric

::: definition def:ms-ultrametric (Siêu mêtric)
Một mêtric $d$ trên một tập $X$ là một **siêu mêtric** khi nó thỏa mãn **bất đẳng thức siêu mêtric**
$$ d(x, z) \le \max\big( d(x, y), d(y, z) \big) \qquad \text{với mọi } x, y, z \in X . $$
Một không gian mêtric với một siêu mêtric là một **không gian siêu mêtric**.
:::

::: lean def:ms-ultrametric
:::

Bất đẳng thức siêu mêtric kéo theo bất đẳng thức tam giác, vì giá trị lớn nhất của hai số không âm không quá tổng của chúng. Khoảng cách $p$-adic trên $\mathbb{Q}$ là một siêu mêtric, và mêtric rời rạc cũng vậy: nếu $x \ne z$ thì $y$ khác $x$ hoặc khác $z$, và giá trị lớn nhất ở vế phải bằng 1. Khoảng cách thông thường trên $\mathbb{R}$ thì không, vì $d(0, 2) = 2 > \max(d(0, 1), d(1, 2)) = 1$.

Hình học của một không gian siêu mêtric thật lạ đối với con mắt quen với mặt phẳng. Trong đó mỗi tam giác đều cân, với hai cạnh bằng nhau dài ít nhất bằng cạnh thứ ba. Thật vậy, cho $x$, $y$ và $z$ là ba điểm, và giả sử $d(x, y) \ne d(y, z)$, với $d(x, y) < d(y, z)$. Bất đẳng thức siêu mêtric cho $d(x, z) \le d(y, z)$. Nó cũng cho $d(y, z) \le \max(d(y, x), d(x, z))$, và giá trị lớn nhất không thể là $d(x, y)$, số này nhỏ hơn $d(y, z)$. Vậy $d(y, z) \le d(x, z)$, và $d(x, z) = d(y, z)$. Hai trong ba cạnh luôn bằng nhau, và cạnh thứ ba không dài hơn.

Các hình cầu của một không gian siêu mêtric còn lạ hơn nữa. Với một điểm $a$ của một không gian mêtric và $r > 0$, @sec:ms-balls gọi tập $B(a, r) = \{x \in X : d(a, x) < r\}$ là hình cầu mở, và tập $\overline{B}(a, r)$ gồm các điểm với $d(a, x) \le r$ là hình cầu đóng, bán kính $r$ quanh $a$.

::: theorem thm:ms-ultrametric-balls (Hình cầu trong một không gian siêu mêtric)
Cho $(X, d)$ là một không gian siêu mêtric.

1. Mỗi điểm của một hình cầu là một tâm của nó: nếu $b \in B(a, r)$ thì $B(b, r) = B(a, r)$. Điều tương tự đúng với các hình cầu đóng.
2. Hai hình cầu mở hoặc rời nhau hoặc một hình cầu chứa hình cầu kia. Điều tương tự đúng với hai hình cầu đóng.
:::

::: proof
Với phần 1, cho $b \in B(a, r)$ và $x \in B(a, r)$. Khi đó $d(b, x) \le \max(d(b, a), d(a, x)) < r$, nên $x \in B(b, r)$. Điều này cho thấy $B(a, r) \subseteq B(b, r)$. Mặt khác $a \in B(b, r)$ theo tính đối xứng, nên cùng lập luận đó với $a$ và $b$ đổi chỗ cho bao hàm còn lại. Với các hình cầu đóng, thay $<$ bằng $\le$.

Với phần 2, cho $B(a, r)$ và $B(b, s)$ có một điểm chung $c$, và cho $r \le s$. Theo phần 1, $B(a, r) = B(c, r)$ và $B(b, s) = B(c, s)$. Vì $r \le s$ nên $B(c, r) \subseteq B(c, s)$. Vậy $B(a, r) \subseteq B(b, s)$. Chứng minh cho các hình cầu đóng là tương tự.
:::

::: lean thm:ms-ultrametric-balls
:::

Trong các số nguyên với khoảng cách 2-adic, hình cầu đóng bán kính $2^{-k}$ quanh $a$ là tập các số nguyên $x$ sao cho $2^k$ chia hết $x - a$, tức là lớp $a + 2^k\mathbb{Z}$. Mỗi hình cầu như vậy tách thành hai hình cầu có bán kính bằng một nửa, quanh $a$ và quanh $a + 2^k$. Vậy các hình cầu tạo thành một cây nhị phân, như trong @fig:ms-p-adic-tree, và hai hình cầu lồng nhau khi một hình cầu nằm bên dưới hình cầu kia trong cây và rời nhau trong trường hợp ngược lại.

::: figure fig:ms-p-adic-tree {fig=n3-ms-p-adic-tree width=0.95}
Các hình cầu đóng 2-adic trong $\mathbb{Z}$ dưới dạng một cây nhị phân. Gốc là $\mathbb{Z}$, hình cầu bán kính 1 quanh mỗi số nguyên. Một hình cầu $a + 2^k\mathbb{Z}$ bán kính $2^{-k}$ tách thành hai hình cầu $a + 2^{k+1}\mathbb{Z}$ và $a + 2^k + 2^{k+1}\mathbb{Z}$ bán kính $2^{-k-1}$. Hai hình cầu hoặc lồng nhau hoặc rời nhau, như @thm:ms-ultrametric-balls khẳng định.
:::

## Tính giá trị tuyệt đối p-adic

Để tính $|x|_p$ với $x = a/b$, hãy chia $a$ cho $p$ chừng nào số dư còn bằng 0, rồi làm tương tự với $b$.

::: algorithm alg:ms-p-adic-valuation (Định giá p-adic của một số hữu tỉ)
1. cho một số nguyên tố $p$ và một số hữu tỉ $x \ne 0$, viết ở dạng tối giản $a/b$ với $b > 0$
2. đặt $k = 0$ và $m = |a|$; chừng nào $p$ chia hết $m$, đặt $m = m/p$ và $k = k + 1$
3. đặt $l = 0$ và $m = b$; chừng nào $p$ chia hết $m$, đặt $m = m/p$ và $l = l + 1$
4. trả về $v_p(x) = k - l$ và $|x|_p = p^{l - k}$
:::

Ở dạng tối giản, $p$ chia hết nhiều nhất một trong hai số $a$ và $b$, nên một trong hai vòng lặp dừng ngay. Gói Go dùng các số nguyên và phân số có kích thước bất kỳ của gói `math/big`, để kết quả là chính xác. Hàm `count` thực hiện bước 2 và 3:

```go file=examples/N3/padic/padic.go region=count
k := 0
q, r := new(big.Int), new(big.Int)
m := new(big.Int).Set(n)
for {
    q.QuoRem(m, p, r)
    if r.Sign() != 0 {
        return k
    }
    m.Set(q) // p divides m: divide it out
    k++
}
```

Các phép thử tính các giá trị của @ex:ms-p-adic-values và các khoảng cách của @ex:ms-2-adic-series với $n \le 40$. Chúng cũng kiểm tra bất đẳng thức siêu mêtric, cùng với trường hợp dấu bằng của nó, trên hàng nghìn phân số ngẫu nhiên.

::: check chk:ms-p-adic
1. Tính $|360|_2$, $|360|_3$, $|360|_5$ và $|360|_7$.
2. Tính các khoảng cách 3-adic $|\tfrac12 - 5|_3$ và $|\tfrac12 - \tfrac{1}{11}|_3$.
3. Theo khoảng cách 3-adic trên $\mathbb{Z}$, liệt kê các số nguyên nằm giữa $-10$ và $10$ thuộc hình cầu đóng bán kính $\tfrac19$ quanh 4.
:::
