---
title: Cấu trúc của nhóm
source: content/T4-elliptic-curves/06-curves-finite-fields/04-ecff-structure.md
source_hash: "4200ad66"
translator: agent
reviewed_by: ""
---

Nhóm $E(\mathbb{F}_q)$ là hữu hạn và abel, nên theo @thm:fab-structure nó là một tích của các nhóm cyclic. Chương 2 đã hứa rằng hai nhân tử là đủ. Mục này chứng minh điều đó, rồi tìm cấp của các điểm thật nhanh nhờ chặn Hasse.

## Hai nhân tử cyclic

::: theorem thm:ecff-structure (Cấu trúc của nhóm)
Cho $E$ là một đường cong eliptic trên $\mathbb{F}_q$. Có các số nguyên $n_1, n_2 \ge 1$ với $n_1 \mid n_2$ và
$$ E(\mathbb{F}_q) \cong \mathbb{Z}/n_1 \times \mathbb{Z}/n_2 . $$
Hơn nữa $p \nmid n_1$, $E[n_1] \subseteq E(\mathbb{F}_q)$ và $n_1 \mid q - 1$.
:::

::: proof
Theo @thm:fab-structure, $E(\mathbb{F}_q) \cong \mathbb{Z}/d_1 \times \dots \times \mathbb{Z}/d_t$ với $d_1 \mid d_2 \mid \dots \mid d_t$ và $d_1 \ge 2$. Giả sử $t \ge 3$, và cho $\ell$ là một số nguyên tố chia hết $d_1$. Khi đó $\ell$ chia hết mọi $d_i$, và mỗi nhân tử có $\ell$ phần tử bị $\ell$ triệt tiêu. Vậy $E(\mathbb{F}_q)$ có ít nhất $\ell^3$ điểm $P$ với $\ell P = O$. Các điểm này nằm trong $E[\ell]$, mà theo @prop:ecff-degree (d) có $\ell^2$ điểm nếu $\ell \ne p$ và có nhiều nhất $p$ điểm nếu $\ell = p$. Điều này không thể xảy ra, nên $t \le 2$. Đặt $n_1 = 1$ khi $t \le 1$, ta được dạng đã nêu.

Nếu $p \mid n_1$ thì $p \mid n_2$, và các điểm có cấp chia hết $p$ tạo thành một nhóm cấp $p^2$, lại không thể xảy ra. Vậy $p \nmid n_1$. Nhóm con $\{P \in E(\mathbb{F}_q) : n_1P = O\}$ có $n_1^2$ phần tử, vì $n_1 \mid n_2$. Nó nằm trong $E[n_1]$, mà theo @prop:ecff-degree (d) cũng có $n_1^2$ phần tử. Vậy $E[n_1] \subseteq E(\mathbb{F}_q)$.

Với khẳng định cuối, ta dùng cặp ghép Weil của Chương 9. Với $p \nmid n$, nó là một ánh xạ $e_n$ từ $E[n] \times E[n]$ vào nhóm $\mu_n$ các căn bậc $n$ của 1 trong $\overline{\mathbb{F}}_q$, có ba tính chất. Nó song tuyến tính, nó nhận mọi giá trị trong $\mu_n$, và $e_n(\varphi P, \varphi Q) = e_n(P, Q)^q$. Chương 9 định nghĩa $e_n$ và suy ra hai tính chất sau cùng từ tính song tuyến tính, tính không suy biến và tính tương thích với các đẳng giống, những điều mà nó trích dẫn [@silverman2009, Section III.8].

Lấy $n = n_1$. Mọi $P, Q \in E[n_1]$ đều nằm trong $E(\mathbb{F}_q)$, nên $\varphi P = P$ và $\varphi Q = Q$. Khi đó $\zeta = e_{n_1}(P, Q)$ thỏa mãn $\zeta^q = \zeta$, nên $\zeta \in \mathbb{F}_q$. Khi $\zeta$ chạy khắp $\mu_{n_1}$, ta được $\mu_{n_1} \subseteq \mathbb{F}_q^\times$. Đa thức $x^{n_1} - 1$ có đạo hàm khác không $n_1x^{n_1 - 1}$, nguyên tố cùng nhau với nó, nên nó có $n_1$ nghiệm phân biệt. Vậy $\mu_{n_1}$ là một nhóm con cấp $n_1$ của $\mathbb{F}_q^\times$, và $n_1 \mid q - 1$ theo định lý Lagrange.
:::

Đường cong $y^2 = x^3 + 2$ trên $\mathbb{F}_7$ có 9 điểm: $O$, $(0, 3)$, $(0, 4)$, và $(x, 1)$, $(x, 6)$ với $x = 3, 5, 6$. Các công thức cộng cho $3P = O$ với mỗi điểm afin $P$, nên mọi điểm afin đều có cấp 3. Vậy $E(\mathbb{F}_7) \cong \mathbb{Z}/3 \times \mathbb{Z}/3$, với $n_1 = 3$ chia hết $7 - 1$ (@fig:ecff-structure). Ngược lại, $y^2 = x^3 + x + 1$ trên $\mathbb{F}_5$ cho nhóm cyclic $\mathbb{Z}/9$ (@prop:glaw-f5-cyclic), và ở đây $n_1 = 1$.

::: figure fig:ecff-structure {fig=t4-ecff-structure width=0.6}
9 điểm của $y^2 = x^3 + 2$ trên $\mathbb{F}_7$ xếp thành $iP + jQ$ trong một hình chữ nhật 3 nhân 3, với $P = (0, 3)$ dọc theo các hàng và $Q = (3, 1)$ dọc theo các cột. Góc $i = j = 0$ là $O$.
:::

## Cấp trong khoảng Hasse

Để tìm cấp của một điểm $P \in E(\mathbb{F}_q)$, ta cần một bội $M$ với $MP = O$. Định lý Lagrange cho $M = \#E(\mathbb{F}_q)$, số mà có thể ta chưa biết. Chặn Hasse cho ta biết nó nằm ở đâu. Đặt $W = \lfloor 2\sqrt{q} \rfloor$. *Khoảng Hasse* là $[q + 1 - W, q + 1 + W]$, và nó chứa $2W + 1$ số nguyên. Các bước nhỏ và bước lớn (@alg:ord-bsgs) tìm trong khoảng này với khoảng $2\sqrt{2W} \approx 4q^{1/4}$ bước.

::: algorithm alg:ecff-order (Cấp của một điểm trong khoảng Hasse)
Đầu vào: một đường cong eliptic $E$ trên $\mathbb{F}_q$ và một điểm $P \in E(\mathbb{F}_q)$.
1. $W \gets \lfloor 2\sqrt{q} \rfloor$, $L \gets q + 1 - W$, và $m$ là số nguyên nhỏ nhất với $m^2 \ge 2W + 1$
2. với $j = 0, \dots, m - 1$, lưu $jP$ cùng với $j$ vào một bảng
3. $Q \gets LP$ và $G \gets mP$
4. với $k = 0, \dots, m - 1$:
5. | nếu $-Q = jP$ nằm trong bảng, đặt $M \gets L + km + j$ và chuyển đến bước 7
6. | $Q \gets Q + G$
7. với mỗi số nguyên tố $\ell$ chia hết $M$, đếm cả bội: nếu $(M/\ell)P = O$, đặt $M \gets M/\ell$
8. trả về $M$
:::

::: proposition prop:ecff-bsgs-order (Cấp bằng các bước nhỏ và bước lớn)
Cho $P \in E(\mathbb{F}_q)$. Khi đó @alg:ecff-order trả về cấp của $P$, sau nhiều nhất $2m$ phép cộng và hai phép nhân trong các bước 1 đến 6. Nếu cấp lớn hơn $4\sqrt{q}$ thì giá trị $M$ ở bước 5 bằng $\#E(\mathbb{F}_q)$.
:::

::: proof
Đặt $N = \#E(\mathbb{F}_q)$. Theo @thm:ecff-hasse, $N = L + t$ với $0 \le t \le 2W$. Vì $t < m^2$, ta viết $t = km + j$ với $0 \le k, j < m$. Ở bước $k$ ta có $Q = (L + km)P$, và $NP = O$ cho $-Q = jP$. Vậy bước 5 thành công muộn nhất là ở giá trị $k$ này, với một $M$ nào đó thỏa mãn $MP = O$.

Cấp $d$ của $P$ chia hết $M$. Bước 7 chỉ chia $M$ cho một số nguyên tố $\ell$ khi $(M/\ell)P = O$, nên $d$ vẫn chia hết giá trị cuối cùng $M_f$. Giả sử $M_f \ne d$. Khi đó có một số nguyên tố $\ell$ chia hết $M_f/d$, nên $d$ chia hết $M_f/\ell$. Nếu mọi lần kiểm tra $\ell$ ở bước 7 đều chia được thì $\ell$ đã không chia hết $M_f$. Vậy có một lần kiểm tra $\ell$ thất bại, tại một giá trị $M'$ là bội của $M_f$. Nhưng $(M'/\ell)P = (M'/M_f) \cdot (M_f/\ell)P = O$, nên lần kiểm tra đó lẽ ra đã chia được. Mâu thuẫn này cho thấy $M_f = d$.

Các bước 2 và 4 đến 6 thực hiện nhiều nhất $2m$ phép cộng, và bước 3 thực hiện hai phép nhân. Cuối cùng, hai bội của $d$ trong khoảng Hasse sai khác nhau một bội của $d$, và sai khác nhiều nhất $2W \le 4\sqrt{q}$. Nếu $d > 4\sqrt{q}$ thì chỉ có một bội như vậy, và cả $M$ lẫn $N$ đều là bội của $d$ trong khoảng đó. Vậy $M = N$.
:::

Lấy $y^2 = x^3 + x + 1$ trên $\mathbb{F}_{101}$ và $P = (6, 18)$. Ở đây $W = 20$, $L = 82$ và $m = 7$, vì $7^2 \ge 41$. Các bước nhỏ là $0, P, \dots, 6P$, và các bước lớn là $82P$, $89P$, $96P$, $103P$. Tại $k = 3$ ta thấy $-103P = 2P$, nên $M = 105$ (@fig:ecff-bsgs). Bước 7 kiểm tra $35P$, $21P$ và $15P$, không điểm nào bằng $O$, nên $P$ có cấp 105. Vì $105 > 4\sqrt{101} \approx 40.2$, nhóm có đúng 105 điểm. Điểm $(0, 1)$ ít hữu ích hơn: nó có cấp 21, và khoảng này chứa hai bội của 21, cụ thể là 84 và 105.

::: figure fig:ecff-bsgs {fig=t4-ecff-bsgs width=0.95}
Khoảng Hasse $[82, 122]$ với $p = 101$ và điểm $P = (6, 18)$ trên $y^2 = x^3 + x + 1$. Các bước lớn rơi vào $82, 89, 96, 103$. Các bước nhỏ $0, \dots, 6$, vẽ sau $103$, đến được $105 = 103 + 2$, nơi $105P = O$.
:::

```go file=examples/T4/ecfp/order.go region=order
// Multiple finds M in the Hasse interval with MP = O. It stores the baby
// steps jP for 0 <= j < m, with m^2 >= 2W + 1, and walks the giant steps
// Q = (p + 1 - W + km)P for 0 <= k < m until -Q is a baby step jP. Then
// (p + 1 - W + km + j)P = O. It uses about 2m additions and two products.
func Multiple(E *ellcurve.Curve[*big.Int], p int64, P ellcurve.Point[*big.Int]) (int64, error) {
    lo, hi := Hasse(p)
    m := isqrt(hi - lo)
    if m*m < hi-lo+1 {
        m++
    }
    baby := map[string]int64{}
    R := E.O()
    for j := range m {
        if _, ok := baby[key(R)]; !ok {
            baby[key(R)] = j
        }
        var err error
        if R, err = E.Add(R, P); err != nil {
            return 0, err
        }
    }
    Q, err := E.Mul(lo, P)
    if err != nil {
        return 0, err
    }
    G, err := E.Mul(m, P)
    if err != nil {
        return 0, err
    }
    for k := range m {
        if j, ok := baby[key(E.Neg(Q))]; ok {
            return lo + k*m + j, nil
        }
        if Q, err = E.Add(Q, G); err != nil {
            return 0, err
        }
    }
    return 0, ErrNoMultiple
}

// Order is the order of P: it takes a multiple M from Multiple and divides
// out each prime l of M while (M/l)P is still O.
func Order(E *ellcurve.Curve[*big.Int], p int64, P ellcurve.Point[*big.Int]) (int64, error) {
    M, err := Multiple(E, p, P)
    if err != nil {
        return 0, err
    }
    for _, l := range factor.Factor(uint64(M)) {
        R, err := E.Mul(M/int64(l), P)
        if err != nil {
            return 0, err
        }
        if R.Inf {
            M /= int64(l)
        }
    }
    return M, nil
}
```

## Hai bất biến

Số mũ $n_2$ là cấp lớn nhất của một điểm. Một vài điểm ngẫu nhiên tìm ra nó với xác suất cao.

::: algorithm alg:ecff-structure (Các bất biến từ các điểm ngẫu nhiên)
Đầu vào: một đường cong $y^2 = x^3 + ax + b$ trên $\mathbb{F}_p$, $p \ge 5$, và một số lần thử $t$.
1. $N \gets \#E(\mathbb{F}_p)$ bằng @alg:ecff-count
2. $n_2 \gets 1$
3. lặp lại $t$ lần: chọn một điểm ngẫu nhiên đều $P$, rồi đặt $n_2 \gets \operatorname{lcm}(n_2, d)$ với $d$ là cấp của $P$ (@alg:ecff-order)
4. trả về $n_1 = N/n_2$ và $n_2$
:::

Hàm Go `Random` rút $x \in \mathbb{F}_p$, hoặc một ký hiệu đại diện cho $O$, cùng một dấu. Nó thử lại khi chúng không cho điểm nào, hoặc khi $O$ hay một điểm có $y = 0$ đi kèm với dấu thứ hai.

Bội chung nhỏ nhất luôn chia hết số mũ $n_2$. Với một số nguyên tố $\ell \mid n_2$, các điểm mà cấp chứa lũy thừa của $\ell$ nhỏ hơn trong $n_2$ là các điểm bị $n_2/\ell$ triệt tiêu. Chúng tạo thành một nhóm con thực sự, có chỉ số ít nhất $\ell$. Vậy xác suất để cả $t$ điểm đều bỏ lỡ lũy thừa đầy đủ của $\ell$ là nhiều nhất $\ell^{-t}$, và xác suất để kết quả sai là nhiều nhất $\sum_{\ell \mid n_2} \ell^{-t}$. Hàm Go `Structure` tìm ra $\mathbb{Z}/2 \times \mathbb{Z}/510$ cho $y^2 = x^3 - x$ trên $\mathbb{F}_{1019}$ với 30 điểm.

::: check chk:ecff-structure
1. $E(\mathbb{F}_5)$ có thể là $\mathbb{Z}/3 \times \mathbb{Z}/3$ không? $E(\mathbb{F}_7)$ thì sao?
2. Với $q = 10007$, hãy tìm $W$ và $m$ trong @alg:ecff-order.
3. Vì sao $E(\mathbb{F}_q)$ là cyclic khi $\#E(\mathbb{F}_q)$ không có ước chính phương?
:::
