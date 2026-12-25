---
title: "Các bậc thấp"
source: content/A10-homological-algebra/07-lie-hochschild/04-lieh-low.md
source_hash: "56c841d0"
translator: agent
reviewed_by: ""
---

## Phép suy dẫn

Ở bậc $0$, ta có $H^0(\mathfrak{g}, M) = M^{\mathfrak{g}}$. Theo @eq:lieh-low, một đối chu trình bậc $1$ là một ánh xạ tuyến tính $f\colon \mathfrak{g} \to M$ với
$$ f([x, y]) = x f(y) - y f(x) . $$ {#eq:lieh-derivation}
Đây là một *phép suy dẫn* của $\mathfrak{g}$ vào $M$. Các đối bờ là các phép suy dẫn *trong* $x \mapsto xm$. Với $M = \mathfrak{g}$, điều kiện là $f([x, y]) = [x, f(y)] + [f(x), y]$, quy tắc cho đạo hàm của một tích, và $m \in \mathfrak{g}$ cho $x \mapsto [x, m]$.

::: proposition prop:lieh-h1 (Đối đồng điều thứ nhất) {lean="none: phát biểu dùng đối đồng điều đại số Lie như Ext trên đại số bao phổ dụng, mà Mathlib không có"}
$H^1(\mathfrak{g}, M)$ là không gian các phép suy dẫn của $\mathfrak{g}$ vào $M$ modulo các phép suy dẫn trong. Cho $[\mathfrak{g}, \mathfrak{g}]$ là không gian sinh bởi mọi móc. Khi đó $H^1(\mathfrak{g}, k) = \operatorname{Hom}_k(\mathfrak{g}/[\mathfrak{g}, \mathfrak{g}], k)$.
:::

::: proof
Khẳng định thứ nhất là @eq:lieh-low. Với $M = k$, các phép suy dẫn trong là $0$, và @eq:lieh-derivation nói rằng $f$ là $0$ trên các móc.
:::

## Mở rộng abel

Một *mở rộng* của $\mathfrak{g}$ bởi một đại số Lie abel $M$ là một đại số Lie $\mathfrak{e}$ với một đồng cấu toàn ánh $p\colon \mathfrak{e} \to \mathfrak{g}$ có hạt nhân là $M$, với $[M, M] = 0$. Khi đó $\mathfrak{g}$ tác động lên $M$ bằng
$$ x \cdot m = [\tilde x, m] \qquad (p(\tilde x) = x) , $$ {#eq:lieh-action}
vì một phần tử nâng $\tilde x$ khác chỉ sai khác một phần tử của $M$. Đồng nhất thức Jacobi của $\mathfrak{e}$ làm cho $M$ thành một $\mathfrak{g}$-môđun. Hai mở rộng là *tương đương* khi một đồng cấu $\mathfrak{e} \to \mathfrak{e}'$ là đồng nhất trên $M$ và trên $\mathfrak{g}$. Khi đó nó là một đẳng cấu. Mở rộng *chẻ ra* khi có một đồng cấu $s\colon \mathfrak{g} \to \mathfrak{e}$ với $ps = 1$.

Chọn một ánh xạ tuyến tính $s\colon \mathfrak{g} \to \mathfrak{e}$ với $ps = 1$, gọi là một *lát cắt*. Nó không nhất thiết giữ móc. Độ lệch là
$$ f(x, y) = [s(x), s(y)] - s([x, y]) \in M , $$ {#eq:lieh-factor}
như trong @fig:lieh-extension.

::: figure fig:lieh-extension {fig=a10-lieh-extension width=0.9}
Một mở rộng dưới dạng một dải trên $\mathfrak{g}$. Lát cắt $s$ chọn một điểm trên mỗi điểm của $\mathfrak{g}$. Móc của $s(x)$ và $s(y)$ nằm trên $[x, y]$, và $f(x, y)$ là khoảng cách từ nó đến $s([x, y])$ theo hướng của $M$.
:::

::: theorem thm:lieh-extensions (Mở rộng abel và $H^2$) {lean="none: Mathlib không có song ánh giữa các mở rộng của đại số Lie và đối đồng điều bậc hai"}
Cho $M$ là một $\mathfrak{g}$-môđun. Ánh xạ $\mathfrak{e} \mapsto [f]$ là một song ánh từ các lớp tương đương của các mở rộng của $\mathfrak{g}$ bởi $M$ có tác động @eq:lieh-action bằng tác động cho trước, đến $H^2(\mathfrak{g}, M)$. Một mở rộng chẻ ra đúng khi lớp của nó là $0$.
:::

::: proof
Với một ánh xạ thay phiên $f \in C^2(\mathfrak{g}, M)$, định nghĩa trên $M \oplus \mathfrak{g}$ móc
$$ [(m, x), (n, y)] = (x n - y m + f(x, y), \, [x, y]) . $$ {#eq:lieh-bracket}
Nó là song tuyến tính, và móc của một phần tử với chính nó là $0$. Với đồng nhất thức Jacobi, lấy $(m, x)$, $(n, y)$, $(l, z)$. Phần chứa $m, n, l$ cho $0$, vì $M$ là một môđun. Phần còn lại trong $M$ là
$$ \sum_{\text{vòng quanh}} \big(f([x, y], z) - z f(x, y)\big) = -(df)(x, y, z) , $$
trong đó tổng chạy trên các hoán vị vòng quanh của $x, y, z$. Vậy @eq:lieh-bracket là một đại số Lie $\mathfrak{e}_f$ đúng khi $df = 0$, và khi đó nó là một mở rộng với tác động cho trước.

Cho $\mathfrak{e}$ là một mở rộng với lát cắt $s$. Ánh xạ $(m, x) \mapsto m + s(x)$ là một song ánh tuyến tính $M \oplus \mathfrak{g} \to \mathfrak{e}$, và theo @eq:lieh-action và @eq:lieh-factor, nó biến @eq:lieh-bracket thành móc của $\mathfrak{e}$. Vậy $df = 0$, và $\mathfrak{e}$ tương đương với $\mathfrak{e}_f$. Mọi lát cắt khác là $s' = s + h$ với một ánh xạ tuyến tính $h\colon \mathfrak{g} \to M$, và
$$ f'(x, y) = f(x, y) + x h(y) - y h(x) - h([x, y]) = (f + dh)(x, y) . $$
Vậy lớp $[f]$ không phụ thuộc vào $s$. Một phép tương đương $\varphi\colon \mathfrak{e} \to \mathfrak{e}'$ đưa một lát cắt $s$ đến lát cắt $\varphi s$ có cùng $f$, nên các mở rộng tương đương có cùng lớp. Nếu $f' = f + dh$, thì các lát cắt $s + h$ của $\mathfrak{e}$ và $s'$ của $\mathfrak{e}'$ có cùng đối chu trình $f'$, nên cả $\mathfrak{e}$ và $\mathfrak{e}'$ tương đương với $\mathfrak{e}_{f'}$. Cuối cùng, $\mathfrak{e}$ chẻ ra đúng khi có một lát cắt có đối chu trình $0$.
:::

::: example ex:lieh-heisenberg (Đại số Heisenberg, hai lần)
Cho $x^\ast, y^\ast, z^\ast$ là cơ sở đối ngẫu của đại số Heisenberg $\mathfrak{h}$, và viết $x^\ast y^\ast$ cho ánh xạ thay phiên có giá trị $1$ tại $(x, y)$ và $0$ tại $(x, z)$ và $(y, z)$.

*Như một mở rộng.* Trên đại số abel $k^2$ với cơ sở $x, y$ và môđun tầm thường $k$, mọi vi phân là $0$. Đối chu trình $x^\ast y^\ast$ cho móc $[x, y] = z$ trên $k \oplus k^2$, trong đó $z = (1, 0)$. Vậy $\mathfrak{h}$ là mở rộng của $k^2$ bởi $k$ với lớp này. Nó không chẻ ra.

*Đối đồng điều của chính nó.* Theo @eq:lieh-low, $dx^\ast = dy^\ast = 0$ và $dz^\ast = -x^\ast y^\ast$. Với $f \in C^2(\mathfrak{h}, k)$, ta có $(df)(x, y, z) = -f(z, z) = 0$. Vậy các số chiều của $H^0, \dots, H^3$ là $1, 2, 2, 1$ trong mọi đặc số, với các lớp trong @fig:lieh-heisenberg.
:::

::: figure fig:lieh-heisenberg {fig=a10-lieh-heisenberg width=0.9}
Các đối xích của đại số Heisenberg với giá trị trong $k$. Vi phân duy nhất khác $0$ đưa $z^\ast$ đến $-x^\ast y^\ast$. Hai đối xích này mất đi, và các đối xích có màu là một cơ sở của đối đồng điều.
:::

::: check chk:lieh-low
1. Tìm một phép suy dẫn của $\mathfrak{h}$ vào $\mathfrak{h}$ không là phép suy dẫn trong.
2. Có phải mọi mở rộng của $\mathfrak{b}$ bởi môđun tầm thường $k$ đều chẻ ra không?
3. Cho $\mathfrak{g}$ có số chiều $1$. Chỉ ra rằng mọi mở rộng của $\mathfrak{g}$ chẻ ra. $H^1(\mathfrak{g}, M)$ là gì?
:::
