---
title: "Nhóm thứ hai và các mở rộng"
source: content/A10-homological-algebra/06-group-cohomology/05-grco-h2.md
source_hash: "24d69fef"
translator: agent
reviewed_by: ""
---

## Hệ nhân tử

Cho $A$ là một $G$-môđun. Một **mở rộng với hạt nhân abel** $A$ và nhóm thương $G$ là một nhóm $E$ với một dãy khớp
$$ 1 \to A \to E \xrightarrow{\ \pi\ } G \to 1 $$ {#eq:grco-extension}
sao cho $xax^{-1} = \pi(x)a$ với mọi $x \in E$ và $a \in A$. Vậy tác động của $G$ lên $A$ được cho trước, và $E$ phải cảm sinh nó. Như trong @def:sdp-split, ta gọi $E$ là một mở rộng của $A$ bởi $G$. Đây là thứ tự thường dùng của các từ này với nhóm. Trong @sec:exto-extensions và trong Chương 7, thứ tự là ngược lại: ở đó đối tượng đứng sau từ "bởi" là hạt nhân. Hai mở rộng $E$ và $E'$ là *tương đương* khi có một đẳng cấu $E \to E'$ là ánh xạ đồng nhất trên $A$ và trên $G$.

Chọn một *lát cắt*: một phần tử $u(g) \in E$ với $\pi(u(g)) = g$ cho mỗi $g \in G$. Khi đó $u(g)u(h)$ và $u(gh)$ có cùng ảnh trong $G$. Vậy
$$ u(g)u(h) = f(g, h) \, u(gh) $$ {#eq:grco-factor-set}
với $f(g, h) \in A$. Hàm $f\colon G \times G \to A$ là **hệ nhân tử** của lát cắt. Nó đo xem $u$ cách một đồng cấu bao xa.

::: theorem thm:grco-extensions (Mở rộng và nhóm đối đồng điều thứ hai) {lean="none: Mathlib có nhóm đối đồng điều thứ hai và các mở rộng nhóm một cách riêng rẽ, nhưng không có song ánh giữa chúng cho một môđun tổng quát"}
Cho $A$ là một $G$-môđun. Mỗi hệ nhân tử là một đối chu trình, và lớp của nó trong $H^2(G, A)$ chỉ phụ thuộc vào mở rộng. Điều này cho một song ánh từ các lớp tương đương của các mở rộng của $A$ bởi $G$ với tác động đã cho đến $H^2(G, A)$. Lớp bằng $0$ đúng khi mở rộng chẻ ra.
:::

::: proof
*Một hệ nhân tử là một đối chu trình.* Ta tính $u(g)u(h)u(k)$ theo hai cách:
$$ (u(g)u(h))u(k) = f(g, h) \, f(gh, k) \, u(ghk) , \qquad u(g)(u(h)u(k)) = gf(h, k) \cdot f(g, hk) \, u(ghk) , $$
trong đó $u(g)f(h, k) = gf(h, k) \cdot u(g)$. Vậy $gf(h, k) - f(gh, k) + f(g, hk) - f(g, h) = 0$, tức là $df = 0$ trong @eq:grco-low. Hai cách này là hai phía của @fig:grco-cocycle.

*Một lát cắt khác.* Nó có dạng $u'(g) = b(g)u(g)$ với $b\colon G \to A$. Khi đó $u'(g)u'(h) = b(g) \cdot gb(h) \cdot f(g, h) \, u(gh)$. Vậy hệ nhân tử của nó là
$$ f'(g, h) = f(g, h) + gb(h) - b(gh) + b(g) , $$
tức là $f' = f + db$. Vì $b$ là tùy ý, các hệ nhân tử của $E$ tạo thành trọn một lớp trong $H^2(G, A)$.

*Các lớp bằng nhau.* Một phép tương đương $E \to E'$ đưa một lát cắt đến một lát cắt có cùng hệ nhân tử. Ngược lại, cho $E$ và $E'$ có cùng lớp. Theo bước vừa rồi, ta có thể chọn các lát cắt $u$ và $u'$ có cùng hệ nhân tử $f$. Mỗi phần tử của $E$ là $au(g)$ với một cặp $(a, g)$ duy nhất, và
$$ au(g) \cdot bu(h) = (a + gb + f(g, h)) \, u(gh) . $$ {#eq:grco-product}
Vậy $au(g) \mapsto au'(g)$ là một phép tương đương.

*Mọi lớp đều xuất hiện.* Cho $f$ là một đối chu trình, và cho $c = f(1, 1)$. Đối xích hằng $b = -c$ có $(db)(g, h) = -gc$. Vậy $f + db$ có giá trị $0$ tại $(1, 1)$, và ta có thể giả sử $f(1, 1) = 0$. Khi đó $df(1, 1, k) = 0$ cho $f(1, k) = f(1, 1) = 0$, và $df(g, 1, 1) = 0$ cho $f(g, 1) = gf(1, 1) = 0$. Vậy $f$ là chuẩn hóa. Cho $E_f$ là tập $A \times G$ với phép nhân
$$ (a, g)(b, h) = (a + gb + f(g, h), \, gh) . $$
Tọa độ thứ nhất của $((a, g)(b, h))(c, k)$ là $a + gb + f(g, h) + ghc + f(gh, k)$. Với thứ tự kia, nó là $a + gb + ghc + gf(h, k) + f(g, hk)$. Chúng bằng nhau, vì $df = 0$. Phần tử đơn vị là $(0, 1)$, vì $f$ là chuẩn hóa. Phần tử $(-g^{-1}a - g^{-1}f(g, g^{-1}), \, g^{-1})$ là một nghịch đảo phải của $(a, g)$. Vậy $E_f$ là một nhóm. Ánh xạ $a \mapsto (a, 1)$ là một đồng cấu, vì $f(1, 1) = 0$. Với $u(g) = (0, g)$ ta có $u(g)(a, 1) = (ga, g) = (ga, 1)u(g)$ và $u(g)u(h) = (f(g, h), 1)u(gh)$. Vậy $E_f$ là một mở rộng với tác động đã cho và hệ nhân tử $f$.

*Lớp $0$.* Nó có nghĩa là một lát cắt nào đó có hệ nhân tử $0$. Lát cắt này là một đồng cấu, và ảnh của nó là một phần bù của $A$. Ngược lại, một phần bù cho một lát cắt như vậy.
:::

::: figure fig:grco-cocycle {fig=a10-grco-cocycle width=0.95}
Điều kiện đối chu trình trên một tứ diện với các cạnh $g$, $h$, $k$. Mỗi tam giác có giá trị của $f$ so sánh hai cạnh ngắn của nó với cạnh dài. Trái: trước hết $gh$, rồi $(gh)k$. Phải: trước hết $hk$, rồi $g(hk)$. Cả hai cặp tam giác có cùng biên, nên cả hai tổng bằng nhau.
:::

Một lớp đếm các mở rộng cùng với các ánh xạ của chúng, chứ không đếm các nhóm. Ba lớp của $H^2(C_3, \mathbb{Z}/3) = \mathbb{Z}/3$ với tác động tầm thường thuộc về $C_3 \times C_3$ và hai lần về $C_9$. Hai mở rộng $C_9$ khác nhau ở phép nhúng của $\mathbb{Z}/3$, sai khác dấu.

## Nhóm thương cyclic

Với $G = C_n$, một phần tử của $A$ là đủ, như trong mục mở đầu.

::: proposition prop:grco-cyclic-extensions (Mở rộng với nhóm thương cyclic) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $G = C_n = \langle s \rangle$, và cho $A$ là một $G$-môđun. Với $a \in A^G$ đặt
$$ c_a(s^i, s^j) = \begin{cases} a & \text{nếu } i + j \geq n , \\ 0 & \text{nếu } i + j < n , \end{cases} \qquad 0 \leq i, j < n . $$ {#eq:grco-carry}
Khi đó $c_a$ là một đối chu trình, và $a \mapsto c_a$ cảm sinh một đẳng cấu $A^G/NA \cong H^2(G, A)$. Mở rộng của $c_a$ là mở rộng trong đó một $u$ nào đó nằm trên $s$ có $u^n = a$.
:::

::: proof
Với một số nguyên $i$, cho $\bar\imath$ là số dư của nó modulo $n$. Khi đó $nc_1(s^i, s^j) = \bar\imath + \bar\jmath - \overline{i+j}$ với môđun tầm thường $\mathbb{Z}$. Trong tổng @eq:grco-low cho $df(s^i, s^j, s^k)$ với $f = nc_1$, mỗi số hạng này đều triệt tiêu. Vậy $dc_1 = 0$. Vì $s$ cố định $a$, ta cũng có $dc_a = 0$.

Cho $E$ là một mở rộng với một $u$ được chọn nằm trên $s$. Khi đó $u^n \in A$, và nó giao hoán với $u$, nên $u^n \in A^G$. Lát cắt $u(s^i) = u^i$ với $0 \leq i < n$ có hệ nhân tử $c_a$ với $a = u^n$. Một cách chọn khác là $bu$ với $b \in A$, và $(bu)^n = b \cdot sb \cdots s^{n-1}b \cdot u^n = Nb + a$. Vậy $a$ và $a'$ cho các mở rộng tương đương đúng khi $a - a' \in NA$. Mỗi lớp trong $H^2(G, A)$ đến từ một mở rộng, nên nó là lớp của một $c_a$ nào đó. Cuối cùng, $c_{a + a'} = c_a + c_{a'}$.
:::

Với $n = 10$ và môđun tầm thường $A = \mathbb{Z}$, $c_1$ là số nhớ trong phép cộng hai chữ số. Mở rộng của nó là $0 \to \mathbb{Z} \xrightarrow{10} \mathbb{Z} \to \mathbb{Z}/10 \to 0$ với các chữ số là một lát cắt.

::: example ex:grco-s3 (Nhóm đối xứng bậc ba)
Cho $C_2$ tác động lên $A = \mathbb{Z}/3$ bởi $-1$. Khi đó $A^{C_2} = 0$, nên $H^2(C_2, A) = 0$ và cũng $H^1(C_2, A) = A/2A = 0$. Vậy có một mở rộng, sai khác tương đương. Nó là $S_3$, nó chẻ ra, và ba nhóm con cấp $2$ liên hợp với nhau.
:::

::: example ex:grco-q8 (Một hệ nhân tử cho nhóm quaternion)
Tâm của $Q_8$ là $\{1, -1\}$, mà ta viết là $\mathbb{F}_2$, và nhóm thương là $V = C_2 \times C_2$. Lát cắt $u(x, y) = i^xj^y$ với $x, y \in \{0, 1\}$ có
$$ i^xj^y \cdot i^{x'}j^{y'} = (-1)^{yx'} \, i^{x + x'} j^{y + y'} . $$
Nếu $x = x' = 1$, thì $i^{x + x'} = -1$, và với $j$ cũng vậy. Vậy hệ nhân tử là
$$ f\big((x, y), (x', y')\big) = xx' + yy' + yx' \pmod 2 . $$ {#eq:grco-q8}
Bình phương của một phần tử nâng của $v = (x, y)$ là $f(v, v) = x^2 + xy + y^2$. Nó bằng $1$ với mỗi $v \neq 0$. Vậy cả sáu phần tử nằm ngoài tâm có cấp $4$.
:::

::: algorithm alg:grco-extension (Nhóm của một hệ nhân tử)
Đầu vào: một đối chu trình chuẩn hóa $f$ trên một nhóm hữu hạn $G$ với giá trị trong một $G$-môđun hữu hạn $A$. Đầu ra: bảng nhân của $E_f$, và phân bố cấp của nó.

1. Đánh số các cặp $(a, g)$, với $(0, 1)$ đứng đầu.
2. Điền bảng bằng $(a, g)(b, h) = (a + gb + f(g, h), gh)$.
3. Đếm các phần tử của mỗi cấp.
:::

Bảng chỉ cần vài dòng. Cặp $(a, g)$ có số $a + \lvert A \rvert g$, và `k` giữ phép cộng của $A$ và tác động.

```go file=examples/A10/grco/grco.go region=product
for x := range e {
    for y := range e {
        a, s, b, t := x%n, x/n, y%n, y/n
        c := k.Add[k.Add[a][k.Act[s][b]]][f(s, t)]
        e[x][y] = c + n*g[s][t]
    }
}
```

Phân bố cấp quyết định lớp đẳng cấu của một nhóm có cấp không quá $15$ (@prop:cls-profiles-differ). Vậy với các cấp này thuật toán gọi được tên của nhóm. Với cấp $16$ thì không, ngay cả khi biết thêm số phần tử của tâm: $C_4 \rtimes C_4$ và $Q_8 \times C_2$ trùng nhau ở cả hai.

## Khi mọi mở rộng đều chẻ ra

::: lemma lem:grco-average (Giá trị trung bình trên nhóm) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $G$ hữu hạn, $n \geq 1$, và cho $f$ là một đối chu trình bậc $n$. Đặt $b(g_1, \dots, g_{n-1}) = \sum_{k \in G} f(g_1, \dots, g_{n-1}, k)$. Khi đó $db = (-1)^n \lvert G \rvert f$.
:::

::: proof
Lấy tổng của $(df)(g_1, \dots, g_n, k) = 0$ trên $k \in G$. $n$ số hạng đầu của @eq:grco-cochain cho $n$ số hạng đầu của $(db)(g_1, \dots, g_n)$. Số hạng tiếp theo là $(-1)^n \sum_k f(g_1, \dots, g_{n-1}, g_nk) = (-1)^n b(g_1, \dots, g_{n-1})$, và nó là số hạng cuối của $db$. Số hạng cuối cùng cho $(-1)^{n+1} \lvert G \rvert f(g_1, \dots, g_n)$. Vậy $db + (-1)^{n+1} \lvert G \rvert f = 0$.
:::

::: corollary cor:grco-annihilate (Cấp của nhóm triệt tiêu) {lean="none: chứng minh cần các ánh xạ hạn chế và đối hạn chế ở mọi bậc, mà Mathlib không có"}
Cho $G$ hữu hạn và $n \geq 1$. Khi đó $\lvert G \rvert \cdot H^n(G, A) = 0$. Nếu phép nhân với $\lvert G \rvert$ là song ánh trên $A$, thì $H^n(G, A) = 0$.
:::

::: proof
Khẳng định thứ nhất là bổ đề. Dưới giả thiết thứ hai, phép nhân với $\lvert G \rvert$ là một đẳng cấu của môđun $A$. Vậy nó là một đẳng cấu trên $H^n(G, A)$, và nó bằng $0$ ở đó.
:::

::: theorem thm:grco-schur-zassenhaus (Định lý Schur-Zassenhaus với hạt nhân abel)
Cho $E$ là một nhóm hữu hạn có một nhóm con chuẩn tắc abel $A$ mà cấp và chỉ số nguyên tố cùng nhau. Khi đó $A$ có một phần bù trong $E$, và mọi phần bù của $A$ đều liên hợp với nhau.
:::

::: proof
Cho $G = E/A$. Nó tác động lên $A$ bằng phép liên hợp, và $\lvert G \rvert$ nguyên tố cùng nhau với $\lvert A \rvert$. Vậy phép nhân với $\lvert G \rvert$ là song ánh trên $A$, và $H^2(G, A) = 0$ và $H^1(G, A) = 0$. Theo @thm:grco-extensions, mở rộng chẻ ra, nên $E \cong A \rtimes G$. Theo @thm:grco-complements, mọi phần bù đều liên hợp với nhau.
:::

::: lean thm:grco-schur-zassenhaus
:::

A3 phát biểu, không kèm chứng minh, rằng có một phần bù với mọi hạt nhân, abel hay không (@thm:sdp-schur-zassenhaus). Với hạt nhân abel, giờ ta đã có một chứng minh, và ta còn biết các phần bù liên hợp với nhau. Cả hai phần đến từ cùng một giá trị trung bình. @exr:grco-coprime đi từ trường hợp abel đến mọi hạt nhân cho phần bù, và đến các hạt nhân giải được cho tính liên hợp.

::: check chk:grco-h2
1. Tìm $H^2(C_2, \mathbb{Z}/2)$ và các mở rộng của nó.
2. Lớp nào trong $H^2(C_n, \mathbb{Z})$ có mở rộng là nhóm cyclic vô hạn?
3. Cho $A = \mathbb{Z}/2$ và $G = C_3$. Vì sao chỉ có một nhóm $E$?
:::
