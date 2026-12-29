---
title: "Hạng thấp và hạng cao"
source: content/D13-posets-lattices-matroids/09-geometric-lattices/07-glt-levels.md
source_hash: "b89ebde8"
translator: agent
reviewed_by: ""
---

Trong mỗi dàn của chương này, số phần tử ở các hạng cao không ít hơn số phần tử ở các hạng thấp. Matroid $M(K_4)$ có 6 điểm và 7 đường thẳng, còn $F_7$ có 7 điểm và 7 đường thẳng. Mục này chứng minh một bất đẳng thức loại này cho mọi dàn hình học. Công cụ là một hoán vị gửi mỗi phần tử đến một bạn ghép đủ cao để hội của hai phần tử đạt tới $\hat{1}$.

## Một hoán vị

::: lemma lem:glt-permutation (Bạn ghép) {lean="none: planned for Math3/D13/Ch09Flats.lean, which is not written yet"}
Cho $L$ là một dàn hình học. Khi đó có một hoán vị $\tau$ của $L$ sao cho $x \vee \tau(x) = \hat{1}$ với mọi $x \in L$.
:::

::: proof
Kế hoạch: một ma trận gồm các số 0 và 1 ghi lại những cặp nào có hội bằng $\hat{1}$. Định thức của nó khác không, nên một hạng tử của định thức cho $\tau$.

Cho $Z$ là ma trận có các hàng và các cột được đánh chỉ số bởi $L$, với $Z_{xy} = 1$ nếu $x \vee y = \hat{1}$ và $Z_{xy} = 0$ trong trường hợp còn lại. Cho $\zeta$ là ma trận với $\zeta_{xz} = 1$ nếu $x \le z$ và bằng $0$ trong trường hợp còn lại, và cho $D$ là ma trận đường chéo với $D_{zz} = \mu(z, \hat{1})$. Khi đó
$$ (\zeta D \zeta^{T})_{xy} = \sum_{z \ge x, \ z \ge y} \mu(z, \hat{1}) = \sum_{x \vee y \le z \le \hat{1}} \mu(z, \hat{1}) . $$
Theo dạng thứ hai của @eq:mob-recursion, tổng này bằng $1$ nếu $x \vee y = \hat{1}$ và bằng $0$ trong trường hợp còn lại. Vậy $Z = \zeta D \zeta^{T}$.

Liệt kê $L$ theo một thứ tự trong đó $x$ đứng trước $z$ mỗi khi $x < z$. Khi đó $\zeta$ là ma trận tam giác với các số 1 trên đường chéo, và $\det \zeta = 1$. Mỗi đoạn $[z, \hat{1}]$ là dàn hình học theo @prop:glt-intervals, nên $\mu(z, \hat{1}) \neq 0$ theo @thm:mfl-sign, phần 3. Do đó
$$ \det Z = \prod_{z \in L} \mu(z, \hat{1}) \neq 0 . $$
Định thức là tổng của $\operatorname{sgn}(\tau) \prod_{x} Z_{x \tau(x)}$ theo mọi hoán vị $\tau$ của $L$. Có một hạng tử khác không. Với hoán vị $\tau$ của hạng tử đó, mỗi thừa số $Z_{x \tau(x)}$ bằng $1$, tức là $x \vee \tau(x) = \hat{1}$.
:::

Chứng minh này theo lời giải của Exercise 3.96 trong [@stanley2012]. Nó chỉ ra rằng $\tau$ tồn tại, nhưng không dựng một hoán vị như vậy. Để tìm một hoán vị như vậy, hàm `Permutation` của `examples/D13/flats` tìm một cặp ghép hoàn hảo trong đồ thị hai phía của các cặp $(x, y)$ có $x \vee y = \hat{1}$. @fig:glt-permutation cho thấy một kết quả. Bổ đề nói rằng phép tìm kiếm này luôn thành công, và các phép thử xác nhận điều đó cho mọi matroid trên nhiều nhất sáu phần tử.

::: figure fig:glt-permutation {fig=d13-glt-permutation width=0.9}
Một hoán vị $\tau$ của dàn các phẳng của $U_{3,4}$ trên $\{1, 2, 3, 4\}$, dàn này đẳng cấu với dàn lát cắt trong @fig:glt-bond. Cả hai hàng liệt kê các phẳng theo hạng: $\emptyset$, bốn điểm, sáu cặp, và $E$. Mỗi phẳng $x$ của hàng trên được nối với $\tau(x)$ ở hàng dưới, và $x \cup \tau(x)$ luôn sinh ra $E$. Các đoạn thẳng nét đậm xuất phát từ các phẳng có hạng nhiều nhất là 1.
:::

## Bất đẳng thức

::: theorem thm:glt-levels (Hạng thấp và hạng cao) {lean="none: planned for Math3/D13/Ch09Flats.lean, which is not written yet"}
Cho $L$ là một dàn hình học có hạng $r$ với các số Whitney $W_k$. Khi đó với $1 \le k \le r - 1$,
$$ W_1 + W_2 + \dots + W_k \le W_{r-k} + \dots + W_{r-1} . $$ {#eq:glt-levels}
:::

Với $k \le r/2$, hai vế đếm các phần tử ở các hạng khác nhau, trừ hạng $r/2$ được đếm ở cả hai vế khi $k = r/2$. Đây là trường hợp đáng quan tâm. Vì $W_0 = W_r = 1$, định lý này tương đương với $W_0 + \dots + W_k \le W_{r-k} + \dots + W_r$. Stanley phát biểu định lý cho các giá trị $k$ này và ghi công định lý cho T. A. Dowling và R. M. Wilson, năm 1975, và ghi công trường hợp $k = 1$ cho C. Greene, năm 1970 [@stanley2012, Exercise 3.96(d) and its solution].

::: proof
Cho $\tau$ là một hoán vị như trong @lem:glt-permutation. Khi đó $\tau(\hat{0}) = \hat{0} \vee \tau(\hat{0}) = \hat{1}$. Vì $\tau$ là một song ánh, $\tau(x) \neq \hat{1}$ với $x \neq \hat{0}$. Với mọi $x$, @eq:dml-rank-inequality cho
$$ \rho(x) + \rho(\tau(x)) \ge \rho(x \vee \tau(x)) + \rho(x \wedge \tau(x)) \ge \rho(\hat{1}) = r . $$
Vậy $\tau$ biến các phần tử có hạng $1, \dots, k$ thành các phần tử có hạng ít nhất là $r - k$ và nhiều nhất là $r - 1$. Vì $\tau$ là đơn ánh, ta được @eq:glt-levels.
:::

Với $k = 1$, định lý nói rằng $W_1 \le W_{r-1}$: số đối nguyên tử của một dàn hình học không ít hơn số nguyên tử của nó. Trong $L(M(K_6)) \cong \Pi_6$ của @fig:glt-levels, $W_1 = 15$ và $W_4 = 31$, và $W_1 + W_2 = 80 \le 121 = W_3 + W_4$.

::: figure fig:glt-levels {fig=d13-glt-levels width=0.9}
Các số Whitney của $L(M(K_6)) \cong \Pi_6$. Bên trái: các số $W_k$, tức là số phần tử có hạng $k$. Bên phải: độ lớn $\lvert w_k \rvert$ của các hệ số của $\chi(\Pi_6, t) = (t - 1)(t - 2)(t - 3)(t - 4)(t - 5)$.
:::

Phép tìm $\tau$ trong `Permutation` cố gắng cho mỗi $x$ một bạn ghép $y$ với $x \vee y = \hat{1}$. Nếu mọi $y$ như vậy đều đã có chủ, nó dịch chuyển các chủ của chúng dọc theo một đường tăng.

```go file=examples/D13/flats/flats.go region=matching
    partner := make([]int, L.N) // partner[y] is the x matched to y, or -1
    for y := range partner {
        partner[y] = -1
    }
    var try func(x int, seen []bool) bool
    try = func(x int, seen []bool) bool { // an augmenting path from x
        for y := range L.N {
            if L.Join[x][y] == L.Top() && !seen[y] {
                seen[y] = true
                if partner[y] < 0 || try(partner[y], seen) {
                    partner[y] = x
                    return true
                }
            }
        }
        return false
    }
    for x := range L.N {
        if !try(x, make([]bool, L.N)) {
            return nil
        }
    }
    p := make([]int, L.N)
    for y, x := range partner {
        p[x] = y
    }
    return p
```

Phép thử `TestLevels` kiểm tra $Z = \zeta D \zeta^{T}$, hoán vị và @eq:glt-levels cho mỗi matroid trong các phép thử.

## Điểm và đường thẳng

Một matroid có hạng 3 là một mặt phẳng: các phẳng có hạng 1 của nó là các điểm và các phẳng có hạng 2 của nó là các đường thẳng.

::: corollary cor:glt-lines (Điểm và đường thẳng) {lean="none: planned for Math3/D13/Ch09Flats.lean, which is not written yet"}
Cho $M$ là một matroid đơn có hạng 3 với $v$ phần tử. Khi đó $M$ có ít nhất $v$ đường thẳng. Nói riêng, cho $v$ điểm của một mặt phẳng xạ ảnh trên một trường không cùng nằm trên một đường thẳng. Khi đó có ít nhất $v$ đường thẳng chứa từ hai điểm trở lên trong số các điểm đó.
:::

::: proof
Vì $M$ là matroid đơn, các điểm của nó là các tập $\{e\}$, nên $W_1 = v$. Trường hợp $r = 3$, $k = 1$ của @thm:glt-levels cho $W_1 \le W_2$. Với khẳng định thứ hai, chọn một vectơ cho mỗi điểm. Các vectơ này cho một matroid đơn có hạng 3, vì các điểm không cùng nằm trên một đường thẳng. Các đường thẳng của matroid này là các tập gồm các điểm nằm trên một đường thẳng của mặt phẳng chứa từ hai điểm trở lên trong số đó.
:::

Với $M(K_4)$, chương trình tìm được $W_1 = 6$ và $W_2 = 7$: bốn đường thẳng có ba điểm của @fig:glt-modular và ba đường thẳng có hai điểm. Với các điểm của mặt phẳng thực, khẳng định thứ hai là một định lý của N. G. de Bruijn và P. Erdős từ năm 1948, với một chứng minh bằng cách đếm [@bradenmatherneproudfoot2024].

::: check chk:glt-levels

1. Trong @lem:glt-permutation, vì sao $\tau$ biến mỗi điểm của $L(U_{3,4})$ thành một phẳng có hạng 2?
2. Nêu một hoán vị $\tau$ như trong @lem:glt-permutation cho dàn Boole $B_n$.
3. Cho $L$ là xích $\hat{0} < a < \hat{1}$. Có tồn tại một hoán vị $\tau$ của $L$ sao cho $x \vee \tau(x) = \hat{1}$ với mọi $x$ không?
:::
