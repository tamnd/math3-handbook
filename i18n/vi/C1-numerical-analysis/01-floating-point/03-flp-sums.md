---
title: Tổng và tích
source: content/C1-numerical-analysis/01-floating-point/03-flp-sums.md
source_hash: "70906d1a"
translator: agent
reviewed_by: ""
---

Cộng $1$ rồi một nghìn bản sao của $u = 2^{-53}$ trong độ chính xác kép, từ trái sang phải. Mỗi tổng riêng $1 + u$ là một trường hợp hòa, và nó đi về $1$, nên mọi số hạng đều bị mất và tổng tính được là $1$. Theo thứ tự ngược lại, tổng $1000u$ của các số hạng nhỏ là chính xác, và phép cộng cuối cho $1.000000000000111$, số kép gần $1 + 1000u$ nhất. Thứ tự có ảnh hưởng, và mục này tìm xem ảnh hưởng đến mức nào.

## Phép cộng đệ quy

Vòng lặp đơn giản cộng từng số hạng một vào một tổng đang chạy. Đây là phép cộng đệ quy.

```go file=examples/C1/floating/floating.go region=sum-recursive
s := 0.0
for _, xi := range x {
    s += xi // one rounding error at each step
}
return s
```

Cho $s_k = x_1 + \dots + x_k$ là các tổng riêng chính xác và $\hat{s}_k$ là các tổng riêng tính được, với $\hat{s}_1 = x_1$. Theo @eq:flp-model, mỗi bước là
$$ \hat{s}_k = (\hat{s}_{k - 1} + x_k)(1 + \delta_k) , \qquad \lvert \delta_k \rvert \le u , \quad k = 2, \dots, n . $$ {#eq:flp-sum-step}

::: theorem thm:flp-recursive-sum (Sai số của phép cộng đệ quy)
Cho $x_1, \dots, x_n$ là các số của $F$ với $nu < 1$, và cho $\hat{s}$ là tổng của chúng được tính từ trái sang phải theo mô hình chuẩn. Khi đó
$$ \hat{s} = \sum_{i = 1}^{n} x_i (1 + \theta_i) , \qquad \lvert \theta_1 \rvert \le \gamma_{n - 1} , \quad \lvert \theta_i \rvert \le \gamma_{n - i + 1} \ (i \ge 2) , $$ {#eq:flp-sum-backward}
và do đó
$$ \lvert \hat{s} - s \rvert \le \gamma_{n - 1} \sum_{i = 1}^{n} \lvert x_i \rvert . $$ {#eq:flp-sum-forward}
:::

::: proof
Khai triển @eq:flp-sum-step. Số hạng $x_1$ đi vào tại $\hat{s}_1$ và được nhân với $1 + \delta_k$ ở mỗi bước $k = 2, \dots, n$, tức là với $n - 1$ thừa số. Số hạng $x_i$ với $i \ge 2$ đi vào ở bước $i$ và được nhân với $1 + \delta_k$ với $k = i, \dots, n$, tức là với $n - i + 1$ thừa số. Vậy
$$ \hat{s} = x_1 \prod_{k = 2}^{n} (1 + \delta_k) + \sum_{i = 2}^{n} x_i \prod_{k = i}^{n} (1 + \delta_k) . $$
Theo @lem:nla-gamma, một tích của $m$ thừa số như vậy là $1 + \theta$ với $\lvert \theta \rvert \le \gamma_m$, và điều này cho @eq:flp-sum-backward. Khi đó $\hat{s} - s = \sum_i x_i \theta_i$, và mỗi $\lvert \theta_i \rvert \le \gamma_{n - 1}$ vì $\gamma_m$ tăng theo $m$. Bất đẳng thức tam giác cho @eq:flp-sum-forward.
:::

::: lean thm:flp-recursive-sum
:::

Vậy tổng tính được là tổng chính xác của các số hạng đã bị thay đổi một lượng tương đối không quá $\gamma_{n - 1} \approx (n - 1) u$, một sai số ngược nhỏ theo cách nói của @sec:flp-stability. Cận @eq:flp-sum-forward là tương đối so với $\sum \lvert x_i \rvert$, không phải so với $\lvert s \rvert$. Với các số hạng cùng dấu, hai đại lượng này bằng nhau; nếu các số hạng triệt tiêu nhau, sai số tương đối có thể lớn.

Dạng thứ hai của mô hình, $\hat{s}_k (1 + \eta_k) = \hat{s}_{k - 1} + x_k$, cho thấy ảnh hưởng của thứ tự. Lấy tổng $\hat{s}_k = \hat{s}_{k - 1} + x_k - \eta_k \hat{s}_k$ theo $k = 2, \dots, n$:
$$ \lvert \hat{s} - s \rvert = \Bigl\lvert \sum_{k = 2}^{n} \eta_k \hat{s}_k \Bigr\rvert \le u \sum_{k = 2}^{n} \lvert \hat{s}_k \rvert . $$ {#eq:flp-sum-partial}
Các tổng riêng nhỏ cho một sai số nhỏ, nên các số hạng cùng dấu tốt nhất nên được cộng theo thứ tự độ lớn tăng dần.

## Phép cộng theo cặp

Trong phép cộng đệ quy, các số hạng đầu tiên đi qua gần $n$ lần làm tròn. Phép cộng theo cặp cộng các số hạng theo từng cặp, rồi cộng các tổng của các cặp theo từng cặp, như các vòng đấu của một giải đấu.

::: proposition prop:flp-pairwise (Sai số của phép cộng theo cặp) {lean="none: chứng minh dài: quy nạp trên hai nửa của tổng trong mô hình chuẩn của thư viện này"}
Cho $n \le 2^{r}$, và cho $\hat{s}$ là tổng của $x_1, \dots, x_n$ được tính bằng cách chia các số hạng thành hai nửa, cộng mỗi nửa theo cùng cách đó, và cộng hai kết quả. Nếu $ru < 1$ thì
$$ \hat{s} = \sum_{i = 1}^{n} x_i (1 + \theta_i) , \quad \lvert \theta_i \rvert \le \gamma_r , \qquad \lvert \hat{s} - s \rvert \le \gamma_{r} \sum_{i = 1}^{n} \lvert x_i \rvert . $$ {#eq:flp-pairwise}
:::

::: proof
Bằng quy nạp theo $r$, mỗi $x_i$ đến $\hat{s}$ sau khi được nhân với không quá $r$ thừa số $1 + \delta$. Với $r = 0$, không có phép làm tròn nào. Với $r \ge 1$, mỗi nửa có không quá $2^{r - 1}$ số hạng, nên các số hạng của nó mang không quá $r - 1$ thừa số, và phép cộng cuối thêm một thừa số. Khi đó @lem:nla-gamma và bất đẳng thức tam giác cho @eq:flp-pairwise.
:::

Vậy phép cộng theo cặp thay $\gamma_{n - 1}$ bằng $\gamma_{\lceil \log_2 n \rceil}$, với cùng $n - 1$ phép cộng. Hàm Go cộng các khối có không quá 8 số hạng từ trái sang phải, để bớt các lời gọi. Khi đó mỗi số hạng đi qua không quá 7 lần làm tròn trong khối của nó và $\lceil \log_2 n \rceil - 3$ lần ở trên khối, nên cận là $\gamma_{\lceil \log_2 n \rceil + 4}$.

```go file=examples/C1/floating/floating.go region=sum-pairwise
if len(x) <= 8 { // a short block: add from left to right
    s := 0.0
    for _, xi := range x {
        s += xi
    }
    return s
}
m := len(x) / 2
return SumPairwise(x[:m]) + SumPairwise(x[m:])
```

## Phép cộng có bù

Sai số làm tròn của một phép cộng có thể được tính chính xác. Một thuật toán của W. Kahan dùng điều này [@kahan1965].

::: lemma lem:flp-two-sum (Sai số của một tổng thuộc hệ) {lean="none: thư viện này chưa có phép làm tròn đến số gần nhất trong một hệ cơ số 2, và riêng mô hình chuẩn không suy ra được phát biểu này"}
Cho $a$ và $b$ là các số của một hệ $F$ với $\beta = 2$, và giả sử $\operatorname{fl}(a + b)$ không bị tràn. Khi đó sai số $e = a + b - \operatorname{fl}(a + b)$ thuộc $F$, và $\lvert e \rvert \le \min(\lvert a \rvert, \lvert b \rvert)$.
:::

::: proof
Cho $s = \operatorname{fl}(a + b)$. Vì $a$ thuộc $F$ nên $\lvert e \rvert \le \lvert a + b - a \rvert = \lvert b \rvert$, và tương tự $\lvert e \rvert \le \lvert a \rvert$. Cho $0 < \lvert b \rvert \le \lvert a \rvert$ và cho $k$ là số mũ của $b$. Khi đó $a$, $b$ và $s$ là các bội nguyên của $2^{k - p + 1}$, vì khoảng cách chỉ tăng theo số mũ, và $e$ cũng vậy. Cùng với $\lvert e \rvert \le \lvert b \rvert < 2^{k + 1}$, điều này cho $e = m 2^{k - p + 1}$ với $\lvert m \rvert < 2^{p}$, nên $e$ thuộc $F$.
:::

Phương pháp của Kahan giữ một số hiệu chỉnh $c$, phần của tổng mà lần làm tròn trước đã làm mất, và trừ nó khỏi số hạng kế tiếp. Đây là **phép cộng có bù**, còn gọi là phép cộng Kahan.

::: algorithm alg:flp-kahan (Phép cộng có bù)
1. $s \leftarrow 0$, $c \leftarrow 0$
2. với $i = 1, \dots, n$
3. | $y \leftarrow x_i - c$
4. | $t \leftarrow s + y$
5. | $c \leftarrow (t - s) - y$
6. | $s \leftarrow t$
7. trả về $s$
:::

Trong số học chính xác, $c = 0$. Trong dấu phẩy động, $t - s$ là phần của $y$ đã đi vào tổng, và $(t - s) - y$ là số đối của phần đã bị mất.

```go file=examples/C1/floating/floating.go region=sum-kahan
s, c := 0.0, 0.0 // the sum and the correction
for _, xi := range x {
    y := xi - c     // the term with the lost part of the last step
    t := s + y      // the new sum, rounded
    c = (t - s) - y // what the rounding added; minus the lost part
    s = t
}
return s
```

Theo một kết quả của T. Dekker [@knuth1997, Section 4.2.2; @muller2018, Chapter 4], nếu $\lvert s \rvert \ge \lvert y \rvert$ thì dòng 4 và dòng 5 cho chính xác $c = t - (s + y)$: sai số của dòng 4, số này thuộc $F$ theo @lem:flp-two-sum.

::: theorem thm:flp-kahan (Sai số của phép cộng có bù) {lean="none: thư viện này chưa có phép làm tròn đến số gần nhất trong một hệ cơ số 2, và chứng minh của cận này dài"}
Cho $\hat{s}$ là tổng của $x_1, \dots, x_n$ được tính bằng @alg:flp-kahan trong số học nhị phân với phép làm tròn đến số gần nhất. Khi đó
$$ \lvert \hat{s} - s \rvert \le \bigl( 2u + O(nu^2) \bigr) \sum_{i = 1}^{n} \lvert x_i \rvert . $$ {#eq:flp-kahan}
:::

Chứng minh đầy đủ là một phân tích dài theo từng trường hợp [@goldberg1991, Theorem 8; @higham2002, Section 4.3]. Ta chứng minh số hạng bậc nhất trong trường hợp chính, khi dòng 5 là chính xác.

::: proof
Cho $s_i$, $c_i$, $y_i$ và $t_i = s_i$ là các giá trị sau bước $i$, với $s_0 = c_0 = 0$, và giả sử dòng 5 là chính xác, nên $c_i = t_i - s_{i - 1} - y_i$. Dòng 3 cho $y_i = (x_i - c_{i - 1})(1 + \eta_i)$ với $\lvert \eta_i \rvert \le u$. Đặt $S_i = s_i - c_i$. Khi đó
$$ S_i = s_{i - 1} + y_i = S_{i - 1} + c_{i - 1} + (x_i - c_{i - 1})(1 + \eta_i) = S_{i - 1} + x_i + \eta_i (x_i - c_{i - 1}) . $$
Lấy tổng theo $i$ với $S_0 = 0$: $S_n = s + \sum_i \eta_i (x_i - c_{i - 1})$. Đáp số là $\hat{s} = s_n = S_n + c_n$, nên
$$ \lvert \hat{s} - s \rvert \le \lvert c_n \rvert + u \sum_{i = 1}^{n} \lvert x_i \rvert + u \sum_{i = 1}^{n} \lvert c_{i - 1} \rvert . $$
Mỗi $c_i$ là một sai số làm tròn của dòng 4, nên $\lvert c_i \rvert \le u \lvert s_i \rvert \le u (1 + O(nu)) \sum_k \lvert x_k \rvert$. Điều này cho @eq:flp-kahan.
:::

Hằng số $2u$ không phụ thuộc vào $n$ khi $nu$ còn nhỏ, với cái giá là bốn phép toán cho mỗi số hạng thay vì một. Trên các số hạng của ví dụ mở đầu, ví dụ Go in ra tổng đệ quy, tổng theo cặp và tổng có bù:

```text
1 1.0000000000001106 1.000000000000111
```

@fig:flp-summation so sánh ba phương pháp trên các số hạng ngẫu nhiên trong độ chính xác đơn.

::: figure fig:flp-summation {fig=c1-flp-summation width=0.9}
Sai số tương đối của tổng $n$ số hạng ngẫu nhiên từ $[0, 1]$ trong độ chính xác đơn, $u = 2^{-24}$, trên các thang theo lũy thừa của mười. Phép cộng đệ quy (các chấm) tăng gần như $\sqrt{n} \, u$, thấp hơn nhiều so với cận $(n - 1) u$ của nó (đường nét đứt phía trên). Phép cộng theo cặp ở gần $u$. Phép cộng có bù ở tại hoặc dưới $u$ (đường nét đứt phía dưới) với mọi $n$.
:::

Cận này giả sử rằng mọi sai số làm tròn đều có độ lớn lớn nhất và cùng dấu. Các sai số ngẫu nhiên triệt tiêu nhau một phần, nên tổng của chúng tăng như $\sqrt{n} \, u$ [@higham2002, Section 2.8]. Đây là một quy tắc kinh nghiệm, không phải một định lý.

## Tích và thương

Một tích của $n$ số, theo thứ tự bất kỳ, là $x_1 \cdots x_n (1 + \theta)$ với $\lvert \theta \rvert \le \gamma_{n - 1}$, vì mỗi phép nhân hay phép chia thêm một thừa số $1 + \delta$ (@exr:flp-product). Vậy các chuỗi tích và thương giữ được một sai số tương đối nhỏ. Chỉ các tổng của các số khác dấu mới có thể làm mất nó, chủ đề của mục sau.

::: pitfall pit:flp-reassociate
Đừng để một trình biên dịch sắp xếp lại một tổng dấu phẩy động. Trong số học chính xác, $(t - s) - y = 0$ trong @alg:flp-kahan, và một trình biên dịch dùng điều này sẽ xóa mất số hiệu chỉnh. Go không bao giờ sắp xếp lại các phép cộng, nhưng một số trình biên dịch C thì có, với các tùy chọn cho số học nhanh.
:::

::: check chk:flp-sums
1. Tìm cận @eq:flp-sum-forward với $n = 10^{6}$ trong độ chính xác kép.
2. Các số hạng $1, 2^{-60}, 2^{-60}, \ldots$ nên được cộng theo thứ tự nào, và vì sao?
3. Chạy @alg:flp-kahan bằng tay trên $1, u, u$ trong độ chính xác kép. Sau mỗi bước, $c$ và $s$ bằng bao nhiêu?
:::
