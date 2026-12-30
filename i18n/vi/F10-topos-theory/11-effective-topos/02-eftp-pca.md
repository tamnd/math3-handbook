---
title: "Các đại số tổ hợp tử bộ phận"
source: content/F10-topos-theory/11-effective-topos/02-eftp-pca.md
source_hash: "f9ebd622"
translator: agent
reviewed_by: ""
---

Một chương trình nhận một đầu vào và chạy. Nó có thể dừng với một đầu ra, hoặc có thể chạy mãi mãi. Ta mô hình hóa cả các chương trình lẫn dữ liệu của chúng bằng một tập $\mathbb{A}$ với một phép toán bộ phận là phép áp dụng. Với $a, b \in \mathbb{A}$, kết quả $a \, b$ là đầu ra của chương trình $a$ trên đầu vào $b$, nếu có đầu ra đó.

## Các biểu thức và giá trị của chúng

Cho $\mathbb{A}$ là một tập với một ánh xạ bộ phận $\mathbb{A} \times \mathbb{A} \to \mathbb{A}$, $(a, b) \mapsto a \, b$, xác định trên một tập con của $\mathbb{A} \times \mathbb{A}$. Các *biểu thức* trên $\mathbb{A}$ được dựng từ các biến và các phần tử của $\mathbb{A}$ bằng phép áp dụng. Ta viết $e_1 e_2 e_3$ thay cho $(e_1 e_2) e_3$. Một biểu thức đóng, tức là một biểu thức không có biến, có một giá trị hoặc không có giá trị nào, theo phép đệ quy sau. Một phần tử $a$ có giá trị $a$. Biểu thức $e e'$ có một giá trị khi $e$ có một giá trị $a$, $e'$ có một giá trị $b$, và $a \, b$ xác định; khi đó giá trị của nó là $a \, b$.

Ta dùng ba ký hiệu. Ta viết $e \downarrow$ khi $e$ có một giá trị. Ta viết $e \simeq e'$ nếu $e \downarrow$ khi và chỉ khi $e' \downarrow$, và hai giá trị bằng nhau khi chúng tồn tại. Một đẳng thức $e = e'$ có nghĩa là cả hai vế đều có giá trị và các giá trị đó bằng nhau. Vậy một biểu thức không có giá trị thì không bằng biểu thức nào, nhưng $e \simeq e$ đúng với mỗi $e$. Nếu $e \simeq e_1$ và $e' \simeq e_1'$, thì $e e' \simeq e_1 e_1'$, theo phép đệ quy.

::: definition def:eftp-pca (Đại số tổ hợp tử bộ phận) {lean="none: chương này không có liên kết với Lean"}
Một **đại số tổ hợp tử bộ phận** (partial combinatory algebra) là một tập $\mathbb{A}$ với một phép áp dụng bộ phận và hai phần tử $\mathsf{k}, \mathsf{s} \in \mathbb{A}$ sao cho với mọi $a, b, c \in \mathbb{A}$:
$$ \mathsf{k} \, a \, b = a , \qquad \mathsf{s} \, a \, b \downarrow , \qquad \mathsf{s} \, a \, b \, c \simeq a \, c \, (b \, c) . $$
Nó là *không tầm thường* nếu $\mathsf{k} \ne \mathsf{s}$. Nó là *toàn phần* nếu $a \, b$ xác định với mọi $a, b$.
:::

Đẳng thức thứ nhất chứa khẳng định $\mathsf{k} \, a \, b \downarrow$, nên cũng có $\mathsf{k} \, a \downarrow$. Đặt $\mathsf{i} = \mathsf{s} \, \mathsf{k} \, \mathsf{k}$. Khi đó $\mathsf{i} \, a \simeq \mathsf{k} \, a \, (\mathsf{k} \, a) = a$ với mỗi $a$. Ta định nghĩa các *giá trị chân lý* $\mathsf{tt} = \mathsf{k}$ và $\mathsf{ff} = \mathsf{k} \, \mathsf{i}$. Khi đó $\mathsf{tt} \, a \, b = a$ và $\mathsf{ff} \, a \, b = \mathsf{i} \, b = b$.

::: lemma lem:eftp-nontrivial (Ba dạng của tính không tầm thường) {lean="none: chương này không có liên kết với Lean"}
Với một đại số tổ hợp tử bộ phận $\mathbb{A}$, các điều kiện sau là tương đương.

1. $\mathsf{k} \ne \mathsf{s}$.
2. $\mathbb{A}$ có ít nhất hai phần tử.
3. $\mathsf{tt} \ne \mathsf{ff}$.
:::

::: proof
Từ điều kiện 1 suy ra ngay điều kiện 2. Giả sử điều kiện 2 đúng, và giả sử $\mathsf{k} = \mathsf{k} \, \mathsf{i}$. Khi đó với mọi $a, b$ ta có $a = \mathsf{k} \, a \, b = \mathsf{k} \, \mathsf{i} \, a \, b = \mathsf{i} \, b = b$, trái với điều kiện 2. Vậy điều kiện 3 đúng.

Bây giờ giả sử điều kiện 3 đúng, và giả sử $\mathsf{k} = \mathsf{s}$. Với mọi $a, b, c$, các tiên đề cho $a \, c = \mathsf{k} \, a \, b \, c = \mathsf{s} \, a \, b \, c \simeq a \, c \, (b \, c)$. Lấy $a = b = \mathsf{k}$. Khi đó $\mathsf{k} \, c = \mathsf{k} \, c \, (\mathsf{k} \, c) = c$ với mỗi $c$. Vậy $a \, b = \mathsf{k} \, a \, b = a$ với mọi $a, b$, và do đó $b = \mathsf{i} \, b = \mathsf{i}$ với mỗi $b$. Vậy $\mathbb{A} = \{ \mathsf{i} \}$ và $\mathsf{tt} = \mathsf{ff}$, trái với điều kiện 3. Vậy điều kiện 1 đúng.
:::

## Phép trừu tượng hóa

Cho $x$ là một biến và $e$ là một biểu thức. Ta định nghĩa một biểu thức $\lambda^* x . \, e$ bằng đệ quy theo $e$:

1. $\lambda^* x . \, x = \mathsf{s} \, \mathsf{k} \, \mathsf{k}$;
2. $\lambda^* x . \, c = \mathsf{k} \, c$, nếu $c$ là một phần tử của $\mathbb{A}$ hoặc là một biến khác $x$;
3. $\lambda^* x . \, (e_1 e_2) = \mathsf{s} \, (\lambda^* x . \, e_1) \, (\lambda^* x . \, e_2)$.

Với nhiều biến, $\lambda^* x_1 \dots x_n . \, e$ là $\lambda^* x_1 . \, (\lambda^* x_2 \dots x_n . \, e)$. Ta viết $e[a/x]$ cho kết quả của việc đặt $a$ vào chỗ của mỗi $x$ trong $e$. Một phép quy nạp ngắn theo $e$ cho thấy các biến của $\lambda^* x . \, e$ là các biến của $e$ khác $x$. Phép quy nạp đó cũng cho thấy, với một biến $y \ne x$ và một phần tử $b$, rằng
$$ (\lambda^* x . \, e)[b/y] = \lambda^* x . \, (e[b/y]) \tag{1} $$
theo nghĩa hai vế là cùng một biểu thức. Trong quy tắc 2 với $c = y$, cả hai vế của (1) đều là $\mathsf{k} \, b$.

::: proposition prop:eftp-combinatory-completeness (Tính đầy đủ tổ hợp) {lean="none: chương này không có liên kết với Lean"}
Cho $\mathbb{A}$ là một đại số tổ hợp tử bộ phận, và cho $e$ là một biểu thức có các biến nằm trong số các biến phân biệt $x_1, \dots, x_n$, với $n \ge 1$. Khi đó với mọi $a_1, \dots, a_n \in \mathbb{A}$:

1. $(\lambda^* x_1 \dots x_n . \, e) \, a_1 \dots a_j \downarrow$ với mỗi $j < n$; với $j = 0$ điều này nói rằng bản thân phép trừu tượng hóa có một giá trị;
2. $(\lambda^* x_1 \dots x_n . \, e) \, a_1 \dots a_n \simeq e[a_1/x_1, \dots, a_n/x_n]$.
:::

::: proof
Trước hết cho $n = 1$ và $x = x_1$, nên $e$ không có biến nào ngoài $x$, và cho $a \in \mathbb{A}$. Ta chứng minh bằng quy nạp theo $e$ rằng $\lambda^* x . \, e$ có một giá trị $f$ với $f \, a \simeq e[a/x]$. Nếu $e = x$, thì $\mathsf{s} \, \mathsf{k} \, \mathsf{k} = \mathsf{i}$ có một giá trị và $\mathsf{i} \, a = a$. Nếu $e$ là một phần tử $c$, thì $\mathsf{k} \, c$ có một giá trị và $\mathsf{k} \, c \, a = c$. Nếu $e = e_1 e_2$, giả thiết quy nạp cho các giá trị $f_1, f_2$ của $\lambda^* x . \, e_i$ với $f_i \, a \simeq e_i[a/x]$. Tiên đề cho $\mathsf{s} \, f_1 \, f_2 \downarrow$, và
$$ \mathsf{s} \, f_1 \, f_2 \, a \simeq f_1 \, a \, (f_2 \, a) \simeq e_1[a/x] \, e_2[a/x] , $$
và đây chính là biểu thức $e[a/x]$.

Với $n > 1$, đặt $g = \lambda^* x_2 \dots x_n . \, e$. Biến duy nhất của nó là $x_1$, nên theo trường hợp $n = 1$, biểu thức $\lambda^* x_1 . \, g$ có một giá trị, và phép áp dụng giá trị đó vào $a_1$ là $\simeq g[a_1/x_1]$. Theo (1), $g[a_1/x_1] = \lambda^* x_2 \dots x_n . \, (e[a_1/x_1])$, và biểu thức này có $n - 1$ biến. Phép quy nạp theo $n$ cho cả hai khẳng định.
:::

Tính chất này được gọi là **tính đầy đủ tổ hợp** (combinatory completeness). Ta không bao giờ dùng quy tắc 2 cho một biểu thức hợp thành không chứa $x$. Lý do là phép áp dụng chỉ xác định bộ phận. Đặt $\omega = \mathsf{s} \, \mathsf{i} \, \mathsf{i}$, khi đó $\omega \, a \simeq a \, a$. Trong một số đại số, $\omega \, \omega$ không có giá trị. Khi đó $\mathsf{k} \, (\omega \, \omega)$ không có giá trị, trong khi $\lambda^* x . \, (\omega \, \omega) = \mathsf{s} \, (\mathsf{k} \, \omega) \, (\mathsf{k} \, \omega)$ của ta có một giá trị. Cũng vì lý do đó, (1) và mệnh đề trên đúng cho các phần tử $b$ và $a_i$, không đúng cho các biểu thức. Chẳng hạn, $(\lambda^* x . \, \mathsf{k}) \, (\omega \, \omega)$ không có giá trị, nhưng $\mathsf{k}[\omega \omega / x] = \mathsf{k}$ có một giá trị. Vì vậy ta chỉ đặt các phần tử vào chỗ của các biến.

Gói `examples/F10/realizers` tính toán với các hạng thức dựng từ $\mathsf{k}$ và $\mathsf{s}$, bằng các bước $\mathsf{k} \, a \, b \to a$ và $\mathsf{s} \, a \, b \, c \to a \, c \, (b \, c)$. Nó rút gọn theo thứ tự chuẩn tắc (normal order), là cách rút gọn tìm ra dạng chuẩn tắc của một hạng thức khi hạng thức đó có dạng chuẩn tắc. Theo định lý Church-Rosser, một hạng thức có nhiều nhất một dạng chuẩn tắc [@barendregt1984]. Vậy gói này tính toán trong đại số của các hạng thức đóng, sai khác quan hệ bằng nhau mà các bước sinh ra. Ở đó phép áp dụng là toàn phần, và $\mathsf{k} \ne \mathsf{s}$. Riêng các dạng chuẩn tắc không tạo thành một đại số tổ hợp tử bộ phận: với một số $a, b, c$, hạng thức $\mathsf{s} \, a \, b \, c$ có một dạng chuẩn tắc còn $a \, c$ không có. Gói này báo rằng $\omega \, \omega$ không có giá trị, vì $\omega \, \omega$ không có dạng chuẩn tắc. Hàm `Abstract` đi theo ba quy tắc; một hạng thức đóng ở dạng chuẩn tắc được tính là một phần tử.

```go file=examples/F10/realizers/realizers.go region=abstract
// Abstract returns <x>e by the three rules of the text: <x>x = s k k,
// <x>c = k c for a variable c other than x or an element c, and
// <x>(e e') = s (<x>e) (<x>e'). An element is a term without variables in
// normal form. It never uses k e for another e without x: that e may have
// no value.
func Abstract(x string, e *Term) *Term {
    switch {
    case e.Atom == x:
        return Ap(S, K, K)
    case e.Atom != "" || IsElement(e):
        return Ap(K, e)
    }
    return Ap(S, Abstract(x, e.L), Abstract(x, e.R))
}

// IsElement reports whether t has no variables and is in normal form.
func IsElement(t *Term) bool {
    if !closed(t) {
        return false
    }
    _, step := Step(t)
    return !step
}

func closed(t *Term) bool {
    if t.Atom != "" {
        return t.Atom == "k" || t.Atom == "s"
    }
    return closed(t.L) && closed(t.R)
}

// Lam abstracts the variables from the last to the first, so that
// Lam(e, "x", "y") is <x>(<y>e).
func Lam(e *Term, xs ...string) *Term {
    for i := len(xs) - 1; i >= 0; i-- {
        e = Abstract(xs[i], e)
    }
    return e
}
```

@fig:eftp-reduction cho thấy hai phép tính theo các quy tắc. Hạng thức $\mathsf{s} \, (\mathsf{k} \, f) \, (\mathsf{s} \, \mathsf{k} \, \mathsf{k})$ là $\lambda^* x . \, f x$, và khi áp dụng vào $x$ nó rút gọn về $f x$.

::: figure fig:eftp-reduction {fig=f10-eftp-reduction width=0.85}
Hai phép rút gọn theo các quy tắc của $\mathsf{k}$ và $\mathsf{s}$, mỗi mũi tên được ghi quy tắc của nó. Bên trái: $\mathsf{s} \, \mathsf{k} \, \mathsf{k} \, a$ rút gọn về $a$. Bên phải: $(\lambda^* x . \, f x) \, x$, viết bằng $\mathsf{k}$ và $\mathsf{s}$, rút gọn về $f x$ trong bốn bước. Chương trình rút gọn cả hai hạng thức theo thứ tự chuẩn tắc và kiểm tra các kết quả.
:::

## Các chương trình

Với phép trừu tượng hóa, ta có thể viết các chương trình như trong một ngôn ngữ lập trình. Đặt
$$ \begin{aligned} \mathsf{p} &= \lambda^* x \, y \, z . \, z \, x \, y , & \mathsf{p}_0 &= \lambda^* u . \, u \, \mathsf{k} , & \mathsf{p}_1 &= \lambda^* u . \, u \, \mathsf{ff} , \\ \overline{0} &= \mathsf{i} , & \overline{n + 1} &= \mathsf{p} \, \mathsf{ff} \, \overline{n} , & \operatorname{succ} &= \lambda^* x . \, \mathsf{p} \, \mathsf{ff} \, x . \end{aligned} $$
Các phần tử $\overline{n}$ là các *hạng thức số*. Với các biểu thức đóng $e_1, e_2$, đặt $\operatorname{case}(b, e_1, e_2) = b \, (\lambda^* d . \, e_1) \, (\lambda^* d . \, e_2) \, \mathsf{k}$, với một biến $d$ không xuất hiện trong biểu thức nào trong hai biểu thức ấy. Cuối cùng đặt
$$ \begin{aligned} \mathsf{w} &= \lambda^* x \, f \, a . \, f \, (x \, x \, f) \, a , \qquad \mathsf{z} = \mathsf{w} \, \mathsf{w} , \\ \mathsf{r} &= \mathsf{z} \, \bigl( \lambda^* h \, a \, f \, n . \, \operatorname{case}(\mathsf{p}_0 \, n, \ a, \ f \, (\mathsf{p}_1 n) \, (h \, a \, f \, (\mathsf{p}_1 n))) \bigr) . \end{aligned} $$
Ở đây $\operatorname{case}$ được áp dụng cho các biểu thức có biến; phép trừu tượng hóa theo $d$ được làm trước.

::: proposition prop:eftp-programs (Các cặp, các trường hợp, các số và phép đệ quy) {lean="none: chương này không có liên kết với Lean"}
Trong một đại số tổ hợp tử bộ phận, với mọi $a, b, f \in \mathbb{A}$, mọi biểu thức đóng $e_1, e_2$ và mọi $n \in \mathbb{N}$:

1. $\mathsf{p} \, a \, b \downarrow$, $\ \mathsf{p}_0 (\mathsf{p} \, a \, b) = a$ và $\mathsf{p}_1 (\mathsf{p} \, a \, b) = b$;
2. $\operatorname{case}(\mathsf{tt}, e_1, e_2) \simeq e_1$ và $\operatorname{case}(\mathsf{ff}, e_1, e_2) \simeq e_2$;
3. $\operatorname{succ} \overline{n} = \overline{n + 1}$, $\ \mathsf{p}_0 \overline{0} = \mathsf{tt}$, $\ \mathsf{p}_0 \overline{n + 1} = \mathsf{ff}$ và $\mathsf{p}_1 \overline{n + 1} = \overline{n}$;
4. $\mathsf{z} \, f \downarrow$ và $\mathsf{z} \, f \, a \simeq f \, (\mathsf{z} \, f) \, a$;
5. $\mathsf{r} \, a \, f \downarrow$, $\ \mathsf{r} \, a \, f \, \overline{0} = a$ và $\mathsf{r} \, a \, f \, \overline{n + 1} \simeq f \, \overline{n} \, (\mathsf{r} \, a \, f \, \overline{n})$. Nếu $f \, \overline{m} \, c \downarrow$ với mọi $m$ và $c$, thì $\mathsf{r} \, a \, f \, \overline{n} \downarrow$ với mỗi $n$.
:::

::: proof
Ta dùng @prop:eftp-combinatory-completeness trong suốt chứng minh. Phần 1: $\mathsf{p} \, a \, b$ có một giá trị, và $\mathsf{p}_0 (\mathsf{p} \, a \, b) \simeq \mathsf{p} \, a \, b \, \mathsf{k} \simeq \mathsf{k} \, a \, b = a$. Cũng vậy, $\mathsf{p}_1 (\mathsf{p} \, a \, b) \simeq \mathsf{ff} \, a \, b = b$. Phần 2: hai phép trừu tượng hóa có các giá trị $g_1, g_2$, và $g_i \, \mathsf{k} \simeq e_i$. Vậy $\mathsf{tt} \, g_1 \, g_2 \, \mathsf{k} \simeq g_1 \, \mathsf{k} \simeq e_1$ và $\mathsf{ff} \, g_1 \, g_2 \, \mathsf{k} \simeq g_2 \, \mathsf{k} \simeq e_2$. Phần 3: $\mathsf{p}_0 \overline{0} = \mathsf{i} \, \mathsf{k} = \mathsf{k}$, và phần 1 cho các khẳng định còn lại.

Phần 4: $\mathsf{w}$ có ba biến, nên $\mathsf{w} \, \mathsf{w} \downarrow$ và $\mathsf{w} \, \mathsf{w} \, f \downarrow$. Khi đó $\mathsf{z} \, f \, a \simeq \mathsf{w} \, \mathsf{w} \, f \, a \simeq f \, (\mathsf{w} \, \mathsf{w} \, f) \, a \simeq f \, (\mathsf{z} \, f) \, a$.

Phần 5: gọi $g$ là phần tử bên trong $\mathsf{r} = \mathsf{z} \, g$. Theo phần 4, $\mathsf{r} \downarrow$ và $\mathsf{r} \, a \simeq g \, \mathsf{r} \, a$, và biểu thức này có một giá trị vì $g$ có bốn biến. Vậy $\mathsf{r} \, a \, f \simeq g \, \mathsf{r} \, a \, f \downarrow$, và theo (1)
$$ \mathsf{r} \, a \, f \, \overline{n} \simeq \operatorname{case}\bigl( \mathsf{p}_0 \overline{n}, \ a, \ f \, (\mathsf{p}_1 \overline{n}) \, (\mathsf{r} \, a \, f \, (\mathsf{p}_1 \overline{n})) \bigr) . $$
Theo phần 2 và phần 3, biểu thức này là $a$ với $n = 0$ và $\simeq f \, \overline{m} \, (\mathsf{r} \, a \, f \, \overline{m})$ với $n = m + 1$. Khẳng định cuối cùng suy ra bằng quy nạp theo $n$.
:::

Phép phân trường hợp là lười: nhánh không được chọn không bao giờ được tính, vì $\lambda^* d$ đặt nhánh đó dưới một phép trừu tượng hóa, và một phép trừu tượng hóa luôn có giá trị. Điểm bất động $\mathsf{z}$ cũng được dựng cẩn thận như vậy. Phương trình điểm bất động cổ điển $\mathsf{z} \, f = f \, (\mathsf{z} \, f)$ sẽ đòi hỏi $f \, (\mathsf{z} \, f) \downarrow$; phần 4 chỉ đòi hỏi phương trình sau khi thêm một đối số nữa.

::: example ex:eftp-swap (Phép đổi chỗ từ k và s)
Đặt $\mathsf{sw} = \lambda^* u . \, \mathsf{p} \, (\mathsf{p}_1 u) \, (\mathsf{p}_0 u)$. Các quy tắc cho
$$ \mathsf{sw} = \mathsf{s} \, \bigl( \mathsf{s} \, (\mathsf{k} \, \mathsf{p}) \, (\mathsf{s} \, (\mathsf{k} \, \mathsf{p}_1) \, \mathsf{i}) \bigr) \, \bigl( \mathsf{s} \, (\mathsf{k} \, \mathsf{p}_0) \, \mathsf{i} \bigr) . $$
Với một phần tử $c$, tiên đề của $\mathsf{s}$ cho $\mathsf{s} \, (\mathsf{k} \, \mathsf{p}_0) \, \mathsf{i} \, c \simeq \mathsf{k} \, \mathsf{p}_0 \, c \, (\mathsf{i} \, c) \simeq \mathsf{p}_0 \, c$, và cũng như vậy, phần thứ nhất áp dụng vào $c$ là $\simeq \mathsf{p} \, (\mathsf{p}_1 c)$. Vậy $\mathsf{sw} \, c \simeq \mathsf{p} \, (\mathsf{p}_1 c) \, (\mathsf{p}_0 c)$, và $\mathsf{sw} \, (\mathsf{p} \, a \, b) = \mathsf{p} \, b \, a$ theo phần 1. Phép thử `TestPairsCaseNumerals` của gói kiểm tra điều này.
:::

::: check chk:eftp-pca
Hãy tính $\lambda^* x . \, x \, x$ và $\lambda^* x \, y . \, x$ bằng ba quy tắc. Với tư cách là các hạng thức, $\lambda^* x \, y . \, x$ có bằng $\mathsf{k}$ không? Khi áp dụng vào hai đối số, hai phần tử đó có cho cùng các kết quả không?
:::
