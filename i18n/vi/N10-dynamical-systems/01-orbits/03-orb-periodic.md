---
title: Điểm bất động và điểm tuần hoàn
source: content/N10-dynamical-systems/01-orbits/03-orb-periodic.md
source_hash: "2f489c9d"
translator: agent
reviewed_by: ""
---

Các quỹ đạo đơn giản nhất là những quỹ đạo quay lại nơi chúng bắt đầu. Một điểm bất động đứng yên, và một điểm tuần hoàn quay lại sau hữu hạn bước. Mục này đếm các điểm tuần hoàn của ánh xạ nhân đôi và của ánh xạ lều từ đồ thị của chúng, bằng tay và bằng một chương trình.

## Điểm tuần hoàn

::: definition def:orb-periodic-point (Điểm tuần hoàn)
Cho $f \colon X \to X$ và $n \ge 1$. Một điểm $x$ là một **điểm tuần hoàn** chu kỳ $n$ nếu $f^n(x) = x$. Số $n$ nhỏ nhất như vậy là **chu kỳ nguyên tố** của $x$. Một điểm bất động là một điểm tuần hoàn chu kỳ $1$. Một điểm $x$ là một **điểm cuối cùng tuần hoàn** nếu $f^m(x)$ tuần hoàn với một $m \ge 0$ nào đó.
:::

Ta viết $\operatorname{Fix}(f)$ cho tập các điểm bất động và $\operatorname{Per}_n(f) = \operatorname{Fix}(f^n)$ cho tập các điểm tuần hoàn chu kỳ $n$. Một điểm chu kỳ $n$ cũng có các chu kỳ $2n, 3n, \ldots$, nên bản thân từ “chu kỳ” không xác định một số, còn “chu kỳ nguyên tố” thì có. Quỹ đạo của một điểm tuần hoàn có chu kỳ nguyên tố $n$ là một tập gồm $n$ điểm, mà ta gọi là một chu trình $n$ điểm hoặc một quỹ đạo tuần hoàn của ánh xạ. Mỗi điểm của chu trình đều tuần hoàn với cùng chu kỳ nguyên tố.

::: lemma lem:orb-prime-period
Cho $x$ có chu kỳ nguyên tố $k$. Khi đó $f^n(x) = x$ khi và chỉ khi $k$ chia hết $n$, và các điểm $x, f(x), \ldots, f^{k - 1}(x)$ đôi một khác nhau.
:::

::: proof
Nếu $n = qk$, thì $f^n(x) = (f^k)^q(x) = x$ theo @eq:orb-iterates. Ngược lại, cho $f^n(x) = x$ và viết $n = qk + r$ với $0 \le r < k$. Khi đó $x = f^n(x) = f^r(f^{qk}(x)) = f^r(x)$, nên $r = 0$ theo cách chọn $k$. Nếu $f^i(x) = f^j(x)$ với $0 \le i < j < k$, thì áp dụng $f^{k - j}$ cho ta $f^{k - (j - i)}(x) = x$ với $0 < k - (j - i) < k$, điều này không thể xảy ra.
:::

Vậy số điểm có chu kỳ nguyên tố $n$ suy ra được từ các số $|\operatorname{Per}_d(f)|$ với $d$ là các ước của $n$. Nếu $P_n$ là số điểm có chu kỳ nguyên tố $n$, bổ đề cho
$$ |\operatorname{Per}_n(f)| = \sum_{d \mid n} P_d , $$ {#eq:orb-divisor-sum}
và ta có thể giải ra $P_n$ lần lượt với từng $n$: $P_n$ bằng $|\operatorname{Per}_n(f)|$ trừ đi các $P_d$ với $d \mid n$, $d < n$. Công thức nghịch đảo Möbius của lý thuyết số viết nghiệm thành một tổng, $P_n = \sum_{d \mid n} \mu(n/d) |\operatorname{Per}_d(f)|$.

## Ánh xạ nhân đôi

Đồ thị của $D^n$ cho thấy ngay các điểm tuần hoàn của nó. Theo @eq:orb-iterates, $D^n(x) = 2^n x \bmod 1$. Trên mỗi khoảng $[j/2^n, (j + 1)/2^n)$ với $0 \le j < 2^n$, đồ thị của nó là một đoạn thẳng có hệ số góc $2^n$ đi lên từ $0$ tới $1$. Mỗi đoạn cắt đường chéo $y = x$ nhiều nhất một lần, và mọi đoạn trừ đoạn cuối cùng đều cắt nó một lần (@fig:orb-doubling).

::: proposition prop:orb-doubling-periodic (Điểm tuần hoàn của ánh xạ nhân đôi)
Ánh xạ nhân đôi $D$ trên $[0, 1)$ có đúng $2^n - 1$ điểm tuần hoàn chu kỳ $n$, đó là các điểm
$$ \frac{k}{2^n - 1} , \qquad k = 0, 1, \ldots, 2^n - 2 . $$
Các điểm tuần hoàn của $D$ là các số hữu tỉ trong $[0, 1)$ có mẫu số lẻ, và chúng trù mật trong $[0, 1)$. Các điểm cuối cùng tuần hoàn là các số hữu tỉ.
:::

::: proof
$D^n(x) = x$ nghĩa là $2^n x - x = k$ với một số nguyên $k$, nên $x = k/(2^n - 1)$, và $0 \le x < 1$ cho $0 \le k \le 2^n - 2$. Mỗi $k$ như vậy cho một điểm tuần hoàn, và các $k$ khác nhau cho các điểm khác nhau.

Mọi $k/(2^n - 1)$ đều có mẫu số lẻ. Ngược lại, cho $x = p/q$ với $q$ lẻ. Khi đó $2$ khả nghịch modulo $q$, và theo định lý Euler $2^n \equiv 1 \pmod q$ với $n = \varphi(q)$. Vậy $q$ chia hết $2^n - 1$, và $x$ có dạng $k/(2^n - 1)$. Với $n$ cố định, các điểm $k/(2^n - 1)$ cách đều nhau một khoảng $1/(2^n - 1)$, nên các điểm tuần hoàn là trù mật.

Quỹ đạo của một điểm hữu tỉ nằm trong tập hữu hạn các phân số có mẫu số của nó, nên nó cuối cùng tuần hoàn. Một điểm cuối cùng tuần hoàn $x$ có $D^m(x) = 2^m x - j$ là số hữu tỉ với một $m$ và một $j$ nào đó, nên $x$ là số hữu tỉ.
:::

Theo @eq:orb-divisor-sum, ánh xạ nhân đôi có $P_1 = 1$, $P_2 = 3 - 1 = 2$, $P_3 = 7 - 1 = 6$, $P_4 = 15 - 1 - 2 = 12$, $P_5 = 30$ và $P_6 = 63 - 1 - 2 - 6 = 54$ điểm có chu kỳ nguyên tố $n$. Chia cho $n$, ta được số chu trình: $1, 1, 2, 3, 6, 9$. Hai chu trình $3$ điểm là $\{ \frac17, \frac27, \frac47 \}$ và $\{ \frac37, \frac67, \frac57 \}$. Trong hệ nhị phân, các điểm tuần hoàn chu kỳ $n$ là các số có các chữ số lặp lại một khối $n$ chữ số, như $\frac17 = 0.\overline{001}$, và @eq:orb-doubling-binary dịch chuyển khối đó. Chương 8 phát triển tiếp từ hình ảnh này.

::: figure fig:orb-doubling {fig=n10-orb-doubling panels=3 width=1.0}
Đồ thị của ánh xạ nhân đôi $D$, của $D^2$ và của $D^3$ trên $[0, 1)$, cùng với đường chéo (nét đứt). Đồ thị của $D^n$ có $2^n$ nhánh với hệ số góc $2^n$, và nó cắt đường chéo tại $2^n - 1$ điểm $k / (2^n - 1)$: một lần, $3$ lần và $7$ lần.
:::

## Đếm bằng các khúc

Ánh xạ lều liên tục, và đồ thị của nó gồm hai đoạn thẳng. Đồ thị của $T^n$ gồm $2^n$ đoạn thẳng, mỗi đoạn đi lên từ $0$ tới $1$ hoặc đi xuống từ $1$ tới $0$ trên một khoảng có độ dài $2^{-n}$. Mỗi đoạn cắt đường chéo đúng một lần, nên $T$ có $2^n$ điểm tuần hoàn chu kỳ $n$. Số này nhiều hơn của $D$ một điểm, vì với $T$ đoạn cuối cùng cũng cắt đường chéo. Với $n = 1$ đó là $0$ và $\frac23$, và với $n = 2$ đó là $0, \frac25, \frac23, \frac45$.

Cách đếm này đúng cho mọi ánh xạ tuyến tính từng khúc liên tục $f$ của một khoảng. Một *khúc* của $f$ là một khoảng lớn nhất mà trên đó $f$ tuyến tính. Trên một khúc, hàm $f(x) - x$ tuyến tính, nên nó có một không điểm, hoặc không có, hoặc nó triệt tiêu trên cả khúc. Các không điểm được tìm từ dấu của $f(x) - x$ tại hai đầu của các khúc, bằng số học hữu tỉ chính xác. Các lần lặp $f^n$ cũng là tuyến tính từng khúc. Các điểm gãy của $f^n$ nằm trong số các điểm gãy của $f^{n-1}$ và các điểm mà $f^{n-1}$ biến thành một điểm gãy của $f$.

::: algorithm alg:orb-periodic-count (Điểm tuần hoàn của một ánh xạ tuyến tính từng khúc)
1. đầu vào: một ánh xạ tuyến tính từng khúc liên tục $f$ của một khoảng, cho bởi các điểm gãy $(X_i, Y_i)$, $0 \le i \le m$, của đồ thị với tọa độ hữu tỉ, và một số $N$
2. với $n = 1, \ldots, N$:
3. $\quad$ nếu $n > 1$, hợp thành: $g \leftarrow f \circ g$, với các điểm gãy tại các điểm gãy của $g$ và tại các điểm mà $g$ đi qua một giá trị $X_i$; ngược lại $g \leftarrow f$
4. $\quad$ gọi $(u_i, v_i)$ là các điểm gãy của đồ thị của $g$, và $d_i \leftarrow v_i - u_i$
5. $\quad$ với mỗi điểm gãy: nếu $d_i = 0$ và $d_{i+1} = 0$, dừng với một lỗi, vì cả một khúc là bất động; nếu $d_i = 0$, đếm $u_i$; nếu $d_i d_{i+1} < 0$, đếm không điểm $u_i + d_i (u_{i+1} - u_i)/(d_i - d_{i+1})$
6. $\quad$ báo cáo số đếm $c_n = |\operatorname{Per}_n(f)|$
7. trả về $c_1, \ldots, c_N$, và các số $P_n$ các điểm có chu kỳ nguyên tố $n$ từ @eq:orb-divisor-sum
:::

Phương thức `FixedPoints` của kiểu `PL` trong gói `iterate` thực hiện bước 5 với các số hữu tỉ của gói Go `math/big`.

```go file=examples/N10/iterate/iterate.go region=fixed
n := len(m.X)
d := make([]*big.Rat, n)
for i := range m.X {
    d[i] = new(big.Rat).Sub(m.Y[i], m.X[i])
}
var out []*big.Rat
for i := 0; i < n; i++ {
    if d[i].Sign() == 0 {
        if i+1 < n && d[i+1].Sign() == 0 {
            return nil, ErrInfinite
        }
        out = append(out, m.X[i])
    }
    if i+1 < n && d[i].Sign()*d[i+1].Sign() < 0 {
        // x = X[i] + d_i (X[i+1] - X[i]) / (d_i - d_{i+1})
        t := new(big.Rat).Sub(m.X[i+1], m.X[i])
        t.Mul(t, d[i])
        t.Quo(t, new(big.Rat).Sub(d[i], d[i+1]))
        out = append(out, t.Add(t, m.X[i]))
    }
}
return out, nil
```

Với ánh xạ lều, các kiểm thử xác nhận rằng $T^n$ có $2^n$ khúc và $2^n$ điểm tuần hoàn chu kỳ $n$ với $n \le 10$, với $2, 2, 6, 12, 30, 54$ điểm có chu kỳ nguyên tố từ $1$ tới $6$. Đây là các số của ánh xạ nhân đôi, trừ trường hợp $n = 1$, nơi điểm bất động thêm $\frac23$ của $T$ xuất hiện. Các kiểm thử cũng đếm cho lều thấp $x \mapsto \frac32 \min(x, 1 - x)$, có các hệ số góc $\pm\frac32$ và chiều cao $\frac34$. Bình phương của nó có $4$ khúc và $4$ điểm bất động, $0, \frac{6}{13}, \frac35, \frac{9}{13}$. Đó là các điểm bất động $0$ và $\frac35$ và chu trình $2$ điểm $\{ \frac{6}{13}, \frac{9}{13} \}$.

::: check chk:orb-periodic
1. Liệt kê sáu điểm có chu kỳ nguyên tố $3$ của $D$ và nhóm chúng thành các chu trình.
2. $D$ có bao nhiêu chu trình có chu kỳ nguyên tố $7$?
3. Chứng minh rằng $\frac25$ và $\frac45$ tạo thành một chu trình $2$ điểm của ánh xạ lều.
:::
