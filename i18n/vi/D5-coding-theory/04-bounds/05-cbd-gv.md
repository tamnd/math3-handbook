---
title: "Cận Gilbert-Varshamov"
source: content/D5-coding-theory/04-bounds/05-cbd-gv.md
source_hash: "4120ca17"
translator: agent
reviewed_by: ""
---

Đến đây ta đã biết những gì các mã không thể làm. Bây giờ ta chứng minh rằng có những mã lớn. Chứng minh đầu tiên là phép tìm kiếm đơn giản nhất: chọn các từ mã lần lượt từng từ một, và không bao giờ quay lại.

::: theorem thm:cbd-gv (Cận Gilbert-Varshamov)
Với $1 \le d \le n$ và $q \ge 2$,
$$ A_q(n, d) \ge \frac{q^n}{V_q(n, d - 1)} . $$ {#eq:cbd-gv}
Đây là **cận Gilbert-Varshamov**.
:::

::: proof
Chọn các từ $c_1, c_2, \dots$ sao cho mỗi từ mới có khoảng cách ít nhất $d$ đến mọi từ đã chọn trước đó, chừng nào còn một từ như vậy. Không gian là hữu hạn, nên việc chọn dừng lại với một tập $M$ từ. Khi đó mọi từ của không gian có khoảng cách nhiều nhất $d - 1$ đến một $c_i$ nào đó. Vậy $M$ quả cầu bán kính $d - 1$ phủ không gian (@fig:cbd-greedy). Mỗi quả cầu có $V_q(n, d - 1)$ từ, nên $M \, V_q(n, d - 1) \ge q^n$.
:::

::: lean thm:cbd-gv
:::

::: figure fig:cbd-greedy {fig=d5-cbd-greedy width=1}
Cách chọn tham lam, vẽ trong mặt phẳng. Mỗi từ mã chặn quả cầu bán kính $d - 1$ quanh nó. Các quả cầu có thể chồng lên nhau, và việc chọn chỉ dừng khi chúng phủ mọi từ.
:::

Chứng minh không phụ thuộc vào thứ tự mà ta xét các từ. Nếu ta xét các từ nhị phân theo thứ tự tăng dần, như các số trong cơ số hai, ta được một mã cố định cho mỗi cặp $n$ và $d$.

::: algorithm alg:cbd-lexicode (Mã tham lam)
Đầu vào: $n \ge 1$ và $1 \le d \le n$. Đầu ra: một mã nhị phân độ dài $n$ với mọi khoảng cách ít nhất là $d$.

1. Cho $C$ là danh sách rỗng.
2. Với $x = 0, 1, \dots, 2^n - 1$, đọc như các từ độ dài $n$ trong cơ số hai:
   | nếu $d(x, c) \ge d$ với mọi $c$ trong $C$, thêm $x$ vào $C$.
3. Trả về $C$.
:::

::: lean alg:cbd-lexicode
:::

```go file=examples/D5/bounds/bounds.go region=lexicode
var code []uint64
for x := uint64(0); x < 1<<n; x++ {
    keep := true
    for _, c := range code {
        if bits.OnesCount64(x^c) < d {
            keep = false
            break
        }
    }
    if keep {
        code = append(code, x)
    }
}
return code
```

Chương trình so sánh mỗi từ trong $2^n$ từ với nhiều nhất $|C|$ từ mã. Với $n = 7$ và $d = 3$, nó trả về 16 từ. Chúng tạo thành một mã tuyến tính, và mã này có các tham số của mã Hamming của A1. Với $n = 8$ và $d = 4$, nó cũng trả về 16 từ, là số lớn nhất có thể. Nhưng một mã tham lam có thể quá nhỏ. Với $n = 9$ và $d = 5$, chương trình tìm được 4 từ, trong khi $A_2(9, 5) = 6$.

::: example ex:cbd-gap (Khoảng trống)
Với $n = 10$ và $d = 5$, ta có $V_2(10, 4) = 386$, nên cận dưới là $1024/386 \approx 2.7$, tức là 3 từ. Chương trình tham lam tìm được 8 từ, và mã lớn nhất có 12 từ. Với $n = 100$ và $d = 11$, cận dưới vào khoảng $2^{55.9}$ và cận Hamming vào khoảng $2^{73.8}$.
:::

## Mã tuyến tính, từng cột một

Nói chung mã tham lam trong chứng minh không tuyến tính. Phương pháp của Varshamov cho một mã tuyến tính. Nó chọn các cột của một ma trận kiểm tra, và @thm:lcod-columns cho biết những cách chọn nào được phép.

::: theorem thm:cbd-varshamov (Cận Varshamov) {lean="none: chứng minh dựng ma trận từng cột một và đếm các tổng của một số ít cột; chứng minh dài"}
Cho $q$ là một lũy thừa của số nguyên tố, $1 \le k \le n - 1$ và $2 \le d \le n$. Nếu
$$ V_q(n - 1, d - 2) < q^{n - k} , $$ {#eq:cbd-varshamov}
thì có một mã $[n, k]_q$ với khoảng cách tối thiểu ít nhất là $d$.
:::

::: proof
Đặt $r = n - k$, khi đó $1 \le r \le n - 1$. Ta chọn các cột $h_1, \dots, h_n$ trong $\mathbb{F}_q^r$ sao cho không $h_i$ nào là tổ hợp tuyến tính của $d - 2$ cột trước nó hoặc ít hơn.

Lấy $r$ vectơ đơn vị trước. Chúng độc lập, nên thỏa mãn điều kiện. Bây giờ cho $r < i \le n$, và giả sử $h_1, \dots, h_{i-1}$ đã được chọn. Một tổ hợp của nhiều nhất $d - 2$ cột trong số đó được cho bởi $i - 1$ hệ số của nó, tức là một từ độ dài $i - 1$ có trọng số nhiều nhất $d - 2$. Có $V_q(i - 1, d - 2) \le V_q(n - 1, d - 2) < q^r$ từ như vậy. Vậy các tổ hợp không lấp đầy $\mathbb{F}_q^r$, và ta có thể chọn $h_i$ ở ngoài chúng (@fig:cbd-varshamov).

Giả sử có $d - 1$ cột hoặc ít hơn phụ thuộc tuyến tính. Khi đó trong một hệ thức giữa chúng, cột cuối cùng có hệ số khác không là một tổ hợp của nhiều nhất $d - 2$ cột trước nó, điều này không thể xảy ra. Vậy mọi $d - 1$ cột đều độc lập. Ma trận $H$ có các cột này có hạng $r$, nhờ các vectơ đơn vị. Vậy nó là ma trận kiểm tra của một mã $[n, k]_q$, và theo @thm:lcod-columns, khoảng cách tối thiểu của mã này ít nhất là $d$.
:::

Định lý nói “ít nhất là $d$”, vì cách chọn có thể tốt hơn điều ta đòi hỏi. Hai trường hợp mà định lý bỏ qua đều dễ. Với $d = 1$, mã nào cũng được, và với $k = n$, mã duy nhất là $\mathbb{F}_q^n$, có $d = 1$.

::: figure fig:cbd-varshamov {fig=d5-cbd-varshamov width=1}
Việc chọn các cột với $q = 2$, $r = 4$ và $d = 4$, sau năm cột $h_1, \dots, h_5$. Các cột màu xám là 0 và các tổng của hai cột đã chọn, nên chúng bị chặn. Ba cột còn tự do.
:::

::: algorithm alg:cbd-varshamov (Các cột của một ma trận kiểm tra)
Đầu vào: một số nguyên tố $p$, $r \ge 1$, $d \ge 2$ và một độ dài $n$. Đầu ra: nhiều nhất $n$ cột của $\mathbb{F}_p^r$, trong đó $d - 1$ cột bất kỳ đều độc lập.

1. Với mỗi $x \in \mathbb{F}_p^r$, lưu $w(x)$, số nhỏ nhất các cột đã chọn có tổ hợp bằng $x$, hoặc $d - 1$ nếu số này lớn hơn $d - 2$.
2. Chọn các vectơ đơn vị, và cập nhật $w$ sau mỗi lần chọn $h$: với $x \in \mathbb{F}_p^r$ và $a \ne 0$, thay $w(x + ah)$ bằng $w(x) + 1$ nếu giá trị này nhỏ hơn.
3. Chừng nào còn ít hơn $n$ cột và có một $x$ với $w(x) = d - 1$:
   | chọn $x$ đầu tiên như vậy làm cột tiếp theo, và cập nhật $w$.
:::

Bảng có $p^r$ ô, và mỗi cột mới tốn khoảng $p^{r+1}$ bước. Với $p = 2$, $r = 4$ và $d = 4$, @thm:cbd-varshamov hứa hẹn 5 cột, vì $V_2(4, 2) = 11 < 16$ và $V_2(5, 2) = 16$. Chương trình tìm được 8 cột, là ma trận kiểm tra của một mã $[8, 4, 4]$. Chứng minh bi quan vì nhiều tổ hợp trùng nhau.

## Một mã tuyến tính ngẫu nhiên

Chứng minh thứ ba lấy một mã ngẫu nhiên. Nó cho kết quả kém hơn cận Varshamov một chút, nhưng cho thấy phần lớn các mã tuyến tính đều tốt như vậy.

::: proposition prop:cbd-random-linear (Các mã tuyến tính ngẫu nhiên) {lean="none: dựa trên prop:lcod-random-contains"}
Cho $q$ là một lũy thừa của số nguyên tố, $1 \le k \le n$ và $1 \le d_0 \le n$, và cho $C$ là một mã $[n, k]_q$ ngẫu nhiên phân phối đều. Khi đó
$$ \mathbb{P}(C \text{ có khoảng cách tối thiểu nhỏ hơn } d_0) \le \frac{(q^k - 1)(V_q(n, d_0 - 1) - 1)}{q^n - 1} . $$ {#eq:cbd-random-linear}
Vậy nếu $(q^k - 1)(V_q(n, d_0 - 1) - 1) < q^n - 1$ thì có một mã $[n, k]_q$ với khoảng cách tối thiểu ít nhất là $d_0$.
:::

::: proof
Khoảng cách tối thiểu của $C$ là trọng số khác không nhỏ nhất của nó (@thm:lcod-min-weight). Vậy nó nhỏ hơn $d_0$ khi và chỉ khi $C$ chứa một trong $V_q(n, d_0 - 1) - 1$ từ khác không có trọng số nhiều nhất $d_0 - 1$. Mỗi từ đó nằm trong $C$ với xác suất $(q^k - 1)/(q^n - 1)$, theo @prop:lcod-random-contains. Theo tính tuyến tính của kỳ vọng (@thm:linearity-expectation-finite), vế phải của @eq:cbd-random-linear là số trung bình các từ như vậy trong $C$. Theo bất đẳng thức Markov (@prop:dp-markov), nó chặn trên xác suất để có ít nhất một từ như vậy. Nếu nó nhỏ hơn 1 thì có một mã không chứa từ nào như vậy.
:::

Từ 0 nằm trong mọi mã tuyến tính, nên không được đếm nó. Ở đây $C$ luôn có số chiều $k$. Trong mô hình kia của Chương 2, một ma trận $G$ cỡ $k \times n$ ngẫu nhiên phân phối đều, hạng có thể nhỏ hơn $k$. Lập luận vẫn đúng trong mô hình đó. Nếu $mG$ có trọng số ít nhất $d_0 \ge 1$ với mọi $m \ne 0$ thì không có $m$ khác không nào cho $mG = 0$, nên $G$ có hạng $k$ (@exr:cbd-random-linear).

Với $q = 2$, $n = 100$ và $d = 11$, lập luận mã ngẫu nhiên cho $k = 55$, và điều kiện của Varshamov cho $k = 59$. Cận Hamming loại trừ $k \ge 74$.

::: check chk:cbd-gv
1. Tính cận Gilbert-Varshamov cho $A_2(7, 3)$ và so sánh nó với giá trị đúng.
2. Với $d = 3$ và $q = 2$, @thm:cbd-varshamov nói gì? So sánh với các mã Hamming.
3. Trong chứng minh của @thm:cbd-gv, vì sao ta dùng các quả cầu bán kính $d - 1$ mà không dùng bán kính $\lfloor (d - 1)/2 \rfloor$?
:::
