---
title: Đơn cấu và toàn cấu
source: content/F6-category-theory/01-categories/05-cat-mono-epi.md
source_hash: "13c62590"
translator: agent
reviewed_by: ""
---

Một hàm là đơn ánh khi nó biến các điểm khác nhau thành các điểm khác nhau. Định nghĩa đó dùng các điểm, mà một vật của một phạm trù không nhất thiết có điểm. Mục này thay “đơn ánh” và “toàn ánh” bằng các luật giản ước, chỉ dùng các mũi tên. Trong $\mathsf{Set}$, các khái niệm mới trùng với các khái niệm cũ. Trong các phạm trù khác chúng có thể khác nhau, và những chỗ khác nhau cho thấy mỗi phạm trù nhìn thấy những gì.

## Giản ước

::: definition def:cat-mono-epi (Đơn cấu và toàn cấu)
Cho $\mathcal{C}$ là một phạm trù.

1. Một cấu xạ $m \colon X \to Y$ là một **đơn cấu** khi $m \circ g = m \circ h$ kéo theo $g = h$, với mọi vật $W$ và mọi $g, h \colon W \to X$.
2. Một cấu xạ $e \colon X \to Y$ là một **toàn cấu** khi $g \circ e = h \circ e$ kéo theo $g = h$, với mọi vật $Z$ và mọi $g, h \colon Y \to Z$.
:::

::: lean def:cat-mono-epi
:::

Ta cũng nói $m$ là *mono* hay *monic*, và $e$ là *epi* hay *epic*. Một đơn cấu giản ước được bên trái, và một toàn cấu giản ước được bên phải (@fig:cat-mono-epi).

::: figure fig:cat-mono-epi {fig=f6-cat-mono-epi width=0.9}
Hai luật giản ước. Bên trái: $m$ là một đơn cấu khi $m \circ g = m \circ h$ buộc $g = h$. Bên phải: $e$ là một toàn cấu khi $g \circ e = h \circ e$ buộc $g = h$. Chương trình kiểm tra cả hai luật trên mọi ánh xạ giữa các tập hai và ba phần tử, và cho thấy một ánh xạ không đơn ánh thì không giản ước được.
:::

Mọi đẳng cấu vừa là đơn cấu vừa là toàn cấu: nếu $m \circ g = m \circ h$, hãy hợp thành với $m^{-1}$ ở bên trái. Bài tập bằng Lean ở cuối chương chứng minh điều này trong Mathlib. Hợp thành của các đơn cấu là đơn cấu, vì $(m' \circ m) \circ g = (m' \circ m) \circ h$ cho $m \circ g = m \circ h$ và rồi $g = h$. Nếu $m' \circ m$ là một đơn cấu thì $m$ cũng là một đơn cấu.

Trong một phạm trù hữu hạn, định nghĩa là một phép kiểm tra hữu hạn, và `fincat` thực hiện phép kiểm tra đó.

::: algorithm alg:cat-mono-epi (Một cấu xạ có phải là đơn cấu không?)
1. với mỗi cặp $g \neq h$ gồm các cấu xạ có cùng nguồn và có đích là nguồn của $m$
2. | nếu $m \circ g = m \circ h$, trả về “không phải đơn cấu”
3. trả về “là đơn cấu”
:::

::: lean alg:cat-mono-epi
:::

```go file=examples/F6/fincat/fincat.go region=mono
for g := range c.Src {
    for h := range c.Src {
        if g != h && c.Tgt[g] == c.Src[m] && c.Tgt[h] == c.Src[m] && c.Src[g] == c.Src[h] &&
            c.Comp[m][g] == c.Comp[m][h] {
            return false
        }
    }
}
```

Phép kiểm tra toàn cấu cũng như vậy, với các hợp thành ở phía bên kia. Trong một phạm trù mỏng, mọi cấu xạ vừa là đơn cấu vừa là toàn cấu, vì có nhiều nhất một $g$ với hai đầu cho trước. Trong cặp song song của @ex:cat-finite, cấu xạ $u$ vừa là đơn cấu vừa là toàn cấu nhưng không có nghịch đảo. Trong vị nhóm $\{1, a, 0\}$ với $a^2 = 0$, phần tử $a$ không là đơn cấu cũng không là toàn cấu, vì $a \circ a = a \circ 0$ và $a \circ a = 0 \circ a$. Phép thử `TestMonoEpiInAMonoid` xác nhận điều này.

## Trong các phạm trù tập có cấu trúc

Một điểm của một tập $X$ là một ánh xạ từ một tập một điểm vào $X$. Trong các phạm trù khác, có một vật đóng cùng vai trò đó, và khi ấy các đơn cấu là đơn ánh.

::: theorem thm:cat-mono-concrete (Đơn cấu là các ánh xạ đơn ánh)
Trong $\mathsf{Set}$, $\mathsf{Grp}$, $\mathsf{Ab}$, $\mathsf{Ring}$, $\mathsf{Vect}_K$, $\mathsf{Mod}_R$ và $\mathsf{Top}$, một cấu xạ là đơn cấu khi và chỉ khi nó là đơn ánh.
:::

::: proof
Cho $m \colon X \to Y$ là đơn ánh, và giả sử $m \circ g = m \circ h$. Khi đó $m(g(w)) = m(h(w))$ với mỗi $w$, nên $g(w) = h(w)$, và $g = h$ như các ánh xạ. Trong mỗi phạm trù này, một cấu xạ được xác định bởi ánh xạ của nó, nên $g = h$ như các cấu xạ.

Để chứng minh chiều ngược lại, cho $m$ là một đơn cấu, và cho $x \neq x'$ trong $X$. Chọn một vật thử $T$ và các cấu xạ $g, h \colon T \to X$ chọn ra $x$ và $x'$:

1. trong $\mathsf{Set}$ và $\mathsf{Top}$, $T$ là một tập hay một không gian một điểm, và $g$, $h$ là các ánh xạ hằng với giá trị $x$, $x'$;
2. trong $\mathsf{Grp}$ và $\mathsf{Ab}$, $T = \mathbb{Z}$, với $g(n) = x^n$ và $h(n) = x'^n$, viết là $nx$ và $nx'$ trong ký hiệu cộng;
3. trong $\mathsf{Ring}$, $T = \mathbb{Z}[t]$, với $g$ và $h$ là các phép lấy giá trị tại $x$ và tại $x'$ (A4, @prop:pring-universal; chứng minh vẫn đúng khi đích không giao hoán, vì ảnh của $\mathbb{Z}$ giao hoán với mọi phần tử);
4. trong $\mathsf{Vect}_K$ và $\mathsf{Mod}_R$, $T$ là $K$ hoặc $R$, với $g(\lambda) = \lambda x$ và $h(\lambda) = \lambda x'$.

Khi đó $g \neq h$, nên $m \circ g \neq m \circ h$. Hai ánh xạ này biến phần tử sinh của $T$ thành $m(x)$ và $m(x')$, và chúng được xác định bởi giá trị đó. Vậy $m(x) \neq m(x')$.
:::

::: lean thm:cat-mono-concrete
:::

Với toàn cấu, không có chứng minh chung như vậy, và các câu trả lời khác nhau. Trong $\mathsf{Set}$, một toàn cấu là toàn ánh: nếu $e \colon X \to Y$ bỏ sót $y$, thì ánh xạ $g \colon Y \to \{0, 1\}$ bằng $1$ tại $y$ và bằng $0$ ở mọi chỗ khác, cùng với ánh xạ hằng $h = 0$, thỏa mãn $g \circ e = h \circ e$ nhưng $g \neq h$. Cùng ý đó dùng được trong $\mathsf{Vect}_K$, với ánh xạ thương $Y \to Y / e(X)$ và ánh xạ không, và trong $\mathsf{Ab}$, với $Y \to Y/e(X)$. Trong $\mathsf{Top}$, nó dùng được với đích $\{0, 1\}$ mang tôpô thô, vì mọi ánh xạ vào một không gian thô đều liên tục. Trong $\mathsf{Ring}$, nó không dùng được.

::: theorem thm:cat-epi-ring (Phép nhúng Z vào Q là một toàn cấu)
Trong $\mathsf{Ring}$, phép nhúng $i \colon \mathbb{Z} \to \mathbb{Q}$ là một đơn cấu và một toàn cấu, nhưng nó không phải là một đẳng cấu.
:::

::: proof
Nó là đơn ánh, nên nó là một đơn cấu theo @thm:cat-mono-concrete. Nó không là toàn ánh, nên nó không có hàm ngược và không phải là một đẳng cấu.

Cho $f, g \colon \mathbb{Q} \to R$ là các đồng cấu vành với $f \circ i = g \circ i$, tức là $f$ và $g$ bằng nhau trên $\mathbb{Z}$. Cho $n \neq 0$ là một số nguyên. Khi đó $f(n) f(1/n) = f(n \cdot 1/n) = f(1) = 1$, và tương tự $f(1/n) f(n) = 1$, vì $n$ và $1/n$ giao hoán trong $\mathbb{Q}$. Vậy $f(n)$ khả nghịch trong $R$ với nghịch đảo $f(1/n)$, kể cả khi $R$ không giao hoán. Điều tương tự đúng với $g$, và $f(n) = g(n)$. Một phần tử chỉ có một nghịch đảo, nên $f(1/n) = g(1/n)$. Khi đó
$$ f(m/n) = f(m) f(n)^{-1} = g(m) g(n)^{-1} = g(m/n) $$
với mọi $m$ và mọi $n \neq 0$. Vậy $f = g$. @fig:cat-z-to-q vẽ hai nửa của lập luận này.
:::

::: lean thm:cat-epi-ring
:::

::: figure fig:cat-z-to-q {fig=f6-cat-z-to-q width=0.9}
Vì sao $\mathbb{Z} \to \mathbb{Q}$ là một toàn cấu vành. Bên trái: $f$ và $g$ đi từ $\mathbb{Q}$ bằng nhau sau phép nhúng $i$. Bên phải: giá trị tại $3/4$ được xác định bởi các giá trị tại $3$ và $4$, vì $f(3/4) = f(3) f(4)^{-1}$. Chương trình kiểm tra công thức này cho đồng cấu $q \mapsto (q, q)$ vào $\mathbb{Q} \times \mathbb{Q}$ trên các phân số nhỏ.
:::

Cùng chứng minh đó cho thấy mỗi vành các thương $S^{-1}R$ của một miền nguyên $R$ nhận một toàn cấu từ $R$ (A4, @def:idom-ring-of-fractions). Trong tôpô, một tập con trù mật đóng vai trò của $\mathbb{Z}$ trong $\mathbb{Q}$. Ký hiệu $\mathsf{Haus}$ là phạm trù các không gian Hausdorff và các ánh xạ liên tục.

::: proposition prop:cat-epi-hausdorff (Ảnh trù mật cho một toàn cấu)
Trong $\mathsf{Haus}$, một ánh xạ liên tục $e \colon X \to Y$ có ảnh trù mật trong $Y$ là một toàn cấu. Vậy phép nhúng $\mathbb{Q} \to \mathbb{R}$ là một toàn cấu của $\mathsf{Haus}$, và nó không là toàn ánh.
:::

::: proof
Cho $g, h \colon Y \to Z$ với $Z$ Hausdorff và $g \circ e = h \circ e$. Đặt $E = \{y : g(y) = h(y)\}$. Nếu $y \notin E$ thì hai điểm $g(y) \neq h(y)$ có các lân cận mở rời nhau $U$ và $V$. Tập $W = g^{-1}(U) \cap h^{-1}(V)$ mở, chứa $y$, và không giao với $E$. Vậy $E$ đóng. Nó chứa $e(X)$, là một tập trù mật, nên $E = Y$ và $g = h$.
:::

::: lean prop:cat-epi-hausdorff
:::

Trong $\mathsf{Top}$, cùng phép nhúng $\mathbb{Q} \to \mathbb{R}$ đó không phải là toàn cấu, do không gian thô $\{0, 1\}$ ở trên. Một cấu xạ có là toàn cấu hay không phụ thuộc vào phạm trù. Một phạm trù nhỏ hơn có ít mũi tên thử $g$, $h$ hơn, nên giản ước dễ hơn.

Với nhóm, câu trả lời lại là “toàn ánh”, nhưng chứng minh cần một ý mới, vì một nhóm con không nhất thiết chuẩn tắc và $H/K$ không nhất thiết là một nhóm.

::: theorem thm:cat-epi-grp (Toàn cấu của nhóm là toàn ánh)
Trong $\mathsf{Grp}$, một cấu xạ là toàn cấu khi và chỉ khi nó là toàn ánh.
:::

::: proof
Một đồng cấu toàn ánh giản ước được bên phải, như trong $\mathsf{Set}$. Để chứng minh chiều ngược lại, cho $f \colon G \to H$ là một đồng cấu có ảnh $K = f(G)$ không phải toàn bộ $H$. Ta dựng hai đồng cấu $g_1, g_2$ đi từ $H$, bằng nhau trên $K$ nhưng khác nhau [@linderholm1970].

Gọi $X$ là tập các lớp kề trái $yK$ của $K$ trong $H$, cùng với một điểm mới $\infty$. Gọi $\operatorname{Sym}(X)$ là nhóm các song ánh của $X$. Định nghĩa $g_1 \colon H \to \operatorname{Sym}(X)$ bởi $g_1(h)(yK) = hyK$ và $g_1(h)(\infty) = \infty$. Đây là tác động của $H$ lên các lớp kề của nó, nên $g_1$ là một đồng cấu. Gọi $\sigma \in \operatorname{Sym}(X)$ là song ánh đổi chỗ lớp kề $K$ với điểm $\infty$ và giữ nguyên các điểm khác. Đặt $g_2(h) = \sigma \, g_1(h) \, \sigma^{-1}$. Một liên hợp của một đồng cấu vẫn là một đồng cấu.

Với $k \in K$, song ánh $g_1(k)$ giữ nguyên $K$ và $\infty$, và nó hoán vị các lớp kề còn lại với nhau. Vậy nó giao hoán với $\sigma$, và $g_2(k) = g_1(k)$. Do đó $g_1 \circ f = g_2 \circ f$.

Lấy $h \in H$ với $h \notin K$. Khi đó $hK \neq K$, nên $\sigma$ giữ nguyên $hK$, và
$$ g_2(h)(\infty) = \sigma(g_1(h)(K)) = \sigma(hK) = hK \neq \infty = g_1(h)(\infty) . $$
Vậy $g_1 \neq g_2$, và $f$ không phải là một toàn cấu.
:::

::: lean thm:cat-epi-grp
:::

## Đơn cấu chẻ và toàn cấu chẻ

Một hàm có nghịch đảo trái là đơn ánh, và một hàm có nghịch đảo phải là toàn ánh. Dạng mũi tên của các sự kiện này mạnh hơn đơn cấu và toàn cấu.

::: definition def:cat-split (Đơn cấu chẻ và toàn cấu chẻ)
Một cấu xạ $m \colon X \to Y$ là một **đơn cấu chẻ** khi có $r \colon Y \to X$ với $r \circ m = 1_X$. Khi đó $r$ là một *phép co rút* của $m$. Một cấu xạ $e \colon X \to Y$ là một **toàn cấu chẻ** khi có $s \colon Y \to X$ với $e \circ s = 1_Y$. Khi đó $s$ là một *lát cắt* của $e$.
:::

::: lean def:cat-split
:::

Một đơn cấu chẻ là một đơn cấu: từ $m \circ g = m \circ h$, hợp thành với $r$ để được $g = h$. Tương tự, một toàn cấu chẻ là một toàn cấu. Trong định nghĩa, $r$ là một toàn cấu chẻ với lát cắt $m$. Các hàm `Retraction` và `Section` của `fincat` tìm $r$ hoặc $s$ trong tập hom theo chiều ngược lại.

::: example ex:cat-split (Chẻ ra và không chẻ ra)
1. Trong $\mathsf{Vect}_K$, mọi đơn cấu và mọi toàn cấu đều chẻ ra. Một ánh xạ tuyến tính đơn ánh $m \colon V \to W$ có một phép co rút: bổ sung một cơ sở của $m(V)$ thành một cơ sở của $W$, rồi gửi các vectơ cơ sở mới về $0$.
2. Trong $\mathsf{Ab}$, ánh xạ $\mathbb{Z} \to \mathbb{Z}$, $n \mapsto 2n$, là một đơn cấu không chẻ ra. Một phép co rút $r$ sẽ cho $1 = r(2) = 2r(1)$, mà $1$ không chẵn.
3. Trong $\mathsf{Ab}$, ánh xạ thương $\mathbb{Z} \to \mathbb{Z}/2$ là một toàn cấu không chẻ ra. Một lát cắt sẽ là một đồng cấu $\mathbb{Z}/2 \to \mathbb{Z}$, và đồng cấu duy nhất như vậy là $0$.
4. Trong $\mathsf{Top}$, phép nhúng đường tròn $S^1$ vào hình tròn đóng $D^2$ là một đơn cấu. Nó không chẻ ra: không tồn tại phép co rút $D^2 \to S^1$. Đây là định lý nằm sau định lý điểm bất động Brouwer, và chứng minh của nó cần tôpô đại số.
:::

Trong $\mathsf{Set}$, việc chẻ ra là một phát biểu về sự lựa chọn.

::: proposition prop:cat-split-choice (Chẻ ra trong Set)
Trong $\mathsf{Set}$, mọi hàm đơn ánh có nguồn khác rỗng là một đơn cấu chẻ. Phát biểu “mọi hàm toàn ánh là một toàn cấu chẻ” tương đương với tiên đề chọn.
:::

::: proof
Cho $m \colon X \to Y$ là đơn ánh, và cố định $x_0 \in X$. Định nghĩa $r(y)$ là phần tử $x$ duy nhất với $m(x) = y$ khi $y$ thuộc ảnh, và là $x_0$ trong trường hợp ngược lại. Khi đó $r \circ m = 1_X$.

Giả sử có tiên đề chọn (F3, @def:zfc-choice), và cho $e \colon X \to Y$ là toàn ánh. Các thớ $e^{-1}(y)$ tạo thành một tập các tập khác rỗng. Một hàm chọn chọn ra $s(y) \in e^{-1}(y)$, và khi đó $e \circ s = 1_Y$. Ngược lại, cho $\mathcal{F}$ là một tập các tập khác rỗng. Đặt $X = \{(A, a) : A \in \mathcal{F}, a \in A\}$ và $e(A, a) = A$. Khi đó $e \colon X \to \mathcal{F}$ là toàn ánh. Một lát cắt $s$ có $s(A) = (A, a)$ với $a \in A$, và $A \mapsto a$ là một hàm chọn.
:::

::: lean prop:cat-split-choice
:::

Tập rỗng là ngoại lệ đối với đơn cấu: ánh xạ $\varnothing \to \{0\}$ là đơn ánh, nhưng không có ánh xạ nào $\{0\} \to \varnothing$.

## Đơn cấu và toàn cấu chẻ cùng lúc

@thm:cat-epi-ring cho thấy đơn cấu và toàn cấu chưa cho một đẳng cấu. Chỉ cần thêm một tính chẻ ra là đủ.

::: theorem thm:cat-split-iso (Một toàn cấu chẻ mà là đơn cấu thì là đẳng cấu)
Cho $f \colon X \to Y$ là một đơn cấu và là một toàn cấu chẻ. Khi đó $f$ là một đẳng cấu. Tương tự, một toàn cấu mà là đơn cấu chẻ thì là một đẳng cấu.
:::

::: proof
Cho $s$ là một lát cắt, tức là $f \circ s = 1_Y$. Khi đó
$$ f \circ (s \circ f) = (f \circ s) \circ f = f = f \circ 1_X . $$
Vì $f$ là một đơn cấu nên $s \circ f = 1_X$. Vậy $s$ là một nghịch đảo của $f$. Phát biểu thứ hai có cùng chứng minh, với mọi phép hợp thành được đảo ngược.
:::

::: lean thm:cat-split-iso
:::

Câu cuối của chứng minh là một trường hợp đầu tiên của tính đối ngẫu, chủ đề của @sec:cat-constructions.

::: pitfall pit:cat-epi-not-surjective (Toàn cấu không có nghĩa là toàn ánh)
“Toàn cấu” và “toàn ánh” trùng nhau trong $\mathsf{Set}$, $\mathsf{Grp}$, $\mathsf{Ab}$, $\mathsf{Vect}_K$ và $\mathsf{Top}$, và chúng khác nhau trong $\mathsf{Ring}$ và $\mathsf{Haus}$. Đừng cho rằng một toàn cấu là toàn ánh, và đừng cho rằng một cấu xạ vừa là đơn cấu vừa là toàn cấu thì có nghịch đảo. Hãy kiểm tra phạm trù.
:::

::: check chk:cat-mono-epi
1. Trong phạm trù các ước của $12$, cấu xạ $2 \to 4$ có phải là một đơn cấu không? Một toàn cấu? Có chẻ ra không?
2. Phép nhúng $\mathbb{Z} \to \mathbb{Z}[\tfrac12]$ có phải là một toàn cấu của $\mathsf{Ring}$ không?
3. Trong $\mathsf{Set}$, hãy cho một đơn cấu không chẻ ra.
:::
