---
title: "Biểu diễn cảm sinh"
source: content/A8-representations-of-finite-groups/05-induction-reciprocity/02-indr-induced.md
source_hash: "772762ed"
translator: agent
reviewed_by: ""
---

Cho $\sigma: H \to \mathrm{GL}(W)$ là một biểu diễn của $H$. A6, @def:hadj-induced-module, đã dựng môđun cảm sinh $\operatorname{Ind}_H^G W = \mathbb{C}[G] \otimes_{\mathbb{C}[H]} W$. Mục này viết các ma trận của nó, rồi tìm đặc trưng của nó mà hoàn toàn không cần ma trận.

## Ma trận khối

Chọn các phần tử đại diện $g_1, \dots, g_t$ của các lớp kề trái của $H$, sao cho $G = g_1H \cup \dots \cup g_tH$ và $t = [G : H]$. A6 đã chỉ ra rằng
$$ \operatorname{Ind}_H^G W = \bigoplus_{i=1}^t g_i \otimes W, \qquad \dim \operatorname{Ind}_H^G W = [G : H]\dim W. $$
Với $g \in G$ và mỗi $i$, viết $gg_i = g_jh$ với $h \in H$. Khi đó $g(g_i \otimes w) = g_j \otimes \sigma(h)w$. Vậy $g$ biến bản sao $g_i \otimes W$ thành bản sao $g_j \otimes W$, và tác động ở đó bằng $\sigma(h)$.

Chọn một cơ sở của $W$, và dùng các bản sao của nó trong $t$ hạng tử. Khi đó ma trận $\rho(g)$ của $g$ trên $\operatorname{Ind}W$ là một bảng khối cỡ $t \times t$, mỗi khối có cỡ $\dim W$. Gọi $\sigma^{\circ}$ là hàm trên $G$ bằng $\sigma$ trên $H$ và bằng ma trận không ngoài $H$. Phần tử $g_j^{-1}gg_i$ nằm trong $H$ đúng khi $gg_iH = g_jH$. Vậy khối ở hàng $j$ và cột $i$ là
$$ \rho(g)_{ji} = \sigma^{\circ}(g_j^{-1}gg_i). $$
Mỗi cột khối có đúng một khối khác không, và mỗi hàng khối cũng vậy. Nếu $\dim W = 1$, thì $\rho(g)$ là một ma trận hoán vị trong đó các hệ số $1$ được thay bằng các giá trị của $\sigma$.

## Từ $C_3$ lên $S_3$

Cho $H = C_3 = \langle r \rangle$ trong $S_3$, với $r = (1\ 2\ 3)$, và cho $W$ là đường thẳng với $\sigma(r) = \omega$, tức là đặc trưng $\lambda$ của Mục 5.1. Lấy $g_1 = 1$ và $g_2 = s = (1\ 2)$. Vì $s^{-1}rs = r^2$, phần tử $r$ biến $g_1$ thành $g_1 \cdot r$ và biến $s$ thành $s \cdot r^2$. Phần tử $s$ đổi chỗ hai lớp kề. Vậy
$$ \rho(r) = \begin{pmatrix} \omega & 0 \\ 0 & \omega^2 \end{pmatrix}, \qquad \rho(s) = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}. $$
@fig:indr-blocks cho thấy sáu ma trận. Các vết của chúng là $2$ tại $1$, $-1$ tại $r$ và $r^2$, và $0$ tại ba phép phản xạ. Đây là đặc trưng $\chi = 2, 0, -1$ của mặt phẳng. Vậy biểu diễn cảm sinh $\operatorname{Ind}_{C_3}^{S_3}\lambda$ chính là mặt phẳng của tam giác, và nó bất khả quy.

::: figure fig:indr-blocks {fig=a8-indr-blocks width=0.95}
Sáu ma trận của $\operatorname{Ind}_{C_3}^{S_3}\lambda$, với $\lambda(r) = \omega$, trong cơ sở $1 \otimes 1$, $s \otimes 1$. Các phép quay cho ma trận chéo và các phép phản xạ cho ma trận có đường chéo bằng không. Các hệ số được tô màu là các khối chéo khác không, và số dưới mỗi ma trận là vết của nó.
:::

## Đặc trưng của một biểu diễn cảm sinh

Trong vết của $\rho(g)$, chỉ các khối chéo được tính. Khối ở hàng $i$ và cột $i$ là $\sigma^{\circ}(g_i^{-1}gg_i)$. Gọi $\psi$ là đặc trưng của $W$, và gọi $\psi^{\circ}$ là hàm bằng $\psi$ trên $H$ và bằng $0$ ngoài $H$. Khi đó
$$ \chi_{\operatorname{Ind}W}(g) = \sum_{i=1}^t \psi^{\circ}(g_i^{-1}gg_i). $$
Nếu ta thay $g_i$ bằng $g_ih$ với $h \in H$, thì số hạng không đổi, vì $\psi^{\circ}(h^{-1}yh) = \psi^{\circ}(y)$ với mọi $y \in G$. Vậy ta có thể lấy tổng trên toàn bộ $G$ rồi chia cho $|H|$. Kết quả có nghĩa với mọi hàm lớp trên $H$.

::: definition def:indr-induced-character (Hàm lớp cảm sinh)
Cho $\psi$ là một hàm lớp trên $H$, và cho $\psi^{\circ}$ là hàm trên $G$ bằng $\psi$ trên $H$ và bằng $0$ ngoài $H$. Hàm lớp cảm sinh là
$$ \operatorname{Ind}_H^G \psi(g) = \frac{1}{|H|}\sum_{x \in G}\psi^{\circ}(x^{-1}gx). $$
Nếu $\psi$ là một đặc trưng của $H$, thì $\operatorname{Ind}_H^G\psi$ được gọi là **đặc trưng cảm sinh**.
:::

::: lean def:indr-induced-character
:::

::: theorem thm:indr-induced-character (Đặc trưng của một biểu diễn cảm sinh) {lean="none: Mathlib có biểu diễn cảm sinh nhưng chưa có công thức cho đặc trưng của chúng, và chứng minh được để lại cho một lượt sau"}
Cho $W$ là một biểu diễn của $H$ với đặc trưng $\psi$.

1. Biểu diễn $\operatorname{Ind}_H^G W$ có đặc trưng $\operatorname{Ind}_H^G \psi$.
2. Với mọi hàm lớp $\psi$ trên $H$, $\operatorname{Ind}_H^G \psi$ là một hàm lớp trên $G$, và $\operatorname{Ind}_H^G$ là tuyến tính.
3. Gọi $C$ là lớp của $g$ trong $G$. Khi đó
$$ \operatorname{Ind}_H^G \psi(g) = \frac{|G|}{|H|\,|C|}\sum_{h \in C \cap H}\psi(h). $$
Đặc biệt, $\operatorname{Ind}\psi(1) = [G : H]\psi(1)$, và $\operatorname{Ind}\psi(g) = 0$ khi không có liên hợp nào của $g$ nằm trong $H$.
:::

::: proof
Phần 1 là phép tính ở trên. Với phần 2, cho $y \in G$. Phép thế $x \mapsto yx$ là một song ánh của $G$, nên
$$ \operatorname{Ind}\psi(ygy^{-1}) = \frac{1}{|H|}\sum_{x \in G}\psi^{\circ}(x^{-1}ygy^{-1}x) = \frac{1}{|H|}\sum_{x \in G}\psi^{\circ}((y^{-1}x)^{-1}g(y^{-1}x)) = \operatorname{Ind}\psi(g). $$
Tính tuyến tính suy ra từ công thức, vì $\psi \mapsto \psi^{\circ}$ là tuyến tính.

Với phần 3, $G$ tác động lên $C$ bằng phép liên hợp, và nhóm con ổn định của $g$ là tâm hóa tử $C_G(g)$ của nó. Theo định lý quỹ đạo và nhóm con ổn định (A3, @thm:act-orbit-stabilizer), $|C_G(g)| = |G|/|C|$. Ánh xạ $x \mapsto x^{-1}gx$ biến $G$ lên $C$, và nó nhận mỗi giá trị đúng $|C_G(g)|$ lần. Vậy
$$ \sum_{x \in G}\psi^{\circ}(x^{-1}gx) = \frac{|G|}{|C|}\sum_{c \in C}\psi^{\circ}(c) = \frac{|G|}{|C|}\sum_{h \in C \cap H}\psi(h). $$
Chia cho $|H|$. Tại $g = 1$, $C = \{1\}$ và công thức cho $|G|\psi(1)/|H|$.
:::

Công thức theo lớp cho lại ví dụ trên mà không cần ma trận. Tại $r$, lớp là $C = \{r, r^2\}$, và $C \cap H = C$. Vậy $\operatorname{Ind}\lambda(r) = \frac{6}{3 \cdot 2}(\omega + \omega^2) = -1$. Không phép phản xạ nào nằm trong $H$, nên $\operatorname{Ind}\lambda$ bằng $0$ tại các phép phản xạ.

Ví dụ thứ hai, cho $H = C_2 = \{1, s\}$ và cho $\varepsilon$ là đặc trưng không tầm thường của nó. Lớp của $s$ có ba phần tử, và chỉ $s$ nằm trong $H$. Vậy
$$ \operatorname{Ind}_{C_2}^{S_3}\varepsilon = 3, \ \tfrac{6}{2 \cdot 3}(-1), \ 0 = 3, -1, 0 = \operatorname{sgn} + \chi. $$
Ở đây đặc trưng cảm sinh là khả quy. Mục 5.3 chỉ ra cách dự đoán điều này.

## Tính một đặc trưng cảm sinh

Công thức theo lớp cần một lượt duyệt qua các phần tử của $G$, để tìm những phần tử nằm trong $H$. Gói `examples/A8/induce` dùng công thức này, với các lớp và các giá trị chính xác của gói `examples/A8/characters` của Chương 3.

::: algorithm alg:indr-induce (Đặc trưng cảm sinh)
Đầu vào: các lớp của $G$ cùng cỡ của chúng, một nhóm con $H$ cùng các lớp của nó, và một hàm lớp $\psi$ trên $H$. Đầu ra: $\operatorname{Ind}_H^G\psi$ trên các lớp của $G$.

1. Bắt đầu với giá trị $0$ tại mỗi lớp của $G$.
2. Với mỗi $x \in G$ nằm trong $H$, cộng $\psi(x)$ vào giá trị tại lớp của $x$ trong $G$.
3. Nhân giá trị tại mỗi lớp $C$ với $|G|/(|H|\,|C|)$, và trả về các giá trị.
:::

```go file=examples/A8/induce/induce.go region=induce
ind := make([]characters.Cyc, len(cl.Rep))
for c := range ind {
    ind[c] = characters.Int(psi[0].M, 0)
}
for x, j := range in {
    if j >= 0 {
        ind[cl.Of[x]] = ind[cl.Of[x]].Add(psi[clH.Of[j]])
    }
}
g, h := len(cl.G.Elems), len(clH.G.Elems)
for c := range ind {
    ind[c] = ind[c].Scale(big.NewRat(int64(g), int64(h*cl.Size[c])))
}
return ind
```

Ở đây `in[x]` là chỉ số trong $H$ của $x \in G$, hoặc $-1$ khi $x \notin H$. Chi phí là một lượt duyệt qua $G$. Các phép kiểm thử tính các đặc trưng cảm sinh từ $C_3$ lên $S_3$ và các đặc trưng của Mục 5.5.

## Cảm sinh theo từng bước

::: proposition prop:indr-transitivity (Cảm sinh theo từng bước) {lean="none: Mathlib có biểu diễn cảm sinh nhưng chưa có công thức cho đặc trưng của chúng, và chứng minh được để lại cho một lượt sau"}
Cho $K \le H \le G$, và cho $\varphi$ là một hàm lớp trên $K$. Khi đó $\operatorname{Ind}_H^G\operatorname{Ind}_K^H\varphi = \operatorname{Ind}_K^G\varphi$.
:::

::: proof
Đặt $\varphi' = \operatorname{Ind}_K^H\varphi$. Với $y \in G$,
$$ (\varphi')^{\circ}(y) = \frac{1}{|K|}\sum_{z \in H}\varphi^{\circ}(z^{-1}yz). $$
Với $y \in H$ đây là định nghĩa. Với $y \notin H$ cả hai vế đều bằng $0$, vì khi đó $z^{-1}yz \notin H$, và do đó $z^{-1}yz \notin K$. Vì vậy
$$ \operatorname{Ind}_H^G\varphi'(g) = \frac{1}{|H|\,|K|}\sum_{z \in H}\sum_{x \in G}\varphi^{\circ}((xz)^{-1}g(xz)). $$
Với mỗi $z$ cố định, $x \mapsto xz$ là một song ánh của $G$. Vậy tổng bên trong bằng $\sum_{y \in G}\varphi^{\circ}(y^{-1}gy)$ với mỗi giá trị trong $|H|$ giá trị của $z$, và kết quả là $\frac{1}{|K|}\sum_y \varphi^{\circ}(y^{-1}gy) = \operatorname{Ind}_K^G\varphi(g)$.
:::

Các môđun cũng khớp nhau: $\mathbb{C}[G] \otimes_{\mathbb{C}[H]}(\mathbb{C}[H] \otimes_{\mathbb{C}[K]} W) \cong \mathbb{C}[G] \otimes_{\mathbb{C}[K]} W$ (@exr:indr-transitivity-modules). Với đặc trưng của các biểu diễn, điều này cũng suy ra từ mệnh đề trên và @cor:chor-determines.

## Đặc trưng tầm thường

::: proposition prop:indr-induced-perm (Cảm sinh đặc trưng tầm thường) {lean="none: Mathlib có biểu diễn cảm sinh nhưng chưa có công thức cho đặc trưng của chúng, và chứng minh được để lại cho một lượt sau"}
Biểu diễn $\operatorname{Ind}_H^G 1$ là biểu diễn hoán vị của $G$ trên tập $G/H$ các lớp kề trái. Đặc trưng của nó nhận tại $g$ giá trị $|\{xH : gxH = xH\}|$, số lớp kề mà $g$ giữ cố định.
:::

::: proof
Với $W = \mathbb{C}$ cùng tác động tầm thường, $\sigma^{\circ}(g_j^{-1}gg_i)$ bằng $1$ khi $gg_iH = g_jH$ và bằng $0$ trong trường hợp còn lại. Vậy $\rho(g)$ là ma trận của phép hoán vị $g_iH \mapsto gg_iH$ của các lớp kề. Vết của nó là số lớp kề được giữ cố định.
:::

Đây là ví dụ ở phần mở đầu. Các lớp kề của $\{1, (1\ 2)\}$ là các đỉnh của tam giác, và $\operatorname{Ind}_{C_2}^{S_3}1$ là đặc trưng $3, 1, 0$ của $S_3$ trên $\{1, 2, 3\}$. Với $H = \{1\}$, các lớp kề là các phần tử của $G$, và $\operatorname{Ind}_1^G 1$ là biểu diễn chính quy (@exr:indr-regular).

::: check chk:indr-induced
1. Cho $V_4 = \{1, (1\ 2)(3\ 4), (1\ 3)(2\ 4), (1\ 4)(2\ 3)\}$ trong $S_4$. Dùng công thức theo lớp để tính $\operatorname{Ind}_{V_4}^{S_4}1$ trên năm lớp của $S_4$.
2. Cho $H$ chuẩn tắc trong $G$. Chứng minh rằng $\operatorname{Ind}_H^G\psi$ bằng $0$ ngoài $H$ với mọi hàm lớp $\psi$ trên $H$.
3. Một đặc trưng bất khả quy bậc $5$ có thể được cảm sinh từ một nhóm con có chỉ số $2$ không?
:::
