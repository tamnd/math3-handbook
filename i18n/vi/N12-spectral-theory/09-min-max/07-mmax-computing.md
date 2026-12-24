---
title: "Tính các cận"
source: content/N12-spectral-theory/09-min-max/07-mmax-computing.md
source_hash: "4d6e3d1e"
translator: agent
reviewed_by: ""
---

Phương pháp Rayleigh-Ritz cần ma trận của dạng trong một cơ sở trực chuẩn và các trị riêng của ma trận ấy. Bất đẳng thức Temple còn cần $A u$ và một cận dưới $\nu$ cho phần còn lại của phổ. Với $A = -\frac{d^2}{dx^2} + x^4$ trong cơ sở Hermite, ta có sẵn cả hai thứ, và hai cận gặp nhau tại $1.0603620905$.

::: algorithm alg:mmax-ritz (Rayleigh-Ritz với các phép quay Jacobi)
1. đầu vào: ma trận đối xứng $h = (q(\varphi_i, \varphi_j))$ cỡ $n \times n$ cho một cơ sở trực chuẩn $\varphi_1, \ldots, \varphi_n$ của $L$
2. đặt $S = h$ và $V = I$
3. lặp lại: với mỗi cặp $p < q$ có $S_{pq} \ne 0$, lấy phép quay $J$ trong mặt phẳng của $p$ và $q$ với $(J^T S J)_{pq} = 0$, và đặt $S \leftarrow J^T S J$ và $V \leftarrow V J$; dừng khi $\sum_{p < q} S_{pq}^2 \le 10^{-26} \sum_{i, j} h_{ij}^2$
4. trả về các phần tử trên đường chéo của $S$ theo thứ tự tăng, tức là các giá trị Ritz, và các cột tương ứng của $V$, tức là các hệ số của các vectơ Ritz
:::

```go file=examples/N12/minmax/minmax.go region=ritz
theta := (s[q][q] - s[p][p]) / (2 * s[p][q])
t := 1 / (math.Abs(theta) + math.Sqrt(theta*theta+1))
if theta < 0 {
    t = -t
}
c := 1 / math.Sqrt(t*t+1)
sn := t * c
for k := 0; k < n; k++ {
    skp, skq := s[k][p], s[k][q]
    s[k][p] = c*skp - sn*skq
    s[k][q] = sn*skp + c*skq
    vkp, vkq := v[k][p], v[k][q]
    v[k][p] = c*vkp - sn*vkq
    v[k][q] = sn*vkp + c*vkq
}
for k := 0; k < n; k++ {
    spk, sqk := s[p][k], s[q][k]
    s[p][k] = c*spk - sn*sqk
    s[q][k] = sn*spk + c*sqk
}
```

Đoạn mã là phép quay cho một cặp $p < q$ trong bước 3. Nó giữ $S$ đồng dạng với $h$ và chuyển phần độ lớn của $S_{pq}$ vào đường chéo; khi tổng ngoài đường chéo đã nhỏ, sau mỗi lượt quét, tổng mới vào cỡ bình phương của tổng cũ, sai khác một hằng số nhân. Các cột của $V$ vẫn trực chuẩn. Cột thứ nhất được trả về trong bước 4, ứng với phần tử nhỏ nhất trên đường chéo của $S$, cho vectơ Ritz $u = \sum_j V_{j1} \varphi_j$, có chuẩn $1$ và $q(u) = \nu_1$.

::: algorithm alg:mmax-temple (Cận dưới Temple)
1. đầu vào: các hệ số $c$ của một vectơ đơn vị $u = \sum_{j < n} c_j \varphi_j$, các số $a_{ij} = \langle \varphi_i, A \varphi_j \rangle$ với $j < n$ và với mọi $i$ của một họ trực chuẩn có không gian sinh chứa các $A \varphi_j$, và $\nu$
2. đặt $w = a c$, nên $A u = \sum_i w_i \varphi_i$, và đặt $e = \sum_{i < n} c_i w_i$ và $s = \sum_i w_i^2$
3. nếu $e \ge \nu$, dừng: không có cận nào
4. trả về $e - (s - e^2)/(\nu - e)$
:::

```go file=examples/N12/minmax/minmax.go region=temple
ax2 := 0.0
for i := range a {
    w := 0.0
    for j := range c {
        w += a[i][j] * c[j]
    }
    ax2 += w * w
    if i < len(c) {
        e += c[i] * w
    }
}
if e >= nu {
    return 0, e, ErrGap
}
lower = e - (ax2-e*e)/(nu-e)
```

Với dao động tử bậc bốn, $x^4 g_j$ nằm trong không gian sinh bởi $g_{j-4}, \ldots, g_{j+4}$, nên $A$ đưa không gian sinh bởi $g_0, \ldots, g_{n-1}$ vào không gian sinh bởi $g_0, \ldots, g_{n+3}$, và khối $(n+4) \times n$ của ma trận trong @alg:krel-hermite-matrix cho $A u$ một cách chính xác. Mỗi $g_j$ thuộc $D(A)$: nó là một đa thức nhân với $e^{-x^2/2}$, và với $v \in Q(A)$, tích $v \bar g_j'$ có đạo hàm khả tích và dần tới $0$ tại $\pm\infty$. Vậy tích phân từng phần cho $q(v, g_j) = \langle v, f \rangle$ với $f = -g_j'' + x^4 g_j \in L^2$, và phần 4 của @thm:qfrm-representation áp dụng được.

Số $\nu$ có được từ một phép so sánh. Vì $(x^2 - a)^2 \ge 0$ nên $x^4 \ge 2a x^2 - a^2$ với mọi $a > 0$. Vậy $A \ge A_a = -\frac{d^2}{dx^2} + 2a x^2 - a^2$ theo nghĩa của dạng, và $Q(A) \subset Q(A_a)$. Đổi tỉ lệ trong @ex:sadj-oscillator thì được các trị riêng $\sqrt{2a} (2k + 1) - a^2$ của $A_a$, và @cor:mmax-monotone cho $\mu_{k+1}(A) \ge \sqrt{2a}(2k + 1) - a^2$. Cách chọn tốt nhất $2a = (2k+1)^{2/3}$ cho
$$ \mu_{k+1}(A) \ge \tfrac34 (2k + 1)^{4/3} . $$ {#eq:mmax-quartic-lower}
Với $k = 1$, đây là $\nu = \frac34 \cdot 3^{4/3} \approx 3.2451 \le \mu_2$, nên @thm:mmax-temple áp dụng được. Dùng một số $\nu$ thô chỉ làm cận kém đi một ít, vì sai số là bình phương của chuẩn phần dư chia cho $\nu - e$.

Bảng dưới đây cho cận trên $\nu_1$ và cận Temple của vectơ Ritz với $n$ hàm Hermite, tính bằng `Quartic` trong `examples/N12/minmax`. Với $n$ chẵn, hàm cuối cùng $g_{n-1}$ là hàm lẻ, nên cả hai giá trị bằng các giá trị ứng với $n - 1$.

| $n$ | cận trên | cận dưới Temple |
| --- | --- | --- |
| $2$ | $1.25$ | $-0.504$ |
| $4$ | $1.071091654200$ | $0.904398942895$ |
| $8$ | $1.065027659535$ | $0.924230457674$ |
| $12$ | $1.060452950654$ | $1.050753193820$ |
| $16$ | $1.060387843121$ | $1.059009894350$ |
| $24$ | $1.060362169240$ | $1.060346896207$ |
| $40$ | $1.060362090614$ | $1.060362064351$ |
| $60$ | $1.060362090484$ | $1.060362090458$ |

Vậy $1.0603620904 \le \mu_1 \le 1.0603620905$ với $60$ hàm. Đây là một chứng minh cho mọi chữ số được nêu trong @sec:krel-computing, nếu bỏ qua sai số làm tròn trong tính toán. Các cận trên giảm, đúng như @prop:mmax-ritz, nhưng các cận dưới không nhất thiết tăng, vì phần dư không đơn điệu theo $n$. Sai số của cận trên vào cỡ bình phương sai số của vectơ Ritz theo chuẩn của dạng, và sai số của cận dưới vào cỡ bình phương của chuẩn phần dư, và đại lượng này lớn hơn (@fig:mmax-temple).

::: figure fig:mmax-temple {fig=n12-mmax-temple width=0.95}
(a) Cận trên Rayleigh-Ritz và cận dưới Temple cho trạng thái cơ bản của $-\frac{d^2}{dx^2} + x^4$ theo số $n$ các hàm Hermite, $n = 4, 6, \ldots, 30$, tiến sát tới $1.0603620905$ (nét đứt). (b) Khoảng cách của hai cận tới $\mu_1 = 1.06036209048418$ (tính với $120$ hàm Hermite) trên thang lôgarit theo $n = 4, 6, \ldots, 60$.
:::

Các giá trị phần tử hữu hạn của hình chữ L trong @sec:qfrm-computing cũng là các giá trị Ritz. Không gian $V_\ell$ nằm trong $Q_U$, và bài toán trị riêng suy rộng của @alg:qfrm-fem-eigen là phép nén của $-\Delta_U$ xuống $V_\ell$ trong một cơ sở không trực chuẩn. Vậy $9.91655, 9.72837, \ldots, 9.64366$ là các cận trên của $9.6397238440$, và chúng giảm khi làm mịn lưới, vì $V_{\ell/2} \supset V_\ell$. Không thể có một cận Temple ở đây: một hàm tuyến tính từng mảnh $u$ không thuộc $D(-\Delta_U)$, vì $\Delta u$ là một độ đo trên các cạnh.

::: check chk:mmax-computing
1. Dùng @eq:mmax-quartic-lower để chứng minh rằng $-\frac{d^2}{dx^2} + x^4$ có nhiều nhất ba trị riêng nhỏ hơn $10$.
2. Vì sao cận Temple trong bảng không dương khi $n = 2$?
:::
