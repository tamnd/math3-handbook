---
title: "Mã Golay nhị phân"
source: content/D5-coding-theory/03-hamming-golay/05-hgol-golay.md
source_hash: "aa0776cc"
translator: agent
reviewed_by: ""
---

Với $t = 3$ và $n = 23$, quả cầu có kích thước như sau:
$$ V_2(23, 3) = 1 + 23 + 253 + 1771 = 2048 = 2^{11} . $$ {#eq:hgol-ball-23}
Vậy $2^{12}$ từ mã với $d = 7$ sẽ lấp đầy $\mathbb{F}_2^{23}$. Phép đếm này không nói rằng một mã như vậy tồn tại. Ta sẽ xây dựng một mã như thế. Công việc diễn ra ở độ dài 24, nơi mã là tự đối ngẫu.

## Một ma trận từ các bình phương modulo 11

Bình phương của $1, \dots, 10$ modulo 11 là $1, 4, 9, 5, 3, 3, 5, 9, 4, 1$. Gọi $Q = \{1, 3, 4, 5, 9\}$ là tập các bình phương này và đặt $D = \{0\} \cup Q$, một tập có sáu phần tử.

::: definition def:hgol-golay (Các mã Golay nhị phân)
Gọi $B$ là ma trận cỡ $12 \times 12$ trên $\mathbb{F}_2$ có các hàng và các cột được đánh số $0, \dots, 11$, với các phần tử

- phần tử $b_{00} = 0$, và $b_{0j} = b_{i0} = 1$ với $i, j \ge 1$;
- với $i, j \ge 1$, $b_{ij} = 1$ khi và chỉ khi $j - i$ modulo 11 thuộc $D$.

**Mã Golay mở rộng** $\mathcal{G}_{24}$ là mã nhị phân có ma trận sinh $[\, I_{12} \mid B \,]$. **Mã Golay nhị phân** $\mathcal{G}_{23}$ là mã thu được từ $\mathcal{G}_{24}$ bằng cách đục lỗ tại vị trí 24.
:::

::: lean def:hgol-golay
:::

Các hàng $1, \dots, 11$ của $B$, khi bỏ cột đầu tiên, là các dịch chuyển của một hàng, nên phần này của $B$ là một ma trận tuần hoàn (@fig:hgol-golay-matrix).

::: figure fig:hgol-golay-matrix {fig=d5-hgol-golay-matrix width=1}
Ma trận sinh $[\, I_{12} \mid B \,]$ của $\mathcal{G}_{24}$. Một ô tô đậm là một chữ số 1. Hàng đầu tiên và cột đầu tiên của $B$ tạo thành phần viền. Trong phần còn lại, mỗi hàng là hàng ngay trên nó dịch đi một bước, và hàng đầu tiên trong số đó có các chữ số 1 tại $D = \{0, 1, 3, 4, 5, 9\}$.
:::

::: algorithm alg:hgol-golay (Ma trận sinh của mã Golay mở rộng)
Đầu ra: các hàng $g_0, \dots, g_{11}$ của $[\, I_{12} \mid B \,]$.

1. đánh dấu các thặng dư $x^2$ modulo 11 với $x = 0, \dots, 10$
2. với $i = 0, \dots, 11$
3. | đặt $g_i$ là từ đơn vị có một chữ số 1 tại vị trí $i + 1$
4. | với $j = 0, \dots, 11$
5. | | nếu đúng một trong hai số $i$, $j$ bằng 0, đặt một chữ số 1 tại vị trí $13 + j$ của $g_i$
6. | | nếu $i, j \ge 1$ và $j - i$ modulo 11 đã được đánh dấu, đặt một chữ số 1 tại vị trí $13 + j$ của $g_i$
:::

::: lean alg:hgol-golay
:::

```go file=examples/D5/golay/golay.go region=golay
var square [11]bool // 0 and the squares 1, 3, 4, 5, 9 modulo 11
for x := range 11 {
    square[x*x%11] = true
}
for i := range 12 {
    g[i] = 1 << i // the identity matrix
    for j := range 12 {
        border := (i == 0) != (j == 0)
        circulant := i > 0 && j > 0 && square[(j-i+11)%11]
        if border || circulant {
            g[i] |= 1 << (12 + j)
        }
    }
}
```

## Mã là tự đối ngẫu

Số chữ số 1 chung của hai hàng trong ma trận tuần hoàn phụ thuộc vào các hiệu trong $D$.

::: proposition prop:hgol-golay-self-dual (Mã Golay mở rộng là tự đối ngẫu)
1. Với mỗi $a \not\equiv 0$ modulo 11, có đúng 3 cặp $(x, y) \in D \times D$ với $x - y \equiv a$.
2. Ta có $B B^{\mathsf T} = I_{12}$ trên $\mathbb{F}_2$.
3. Mã $\mathcal{G}_{24}$ là một mã $[24, 12]$ tự đối ngẫu, và mọi trọng số của nó đều chia hết cho 4.
:::

::: proof
*Phần 1.* Gọi $N(a)$ là số cặp như vậy. Đổi chỗ $x$ và $y$ cho $N(-a) = N(a)$. Cho $s \in Q$. Tích của hai bình phương khác không là một bình phương khác không, nên phép nhân với $s$ ánh xạ $Q$ lên $Q$ và $D$ lên $D$. Nó ánh xạ các cặp có hiệu $a$ lên các cặp có hiệu $sa$. Vậy $N(sa) = N(a)$, và với $a = 1$ ta được $N(s) = N(1)$ với mọi $s \in Q$. Mặt khác, $-1 \equiv 10$ không thuộc $Q$, và các số đối của $1, 3, 4, 5, 9$ là $10, 8, 7, 6, 2$. Vậy mọi $a \not\equiv 0$ đều thuộc $Q$ hoặc thuộc $-Q$, và cả mười số $N(a)$ đều bằng nhau. Có $6 \cdot 5 = 30$ cặp với $x \ne y$. Vậy $N(a) = 3$.

*Phần 2.* Phần tử của $B B^{\mathsf T}$ ứng với các hàng $i$ và $i'$ là số chữ số 1 chung của hai hàng, lấy modulo 2.

- Hàng 0 có mười một chữ số 1, và hàng $i \ge 1$ có $1 + 6 = 7$ chữ số 1. Cả hai số đều lẻ, nên các phần tử trên đường chéo bằng 1.
- Hàng 0 và hàng $i \ge 1$ có chung sáu chữ số 1 của phần tuần hoàn, vì $b_{00} = 0$. Số này chẵn, nên phần tử tương ứng bằng 0.
- Cho $i \ne i'$ với $i, i' \ge 1$. Hai hàng có chung chữ số 1 ở cột 0. Một cột $j \ge 1$ có chữ số 1 ở cả hai hàng khi cả $x = j - i$ và $y = j - i'$ đều thuộc $D$, và khi đó $x - y \equiv i' - i$. Theo phần 1, có 3 cột như vậy. Vậy hai hàng có chung $1 + 3 = 4$ vị trí, và phần tử tương ứng bằng 0.

*Phần 3.* Ma trận $G = [\, I \mid B \,]$ có hạng 12 và $G G^{\mathsf T} = I + B B^{\mathsf T} = I + I = 0$. Vậy mã là tự trực giao với $k = 12 = 24/2$, và nó tự đối ngẫu. Hàng 0 của $G$ có trọng số $1 + 11 = 12$, còn các hàng khác có trọng số $1 + 7 = 8$. Các số này chia hết cho 4, nên mọi trọng số đều chia hết cho 4, theo @prop:lcod-even-weights.
:::

::: lean prop:hgol-golay-self-dual
:::

## Không có từ trọng số 4

Còn phải loại trừ trọng số 4. Viết một từ độ dài 24 dưới dạng $(u, v)$ với hai nửa $u, v \in \mathbb{F}_2^{12}$. Các từ mã là các từ $(u, uB)$. Có một cách mô tả thứ hai, trong đó vai trò của hai nửa được đổi cho nhau. Ma trận $B$ vuông và $B B^{\mathsf T} = I$, nên cũng có $B^{\mathsf T} B = I$. Do đó $B^{\mathsf T} \, [\, I \mid B \,] = [\, B^{\mathsf T} \mid I \,]$. Vì $B^{\mathsf T}$ khả nghịch, $[\, B^{\mathsf T} \mid I \,]$ là một ma trận sinh của cùng mã đó. Các từ mã cũng là các từ $(v B^{\mathsf T}, v)$. Các hàng của $B^{\mathsf T}$ là các cột của $B$. Cột 0 có trọng số 11, còn các cột khác có trọng số 7. Vậy các hàng của ma trận thứ hai cũng có các trọng số 12 và 8.

::: proposition prop:hgol-no-weight-4 (Không có từ trọng số 4)
Mã $\mathcal{G}_{24}$ không có từ mã nào trọng số 4.
:::

::: proof
Giả sử $c = (u, v)$ là một từ mã trọng số 4, tức là $\operatorname{wt}(u) + \operatorname{wt}(v) = 4$. Ta xét lần lượt mọi giá trị của $\operatorname{wt}(u)$.

- Trường hợp $\operatorname{wt}(u) = 0$. Khi đó $v = uB = 0$, nên $c = 0$.
- Trường hợp $\operatorname{wt}(u) = 1$. Khi đó $c$ là một hàng của $[\, I \mid B \,]$ và có trọng số 8 hoặc 12.
- Trường hợp $\operatorname{wt}(u) = 2$. Khi đó $v$ là tổng của hai hàng của $B$. Theo @eq:lcod-weight-sum và các phép đếm ở trên, hai hàng $i, i' \ge 1$ cho $\operatorname{wt}(v) = 7 + 7 - 2 \cdot 4 = 6$. Hàng 0 và một hàng $i \ge 1$ cho $\operatorname{wt}(v) = 11 + 7 - 2 \cdot 6 = 6$. Vậy $\operatorname{wt}(c) = 8$.
- Trường hợp $\operatorname{wt}(u) = 3$. Khi đó $\operatorname{wt}(v) = 1$, nên $c = (v B^{\mathsf T}, v)$ là một hàng của $[\, B^{\mathsf T} \mid I \,]$ và có trọng số 8 hoặc 12.
- Trường hợp $\operatorname{wt}(u) = 4$. Khi đó $v = 0$, nên $u = v B^{\mathsf T} = 0$ và $c = 0$.

Mỗi trường hợp đều mâu thuẫn với $\operatorname{wt}(c) = 4$.
:::

::: lean prop:hgol-no-weight-4
:::

::: theorem thm:hgol-golay24 (Mã Golay mở rộng)
Mã $\mathcal{G}_{24}$ là một mã $[24, 12, 8]$ tự đối ngẫu, và các trọng số của nó nằm trong các số $0, 8, 12, 16, 24$.
:::

::: proof
Mọi trọng số đều chia hết cho 4, và trọng số 4 không xuất hiện. Vậy $d \ge 8$, và hàng 1 của ma trận sinh có trọng số 8. Mã chứa từ $11 \dots 1$ (@exr:lcod-self-dual-ones). Nếu $c$ có trọng số 20 thì $c + 11 \dots 1$ sẽ là một từ mã trọng số 4. Vậy trọng số 20 không xuất hiện.
:::

::: lean thm:hgol-golay24
:::

## Mã hoàn hảo độ dài 23

::: theorem thm:hgol-golay23-perfect (Mã Golay nhị phân là hoàn hảo)
Mã $\mathcal{G}_{23}$ là một mã $[23, 12, 7]$, và nó hoàn hảo với bán kính 3.
:::

::: proof
Hàng $i = 11$ của ma trận sinh có trọng số 8, và phần tử cuối cùng của nó là $b_{11, 11} = 1$, vì $0 \in D$. Vậy @prop:hgol-modify cho một mã $[23, 12, 7]$. Theo @eq:hgol-ball-23, ta có $2^{12} \cdot V_2(23, 3) = 2^{12} \cdot 2^{11} = 2^{23}$, chính là @eq:hgol-perfect-count với $t = 3$.
:::

::: lean thm:hgol-golay23-perfect
:::

Vị trí cuối cùng không có gì đặc biệt. Với mỗi vị trí, có một hàng trọng số 8 trong một trong hai ma trận sinh có chữ số 1 tại vị trí đó. Vậy đục lỗ $\mathcal{G}_{24}$ tại một vị trí bất kỳ đều cho một mã hoàn hảo $[23, 12, 7]$. Theo chiều ngược lại, mọi từ của $\mathcal{G}_{24}$ đều có trọng số chẵn, nên chữ cái cuối cùng là bit chẵn lẻ của các chữ cái còn lại. Vậy $\mathcal{G}_{24}$ là mã mở rộng của $\mathcal{G}_{23}$.

Vì $\mathcal{G}_{23}$ hoàn hảo, mỗi hội chứng trong $2^{11}$ hội chứng của nó ứng với đúng một lỗi trọng số không quá 3. Một bảng gồm 2048 đại diện là một bộ giải mã đầy đủ. Với $p = 0.01$, kênh nhị phân đối xứng gây ra hơn 3 lỗi trong 23 bit với xác suất $7.6 \cdot 10^{-5}$, theo @eq:hgol-fail. Mười hai bit gửi đi không qua mã hóa bị lỗi với xác suất $0.11$.

## Đếm các trọng số

Một chương trình có thể xét cả 4096 từ. Thuật toán tiếp theo chỉ cộng thêm một hàng cho mỗi từ mới, thay vì tới $k$ hàng.

::: algorithm alg:hgol-weights (Phân bố trọng số bằng mã Gray)
Đầu vào: một ma trận sinh với các hàng $g_0, \dots, g_{k-1}$ trên $\mathbb{F}_p$, $p$ nguyên tố. Đầu ra: các số $A_w$ là số từ mã trọng số $w$.

1. đặt $x = 0$, $A_0 = 1$, và $A_w = 0$ với $w \ge 1$
2. với $i = 1, 2, \dots, p^k - 1$
3. | gọi $p^m$ là lũy thừa lớn nhất của $p$ chia hết $i$
4. | đặt $x \leftarrow x + g_m$
5. | đặt $w = \operatorname{wt}(x)$ và $A_w \leftarrow A_w + 1$
6. trả về $A$
:::

Để thấy mỗi từ mã xuất hiện đúng một lần, hãy viết $i$ trong cơ số $p$ với các chữ số $i_0, i_1, \dots$. Ta khẳng định rằng sau bước $i$, hệ số của $g_m$ trong $x$ là $i_m - i_{m+1}$ modulo $p$. Gọi $p^m$ là lũy thừa lớn nhất của $p$ chia hết $i$. Bước từ $i - 1$ sang $i$ đổi các chữ số $0, \dots, m - 1$ từ $p - 1$ thành 0 và tăng chữ số $m$ lên 1. Theo modulo $p$, cả $m + 1$ chữ số này đều tăng 1. Vậy các hiệu ở dưới $m$ không đổi, còn hiệu tại $m$ tăng 1. Đó chính là bước 4. Các hiệu xác định các chữ số, đi từ chữ số cuối cùng xuống. Vậy các giá trị $i$ khác nhau cho các bộ hệ số khác nhau.

```go file=examples/D5/golay/golay.go region=gray
word := uint64(0)
count[0] = 1
for i := uint64(1); i < 1<<len(g); i++ {
    word ^= g[bits.TrailingZeros64(i)]
    count[bits.OnesCount64(word)]++
}
```

Chương trình cho bảng sau (@fig:hgol-golay-weights). Ở đây đó là kết quả của một phép tính, và Chương 10 sẽ chứng minh nó.

| trọng số | 0 | 7 | 8 | 11 | 12 | 15 | 16 | 23 | 24 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $\mathcal{G}_{24}$ | 1 | | 759 | | 2576 | | 759 | | 1 |
| $\mathcal{G}_{23}$ | 1 | 253 | 506 | 1288 | 1288 | 506 | 253 | 1 | |

::: figure fig:hgol-golay-weights {fig=d5-hgol-golay-weights width=1}
Phân bố trọng số của $\mathcal{G}_{23}$ và $\mathcal{G}_{24}$. Phép đục lỗ tách cột tại 8 thành các cột tại 7 và 8, cột tại 12 thành 11 và 12, và cột tại 16 thành 15 và 16.
:::

Phương pháp này cần $p^k - 1$ bước. Với một mã nhị phân có $k = 40$, đó là khoảng $1.1 \cdot 10^{12}$ bước.

::: check chk:hgol-golay
1. Viết ra sáu vị trí của các chữ số 1 trong phần tuần hoàn của hàng 2 của $B$.
2. Tổng các số $A_w$ của $\mathcal{G}_{24}$ là một lũy thừa của 2. Đó là lũy thừa nào, và vì sao?
3. Trong chứng minh của @prop:hgol-no-weight-4, vì sao cần đến ma trận sinh thứ hai?
:::
