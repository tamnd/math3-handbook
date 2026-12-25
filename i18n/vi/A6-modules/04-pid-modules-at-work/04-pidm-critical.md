---
title: Nhóm tới hạn của một đồ thị
source: content/A6-modules/04-pid-modules-at-work/04-pidm-critical.md
source_hash: "254071fd"
translator: agent
reviewed_by: ""
---

## Chip trên một đồ thị

Cho $G$ là một đồ thị liên thông với các đỉnh $1, \dots, n$, không có khuyên, và cho $L$ là [[graph-laplacian|ma trận Laplace]] của nó (@def:graph-laplacian): $L = D - A$, với các bậc trên đường chéo và $-1$ cho mỗi cạnh. Đặt một số chip lên mỗi đỉnh. Một vectơ $c \in \mathbb{Z}^n$ ghi lại các số chip này, và ta gọi nó là một cấu hình.

::: definition def:pidm-chip-firing (Bắn chip)
**Bắn** một đỉnh $v$ của $G$ là chuyển một chip từ $v$ đi dọc theo mỗi cạnh tại $v$: $v$ mất $\deg v$ chip, và mỗi đỉnh kề của $v$ nhận thêm một chip. Trên các cấu hình, việc bắn $v$ là ánh xạ $c \mapsto c - Le_v$. Một quá trình bắn lặp đi lặp lại được gọi là **bắn chip**.
:::

::: lean def:pidm-chip-firing
:::

Nếu đỉnh $v$ bắn $f_v$ lần, theo thứ tự bất kỳ, thì kết quả là $c - Lf$ với $f = (f_1, \dots, f_n)$, vì các bước chuyển cộng dồn lại. Tổng số chip được giữ nguyên, vì các cột của $L$ có tổng bằng $0$. @fig:pidm-chip-firing thực hiện năm lần bắn trên chu trình $C_5$.

::: figure fig:pidm-chip-firing {fig=a6-pidm-chip-firing width=0.95}
Bắn chip trên chu trình $C_5$ với các đỉnh $0, \dots, 4$, bắt đầu từ bốn chip trên đỉnh $0$. Đỉnh bắn được đánh dấu ở mỗi bước: các đỉnh $0$, $0$, $1$, $4$, $0$ lần lượt bắn, và các cấu hình là $(4, 0, 0, 0, 0)$, $(2, 1, 0, 0, 1)$, $(0, 2, 0, 0, 2)$, $(1, 0, 1, 0, 2)$, $(2, 0, 1, 1, 0)$ và $(0, 1, 1, 1, 1)$. Cấu hình cuối là $c - Lf$ với $f = (3, 1, 0, 0, 1)$, và không đỉnh nào có đủ chip để bắn.
:::

Vậy các cấu hình mà phép bắn đạt tới được từ $c$ đều nằm trong lớp kề $c + L\mathbb{Z}^n$. Phép bắn cũng có thể đi ngược lại, với $f$ âm, nếu ta cho phép số chip âm. Khi đó câu hỏi “những cấu hình nào tương đương với nhau?” là một câu hỏi về môđun $\mathbb{Z}^n / L\mathbb{Z}^n$.

## Nhóm tới hạn

Cố định một đỉnh $q$, và cho $L_q$ là ma trận $L$ sau khi xóa hàng và cột của $q$, tức là ma trận Laplace rút gọn.

::: definition def:pidm-critical-group (Nhóm tới hạn)
**Nhóm tới hạn** của $G$ là $K(G) = \mathbb{Z}^{n-1} / L_q\mathbb{Z}^{n-1}$.
:::

::: lean def:pidm-critical-group
:::

::: theorem thm:pidm-critical-order (Cấp của nhóm tới hạn) {lean="none: chứng minh cần định lý cây ma trận, mà Mathlib không có"}
Cho $G$ là một đồ thị liên thông với $n \geq 2$ đỉnh.

1. $\mathbb{Z}^n / L\mathbb{Z}^n \cong \mathbb{Z} \oplus \mathbb{Z}^{n-1}/L_q\mathbb{Z}^{n-1}$ với mỗi đỉnh $q$.
2. $L_q$ xác định dương, nên $\det L_q > 0$.
3. $K(G)$ hữu hạn có cấp $\det L_q$, và nó là môđun con xoắn của $\mathbb{Z}^n / L\mathbb{Z}^n$. Vậy nó không phụ thuộc vào $q$, sai khác đẳng cấu.
:::

::: proof
1. Cho $s: \mathbb{Z}^n \to \mathbb{Z}$ là ánh xạ cộng các tọa độ, và đặt $S_0 = \ker s$. Ánh xạ $s$ là toàn ánh, và $\mathbb{Z}^n = S_0 \oplus \mathbb{Z}e_q$. Mỗi cột của $L$ có tổng bằng $0$, nên $L\mathbb{Z}^n \subseteq S_0$ và $\mathbb{Z}^n / L\mathbb{Z}^n \cong S_0 / L\mathbb{Z}^n \oplus \mathbb{Z}$. Ánh xạ $\delta: S_0 \to \mathbb{Z}^{n-1}$ xóa tọa độ $q$ là một đẳng cấu, vì tọa độ đó bằng trừ tổng các tọa độ còn lại. Các hàng của $L$ cũng có tổng bằng $0$, nên cột $q$ của $L$ bằng trừ tổng các cột còn lại, và $L\mathbb{Z}^n$ được sinh bởi các cột $Le_v$ với $v \neq q$. Ánh xạ $\delta$ biến $Le_v$ thành cột $v$ của $L_q$. Vậy $\delta$ biến $L\mathbb{Z}^n$ lên $L_q\mathbb{Z}^{n-1}$, và $S_0 / L\mathbb{Z}^n \cong \mathbb{Z}^{n-1}/L_q\mathbb{Z}^{n-1}$.

2. Cho $x \in \mathbb{R}^{n-1}$, và cho $\hat{x} \in \mathbb{R}^n$ là $x$ với một số $0$ đặt vào vị trí $q$. Khi đó $x^{\mathsf T}L_qx = \hat{x}^{\mathsf T}L\hat{x} = \sum_{\text{cạnh } \{i, j\}} (\hat{x}_i - \hat{x}_j)^2 \geq 0$ theo @prop:laplacian-form. Nếu tổng bằng $0$, thì $\hat{x}$ không đổi dọc theo mỗi cạnh, nên nó là hằng trên đồ thị liên thông $G$, và $\hat{x} = 0$ vì $\hat{x}_q = 0$. Vậy $L_q$ xác định dương. Các trị riêng của nó đều dương, nên tích của chúng $\det L_q$ cũng dương.

3. Cho $PL_qQ = \operatorname{diag}(d_1, \dots, d_{n-1})$ là dạng chuẩn Smith. Khi đó $\det P \det Q = \pm 1$, nên $d_1 \cdots d_{n-1} = \pm\det L_q \neq 0$, và $K(G) \cong \bigoplus \mathbb{Z}/d_i$ theo @eq:pidm-presented, một nhóm có cấp $|d_1 \cdots d_{n-1}| = \det L_q$. Trong $\mathbb{Z} \oplus K(G)$, môđun con xoắn là $0 \oplus K(G)$. Một đẳng cấu môđun biến môđun con xoắn lên môđun con xoắn, nên theo phần 1, mỗi $K(G)$, ứng với mỗi $q$, đẳng cấu với môđun con xoắn của $\mathbb{Z}^n / L\mathbb{Z}^n$.
:::

Với hình vuông có một đường chéo của @ex:lap-square, có các cạnh $12$, $23$, $34$, $41$ và $13$, việc xóa đỉnh $4$ cho
$$ L_4 = \begin{pmatrix} 3 & -1 & -1 \\ -1 & 2 & -1 \\ -1 & -1 & 3 \end{pmatrix}, \qquad \det L_4 = 8 , $$
còn việc xóa đỉnh $2$ cho một ma trận khác, cũng có định thức $8$. Các phần tử $-1$ của $L_4$ là phần tử khả nghịch, nên $\Delta_1 = 1$, và $\Delta_2 = 1$ cũng vậy. Thật vậy, định thức con trên các hàng $1, 2$ và các cột $2, 3$ là $1 + 2 = 3$, và định thức con trên các hàng $1, 2$ và các cột $1, 2$ là $5$. Vậy $K(G) \cong \mathbb{Z}/8$. @exr:pidm-square-diagonal tìm ra kết quả này bằng các phép biến đổi.

::: algorithm alg:pidm-critical (Nhóm tới hạn của một đồ thị) {lean="none: chứng minh rằng phương pháp đúng dựa vào cấp của nhóm tới hạn, mà Lean chưa có"}
Đầu vào: một đồ thị liên thông $G$ trên các đỉnh $1, \dots, n$, cho bởi danh sách cạnh của nó. Đầu ra: các nhân tử bất biến $d_i > 1$ của $K(G)$ và cấp của nó.

1. dựng $L = D - A$ từ các cạnh, rồi xóa hàng và cột của đỉnh $n$
2. tính dạng chuẩn Smith của $L_n$ bằng @alg:snf-smith
3. trả về các phần tử đường chéo lớn hơn $1$, cùng tích của chúng
:::

Các bước 2 và 3 trong `examples/A6/pidwork`, ở đó `StructureOf` của gói `smith` trả về các nhân tử bất biến của một trình bày:

```go file=examples/A6/pidwork/pidwork.go region=critical
st := smith.StructureOf(g.Reduced(g.N - 1))
order := big.NewInt(1)
for _, d := range st.Invariant {
    order.Mul(order, d)
}
return st.Invariant, order
```

## Chu trình và đồ thị đầy đủ

::: proposition prop:pidm-cycle (Nhóm tới hạn của một chu trình) {lean="none: chứng minh cần dạng Smith của ma trận Laplace rút gọn của chu trình, một phép tính dài mà Lean chưa có"}
Với $n \geq 3$, $K(C_n) \cong \mathbb{Z}/n$.
:::

::: proof
Xóa đỉnh $n$ của chu trình $1, 2, \dots, n$. Ma trận $L_n$ là ma trận cỡ $(n-1) \times (n-1)$ có $2$ trên đường chéo, $-1$ ngay phía trên và ngay phía dưới đường chéo, và $0$ ở các vị trí khác, vì các đỉnh $1, \dots, n - 1$ tạo thành một đường đi. Xóa hàng đầu tiên và cột cuối cùng của nó. Phần còn lại là một ma trận tam giác trên có $-1$ trên đường chéo, nên nó có định thức $\pm 1$, và $\Delta_{n-2} = 1$. Vậy $d_1 = \dots = d_{n-2} = 1$. Khai triển theo hàng cuối cho thấy định thức $t_m$ của ma trận ba đường chéo cỡ $m$ này thỏa $t_m = 2t_{m-1} - t_{m-2}$, với $t_1 = 2$ và $t_2 = 3$, nên $t_m = m + 1$ và $\det L_n = n$. Do đó $d_{n-1} = n$ và $K(C_n) \cong \mathbb{Z}/n$.
:::

::: proposition prop:pidm-complete (Nhóm tới hạn của một đồ thị đầy đủ) {lean="none: chứng minh cần dạng Smith của ma trận Laplace rút gọn của đồ thị đầy đủ, một phép tính dài mà Lean chưa có"}
Với $n \geq 2$, $K(K_n) \cong (\mathbb{Z}/n)^{n-2}$.
:::

::: proof
Mỗi đỉnh của $K_n$ có bậc $n - 1$, nên $L_q = nI - J$, cỡ $n - 1$, trong đó $J$ là ma trận gồm toàn số một. Mỗi hàng của $L_q$ có tổng $(n - 1) - (n - 2) = 1$. Cộng mọi cột khác vào cột $1$. Khi đó cột $1$ gồm toàn số một, và hàng $1$ là $(1, -1, \dots, -1)$. Trừ hàng $1$ khỏi mỗi hàng $i$ khác: ở cột $i$ ta được $(n - 1) - (-1) = n$, ở cột $1$ ta được $0$, và ở các vị trí khác ta được $-1 - (-1) = 0$. Sau đó cộng cột $1$ vào mỗi cột khác để làm sạch hàng $1$. Kết quả là $\operatorname{diag}(1, n, \dots, n)$ với $n - 2$ phần tử $n$, và ma trận này có dạng chuẩn Smith.
:::

@fig:pidm-critical cho thấy $K_4$. Nhóm $(\mathbb{Z}/4)^2$ của nó có cấp $16$.

::: figure fig:pidm-critical {fig=a6-pidm-critical width=0.9}
Bên trái: đồ thị đầy đủ $K_4$, với đỉnh $4$ được chọn làm $q$. Ở giữa: ma trận Laplace rút gọn $L_4$ của nó, có $3$ trên đường chéo và $-1$ ở các vị trí khác, cùng dạng chuẩn Smith $\operatorname{diag}(1, 4, 4)$. Bên phải: nhóm tới hạn $\mathbb{Z}/4 \oplus \mathbb{Z}/4$ dưới dạng một bảng ô $4 \times 4$ gồm $16$ phần tử.
:::

## Cấu hình ổn định và cấu hình hồi quy

Nhóm $K(G)$ có một mô hình bằng chip. Giữ đỉnh $q$ làm đỉnh hút, một đỉnh không bao giờ bắn và chỉ thu gom chip. Một cấu hình $c \geq 0$ trên các đỉnh còn lại là ổn định khi $c_v < \deg v$ với mọi $v \neq q$, tức là không đỉnh nào khác $q$ có thể bắn. Để ổn định hóa $c$, ta bắn các đỉnh $v \neq q$ có $c_v \geq \deg v$ chừng nào vẫn còn những đỉnh như vậy.

::: proposition prop:pidm-stabilize (Phép ổn định hóa dừng lại) {lean="none: chứng minh rằng phép bắn chip dừng lại cần một lập luận thế năng trên đồ thị, một lập luận dài mà Lean chưa có"}
Cho $G$ liên thông. Từ mọi cấu hình $c \geq 0$, mọi quá trình bắn các đỉnh $v \neq q$ có $c_v \geq \deg v$ đều dừng lại sau hữu hạn lần bắn.
:::

::: proof
Giả sử có một quá trình kéo dài mãi mãi. Các đỉnh khác $q$ giữ nhiều nhất là tổng số chip ban đầu $N$, vì các chip đã đến $q$ thì nằm lại ở đó. Có một đỉnh $v$ bắn vô hạn lần. Khi đó mỗi đỉnh kề $w$ của $v$ nhận vô hạn chip. Nếu $w \neq q$, tại mọi thời điểm nó giữ nhiều nhất $N$ chip, nên nó cũng phải bắn vô hạn lần. Đi dọc theo một đường đi từ $v$ đến $q$, ta gặp một đỉnh kề của $q$ bắn vô hạn lần, và mỗi lần bắn gửi một chip đến $q$. Khi đó $q$ thu được nhiều hơn $N$ chip, điều này không thể xảy ra.
:::

Cấu hình ổn định mà một quá trình dừng lại không phụ thuộc vào thứ tự các lần bắn, và số lần bắn của mỗi đỉnh cũng vậy. Đây là tính chất abel của Dhar [@dhar1990], và ta không chứng minh nó ở đây.

::: definition def:pidm-recurrent (Cấu hình hồi quy) {lean="none: định nghĩa dựa vào sự kiện phép ổn định hóa dừng lại, mà Lean chưa có"}
Một cấu hình ổn định $c$ trên các đỉnh $v \neq q$ là *hồi quy* khi phép thử sau thành công: cộng vào mỗi $c_v$ số cạnh từ $v$ đến $q$, rồi ổn định hóa. Phép thử thành công khi mỗi đỉnh $v \neq q$ bắn đúng một lần.
:::

Đây là phép thử đốt cháy của Dhar. Tên gọi này đến từ một đám cháy bắt đầu tại $q$. Một đỉnh bốc cháy khi số chip của nó ít nhất bằng số cạnh của nó mà ngọn lửa chưa lan tới. Cấu hình $c$ là hồi quy khi ngọn lửa lan tới mọi đỉnh.

::: theorem thm:pidm-recurrent-group (Các cấu hình hồi quy) {lean="none: chứng minh dựa vào các cấu hình hồi quy và cấp của nhóm tới hạn, mà Lean chưa có"}
Cho $G$ liên thông, với một đỉnh hút $q$. Mỗi lớp kề của $L_q\mathbb{Z}^{n-1}$ trong $\mathbb{Z}^{n-1}$ chứa đúng một cấu hình hồi quy. Vậy số cấu hình hồi quy là $|K(G)| = \det L_q$.
:::

Ta không chứng minh định lý này; xem [@biggs1999] và @exr:pidm-sandpile. Trên chu trình $C_4$ với đỉnh hút $4$, một cấu hình ổn định đặt $0$ hoặc $1$ chip lên mỗi đỉnh $1, 2, 3$. Các cấu hình hồi quy là bốn cấu hình có nhiều nhất một đỉnh trống (@exr:pidm-cycle-four), phù hợp với $K(C_4) \cong \mathbb{Z}/4$. Trên $C_5$ với các đỉnh $0, \dots, 4$ và đỉnh hút $4$, cấu hình $(3, 0, 1, 0)$ trên các đỉnh $0, 1, 2, 3$ không ổn định; một lần bắn đỉnh $0$ biến nó thành $(1, 1, 1, 0)$, một cấu hình ổn định.

::: check chk:pidm-critical
1. Tìm ma trận Laplace rút gọn của đường đi có ba đỉnh, với $q$ là một đỉnh đầu mút, và tìm nhóm tới hạn của nó.
2. Trên $K_3$ với đỉnh hút $3$, liệt kê các cấu hình ổn định và các cấu hình hồi quy.
3. Chứng tỏ rằng việc bắn mỗi đỉnh của $G$ một lần, kể cả đỉnh $q$, giữ nguyên mọi cấu hình.
:::
