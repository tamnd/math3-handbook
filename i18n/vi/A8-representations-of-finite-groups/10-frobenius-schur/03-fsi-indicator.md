---
title: "Chỉ số Frobenius-Schur"
source: content/A8-representations-of-finite-groups/10-frobenius-schur/03-fsi-indicator.md
source_hash: "174bcba3"
translator: agent
reviewed_by: ""
---

## Chỉ số

Mục 4.8 đã chỉ ra rằng bảng bỏ sót ánh xạ lũy thừa, tức ánh xạ gửi lớp của $g$ tới lớp của $g^2$ (@sec:ctab-limits). Số sau đây dùng bảng cùng với ánh xạ bình phương.

::: definition def:fsi-indicator (Chỉ số Frobenius-Schur)
Cho $\chi$ là một đặc trưng của $G$. Nó có **chỉ số Frobenius-Schur** là
$$ \nu(\chi) = \frac{1}{|G|}\sum_{g \in G}\chi(g^2). $$
:::

::: lean def:fsi-indicator
:::

Với các lớp $C_1, \dots, C_r$ và $g_t \in C_t$, ta có $\nu(\chi) = \frac{1}{|G|}\sum_t |C_t|\,\chi(g_t^2)$, và $\chi(g_t^2)$ là phần tử nằm ở cột của lớp chứa $g_t^2$.

::: theorem thm:fsi-indicator (Chỉ số cho biết kiểu) {lean="none: chứng minh cần các dạng song tuyến tính bất biến trên một biểu diễn bất khả quy và bổ đề Schur cho chúng, phần này dài và được để lại cho một lượt sau"}
Cho $\chi$ là một đặc trưng bất khả quy của $G$. Khi đó
$$ \nu(\chi) = \begin{cases} 1 & \text{nếu } \chi \text{ có kiểu thực,} \\ 0 & \text{nếu } \chi \text{ có kiểu phức,} \\ -1 & \text{nếu } \chi \text{ có kiểu quaternion.} \end{cases} $$
:::

::: proof
Cho $V$ có đặc trưng $\chi$, và cho $a$ và $b$ là số chiều của các không gian các dạng đối xứng bất biến và các dạng thay phiên bất biến trên $V$. Một dạng $B$ là một ánh xạ tuyến tính $\beta : V \otimes V \to \mathbb{C}$ với $\beta(u \otimes v) = B(u, v)$. Nó bất biến đúng khi $\beta$ là một ánh xạ đan xen tới biểu diễn tầm thường, với $g(u \otimes v) = gu \otimes gv$.

Dạng $B$ đối xứng đúng khi $\beta$ triệt tiêu trên các tensor $u \otimes v - v \otimes u$, vốn sinh ra $\mathrm{Alt}$. Theo A2, @prop:wedge-tensor-square, $V \otimes V = \mathrm{Sym} \oplus \mathrm{Alt}$, và cả hai phần đều là biểu diễn con, vì phép đổi chỗ giao hoán với $g$. Vậy các dạng đối xứng bất biến tương ứng với các ánh xạ đan xen $\mathrm{Sym} \to \mathbb{C}$. Vì $\mathrm{Sym} \cong S^2 V$, @prop:chor-hom-dim cho $a = \langle \chi_{S^2 V}, 1 \rangle$. Tương tự, $b = \langle \chi_{\Lambda^2 V}, 1 \rangle$. Theo @prop:chor-sym-alt,
$$ a - b = \frac{1}{|G|}\sum_{g \in G}\bigl(\chi_{S^2 V}(g) - \chi_{\Lambda^2 V}(g)\bigr) = \frac{1}{|G|}\sum_{g \in G}\chi(g^2) = \nu(\chi). $$
Theo @prop:fsi-form-type, cặp $(a, b)$ là $(0, 0)$, $(1, 0)$ hoặc $(0, 1)$. Theo @prop:fsi-self-dual nó là $(0, 0)$ đúng khi $\chi$ có kiểu phức. Theo @thm:fsi-real-realizable nó là $(1, 0)$ với kiểu thực và $(0, 1)$ với kiểu quaternion.
:::

@fig:fsi-types đặt ba trường hợp cạnh nhau. Một biểu diễn kiểu quaternion là một môđun trên $\mathbb{H}$, nên bậc của nó chẵn (@exr:fsi-quaternionic-even). Vậy một đặc trưng bất khả quy nhận giá trị thực có bậc lẻ thì có kiểu thực.

::: figure fig:fsi-types {fig=a8-fsi-types width=0.95}
Ba kiểu, với các ví dụ từ $D_4$, $C_3$ và $Q_8$. Thực: $\nu = 1$ và một dạng đối xứng. Phức: $\nu = 0$ và không có dạng nào. Quaternion: $\nu = -1$, một dạng thay phiên và một tác động của $\mathbb{H}$.
:::

## Thuật toán

Thuật toán của @sec:ctab-dixon cho bảng và ánh xạ bình phương, và khi đó $\nu$ là một tổng.

::: algorithm alg:fsi-indicator (Chỉ số Frobenius-Schur từ một bảng)
Đầu vào: các lớp $C_t$ cùng kích thước của chúng, lớp của $g_t^2$ với mỗi $t$, và một đặc trưng $\chi$. Đầu ra: $\nu(\chi)$.

1. Đặt $s = 0$.
2. Với mỗi lớp $C_t$, cộng $|C_t|$ lần giá trị của $\chi$ trên lớp của $g_t^2$ vào $s$.
3. Trả về $s / |G|$.
:::

```go file=examples/A8/indicator/indicator.go region=indicator
s := characters.Int(chi[0].M, 0)
for c, size := range cl.Size {
    s = s.Add(chi[cl.Square(c)].Scale(big.NewRat(int64(size), 1)))
}
s = s.Scale(big.NewRat(1, int64(len(cl.G.Elems))))
```

Các giá trị là các số chính xác của $\mathbb{Q}(\zeta_e)$, như trong @alg:ctab-dixon. Các phép kiểm thử kiểm tra rằng $\nu$ là một số nguyên với mỗi nhóm của cuốn sách, và rằng nó bằng $0$ đúng trên các hàng không thực.

## Năm bảng

Với $S_3$, các lớp của $1$, $(1\ 2)$ và $(1\ 2\ 3)$ có kích thước $1$, $3$, $2$, và các bình phương nằm trong các lớp của $1$, $1$ và $(1\ 2\ 3)$. Vậy
$$ \nu(\chi) = \tfrac{1}{6}\bigl(4\chi(1) + 2\chi((1\ 2\ 3))\bigr) , $$
và giá trị này bằng $1$ với cả ba đặc trưng bất khả quy. Với $D_4$, bình phương của $1$, $r^2$, $r$, $s$, $rs$ là $1$, $1$, $r^2$, $1$, $1$. Vậy $\nu(\chi) = \frac{1}{8}(6\chi(1) + 2\chi(r^2))$, và mọi đặc trưng bất khả quy của $D_4$ có $\nu = 1$. Với $Q_8$, bình phương của $1$, $-1$, $i$, $j$, $k$ là $1$, $1$, $-1$, $-1$, $-1$. Vậy $\nu(\chi) = \frac{1}{8}(2\chi(1) + 6\chi(-1))$. Giá trị này bằng $1$ với bốn đặc trưng tuyến tính và bằng $\frac{1}{8}(4 - 12) = -1$ với $\psi$.

Với $A_4$ (@sec:ctab-small), $(1\ 2)(3\ 4)$ có bình phương $1$, và $(1\ 2\ 3)$ có bình phương $(1\ 3\ 2)$. Vậy $\nu(\chi) = \frac{1}{12}(4\chi(1) + 4\chi((1\ 2\ 3)) + 4\chi((1\ 3\ 2)))$. Công thức này cho $1$, $0$, $0$, $1$ với các đặc trưng $1$, $\chi_2$, $\chi_3$ và $\psi$, vì $1 + \omega + \omega^2 = 0$. Với $A_5$, mọi đặc trưng bất khả quy có $\nu = 1$ (@exr:fsi-a5). @fig:fsi-indicator-tables cho thấy năm bảng cùng với cột $\nu$.

::: figure fig:fsi-indicator-tables {fig=a8-fsi-indicator-tables width=0.95}
Các bảng của $S_3$, $D_4$, $Q_8$, $A_4$ và $A_5$, với ánh xạ bình phương ở dưới các lớp và $\nu$ ở bên phải. Ở đây $\varphi = (1 + \sqrt 5)/2$ và $\varphi' = 1 - \varphi$.
:::

::: check chk:fsi-indicator
1. Hãy tính $\nu(1)$ cho đặc trưng tầm thường của một nhóm bất kỳ.
2. Hãy chứng tỏ rằng $\nu(\overline{\chi}) = \nu(\chi)$.
3. Với $\chi$ bất khả quy, hãy chứng tỏ rằng $\sum_g \chi(g^2)$ bằng $|G|$, $0$ hoặc $-|G|$.
:::
