---
title: "Các grupoit nhỏ làm ví dụ"
source: content/F11-homotopy-type-theory/02-paths-and-groupoid-laws/08-pths-groupoid-models.md
source_hash: "d20440ea"
translator: agent
reviewed_by: ""
---

Các luật của @sec:pths-concatenation chỉ đúng nhờ các đường. Nếu ta quên đi các đường ở những tầng cao hơn và chỉ giữ lại các luật ở dạng đẳng thức, ta được một cấu trúc của đại số. Một phạm trù gồm các vật, một tập các mũi tên từ vật này tới vật kia với mỗi cặp vật, và một phép hợp thành có tính kết hợp với một mũi tên đồng nhất tại mỗi vật. Một grupoit là một phạm trù trong đó mỗi mũi tên có một nghịch đảo. Mục này dựng các grupoit hữu hạn từ các tập hợp và tính toán với chúng, như những hình ảnh của các kiểu. Một mô hình hữu hạn không chứng minh được định lý nào của lý thuyết kiểu.

## Grupoit tác động

Bảng tương ứng thật ngắn gọn. Một điểm của một kiểu trở thành một vật, một đường $x = y$ trở thành một mũi tên từ $x$ tới $y$. Đường $\mathrm{refl}_x$ trở thành mũi tên đồng nhất, và $p \bullet q$ trở thành hợp thành “trước hết $p$, rồi $q$”. Hai vật nằm trong cùng một thành phần khi có một mũi tên giữa chúng. Nhóm vòng tại $x$ là tập các mũi tên từ $x$ tới $x$, với phép hợp thành.

Các nhóm tác động lên các tập hợp cho những ví dụ chính. Ta dùng các [[group-action|tác động]], [[orbit|quỹ đạo]] và [[stabilizer|nhóm con ổn định]] của A3 (@def:act-orbit, @def:act-stabilizer).

::: definition def:pths-action-groupoid (Grupoit tác động) {lean="none: Mathlib has it as CategoryTheory.ActionCategory; no tie in math3-lean yet"}
Cho một nhóm $G$ tác động lên một tập $X$. Grupoit tác động $X /\!\!/ G$ có các vật là các phần tử của $X$. Một mũi tên từ $x$ tới $y$ là một phần tử $g \in G$ với $g \cdot x = y$. Hợp thành của $g$ từ $x$ tới $y$ và $h$ từ $y$ tới $z$ là $hg$, từ $x$ tới $z$. Mũi tên đồng nhất tại $x$ là đơn vị $e$.
:::

::: proposition prop:pths-action-groupoid (Các thành phần và các nhóm vòng của một grupoit tác động) {lean="none: Mathlib has the action category, but not this count of its components and loop groups"}
Cho một nhóm hữu hạn $G$ tác động lên một tập hữu hạn $X$.

1. $X /\!\!/ G$ là một grupoit.
2. Các thành phần của nó là các quỹ đạo của $G$.
3. Nhóm vòng tại $x$ là nhóm con ổn định $G_x$. Với một mũi tên $g$ từ $x$ tới $y$, ánh xạ $h \mapsto g h g^{-1}$ là một đẳng cấu $G_x \to G_y$. Với $y$ trong quỹ đạo của $x$, có đúng $|G_x|$ mũi tên từ $x$ tới $y$.
4. Chọn một điểm $x_C$ trong mỗi thành phần $C$. Khi đó
$$\sum_{C} \frac{1}{|G_{x_C}|} = \frac{|X|}{|G|}.$$
:::

::: proof

1. Nếu $g \cdot x = y$ và $h \cdot y = z$, thì $(hg) \cdot x = h \cdot (g \cdot x) = z$, nên hợp thành là một mũi tên từ $x$ tới $z$. Đơn vị thỏa mãn $e \cdot x = x$, và $eg = g = ge$. Phép hợp thành có tính kết hợp, vì phép nhân của $G$ có tính kết hợp. Nghịch đảo của $g$ từ $x$ tới $y$ là $g^{-1}$, vì $g^{-1} \cdot y = g^{-1} \cdot (g \cdot x) = x$.
2. Có một mũi tên từ $x$ tới $y$ khi và chỉ khi $y = g \cdot x$ với một $g$ nào đó, tức là khi $y$ nằm trong quỹ đạo $G \cdot x$.
3. Các mũi tên từ $x$ tới $x$ là các $g$ với $g \cdot x = x$, tức là $G_x$, và hợp thành của chúng là phép nhân của $G$. Cho $g \cdot x = y$ và $h \in G_x$. Khi đó $(g h g^{-1}) \cdot y = g \cdot (h \cdot x) = g \cdot x = y$, nên $g h g^{-1} \in G_y$. Ánh xạ $h \mapsto g h g^{-1}$ bảo toàn tích, và $k \mapsto g^{-1} k g$ là nghịch đảo của nó theo cùng phép tính đó. Một phần tử $k$ là một mũi tên từ $x$ tới $y$ khi và chỉ khi $g^{-1} k \in G_x$, nên các mũi tên từ $x$ tới $y$ tạo thành lớp kề $g G_x$, có $|G_x|$ phần tử.
4. Theo định lý quỹ đạo-nhóm con ổn định (@thm:act-orbit-stabilizer), $|C| \cdot |G_x| = |G|$ với mỗi $x$ trong một thành phần $C$. Vậy $1 / |G_{x_C}| = |C| / |G|$. Các quỹ đạo tạo thành một phân hoạch của $X$ (@prop:act-orbits-partition), nên tổng các số $|C|$ là $|X|$.
:::

Hai mũi tên từ $x$ tới $y$ có thể cho hai đẳng cấu $G_x \to G_y$ khác nhau. Tương tự, hai đường $p, q : x = y$ cho hai tương đương $(x = x) \simeq (y = y)$: các phép vận chuyển dọc theo $p$ và dọc theo $q$ trong họ $z \mapsto z = z$, và theo @thm:pths-transport-paths phần 4, chúng là các phép liên hợp.

## Hai tác động của nhóm đối xứng

::: example ex:pths-s3-points (Nhóm đối xứng trên ba điểm)
Cho $S_3$ tác động lên $\{1, 2, 3\}$. Tác động này bắc cầu, nên $X /\!\!/ S_3$ có một thành phần. Nhóm con ổn định của $1$ là $\{e, (2\,3)\}$, nên mỗi nhóm vòng có $2$ phần tử. Từ $1$ tới $2$ có hai mũi tên, $(1\,2)$ và $(1\,2\,3)$. Tổng ở phần 4 là $\frac{1}{2} = \frac{3}{6}$.
:::

::: example ex:pths-s3-conjugation (Nhóm đối xứng tác động bằng phép liên hợp)
Cho $S_3$ tác động lên chính nó bởi $g \cdot x := g x g^{-1}$. Các quỹ đạo là các lớp liên hợp: $\{e\}$, ba chuyển vị, và hai chu trình độ dài 3. Nhóm con ổn định của $x$ là tâm hóa tử của $x$. Vậy các nhóm vòng có cấp $6$, $2$ và $3$: cả nhóm tại $e$, nhóm $\{e, (1\,2)\}$ tại $(1\,2)$, và nhóm cyclic cấp $3$ tại $(1\,2\,3)$. Tổng ở phần 4 là $\frac{1}{6} + \frac{1}{2} + \frac{1}{3} = 1 = \frac{6}{6}$. @fig:pths-action vẽ grupoit này.
:::

::: figure fig:pths-action {fig=f11-pths-action width=0.9}
Grupoit tác động của $S_3$ tác động lên chính nó bằng phép liên hợp. Nó có ba thành phần: phần tử đơn vị $e$, ba chuyển vị, và hai chu trình độ dài 3. Mỗi đoạn nối hai vật đại diện cho các mũi tên giữa chúng: hai mũi tên theo mỗi chiều giữa các chuyển vị, và ba mũi tên theo mỗi chiều giữa hai chu trình. Số ghi tại mỗi vật là cấp của nhóm vòng của nó: $6$, $2$ và $3$.
:::

Chương trình trong examples/F11/groupoids dựng grupoit tác động từ tác động, đúng như trong định nghĩa.

```go file=examples/F11/groupoids/groupoids.go region=groupoid
// Arrows returns the arrows from x to y of the action groupoid: the elements g of the group with g·x = y.
func (a Action) Arrows(x, y int) []Perm {
    var out []Perm
    for _, g := range a.Group {
        if a.Act(g, x) == y {
            out = append(out, g)
        }
    }
    return out
}

// LoopGroup returns the loop group at x: the arrows from x to x, which form the stabilizer of x.
func (a Action) LoopGroup(x int) []Perm {
    return a.Arrows(x, x)
}
```

Các phép kiểm thử của nó tính các thành phần và các nhóm vòng của cả hai tác động của $S_3$. Chúng kiểm tra phần 3 cho cả hai tác động của $S_3$ và cho $S_4$ trên bốn điểm, và kiểm tra tổng ở phần 4 cho cả hai tác động của $S_n$ với $n \le 4$.

## Grupoit làm mô hình của các kiểu

Hofmann và Streicher đọc mỗi kiểu như một grupoit và mỗi kiểu đồng nhất như một tập các mũi tên [@hofmann1998]. Đó là [[groupoid-model]] của F7 (@thm:idty-hofmann-streicher). Trong mô hình này, kiểu $x = y$ là một tập, nên hai đường $p, q : x = y$ hoặc bằng nhau hoặc không, và không có gì ở phía trên chúng. Mỗi luật của chương này trở thành một đẳng thức giữa các mũi tên, và mỗi luật giữa các luật đều đúng, vì không có gì ở phía trên các mũi tên. Một grupoit có một nhóm vòng với nhiều hơn một phần tử cho ta một vòng $\ell \ne \mathrm{refl}$, nên tính duy nhất của chứng minh đồng nhất không chứng minh được.

Mô hình này đánh mất các đường ở những tầng cao hơn, còn lý thuyết kiểu thì có chúng. Lumsdaine [@lumsdaine2010], cùng van den Berg và Garner [@vandenberg2011], đã chứng minh rằng mỗi kiểu mang cấu trúc của một $\omega$-grupoit yếu. Cấu trúc này dùng các kiểu đồng nhất ở mọi tầng. Không chứng minh nào trong cuốn này dùng định lý của họ. Với các mô hình có cấu trúc ở những tầng cao hơn, Awodey và Warren đọc các kiểu đồng nhất như các vật đường trong lý thuyết đồng luân [@awodey2009]. Chương 12 trở lại với các mô hình.

::: check chk:pths-groupoid-models

1. Trong $X /\!\!/ S_3$ của tác động trên ba điểm, có bao nhiêu mũi tên từ $2$ tới $3$?
2. Cho $\mathbb{Z}/4$ tác động lên chính nó bằng phép cộng. Grupoit tác động có bao nhiêu thành phần, và có bao nhiêu mũi tên từ $0$ tới $0$?
3. Trong mô hình grupoit, kiểu $\ell = \ell$ là gì với một vòng $\ell$?
:::
