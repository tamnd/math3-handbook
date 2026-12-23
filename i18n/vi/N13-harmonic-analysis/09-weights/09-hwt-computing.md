---
title: "Tính toán"
source: content/N13-harmonic-analysis/09-weights/09-hwt-computing.md
source_hash: "5d8327f1"
translator: agent
reviewed_by: ""
---

## Đặc trưng của một bảng

Trong mục này số chiều là $1$. Một chương trình biết $w$ và $v = w^{-1/(p-1)}$ qua các trung bình của chúng trên $m$ ô bằng nhau của một khoảng.

::: algorithm alg:hwt-characteristic (Đặc trưng của một bảng)
Đầu vào: các trung bình $w_0, \dots, w_{m-1}$ của $w$ và $v_0, \dots, v_{m-1}$ của $v$ trên $m$ ô bằng nhau, và $p > 1$.

1. Với mỗi ô đầu $i$ cho ô cuối $j$ chạy từ $i$ đến $m - 1$.
2. Lưu tổng của $w_i, \dots, w_j$ và tổng của $v_i, \dots, v_j$. Mỗi bước cộng một số vào mỗi tổng.
3. Chia các tổng cho $j - i + 1$, và tính (trung bình của $w$)(trung bình của $v)^{p-1}$. Kết quả là giá trị lớn nhất.
:::

```go file=examples/N13/weights/weights.go region=characteristic
for i := range w {
    sumW, sumV := 0.0, 0.0
    for j := i; j < len(w); j++ {
        sumW += w[j]
        sumV += v[j]
        cells := float64(j - i + 1)
        c := sumW / cells * math.Pow(sumV/cells, p-1)
        if c > best {
            best, from, to = c, i, j
        }
    }
}
return best, from, to
```

Chi phí là $O(m^2)$, cho mọi khoảng trong $\frac12 m(m+1)$ khoảng. Kết quả là một cận dưới của $[w]_{A_p}$, và nó không thể giảm khi ta chia mỗi ô thành các phần bằng nhau. Với $|x|^{1/2}$ trên $[0, 1]$ chương trình tìm được $\frac43$, và trên $[-1, 1]$ với $2000$ ô nó tìm được $1.500000$. Ở đó một khoảng tốt nhất là $[-0.070, 0.975]$, và thương của hai phần của nó là $0.0718$ như trong @ex:hwt-half. Với hàm trọng có bước nhảy và $t = 9$ nó tìm được $\frac{100}{36} = 2.778$.

Một bảng hữu hạn không bao giờ chứng tỏ được rằng $w \in A_p$, vì $[w]_{A_p}$ là một cận trên đúng theo mọi cỡ. Với $|x|$ và $p = 2$ trung bình của $\frac{1}{|x|}$ trên ô đầu tiên là vô hạn. Nếu dùng các giá trị tại trung điểm các ô thay cho các trung bình, chương trình tìm được các số hữu hạn, và chúng tăng như $\log m$.

## Một hàm trội thuộc $A_1$

::: algorithm alg:hwt-algorithm (Thuật toán Rubio de Francia cho một bảng)
Đầu vào: một bảng $h \ge 0$, một toán tử dưới tuyến tính $S$ trên các bảng với $\lVert Sh \rVert_2 \le B \lVert h \rVert_2$, và số $N$ các số hạng.

1. Bắt đầu với $g = h$ và số hạng $h$.
2. Lặp lại $N$ lần: thay số hạng bằng $\frac{1}{2B} S(\text{số hạng})$, và cộng nó vào $g$.
:::

```go file=examples/N13/weights/weights.go region=algorithm
g := append([]float64(nil), h...)
term := h
for k := 1; k <= terms; k++ {
    term = s(term)
    for i := range term {
        term[i] /= 2 * b
        g[i] += term[i]
    }
}
return g
```

Ta lấy $S$ là hàm cực đại của bảng: $(Mh)_i$ là trung bình lớn nhất của $h$ trên các khối ô chứa ô $i$. Một hợp hữu hạn các khoảng là hợp của một số khoảng trong chúng, chọn sao cho mỗi điểm bị phủ không quá hai lần. Vậy tổng của $h$ trên $\{Mh > \alpha\}$ ít nhất bằng $\frac\alpha2$ nhân với số ô trong tập này. Như trong chứng minh của @thm:hmx-dyadic, điều này cho $\lVert Mh \rVert_2 \le 2 \cdot 2 \lVert h \rVert_2$, và ta lấy $B = 4$. Vì $Mh \le \max h$, số hạng thứ $k$ không quá $8^{-k} \max h$. Vậy $N = 20$ số hạng cho @lem:hwt-algorithm, không kể sai số làm tròn.

Với $20$ bảng ngẫu nhiên gồm $256$ ô, phép thử tìm được $h \le g$, $\lVert g \rVert_2 \le 1.2 \lVert h \rVert_2$ và $Mg \le 8g$.

## Các chuẩn tăng thế nào

Với $w = |x|^a$ trên đường thẳng, $p = 2$ và $|a| < 1$, tích lớn nhất của các trung bình trên các khoảng nhị phân là tích trên $[0, 1)$, tức là $\frac{1}{1 - a^2}$. Chương trình tính các cận dưới của chuẩn của $M_d$ trên $L^2(w)$. Nó dùng các hàm không đổi trên các khoảng $[2^{-j-1}, 2^{-j})$, $0 \le j < 1500$. Nó thay $M_d$ bằng toán tử tuyến tính dùng khoảng tốt nhất tại mỗi điểm, làm một bước của phương pháp lũy thừa, và lặp lại việc này.

| $a$ | $0.5$ | $0.8$ | $0.9$ | $0.95$ | $-0.5$ | $-0.9$ | $-0.95$ |
|---|---|---|---|---|---|---|---|
| $\frac{1}{1 - a^2}$ | $1.333$ | $2.778$ | $5.263$ | $10.256$ | $1.333$ | $5.263$ | $10.256$ |
| chuẩn của $M_d$ | $3.142$ | $7.463$ | $14.65$ | $28.91$ | $1.394$ | $2.351$ | $3.213$ |

Đây là các điểm của @fig:hwt-growth. Tại $a = 0.95$ chuẩn bằng $2.8$ lần đặc trưng. Với $a > 0$ các số khớp với công thức $\frac{1}{2 - 2^{(a+1)/2}}$, và theo công thức này thương đó dần tới $\frac{2}{\log 2} = 2.89$ khi $a \to 1$. Với các hình lập phương nhị phân, @thm:hwt-buckley cho phép $4$ lần. Khi $a \to -1$, cùng một đặc trưng cho một chuẩn nhỏ hơn nhiều, tăng như căn bậc hai. Vậy $[w]_{A_2}$ cho cận tốt nhất với cả lớp $A_2$, nhưng không phải với từng hàm trọng.

Với biến đổi Hilbert xem @exr:hwt-compute-hilbert. Ở đó chuẩn với $a$ và với $-a$ là như nhau, theo tính đối ngẫu.

::: check chk:hwt-computing
1. Tính bằng tay kết quả của @alg:hwt-characteristic với $p = 2$ và bảng $w = 1, 4$ với $v = \frac1w$ trong mỗi ô.
2. Vì sao kết quả của @alg:hwt-characteristic không thể giảm khi mỗi ô được chia thành các phần bằng nhau?
3. Trong @alg:hwt-algorithm, điều gì xảy ra nếu chọn $B$ lớn hơn nhiều so với chuẩn của $S$?
:::
