---
title: "Tính hạt nhân và phần bù"
source: content/A15-finite-group-theory/06-frobenius-groups/09-frbg-computing.md
source_hash: "87c68edd"
translator: agent
reviewed_by: ""
---

Một nhóm hoán vị được cho bởi một vài phần tử sinh. Nó có phải là một nhóm Frobenius không, và hạt nhân của nó là gì? Định nghĩa đòi hỏi mọi phần tử không có điểm bất động. Với một nhóm cấp $n(n - 1)$, đó là một số ít phần tử trong rất nhiều phần tử. Ta có thể tìm chúng nhanh hơn nhiều.

## Thuật toán

Phần bù là nhóm con ổn định của một điểm. Theo @prop:frbg-descriptions, ta phải kiểm tra rằng chỉ phần tử đơn vị giữ cố định hai điểm. Ta đọc được điều này từ các quỹ đạo của nhóm con ổn định. Với hạt nhân, ta dùng cỡ của nó: mỗi lớp kề $uH$ chứa đúng một phần tử của $N$, vì $G = NH$ và $N \cap H = 1$.

::: algorithm alg:frbg-kernel (Hạt nhân và phần bù)
**Đầu vào.** Các hoán vị của một tập $X$ có $n \ge 2$ điểm, sinh ra một nhóm bắc cầu $G$.

**Đầu ra.** Hạt nhân $N$ và phần bù $H$, hoặc câu trả lời rằng chỉ phần tử đơn vị giữ cố định một điểm, hoặc câu trả lời rằng có một phần tử khác 1 giữ cố định hai điểm.

1. Chọn một điểm $x_0$. Tính nhóm con ổn định $H$ của nó bằng thuật toán Schreier-Sims (@alg:alt-schreier-sims).
2. Nếu $H = 1$, dừng lại. Nếu có một quỹ đạo của $H$ trên $X \setminus \{x_0\}$ không có đúng $|H|$ điểm, thì có một phần tử khác 1 giữ cố định hai điểm. Dừng lại.
3. Với mỗi $y \in X$, tìm một tích $u_y$ của các phần tử sinh với $u_yx_0 = y$.
4. Bắt đầu với $K = 1$. Trong khi quỹ đạo $Kx_0$ chưa phải là $X$, chọn một điểm $y$ ở ngoài quỹ đạo này. Tìm phần tử $m$ không có điểm bất động trong lớp kề $u_yH$, và thêm nó vào các phần tử sinh của $K$.
5. Trả về $N = K$ và $H$.
:::

::: proposition prop:frbg-kernel-correct (Thuật toán là đúng) {lean="none: một khẳng định về một thuật toán"}
@alg:frbg-kernel trả về câu trả lời đúng. Bước 4 thêm nhiều nhất $\log_2 n$ phần tử sinh.
:::

::: proof
Một quỹ đạo của $H$ trên $X \setminus \{x_0\}$ có $|H|$ điểm khi và chỉ khi các phần tử khác 1 của $H$ không giữ cố định điểm nào của nó. Nhóm là bắc cầu, nên một phần tử giữ cố định hai điểm liên hợp với một phần tử giữ cố định $x_0$ và một điểm khác. Do đó sau Bước 2, cách mô tả thứ hai trong @prop:frbg-descriptions đúng, và $G$ là một nhóm Frobenius.

Cho $N$ là hạt nhân của nó. Lớp kề $u_yH$ có đúng một phần tử trong $N$, và phần tử này khác 1 vì $y \ne x_0$. Mọi phần tử khác của $u_yH$ nằm ngoài $N$, nên chúng có một điểm bất động. Vậy Bước 4 tìm được phần tử của $N$, và $K \le N$ tại mọi thời điểm. Phần tử mới gửi $x_0$ tới $y$. Vậy nó không nằm trong nhóm $K$ cũ, và cấp của $K$ tăng ít nhất gấp đôi. Khi kết thúc, $K$ bắc cầu, và $|K| \ge n = |N|$. Do đó $K = N$.
:::

Hai vòng lặp của Bước 4 rất ngắn trong Go. Ở đây `h` là danh sách mọi phần tử của $H$, và `u[y]` là $u_y$.

```go file=examples/A15/frobenius/frobenius.go region=kernel
var kernel []perm.Perm
for y := 1; y < n; y++ {
    if in(permgroup.Orbit(kernel, 0), y) {
        continue // the subgroup found so far moves 0 to y
    }
    for _, x := range h {
        if m := perm.Mul(u[y], x); FixedPoints(m) == 0 { // u[y] moves 0 to y
            kernel = append(kernel, m)
            break
        }
    }
}
```

Sau Bước 2, ta có $|H| \le n - 1$. Vậy việc tìm kiếm trong một lớp kề nhân nhiều nhất $n - 1$ hoán vị.

::: example ex:frbg-computing-121 (Nhóm trên 121 điểm)
Cho $G = \mathbb{F}_{11}^2 \rtimes K$ với $K \cong \mathrm{SL}_2(5)$, như trong @ex:frbg-sl25. Các phần tử sinh là hai phép tịnh tiến theo các vectơ đơn vị và các ma trận $S$ và $T$. Chương trình tìm được một nhóm con ổn định có 120 phần tử và một quỹ đạo gồm 120 điểm. Vậy $G$ là một nhóm Frobenius, và nó 2-bắc cầu chính xác. Hạt nhân chỉ cần hai phần tử sinh. Để so sánh, nhóm có 14520 phần tử, và chỉ 120 phần tử trong số đó không có điểm bất động.
:::

Các phép kiểm thử liệt kê mọi phần tử của nhiều nhóm khác nữa. Chúng kiểm tra rằng các phần tử không có điểm bất động, cùng với 1, là nhóm con mà thuật toán tìm được. Trong số các nhóm này có mọi nhóm Frobenius $\mathbb{Z}/m \rtimes \langle a \rangle$ có cấp nhiều nhất là 500, trong đó $a$ là một phần tử khả nghịch modulo $m$.

## Các nhóm Frobenius có cấp nhỏ

Có bao nhiêu nhóm Frobenius có cấp nhiều nhất là 60, sai khác một đẳng cấu? Với các định lý của chương này, ta có thể tìm chúng bằng tay.

Cho $|N| = n$ và $|H| = d$. Khi đó $d$ là ước của $n - 1$ và $nd \le 60$, nên $d \le 7$. Một phần bù chỉ có các nhóm con cyclic trong số các nhóm con cấp $pq$. Với $d \le 7$, điều này có nghĩa là $H$ cyclic: các nhóm khác có những cấp này là $V_4$ và $S_3$. Theo @cor:frbg-kernel, $N$ lũy linh, và $d$ là ước của $|P| - 1$ với mỗi nhóm con Sylow $P \ne 1$ của $N$.

$N$ có phải là abel không? Với $d$ chẵn, nó là abel, theo @prop:frbg-even. Với $d \ge 3$ lẻ, ta có $n \le 20$, và một nhóm con Sylow không abel $P$ có cấp 8 hoặc 16.

1. Nếu $|P| = 8$, thì $d = 7$. Vậy cả bảy phần tử của $P \setminus \{1\}$ liên hợp với nhau dưới $H$ và có cùng cấp 2. Khi đó $P$ là abel.
2. Nếu $|P| = 16$, thì $d = 3$ hoặc $d = 5$, và $nd \le 60$ chỉ để lại $d = 3$. Nhóm $H$ tác động không có điểm bất động lên $Z(P)$ và lên $P/Z(P)$ (@prop:frbg-automorphism). Vậy cấp của chúng đồng dư với 1 modulo 3, và cả hai cấp là 4 nếu $P$ không abel. Khi đó $P$ được sinh bởi $Z(P)$ và hai phần tử $x, y$, và $P'$ được sinh bởi $[x, y]$. Ta có $[x, y]^2 = [x^2, y] = 1$, vì $x^2 \in Z(P)$. Vậy $|P'| = 2$. Nhưng khi đó $H$ giữ cố định phần tử khác 1 của $P'$, mâu thuẫn.

Vậy $N$ là abel. Nhóm $H$ tác động không có điểm bất động lên mỗi nhóm con đặc trưng của $N$. Vậy cấp của mỗi nhóm con đặc trưng đồng dư với 1 modulo $d$. Chẳng hạn, điều này loại bỏ $\mathbb{Z}/4$ và $\mathbb{Z}/4 \times (\mathbb{Z}/2)^2$, vì ở đó các phần tử $2x$ tạo thành một nhóm cấp 2. Bảng sau chứa mọi nhóm abel thỏa mãn điều kiện này.

| $d$ | cận của $n$ | các hạt nhân $N$ | số nhóm |
| --- | --- | --- | --- |
| 2 | 30 | mọi nhóm abel cấp lẻ từ 3 đến 30 | 18 |
| 3 | 20 | $(\mathbb{Z}/2)^2$, $\mathbb{Z}/7$, $\mathbb{Z}/13$, $(\mathbb{Z}/2)^4$, $(\mathbb{Z}/4)^2$, $\mathbb{Z}/19$ | 6 |
| 4 | 15 | $\mathbb{Z}/5$, $(\mathbb{Z}/3)^2$, $\mathbb{Z}/13$ | 3 |
| 5 | 12 | $\mathbb{Z}/11$ | 1 |
| 6 | 10 | $\mathbb{Z}/7$ | 1 |
| 7 | 8 | $(\mathbb{Z}/2)^3$ | 1 |

Trong mỗi hàng, tác động tồn tại, và nó là duy nhất nếu không phân biệt cách chọn một phần tử sinh $h$ của $H$ và cách chọn các phần tử sinh của $N$. Ta viết $N$ theo lối cộng.

1. Nếu $|N|$ là số nguyên tố, $\operatorname{Aut}(N)$ là cyclic, nên nó có đúng một nhóm con cấp $d$. Với $d = 2$, ta có $h(x) = -x$.
2. Với $d = 3$, ta có $x + hx + h^2x = 0$ theo phần 4 của @prop:frbg-automorphism. Trong $(\mathbb{Z}/2)^2$ và $(\mathbb{Z}/4)^2$, lấy một phần tử $x$ không có dạng $2z$. Khi đó $x$ và $hx$ sinh ra $N$, và $h(hx) = -x - hx$. Trong $(\mathbb{Z}/2)^4$, lấy hai cặp như thế.
3. Với $(\mathbb{Z}/3)^2$ và $d = 4$, phần tử $h^2$ là một tự đẳng cấu cấp 2, nên $h(hx) = -x$.
4. Với $(\mathbb{Z}/2)^3$ và $d = 7$, đa thức tối tiểu của $h$ là $x^3 + x + 1$ hoặc $x^3 + x^2 + 1$. Nếu $h$ có đa thức thứ hai, thì $h^{-1}$ có đa thức thứ nhất.

Vậy có 30 nhóm Frobenius có cấp nhiều nhất là 60. Các phép kiểm thử của chương trình dựng một nhóm cho mỗi mục của bảng và xác nhận các cấp.

Mọi nhóm này có một phần bù cyclic và một hạt nhân abel. Cấp nhỏ nhất với một phần bù không cyclic là 72, với $H = Q_8$. Đó là nhóm thứ hai của Mục 6.1. Cấp nhỏ nhất với một hạt nhân không abel là 192. Thay $\mathbb{F}_7$ trong @ex:frbg-heisenberg bằng $\mathbb{F}_4 = \{0, 1, \omega, \omega^2\}$ và lấy $\alpha(a, b, c) = (\omega a, \omega b, \omega^2c)$. Ta được một hạt nhân cấp 64 và một phần bù cấp 3. Không thể có cấp nào nhỏ hơn. Với một nhóm có cấp dưới 192 và có hạt nhân không abel, $d \ge 3$ là số lẻ và $n < 64$. Một nhóm con Sylow không abel $P$ của $N$ phải có cấp 8, 16, 27 hoặc 32. Mà $|Z(P)|$ và $|P/Z(P)|$ đều đồng dư với 1 modulo $d$, và điều này chỉ để lại trường hợp $|P| = 16$, $d = 3$ ở trên.

::: check chk:frbg-computing
1. Chạy @alg:frbg-kernel bằng tay cho $D_5$ trên các đỉnh của một hình ngũ giác.
2. Vì sao mỗi lớp kề $u_yH$ với $y \ne x_0$ chứa đúng một phần tử không có điểm bất động?
3. Dùng bảng để liệt kê các nhóm Frobenius cấp 42 và cấp 54.
:::
