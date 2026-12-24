---
title: "Khi p chia hết cấp của nhóm"
source: content/A8-representations-of-finite-groups/11-modular-representations/01-modr-opening.md
source_hash: "103fe9f9"
translator: agent
reviewed_by: ""
---

Định lý Maschke (@thm:msk-maschke) cần $|G|$ khả nghịch trong $k$. Trong chương này, $k$ là một trường có đặc số $p$ với $p \mid |G|$. Một biểu diễn của $G$ trên một trường như vậy là một [[modular-representation|biểu diễn modular]]. Lý thuyết của các Chương 2 đến 4 còn lại gì?

## Môđun hoán vị của $S_3$

Cho $S_3$ hoán vị các tọa độ của $k^3$. Nó giữ đường thẳng $L$ sinh bởi $u = (1, 1, 1)$ và mặt phẳng $V_0$ gồm các vectơ có tổng tọa độ bằng $0$. Vectơ $u$ có tổng $3$.

Cho $U$ là một môđun con khác $0$ và khác $L$. Khi đó $U$ chứa một vectơ $v$ có hai tọa độ khác nhau, chẳng hạn $v_1 \ne v_2$. Với $s = (1\,2)$, vectơ $v - sv = (v_1 - v_2)(1, -1, 0)$ nằm trong $U$, nên $(1, -1, 0) \in U$. Các ảnh của nó dưới $S_3$ sinh ra $V_0$, nên $V_0 \subseteq U$. Vậy mỗi môđun con hoặc là $0$, hoặc là $L$, hoặc chứa $V_0$.

Với $p = 2$, tổng $3$ bằng $1$, nên $u \notin V_0$ và $k^3 = L \oplus V_0$. Các môđun con là $0$, $L$, $V_0$ và $k^3$, và $V_0$ là môđun đơn. Với $p = 3$, tổng $3$ bằng $0$, nên $L \subset V_0$. Các môđun con tạo thành xích $0 \subset L \subset V_0 \subset k^3$, và $L$ không có phần bù (@fig:modr-opening). Các thương là môđun tầm thường, môđun dấu, vì $s$ tác động trên $V_0/L$ như $-1$, và lại là môđun tầm thường.

Vậy với $p = 3$, môđun $k^3$ không là tổng của các môđun đơn, và nó cũng không đơn. Trên $\mathbb{F}_2$, cùng môđun đó tách ra, nhưng bản thân đại số nhóm $\mathbb{F}_2[S_3]$ vẫn không tách, theo @prop:msk-converse.

## Nhóm cyclic cấp $p$

Với $G = C_p$, sự thất bại là hoàn toàn. Hãy nhớ lại các khối Jordan của A4, @thm:canf-jordan.

::: proposition prop:modr-cyclic-p (Các môđun của $C_p$ trong đặc số $p$) {lean="none: phát biểu cần cấu trúc của các module trên k[x]/((x - 1)^p), phần này dài và được để lại cho một lượt sau"}
Cho $G = \langle g \rangle$ có cấp $p$, và cho $\operatorname{char} k = p$.

1. $k[G] \cong k[x]/((x - 1)^p)$, với $g \mapsto x$.
2. Với $1 \le j \le p$, đặt $J_j = k[x]/((x - 1)^j)$. Mỗi $k[G]$-môđun hữu hạn chiều là một tổng trực tiếp của các môđun $J_j$, và số hạng tử của mỗi số chiều là duy nhất.
3. Các môđun con của $J_j$ là các $(x - 1)^i J_j$ với $0 \le i \le j$, và chúng tạo thành một xích. Vậy $J_j$ không phân tích được, và nó đơn chỉ khi $j = 1$.
:::

::: proof
1. Đại số $k[G]$ có cơ sở $1, g, \dots, g^{p-1}$ với $g^p = 1$, nên $k[G] \cong k[x]/(x^p - 1)$. Các hệ số nhị thức $\binom{p}{i}$ với $0 < i < p$ chia hết cho $p$, nên $(x - 1)^p = x^p - 1$ trong $k[x]$.

2. Cho $g$ tác động trên $V$ bởi ma trận $A$. Theo phần 1, $(A - I)^p = 0$, nên đa thức đặc trưng của $A$ là $(x - 1)^n$, và nó tách thành các nhân tử tuyến tính. Theo A4, @thm:canf-jordan, $A$ đồng dạng với một tổng các khối Jordan $J_e(1)$, duy nhất nếu không kể thứ tự, với $e \le p$ vì $(A - I)^p = 0$. Khối $J_e(1)$ là ma trận của $x$ trên $J_e$ trong cơ sở $(x - 1)^{e-1}, \dots, (x - 1), 1$.

3. Cho $N$ là tác động của $x - 1$ trên $J_j$. Khi đó $\ker N^d = (x - 1)^{j-d} J_j$ có số chiều $d$. Cho $U$ là một môđun con có số chiều $d$. Khi đó $N$ lũy linh trên $U$, nên $N^d U = 0$ và $U \subseteq \ker N^d$. Các số chiều bằng nhau, nên $U = \ker N^d$. Hai môđun con khác không đều chứa $\ker N$, nên chúng giao nhau, và $J_j$ không phân tích được. Với $j \ge 2$, đường thẳng $\ker N$ là một môđun con thực sự.
:::

@fig:modr-jordan cho thấy trường hợp $p = 5$. Gói `examples/A8/modular` kiểm tra phần 3 bằng vét cạn với $p \le 5$. Công cụ chính của nó tìm môđun con sinh bởi một vectơ.

::: algorithm alg:modr-spin (Quay một vectơ)
Đầu vào: các ma trận $A_1, \dots, A_r$ trên $\mathbb{F}_p$ ứng với các phần tử sinh của $G$, và một vectơ $v$. Đầu ra: một cơ sở của môđun con sinh bởi $v$.

1. Đặt $v$ vào một ngăn xếp, và bắt đầu với cơ sở rỗng.
2. Lấy một vectơ $w$ ra khỏi ngăn xếp. Nếu $w$ không nằm trong không gian sinh bởi cơ sở, thêm nó vào cơ sở, và đặt $A_1w, \dots, A_rw$ vào ngăn xếp.
3. Lặp lại bước 2 cho đến khi ngăn xếp rỗng.
:::

```go file=examples/A8/modular/modular.go region=spin
todo := [][]int{v}
for len(todo) > 0 {
    w := todo[len(todo)-1]
    todo = todo[:len(todo)-1]
    if insert(&rows, &piv, w, p) {
        for _, g := range gens {
            todo = append(todo, apply(g, w, p))
        }
    }
}
```

Không gian sinh bởi kết quả chứa $v$ và được mỗi $A_i$ biến vào chính nó, và mỗi vectơ được thêm vào đều nằm trong mọi môđun con chứa $v$.

::: figure fig:modr-jordan {fig=a8-modr-jordan width=0.95}
Năm môđun $J_1, \dots, J_5$ của $\mathbb{F}_5[C_5]$, với $J_5 = \mathbb{F}_5[C_5]$. Mỗi chấm là một vectơ cơ sở $(x - 1)^i$, và $x - 1$ dời một chấm xuống một bậc. Các môđun con khác không của $J_5$ là năm đoạn dưới của nó, và chúng tạo thành một xích.
:::

::: algorithm alg:modr-jordan (Các môđun con của $J_j$)
Đầu vào: $p$ và $j \le p$. Đầu ra: với mỗi $d$, số vectơ sinh ra một môđun con có số chiều $d$, và mỗi môđun con như vậy có phải là không gian sinh bởi $d$ vectơ cơ sở đầu tiên hay không.

1. Với mỗi $v \in \mathbb{F}_p^j$ khác không, quay $v$ bằng @alg:modr-spin và gọi $d$ là số chiều của kết quả.
2. Kiểm tra rằng mọi vectơ cơ sở của nó bằng không sau vị trí $d$.
:::

```go file=examples/A8/modular/modular.go region=jordan
for {
    i := 0
    for i < k && v[i] == p-1 {
        v[i] = 0
        i++
    }
    if i == k {
        break
    }
    v[i]++
    S := Spin(g, v, p)
    d := len(S)
    count[d]++
    for _, row := range S {
        for j := d; j < k; j++ {
            ok = ok && row[j] == 0
        }
    }
}
```

Số đếm là $p^d - p^{d-1}$ với mỗi $d$, tức số vectơ của $\ker N^d$ nằm ngoài $\ker N^{d-1}$.

## Hai phần tử sinh

Các môđun của $C_p$ được phân loại vì $k[C_p]$ là một thương của miền iđêan chính $k[x]$, nên A4, @thm:snf-structure áp dụng được. Nhóm Klein thì khác. Trên $\mathbb{F}_2$, đặt $x = a - 1$ và $y = b - 1$. Khi đó $\mathbb{F}_2[C_2 \times C_2] \cong \mathbb{F}_2[x, y]/(x^2, y^2)$, và @exr:modr-klein dựng một môđun không phân tích được cho mỗi số chiều chẵn. Vậy định lý cấu trúc của A4 Chương 9 không có tương tự cho đại số này.

::: check chk:modr-opening
1. Trên $\mathbb{F}_5$, $L = k(1, 1, 1)$ có phải là một hạng tử trực tiếp của môđun hoán vị của $S_3$ không?
2. Có bao nhiêu vectơ của $J_3$ trên $\mathbb{F}_3$ sinh ra toàn bộ $J_3$?
3. Vì sao $J_2$ trên $\mathbb{F}_2$ chỉ có một môđun con có số chiều $1$?
:::
