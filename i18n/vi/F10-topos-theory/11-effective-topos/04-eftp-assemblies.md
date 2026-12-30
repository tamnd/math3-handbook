---
title: "Các assembly và các tập khiêm tốn"
source: content/F10-topos-theory/11-effective-topos/04-eftp-assemblies.md
source_hash: "fb1fd721"
translator: agent
reviewed_by: ""
---

Trong mục này $\mathbb{A}$ là một đại số tổ hợp tử bộ phận không tầm thường. Một assembly là một tập mà các phần tử của nó đi kèm bằng chứng: các phần tử của $\mathbb{A}$ mà một chương trình có thể đọc. Một ánh xạ giữa các assembly là một hàm mà một chương trình thực hiện được trên các bằng chứng. Các assembly là các vật tách đối với $\neg\neg$ của topos mà @sec:eftp-topos dựng, và chúng cho một cái nhìn đầu tiên về topos đó.

::: definition def:eftp-assembly (Assembly) {lean="none: chương này không có liên kết với Lean"}
Một **assembly** $X$ trên $\mathbb{A}$ là một tập $|X|$ với một hàm $E_X$ từ $|X|$ đến các tập con của $\mathbb{A}$ sao cho $E_X(x) \ne \varnothing$ với mỗi $x$. Các phần tử của $E_X(x)$ là các **phần tử hiện thực hóa** của $x$. Một *ánh xạ* $f : X \to Y$ giữa các assembly là một hàm $f : |X| \to |Y|$ sao cho có một $t \in \mathbb{A}$ thỏa mãn
$$ t \, a \in E_Y(f(x)) \quad \text{với mọi } x \in |X| \text{ và mọi } a \in E_X(x) . $$
Một phần tử $t$ như vậy là một *phần tử theo dõi* của $f$. Các assembly và các ánh xạ giữa chúng tạo thành phạm trù $\mathsf{Asm}(\mathbb{A})$.
:::

Điều kiện $t \, a \in E_Y(f(x))$ chứa khẳng định rằng $t \, a$ có một giá trị. Một phần tử theo dõi không nhất thiết duy nhất, và nó không phải là một phần của ánh xạ: hai ánh xạ bằng nhau khi chúng là cùng một hàm. Nếu $t$ theo dõi $f$ và $t'$ theo dõi $g : Y \to Z$, thì $\lambda^* a . \, t' (t \, a)$ theo dõi $g f$, và $\mathsf{i}$ theo dõi mỗi ánh xạ đồng nhất. Vậy $\mathsf{Asm}(\mathbb{A})$ là một phạm trù, và có một hàm tử $|{-}|$ đến phạm trù các tập hợp; hàm tử này quên các phần tử hiện thực hóa.

Bốn assembly sau xuất hiện nhiều lần.

- Với một tập $Y$, assembly $\nabla Y$ có $|\nabla Y| = Y$ và $E(y) = \mathbb{A}$. Mỗi hàm $|X| \to Y$ là một ánh xạ $X \to \nabla Y$, với phần tử theo dõi $\mathsf{i}$.
- Assembly $U$ có $|U| = \mathbb{A}$ và $E_U(a) = \{ a \}$.
- Assembly $N$ có $|N| = \mathbb{N}$ và $E_N(n) = \{ \overline{n} \}$.
- Assembly $2$ có $|2| = \{0, 1\}$, $E_2(0) = \{ \mathsf{tt} \}$ và $E_2(1) = \{ \mathsf{ff} \}$.

::: example ex:eftp-parity-map (Một ánh xạ có phần tử theo dõi)
Hàm tính chẵn lẻ $N \to 2$ là một ánh xạ. Một phần tử theo dõi của nó là $t = \lambda^* n . \, \mathsf{r} \, \mathsf{tt} \, (\lambda^* m \, b . \, b \, \mathsf{ff} \, \mathsf{tt}) \, n$. Thật vậy, $\mathsf{tt} \, \mathsf{ff} \, \mathsf{tt} = \mathsf{ff}$ và $\mathsf{ff} \, \mathsf{ff} \, \mathsf{tt} = \mathsf{tt}$, nên hàm bước đổi chỗ hai giá trị chân lý. Theo phần 5 của @prop:eftp-programs và quy nạp theo $n$, $t \, \overline{0} = \mathsf{tt}$ và $t \, \overline{n+1}$ là giá trị đổi chỗ của $t \, \overline{n}$. @fig:eftp-assembly vẽ hai assembly và phần tử theo dõi.
:::

::: figure fig:eftp-assembly {fig=f10-eftp-assembly width=0.85}
Assembly $N$, cắt đến $5$, assembly $2$ với các phần tử được đặt tên “chẵn” và “lẻ”, và ánh xạ tính chẵn lẻ. Phần tử theo dõi $t$ gửi phần tử hiện thực hóa duy nhất $\overline{n}$ của $n$ đến phần tử hiện thực hóa duy nhất của tính chẵn lẻ của $n$.
:::

::: proposition prop:eftp-assemblies (Các giới hạn, các đơn cấu và các toàn cấu của các assembly) {lean="none: chương này không có liên kết với Lean"}
Cho $\mathbb{A}$ là một đại số tổ hợp tử bộ phận không tầm thường.

1. $1 = (\{ \ast \}, \ast \mapsto \mathbb{A})$ là một vật cuối của $\mathsf{Asm}(\mathbb{A})$.
2. Tích của $X$ và $Y$ là $|X| \times |Y|$ với $E(x, y) = \{ \mathsf{p} \, a \, b : a \in E_X(x), \ b \in E_Y(y) \}$.
3. Bộ cân bằng của $f, g : X \to Y$ là tập $\{ x : f(x) = g(x) \}$ với hạn chế của $E_X$ lên tập đó.
4. Một ánh xạ là một đơn cấu khi và chỉ khi nó là đơn ánh, và là một toàn cấu khi và chỉ khi nó là toàn ánh.

Vậy $\mathsf{Asm}(\mathbb{A})$ có các giới hạn hữu hạn, và $|{-}|$ bảo toàn chúng.
:::

::: proof
*1.* Mỗi hàm $|X| \to \{ \ast \}$ có phần tử theo dõi $\mathsf{i}$, và chỉ có một hàm như vậy.

*2.* Theo @prop:eftp-programs, các phép chiếu có các phần tử theo dõi $\mathsf{p}_0$ và $\mathsf{p}_1$. Nếu $t$ theo dõi $f : Z \to X$ và $t'$ theo dõi $g : Z \to Y$, thì $\lambda^* c . \, \mathsf{p} \, (t \, c) \, (t' \, c)$ theo dõi $z \mapsto (f(z), g(z))$. Đây là hàm duy nhất mà hợp thành với hai phép chiếu lần lượt cho $f$ và $g$.

*3.* Phép bao hàm có phần tử theo dõi $\mathsf{i}$. Nếu $h : Z \to X$ thỏa mãn $f h = g h$, thì $h$ nhận giá trị trong tập con đó, và mỗi phần tử theo dõi của $h$ theo dõi ánh xạ mới.

*4.* Các ánh xạ đơn ánh là các đơn cấu và các ánh xạ toàn ánh là các toàn cấu, vì các ánh xạ là các hàm. Cho $f : X \to Y$ là một đơn cấu, và giả sử $f(x) = f(x')$. Chọn $b \in E_X(x)$ và $b' \in E_X(x')$. Hàm $\ast \mapsto x$ là một ánh xạ $1 \to X$, với phần tử theo dõi $\mathsf{k} \, b$, vì $\mathsf{k} \, b \, a = b$. Điều tương tự đúng cho $x'$. Hợp thành với $f$, hai ánh xạ đó trùng nhau, nên $x = x'$. Bây giờ cho $f$ là một toàn cấu. Cho $u, v : Y \to \nabla \{0, 1\}$ lần lượt là hàm nhận giá trị $1$ tại $y$ khi và chỉ khi $y \in f[|X|]$, và hàm hằng $1$. Cả hai đều là ánh xạ, và $u f = v f$. Vậy $u = v$, và $f$ là toàn ánh.
:::

::: example ex:eftp-nabla-not-iso (Đơn cấu và toàn cấu nhưng không phải đẳng cấu)
Hàm đồng nhất $\mathbb{N} \to \mathbb{N}$ là một ánh xạ $N \to \nabla \mathbb{N}$, với phần tử theo dõi $\mathsf{i}$. Theo phần 4, nó là một đơn cấu và một toàn cấu. Một ánh xạ theo chiều ngược lại sẽ cần một $t$ sao cho $t \, \mathsf{k} = \overline{n}$ với mỗi $n$, vì $\mathsf{k} \in E_{\nabla \mathbb{N}}(n)$. Khi đó $\overline{0} = \overline{1}$. Nhưng $\mathsf{p}_0 \overline{0} = \mathsf{tt}$ và $\mathsf{p}_0 \overline{1} = \mathsf{ff}$, và $\mathsf{tt} \ne \mathsf{ff}$ theo @lem:eftp-nontrivial. Vậy ánh xạ này không phải là một đẳng cấu.
:::

Trong một topos, mỗi đơn cấu đồng thời là toàn cấu đều là một đẳng cấu. Điều này suy ra từ phần 3 của @prop:etop-exactness, vì một toàn cấu hữu hiệu đồng thời là đơn cấu thì là một đẳng cấu. Vậy $\mathsf{Asm}(\mathbb{A})$ không phải là một topos. Ví dụ tiếp theo cho thấy một khiếm khuyết thứ hai, mà @sec:eftp-objects sửa chữa.

## Một quan hệ tương đương không có thương

Gọi $h : \mathbb{A} \to \{0, 1\}$ là hàm có $h(\mathsf{k}) = 0$, có $h(a) = 1$ nếu $a \ne \mathsf{k}$ và $a \, a = \mathsf{tt}$, và có $h(a) = 0$ trong các trường hợp còn lại. Không có phần tử $c$ nào thỏa mãn “$c \, a = \mathsf{tt}$ khi và chỉ khi $h(a) = h(\mathsf{k})$” với mọi $a$. Thật vậy, $\mathsf{k} \, \mathsf{k} \, b = \mathsf{k}$ với mỗi $b$, nên nếu $\mathsf{k} \, \mathsf{k} = \mathsf{k}$ thì $\mathsf{k} \, b = \mathsf{k}$ với mọi $b$. Khi đó $b = \mathsf{k} \, b \, c = \mathsf{k} \, c$ với mọi $b, c$, và $\mathbb{A}$ sẽ tầm thường. Vậy $\mathsf{k} \, \mathsf{k} \ne \mathsf{tt}$, và $c = \mathsf{k}$ không thỏa mãn điều kiện tại $a = \mathsf{k}$. Với $c \ne \mathsf{k}$, ta có $c \, c = \mathsf{tt}$ khi và chỉ khi $h(c) = 1 \ne h(\mathsf{k})$, nên $c$ không thỏa mãn điều kiện tại $a = c$.

Cho $R$ là assembly với $|R| = \mathbb{A} \times \mathbb{A}$ và $E_R(a, b) = \{ \mathsf{p} \, a \, (\mathsf{p} \, b \, w_{ab}) \}$, trong đó $w_{ab} = \mathsf{tt}$ nếu $h(a) = h(b)$ và $w_{ab} = \mathsf{ff}$ trong trường hợp ngược lại. Hàm $(a, b) \mapsto (a, b)$ là một đơn cấu $R \to U \times U$, với phần tử theo dõi $\lambda^* u . \, \mathsf{p} \, (\mathsf{p}_0 u) \, (\mathsf{p}_0 (\mathsf{p}_1 u))$.

::: example ex:eftp-no-quotient (Không phải một cặp hạt nhân)
$R$ là một quan hệ tương đương nội tại trên $U$ theo nghĩa của @def:gira-equivalence-relation. Một cặp ánh xạ $g_1, g_2 : T \to U$ phân tích qua $R$ khi có một phần tử tính $w_{g_1(x) g_2(x)}$ từ các phần tử hiện thực hóa của $x$. Với $g_1 = g_2$, giá trị đó là $\mathsf{tt}$. Việc đổi chỗ hai phần đầu của một phần tử hiện thực hóa cho tính đối xứng. Với tính bắc cầu, giá trị cho $(a, c)$ là $\mathsf{xn} \, w_{ab} \, w_{bc}$ với $\mathsf{xn} = \lambda^* u \, v . \, u \, v \, (v \, \mathsf{ff} \, \mathsf{tt})$.

Nhưng $R$ không phải là cặp hạt nhân của ánh xạ $q : U \to Q$ nào. Theo phần 2 và phần 3 của @prop:eftp-assemblies, cặp hạt nhân đó là kéo lùi của $q$ theo $q$. Nó có các phần tử hiện thực hóa $\mathsf{p} \, a \, b$. Một đẳng cấu trên $U \times U$ giữa nó và $R$ là hàm đồng nhất trên $\mathbb{A} \times \mathbb{A}$, vì các đơn cấu là đơn ánh. Giả sử $t$ là phần tử theo dõi của đẳng cấu đó. Khi đó $c = \lambda^* a . \, \mathsf{p}_1 (\mathsf{p}_1 (t \, (\mathsf{p} \, a \, \mathsf{k})))$ thỏa mãn $c \, a = w_{a \mathsf{k}}$, điều mà ta đã chỉ ra là không thể. Theo phần 4 của @prop:etop-exactness, một lần nữa $\mathsf{Asm}(\mathbb{A})$ không phải là một topos.
:::

## Các tập khiêm tốn

::: definition def:eftp-modest (Tập khiêm tốn, quan hệ tương đương bộ phận) {lean="none: chương này không có liên kết với Lean"}
Một assembly $X$ là một **tập khiêm tốn** (modest set) nếu $E_X(x) \cap E_X(x') = \varnothing$ mỗi khi $x \ne x'$. Một **quan hệ tương đương bộ phận** (partial equivalence relation) trên $\mathbb{A}$ là một quan hệ $\sim$ trên $\mathbb{A}$ có tính đối xứng và tính bắc cầu. *Miền* của nó là tập các $a$ sao cho $a \sim a$.
:::

Trong một tập khiêm tốn, một phần tử hiện thực hóa xác định phần tử mà nó hiện thực hóa. Vậy $N$, $U$ và $2$ là các tập khiêm tốn, và $\nabla Y$ là tập khiêm tốn chỉ khi $Y$ có nhiều nhất một phần tử. Một quan hệ tương đương bộ phận $\sim$ cho tập khiêm tốn có các phần tử là các lớp $[a]$ của miền, với $E([a]) = [a]$. Mỗi tập khiêm tốn $X$ đều sinh ra theo cách này, sai khác một đẳng cấu. Đặt $a \sim b$ khi $a, b \in E_X(x)$ với một $x$ nào đó. Khi đó $x \mapsto E_X(x)$ là một song ánh từ $|X|$ lên tập các lớp, và $\mathsf{i}$ theo dõi song ánh đó và ánh xạ ngược của nó. Các tập khiêm tốn mang các kiểu dữ liệu của lập trình: một dữ liệu là một phần tử của tập, và một phần tử hiện thực hóa là một mã của dữ liệu đó.

::: check chk:eftp-assemblies
Những hàm $f : \mathbb{N} \to \mathbb{N}$ nào là các ánh xạ $\nabla \mathbb{N} \to N$? Những hàm nào là các ánh xạ $N \to \nabla \mathbb{N}$? Bạn có thể dùng sự kiện rằng các hạng thức số khác nhau từng đôi một, đó là @exr:eftp-numerals.
:::
