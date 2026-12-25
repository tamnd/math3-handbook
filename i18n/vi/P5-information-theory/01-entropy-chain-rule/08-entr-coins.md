---
title: "Tạo một phân phối từ các lần tung đồng xu"
source: content/P5-information-theory/01-entropy-chain-rule/08-entr-coins.md
source_hash: "09cd4833"
translator: agent
reviewed_by: ""
---

Bạn có một đồng xu cân đối, và bạn cần một chữ cái ngẫu nhiên: chữ cái $a$ với xác suất $\frac13$ và chữ cái $b$ với xác suất $\frac23$. Không có số lần tung cố định nào làm được việc này, vì $n$ lần tung chỉ cho các xác suất là bội của $2^{-n}$. Nhưng bạn được phép dừng ở một thời điểm ngẫu nhiên. Trung bình bạn cần bao nhiêu lần tung?

## Cây của các lần tung

Một phương pháp thuộc loại này là một cây. Mỗi nút là một lá, hoặc có hai con, mỗi con ứng với một kết quả của một lần tung. Cây có thể vô hạn. Một cuộc đi bắt đầu tại gốc và tung đồng xu tại mỗi nút, cho đến khi tới một lá. Độ sâu của một nút là số bước kể từ gốc, nên cuộc đi tới một nút cho trước có độ sâu $d$ với xác suất $2^{-d}$. Ta luôn giả sử rằng cuộc đi tới một lá với xác suất 1. Cuộc đi tới nhiều nhất một lá, nên điều này có nghĩa là
$$ \sum_{\ell} 2^{-d(\ell)} = 1 , $$
trong đó tổng lấy theo mọi lá $\ell$, và $d(\ell)$ là độ sâu. Có nhiều nhất $2^d$ lá ở mỗi độ sâu $d$, nên các lá lập thành một tập đếm được.

::: lemma lem:entr-tree (Entropy của lá) {lean="none: đã dự kiến"}
Cho cuộc đi trong một cây tới một lá với xác suất 1. Gọi $L$ là lá này, và gọi $N$ là số lần tung. Khi đó $H(L) = \mathbb{E}[N]$. Điều này cũng đúng khi cả hai đều vô hạn.
:::

::: proof
Lá $\ell$ có xác suất $2^{-d(\ell)}$, và tại lá này $N = d(\ell)$. Vậy
$$ H(L) = \sum_\ell 2^{-d(\ell)} \log 2^{d(\ell)} = \sum_\ell 2^{-d(\ell)} d(\ell) = \mathbb{E}[N] . $$
Đây là cùng một chuỗi có các số hạng không âm.
:::

Bây giờ hãy viết một chữ cái tại mỗi lá. Cây tạo ra phân phối $p$ nếu các lá mang chữ cái $x$ có tổng xác suất $p(x)$, với mỗi $x$. Trong @fig:entr-coins các chữ cái $a$ và $b$ xen kẽ nhau dọc theo một đường đi vô hạn. Chữ cái $b$ nhận xác suất $\frac12 + \frac18 + \frac1{32} + \cdots = \frac23$, và $a$ nhận $\frac14 + \frac1{16} + \cdots = \frac13$. Có một lá ở mỗi độ sâu $k \ge 1$, nên số lần tung trung bình là $\sum k \, 2^{-k} = 2$. Entropy của chữ cái là $h(\frac13) = 0.918$, và entropy của lá là 2. Lá cho biết nhiều hơn chữ cái.

::: figure fig:entr-coins {fig=p5-entr-coins width=0.85}
Một cây tạo ra $a$ với xác suất $\frac13$ và $b$ với xác suất $\frac23$. Cây kéo dài vô hạn, với một lá ở mỗi độ sâu. Các chữ số nhị phân của $\frac13 = 0.010101\ldots$ và $\frac23 = 0.101010\ldots$ cho biết chữ cái nào đứng ở độ sâu nào.
:::

## Chi phí của một phân phối

::: theorem thm:entr-coins (Số lần tung đồng xu cho một phân phối) {lean="none: đã dự kiến"}
Cho $p$ là một phân phối trên một bảng chữ cái hữu hạn hoặc đếm được.

1. Với mỗi cây tạo ra $p$, số lần tung trung bình ít nhất là $H(p)$.
2. Nếu $H(p) < \infty$, thì có một cây tạo ra $p$ với số lần tung trung bình nhỏ hơn $H(p) + 2$.
:::

Đây là định lý của Donald Knuth và Andrew Yao [@knuthyao1976]. Cây cho phần 2 xuất phát từ các chữ số nhị phân. Viết mỗi xác suất thành $p(x) = \sum_{k \ge 0} b_k(x) 2^{-k}$ với các chữ số 0 và 1. Nếu $p(x)$ là bội của một $2^{-k}$ nào đó, ta lấy dạng hữu hạn, như $\frac12 = 0.1$ chứ không phải $0.0111\ldots$ Chữ số $b_0(x)$ chỉ bằng 1 khi $p(x) = 1$. Cây có một lá mang chữ cái $x$ ở độ sâu $k$ cho mỗi chữ số $b_k(x) = 1$.

::: proof
*Phần 1.* Cho $\ell$ là một lá mang chữ cái $x$. Xác suất của lá là một phần xác suất của $x$, nên $2^{-d(\ell)} \le p(x)$, và $d(\ell) \ge \log(1/p(x))$. Lấy trung bình trên mọi lá, trước hết trên các lá mang chữ cái $x$:
$$ \mathbb{E}[N] = \sum_x \sum_{\ell \text{ có } x} 2^{-d(\ell)} d(\ell) \ge \sum_{x : p(x) > 0} p(x) \log \frac1{p(x)} = H(p) . $$

*Phần 2: cây tồn tại.* Gọi $n_k = \sum_x b_k(x)$ là số lá mà ta muốn có ở độ sâu $k$. Mọi số hạng đều không âm, nên
$$ \sum_{k \ge 0} n_k 2^{-k} = \sum_x p(x) = 1 , $$
và mỗi $n_k$ đều hữu hạn. Nếu $n_0 = 1$, thì một chữ cái có xác suất 1. Khi đó cây chỉ gồm gốc, và không cần lần tung nào. Cho $n_0 = 0$. Ta dựng cây theo từng tầng. Giả sử mọi độ sâu nhỏ hơn $k$ đã xong, và có $r$ nút ở độ sâu $k - 1$ không phải là lá. Khi đó có $2r$ nút ở độ sâu $k$. Xác suất để cuộc đi tới độ sâu $k$ là $2r \cdot 2^{-k}$, và đó là phần mà các lá ở phía trên để lại:
$$ 2 r \cdot 2^{-k} = 1 - \sum_{j < k} n_j 2^{-j} = \sum_{j \ge k} n_j 2^{-j} \ge n_k 2^{-k} . $$
Vậy $n_k \le 2r$, và có đủ chỗ cho $n_k$ lá. Mỗi nút còn lại ở độ sâu $k$ nhận hai con. Nếu không còn nút nào, thì cây đã hoàn thành. Các lá có tổng xác suất bằng 1, nên cuộc đi kết thúc với xác suất 1. Chữ cái $x$ nhận xác suất $\sum_k b_k(x) 2^{-k} = p(x)$.

*Phần 2: độ sâu trung bình.* Chữ cái $x$ đóng góp $\nu(p(x))$ vào độ sâu trung bình, trong đó $\nu(p) = \sum_k k \, b_k 2^{-k}$ với $p = \sum_k b_k 2^{-k}$. Ta khẳng định rằng
$$ \nu(p) < p \log \frac1p + 2p \qquad \text{với } 0 < p \le 1 . $$ {#eq:entr-digits}
Với $p = 1$, đây là $0 < 2$. Cho $0 < p < 1$, và giả sử chữ số 1 đầu tiên đứng ở vị trí $m \ge 1$. Ta đã lấy dạng hữu hạn khi có dạng đó, nên $p < 2^{-(m-1)}$, và $p \log(1/p) > (m - 1) p$. Do đó
$$ \nu(p) - p \log \frac1p - 2p < \nu(p) - (m + 1) p = \sum_{k \ge m} (k - m - 1) \, b_k 2^{-k} . $$
Vị trí $k = m$ cho $-2^{-m}$, và vị trí $k = m + 1$ cho 0. Các vị trí sau đó $k = m + i$ với $i \ge 2$ đóng góp tổng cộng không vượt quá
$$ \sum_{i \ge 2} (i - 1) 2^{-m-i} = 2^{-m} \cdot \frac12 \sum_{j \ge 1} j \, 2^{-j} = 2^{-m} . $$
Vậy tổng này không vượt quá 0, và @eq:entr-digits đúng.

Bây giờ lấy tổng của @eq:entr-digits trên giá của $p$. Vế phải có tổng hữu hạn $H(p) + 2$. Hiệu của vế phải và vế trái là dương với mỗi chữ cái, nên tổng của các hiệu là dương, kể cả khi có vô hạn chữ cái. Do đó $\mathbb{E}[N] = \sum_x \nu(p(x)) < H(p) + 2$.
:::

Cho $H(p)$ hữu hạn. Khi đó dấu bằng trong phần 1 xảy ra khi và chỉ khi mỗi chữ cái của giá có đúng một lá, vì khi đó $2^{-d(\ell)} = p(x)$. Một cây như vậy tồn tại khi và chỉ khi mỗi xác suất dương có dạng $2^{-d}$ với một số nguyên $d \ge 0$. Tám con ngựa là một trường hợp như vậy. Trong @exr:entr-optimal-tree bạn sẽ chứng minh rằng cây của các chữ số là cây tốt nhất với mỗi phân phối. Vậy số lần tung trung bình nhỏ nhất là $\sum_x \nu(p(x))$.

::: example ex:entr-die-coins (Một con xúc xắc từ một đồng xu)
Một cách làm là tung ba lần, dùng sáu trong tám kết quả, và bắt đầu lại sau hai kết quả còn lại. Một vòng thành công với xác suất $\frac34$, nên trung bình là $3 \cdot \frac43 = 4$ lần tung.

Cây của các chữ số thì tốt hơn. Ta có $\frac16 = 0.0010101\ldots$ với chữ số 1 ở các vị trí 3, 5, 7, và cứ thế tiếp tục. Vậy có sáu lá ở mỗi độ sâu này, và
$$ \mathbb{E}[N] = 6 \Big( \frac38 + \frac5{32} + \frac7{128} + \cdots \Big) = \frac{11}3 = 3.667 . $$
Entropy là $\log 6 = 2.585$. Phần tiết kiệm được đến từ hai kết quả mà cách thứ nhất bỏ đi: hai kết quả ấy vẫn chứa một bit cân đối.
:::

Số 2 trong định lý có thể thay bằng một số nhỏ hơn không? Không. Với phân phối $(2^{-n}, 1 - 2^{-n})$, các chữ số của $1 - 2^{-n}$ là $n$ chữ số 1, và cây tốt nhất có trung bình $2 - 2^{1-n}$. Với $n = 10$, số này là 1.998, nhưng entropy chỉ là $h(2^{-10}) = 0.011$. Với một chữ cái, chi phí có thể khác xa entropy. Với một từ dài thì không thể. Cho $H(X)$ hữu hạn. Để tạo ra $n$ bản sao độc lập của $X$ trong một cây, trung bình ta cần ít hơn $n H(X) + 2$ lần tung (@ex:entr-copies). Vậy chi phí trung bình cho mỗi chữ cái nhỏ hơn $H(X) + \frac2n$.

## Chương trình

Chương trình không lưu cây. Chương trình giữ số `node` là vị trí hiện tại của cuộc đi trong các nút cùng độ sâu, và xếp các lá lên trước. Nếu số này nhỏ hơn $n_k$, thì cuộc đi đã tới một lá.

```go file=examples/P5/entropy/entropy.go region=walk
// Walk makes a letter x with the chance w[x]/total, where total is the sum
// of the weights, and says how many fair flips it used.
func Walk(w []int, flip func() int) (letter, flips int) {
    total := 0
    rest := make([]int, len(w))
    for x := range w {
        total += w[x]
        rest[x] = w[x]
    }
    node := 0 // our place among the free nodes and leaves of this depth
    for depth := 0; ; depth++ {
        for x := range rest {
            if rest[x] >= total { // the digit of p(x) at this place is 1
                rest[x] -= total
                if node == 0 {
                    return x, depth
                }
                node--
            }
            rest[x] *= 2
        }
        node = 2*node + flip()
    }
}
```

::: check chk:entr-coins
1. Vẽ cây tốt nhất cho phân phối $(\frac12, \frac14, \frac18, \frac18)$. Độ sâu trung bình của cây là bao nhiêu?
2. Các số $\frac38$ và $\frac58$ có các chữ số là 0.011 và 0.101. Tính số lần tung trung bình nhỏ nhất cho phân phối $(\frac38, \frac58)$, và so sánh với $h(\frac38) = 0.954$.
3. Vì sao chứng minh cần dạng hữu hạn của các chữ số?
:::
