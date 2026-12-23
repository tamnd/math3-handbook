---
title: "Các phép phản xạ đơn"
source: content/A9-lie-algebras/08-weyl-group/03-wgrp-simple.md
source_hash: "d02a0394"
translator: agent
reviewed_by: ""
---

Nhóm $W$ được định nghĩa bằng mọi phép phản xạ. Một cơ sở nghiệm cho ta một tập phần tử sinh nhỏ hơn, mỗi nghiệm đơn một phần tử.

::: definition def:wgrp-simple-reflection (Phép phản xạ đơn)
Cho $\Delta = \{\alpha_1, \dots, \alpha_\ell\}$ là một cơ sở nghiệm của $\Phi$. Mỗi **phép phản xạ đơn** của $\Delta$ là một $s_i = s_{\alpha_i}$ với $1 \leq i \leq \ell$.
:::

::: lean def:wgrp-simple-reflection
:::

## Một phép phản xạ đơn chỉ đưa một nghiệm dương ra ngoài

::: lemma lem:wgrp-simple-permutes (Một phép phản xạ đơn và các nghiệm dương)
Phép phản xạ đơn $s_i$ gửi $\alpha_i$ đến $-\alpha_i$, và nó hoán vị các nghiệm dương còn lại: $s_i(\Phi^+ \setminus \{\alpha_i\}) = \Phi^+ \setminus \{\alpha_i\}$.
:::

::: proof
Cho $\beta = \sum_j k_j\alpha_j$ là một nghiệm dương với $\beta \neq \alpha_i$. Theo (R2), $\beta$ không phải là một bội của $\alpha_i$. Vậy có $j \neq i$ với $k_j > 0$. Nghiệm $s_i(\beta) = \beta - \langle\beta, \alpha_i\rangle\alpha_i$ có cùng hệ số $k_j > 0$ tại $\alpha_j$. Theo (B2) nó là một nghiệm dương. Nó không phải là $\alpha_i$, vì $k_j \neq 0$. Vậy $s_i$ đưa tập hữu hạn $\Phi^+ \setminus \{\alpha_i\}$ vào chính nó, và nó là đơn ánh.
:::

::: lean lem:wgrp-simple-permutes
:::

Với các buồng điều này có nghĩa như sau. Cho $\gamma \in C$. Với một nghiệm dương $\beta \neq \alpha_i$ ta có $(s_i\gamma, \beta) = (\gamma, s_i\beta) > 0$, và $(s_i\gamma, \alpha_i) < 0$. Vậy $C$ và $s_iC$ nằm cùng phía của mọi gương trừ gương của $\alpha_i$. @exr:wgrp-simple-permutes đi theo chiều ngược lại và chứng minh bổ đề từ hình vẽ các buồng.

## Các phép phản xạ đơn sinh ra $W$

::: theorem thm:wgrp-generated (Sinh bởi các phép phản xạ đơn) {lean="none: Mathlib does not prove that the simple reflections of a base generate the Weyl group"}
Cho $\Delta$ là một cơ sở nghiệm của $\Phi$.

1. Với mọi nghiệm $\beta$ có $\alpha_i \in \Delta$ và một tích $w$ của các phép phản xạ đơn với $\beta = w\alpha_i$.
2. $W$ được sinh bởi $s_1, \dots, s_\ell$.
:::

::: proof
1. Nếu $\beta$ dương, đây là phần 3 của @prop:rsys-add-simple. Nếu $\beta$ âm, thì $-\beta = w\alpha_i$ với một tích $w$ của các phép phản xạ đơn, và $\beta = w(-\alpha_i) = ws_i\alpha_i$.

2. Cho $\beta \in \Phi$. Theo phần 1, $\beta = w\alpha_i$ với một tích $w$ của các phép phản xạ đơn. Theo phần 3 của @prop:wgrp-finite, $s_\beta = ws_iw^{-1}$. Nghịch đảo của một tích các phép phản xạ đơn là tích theo thứ tự ngược lại. Vậy $s_\beta$ là một tích của các phép phản xạ đơn. Các phép phản xạ $s_\beta$ sinh ra $W$.
:::

Vậy một hệ nghiệm hạng $\ell$ có một nhóm Weyl với $\ell$ phần tử sinh. Với $A_n$ các phép phản xạ đơn là các phép chuyển vị $(i\ \ i{+}1)$ của các chữ cái kề nhau, và phần 2 là phần 2 của @prop:alt-transpositions-generate. Với $B_n$ và $C_n$ ta có cùng các phép chuyển vị của các tọa độ kề nhau và một lần đổi dấu, tại tọa độ cuối cùng. Với $D_n$ phép phản xạ đơn cuối cùng đổi chỗ hai tọa độ cuối và đổi cả hai dấu.

Phần 1 nói rằng mọi quỹ đạo của $W$ trong $\Phi$ chứa một nghiệm đơn. Trong $B_2$ có hai quỹ đạo, các nghiệm dài và các nghiệm ngắn, vì $W$ giữ nguyên độ dài. Trong $A_2$ có một quỹ đạo: $s_1s_2(\alpha_1) = \alpha_2$.

## Tính một quỹ đạo

Để tính toán với $W$ ta chỉ cần các số nguyên $a_{ij} = \langle\alpha_i, \alpha_j\rangle$. Ta mô tả một vectơ $v$ bằng các số nguyên hoặc số thực $p_j = \langle v, \alpha_j\rangle$ với $1 \leq j \leq \ell$. Chúng xác định $v$, vì $\Delta$ là một cơ sở của $E$. Vectơ $s_iv = v - p_i\alpha_i$ có các số
$$ \langle s_iv, \alpha_j\rangle = p_j - p_ia_{ij} . $$ {#eq:wgrp-point}

```go file=examples/A9/weyl/weyl.go region=reflect
q := make([]int, len(p))
for j := range p {
    q[j] = p[j] - p[i]*a[i][j]
}
```

::: algorithm alg:wgrp-orbit (Quỹ đạo của một vectơ)
Đầu vào: các số nguyên $a_{ij}$ và một vectơ $v$ cho bằng các số $p_j$ của nó. Đầu ra: quỹ đạo $Wv$, và với mỗi điểm số nhỏ nhất các phép phản xạ đơn dẫn từ $v$ đến nó.

1. Đặt $v$ vào một danh sách với số $0$.
2. Lấy các điểm của danh sách theo thứ tự của chúng. Với mỗi điểm $u$ và mỗi $i$ tính $s_iu$ theo @eq:wgrp-point. Nếu nó mới, thêm nó vào cuối danh sách với số của $u$ cộng $1$.
3. Dừng khi mọi điểm của danh sách đã được xử lý.
:::

Quỹ đạo hữu hạn, nên thuật toán dừng. Khi đó danh sách được bảo toàn bởi mọi $s_i$, nên theo @thm:wgrp-generated nó được bảo toàn bởi $W$. Đây là thuật toán quỹ đạo của A3 (@alg:act-orbit), một phép tìm kiếm theo chiều rộng. Các điểm xuất hiện theo thứ tự của các số của chúng, và các số này là nhỏ nhất có thể. Trong chương trình `k` là số các phép phản xạ đơn được dùng, nên `k` là $\ell$ với cả nhóm.

```go file=examples/A9/weyl/weyl.go region=orbit
orbit, steps = [][]int{p}, []int{0}
found := map[string]bool{fmt.Sprint(p): true}
for n := 0; n < len(orbit); n++ {
    for i := 0; i < k; i++ {
        q := Reflect(a, orbit[n], i) // s_i applied to the point
        if !found[fmt.Sprint(q)] {
            found[fmt.Sprint(q)] = true
            orbit = append(orbit, q)
            steps = append(steps, steps[n]+1)
        }
    }
}
```

::: example ex:wgrp-orbit-a2 (Hai quỹ đạo của $A_2$)
Ở đây $a_{11} = a_{22} = 2$ và $a_{12} = a_{21} = -1$, nên $s_1(p_1, p_2) = (-p_1, p_1 + p_2)$ và $s_2(p_1, p_2) = (p_1 + p_2, -p_2)$. Từ $(1, 0)$ ánh xạ $s_1$ cho $(-1, 1)$, rồi $s_2$ cho $(0, -1)$, và sau đó không có gì mới. Quỹ đạo có $3$ điểm. Từ $(1, 1)$ ta được $(-1, 2)$ và $(2, -1)$ sau một bước, $(1, -2)$ và $(-2, 1)$ sau hai bước, và $(-1, -1)$ sau ba bước. Quỹ đạo này có $6$ điểm.
:::

::: check chk:wgrp-simple
1. Tìm $s_1$ của mỗi nghiệm dương của $B_2$, với $\alpha_1 = \varepsilon_1 - \varepsilon_2$ và $\alpha_2 = \varepsilon_2$.
2. Viết phép phản xạ theo $\alpha_1 + \alpha_2$ của $A_2$ thành một tích của các phép phản xạ đơn.
3. Trong $B_2$ cho thuật toán bắt đầu tại $(p_1, p_2) = (0, 1)$. Quỹ đạo có bao nhiêu điểm?
:::
