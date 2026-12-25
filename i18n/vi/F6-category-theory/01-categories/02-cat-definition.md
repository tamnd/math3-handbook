---
title: Phạm trù và biểu đồ giao hoán
source: content/F6-category-theory/01-categories/02-cat-definition.md
source_hash: "d40ba044"
translator: agent
reviewed_by: ""
---

@sec:cat-opening đã tìm ra ba sự kiện mà các mũi tên của bốn cuốn sách có chung: chúng hợp thành được, phép hợp thành có tính kết hợp, và mỗi vật có một mũi tên đồng nhất. Mục này biến ba sự kiện đó thành một định nghĩa, và kiểm tra định nghĩa trên các phạm trù của các cuốn sách trước.

## Định nghĩa

::: definition def:cat-category (Phạm trù)
Một **phạm trù** $\mathcal{C}$ gồm các dữ liệu sau.

1. Một lớp $\operatorname{ob} \mathcal{C}$, các phần tử của nó là các *vật* của $\mathcal{C}$.
2. Với mỗi hai vật $X$ và $Y$, một tập $\mathcal{C}(X, Y)$, các phần tử của nó là các **cấu xạ** từ $X$ đến $Y$. Ta viết $f \colon X \to Y$ thay cho $f \in \mathcal{C}(X, Y)$, và gọi $X$ là *nguồn*, $Y$ là *đích* của $f$.
3. Với mỗi ba vật $X$, $Y$ và $Z$, một *phép hợp thành* biến $f \colon X \to Y$ và $g \colon Y \to Z$ thành một cấu xạ $g \circ f \colon X \to Z$.
4. Với mỗi vật $X$, một cấu xạ $1_X \colon X \to X$, gọi là **cấu xạ đồng nhất** của $X$.

Các dữ liệu này thỏa mãn hai tiên đề.

1. Tính kết hợp: $h \circ (g \circ f) = (h \circ g) \circ f$ với mọi $f \colon W \to X$, $g \colon X \to Y$ và $h \colon Y \to Z$.
2. Luật đơn vị: $1_Y \circ f = f$ và $f \circ 1_X = f$ với mọi $f \colon X \to Y$.

Ta cũng đòi hỏi các tập $\mathcal{C}(X, Y)$ rời nhau với các cặp $(X, Y)$ khác nhau, để mỗi cấu xạ có một nguồn và một đích.
:::

::: lean def:cat-category
:::

Tập $\mathcal{C}(X, Y)$ là **tập hom** từ $X$ đến $Y$. Nhiều sách viết nó là $\operatorname{Hom}(X, Y)$, với tên của phạm trù làm chỉ số dưới khi phạm trù chưa rõ. Cấu xạ còn được gọi là *mũi tên*, và với phần lớn các phạm trù trong chương này, chúng là các ánh xạ thuộc một loại nào đó. Lớp các vật có thể quá lớn để là một tập, như lớp của mọi tập. @sec:cat-size quay lại điểm này.

Cấu xạ hợp thành $g \circ f$ chỉ được định nghĩa khi đích của $f$ là nguồn của $g$. Nó được đọc là “$g$ sau $f$”, như với hàm: trước hết là $f$, rồi đến $g$. Ta cũng viết $gf$ thay cho $g \circ f$. Mathlib viết theo thứ tự ngược lại: `f ≫ g` của Mathlib là $g \circ f$ của ta.

## Biểu đồ giao hoán

Các tiên đề là các đẳng thức giữa các cấu xạ, và hình vẽ thể hiện các đẳng thức như vậy rõ nhất. Một biểu đồ là một hình vẽ trong đó các vật là các điểm và các cấu xạ là các mũi tên giữa chúng.

::: definition def:cat-commutative-diagram (Biểu đồ giao hoán) {lean="none: thư viện này chỉ có hình vuông giao hoán, chưa có biểu đồ giao hoán với hình dạng bất kỳ"}
Một biểu đồ trong một phạm trù là một tập các vật và các cấu xạ giữa chúng, được vẽ thành các điểm và các mũi tên. Một **biểu đồ giao hoán** là một biểu đồ trong đó hai đường đi bất kỳ theo các mũi tên có cùng điểm đầu và cùng điểm cuối thì có cùng cấu xạ hợp thành.
:::

Ta nói một biểu đồ *giao hoán* khi nó là một biểu đồ giao hoán. Một tam giác với $f \colon X \to Y$, $g \colon Y \to Z$ và $h \colon X \to Z$ giao hoán khi $h = g \circ f$. Một hình vuông với $f \colon A \to B$, $g \colon B \to D$, $u \colon A \to C$ và $v \colon C \to D$ giao hoán khi $g \circ f = v \circ u$. Một đường đi độ dài không tại một vật là cấu xạ đồng nhất của vật đó, nên một vòng $e \colon X \to X$ trong một biểu đồ giao hoán phải là $1_X$, trừ khi ta nói rằng vòng đó được loại ra.

@fig:cat-axioms vẽ hai tiên đề thành các biểu đồ giao hoán. Ở hình bên trái, các đường đi từ $W$ đến $Z$ qua hai cấu xạ hợp thành là hai vế của luật kết hợp. Tiên đề nói rằng cả biểu đồ giao hoán. Ở hình bên phải, mỗi tam giác có một cấu xạ đồng nhất ở một cạnh.

::: figure fig:cat-axioms {fig=f6-cat-axioms width=0.95}
Các tiên đề của một phạm trù dưới dạng biểu đồ giao hoán. Trái: tính kết hợp, $h \circ (g \circ f) = (h \circ g) \circ f$; các mũi tên cong là $g \circ f$ và $h \circ g$, và mũi tên dài là giá trị chung. Phải: các luật đơn vị $1_Y \circ f = f$ và $f \circ 1_X = f$. Chương trình kiểm tra cả hai luật cho mọi hàm giữa các tập có hai và ba phần tử.
:::

Tính kết hợp có một hệ quả hữu ích: hợp thành của $n$ cấu xạ không cần dấu ngoặc. Chứng minh là phép quy nạp giống như với tích của $n$ phần tử của một nhóm (A3), vì nó chỉ dùng luật kết hợp. Vậy ta viết $h \circ g \circ f$ và $f_n \circ \dots \circ f_1$.

## Các phạm trù của các cuốn sách trước

Mỗi ví dụ sau đây là một phạm trù. Trong mỗi ví dụ, phép hợp thành là hàm hợp và cấu xạ đồng nhất là hàm đồng nhất. Khi đó hai tiên đề đúng vì chúng đúng với các hàm (F1). Điều duy nhất cần chứng minh là hợp thành của hai cấu xạ lại là một cấu xạ, và hàm đồng nhất là một cấu xạ.

::: example ex:cat-concrete (Phạm trù các tập có cấu trúc)
1. $\mathsf{Set}$: các vật là mọi tập, và các cấu xạ từ $X$ đến $Y$ là các hàm $X \to Y$.
2. $\mathsf{Grp}$: các nhóm và các đồng cấu nhóm. Hợp thành của các đồng cấu là một đồng cấu, vì $g(f(ab)) = g(f(a) f(b)) = g(f(a)) g(f(b))$.
3. $\mathsf{Ab}$: các nhóm abel và các đồng cấu nhóm.
4. $\mathsf{Ring}$: các vành có $1$ và các đồng cấu vành, tức các đồng cấu biến $1$ thành $1$ (A4). $\mathsf{CRing}$: các vành giao hoán và các đồng cấu vành.
5. $\mathsf{Vect}_K$: các không gian vectơ trên một trường $K$ và các ánh xạ $K$-tuyến tính (A1). Tổng quát hơn, $\mathsf{Mod}_R$: các môđun trên một vành $R$ và các đồng cấu môđun (A4).
6. $\mathsf{Top}$: các không gian tôpô và các ánh xạ liên tục. Hợp thành của các ánh xạ liên tục là liên tục, vì $(g \circ f)^{-1}(U) = f^{-1}(g^{-1}(U))$ (G1).
7. $\mathsf{Pos}$: các tập sắp thứ tự bộ phận và các ánh xạ đơn điệu, tức các ánh xạ $f$ có $f(x) \le f(y)$ mỗi khi $x \le y$.
8. $\mathsf{Mon}$: các vị nhóm và các đồng cấu vị nhóm, tức các ánh xạ bảo toàn phép nhân và biến $1$ thành $1$.
:::

Điều kiện rời nhau trong @def:cat-category ẩn chứa một điểm nhỏ. Trong $\mathsf{Set}$, hàm $x \mapsto x^2$ từ $\mathbb{Z}$ đến $\mathbb{Z}$ và hàm $x \mapsto x^2$ từ $\mathbb{Z}$ đến $\mathbb{N}$ có cùng các giá trị. Chúng là hai cấu xạ khác nhau, vì đích của chúng khác nhau. Vậy một cấu xạ của $\mathsf{Set}$ là một hàm cùng với đích của nó. F1 đã coi đích là một phần của hàm, nên trong thực hành không có gì thay đổi.

::: pitfall pit:cat-same-underlying (Cùng một ánh xạ có thể là hai cấu xạ)
Một cấu xạ mang theo nguồn và đích của nó, và trong một phạm trù các tập có cấu trúc, nó còn mang theo cả cấu trúc. Hàm đồng nhất của $\mathbb{R}$ là một cấu xạ của $\mathsf{Top}$ từ $\mathbb{R}$ với tôpô thông thường đến $\mathbb{R}$ với tôpô thô. Nó là một cấu xạ khác với cấu xạ đồng nhất $1_{\mathbb{R}}$, và nó không có nghịch đảo trong $\mathsf{Top}$, vì hàm đồng nhất theo chiều ngược lại không liên tục.
:::

Cấu xạ đồng nhất của một vật được các tiên đề xác định, nên dữ liệu ở ý 4 không thật sự là một lựa chọn.

::: proposition prop:cat-identity-unique (Cấu xạ đồng nhất là duy nhất)
Cho $X$ là một vật của một phạm trù. Nếu $e \colon X \to X$ và $e' \colon X \to X$ đều thỏa mãn các luật đơn vị thì $e = e'$.
:::

::: proof
Hợp thành hai cấu xạ đó: $e' \circ e = e$, vì $e'$ là một cấu xạ đồng nhất, và $e' \circ e = e'$, vì $e$ là một cấu xạ đồng nhất. Vậy $e = e'$.
:::

::: lean prop:cat-identity-unique
:::

Đây là chứng minh rằng một nhóm có duy nhất một phần tử đơn vị, và nó chỉ dùng mũi tên. Đó là chứng minh đầu tiên trong cuốn sách này đúng trong mọi phạm trù cùng một lúc.

## Kiểm tra các tiên đề bằng máy

Một phạm trù hữu hạn có thể được cho bằng một bảng. Đánh số các vật $0, \dots, n - 1$ và các cấu xạ $0, \dots, m - 1$. Lưu nguồn, đích và các cấu xạ đồng nhất thành các danh sách, và lưu phép hợp thành thành một bảng $m \times m$, với một ô trống ở những chỗ các đầu mút không khớp nhau. Gói `fincat` lưu một phạm trù theo cách này, và kiểm tra các tiên đề bằng cách thử mọi trường hợp.

::: algorithm alg:cat-check (Kiểm tra các tiên đề của một phạm trù hữu hạn)
1. kiểm tra rằng mỗi nguồn và mỗi đích là một vật, và cấu xạ đồng nhất của $x$ đi từ $x$ đến $x$
2. với mỗi cặp cấu xạ $(g, f)$
3. | kiểm tra rằng $g \circ f$ được định nghĩa khi và chỉ khi đích của $f$ là nguồn của $g$
4. | nếu nó được định nghĩa, kiểm tra rằng $g \circ f$ đi từ nguồn của $f$ đến đích của $g$
5. với mỗi cấu xạ $f \colon x \to y$, kiểm tra $1_y \circ f = f$ và $f \circ 1_x = f$
6. với mỗi bộ ba hợp thành được $(h, g, f)$, kiểm tra $h \circ (g \circ f) = (h \circ g) \circ f$
:::

::: lean alg:cat-check
:::

```go file=examples/F6/fincat/fincat.go region=check
for _, f := range append(append([]int{}, c.Src...), c.Tgt...) {
    if f < 0 || f >= c.Objects {
        return errors.New("fincat: a morphism has no object as its source or target")
    }
}
for x, i := range c.Id { // the identity of x goes from x to x
    if c.Src[i] != x || c.Tgt[i] != x {
        return fmt.Errorf("fincat: the identity of %d does not go from %d to %d", x, x, x)
    }
}
for g := 0; g < m; g++ { // composites exist exactly for matching ends
    for f := 0; f < m; f++ {
        h := c.Comp[g][f]
        if c.Tgt[f] != c.Src[g] {
            if h != None {
                return fmt.Errorf("fincat: %s ∘ %s is defined, but the ends do not match", c.Name(g), c.Name(f))
            }
            continue
        }
        if h < 0 || h >= m || c.Src[h] != c.Src[f] || c.Tgt[h] != c.Tgt[g] {
            return fmt.Errorf("fincat: %s ∘ %s has the wrong source or target", c.Name(g), c.Name(f))
        }
    }
}
for f := 0; f < m; f++ { // identity laws
    if c.Comp[c.Id[c.Tgt[f]]][f] != f || c.Comp[f][c.Id[c.Src[f]]] != f {
        return fmt.Errorf("fincat: an identity law fails at %s", c.Name(f))
    }
}
for h := 0; h < m; h++ { // associativity: h ∘ (g ∘ f) = (h ∘ g) ∘ f
    for g := 0; g < m; g++ {
        if c.Tgt[g] != c.Src[h] {
            continue
        }
        for f := 0; f < m; f++ {
            if c.Tgt[f] != c.Src[g] {
                continue
            }
            if c.Comp[h][c.Comp[g][f]] != c.Comp[c.Comp[h][g]][f] {
                return fmt.Errorf("fincat: associativity fails at %s, %s, %s", c.Name(h), c.Name(g), c.Name(f))
            }
        }
    }
}
```

Với $m$ cấu xạ, bước cuối làm nhiều nhất $m^3$ phép thử, đủ nhanh với các phạm trù nhỏ của mục sau. Chương trình báo lỗi đầu tiên mà nó gặp. Phép thử `TestNotACategory` đưa cho chương trình hai bảng hỏng. Trong bảng thứ nhất, quan hệ $0 \le 1 \le 2$ thiếu $0 \le 2$, nên thiếu một cấu xạ hợp thành. Trong bảng thứ hai, $1_1 \circ u$ được đặt bằng $v$, và chương trình báo rằng một luật đơn vị không đúng tại $u$.

::: check chk:cat-definition
1. Trong $\mathsf{Grp}$, cấu xạ đồng nhất của $\mathbb{Z}/3$ là gì, và vì sao nó là một đồng cấu?
2. Một tam giác có $f \colon X \to Y$, $g \colon Y \to X$ và $1_X$ ở cạnh thứ ba. Khi nào tam giác đó giao hoán?
3. Ánh xạ hằng từ $\mathbb{R}$ đến $\{0\}$ và ánh xạ hằng từ $\mathbb{R}$ đến $\{0, 1\}$ với giá trị $0$: chúng có là cùng một cấu xạ của $\mathsf{Set}$ không?
:::
