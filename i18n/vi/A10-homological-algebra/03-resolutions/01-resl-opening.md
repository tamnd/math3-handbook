---
title: "Một môđun, ba vành"
source: content/A10-homological-algebra/03-resolutions/01-resl-opening.md
source_hash: "a44827f1"
translator: agent
reviewed_by: ""
---

## Phần tử sinh, quan hệ và cứ thế

**Trên $\mathbb{Z}$.** Nhóm $\mathbb{Z}/2$ có một phần tử sinh, và các quan hệ của nó là các bội của $2$. Không còn quan hệ nào nữa, nên ta được dãy khớp
$$ 0 \to \mathbb{Z} \xrightarrow{\ 2\ } \mathbb{Z} \to \mathbb{Z}/2 \to 0 . $$ {#eq:resl-over-z}

**Trên $\mathbb{Z}/4$.** Các quan hệ của phần tử sinh là $\{0, 2\}$, với phần tử sinh $2$. Các quan hệ của $2$ lại là $\{0, 2\}$, vì $2 \cdot 2 = 0$. Bước này lặp lại mãi mãi:
$$ \cdots \to \mathbb{Z}/4 \xrightarrow{\ 2\ } \mathbb{Z}/4 \xrightarrow{\ 2\ } \mathbb{Z}/4 \to \mathbb{Z}/2 \to 0 . $$ {#eq:resl-over-z4}

**Trên $R = \mathbb{Z}[C_2]$.** Cho $g$ là phần tử sinh của một nhóm $C_2$ có hai phần tử. Vành $R$ có các phần tử $u + vg$ với $u, v \in \mathbb{Z}$, và $g^2 = 1$. Nó tác động lên $\mathbb{Z}/2$ với $g$ là đồng nhất. Các quan hệ của phần tử sinh là các $u + vg$ với $u + v$ chẵn, và chúng có hai phần tử sinh $2$ và $1 - g$. Ta lấy $P_0 = R$ và $P_n = R^2$ với $n \geq 1$, với
$$ d_1(a, b) = 2a + (1 - g)b, \qquad d_n(a, b) = \bigl(-(1 \mp g)a,\ 2a + (1 \pm g)b\bigr) \quad (n \geq 2) . $$ {#eq:resl-over-zc2}
Các dấu trên dùng cho $n$ chẵn và các dấu dưới dùng cho $n$ lẻ. Khi đó $d_1d_2 = 0$ và $d_{n}d_{n+1} = 0$, vì $(1 - g)(1 + g) = 1 - g^2 = 0$.

::: proposition prop:resl-three-rings (Hàng thứ ba là khớp) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Dãy $\cdots \to P_2 \to P_1 \to P_0 \to \mathbb{Z}/2 \to 0$ với các ánh xạ @eq:resl-over-zc2 là khớp.
:::

::: proof
Hạt nhân của phép nhân với $1 - g$ trên $R$ là $(1 + g)R$, và hạt nhân của phép nhân với $1 + g$ là $(1 - g)R$. Cả hai được suy ra từ $(1 \mp g)(u + vg) = (u \mp v) \mp (u \mp v)g$. Cho $\varepsilon\colon R \to \mathbb{Z}$ là ánh xạ vành với $\varepsilon(g) = 1$. Hạt nhân của nó cũng là $(1 - g)R$. Các ảnh $2$ và $1 - g$ sinh ra iđêan gồm các $u + vg$ với $u + v$ chẵn, nên dãy là khớp tại $P_0$.

Cho $2a + (1 - g)b = 0$. Khi đó $2\varepsilon(a) = 0$, nên $a = -(1 - g)a'$ với $a'$ nào đó. Do đó $(1 - g)(b - 2a') = 0$ và $b - 2a' = (1 + g)b'$. Vậy $(a, b) = d_2(a', b')$.

Cho $n \geq 2$ và $d_n(a, b) = 0$. Khi đó $(1 \mp g)a = 0$, nên $a = -(1 \pm g)a'$, và $(1 \pm g)(b - 2a') = 0$. Vậy $b - 2a' = (1 \mp g)b'$, và $(a, b) = d_{n+1}(a', b')$.
:::

## Một người thứ hai

Một người thứ hai mô tả $\mathbb{Z}/2$ trên $\mathbb{Z}$ với hai phần tử sinh, cả hai đều bằng $1$. Ánh xạ $\mathbb{Z}^2 \to \mathbb{Z}/2$ là $(u, v) \mapsto u + v$ modulo $2$. Hạt nhân của nó có cơ sở $(1, 1), (1, -1)$, nên mô tả này là
$$ 0 \to \mathbb{Z}^2 \xrightarrow{\ \left(\begin{smallmatrix} 1 & 1 \\ 1 & -1 \end{smallmatrix}\right)\ } \mathbb{Z}^2 \to \mathbb{Z}/2 \to 0 . $$ {#eq:resl-second-person}
Các hạng và các ánh xạ khác với các hạng và các ánh xạ của @eq:resl-over-z. Nhưng nếu ta bỏ $\mathbb{Z}/2$ đi và lấy tích tensor của cả hai phức với $\mathbb{Z}/2$, ánh xạ thứ nhất trở thành $0$ trên $\mathbb{Z}/2$, và ánh xạ thứ hai trở thành một ma trận có hạng $1$ trên $(\mathbb{Z}/2)^2$. Khi đó cả hai phức có đối đồng điều $\mathbb{Z}/2$ ở hai bậc. Điều tương tự đúng với mọi hàm tử cộng tính thay cho $- \otimes \mathbb{Z}/2$, vì hai phức tương đương đồng luân với nhau (@sec:resl-comparison). Từ đó cũng suy ra rằng không có hàng hữu hạn nào có thể thay cho hàng thứ hai và hàng thứ ba của @fig:resl-three-rings (@ex:resl-infinite).

::: check chk:resl-opening
1. Bỏ số hạng $\mathbb{Z}/2$ của @eq:resl-over-z4 rồi lấy tích tensor với $\mathbb{Z}/2$ trên $\mathbb{Z}/4$. Đối đồng điều là gì?
2. Kiểm tra rằng $d_2d_3 = 0$ trong @eq:resl-over-zc2.
3. Bây giờ người thứ hai lấy ba phần tử sinh, tất cả đều bằng $1$. Các hạng là bao nhiêu?
:::
