---
title: "Tính các phần bù và các nhóm con Hall"
source: content/A15-finite-group-theory/03-schur-zassenhaus-hall/09-schz-computing.md
source_hash: "1effd1b7"
translator: agent
reviewed_by: ""
---

Chứng minh của @thm:schz-abelian lấy một tổng trên mọi lớp kề. Với một thương có cấp một triệu, đây là một tổng dài. Chứng minh của @thm:schz-hall cần một phần bù như thế ở nhiều bước. Một chương trình có thể tránh các tổng dài. Nó biến việc tìm một phần bù thành một hệ phương trình tuyến tính nhỏ.

## Phần bù từ các phương trình tuyến tính

Cho $N \trianglelefteq G$ là một $p$-nhóm abel sơ cấp cấp $p^d$, và cho $Q = G/N$. Ta viết $N$ thành không gian vectơ $\mathbb{F}_p^d$, với phép cộng thay cho phép nhân. Nhóm $Q$ tác động lên nó bằng phép liên hợp, và ta ký hiệu $g \cdot v$ là ảnh $gvg^{-1}$ của $v \in N$. Giả sử $Q$ có một [[group-presentation|phép trình bày]] $\langle x_1, \dots, x_r \mid w_1, \dots, w_s \rangle$. Với mỗi $i$, chọn một phần tử $g_i \in G$ trong lớp kề $x_i$. Một phần bù $H$ chứa đúng một phần tử của mỗi lớp kề của $N$. Trong lớp kề $x_i$, phần tử này là $v_ig_i$ với một vectơ chưa biết $v_i \in N$. Những vectơ nào ứng với một phần bù?

::: proposition prop:schz-linear (Các phương trình cho các phần bù) {lean="none: được kiểm tra bằng các phép kiểm thử Go"}
Trong tình huống này:

1. Với $v = (v_1, \dots, v_r) \in N^r$, phần tử $w_j(v_1g_1, \dots, v_rg_r)$ nằm trong $N$. Nó là vectơ $L_j(v) + c_j$ với một ánh xạ tuyến tính $L_j : N^r \to N$ và hằng số $c_j = w_j(g_1, \dots, g_r)$.
2. Ánh xạ $v \mapsto \langle v_1g_1, \dots, v_rg_r \rangle$ là một song ánh từ tập nghiệm của hệ $L_j(v) = -c_j$, $1 \le j \le s$, đến tập các phần bù của $N$ trong $G$.

Vậy số phần bù là 0 hoặc là một lũy thừa của $p$.
:::

::: proof
*Phần 1.* Các quy tắc cho một tích và cho một nghịch đảo là
$$
(vg)(v'g') = (v + g \cdot v')\,gg', \qquad (vg)^{-1} = (-g^{-1} \cdot v)\,g^{-1} .
$$ {#eq:schz-linear-rules}
Trong cả hai quy tắc, vectơ ở vế phải phụ thuộc tuyến tính vào $v$ và $v'$. Bằng quy nạp theo độ dài của một từ $w$, ta được $w(v_1g_1, \dots, v_rg_r) = L(v)\,w(g_1, \dots, g_r)$ với một ánh xạ tuyến tính $L$. Với một từ quan hệ $w_j$, phần tử $w_j(g_1, \dots, g_r)$ có ảnh là 1 trong $Q$, nên nó là một vectơ $c_j$ trong $N$.

*Phần 2.* Cho $v$ là một nghiệm. Khi đó các phần tử $v_ig_i$ thỏa mãn các từ quan hệ của $Q$. Theo định lý von Dyck, @thm:pres-dyck, có một đồng cấu $\sigma : Q \to G$ với $\sigma(x_i) = v_ig_i$. Hình chiếu của $\sigma(x_i)$ xuống $Q$ là $x_i$, nên hình chiếu của $\sigma(q)$ là $q$ với mỗi $q \in Q$. Do đó $\sigma(Q)$ gặp mỗi lớp kề của $N$ tại đúng một phần tử, và nó là một phần bù. Nó gặp lớp kề $x_i$ tại $v_ig_i$, nên ta đọc được $v$ từ nó. Ngược lại, cho $H$ là một phần bù, và cho $v_ig_i$ là phần tử của nó trong lớp kề $x_i$. Phép chiếu $H \to Q$ là một phép đẳng cấu, nên các phần tử $v_ig_i$ sinh ra $H$ và thỏa mãn các từ quan hệ. Do đó $v$ là một nghiệm, và $H$ là ảnh của nó.
:::

Hệ này có $rd$ ẩn và $sd$ phương trình trên $\mathbb{F}_p$. Cấp của $Q$ không xuất hiện trong các số này. Khi có nhiều phần tử sinh và nhiều từ quan hệ hơn mức cần thiết, phát biểu vẫn đúng.

::: example ex:schz-linear (Hai hệ nhỏ)
Cho $N = V_4$ trong $A_4$. Thương là $\langle x \mid x^3 \rangle$, và ta lấy $g = (1\ 2\ 3)$ cho $x$. Theo @eq:schz-linear-rules,
$$
(vg)^3 = v + g \cdot v + g^2 \cdot v .
$$
Phần tử $g$ hoán vị ba vectơ khác 0 theo một chu trình, và tổng của ba vectơ này bằng 0. Vậy phương trình đúng với mỗi $v$. Có bốn nghiệm, và chúng là bốn phần bù của @fig:schz-complements.

Cho $N$ là tâm của $\mathrm{SL}_2(3)$, có cấp 2. Thương đẳng cấu với $A_4 = \langle a, b \mid a^2, b^3, (ab)^3 \rangle$. Một phần tử $g_1$ trong lớp kề $a$ có cấp 4, nên $c_1 = g_1^2$ là vectơ $1 \in \mathbb{F}_2$. Nhóm $N$ nằm trong tâm, nên từ quan hệ thứ nhất cho phương trình $2v_1 = -1$, tức là $0 = 1$ trong $\mathbb{F}_2$. Không có nghiệm và không có phần bù. Ta không cần nhóm con Sylow nào để thấy điều này.
:::

Nếu $p$ không là ước của $|Q|$, thì hệ luôn có một nghiệm, và hai nghiệm bất kỳ khác nhau một phép liên hợp bởi một phần tử của $N$. Đó là @thm:schz-abelian. Nếu $p$ là ước của $|Q|$, cả hai phần đều có thể sai, như các ví dụ cho thấy.

## Đi xuống dọc theo một dãy chính

::: algorithm alg:schz-hall (Một nhóm con Hall của một nhóm giải được) {lean="none: được kiểm tra bằng các phép kiểm thử Go"}
Đầu vào: một nhóm hữu hạn giải được $G$ và một tập $\pi$ các số nguyên tố. Đầu ra: một $\pi$-nhóm con Hall của $G$.

1. Tính một dãy chính $1 = G_0 < G_1 < \dots < G_n = G$. Đặt $K = G$ và $i = n$.
2. Nếu $i = 0$, dừng với đáp số $K$.
3. Cho $p$ là số nguyên tố sao cho $G_i/G_{i-1}$ là một $p$-nhóm. Nếu $p \in \pi$, giữ $K$. Nếu không, giải hệ tuyến tính để tìm một phần bù $H/G_{i-1}$ của $G_i/G_{i-1}$ trong $K/G_{i-1}$, và thay $K$ bằng $H$.
4. Giảm $i$ đi 1 và quay về bước 2.
:::

Vì sao thuật toán này đúng? Ta khẳng định rằng trước mỗi bước, $G_i \le K$ và $K/G_i$ là một $\pi$-nhóm con Hall của $G/G_i$. Lúc đầu, cả hai nhóm đều tầm thường. Giả sử khẳng định đúng với $i$. Nếu $p \in \pi$, thì $|K/G_{i-1}| = |K/G_i|\,|G_i/G_{i-1}|$ là một $\pi$-số, và chỉ số $|G : K|$ không thay đổi. Nếu $p \notin \pi$, thì $p$ không là ước của $|K/G_i|$. Vậy @thm:schz-abelian cho phần bù $H/G_{i-1}$, và cấp $|K/G_i|$ của nó là một $\pi$-số. Chỉ số của nó trong $G/G_{i-1}$ là $|G : K|\,|G_i/G_{i-1}|$, một $\pi'$-số. Trong cả hai trường hợp, khẳng định đúng với $i - 1$. Với $i = 0$, nó nói rằng $K$ là một $\pi$-nhóm con Hall của $G$. Đây cũng là một chứng minh thứ hai cho sự tồn tại của các nhóm con Hall.

Dưới đây là vòng lặp viết bằng Go. Hàm `Complement` trả về phần bù ứng với một nghiệm của hệ tuyến tính, và số của tất cả các nghiệm. Danh sách `pi` chứa các số nguyên tố trong $\pi$.

```go file=examples/A15/hall/hall.go region=hall
k := series[len(series)-1] // the whole group
for i := len(series) - 1; i > 0; i-- {
    p := Primes(len(series[i]) / len(series[i-1]))[0]
    if !slices.Contains(pi, p) {
        k, _ = Complement(t, k, series[i], series[i-1], p)
    }
}
return k
```

::: example ex:schz-algorithm (Hai lần chạy trong $S_4$)
Lấy dãy chính $1 < V_4 < A_4 < S_4$. Bảng sau cho cấp của $K$ sau mỗi bước.

| bước | nhân tử | $\pi = \{2\}$ | cấp của $K$ | $\pi = \{3\}$ | cấp của $K$ |
| --- | --- | --- | --- | --- | --- |
| bắt đầu | | | 24 | | 24 |
| $i = 3$ | $S_4/A_4$, cấp 2 | giữ | 24 | phần bù | 12 |
| $i = 2$ | $A_4/V_4$, cấp 3 | phần bù | 8 | giữ | 12 |
| $i = 1$ | $V_4$, cấp 4 | giữ | 8 | phần bù | 3 |

Với $\pi = \{2\}$, bước thứ hai tìm một nhóm con cấp 2 trong $S_4/V_4 \cong S_3$. Có ba cách chọn, và chúng cho ba 2-nhóm con Sylow. Với $\pi = \{3\}$, bước cuối cùng giải hệ thứ nhất của @ex:schz-linear.
:::

Chương trình của mục này làm việc với một bảng nhân đầy đủ, nên nó chỉ dành cho các nhóm nhỏ. Nó lấy đường đi qua mọi phần tử của $Q$ làm phép trình bày của $Q$. Các phép kiểm thử so sánh nó với một danh sách mọi nhóm con, cho mười bốn nhóm của chương này. Nhóm lớn nhất có cấp 168. Một hệ đại số máy tính lưu một nhóm giải được bằng một dãy có các nhân tử cyclic và các quy tắc cho các phần tử sinh của nhóm, như trong @alg:pgrp-collection. Khi đó mọi thương $K/G_i$ đều có sẵn một phép trình bày ngắn. Bằng cách này, người ta tìm được các nhóm con Hall, các hệ Sylow và các nhóm con Carter của những nhóm quá lớn để viết thành bảng [@holt2005, Chapters 7 and 8].

Một chương trình có thể trả lời "có" bằng một danh sách phần tử. Với một nhóm không giải được, câu trả lời "không" tốn công hơn. Ta biết $A_5$ không có nhóm con cấp 15 nhờ một lập luận chứ không nhờ một cuộc tìm kiếm. Với các nhóm giải được, câu hỏi mở đầu chương có câu trả lời đầy đủ: mỗi tập số nguyên tố có nhóm con Hall của nó, và sai khác một phép liên hợp thì chỉ có một nhóm con như thế.

::: check chk:schz-computing
1. Viết phương trình cho một phần bù của nhóm con cấp 2 trong $\mathbb{Z}/4$, và của một nhóm con cấp 2 trong $\mathbb{Z}/2 \times \mathbb{Z}/2$. Có bao nhiêu nghiệm?
2. Cho $N = V_4$ trong $S_4$, với $S_4/V_4 \cong \langle a, b \mid a^2, b^3, (ab)^2 \rangle$. Lấy $g_1 = (1\ 2)$ và $g_2 = (1\ 2\ 3)$. Tìm điều kiện mà từ quan hệ thứ nhất đặt lên $v_1$.
3. Trong những bước nào của @alg:schz-hall với $\pi = \{2, 5\}$ và $S_3 \times D_5$ thì nhóm con $K$ thay đổi?
:::
