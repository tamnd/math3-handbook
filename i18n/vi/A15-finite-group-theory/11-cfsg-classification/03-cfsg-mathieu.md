---
title: "Các nhóm Mathieu"
source: content/A15-finite-group-theory/11-cfsg-classification/03-cfsg-mathieu.md
source_hash: "da343048"
translator: agent
reviewed_by: ""
---

Hai cách tráo của Mục 1.1 cho một nhóm 5-bắc cầu trên 12 điểm, và một máy tính đã tìm ra cấp của nó. Bây giờ ta dựng nhóm này và bốn nhóm khác bằng tay. Ta bắt đầu với một nhóm 2-bắc cầu và thêm lần lượt từng điểm. Mỗi điểm mới làm cho tính bắc cầu của nhóm tăng thêm một mức.

## Một điểm mới

Ta đã biết một bước như thế.

::: example ex:cfsg-projective-line (Từ đường thẳng đến đường thẳng xạ ảnh)
Cho $G$ là nhóm các ánh xạ $y \mapsto ay + b$ với $a \ne 0$ trên trường $\mathbb{F}_q$. Nó là 2-bắc cầu chính xác. Hãy thêm một điểm $\infty$ được $G$ giữ cố định. Cho $h$ là ánh xạ $y \mapsto 1/y$, nó đổi chỗ $0$ và $\infty$. Nó có ba tính chất.

- $h^2 = 1$.
- $h$ chuẩn hóa nhóm con ổn định của $0$ trong $G$, vì nó biến ánh xạ $y \mapsto ay$ thành $y \mapsto a^{-1}y$.
- Cho $g \in G$ là ánh xạ $y \mapsto 1 - y$. Khi đó $gh$ là ánh xạ $y \mapsto 1 - 1/y$, và $(gh)^3 = 1$.

Theo @prop:prim-pgl2, nhóm $\langle G, h \rangle$ là nhóm 3-bắc cầu chính xác $\mathrm{PGL}_2(q)$, và nhóm con ổn định của $\infty$ trong nó lại là $G$.
:::

Trong trường hợp tổng quát, ta bắt đầu với một nhóm hoán vị $G$ trên $X$ và một ký hiệu $\infty$ không thuộc $X$. Ta xem $G$ như một nhóm các hoán vị của $X \cup \{\infty\}$ giữ cố định $\infty$.

::: definition def:cfsg-transitive-extension (Mở rộng bắc cầu) {lean="none: không có trong Mathlib"}
Một **mở rộng bắc cầu** của $G$ là một nhóm hoán vị bắc cầu $G^{+}$ trên $X \cup \{\infty\}$ mà trong đó nhóm con ổn định của $\infty$ là $G$.
:::

Theo định lý quỹ đạo-nhóm con ổn định, $|G^{+}| = (|X| + 1)\,|G|$. Phần lớn các nhóm không có mở rộng bắc cầu nào, và @exr:cfsg-agl-no-extension có một ví dụ. Nếu ta thêm một hoán vị $h$ di chuyển $\infty$, thì nhóm $\langle G, h \rangle$ bắc cầu. Điều nguy hiểm là nó quá lớn, tức là ngoài các phần tử của $G$ còn có những phần tử khác giữ cố định $\infty$. Ba tính chất trong ví dụ loại trừ điều này.

::: lemma lem:cfsg-extension (Thêm một điểm) {lean="none: liên kết với MulAction.IsMultiplyPretransitive chưa được tạo"}
Cho $G$ là một nhóm hoán vị $k$-bắc cầu trên một tập hữu hạn $X$, với $k \ge 2$, và cho $\infty \notin X$. Cho $h$ là một hoán vị của $X \cup \{\infty\}$ với $h(\infty) = x \in X$. Giả sử rằng:

1. $h^2 \in G$;
2. $hG_xh^{-1} = G_x$;
3. có một $g \in G$ với $gx \ne x$ và $(gh)^3 \in G$.

Khi đó $G^{+} = \langle G, h \rangle$ là một mở rộng bắc cầu của $G$. Xét như một tập, $G^{+} = G \cup GhG$. Nhóm $G^{+}$ là $(k+1)$-bắc cầu trên $X \cup \{\infty\}$, và nó là $(k+1)$-bắc cầu chính xác nếu $G$ là $k$-bắc cầu chính xác.
:::

::: proof
Kế hoạch như sau. Ta chứng minh rằng tập $D = G \cup GhG$ đóng với phép nhân. Khi đó $D$ là cả nhóm, và ta có thể đọc ra những phần tử nào của $D$ giữ cố định $\infty$.

*Tập $D$ đóng nếu $hGh \subseteq D$.* Vì $GG = G$, ta có $GD = D = DG$. Do đó tích của hai phần tử của $D$ nằm trong $D$, có lẽ chỉ trừ khi cả hai đều thuộc $GhG$. Một tích như thế có dạng $b\,hah\,c$ với $a, b, c \in G$. Nó nằm trong $D$ nếu $hah$ nằm trong $D$.

*Hai loại phần tử của $G$.* Cho $a \in G$. Vì $k \ge 2$, nhóm $G_x$ bắc cầu trên $X \setminus \{x\}$ theo @lem:prim-one-point-more. Giả sử $ax \ne x$. Khi đó có một $b \in G_x$ với $b(gx) = ax$. Vậy $c = (bg)^{-1}a$ giữ cố định $x$, và $a = bgc$ với $b, c \in G_x$. Do đó mỗi phần tử của $G$ nằm trong $G_x$ hoặc trong $G_x\,g\,G_x$.

*Trường hợp thứ nhất: $a \in G_x$.* Khi đó $hah = (hah^{-1})h^2$. Nhân tử thứ nhất thuộc $G$ theo tính chất thứ hai, và $h^2$ thuộc $G$ theo tính chất thứ nhất. Vậy $hah \in G$.

*Trường hợp thứ hai: $a = bgc$ với $b, c \in G_x$.* Ta viết
$$
hah = (hbh^{-1})\,(hgh)\,(h^{-1}ch) .
$$ {#eq:cfsg-hah}
Tính chất thứ hai cho biết nhân tử đầu và nhân tử cuối nằm trong $G_x$. Với nhân tử ở giữa, ta dùng $d = (gh)^3 \in G$. Từ $gh\,gh\,gh = d$ ta được
$$
hgh = g^{-1}\,d\,h^{-1}g^{-1}, \qquad h^{-1} = h\,h^{-2} \in hG .
$$ {#eq:cfsg-braid}
Vậy $hgh \in GhG$, và $hah \in GhG \subseteq D$.

*Nhóm.* Bây giờ $D$ là một tập hữu hạn khác rỗng gồm các hoán vị và đóng với phép nhân. Vậy nó là một nhóm. Nó chứa $G$ và $h$, và nó nằm trong $\langle G, h \rangle$. Do đó $G^{+} = D$.

*Nhóm con ổn định của $\infty$.* Cho $u = ahb$ là một phần tử của $GhG$ với $a, b \in G$. Vì $b$ giữ cố định $\infty$, ta có $u(\infty) = a(h(\infty)) = ax \in X$. Vậy không phần tử nào của $GhG$ giữ cố định $\infty$, và nhóm con ổn định của $\infty$ trong $G^{+}$ đúng bằng $G$.

*Tính bắc cầu.* Nhóm $G$ bắc cầu trên $X$, và $h$ gửi $\infty$ tới một điểm của $X$. Vậy $G^{+}$ bắc cầu. Theo phần 1 của @lem:prim-one-point-more, với một điểm trong $Y$, nó là $(k+1)$-bắc cầu. Giả sử $G$ là $k$-bắc cầu chính xác, và cho $n = |X|$. Khi đó $|G| = n(n-1)\cdots(n-k+1)$, và $|G^{+}| = (n+1)|G|$. Vậy $G^{+}$ là $(k+1)$-bắc cầu chính xác theo phần 2 của cùng bổ đề đó.
:::

@fig:cfsg-extension cho thấy hai hoán vị $h$ và $g$ của các điểm và hai phần của $G^{+}$.

::: figure fig:cfsg-extension {fig=a15-cfsg-extension width=0.95}
Bổ đề về việc thêm một điểm. (a) Hoán vị $h$ đổi chỗ điểm mới $\infty$ với một điểm $x$, và $g$ di chuyển $x$ bên trong $X$. (b) Các phần tử của $G^{+}$, xếp theo ảnh của $\infty$. Những phần tử giữ cố định $\infty$ là các phần tử của $G$. Tất cả các hộp còn lại hợp thành lớp kép $GhG$, với một hộp $ahG$ cho mỗi điểm $ax$ của $X$. Mọi hộp có cùng cỡ $|G|$.
:::

Trong mọi bước dưới đây, $h$ đổi chỗ $\infty$ và $x$. Khi đó $gh$ gửi $\infty$ tới $gx$. Ta luôn tìm được $g$ sao cho $\infty$, $gx$ và $x$ tạo thành một chu trình độ dài 3 của $gh$, và $(gh)^3 = 1$.

## Từ chín điểm đến mười hai điểm

Cho $z$ là một phần tử của trường $\mathbb{F}_9$ với $z^2 = 1 - z$. Các lũy thừa của nó là
$$
z^0, \dots, z^7 = 1,\ z,\ 1 - z,\ -1 - z,\ -1,\ -z,\ z - 1,\ z + 1 .
$$ {#eq:cfsg-powers}
Vậy các phần tử khác không là các lũy thừa của $z$, và $z^4 = -1$. Các bình phương là các lũy thừa với số mũ chẵn. Ánh xạ $y \mapsto y^3$ bảo toàn tổng và tích. Đặt
$$
a(y) = z^2y, \qquad b(y) = z\,y^3 .
$$ {#eq:cfsg-quaternion}
Ta tính $a^2(y) = -y$, $b^2(y) = z(zy^3)^3 = z^4y^9 = -y$ và $ba(y) = z^7y^3 = a^{-1}b(y)$. Vậy $Q = \langle a, b \rangle$ là một [[quaternion-group|nhóm quaternion]] cấp 8. Nó gồm bốn ánh xạ $y \mapsto cy$ với $c$ là một bình phương khác không, và bốn ánh xạ $y \mapsto cy^3$ với $c$ không phải là một bình phương. Tám ánh xạ này gửi $1$ tới tám phần tử $c$ khác nhau. Vậy $Q$ chính quy trên các phần tử khác không.

Cho $M_9$ là nhóm các ánh xạ $y \mapsto q(y) + t$ với $q \in Q$ và $t \in \mathbb{F}_9$. Nó là nhóm thứ hai có 72 phần tử trong Mục 6.1. Nó bắc cầu trên chín điểm, và nhóm con ổn định $Q$ của $0$ chính quy trên các điểm còn lại. Vậy $M_9$ là 2-bắc cầu chính xác.

Ta thêm ba điểm $\infty_1, \infty_2, \infty_3$. Cho bước thứ hai, ta cần ánh xạ
$$
L(y) = z^2y + z\,y^3 .
$$ {#eq:cfsg-map-l}
Nó giữ cố định $0$ và bảo toàn tổng. Trên các lũy thừa của $z$, nó tác động như hoán vị $(1\ 2)(3\ 7)(5\ 6)$ của các số mũ, và nó giữ cố định $1$ và $-1$.

::: example ex:cfsg-small-chain (Mười, mười một và mười hai điểm)
Mỗi $h_i$ đổi chỗ hai điểm và tác động lên các điểm còn lại theo một công thức.

| bước | $h_i$ đổi chỗ | $h_i$ trên các điểm còn lại | nhóm mới |
| --- | --- | --- | --- |
| 1 | $0$ và $\infty_1$ | $y \mapsto 1/y$ | $M_{10} = \langle M_9, h_1 \rangle$ |
| 2 | $\infty_1$ và $\infty_2$ | $y \mapsto L(y)$ | $M_{11} = \langle M_{10}, h_2 \rangle$ |
| 3 | $\infty_2$ và $\infty_3$ | $y \mapsto y^3$, và $\infty_1$ được giữ cố định | $M_{12} = \langle M_{11}, h_3 \rangle$ |

Ta kiểm tra ba tính chất của @lem:cfsg-extension cho mỗi bước.

*Bước 1: $G = M_9$ và $x = 0$.* Vì $1/(1/y) = y$, ta có $h_1^2 = 1$. Liên hợp bởi $h_1$ của $y \mapsto cy$ là $y \mapsto c^{-1}y$, còn của $y \mapsto cy^3$ là $y \mapsto c^{-1}y^3$. Vì $c$ và $c^{-1}$ cùng là bình phương hoặc cùng không phải, $h_1$ chuẩn hóa $Q$. Cho $j = z^2$, nên $j^2 = -1$, và cho $g(y) = y + j$. Khi đó $gh_1$ gửi $\infty_1$ tới $j$, $j$ tới $j^{-1} + j = 0$, và $0$ tới $\infty_1$. Với mỗi $y$ khác, các ảnh là
$$
y \ \mapsto\ \frac{jy + 1}{y} \ \mapsto\ \frac{y}{jy + 1} + j = \frac{j}{jy + 1} \ \mapsto\ \frac{jy + 1}{j} + j = y .
$$ {#eq:cfsg-step-one}
Vậy $(gh_1)^3 = 1$.

*Bước 2: $G = M_{10}$ và $x = \infty_1$, nên $G_x = M_9$.* Quy tắc của $L$ trên các số mũ cho thấy $L^2 = 1$, nên $h_2^2 = 1$. Vì $L$ bảo toàn tổng, nó biến phép tịnh tiến theo $t$ thành phép tịnh tiến theo $L(t)$. Tiếp theo,
$$
La(y) = z^4y + z^7y^3 = z(z^2y + zy^3)^3 = bL(y) .
$$ {#eq:cfsg-lab}
Do đó $LaL^{-1} = b$ và $LbL^{-1} = a$, và $h_2$ chuẩn hóa $M_9$. Lấy $g = h_1$, phần tử này di chuyển $\infty_1$. Tích $h_1h_2$ gửi $\infty_2$ tới $0$, $0$ tới $\infty_1$, và $\infty_1$ tới $\infty_2$. Trên các số mũ, $h_1$ là $k \mapsto -k$ modulo 8. Vậy ở đó $h_1h_2$ là $(1\ 6\ 3)(2\ 7\ 5)$, và nó giữ cố định $0$ và $4$. Do đó $(h_1h_2)^3 = 1$.

*Bước 3: $G = M_{11}$ và $x = \infty_2$, nên $G_x = M_{10}$.* Vì $y^9 = y$, ta có $h_3^2 = 1$. Liên hợp bởi $h_3$ của phép tịnh tiến theo $t$ là phép tịnh tiến theo $t^3$. Các liên hợp của $a$ và $b$ là $y \mapsto z^6y$ và $y \mapsto z^3y^3$, và cả hai đều thuộc $Q$. Cuối cùng, $h_3$ giao hoán với $h_1$, vì $(1/y)^3 = 1/y^3$. Vậy $h_3$ chuẩn hóa $M_{10}$. Lấy $g = h_2$. Tích $h_2h_3$ gửi $\infty_3$ tới $\infty_1$, $\infty_1$ tới $\infty_2$, và $\infty_2$ tới $\infty_3$. Trên các số mũ, $h_3$ là $k \mapsto 3k$ modulo 8, và $h_2h_3$ là $(1\ 7\ 6)(2\ 5\ 3)$. Do đó $(h_2h_3)^3 = 1$.

Bổ đề cho một nhóm 3-bắc cầu chính xác $M_{10}$ cấp 720 trên mười điểm. Sau đó nó cho $M_{11}$ và $M_{12}$.
:::

Bạn có thể kiểm tra từng dòng của ví dụ này bằng bút chì. `TestExtensions` kiểm tra ba tính chất cho cả sáu bước của mục này. Các dòng sau dựng ba hoán vị. Bên trong `onNine` là quy tắc cho các số mũ, và `exchange` cho hai điểm đổi chỗ với nhau.

```go file=examples/A15/cfsg/mathieu.go region=small
    h1 := exchange(onNine(func(k int) int { return -k }), 0, Inf1)
    h2 := exchange(onNine(func(k int) int { return [8]int{0, 2, 1, 7, 4, 6, 5, 3}[k] }), Inf1, Inf2)
    h3 := exchange(onNine(func(k int) int { return 3 * k }), Inf2, Inf3)
```

## Từ 21 điểm đến 24 điểm

Dây chuyền thứ hai bắt đầu với một nhóm lớn hơn. Cho $\mathbb{F}_4 = \{0, 1, \alpha, \alpha^2\}$ với $\alpha^2 = \alpha + 1$. Ở đây $2 = 0$, nên dấu không quan trọng. Các đường thẳng qua gốc của $\mathbb{F}_4^3$ là các điểm $[u, v, w]$, và số của chúng là $(64 - 1)/3 = 21$. Nhóm $\mathrm{PSL}_3(4)$ tác động lên chúng. Nó là 2-bắc cầu theo @lem:pslq-points, và nó có 20160 phần tử theo @thm:pslq-orders. Cho $p = [1, 0, 0]$, và định nghĩa ba ánh xạ của 21 điểm:
$$
f_1 = [u^2 + vw,\ v^2,\ w^2], \qquad f_2 = [u^2,\ v^2,\ \alpha w^2], \qquad f_3 = [u^2,\ v^2,\ w^2] .
$$ {#eq:cfsg-plane-maps}
Cả ba đều xác định tốt, vì một nhân tử $\lambda$ của $(u, v, w)$ trở thành nhân tử $\lambda^2$. Cả ba đều giữ cố định $p$. Vì $u^4 = u$ và $\alpha^3 = 1$, bình phương của mỗi ánh xạ là $1$. Với $f_1$, đó là $(u^2 + vw)^2 + v^2w^2 = u^4 = u$.

::: example ex:cfsg-large-chain (Các bước đến 22, 23 và 24 điểm)
Lại cho $\infty_1, \infty_2, \infty_3$ là các điểm mới, và mỗi $h_i$ đổi chỗ hai điểm.

| bước | $h_i$ đổi chỗ | $h_i$ trên các điểm còn lại | nhóm mới |
| --- | --- | --- | --- |
| 1 | $p$ và $\infty_1$ | $f_1$ | $M_{22} = \langle \mathrm{PSL}_3(4), h_1 \rangle$ |
| 2 | $\infty_1$ và $\infty_2$ | $f_2$ | $M_{23} = \langle M_{22}, h_2 \rangle$ |
| 3 | $\infty_2$ và $\infty_3$ | $f_3$, và $\infty_1$ được giữ cố định | $M_{24} = \langle M_{23}, h_3 \rangle$ |

Trong mỗi bước, $h_i^2 = 1$, vì $f_i^2 = 1$. Với một ma trận $B$, cho $B^{(2)}$ là ma trận gồm các bình phương của các phần tử của nó. Phép lấy bình phương bảo toàn tổng và tích trong $\mathbb{F}_4$, nên $\det B^{(2)} = (\det B)^2$.

*Bước 1: $G = \mathrm{PSL}_3(4)$ và $x = p$.* Một phần tử của $G_p$ đến từ một ma trận
$$
A = \begin{pmatrix} a & r \\ 0 & B \end{pmatrix}, \qquad a \det B = 1 ,
$$ {#eq:cfsg-block}
với $r = (r_1, r_2)$ và một ma trận $B = (b_{ij})$ cỡ $2 \times 2$. Ta viết một điểm dưới dạng $[u, n]$ với $n = (v, w)$. Trước hết, $Af_1$ gửi nó tới $[a u^2 + a vw + r_1v^2 + r_2w^2,\ Bn^{(2)}]$, trong đó $n^{(2)} = (v^2, w^2)$. Bây giờ ta áp dụng $f_1$. Hai tọa độ cuối được bình phương và trở thành $B^{(2)}n$. Tọa độ thứ nhất trở thành bình phương của tọa độ thứ nhất cũ cộng với tích của hai phần tử của $Bn^{(2)}$:
$$
a^2u + a^2v^2w^2 + r_1^2v + r_2^2w + b_{11}b_{21}v + (b_{11}b_{22} + b_{12}b_{21})v^2w^2 + b_{12}b_{22}w .
$$ {#eq:cfsg-first-coordinate}
Biểu thức trong ngoặc là $\det B = a^{-1} = a^2$. Vậy hai số hạng với $v^2w^2$ triệt tiêu nhau, và kết quả là tuyến tính theo $u, v, w$. Ma trận của nó có các khối $a^2$ và $B^{(2)}$, nên định thức của nó là $a^2(\det B)^2 = 1$. Do đó $f_1Af_1$ thuộc $G_p$, và $h_1$ chuẩn hóa $G_p$.

Lấy $g = [v, u, w]$, với ma trận có định thức $-1 = 1$. Nó di chuyển $p$. Tích $gh_1$ gửi $\infty_1$ tới $[0, 1, 0]$, gửi điểm này tới $p$, và gửi $p$ tới $\infty_1$. Các điểm khác với $w = 0$ là $[1, v, 0]$ với $v \ne 0$, và $gf_1$ gửi chúng tới $[v^2, 1, 0] = [1, v, 0]$, vì $v^3 = 1$. Với các điểm $[u, v, 1]$, ta xét các cặp $(u, v)$:
$$
(u, v) \ \mapsto\ (v^2,\ u^2 + v) \ \mapsto\ (u + v^2,\ u^2) \ \mapsto\ (u, v) .
$$ {#eq:cfsg-pairs-cycle}
Vậy $(gh_1)^3 = 1$.

*Bước 2: $G = M_{22}$ và $x = \infty_1$, nên $G_x = \mathrm{PSL}_3(4)$.* Cho $D$ là ma trận chéo với các phần tử $1, 1, \alpha$. Khi đó $f_2Af_2 = DA^{(2)}D^{-1}$ có định thức $(\det A)^2 = 1$. Vậy $h_2$ chuẩn hóa $G_x$. Lấy $g = h_1$. Tích $h_1h_2$ gửi $\infty_2$ tới $p$, $p$ tới $\infty_1$, và $\infty_1$ tới $\infty_2$. Trên các điểm còn lại, nó là
$$
f_1f_2 = [u + \alpha v^2w^2,\ v,\ \alpha^2w] .
$$ {#eq:cfsg-f1f2}
Tích $v^2w^2$ nhận thêm nhân tử $\alpha^4 = \alpha$ trong mỗi lần áp dụng. Vậy ba lần áp dụng cộng $(\alpha + \alpha^2 + \alpha^3)v^2w^2 = 0$ vào $u$, và nhân $w$ với $\alpha^6 = 1$. Do đó $(h_1h_2)^3 = 1$.

*Bước 3: $G = M_{23}$ và $x = \infty_2$, nên $G_x = M_{22}$.* Liên hợp $f_3Af_3 = A^{(2)}$ có định thức 1, và $f_3f_1 = f_1f_3$. Vậy $h_3$ chuẩn hóa $\mathrm{PSL}_3(4)$ và giao hoán với $h_1$. Do đó nó chuẩn hóa $M_{22}$. Lấy $g = h_2$. Tích $h_2h_3$ gửi $\infty_3$ tới $\infty_1$, $\infty_1$ tới $\infty_2$, và $\infty_2$ tới $\infty_3$. Trên mặt phẳng, nó là $f_2f_3 = [u, v, \alpha w]$, có lập phương là $1$. Do đó $(h_2h_3)^3 = 1$.
:::

@fig:cfsg-mathieu đặt sáu bước cạnh nhau.

::: figure fig:cfsg-mathieu {fig=a15-cfsg-mathieu width=0.95}
Hai dây chuyền. Mỗi hộp ghi một nhóm, số điểm của nó và cấp của nó. Mỗi mũi tên thêm một điểm, và số ở mũi tên là số điểm mới. Cấp cũng được nhân với chính số này. Các nhóm đơn được tô nền. Các nhóm $M_9$ và $M_{10}$ không phải là nhóm đơn.
:::

## Năm nhóm này là nhóm đơn

Các nhóm $M_{11}$, $M_{12}$, $M_{22}$, $M_{23}$ và $M_{24}$ là các **nhóm Mathieu**.

::: theorem thm:cfsg-mathieu (Các nhóm Mathieu) {lean="none: các nhóm này không có trong Mathlib"}
Các nhóm Mathieu có cấp, tính bắc cầu và nhóm con ổn định của một điểm như trong bảng này, và cả năm đều là nhóm đơn.

| nhóm | số điểm | cấp | tính bắc cầu | nhóm con ổn định của một điểm |
| --- | --- | --- | --- | --- |
| $M_{11}$ | 11 | 7920 | 4-bắc cầu chính xác | $M_{10}$, có cấp 720 |
| $M_{12}$ | 12 | 95040 | 5-bắc cầu chính xác | $M_{11}$ |
| $M_{22}$ | 22 | 443520 | 3-bắc cầu | $\mathrm{PSL}_3(4)$ |
| $M_{23}$ | 23 | 10200960 | 4-bắc cầu | $M_{22}$ |
| $M_{24}$ | 24 | 244823040 | 5-bắc cầu | $M_{23}$ |

Trong $M_{11}$, nhóm con ổn định của hai điểm là $M_9$, một tích nửa trực tiếp của $(\mathbb{Z}/3)^2$ với một nhóm quaternion cấp 8.
:::

::: proof
Kế hoạch có hai phần. Bảng suy ra từ hai dây chuyền. Để chứng minh tính đơn, ta dựa vào một nhóm con ổn định đơn trong bốn trường hợp, còn với $M_{11}$ ta đếm các phần tử cấp 11.

*Bảng.* @ex:cfsg-small-chain và @ex:cfsg-large-chain kiểm tra các giả thiết của @lem:cfsg-extension cho cả sáu bước. Dây chuyền thứ nhất bắt đầu với một nhóm 2-bắc cầu chính xác cấp 72. Vậy các cấp là $72 \cdot 10 = 720$, rồi $720 \cdot 11 = 7920$ và $7920 \cdot 12 = 95040$. Dây chuyền thứ hai bắt đầu với một nhóm 2-bắc cầu cấp 20160. Vậy các cấp là $20160 \cdot 22 = 443520$, rồi $443520 \cdot 23 = 10200960$ và $10200960 \cdot 24 = 244823040$. Tính bắc cầu và các nhóm con ổn định cũng do bổ đề cho. Trong $M_{10}$, nhóm con ổn định của một điểm là $M_9$, trong đó các phép tịnh tiến tạo thành một nhóm con chuẩn tắc $(\mathbb{Z}/3)^2$ với phần bù $Q$.

*Nhóm $M_{11}$.* Cho $G = M_{11}$, và cho $N \ne 1$ là một nhóm con chuẩn tắc. Nhóm $G$ là 2-bắc cầu, nên nó nguyên thủy (@prop:prim-two-transitive), và $N$ bắc cầu trên 11 điểm (@thm:prim-normal-transitive). Do đó 11 chia hết $|N|$. Cho $P$ là một 11-nhóm con Sylow của $N$. Vì $7920 = 11 \cdot 720$ và 11 không chia hết 720, $P$ có cấp 11, và nó cũng là một nhóm con Sylow của $G$.

Một phần tử sinh của $P$ là một chu trình độ dài 11. Vậy $P$ bắc cầu, và tâm hóa tử của nó trong $\operatorname{Sym}(11)$ là nửa chính quy theo @thm:prim-centralizer. Một nhóm nửa chính quy trên 11 điểm có nhiều nhất 11 phần tử, nên $C_G(P) = P$. Do đó $N_G(P)/P$ đẳng cấu với một nhóm con của $\operatorname{Aut}(P)$, và nhóm này là cyclic cấp 10. Vậy $|N_G(P)| = 11d$ với một ước $d$ của 10. Số các 11-nhóm con Sylow của $G$ là $720/d$, và nó $\equiv 1$ modulo 11 (@thm:syl-third). Vì $720 = 65 \cdot 11 + 5$, điều này nghĩa là $d \equiv 5$ modulo 11. Vậy $d = 5$ và $|N_G(P)| = 55$.

Theo lập luận Frattini (@prop:syl-frattini), $G = N\,N_G(P)$. Vậy $|G : N| = |N_G(P) : N_G(P) \cap N|$. Vì $P \subseteq N$, chỉ số này chia hết $55/11 = 5$. Giả sử nó bằng 5. Khi đó $|N| = 1584$ và $N_N(P) = P$. Vậy số các 11-nhóm con Sylow của $N$ là $1584/11 = 144$. Hai nhóm khác nhau trong số đó chỉ có giao là 1, nên $N$ có $144 \cdot 10 = 1440$ phần tử cấp 11. Còn lại 144 phần tử khác. Cho $y$ là một trong 11 điểm. Nhóm con ổn định $N_y$ có $1584/11 = 144$ phần tử, và không phần tử nào trong đó có cấp 11, vì một chu trình độ dài 11 không giữ cố định điểm nào. Do đó $N_y$ là tập gồm 144 phần tử khác ấy. Điều này đúng với mỗi điểm $y$. Vậy một phần tử của $N_y$ giữ cố định mọi điểm, và $N_y = 1$, một mâu thuẫn. Do đó $|G : N| = 1$, và $M_{11}$ là nhóm đơn.

*Bốn nhóm còn lại.* Cho $G$ là một trong các nhóm $M_{12}$, $M_{22}$, $M_{23}$ và $M_{24}$. Nó là 2-bắc cầu, nên nó nguyên thủy. Giả sử $G$ có một nhóm con chuẩn tắc chính quy $R$. Theo phần 1 của @thm:prim-regular-normal, số điểm $|R|$ là một lũy thừa của một số nguyên tố. Với 12, 22 và 24, điều này sai. Với 23, ta dùng phần 3: $M_{23}$ là 4-bắc cầu, nên số điểm sẽ là 4. Do đó không có nhóm con chuẩn tắc chính quy nào. Theo @prop:prim-simple-stabilizer, nhóm $G$ là nhóm đơn nếu nhóm con ổn định của một điểm là nhóm đơn. Với $M_{12}$, nhóm con ổn định là $M_{11}$, và nó là nhóm đơn theo phần thứ nhất. Với $M_{22}$, đó là $\mathrm{PSL}_3(4)$, nhóm này là nhóm đơn theo @thm:pslq-simple. Với $M_{23}$ và $M_{24}$, đó là nhóm ngay trước.
:::

::: example ex:cfsg-orbit-lengths (Các cấp dưới dạng tích)
Hãy cố định lần lượt từng điểm, và nhân độ dài của các quỹ đạo với nhau (@prop:alt-chain-order). Với dây chuyền thứ nhất, ta được $7920 = 11 \cdot 10 \cdot 9 \cdot 8$ và $95040 = 12 \cdot 7920$, và khi đó chỉ còn lại phép đồng nhất. Với dây chuyền thứ hai, sau khi các điểm mới được cố định thì còn lại mặt phẳng. Tiếp theo, ta cố định hai điểm của mặt phẳng, với các quỹ đạo có độ dài 21 và 20. Phần còn lại có $20160/420 = 48$ phần tử. Nó bắc cầu trên 16 điểm nằm ngoài đường thẳng qua hai điểm ấy. Sau khi cố định một trong 16 điểm này, còn lại một nhóm cấp 3. Nó di chuyển ba điểm còn lại của đường thẳng theo một chu trình. Vậy ta được
$$
443520 = 22 \cdot 21 \cdot 20 \cdot 16 \cdot 3, \quad 10200960 = 23 \cdot 443520, \quad 244823040 = 24 \cdot 23 \cdot 443520 .
$$ {#eq:cfsg-orders-large}
Vậy một phần tử của $M_{24}$ được xác định bởi các ảnh của bảy điểm thích hợp.
:::

Nhóm $M_{10}$ không phải là nhóm đơn. Các ánh xạ $y \mapsto (ay + b)/(cy + d)$ có định thức $ad - bc$ là một bình phương tạo thành một nhóm con $\mathrm{PSL}_2(9)$ có chỉ số 2 trong nó. Nhóm con này chứa các phép tịnh tiến, chứa $a$, và chứa $h_1$ với định thức $-1 = z^4$ là một bình phương. Còn lại 360 phần tử, và chúng có các cấp 4 và 8. Vậy $M_{10}$ là nhóm $A_6{\cdot}2$ của @ex:cfsg-atlas.

## Trở lại với các cách tráo

::: example ex:cfsg-shuffles (Hai cách tráo sinh ra $M_{12}$)
Hãy đặt tên mới cho các lá bài của Mục 1.1. Các lá $0, 1, \dots, 11$ nhận các tên
$$
\infty_3,\ 0,\ z^6,\ z^5,\ z,\ \infty_1,\ 1,\ z^3,\ \infty_2,\ z^4,\ z^7,\ z^2
$$ {#eq:cfsg-card-names}
theo thứ tự này. Khi đó cả hai cách tráo $r$ và $s$ đều là phần tử của nhóm $M_{12}$ của ta. Một chương trình đã tìm ra các tên ấy, và `TestShuffles` kiểm tra rằng cả hai hoán vị nằm trong nhóm. Hai cách tráo sinh ra một nhóm cấp 95040, như Mục 1.1 đã cho thấy. Vậy chúng sinh ra $M_{12}$.
:::

Mathieu tìm ra các nhóm này khi ông tìm các hàm của nhiều chữ cái chỉ nhận ít giá trị khi hoán vị các chữ cái. Năm 1861, ông dựng nhóm trên 12 chữ cái và thông báo về một nhóm trên 24 chữ cái. Phép dựng nhóm lớn hơn đến sau đó, vào năm 1873 [@mathieu1861; @mathieu1873; @hiss2003]. Cách làm của ta, thêm từng điểm một, bắt nguồn từ Witt [@witt1938a], và Chương 9 trong cuốn sách của Rotman cũng đi theo cách này [@rotman1995].

Các nhóm này cũng bảo toàn những cấu hình. Trong một tập gồm 24 người, ta có thể lập 759 câu lạc bộ, mỗi câu lạc bộ 8 thành viên, sao cho năm người khác nhau bất kỳ cùng ở trong đúng một câu lạc bộ. Nhóm gồm mọi hoán vị của những người này gửi câu lạc bộ tới câu lạc bộ là $M_{24}$ [@hiss2003]. Với $M_{12}$ có 132 khối, mỗi khối sáu điểm, và @exr:cfsg-blocks tìm ra chúng. Những hệ như thế thuộc về tập sách về tổ hợp.

::: check chk:cfsg-mathieu
1. Chứng minh của @lem:cfsg-extension dùng việc $G$ là 2-bắc cầu ở chỗ nào?
2. Có bao nhiêu phần tử của $M_{12}$ giữ cố định hai điểm khác nhau cho trước?
3. Vì sao lập luận cho $M_{23}$ không chứng minh được luôn rằng $M_{11}$ là nhóm đơn?
:::
