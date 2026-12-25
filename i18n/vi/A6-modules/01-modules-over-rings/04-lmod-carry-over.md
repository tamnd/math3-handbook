---
title: Những gì còn đúng từ A4
source: content/A6-modules/01-modules-over-rings/04-lmod-carry-over.md
source_hash: "ab50fa76"
translator: agent
reviewed_by: ""
---

A4 đã xây dựng môđun con, môđun thương, đồng cấu và tổng trực tiếp trên một vành giao hoán. Phần lớn các chứng minh ở đó không hề dùng $rs = sr$. Mục này đi qua lần lượt từng chứng minh và chỉ ra hai chỗ đã dùng tính giao hoán.

## Những cấu trúc không thay đổi

Từ đây trở đi, môđun là môđun trái, trừ khi ta nói khác. Các định nghĩa của A4, Chương 8, áp dụng được cho môđun trái trên một vành bất kỳ mà không cần đổi một chữ nào.

- Một [[submodule|môđun con]] của $M$ là một nhóm con $N$ với $rn \in N$ với mọi $r \in R$ và $n \in N$. Phép kiểm tra môđun con (@prop:modh-submodule-test) vẫn đúng với cùng chứng minh. Các môđun con của ${}_R R$ là các iđêan trái.
- [[quotient-module|Môđun thương]] $M/N$ là một môđun với $r(m + N) = rm + N$. Phép toán này xác định tốt vì $N$ đóng với tác động.
- Một [[module-homomorphism|đồng cấu]] $\varphi : M \to N$ là một ánh xạ cộng tính với $\varphi(rm) = r\varphi(m)$. Hạt nhân và ảnh của nó là các môđun con.
- Ba định lý đẳng cấu (@thm:modh-isomorphism-theorems) và tương ứng giữa các môđun con của $M/N$ với các môđun con của $M$ chứa $N$ vẫn đúng nguyên văn.
- [[module-direct-sum|Tổng trực tiếp]] $M \oplus N$ có $r(m, n) = (rm, rn)$, và tổng trực tiếp trong (@prop:modh-internal) cùng phép kiểm tra hạng tử trực tiếp bằng phép chiếu (@prop:modh-summand) vẫn đúng.
- Với một môđun phải hay một song môđun, các phát biểu trên vẫn đúng khi ta viết các tích ở phía bên kia.

Môđun con sinh bởi một tập con $S$ là tập các tổng hữu hạn $r_1 s_1 + \dots + r_k s_k$ với $r_i \in R$ và $s_i \in S$. Hãy để ý phía: các hệ số đứng bên trái. Với $S = \{m\}$ ta được môđun con cyclic $Rm$, và $r \mapsto rm$ là một đồng cấu ${}_R R \to M$ lên môđun con đó, với hạt nhân là iđêan trái $\operatorname{Ann}(m) = \{r : rm = 0\}$. Vậy $Rm \cong R/\operatorname{Ann}(m)$, như trong A4.

Khi $M$ hữu hạn và vành được cho bởi một vài phần tử sinh tác động lên $M$, ta có thể tính môđun con sinh bởi một tập bằng cách lấy bao đóng của tập đó đối với phép cộng và đối với các phần tử sinh. Làm việc này lần lượt cho từng phần tử, ta liệt kê được mọi môđun con.

::: algorithm alg:lmod-submodules (Các môđun con của một môđun hữu hạn) {lean="none: thư viện này chỉ có một bước của thuật toán"}
Đầu vào: một nhóm abel hữu hạn $M$ và các ánh xạ $g_1, \dots, g_s$ của $M$ sinh ra tác động của vành. Đầu ra: danh sách các môđun con của $M$.

1. Bắt đầu danh sách với môđun con không.
2. Với mỗi môđun con $N$ trong danh sách và mỗi phần tử $m \notin N$, tính môđun con sinh bởi $N \cup \{m\}$: lặp lại việc thêm tổng của hai phần tử và các ảnh $g_i(n)$ cho đến khi không có gì mới xuất hiện.
3. Thêm môđun con đó vào danh sách nếu nó mới. Dừng khi một lượt không thêm được gì.
:::

Hàm `Submodules` giữ một hàng đợi các môđun con đã tìm được và một ánh xạ `found` từ mỗi môđun con tới các phần tử của nó:

```go file=examples/A6/modules/modules.go region=submodules
for len(queue) > 0 {
    s := queue[0]
    queue = queue[1:]
    in := make([]bool, m.size)
    for _, x := range s {
        in[x] = true
    }
    for x := 0; x < m.size; x++ {
        if in[x] {
            continue
        }
        t := m.Span(append(append([]int(nil), s...), x))
        if k := key(t); found[k] == nil {
            found[k] = t
            queue = append(queue, t)
        }
    }
}
```

Mọi môđun con đều được tìm thấy, vì nó được sinh bởi các phần tử của nó, thêm vào từng phần tử một. Các phép thử của gói tìm được $6$ môđun con của $\mathbb{Z}/12$, $8$ môđun con của $\mathbb{Z}/4 \oplus \mathbb{Z}/2$, và $5$ môđun con của $\mathbb{F}_2^2$ khi không có tác động nào. Chúng tìm được $2$ môđun con của $\mathbb{F}_2^2$ như một môđun trên $M_2(\mathbb{F}_2)$, vì khi đó chỉ có $0$ và cả không gian là đóng với mọi ma trận.

## Thay đổi thứ nhất: các đồng cấu chỉ tạo thành một nhóm

Trong A4, @prop:modh-hom-module biến $\operatorname{Hom}_R(M, N)$ thành một $R$-môđun bằng $(r\varphi)(m) = r\varphi(m)$. Trên một vành không giao hoán, ánh xạ này không phải là một đồng cấu:
$$
(r\varphi)(sm) = rs\,\varphi(m), \qquad s\,(r\varphi)(m) = sr\,\varphi(m),
$$
và hai vế này khác nhau khi $rs \neq sr$. Tổng của hai đồng cấu vẫn là một đồng cấu, nên $\operatorname{Hom}_R(M, N)$ là một nhóm abel. Nói chung, nó không có gì hơn thế.

Một song môđun trả lại một phần cấu trúc. Nếu $M$ là một $(R, S)$-song môđun, thì $\operatorname{Hom}_R(M, N)$ là một $S$-môđun trái với $(s\varphi)(m) = \varphi(ms)$. Việc kiểm tra rất ngắn:
$$
(s\varphi)(rm) = \varphi(rms) = r\varphi(ms) = r(s\varphi)(m),
$$
và $((st)\varphi)(m) = \varphi(mst) = (t\varphi)(ms) = (s(t\varphi))(m)$. Phía bị đổi: tác động phải trên $M$ cho một tác động trái trên các ánh xạ đi ra từ $M$. Tương tự, nếu $N$ là một $(R, T)$-song môđun, thì $\operatorname{Hom}_R(M, N)$ là một $T$-môđun phải với $(\varphi t)(m) = \varphi(m)t$.

Chẳng hạn, đẳng cấu $\operatorname{Hom}_R(R, N) \to N$, $\varphi \mapsto \varphi(1)$, của @prop:modh-hom-from-r đúng trên mọi vành, và nó là một đẳng cấu của các $R$-môđun trái khi $R$ tác động lên các ánh xạ bằng $(s\varphi)(r) = \varphi(rs)$.

## Thay đổi thứ hai: phép nhân với r không là một đồng cấu

Trên một vành giao hoán, mỗi $r$ cho một đồng cấu $\mu_r : M \to M$, $m \mapsto rm$. A4 dùng điều này nhiều lần, chẳng hạn để định nghĩa môđun con xoắn và môđun $M/rM$. Trên một vành bất kỳ,
$$
\mu_r(sm) = rsm \quad\text{và}\quad s\mu_r(m) = srm,
$$
nên $\mu_r$ là một đồng cấu của các $R$-môđun trái khi $r$ giao hoán với mọi phần tử của $R$, tức là khi $r$ thuộc tâm $Z(R)$. Với $r$ nằm ngoài tâm, $rM$ không nhất thiết là một môđun con.

::: example ex:lmod-rm (Một tập rM không là môđun con)
Cho $R = M_2(k)$, $M = R$ và $r = e_{11} = \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}$. Khi đó $rM$ là tập các ma trận có hàng thứ hai bằng $0$. Tập này không đóng với phép nhân bên trái, vì $\begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix} e_{11} = \begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix}$. Nó là một iđêan phải, như trong @sec:lmod-right. Tập $Mr$ là tập các ma trận có cột thứ hai bằng $0$, và nó là một iđêan trái.
:::

Cách sửa là dùng iđêan. Với một iđêan hai phía $I$, tập $IM$ gồm các tổng hữu hạn $\sum a_i m_i$ với $a_i \in I$ là một môđun con, vì $r a_i \in I$. Khi đó $M/IM$ là một môđun trên vành $R/I$. Đây là dạng mà bổ đề Nakayama xuất hiện trong Chương 12.

::: check chk:lmod-carry-over
1. Cho $R = T_2(k)$ tác động lên các cột $k^2$. Tìm $\operatorname{Ann}(e_1)$ và $\operatorname{Ann}(e_2)$.
2. Cho $M$ là một $M_2(k)$-môđun trái. $\operatorname{Hom}_{M_2(k)}(M, M)$ có là một môđun trên $M_2(k)$ với $(r\varphi)(m) = r\varphi(m)$ hay không?
3. Những phần tử $r \in \mathbb{H}$ nào cho một đồng cấu $m \mapsto rm$ của $\mathbb{H}$-môđun trái $\mathbb{H}$?
:::
