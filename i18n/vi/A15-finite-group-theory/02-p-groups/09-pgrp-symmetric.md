---
title: "Các nhóm con Sylow của nhóm đối xứng"
source: content/A15-finite-group-theory/02-p-groups/09-pgrp-symmetric.md
source_hash: "7d51378a"
translator: agent
reviewed_by: ""
---

Theo định lý Cayley, mỗi $p$-nhóm cấp $p^k$ là một nhóm con của $S_{p^k}$. Vậy nó nằm trong một $p$-nhóm con Sylow của $S_{p^k}$. Các $p$-nhóm lớn này trông như thế nào? Chúng là các nhóm đối xứng của cây. Với $p = 2$, chúng gồm tất cả các phép đối xứng của một cây nhị phân. Với $p$ lẻ, ta chỉ được xoay vòng $p$ nhánh tại một nút.

## Cấp

Cho $\nu_p(m)$ là số mũ của $p$ trong $m$. Trong các số $1, \dots, n$ có $\lfloor n/p^j \rfloor$ bội của $p^j$. Một số mà $p$ chia hết đúng $a$ lần được đếm với $j = 1, \dots, a$. Vậy ta có công thức Legendre [@legendre1808], tức là
$$
\nu_p(n!) = \sum_{j \ge 1} \left\lfloor \frac{n}{p^j} \right\rfloor .
$$ {#eq:pgrp-legendre}
Viết $n = a_0 + a_1p + \dots + a_kp^k$ trong cơ số $p$, với $0 \le a_i < p$. Khi đó $\lfloor n/p^j \rfloor = \sum_{i \ge j} a_ip^{i-j}$. Ta cộng các số này theo thứ tự kia và được
$$
\nu_p(n!) = \sum_i a_i (1 + p + \dots + p^{i-1}) = \sum_i a_i\,\frac{p^i - 1}{p - 1} .
$$ {#eq:pgrp-digits}

## Tích vòng hoa

Nhắc lại [[wreath product|tích vòng hoa]] $G \wr H = G^m \rtimes H$ với một nhóm $H \le S_m$. Ở đây $G^m$ là tích trực tiếp của $m$ bản sao của $G$, và nhóm $H$ hoán vị $m$ nhân tử ấy. Cũng như vậy, $P_{k-1}^p$ dưới đây là tích trực tiếp của $p$ bản sao, chứ không phải một nhóm gồm các lũy thừa bậc $p$. Cho $\mathbb{Z}/p \le S_p$ được sinh bởi một chu trình độ dài $p$. Đặt $P_0 = 1$ và
$$
P_k = P_{k-1} \wr \mathbb{Z}/p \quad (k \ge 1) .
$$
Vậy $P_1 = \mathbb{Z}/p$ và $P_2 = \mathbb{Z}/p \wr \mathbb{Z}/p$ có cấp $p^{p+1}$. Tổng quát, $|P_k| = |P_{k-1}|^p \cdot p$.

::: theorem thm:pgrp-sylow-symmetric (Các nhóm con Sylow của các nhóm đối xứng) {lean="none: Mathlib có phần 1 dưới tên Sylow.mulEquivIteratedWreathProduct, và liên kết chưa được tạo"}
Cho $p$ là một số nguyên tố.

1. Các $p$-nhóm con Sylow của $S_{p^k}$ đẳng cấu với $P_k$. Cấp của chúng là $p^{(p^k - 1)/(p-1)}$.
2. Cho $n = a_0 + a_1p + \dots + a_kp^k$ trong cơ số $p$. Các $p$-nhóm con Sylow của $S_n$ đẳng cấu với $P_1^{a_1} \times P_2^{a_2} \times \dots \times P_k^{a_k}$.
:::

::: proof
Kế hoạch là tìm các nhóm này dưới dạng các nhóm con của $S_n$ và so sánh các cấp.

*Nhóm $P_k$ tác động trung thành lên $p^k$ điểm.* Điều này rõ ràng với $k = 0$. Cho $P_{k-1}$ tác động trung thành lên một tập $X$ có $p^{k-1}$ điểm. Lấy $p$ bản sao $X_0, \dots, X_{p-1}$ của $X$. Nhân tử thứ $i$ của $P_{k-1}^p$ tác động lên $X_i$ và giữ cố định mọi điểm khác. Chu trình $c$ của $\mathbb{Z}/p$ gửi mỗi điểm của $X_i$ tới chính điểm ấy của $X_{i+1}$, với các chỉ số modulo $p$. Khi đó phép liên hợp bởi $c$ hoán vị các nhân tử, nên $P_k = P_{k-1} \wr \mathbb{Z}/p$ tác động lên $p^k$ điểm. Một phần tử giữ cố định mọi điểm có ảnh tầm thường trong $\mathbb{Z}/p$. Vậy nó nằm trong $P_{k-1}^p$, và ở đó mỗi thành phần là 1.

*Cấp.* Cho $|P_k| = p^{e_k}$. Khi đó $e_0 = 0$ và $e_k = p\,e_{k-1} + 1$. Vậy $e_k = 1 + p + \dots + p^{k-1} = (p^k - 1)/(p - 1)$.

*Hai khẳng định.* Chia $n$ điểm thành $a_i$ khối có kích thước $p^i$ với mỗi $i$. Nhóm $\prod_i P_i^{a_i}$ tác động trung thành, mỗi nhân tử tác động lên khối của riêng nó. Vậy nó đẳng cấu với một nhóm con của $S_n$. Cấp của nó là $p^e$ với $e = \sum_i a_ie_i$, và số này là $\nu_p(n!)$ theo @eq:pgrp-digits. Vậy nhóm con ấy là một $p$-nhóm con Sylow. Mọi $p$-nhóm con Sylow khác đều liên hợp với nó theo @thm:syl-second. Phần 1 là trường hợp $n = p^k$.
:::

::: example ex:pgrp-tree (Cây với tám điểm)
2-nhóm con Sylow $P_3$ của $S_8$ có cấp $2^{4+2+1} = 2^7$. @fig:pgrp-tree biểu diễn nó trên một cây nhị phân có các lá $0, \dots, 7$. Tại mỗi nút trong, ta có thể đổi chỗ hai nhánh. Có $1 + 2 + 4 = 7$ nút trong. Mỗi phép đối xứng của cây được cho bởi tập các nút mà tại đó hai nhánh được đổi chỗ, nên có $2^7$ phép đối xứng. Ba hoán vị, mỗi hoán vị cho một mức, sinh ra nhóm này:
$$
(0\ 1), \qquad (0\ 2)(1\ 3), \qquad (0\ 4)(1\ 5)(2\ 6)(3\ 7) .
$$
Các phép đổi chỗ tại bốn nút còn lại liên hợp với các hoán vị này. Hai cây con có chiều cao 2 cho nhóm con $P_2 \times P_2 = D_4 \times D_4$ chỉ số 2.
:::

::: figure fig:pgrp-tree {fig=a15-pgrp-tree width=0.9}
2-nhóm con Sylow của $S_8$ như nhóm đối xứng của một cây nhị phân. Có bảy nút trong, và mỗi nút ấy ứng với phép đổi chỗ hai nhánh của nó. Ba nút được tô là các phép đổi chỗ sinh ra nhóm. Mũi tên hai đầu là phép đổi chỗ tại gốc, giữa hai cây con được đóng khung.
:::

Với $n = 6 = 4 + 2$, 2-nhóm con Sylow của $S_6$ là $P_2 \times P_1 = D_4 \times \mathbb{Z}/2$, có cấp 16. Ta đọc được nhóm từ các chữ số của $n$. Chữ số $a_0$ đếm số điểm mà nhóm giữ cố định.

## Máy tính nhân như thế nào

Một chương trình có thể lưu một $p$-nhóm dưới dạng các hoán vị, nhưng số điểm có thể quá lớn. Có một cách tốt hơn, dùng dãy tâm. Theo @lem:pgrp-basic, một nhóm $P$ cấp $p^n$ có các phần tử sinh $g_1, \dots, g_n$ sao cho các nhóm con $P_i = \langle g_i, \dots, g_n \rangle$ là chuẩn tắc, $|P_i : P_{i+1}| = p$, và $[P, P_i] \le P_{i+1}$. Mỗi phần tử là $g_1^{e_1} \cdots g_n^{e_n}$ với $0 \le e_i < p$, theo đúng một cách. Vậy một phần tử là một danh sách gồm $n$ chữ số. Để nhân, ta chỉ cần hai loại quy tắc:
$$
g_i^p = w_i, \qquad g_jg_i = g_ig_j\,t_{ji} \quad (i < j) .
$$ {#eq:pgrp-rules}
Ở đây $w_i$ là một tích các phần tử sinh có chỉ số lớn hơn $i$. *Đuôi* $t_{ji}$ là một tích các phần tử sinh có chỉ số lớn hơn $j$.

::: algorithm alg:pgrp-collection (Phép gom) {lean="none: được kiểm tra bằng các phép kiểm thử Go"}
Đầu vào: các quy tắc @eq:pgrp-rules và một tích các phần tử sinh, tức là một từ $w$. Đầu ra: các số mũ $e_1, \dots, e_n$ với $w = g_1^{e_1} \cdots g_n^{e_n}$ và $0 \le e_i < p$.

1. Đặt $i = 1$.
2. Nếu $w$ không có chữ cái $g_i$ nào bên ngoài phần đã gom, đi tới bước 5.
3. Lấy chữ cái $g_i$ đầu tiên bên ngoài phần đã gom. Chuyển nó sang trái bằng $g_jg_i = g_ig_jt_{ji}$ cho đến khi nó đứng ngay sau các chữ cái đã gom $g_1^{e_1} \cdots g_i^{e_i}$. Tăng $e_i$ thêm 1.
4. Nếu $e_i = p$, thay $g_i^p$ bằng $w_i$ và đặt $e_i = 0$. Đi tới bước 2.
5. Tăng $i$ thêm 1. Nếu $i \le n$, đi tới bước 2. Nếu không, dừng.
:::

Thuật toán này dừng. Trong khi $i$ cố định, các chữ cái mới trong $w_i$ và $t_{ji}$ đều có chỉ số lớn hơn $i$. Vậy không có chữ cái $g_i$ mới nào xuất hiện, và mỗi chữ cái $g_i$ chỉ đi hữu hạn bước. Sau bước 5, bên ngoài phần đã gom chỉ còn các chữ cái có chỉ số lớn hơn. Mỗi phép thay là một đẳng thức trong $P$, nên kết quả là đúng.

::: example ex:pgrp-collection (Phép gom trong một nhóm nhị diện)
Trong $D_8$, lấy $g_1 = s$, $g_2 = r$, $g_3 = r^2$ và $g_4 = r^4$. Các quy tắc là $g_1^2 = 1$, $g_2^2 = g_3$, $g_3^2 = g_4$, $g_4^2 = 1$. Các đuôi không tầm thường là $t_{21} = g_3g_4$ và $t_{31} = g_4$, vì $rs = sr^{-1} = s \cdot r \cdot r^6$ và $r^2s = s \cdot r^2 \cdot r^4$. Ta gom $(sr)^2$:
$$
g_1g_2g_1g_2 \to g_1g_1g_2g_3g_4g_2 \to g_2g_3g_4g_2 \to g_2g_2g_3g_4 \to g_3g_3g_4 \to g_4g_4 \to 1 .
$$
Vậy $sr$ có cấp 2.
:::

Dưới đây là thuật toán viết bằng Go. Các phần tử sinh được đánh số từ 0. Biến `rest` giữ các chữ cái đã đọc nhưng chưa gom.

```go file=examples/A15/pgroup/pc.go region=collect
for i := range e {
    var rest []int // the word is g_i^e[i], then rest, then the letters not read yet
    for _, a := range word {
        if a != i {
            rest = append(rest, a)
            continue
        }
        var moved []int // g_i passes each letter b of rest and leaves a tail
        for _, b := range rest {
            moved = append(append(moved, b), g.Tail[b][i]...)
        }
        rest = moved
        if e[i]++; e[i] == g.P {
            e[i] = 0
            rest = append(slices.Clone(g.Power[i]), rest...)
        }
    }
    word = rest // only letters above i are left
}
```

Nếu ta viết ra các quy tắc mà không có sẵn một nhóm thì sao? Khi đó thuật toán cho thấy nhóm với các phần tử sinh và các hệ thức này có nhiều nhất $p^n$ phần tử. Nó có đúng $p^n$ phần tử nếu các quy tắc nhất quán, tức là nếu việc gom một từ theo hai cách khác nhau luôn cho cùng một kết quả. Chỉ cần kiểm tra hữu hạn từ ngắn, như $g_kg_jg_i$ và $g_i^{p+1}$ [@holt2005]. Các chương trình liệt kê các nhóm cấp $p^n$ dùng các quy tắc như thế. Chúng mở rộng các nhóm nhỏ hơn bằng một tầng mới, và ở đó các điều kiện nhất quán là các phương trình tuyến tính trên $\mathbb{F}_p$.

::: check chk:pgrp-symmetric
1. Tìm cấp và cấu trúc của một 3-nhóm con Sylow của $S_{15}$.
2. Với những $n$ nào thì một $p$-nhóm con Sylow của $S_n$ là abel?
3. Gom từ $g_2g_1$ trong $Q_8$ với $g_1 = j$, $g_2 = i$ và $g_3 = -1$. Các quy tắc là gì?
:::
