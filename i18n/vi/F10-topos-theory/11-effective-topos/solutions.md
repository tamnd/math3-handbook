---
title: "Lời giải"
source: content/F10-topos-theory/11-effective-topos/solutions.md
source_hash: "72488f7c"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:eftp-opening
Phương trình $2 + 2 = 4$ đúng, nên mọi số đều hiện thực hóa nó. Phương trình $2 + 2 = 5$ sai, nên không có số nào hiện thực hóa nó. Một phần tử hiện thực hóa của $\exists n \, (n + n = 6)$ mã hóa một cặp gồm một số $m$ và một phần tử hiện thực hóa của $m + m = 6$. Chỉ có $m = 3$ làm cho phương trình đúng, nên các phần tử hiện thực hóa là các mã của các cặp $\langle 3, e \rangle$, với mọi số $e$.
:::

::: answer chk:eftp-pca
Theo các quy tắc 1 và 3, $\lambda^* x . \, x \, x = \mathsf{s} \, (\mathsf{s} \, \mathsf{k} \, \mathsf{k}) \, (\mathsf{s} \, \mathsf{k} \, \mathsf{k})$. Với biểu thức thứ hai, quy tắc 2 cho $\lambda^* y . \, x = \mathsf{k} \, x$, rồi các quy tắc 3, 2 và 1 cho $\lambda^* x . \, \mathsf{k} \, x = \mathsf{s} \, (\mathsf{k} \, \mathsf{k}) \, (\mathsf{s} \, \mathsf{k} \, \mathsf{k})$. Đây không phải là hạng thức $\mathsf{k}$. Nhưng theo @prop:eftp-combinatory-completeness, nó gửi $a, b$ đến $a$, như $\mathsf{k}$. Trong một đại số tổ hợp tử bộ phận, hai phần tử này có thể khác nhau.
:::

::: answer chk:eftp-algebras
Các quy tắc của $\Gamma_f$ là $\operatorname{cp}(2^n, f(n))$, và $e_{2^n} = \{ n \}$. Vậy $\Gamma_f \cdot b$ là tập các $f(n)$ có $\{ n \} \subseteq b$, tức là $f[b]$. Do đó $\Gamma_f \cdot \{1, 3\} = \{3, 7\}$ và $\Gamma_f \cdot \varnothing = \varnothing$.
:::

::: answer chk:eftp-assemblies
Một ánh xạ $\nabla \mathbb{N} \to N$ cần một $t$ có $t \, a = \overline{f(n)}$ với mọi $a$ và mọi $n$. Cố định $a$. Khi đó $\overline{f(n)}$ là cùng một phần tử với mọi $n$, và các hạng thức số khác nhau từng đôi một, nên $f$ là hàm hằng. Một hàm hằng $f$ có giá trị $m$ có phần tử theo dõi $\mathsf{k} \, \overline{m}$. Vậy các ánh xạ $\nabla \mathbb{N} \to N$ là các hàm hằng. Mỗi hàm là một ánh xạ $N \to \nabla \mathbb{N}$, với phần tử theo dõi $\mathsf{i}$.
:::

::: answer chk:eftp-tripos
Nếu $\phi(x) = \varnothing$, thì mỗi $c$ gửi mọi phần tử của $\phi(x)$ vào $\varnothing$, nên $\neg \phi(x) = \mathbb{A}$. Nếu $a \in \phi(x)$, thì không có $c$ nào có $c \, a \in \varnothing$, nên $\neg \phi(x) = \varnothing$. Phần tử $\lambda^* a \, c . \, c \, a$ hiện thực hóa $\phi \vdash \neg \neg \phi$: với $a \in \phi(x)$, tập $\neg \phi(x)$ là tập rỗng, nên $\lambda^* c . \, c \, a$ nằm trong $\neg \neg \phi(x)$. Chiều ngược lại không đúng. Một phần tử hiện thực hóa $d$ của $\neg \neg \phi \vdash \phi$ phải cho $d \, a \in \phi(x)$ với mỗi $a$, mỗi khi $\phi(x) \ne \varnothing$. Với $\phi(x) = \{ \mathsf{k} \}$ và $\phi(x') = \{ \mathsf{s} \}$, nó cho $d \, \mathsf{k} = \mathsf{k}$ và $d \, \mathsf{k} = \mathsf{s}$, trái với tính không tầm thường.
:::

::: answer chk:eftp-objects
Gọi $\sigma$ là phần tử hiện thực hóa tính đối xứng và $\tau$ là phần tử hiện thực hóa tính bắc cầu. Với $a \in \delta(x, x')$, ta có $\tau \, (\mathsf{p} \, a \, (\sigma a)) \in \delta(x, x) = E(x)$ và $\tau \, (\mathsf{p} \, (\sigma a) \, a) \in E(x')$. Vậy $\lambda^* a . \, \mathsf{p} \, (\tau \, (\mathsf{p} \, a \, (\sigma a))) \, (\tau \, (\mathsf{p} \, (\sigma a) \, a))$ hiện thực hóa $\delta(x, x') \vdash E(x) \wedge E(x')$. Vị từ $E$ là ngặt, với phần tử hiện thực hóa $\mathsf{i}$. Nó là ngoại diên: nếu $g$ là phần tử hiện thực hóa ở trên, thì $\lambda^* u . \, \mathsf{p}_1 (g \, (\mathsf{p}_1 u))$ hiện thực hóa $E(x) \wedge \delta(x, x') \vdash E(x')$. Mỗi vị từ ngặt $\phi$ có $\phi \vdash E$, nên $m_\phi \le m_E$ theo phần 2 của @lem:eftp-subobjects.
:::

::: answer chk:eftp-topos
Tập $p \Rightarrow q$ khác rỗng khi và chỉ khi $p = \varnothing$ hoặc $q \ne \varnothing$: nếu $p = \varnothing$ thì mỗi phần tử nằm trong nó, và nếu $b \in q$ thì $\mathsf{k} \, b$ nằm trong nó. Vậy $\delta_\Omega(p, q) \ne \varnothing$ khi và chỉ khi hai tập cùng rỗng hoặc cùng khác rỗng. Ánh xạ $\neg\neg$ không phải là ánh xạ đồng nhất. Để hai ánh xạ bằng nhau, cần một phần tử hiện thực hóa của $\neg \neg p \Rightarrow p$ dùng chung cho mọi $p$. Như trong @chk:eftp-tripos, các trường hợp $p = \{ \mathsf{k} \}$ và $p = \{ \mathsf{s} \}$ làm cho điều này không thể xảy ra. Sau $q$, hai ánh xạ trùng nhau, vì $q \Omega$ có hai phần tử.
:::

::: answer chk:eftp-sets-inside
Trong $N$, $U$ và $\nabla Y$, mỗi phần tử tồn tại, và hai phần tử chỉ bằng nhau khi chúng là một. Vậy $q N = \mathbb{N}$, $q U = \mathbb{A}$ và $q \nabla Y = Y$. Trong $\Omega$, $E(p) = \delta_\Omega(p, p)$ chứa $\mathsf{p} \, \mathsf{i} \, \mathsf{i}$, nên mỗi $p$ tồn tại, và theo @chk:eftp-topos, $q \Omega$ có hai lớp: tập rỗng, và các tập khác rỗng. Qua $q$, ánh xạ $N \to \nabla \mathbb{N}$ trở thành ánh xạ đồng nhất của $\mathbb{N}$. Phần tử theo dõi mà ánh xạ này thiếu không đóng vai trò gì trong $q$.
:::

::: answer chk:eftp-arithmetic
Phần tử $\lambda^* x . \, \mathsf{p} \, (\operatorname{succ} x) \, \mathsf{k}$ gửi $\overline{n}$ đến một cặp gồm $\overline{n + 1}$ và một phần tử hiện thực hóa của phương trình đúng $n + 1 = n + 1$. Với câu thứ hai, hãy lấy $\lambda^* x . \, \mathsf{p}_0 \, x \, (\mathsf{p} \, \mathsf{tt} \, \mathsf{k}) \, (\mathsf{p} \, \mathsf{ff} \, (\mathsf{p} \, (\mathsf{p}_1 x) \, \mathsf{k}))$. Trên $\overline{0}$, nó cho $\mathsf{p} \, \mathsf{tt} \, \mathsf{k}$. Trên $\overline{m + 1}$, nó cho $\mathsf{p} \, \mathsf{ff} \, (\mathsf{p} \, \overline{m} \, \mathsf{k})$, theo phần 3 của @prop:eftp-programs.
:::

## Bài tập

::: solution exr:eftp-skk
Theo tiên đề, $\mathsf{s} \, \mathsf{k} \, c \, a \simeq \mathsf{k} \, a \, (c \, a)$. Nếu $c \, a \downarrow$, biểu thức này bằng $a$. Với $c = \mathsf{s}$, phần tử $\mathsf{s} \, a$ có giá trị, vì $\mathsf{s} \, a \, b$ có giá trị. Với $c = \mathsf{k} \, \mathsf{k}$, ta có $\mathsf{k} \, \mathsf{k} \, a = \mathsf{k}$. Trong $\mathcal{K}_1$, gọi $c$ là một mã của hàm có miền xác định rỗng. Khi đó $c \, a$ không có giá trị, nên $\mathsf{k} \, a \, (c \, a)$ không có giá trị.
:::

::: solution exr:eftp-and-swap
Phần tử $\lambda^* u . \, \mathsf{p} \, (\mathsf{p}_1 u) \, (\mathsf{p}_0 u)$ gửi $\mathsf{p} \, a \, b$ đến $\mathsf{p} \, b \, a$, nên nó hiện thực hóa dãy suy diễn thứ nhất. Phần tử $\lambda^* u . \, \operatorname{case}(\mathsf{p}_0 u, \ \mathsf{p} \, \mathsf{ff} \, (\mathsf{p}_1 u), \ \mathsf{p} \, \mathsf{tt} \, (\mathsf{p}_1 u))$ gửi $\mathsf{p} \, \mathsf{tt} \, a$ đến $\mathsf{p} \, \mathsf{ff} \, a$ và gửi $\mathsf{p} \, \mathsf{ff} \, b$ đến $\mathsf{p} \, \mathsf{tt} \, b$, theo @prop:eftp-programs. Không hạng thức nào trong hai hạng thức này nhắc đến $\phi$ hay $\psi$.
:::

::: solution exr:eftp-nabla-two
Một phần tử theo dõi $t$ của $f \colon \nabla \{0, 1\} \to 2$ có $t \, a \in E_2(f(y))$ với mọi $a$ và $y$. Nếu $f(0) \ne f(1)$, thì $t \, \mathsf{k}$ vừa là $\mathsf{tt}$ vừa là $\mathsf{ff}$, điều này sai. Hai hàm hằng có các phần tử theo dõi $\mathsf{k} \, \mathsf{tt}$ và $\mathsf{k} \, \mathsf{ff}$. Vậy có hai ánh xạ $\nabla \{0, 1\} \to 2$. Cả bốn hàm đều là các ánh xạ $2 \to \nabla \{0, 1\}$, với phần tử theo dõi $\mathsf{i}$. Một đẳng cấu là một song ánh trên các tập, và không có song ánh nào là hàm hằng, nên hai assembly này không đẳng cấu với nhau.
:::

::: solution exr:eftp-per-mod3
Quan hệ đồng dư có tính đối xứng và tính bắc cầu, và miền của nó là $\mathbb{N}$. Tập khiêm tốn có các lớp $[0], [1], [2]$, với $E([j])$ là tập các số $n \equiv j$. Hàm $[j] \mapsto j$ có phần tử theo dõi là một mã của hàm $n \mapsto n \bmod 3$, một hàm tính được. Hàm ngược $j \mapsto [j]$ của nó có phần tử theo dõi $\mathsf{i}$. Vậy hai assembly này đẳng cấu với nhau.
:::

::: solution exr:eftp-total-commutative
Vì $\mathsf{i} \, a = a$, ta có $\mathsf{i} \, \mathsf{k} = \mathsf{k}$, và theo giả thiết $\mathsf{k} \, \mathsf{i} = \mathsf{k}$. Vậy $\mathsf{k} \, b = \mathsf{k} \, \mathsf{i} \, b = \mathsf{i}$ với mỗi $b$. Khi đó với mọi $a$ và $b$, ta có $a = \mathsf{k} \, a \, b = \mathsf{i} \, b = b$. Vậy $\mathbb{A}$ có đúng một phần tử.
:::

::: solution exr:eftp-numerals
Giả sử $n < m$ và $\overline{n} = \overline{m}$. Theo phần 3 của @prop:eftp-programs, khi áp dụng $n$ lần phần tử $\mathsf{p}_1$, từ $\overline{n}$ ta được $\overline{0}$ và từ $\overline{m}$ ta được $\overline{m - n}$. Vậy $\overline{0} = \overline{m - n}$. Bây giờ $\mathsf{p}_0$ cho $\mathsf{tt} = \mathsf{ff}$, trái với @lem:eftp-nontrivial.
:::

::: solution exr:eftp-halting
Theo @prop:eftp-arithmetic và các quy tắc của Kleene, một phần tử hiện thực hóa $c$ của câu này có $c \, \overline{n} \in \rho(H(n) \vee \neg H(n))$ với mỗi $n$. Theo @chk:eftp-tripos, $\mathsf{p}_0 (c \, \overline{n}) = \mathsf{tt}$ nếu $n \, n \downarrow$ và $= \mathsf{ff}$ trong trường hợp ngược lại. Theo sự kiện 2 của @sec:eftp-algebras, có một chương trình tính $\overline{n}$ từ $n$ rồi tính giá trị này. Vậy chương trình ấy quyết định tập dừng $\{ n : n \, n \downarrow \}$, mà không chương trình nào quyết định được [@rogers1967]. Với một $n$ cố định, logic cổ điển trong siêu lý thuyết nói rằng $n \, n \downarrow$ hoặc không. Trong trường hợp thứ nhất, $\mathsf{p} \, \mathsf{tt} \, 0$ là một phần tử hiện thực hóa, và trong trường hợp thứ hai, $\mathsf{p} \, \mathsf{ff} \, 0$ là một phần tử hiện thực hóa.
:::

::: solution exr:eftp-mono-epi
Hàm $j$ là đơn ánh và toàn ánh, nên theo @prop:eftp-assemblies, nó là một đơn cấu và là một toàn cấu trong $\mathsf{Asm}(\mathbb{A})$. Một ánh xạ là một đơn cấu khi và chỉ khi cặp hạt nhân của nó có hai phép chiếu bằng nhau. Theo @prop:eftp-assemblies-embed, hàm tử $I$ bảo toàn các giới hạn hữu hạn, nên $I j$ là một đơn cấu. Nếu $I j$ là một toàn cấu, thì nó sẽ là một đẳng cấu, vì một topos là cân bằng (@prop:etop-balanced). Một hàm tử đầy đủ và trung thành phản ánh các đẳng cấu, nên $j$ sẽ là một đẳng cấu. Điều này mâu thuẫn với @ex:eftp-nabla-not-iso.
:::

::: solution exr:eftp-induction
Đặt $\mathrm{add} = \lambda^* u . \, \mathsf{r} \, (\mathsf{p}_0 u) \, (\lambda^* m \, b . \, \operatorname{succ} b) \, (\mathsf{p}_1 u)$. Ta chỉ ra rằng $\mathrm{add} \, (\mathsf{p} \, \overline{a} \, \overline{b}) = \overline{a + b}$ bằng quy nạp theo $b$, với phần 5 của @prop:eftp-programs. Với $b = 0$, giá trị là $\overline{a}$. Với $b + 1$, giá trị là $\operatorname{succ} \overline{a + b} = \overline{a + b + 1}$. Sau đó đặt $\mathrm{mul} = \lambda^* u . \, \mathsf{r} \, \overline{0} \, (\lambda^* m \, c . \, \mathrm{add} \, (\mathsf{p} \, c \, (\mathsf{p}_0 u))) \, (\mathsf{p}_1 u)$. Phép quy nạp như trên cho $\overline{0}$ với $b = 0$ và cho $\overline{ab + a}$ với $b + 1$.
:::

::: solution exr:eftp-markov
Đặt
$$
\mu = \mathsf{z} \, (\lambda^* h \, d \, n . \, \operatorname{case}(\mathsf{p}_0 (d \, n), \ \mathsf{p} \, n \, (\mathsf{p}_1 (d \, n)), \ h \, d \, (\operatorname{succ} n))).
$$
Theo phần 4 của @prop:eftp-programs, $\mu \, d \, \overline{n}$ trả về $\mathsf{p} \, \overline{n} \, (\mathsf{p}_1 (d \, \overline{n}))$ nếu $\mathsf{p}_0 (d \, \overline{n}) = \mathsf{tt}$, và tiếp tục với $\mu \, d \, \overline{n + 1}$ trong trường hợp ngược lại. Phần tử hiện thực hóa là $\lambda^* u . \, \mu \, (\mathsf{p}_0 u) \, \overline{0}$.

Giả sử $u = \mathsf{p} \, d \, e$ hiện thực hóa vế trái của phép kéo theo. Theo các quy tắc của Kleene, $d \, \overline{n}$ là $\mathsf{p} \, \mathsf{tt} \, a$ với $a \in \rho(R(n))$, hoặc là $\mathsf{p} \, \mathsf{ff} \, b$ với $b \in \rho(\neg R(n))$, và khi đó $n \notin R$. Nếu phép tìm kiếm dừng tại $n$, kết quả hiện thực hóa $\exists n \, R(n)$. Còn phải thấy rằng phép tìm kiếm dừng. Vì $e$ hiện thực hóa $\neg\neg \exists n \, R(n)$, tập các phần tử hiện thực hóa của $\exists n \, R(n)$ khác rỗng, theo @chk:eftp-tripos. Vậy có một $n_0$ nằm trong $R$, và nhãn tại $n_0$ là $\mathsf{tt}$. Bước này dùng logic cổ điển: từ “tập này khác rỗng” ta kết luận rằng có một $n_0$, nhưng ta không biết $n_0$. Phần tử hiện thực hóa không dùng $n_0$; nó tìm kiếm.
:::

::: solution exr:eftp-choice
1. Theo các quy tắc của Kleene, với mỗi $n$ ta có $c \, \overline{n} = \mathsf{p} \, \overline{m} \, a$ với $a \in \rho(R(n, m))$. Các hạng thức số khác nhau từng đôi một (@exr:eftp-numerals), nên $m$ được xác định; ta gọi nó là $f(n)$. Khi đó $\lambda^* x . \, \mathsf{p}_0 (c \, x)$ là một phần tử theo dõi của $f$, và $\lambda^* x . \, \mathsf{p}_1 (c \, x)$ hiện thực hóa $\forall n \, R(n, f(n))$.
2. Theo @cor:intl-internal-choice, tiên đề chọn nội tại sẽ làm cho $\mathsf{RT}(\mathbb{A})$ là một topos Boole. Theo @prop:eftp-no-decider, nó không là một topos Boole. Vậy tiên đề chọn không đúng.
3. Phần 1 là tiên đề chọn chỉ cho riêng vật $N$. Nó đúng vì mỗi số có đúng một phần tử hiện thực hóa, mà một chương trình đọc được. Chứng minh của @thm:intl-diaconescu áp dụng tiên đề chọn cho toàn cấu lên vật các tập con có phần tử của $2$, tại hai tập con $U_0$ và $U_1$ phụ thuộc vào $p \colon \Omega$. Một phần tử hiện thực hóa của một tập con như vậy không cho một chương trình biết đó là tập con nào, nên phần 1 không áp dụng được ở đó.
:::

::: solution exr:eftp-graph-decidable
Đặt $g(n) = 0$ khi $n \in A$ và $g(n) = 1$ trong trường hợp ngược lại. Theo phần 2 của @thm:eftp-functions, có một $t$ có $t \, \overline{n} = \overline{g(n)}$. Đặt $c = \lambda^* x . \, \mathsf{p} \, (\mathsf{p}_0 (t \, x)) \, \mathsf{k}$. Với $n \in A$, ta có $c \, \overline{n} = \mathsf{p} \, \mathsf{tt} \, \mathsf{k}$, và $\mathsf{k} \in \rho(A(n))$. Với $n \notin A$, ta có $c \, \overline{n} = \mathsf{p} \, \mathsf{ff} \, \mathsf{k}$, và $\rho(\neg A(n))$ là toàn bộ đại số. Vậy $c$ là một phần tử hiện thực hóa, và câu này hằng đúng theo @prop:eftp-arithmetic. Trong $\mathsf{Eff}$, tập dừng không có $c$ nào như vậy, vì ở đó các ánh xạ $N \to N$ đều tính được.
:::

::: solution exr:eftp-exponentials
Mỗi ánh xạ có một phần tử theo dõi, nên $Y^X$ là một assembly. Phép lấy giá trị $(f, x) \mapsto f(x)$ có phần tử theo dõi $\lambda^* u . \, \mathsf{p}_0 u \, (\mathsf{p}_1 u)$. Giả sử $g \colon Z \times X \to Y$ có phần tử theo dõi $c$. Ánh xạ chuyển vị $z \mapsto g(z, -)$ của nó có phần tử theo dõi $\lambda^* d \, a . \, c \, (\mathsf{p} \, d \, a)$, vì $\lambda^* a . \, c \, (\mathsf{p} \, d \, a)$ là một phần tử theo dõi của $g(z, -)$ khi $d \in E_Z(z)$. Ánh xạ chuyển vị là hàm duy nhất mà hợp với phép lấy giá trị cho $g$. Giả sử $Y$ là một tập khiêm tốn và $t$ là phần tử theo dõi của cả $f$ và $f'$. Chọn $a \in E_X(x)$. Khi đó $t \, a \in E_Y(f x) \cap E_Y(f' x)$, nên $f x = f' x$ với mỗi $x$.
:::

::: solution exr:eftp-modest-products
1. Lấy $a \in E_P(x) \cap E_P(x')$. Với mỗi $j$, chọn $b \in E_J(j)$. Khi đó $a \, b \in E_{X_j}(x_j) \cap E_{X_j}(x'_j)$, nên $x_j = x'_j$, vì $X_j$ là một tập khiêm tốn. Vậy $x = x'$.
2. Nếu $c$ là một phần tử theo dõi của $g \colon Z \to P$, thì $c \, d \in E_P(g z)$ khi $d \in E_Z(z)$, nên $c$ là một phần tử theo dõi chung của các hàm $g_j(z) = (g z)_j$. Ngược lại, gọi $c$ là một phần tử theo dõi chung, và đặt $c' = \lambda^* d \, b . \, c \, d \, b$. Khi đó $c' \, d \downarrow$ và $c' \, d \, b \simeq c \, d \, b \in E_{X_j}(g_j z)$. Vậy $c' \, d \in E_P((g_j z)_j)$. Do đó họ này nằm trong $|P|$, và $z \mapsto (g_j z)_j$ là một ánh xạ với phần tử theo dõi $c'$. Hai phép chuyển này là ngược của nhau. Ta dùng $c'$ thay cho $c$ vì $c \, d$ có thể không có giá trị khi $|J|$ là tập rỗng.
3. Lấy $x \in |P|$ và $a \in E_P(x)$. Vì $\mathsf{k} \in E_J(j)$ với mọi $j$, ta có $a \, \mathsf{k} \in E_Y(x_j)$ với mọi $j$. Vì $Y$ là một tập khiêm tốn, $x$ là họ hằng. Ngược lại, nếu $e \in E_Y(y)$, thì $\mathsf{k} \, e$ thuộc $E_P$ của họ hằng $y$. Vậy $y \mapsto (y)_j$ là một song ánh $|Y| \to |P|$, với phần tử theo dõi $\mathsf{k}$. Với một $j_0 \in J_0$ cố định, ánh xạ ngược $x \mapsto x_{j_0}$ của nó có phần tử theo dõi $\lambda^* a . \, a \, \mathsf{k}$. Vậy $P \cong Y$.
4. Mỗi $x \colon \{0, 1\} \to \{0, 1\}$ có $\mathsf{k} \, \mathsf{k} \in E_P(x)$, vì $\mathsf{k} \, \mathsf{k} \, b \downarrow$ với mọi $b$. Vậy $|P|$ có bốn phần tử và $|Y|$ có hai phần tử. Một đẳng cấu là một song ánh, nên $P \not\cong Y$. Chứng minh của phần 3 dùng tính khiêm tốn để làm cho $x$ là họ hằng.

Vậy một tích của các tập khiêm tốn trên một assembly lại là một tập khiêm tốn, ngay cả khi $|J|$ lớn. Trên $\nabla J_0$, tích của một họ hằng đẳng cấu với thành viên chung của họ ấy. Đây là điểm khởi đầu của phạm trù nhỏ đầy đủ của các tập khiêm tốn [@hyland1988].
:::

::: solution exr:eftp-lean
Cấu trúc dùng `Option` để phép áp dụng vẫn chỉ xác định bộ phận. Tiên đề cho $\mathsf{k}$ nói rằng hai bước của $\mathsf{k} \, a \, b$ thành công với giá trị $a$; các tiên đề cho $\mathsf{s}$ nói điều tương tự cho $\mathsf{s} \, a \, b$ và $\mathsf{s} \, a \, b \, c$. Bổ đề `k_some` lấy giá trị của $\mathsf{k} \, a$ ra từ tiên đề thứ nhất. Định lý `completeness` là phép quy nạp của @prop:eftp-combinatory-completeness, với cùng ba trường hợp. Khẳng định đầu tiên của nó nói rằng phép trừu tượng hóa có cùng một giá trị với mỗi giá trị của biến, vì biến không xuất hiện trong nó. Chúng tôi đã biên dịch tệp này với Lean 4.36.0, không có lệnh `import` nào, trên máy thử nghiệm của chúng tôi.

```lean
structure PCA where
  C : Type
  ap : C → C → Option C
  k : C
  s : C
  k_ax : ∀ a b, (ap k a).bind (fun f => ap f b) = some a
  s_def : ∀ a b, ((ap s a).bind (fun f => ap f b)).isSome
  s_ax : ∀ a b c,
    ((ap s a).bind (fun f => ap f b)).bind (fun g => ap g c)
      = (ap a c).bind (fun x => (ap b c).bind (fun y => ap x y))

namespace PCA

inductive Term (C : Type) where
  | var : Term C
  | const : C → Term C
  | app : Term C → Term C → Term C

variable (A : PCA)

def eval : Term A.C → A.C → Option A.C
  | .var, x => some x
  | .const c, _ => some c
  | .app t u, x => (eval t x).bind fun f => (eval u x).bind fun a => A.ap f a

def abs : Term A.C → Term A.C
  | .var => .app (.app (.const A.s) (.const A.k)) (.const A.k)
  | .const c => .app (.const A.k) (.const c)
  | .app t u => .app (.app (.const A.s) (abs t)) (abs u)

theorem k_some (a : A.C) : ∃ g, A.ap A.k a = some g ∧ ∀ b, A.ap g b = some a := by
  cases h : A.ap A.k a with
  | none =>
    have := A.k_ax a a
    rw [h] at this
    simp at this
  | some g =>
    refine ⟨g, rfl, fun b => ?_⟩
    have := A.k_ax a b
    rw [h] at this
    simpa using this

theorem s_some (a b : A.C) : ∃ f, (A.ap A.s a).bind (fun g => A.ap g b) = some f :=
  Option.isSome_iff_exists.mp (A.s_def a b)

theorem completeness (t : Term A.C) :
    ∃ f, (∀ x, A.eval (A.abs t) x = some f) ∧ ∀ a, A.ap f a = A.eval t a := by
  induction t with
  | var =>
    obtain ⟨f, hf⟩ := A.s_some A.k A.k
    refine ⟨f, fun x => ?_, fun a => ?_⟩
    · simpa [abs, eval] using hf
    · have h := A.s_ax A.k A.k a
      rw [hf] at h
      obtain ⟨g, hg, hg'⟩ := A.k_some a
      simp [hg, hg'] at h
      simpa [eval] using h
  | const c =>
    obtain ⟨g, hg, hg'⟩ := A.k_some c
    refine ⟨g, fun x => ?_, fun a => ?_⟩
    · simp [abs, eval, hg]
    · simp [eval, hg']
  | app t u iht ihu =>
    obtain ⟨f1, hf1, ht⟩ := iht
    obtain ⟨f2, hf2, hu⟩ := ihu
    obtain ⟨f, hf⟩ := A.s_some f1 f2
    refine ⟨f, fun x => ?_, fun a => ?_⟩
    · simpa [abs, eval, hf1, hf2] using hf
    · have h := A.s_ax f1 f2 a
      rw [hf] at h
      simpa [eval, ht, hu] using h

end PCA
```
:::
