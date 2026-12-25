---
title: "Nhóm cyclic và nhóm tự do"
source: content/A10-homological-algebra/06-group-cohomology/03-grco-cyclic.md
source_hash: "639ed23a"
translator: agent
reviewed_by: ""
---

## Hai ánh xạ luân phiên

Cho $G = C_n$ là nhóm cyclic cấp $n$ với phần tử sinh $s$. Trong $\mathbb{Z}[G]$ lấy các phần tử
$$ s - 1 \qquad \text{và} \qquad N = 1 + s + s^2 + \cdots + s^{n-1} , $$
nên $(s - 1)N = s^n - 1 = 0$. Phần tử $N$ là *phần tử chuẩn*. Nó tác động lên mọi $G$-môđun. @fig:grco-cyclic cho thấy cả hai ánh xạ với $n = 6$.

::: figure fig:grco-cyclic {fig=a10-grco-cyclic width=0.95}
Hai ánh xạ trên $\mathbb{Z}[C_6]$, với các lũy thừa của $s$ trên một hình lục giác. Trái: $s - 1$ gửi một đỉnh đến đỉnh kế tiếp trừ đi chính nó, nên các ảnh có tổng $0$. Phải: $N$ gửi mỗi đỉnh đến tổng của mọi đỉnh. Những gì ánh xạ này gửi đến $0$ là ảnh của ánh xạ kia.
:::

::: theorem thm:grco-cyclic (Đối đồng điều của một nhóm cyclic)
Cho $G = C_n = \langle s \rangle$. Phức
$$ \cdots \xrightarrow{\ N\ } \mathbb{Z}[G] \xrightarrow{\ s-1\ } \mathbb{Z}[G] \xrightarrow{\ N\ } \mathbb{Z}[G] \xrightarrow{\ s-1\ } \mathbb{Z}[G] \xrightarrow{\ \varepsilon\ } \mathbb{Z} \to 0 $$ {#eq:grco-periodic}
là khớp. Với mỗi $G$-môđun $A$ đặt ${}_NA = \{a \in A : Na = 0\}$. Với $i \geq 1$
$$ H^{2i-1}(G, A) \cong {}_NA/(s-1)A , \qquad H^{2i}(G, A) \cong A^G/NA , $$
$$ H_{2i-1}(G, A) \cong A^G/NA , \qquad H_{2i}(G, A) \cong {}_NA/(s-1)A . $$
:::

::: proof
Cho $x = \sum x_i s^i \in \mathbb{Z}[G]$. Khi đó $sx = x$ đúng khi mọi $x_i$ bằng nhau, tức là khi $x = x_0N$. Vậy hạt nhân của $s - 1$ là ảnh của $N$. Tiếp theo, $Nx = \varepsilon(x)N$. Vậy hạt nhân của $N$ là $I_G$, hạt nhân của $\varepsilon$. Nó được sinh bởi các phần tử $s^i - 1$, và mỗi phần tử này là một bội của $s - 1$. Vậy $I_G$ là ảnh của $s - 1$, và phức là khớp.

Áp dụng $\operatorname{Hom}_G(-, A)$. Vì $\operatorname{Hom}_G(\mathbb{Z}[G], A) = A$, ta được phức $A \xrightarrow{s-1} A \xrightarrow{N} A \xrightarrow{s-1} \cdots$ bắt đầu ở bậc $0$. Hạt nhân của $s - 1$ trên $A$ là $A^G$. Điều này cho đối đồng điều. Với đồng điều, áp dụng $- \otimes_G A$. Phức là $\cdots \xrightarrow{N} A \xrightarrow{s^{-1}-1} A$, vì $s$ tác động bên phải như $s^{-1}$. Phần tử $s^{-1} - 1 = -s^{-1}(s - 1)$ có cùng hạt nhân và cùng ảnh với $s - 1$.
:::

::: lean thm:grco-cyclic
:::

Với $n = 2$ và $A$ viết với $s$, đây là phức @eq:drvf-c2-complex. Vậy nhóm $T^1(A)$ của Chương 4 là $H^1(C_2, A)$, và nhóm $T^2(A)$ của @sec:grco-opening là $H^2(C_2, A)$.

::: example ex:grco-cyclic (Ba môđun cho một nhóm cyclic)
1. *Môđun tầm thường $\mathbb{Z}$.* Ở đây $s - 1 = 0$ và $N = n$. Vậy $H^0 = \mathbb{Z}$, $H^{2i-1}(C_n, \mathbb{Z}) = 0$ và $H^{2i}(C_n, \mathbb{Z}) = \mathbb{Z}/n$. Trong đồng điều, $H_{2i-1} = \mathbb{Z}/n$ và $H_{2i} = 0$ với $i \geq 1$.
2. *Dấu.* Cho $C_2$ tác động lên $\mathbb{Z}^-$ bởi $s = -1$. Khi đó $s - 1 = -2$ và $N = 0$. Vậy $H^0 = 0$, $H^{2i-1}(C_2, \mathbb{Z}^-) = \mathbb{Z}/2$ và $H^{2i}(C_2, \mathbb{Z}^-) = 0$.
3. *Môđun tầm thường $\mathbb{F}_p$, khi $p$ chia hết $n$.* Cả hai ánh xạ đều bằng $0$, nên $H^i(C_n, \mathbb{F}_p) \cong \mathbb{F}_p$ với mọi $i \geq 0$.
:::

Đối đồng điều của $C_n$ không bao giờ kết thúc. Vậy $\mathbb{Z}$ không có giải thức xạ ảnh có độ dài hữu hạn trên $\mathbb{Z}[C_n]$ với $n \geq 2$. Các nhóm tiếp theo thì ngược lại.

## Nhóm tự do

::: theorem thm:grco-free (Đối đồng điều của một nhóm tự do) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $F$ là một nhóm tự do trên một tập $S$. Khi đó $I_F$ là một $F$-môđun tự do với cơ sở gồm mọi $s - 1$ với $s \in S$. Vậy
$$ 0 \to \bigoplus_{s \in S} \mathbb{Z}[F] \, e_s \xrightarrow{\ d\ } \mathbb{Z}[F] \xrightarrow{\ \varepsilon\ } \mathbb{Z} \to 0 , \qquad d(e_s) = s - 1 , $$ {#eq:grco-free}
là một giải thức tự do, $H^n(F, A) = 0$ và $H_n(F, A) = 0$ với mọi $n \geq 2$ và mọi $A$, và $H^1(F, A)$ là đối hạt nhân của $A \to \prod_{s \in S} A$, $a \mapsto (sa - a)_s$.
:::

::: proof
*Một đồng cấu chéo có các giá trị tự do trên $S$.* Cho $A$ là một $F$-môđun, và chọn $a_s \in A$ cho mỗi $s \in S$. Trong tích nửa trực tiếp $A \rtimes F$, phép nhân là $(a, g)(b, h) = (a + gb, gh)$. Một ánh xạ $g \mapsto (f(g), g)$ là một đồng cấu đúng khi $f$ là chéo. Theo tính chất phổ dụng của $F$ (@thm:pres-universal), có đúng một đồng cấu $F \to A \rtimes F$ với $s \mapsto (a_s, s)$. Tọa độ thứ hai của nó là một đồng cấu cố định $S$, nên nó là $g \mapsto g$. Vậy có đúng một đồng cấu chéo $f$ với $f(s) = a_s$ với mọi $s \in S$.

*Cơ sở.* Theo @lem:grco-crossed, với mỗi $A$ và mỗi cách chọn các $a_s$ có đúng một đồng cấu $\varphi\colon I_F \to A$ của các $F$-môđun với $\varphi(s - 1) = a_s$. Lấy $A = \bigoplus \mathbb{Z}[F]e_s$ và $a_s = e_s$. Ta được $\varphi$ với $\varphi(s - 1) = e_s$. Các hợp thành của $\varphi$ và $d$ cố định mọi $e_s$ và mọi $s - 1$. Vậy $\varphi d = 1$, và $d\varphi = 1$ theo tính duy nhất với $A = I_F$. Vậy $d$ là một đẳng cấu lên $I_F$, và @eq:grco-free là khớp. Bây giờ @eq:grco-resolution cho các nhóm.
:::

Giải thức này là một bức tranh của đồ thị Cayley của $F$ (@fig:grco-tree). Các phần tử của $F$ là các đỉnh, và chúng là cơ sở của $\mathbb{Z}[F]$. Phần tử $ge_s$ là cạnh từ $g$ đến $gs$, và $d(ge_s) = gs - g$ là điểm cuối trừ điểm đầu của nó. Một đường đi đóng không có cạnh lặp lại sẽ cho một phần tử của hạt nhân của $d$. Vậy dãy khớp nói rằng đồ thị là một cây.

::: figure fig:grco-tree {fig=a10-grco-tree width=0.95}
Đồ thị Cayley của nhóm tự do trên $a$ và $b$, đến các từ có độ dài $3$. Các đỉnh là một cơ sở của $\mathbb{Z}[F]$, và các cạnh là một cơ sở của $\mathbb{Z}[F]e_a \oplus \mathbb{Z}[F]e_b$. Đồ thị không có đường đi đóng, nên $d$ là đơn ánh. Đường đi có màu cho $aba^{-1} - 1$ như một tổ hợp của các cạnh.
:::

Với $F = \mathbb{Z}$ có phần tử sinh $s$, định lý cho $H^0(\mathbb{Z}, A) = A^{\mathbb{Z}}$ và $H^1(\mathbb{Z}, A) = A/(s-1)A$. Hạt nhân và đối hạt nhân của một ánh xạ $s - 1$ là toàn bộ đối đồng điều.

Đường đi có màu trong @fig:grco-tree dùng đồng cấu chéo $\varphi$. Phần tử $aba^{-1} - 1$ là $(a - 1) + a(b - 1) - aba^{-1}(a - 1)$, một số hạng cho mỗi chữ cái. Các hệ số của các $s - 1$ trong một tổng như vậy được gọi là các đạo hàm Fox của từ.

::: check chk:grco-cyclic
1. Tìm $H_n(C_2, \mathbb{Z}^-)$ với mọi $n$.
2. Cho $C_3$ tác động lên $A = \mathbb{Z}[\zeta_3]$ bằng phép nhân với $\zeta_3$. Tìm $H^n(C_3, A)$ với mọi $n$.
3. Dùng @thm:grco-free để chỉ ra rằng một nhóm tự do không có phần tử cấp hữu hạn nào ngoài $1$.
:::
