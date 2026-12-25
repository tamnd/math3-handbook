---
title: "Phức kép"
source: content/A10-homological-algebra/01-chain-complexes/08-chcx-double.md
source_hash: "349b98ce"
translator: agent
reviewed_by: ""
---

## Phức toàn phần

Các nhóm $A^i \otimes_R B^j$ lấp đầy mặt phẳng, với một vi phân theo mỗi hướng.

::: definition def:chcx-total (Phức kép và phức toàn phần)
Một **phức kép** $C$ trong một phạm trù cộng tính là một họ các vật $C^{p,q}$, với $p, q \in \mathbb{Z}$, cùng các cấu xạ $d_I\colon C^{p,q} \to C^{p+1,q}$ và $d_{II}\colon C^{p,q} \to C^{p,q+1}$, sao cho
$$ d_I^2 = 0, \qquad d_{II}^2 = 0, \qquad d_I d_{II} = d_{II} d_I . $$
Giả sử với mỗi $n$ chỉ có hữu hạn $C^{p,q}$ với $p + q = n$ là khác không. **Phức toàn phần** $\operatorname{Tot}(C)$ có các số hạng và vi phân
$$ \operatorname{Tot}(C)^n = \bigoplus_{p+q=n} C^{p,q}, \qquad D = d_I + (-1)^p d_{II} \ \text{ trên } C^{p,q} . $$ {#eq:chcx-total}
:::

::: lean def:chcx-total
:::

Chỉ số thứ nhất là chỉ số ngang, và các hình vuông giao hoán. Dấu biến chúng thành các hình vuông phản giao hoán, nên $D^2 = 0$: hai đường đi từ $C^{p,q}$ đến $C^{p+1,q+1}$ cho $(-1)^{p+1} d_{II}d_I + (-1)^p d_I d_{II} = 0$. Khi có vô hạn số hạng trên một đường chéo, có hai phức toàn phần, $\operatorname{Tot}^{\oplus}$ với các tổng trực tiếp và $\operatorname{Tot}^{\Pi}$ với các tích, nếu phạm trù có các tổng và các tích đếm được này. Chúng có thể có đối đồng điều khác nhau (@exr:chcx-two-totals). Tích tensor $A \otimes_R B$ là $\operatorname{Tot}^{\oplus}$ của phức kép $A^p \otimes_R B^q$. @fig:chcx-total cho thấy các đường chéo.

::: figure fig:chcx-total {fig=a10-chcx-total width=0.95}
Một phức kép và phức toàn phần của nó. Các số hạng trên một đường chéo $p + q = n$ lập thành $\operatorname{Tot}^n$. Các mũi tên dọc trong các cột có $p$ lẻ nhận một dấu trừ trong vi phân toàn phần.
:::

::: example ex:chcx-square (Một hình vuông các số nguyên)
Cho $C^{p,q} = \mathbb{Z}$ với $p, q \in \{0, 1\}$ và $0$ trong các trường hợp khác, với $d_I = 2$ và $d_{II} = 3$. Khi đó $\operatorname{Tot}(C)$ là
$$ \mathbb{Z} \xrightarrow{\ (2,\, 3)\ } \mathbb{Z}^2 \xrightarrow{\ (u, v) \mapsto -3u + 2v\ } \mathbb{Z} , $$
trong đó $u$ thuộc $C^{1,0}$ và $v$ thuộc $C^{0,1}$. Hạt nhân của ánh xạ thứ hai được sinh bởi $(2, 3)$, và ánh xạ này là toàn ánh vì $2$ và $3$ nguyên tố cùng nhau. Vậy $\operatorname{Tot}(C)$ là acyclic, dù không hàng nào và không cột nào khớp. Với các số nguyên khác không $m$ và $n$ thay cho $2$ và $3$, cùng phép tính đó cho $H^1 \cong H^2 \cong \mathbb{Z}/\gcd(m, n)$.
:::

::: algorithm alg:chcx-total (Phức toàn phần của các ma trận)
Đầu vào: một phức kép bị chặn các nhóm tự do, với các ma trận của $d_I$ và $d_{II}$. Đầu ra: các ma trận của $D$.

1. Với mỗi $n$, liệt kê các cặp $(p, q)$ với $p + q = n$, theo thứ tự của $p$. Cho mỗi cặp một khối có cỡ của $C^{p,q}$.
2. Với mỗi $(p, q)$, đặt ma trận của $d_I$ vào khối từ $(p, q)$ đến $(p + 1, q)$.
3. Đặt $(-1)^p$ lần ma trận của $d_{II}$ vào khối từ $(p, q)$ đến $(p, q + 1)$.
:::

```go file=examples/A10/chcx/total.go region=total
for _, s := range at[n] { // the blocks (p, q) with p + q = n
    if t, ok := offset[[2]int{s.p + 1, s.q}]; ok {
        put(d, t, s.offset, 1, c.DI(s.p, s.q))
    }
    if t, ok := offset[[2]int{s.p, s.q + 1}]; ok {
        put(d, t, s.offset, sign(s.p), c.DII(s.p, s.q))
    }
}
```

Các bài kiểm thử của gói dựng $1000$ tích tensor ngẫu nhiên và kiểm tra $D^2 = 0$ trong mỗi tích.

## Các hàng khớp

Định lý sau đây gánh phần lớn các phép so sánh trong cuốn sách này. Nó nói rằng các hàng khớp là đủ, dù các cột là gì đi nữa.

::: theorem thm:chcx-acyclic-rows (Các hàng acyclic) {lean="none: phát biểu dùng tính acyclic của phức toàn phần của một phức kép có các hàng acyclic, mà Mathlib không có"}
Cho $C$ là một phức kép trong một phạm trù abel, và giả sử có $p_0$ và $q_0$ sao cho $C^{p,q} = 0$ với $p < p_0$ và với $q < q_0$. Nếu mọi hàng $C^{\bullet, q}$ là khớp, thì $\operatorname{Tot}(C)$ là acyclic. Điều tương tự đúng nếu mọi cột $C^{p, \bullet}$ là khớp.
:::

::: proof
@fig:chcx-staircase cho thấy các bước. Cho $x\colon X \to \operatorname{Tot}(C)^n$ thỏa $Dx = 0$. Viết $x^p$ cho thành phần của nó trong $C^{p, n-p}$. Thành phần của $Dx$ trong $C^{p+1, n-p}$ là
$$ d_I x^p + (-1)^{p+1} d_{II} x^{p+1} = 0 . $$ {#eq:chcx-staircase}
Chỉ các $p$ với $p_0 \leq p \leq n - q_0$ xuất hiện. Cho $P$ là số $p$ lớn nhất với $x^p \neq 0$. Theo @eq:chcx-staircase, $d_I x^P = 0$. Hàng này khớp, nên sau một phủ $x^P = d_I y$ với $y$ đi vào $C^{P-1, n-P}$. Khi đó $x - Dy$ lại bị $D$ triệt tiêu, và các thành phần của nó là $0$ với $p \geq P$, vì $Dy$ có các thành phần $d_I y$ và $\pm d_{II} y$ trong các cột $P$ và $P - 1$. Ta lặp lại bước này. Cột lớn nhất giảm dần, và sau hữu hạn bước không còn thành phần nào. Vậy sau một phủ, $x$ là $D$ của một tổng các $y$. Theo @prop:chcx-exact-covers, $\operatorname{Tot}(C)$ là khớp.

Với các cột, đổi chỗ $p$ và $q$. Vi phân toàn phần mới là $d_{II} + (-1)^q d_I$ trên $C^{p,q}$, và $(-1)^{pq}$ trên $C^{p,q}$ là một đẳng cấu từ phức toàn phần cũ đến phức toàn phần mới.
:::

::: figure fig:chcx-staircase {fig=a10-chcx-staircase width=0.95}
Cầu thang trong chứng minh, với $p_0 = q_0 = 0$ và $n = 3$. Đối chu trình $x$ có một thành phần tại mỗi điểm của đường chéo. Phép săn bắt đầu ở góc dưới bên phải, nơi $d_I x^3 = 0$. Mỗi $y$ xóa thành phần cuối và thay đổi thành phần ngay trước nó.
:::

Trong cột đầu tiên, tính khớp của một hàng nói rằng $d_I$ là đơn cấu, và ở đó thành phần cuối tự nó bằng $0$. Giả thiết về các số không là cần thiết, vì cầu thang phải kết thúc (@exr:chcx-two-totals).

Ta biến định lý này thành một phép so sánh. Để làm vậy, ta đặt một cấu xạ phức vào một phức duy nhất, phức này khớp khi cấu xạ là một tựa đẳng cấu.

::: lemma lem:chcx-row-cone (Một cấu xạ như một phức) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $f\colon A \to B$ là một cấu xạ phức trong một phạm trù abel. Cho $E^i = A^{i+1} \oplus B^i$ với $d(a, b) = (-da, fa + db)$. Khi đó $E$ là một phức, và $E$ là acyclic đúng khi $f$ là một tựa đẳng cấu.
:::

::: proof
Ta viết $a$ và $b$ cho các cấu xạ từ một vật $X$. Trước hết, $d^2(a, b) = (d^2a, -fda + dfa + d^2b) = 0$.

Cho $E$ là acyclic. Nếu $a$ là một đối chu trình của $A$ và $fa = db$ sau một phủ, thì $d(a, -b) = 0$, nên sau một phủ $(a, -b) = d(a', b')$, và $a = d(-a')$. Vậy $H^i(f)$ là đơn cấu. Nếu $b$ là một đối chu trình của $B$, thì $d(0, b) = 0$, nên sau một phủ $(0, b) = (-da', fa' + db')$. Vậy $a'$ là một đối chu trình, và $b$ và $fa'$ có cùng lớp. Vậy $H^i(f)$ là toàn cấu.

Ngược lại, cho $f$ là một tựa đẳng cấu và $d(a, b) = 0$. Khi đó $da = 0$ và $fa = d(-b)$. Vì $H^{i+1}(f)$ là đơn cấu, $a = da'$ sau một phủ, và $(a, b) + d(a', 0) = (0, b_1)$ với $b_1 = b + fa'$ và $db_1 = 0$. Vì $H^i(f)$ là toàn cấu, $b_1 = fa'' + db''$ sau một phủ, với $da'' = 0$. Vậy $(0, b_1) = d(a'', b'')$, và $(a, b) = d(a'' - a', b'')$.
:::

Chương 2 nghiên cứu phức này dưới tên gọi nón của $f$.

::: corollary cor:chcx-rows-qis (Tựa đẳng cấu trên các hàng) {lean="none: chứng minh cần tính acyclic của phức toàn phần của một phức kép có các hàng acyclic, mà Mathlib không có"}
Cho $f\colon C \to C'$ là một cấu xạ giữa các phức kép thỏa giả thiết về các số không trong @thm:chcx-acyclic-rows. Nếu $f$ là một tựa đẳng cấu trên mỗi hàng, thì $\operatorname{Tot}(f)$ là một tựa đẳng cấu. Điều tương tự đúng cho các cột.
:::

::: proof
Cho $E^{p,q} = C^{p+1,q} \oplus C'^{p,q}$, với vi phân của @lem:chcx-row-cone trên mỗi hàng và $d_{II}$ trên cả hai hạng tử. Các hình vuông giao hoán, vì $f$ và $d_I$ giao hoán với $d_{II}$. Theo bổ đề, các hàng của $E$ là khớp, nên $\operatorname{Tot}(E)$ là acyclic. Trên $c \in C^{p+1,q}$, vi phân toàn phần của $E$ là
$$ (-d_I c + (-1)^p d_{II} c,\ fc) = (-Dc,\ fc) , $$
vì $D = d_I + (-1)^{p+1} d_{II}$ trên $C^{p+1,q}$. Vậy $\operatorname{Tot}(E)$ là phức của @lem:chcx-row-cone cho $\operatorname{Tot}(f)$, và $\operatorname{Tot}(f)$ là một tựa đẳng cấu. Với các cột, đổi chỗ $p$ và $q$.
:::

## Bảng các dấu {#sec:chcx-signs}

Bảng này tập hợp các quy ước của chương. Chúng đúng trong cả cuốn sách, và mỗi chương sau thêm các quy ước của mình.

| Đối tượng | Quy ước |
| --- | --- |
| Bậc | $d^i\colon C^i \to C^{i+1}$, và $C^i = C_{-i}$ với một phức xích |
| Phép dịch chuyển | $C[1]^i = C^{i+1}$ và $d_{C[1]} = -d_C$; một cấu xạ được dịch chuyển mà không có dấu |
| Đồng luân | $f - g = ds + sd$ với $s^i\colon A^i \to B^{i-1}$ |
| Phức Hom | $d(f) = d_B f - (-1)^n f d_A$ với $f$ bậc $n$, và $H^n = \operatorname{Hom}_{\mathsf{K}(\mathcal{A})}(A, B[n])$ |
| Tích tensor | $d(a \otimes b) = da \otimes b + (-1)^i a \otimes db$ với $a \in A^i$ |
| Phép dịch chuyển trong cả hai | không có dấu cho $\operatorname{Hom}^\bullet(A, B[1])$ và $A[1] \otimes B$; dấu $(-1)^n$ ở bậc $n$ cho $\operatorname{Hom}^\bullet(A[1], B)$, và $(-1)^i$ trên $A^i$ cho $A \otimes B[1]$ (@prop:chcx-shift-signs) |
| Phép liên hợp | không có dấu cho $f(a \otimes b)$; dấu $(-1)^{\lvert m \rvert \lvert y \rvert}$ ở dạng của A6 |
| Phức kép | các hình vuông giao hoán, và $D = d_I + (-1)^p d_{II}$ |
| Cấu xạ nối | $\delta x p = \pi w$ trong @eq:chcx-snake-rule, không có dấu |

Các cuốn sách khác có quy ước khác, nên hãy so sánh trước khi chép một công thức. A6 và G5 viết các phức xích với chỉ số dưới, và $H_i = H^{-i}$ dịch chúng sang quy ước này. Mathlib có cùng phép dịch chuyển, đồng luân, phức Hom và phức toàn phần như bảng này. Weibel [@weibel1994] đòi hỏi các hình vuông phản giao hoán trong một phức kép, và phép dịch chuyển của ông đi theo chiều ngược lại. Với các phức xích, quy tắc của ông là $C[p]_n = C_{n+p}$, và @eq:chcx-index biến nó thành $C[p]^n = C^{n-p}$. Vậy $C[1]$ của cuốn sách này là $C[-1]$ của ông.

::: check chk:chcx-double
1. Trong @ex:chcx-square, ánh xạ nào trong hai ánh xạ đi ra từ $C^{1,0}$ và $C^{0,1}$ nhận dấu?
2. Cho $C$ là một phức kép chỉ có hai hàng $q = 0$ và $q = 1$, cả hai đều khớp và bị chặn dưới. Vì sao $\operatorname{Tot}(C)$ là acyclic, và các số hạng của nó là gì?
3. Cho $C$ thỏa giả thiết về các số không, và cho $H$ là phức kép với $H^{p,q} = 0$ với $p \neq 0$ và $H^{0,q} = \ker(C^{0,q} \to C^{1,q})$. Giả sử $C^{p,q} = 0$ với $p < 0$ và các hàng khớp tại mỗi $p > 0$. Hãy so sánh $\operatorname{Tot}(H)$ và $\operatorname{Tot}(C)$.
:::
