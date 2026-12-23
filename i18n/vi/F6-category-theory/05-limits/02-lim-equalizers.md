---
title: Bộ cân bằng và bộ đối cân bằng
source: content/F6-category-theory/05-limits/02-lim-equalizers.md
source_hash: "7d14f16f"
translator: agent
reviewed_by: ""
---

Một tích đặt các vật cạnh nhau. Phép dựng tiếp theo bắt đầu từ hai cấu xạ song song $f, g \colon X \to Y$, và làm cho chúng bằng nhau theo cách tốt nhất. Ở phía bên trái của $X$, điều này cho vật con nơi $f$ và $g$ trùng nhau. Ở phía bên phải của $Y$, nó cho thương buộc $f$ và $g$ phải trùng nhau.

## Bộ cân bằng

::: definition def:lim-equalizer (Bộ cân bằng và bộ đối cân bằng)
Cho $f, g \colon X \to Y$ là các cấu xạ của một phạm trù $\mathcal{C}$. Một **bộ cân bằng** của $f$ và $g$ là một cấu xạ $e \colon E \to X$ với $f \circ e = g \circ e$, sao cho điều sau đúng. Với mỗi cấu xạ $h \colon T \to X$ với $f \circ h = g \circ h$, có đúng một $u \colon T \to E$ với $e \circ u = h$.

Một **bộ đối cân bằng** của $f$ và $g$ là một cấu xạ $q \colon Y \to Q$ với $q \circ f = q \circ g$, sao cho với mỗi $k \colon Y \to Z$ với $k \circ f = k \circ g$, có đúng một $v \colon Q \to Z$ với $v \circ q = k$.
:::

::: lean def:lim-equalizer
:::

Một bộ đối cân bằng trong $\mathcal{C}$ là một bộ cân bằng trong $\mathcal{C}^{\mathrm{op}}$. @fig:lim-equalizer vẽ cả hai tính chất cho cùng một cặp ánh xạ giữa các tập hữu hạn.

::: figure fig:lim-equalizer {fig=f6-lim-equalizer width=0.95}
Bên trái: bộ cân bằng $e \colon E \to X$ của $f, g \colon X \to Y$, và một ánh xạ $h \colon T \to X$ với $f h = g h$, phân tích qua $E$ bởi đúng một ánh xạ, vẽ nét đứt. Bên phải: bộ đối cân bằng $q \colon Y \to Q$ của cùng cặp đó, và một ánh xạ $k \colon Y \to Z$ với $k f = k g$, phân tích qua $Q$. Chương trình lấy $f, g \colon \{0, \dots, 5\} \to \{0, \dots, 3\}$ với $f(x) = x \bmod 4$ và $g(x) = 3x \bmod 4$. Nó tìm được $E = \{0, 2, 4\}$, và ba lớp $\{0\}$, $\{1, 3\}$, $\{2\}$ cho $Q$. Nó kiểm tra cả hai tính chất cho mọi tập $T$ có nhiều nhất hai phần tử và mọi tập $Z$ có nhiều nhất ba phần tử.
:::

Một bộ cân bằng luôn là một đơn cấu (@def:cat-mono-epi). Giả sử $e \circ u = e \circ u'$ với $u, u' \colon T \to E$. Cả $u$ và $u'$ đều là các phân tích của cấu xạ $h = e \circ u$ qua $e$, mà chỉ có một phân tích như vậy. Vậy $u = u'$. Tương tự, một bộ đối cân bằng là một toàn cấu.

::: example ex:lim-equalizers (Bộ cân bằng trong ba phạm trù)
1. *Tập.* Cho $E = \{x \in X : f(x) = g(x)\}$ và cho $e$ là phép bao hàm. Khi đó $f \circ e = g \circ e$. Nếu $f \circ h = g \circ h$ thì mỗi $h(t)$ nằm trong $E$. Vậy $u(t) = h(t)$ là một ánh xạ $T \to E$ với $e \circ u = h$, và nó là ánh xạ duy nhất như vậy, vì $e$ đơn ánh.
2. *Nhóm.* Với các đồng cấu $f, g \colon G \to H$, cùng tập $E$ đó là một nhóm con: $f(xy^{-1}) = f(x) f(y)^{-1} = g(x) g(y)^{-1} = g(x y^{-1})$ với $x, y \in E$. Khi đó ánh xạ tập hợp $u$ là một đồng cấu, vì $h$ là đồng cấu. Vậy nhóm con $E$ là một bộ cân bằng trong $\mathsf{Grp}$. Điều tương tự đúng trong $\mathsf{Ab}$, $\mathsf{Ring}$ và $\mathsf{Vect}_K$.
3. *Không gian.* Với các ánh xạ liên tục $f, g \colon X \to Y$, trang bị cho $E$ [[subspace-topology|tôpô con]]. Một ánh xạ vào $E$ liên tục đúng khi hợp thành của nó với phép bao hàm liên tục (G1, @thm:spq-subspace-universal). Vậy $u$ liên tục, và $E$ là một bộ cân bằng trong $\mathsf{Top}$.
:::

Với các ánh xạ của @fig:lim-equalizer, $f(x) = g(x)$ nghĩa là $x \equiv 3x \pmod 4$, tức là $2x \equiv 0 \pmod 4$. Vậy $E$ là tập các phần tử chẵn, $\{0, 2, 4\}$.

Hạt nhân của một đồng cấu là một bộ cân bằng đặc biệt. Trong $\mathsf{Grp}$, viết $1 \colon G \to H$ cho đồng cấu tầm thường, gửi mọi phần tử đến $1$.

::: proposition prop:lim-kernel-equalizer (Hạt nhân là một bộ cân bằng)
Cho $f \colon G \to H$ là một đồng cấu nhóm. Phép bao hàm $\ker f \to G$ là một bộ cân bằng của $f$ và đồng cấu tầm thường $1 \colon G \to H$. Với các đồng cấu $f, g \colon A \to B$ giữa các nhóm abel, phép bao hàm của $\ker(f - g)$ là một bộ cân bằng của $f$ và $g$.
:::

::: proof
Theo @ex:lim-equalizers, bộ cân bằng của $f$ và $1$ là nhóm con $\{x \in G : f(x) = 1\}$, chính là [[group-kernel|hạt nhân]] của $f$. Với các nhóm abel, $f(x) = g(x)$ đúng khi $(f - g)(x) = 0$, nên bộ cân bằng của $f$ và $g$ là $\ker(f - g)$, cũng là bộ cân bằng của $f - g$ và $0$.
:::

::: lean prop:lim-kernel-equalizer
:::

Vậy trong $\mathsf{Ab}$, mọi bộ cân bằng đều là một hạt nhân. Chương 9 lấy hạt nhân và đối hạt nhân làm nền tảng của các phạm trù abel.

## Bộ đối cân bằng

Một bộ đối cân bằng là một thương. Trong mỗi phạm trù của chúng ta, nó là thương theo quan hệ nhỏ nhất thuộc loại thích hợp đồng nhất $f(x)$ với $g(x)$ với mọi $x$.

::: example ex:lim-coequalizers (Bộ đối cân bằng trong ba phạm trù)
1. *Tập.* Cho $\sim$ là quan hệ tương đương trên $Y$ sinh bởi $f(x) \sim g(x)$ với $x \in X$. Nghĩa là, $\sim$ là giao của mọi quan hệ tương đương chứa các cặp này. Cho $q \colon Y \to Y/{\sim}$ gửi $y$ đến lớp của nó, như với mọi [[quotient-set|tập thương]]. Khi đó $q \circ f = q \circ g$. Cho $k \colon Y \to Z$ thỏa $k \circ f = k \circ g$. Quan hệ $k(y) = k(y')$ là một quan hệ tương đương chứa các cặp $(f(x), g(x))$, nên nó chứa $\sim$. Vậy $v([y]) = k(y)$ xác định tốt, và nó là ánh xạ duy nhất với $v \circ q = k$, vì $q$ toàn ánh.
2. *Nhóm.* Với các đồng cấu $f, g \colon G \to H$, cho $N$ là bao đóng chuẩn tắc trong $H$ của các phần tử $f(x) g(x)^{-1}$ (A3, @def:pres-normal-closure), và cho $q \colon H \to H/N$ là ánh xạ thương. Nếu $k \circ f = k \circ g$ thì hạt nhân của $k$ là một nhóm con chuẩn tắc chứa mỗi $f(x) g(x)^{-1}$, nên nó chứa $N$. Theo A3, @prop:hom-universal, $k$ phân tích qua $H/N$ theo đúng một cách.
3. *Không gian.* Với các ánh xạ liên tục $f, g \colon X \to Y$, trang bị cho $Y/{\sim}$ [[quotient-topology|tôpô thương]]. Một ánh xạ đi ra từ thương liên tục đúng khi hợp thành của nó với $q$ liên tục (G1, @thm:spq-quotient-universal). Vậy bộ đối cân bằng của các tập, với tôpô này, là một bộ đối cân bằng trong $\mathsf{Top}$.
:::

Trong @fig:lim-equalizer, các cặp sinh là $f(x) \sim g(x)$ với $x = 0, \dots, 5$: đó là $0 \sim 0$, $1 \sim 3$, $2 \sim 2$, $3 \sim 1$, $0 \sim 0$ và $1 \sim 3$. Vậy các lớp là $\{0\}$, $\{1, 3\}$ và $\{2\}$, và $Q$ có ba phần tử.

Sau đây là thêm một số bộ đối cân bằng. Trong $\mathsf{Ab}$, bộ đối cân bằng của $f, g \colon A \to B$ là ánh xạ thương $B \to B / \operatorname{im}(f - g)$, vì mọi nhóm con của một nhóm abel đều chuẩn tắc. Chẳng hạn, bộ đối cân bằng của ánh xạ $n \mapsto m n$ và ánh xạ không $\mathbb{Z} \to \mathbb{Z}$ là ánh xạ thương $\mathbb{Z} \to \mathbb{Z}/m$. Trong $\mathsf{Top}$, cho $f, g \colon \{\ast\} \to [0, 1]$ chọn các điểm $0$ và $1$. Bộ đối cân bằng của chúng dán hai đầu của đoạn thẳng lại với nhau, và cho ra đường tròn. Trong phạm trù của một tập sắp thứ tự bộ phận, hai cấu xạ song song luôn bằng nhau. Vậy một cặp $f = g \colon x \to y$ có bộ đối cân bằng $1_y$ và bộ cân bằng $1_x$. Bộ đối cân bằng trong một tập sắp thứ tự bộ phận không cho ta điều gì mới.

## Bộ đối cân bằng bằng union-find

Với các tập hữu hạn, quan hệ tương đương sinh bởi các cặp $(f(x), g(x))$ là một phép tính. Gói `finlim` lưu tập $\{0, \dots, m - 1\}$ dưới dạng một phân hoạch, với cấu trúc union-find của Tarjan. Mỗi lớp có một gốc, `Find` trả về gốc của lớp chứa một phần tử, và `Union` hợp nhất hai lớp.

::: algorithm alg:lim-coeq (Bộ đối cân bằng của hai ánh xạ giữa các tập hữu hạn)
1. bắt đầu từ phân hoạch của $\{0, \dots, m - 1\}$ thành các lớp một phần tử
2. với mỗi $x$ trong tập nguồn
3. | hợp nhất các lớp của $f(x)$ và $g(x)$
4. đánh số các lớp theo thứ tự các phần tử nhỏ nhất của chúng, và trả về lớp của mỗi phần tử
:::

::: lean alg:lim-coeq
:::

```go file=examples/F6/finlim/finlim.go region=coequalizer
u := NewUnionFind(m)
for a := range f {
    u.Union(f[a], g[a]) // f(a) and g(a) must have the same image
}
return u.Classes()
```

Phân hoạch cuối cùng là quan hệ tương đương sinh bởi các cặp. Mỗi lần hợp nhất đặt một cặp sinh vào một lớp, nên quan hệ cuối cùng chứa các cặp. Mỗi lần hợp nhất gộp hai lớp mà quan hệ được sinh ra cũng phải gộp, nên quan hệ cuối cùng là quan hệ nhỏ nhất. Phép thử `TestCoequalizer` lấy hai ánh xạ $\{0, 1\} \to \{0, 1, 2\}$ cho bởi $0 \mapsto 0$, $1 \mapsto 1$ và bởi $0 \mapsto 1$, $1 \mapsto 2$. Nó tìm được một lớp: các cặp sinh $0 \sim 1$ và $1 \sim 2$ nối cả ba phần tử thành một chuỗi. Cùng phép thử đó kiểm tra rằng bộ cân bằng của hai ánh xạ này là rỗng, vì $x \ne x + 1$.

Hàm `Pushout` của @sec:lim-pullbacks chạy cùng vòng lặp đó trên một hợp rời, và hàm `Colimit` của @sec:lim-general chạy nó trên hợp rời của mọi tập của một biểu đồ.

::: check chk:lim-equalizers
1. Tìm bộ cân bằng trong $\mathsf{Set}$ của $f(x) = x^2$ và $g(x) = x$, xem như các ánh xạ $\mathbb{R} \to \mathbb{R}$.
2. Tìm bộ đối cân bằng trong $\mathsf{Ab}$ của các ánh xạ $n \mapsto 2n$ và $n \mapsto 5n$ từ $\mathbb{Z}$ đến $\mathbb{Z}$.
3. Cho $f, g \colon \{0, 1, 2\} \to \{0, \dots, 5\}$ là $f(x) = x$ và $g(x) = x + 3$. Bộ đối cân bằng có bao nhiêu lớp?
:::
