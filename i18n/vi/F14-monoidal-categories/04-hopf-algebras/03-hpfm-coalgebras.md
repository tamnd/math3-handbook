---
title: Đối vị nhóm và đối đại số
source: content/F14-monoidal-categories/04-hopf-algebras/03-hpfm-coalgebras.md
source_hash: "4707aa95"
translator: agent
reviewed_by: ""
---

Hãy lật ngược các hình của một vị nhóm. Ta được một vật có một ánh xạ $C \to C \otimes C$ tách nó ra và một ánh xạ $C \to I$ xóa nó đi. Trong tập hợp ta biết những ánh xạ như thế, đó là $x \mapsto (x, x)$ và ánh xạ đến một điểm. Trong không gian vectơ, chúng là gì?

## Đối vị nhóm

::: definition def:hpfm-comonoid (Vật đối vị nhóm)
Một **vật đối vị nhóm** $(C, \Delta, \varepsilon)$ của một phạm trù monoidal $\mathcal{C}$ là một vật $C$ cùng với các cấu xạ $\Delta \colon C \to C \otimes C$, gọi là *phép đối nhân*, và $\varepsilon \colon C \to I$, gọi là *đối đơn vị*, sao cho
$$ (\Delta \otimes 1) \circ \Delta = (1 \otimes \Delta) \circ \Delta , \qquad (\varepsilon \otimes 1) \circ \Delta = 1_C = (1 \otimes \varepsilon) \circ \Delta . $$ {#eq:hpfm-comonoid}
Một cấu xạ đối vị nhóm $f \colon C \to D$ là một cấu xạ sao cho $\Delta_D \circ f = (f \otimes f) \circ \Delta_C$ và $\varepsilon_D \circ f = \varepsilon_C$. Trong một phạm trù monoidal đối xứng, $C$ được gọi là *đối giao hoán* nếu $\sigma \circ \Delta = \Delta$.
:::

Luật thứ nhất là *luật đối kết hợp*. Một đối vị nhóm trong $\mathcal{C}$ là một vị nhóm trong phạm trù đối $\mathcal{C}^{\mathrm{op}}$. Vậy mỗi kết quả về vị nhóm cho một kết quả về đối vị nhóm. Chẳng hạn, một hàm tử đối lỏng (@def:mnct-oplax) đưa đối vị nhóm đến đối vị nhóm, theo @prop:hpfm-lax-monoid. Trong tập hợp, định nghĩa không cho điều gì mới.

::: proposition prop:hpfm-set-comonoid (Sao chép là cách chọn duy nhất)
Cho $\mathcal{C}$ là một phạm trù có các tích hữu hạn, trong đó ta lấy tích làm tích tensor. Mỗi vật $X$ có đúng một cấu trúc đối vị nhóm, gồm ánh xạ chéo $\Delta = (1_X, 1_X) \colon X \to X \times X$ và ánh xạ $\varepsilon \colon X \to 1$. Cấu trúc ấy đối giao hoán, và mỗi cấu xạ của $\mathcal{C}$ là một cấu xạ đối vị nhóm.
:::

::: proof
Chỉ có một ánh xạ $\varepsilon \colon X \to 1$. Các phép đơn vị $1 \times X \to X$ và $X \times 1 \to X$ là các phép chiếu. Vậy các luật đối đơn vị nói rằng cả hai thành phần của $\Delta \colon X \to X \times X$ đều là $1_X$, và $\Delta$ phải là ánh xạ chéo. Với ánh xạ chéo, cả hai vế của luật đối kết hợp đều là ánh xạ $X \to X \times X \times X$ có ba thành phần $1_X$. Đổi chỗ hai thành phần bằng nhau không làm thay đổi gì, nên $\Delta$ đối giao hoán. Với $f \colon X \to Y$, cả $\Delta \circ f$ và $(f \times f) \circ \Delta$ đều có các thành phần $f$ và $f$.
:::

## Đối đại số

::: definition def:hpfm-coalgebra (Đối đại số)
Một **đối đại số** trên một trường $K$ là một vật đối vị nhóm của $(\mathsf{Vect}_K, \otimes, K)$. Vậy đó là một không gian vectơ $C$ cùng với các ánh xạ tuyến tính $\Delta \colon C \to C \otimes C$ và $\varepsilon \colon C \to K$ thỏa mãn @eq:hpfm-comonoid.
:::

::: example ex:hpfm-coalgebras (Ba đối đại số)
1. *Tập hợp.* Với một tập hợp $S$, không gian $K^{(S)}$ có cơ sở $S$ là một đối đại số với $\Delta(s) = s \otimes s$ và $\varepsilon(s) = 1$. Nó là ảnh của đối vị nhóm $S$ qua hàm tử không gian vectơ tự do.
2. *Ma trận.* Không gian các ma trận $n \times n$ với cơ sở $e_{ij}$ là một đối đại số với
$$ \Delta(e_{ij}) = \sum_k e_{ik} \otimes e_{kj} , \qquad \varepsilon(e_{ij}) = \delta_{ij} . $$
Cả hai vế của luật đối kết hợp đều là $\sum_{k, l} e_{ik} \otimes e_{kl} \otimes e_{lj}$. Luật đối đơn vị thứ nhất là $\sum_k \delta_{ik} e_{kj} = e_{ij}$. Với $n \ge 2$, đối đại số này không đối giao hoán.
3. *Lũy thừa chia.* Không gian với cơ sở $d_0, d_1, d_2, \dots$ là một đối đại số với $\Delta(d_n) = \sum_{i = 0}^n d_i \otimes d_{n - i}$, $\varepsilon(d_0) = 1$ và $\varepsilon(d_n) = 0$ với $n \ge 1$. Trong đặc số 0, bạn có thể xem $d_n$ như $x^n / n!$, như ta sẽ thấy trong @sec:hpfm-bialgebras.
:::

## Ký hiệu Sweedler

Trong một đối đại số, $\Delta(c)$ là một tổng hữu hạn $\sum_i a_i \otimes b_i$, và chẳng bao lâu các chỉ số che mất phép tính. **Ký hiệu Sweedler** bỏ chúng đi và viết
$$ \Delta(c) = \sum c_1 \otimes c_2 . $$
Các ký hiệu $c_1$ và $c_2$ không phải là những phần tử do $c$ xác định. Chúng chỉ có nghĩa ở bên trong tổng, và chỉ trong một biểu thức tuyến tính theo mỗi ký hiệu. Nếu $B \colon C \times C \to V$ là song tuyến tính, thì $\sum B(c_1, c_2)$ là giá trị tại $\Delta(c)$ của ánh xạ tuyến tính $C \otimes C \to V$ ứng với $B$.

Nhờ luật đối kết hợp, ta có thể viết $\sum c_1 \otimes c_2 \otimes c_3$ cho giá trị chung của $\sum \Delta(c_1) \otimes c_2$ và $\sum c_1 \otimes \Delta(c_2)$, và cứ như thế cho nhiều nhân tử hơn. Các luật đối đơn vị là
$$ \sum \varepsilon(c_1) c_2 = c = \sum c_1 \varepsilon(c_2) . $$ {#eq:hpfm-counit-sweedler}
Vậy trong một tổng dài hơn, một nhân tử $\varepsilon(c_i)$ sẽ biến mất, và các chỉ số sau nó giảm đi một. Chẳng hạn, $\sum c_1 \otimes \varepsilon(c_2) c_3 = \sum c_1 \otimes c_2$.

## Tích chập

Ta được gì từ các ánh xạ tuyến tính trên $C$? Nếu $f$ và $g$ là các dạng tuyến tính, thì $c \mapsto \sum f(c_1) g(c_2)$ lại là một dạng tuyến tính. Tổng quát hơn, hãy tách bằng $\Delta$, áp dụng $f$ và $g$, rồi nhân.

::: proposition prop:hpfm-convolution (Tích chập)
Cho $(C, \Delta, \varepsilon)$ là một đối vị nhóm và $(M, \mu, \eta)$ là một vị nhóm trong một phạm trù monoidal $\mathcal{C}$.

1. Tập $\operatorname{Hom}(C, M)$ là một vị nhóm với phép nhân $f * g = \mu \circ (f \otimes g) \circ \Delta$ và đơn vị $\eta \circ \varepsilon$.
2. Nếu $u \colon M \to M'$ là một cấu xạ vị nhóm và $v \colon C' \to C$ là một cấu xạ đối vị nhóm, thì $u \circ (f * g) \circ v = (u f v) * (u g v)$, và $u \circ \eta \circ \varepsilon \circ v$ là đơn vị của $\operatorname{Hom}(C', M')$.
3. Nếu $C$ là một đối đại số và $A$ là một đại số, thì $\operatorname{Hom}(C, A)$ là một đại số. Nói riêng, $C^* = \operatorname{Hom}(C, K)$ là một đại số với đơn vị $\varepsilon$.
:::

::: proof
1. Cả $(f * g) * h$ và $f * (g * h)$ đều gồm ba bước: một phép đối nhân ra ba nhân tử, rồi $f \otimes g \otimes h$, rồi một phép nhân ba nhân tử:
$$ \mu \circ (\mu \otimes 1) \circ (f \otimes g \otimes h) \circ (\Delta \otimes 1) \circ \Delta = \mu \circ (1 \otimes \mu) \circ (f \otimes g \otimes h) \circ (1 \otimes \Delta) \circ \Delta . $$
Với đơn vị, $(\eta \varepsilon) * f = \mu \circ (\eta \otimes 1) \circ f \circ (\varepsilon \otimes 1) \circ \Delta = f$, và phía bên kia cũng vậy.
2. Ta có $u \circ \mu = \mu' \circ (u \otimes u)$ và $\Delta \circ v = (v \otimes v) \circ \Delta'$. Thay cả hai vào $u \circ \mu \circ (f \otimes g) \circ \Delta \circ v$. Khẳng định về đơn vị là $u \circ \eta = \eta'$ và $\varepsilon \circ v = \varepsilon'$.
3. Tích $(f * g)(c) = \sum f(c_1) g(c_2)$ tuyến tính theo $f$ và theo $g$.
:::

Tích $f * g$ là **tích chập của các ánh xạ tuyến tính**. Với $C = K^{(S)}$, ta có $(f * g)(s) = f(s) g(s)$, nên $C^*$ là đại số của mọi hàm trên $S$. Với các lũy thừa chia, ta có $(f * g)(d_n) = \sum_i f(d_i) g(d_{n - i})$. Nếu ta viết $f$ thành chuỗi lũy thừa $\sum_n f(d_n) t^n$, thì đó là tích của các chuỗi lũy thừa, và $C^* \cong K[[t]]$.

## Phần tử kiểu nhóm

@ex:hpfm-two-groups đã tìm thấy nhóm ở bên trong đại số của nó. Bây giờ ta làm điều này trong mỗi đối đại số.

::: definition def:hpfm-grouplike (Phần tử kiểu nhóm)
Một phần tử $g$ của một đối đại số $C$ là một **phần tử kiểu nhóm** (group-like element) nếu $\Delta(g) = g \otimes g$ và $\varepsilon(g) = 1$. Tập các phần tử này được ký hiệu là $G(C)$.
:::

Nếu $\Delta(g) = g \otimes g$, thì $g = \varepsilon(g) g$ theo @eq:hpfm-counit-sweedler. Vậy điều kiện thứ hai tương đương với $g \neq 0$.

::: proposition prop:hpfm-grouplike (Các phần tử kiểu nhóm khác nhau thì độc lập)
Tập $G(C)$ độc lập tuyến tính. Nói riêng, $G(K^{(S)}) = S$.
:::

::: proof
Giả sử $G(C)$ phụ thuộc, và lấy một tập con phụ thuộc có số phần tử nhỏ nhất. Khi đó một phần tử $g$ của nó là một tổ hợp $g = \sum_{i = 1}^n c_i g_i$ của các phần tử còn lại, và $g_1, \dots, g_n$ độc lập. Áp dụng $\Delta$ cho cả hai vế:
$$ \sum_i c_i \, g_i \otimes g_i = \Delta(g) = g \otimes g = \sum_{i, j} c_i c_j \, g_i \otimes g_j . $$
Tập $g_1, \dots, g_n$ là một phần của một cơ sở $B$ của $C$ (@thm:fld-basis-exists), nên $C = K^{(B)}$. Theo @prop:mcc-free-strong, các phần tử $b \otimes b'$ với $b, b' \in B$ lập thành một cơ sở của $C \otimes C$. Nói riêng, các $g_i \otimes g_j$ độc lập. Vậy $c_i c_j = 0$ với $i \neq j$ và $c_i^2 = c_i$. Không phải mọi $c_i$ đều bằng 0, vì $g \neq 0$. Do đó một $c_i$ bằng 1 và các số còn lại bằng 0, và $g = g_i$. Điều này mâu thuẫn với việc $g$ khác $g_1, \dots, g_n$.

Trong $K^{(S)}$, mọi $s \in S$ đều có kiểu nhóm và lập thành một cơ sở. Một phần tử kiểu nhóm khác nữa sẽ độc lập với chúng, và điều này không thể xảy ra.
:::

::: check chk:hpfm-coalgebras
1. Tính $\sum c_1 \otimes c_2 \otimes c_3$ với $c = d_2$ trong các lũy thừa chia.
2. Tìm $f * g$ với $f, g \in C^*$, trong đó $C$ là không gian các ma trận $2 \times 2$ và $f(e_{ij}) = g(e_{ij}) = 1$ với mọi $i, j$.
3. $e_{11}$ có phải là phần tử kiểu nhóm trong đối đại số các ma trận $2 \times 2$ không?
:::
