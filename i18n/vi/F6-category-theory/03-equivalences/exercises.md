---
title: Bài tập
source: content/F6-category-theory/03-equivalences/exercises.md
source_hash: "568e501d"
translator: agent
reviewed_by: ""
---

::: exercise exr:eqv-exponent-two {level=1}
Cho $A$ là một nhóm abel sao cho $a + a = 0$ với mọi $a \in A$. Chứng minh rằng $A$ trở thành một không gian vectơ trên trường $\mathbb{F}_2$ có hai phần tử theo đúng một cách. Sau đó chứng minh rằng phạm trù con đầy của $\mathsf{Ab}$ gồm các nhóm này đẳng cấu với $\mathsf{Vect}_{\mathbb{F}_2}$.
:::

::: exercise exr:eqv-two-one {level=1}
Cho $\mathsf{1}$ là phạm trù có một vật và một cấu xạ, và $\mathsf{2}$ là tập sắp thứ tự bộ phận $0 < 1$. Chứng minh rằng không có hàm tử $\mathsf{1} \to \mathsf{2}$ nào và không có hàm tử $\mathsf{2} \to \mathsf{1}$ nào là một tương đương. Vậy $\mathsf{1}$ và $\mathsf{2}$ không tương đương.
:::

::: exercise exr:eqv-preorder-skeleton {level=1}
Sắp thứ tự các số nguyên theo quan hệ chia hết: $a \le b$ khi $a$ chia hết $b$. Chứng minh rằng đây là một tiền thứ tự, và tìm các lớp vật đẳng cấu với nhau của nó. Mô tả một khung. Số nguyên nào là phần tử lớn nhất của khung?
:::

::: exercise exr:eqv-initial {level=1}
Tìm các vật đầu và các vật cuối của $\mathrm{Mat}_K$ và của $\mathsf{FinVect}_K$. Kiểm tra rằng hàm tử $M$ của @thm:eqv-mat-vect gửi chúng đến nhau, như @prop:eqv-preserves đã nói.
:::

::: exercise exr:eqv-group-categories {level=1}
Cho $G$ và $H$ là hai nhóm. Chứng minh rằng $\mathsf{B}G \simeq \mathsf{B}H$ khi và chỉ khi $G \cong H$.
:::

::: exercise exr:eqv-opposite-equivalence {level=2}
1. Chứng minh rằng một tương đương $F \colon \mathcal{C} \to \mathcal{D}$ cho một tương đương $\mathcal{C}^{\mathrm{op}} \to \mathcal{D}^{\mathrm{op}}$ có cùng tác động trên các vật và các cấu xạ.
2. Chứng minh rằng tập sắp thứ tự bộ phận $(\mathbb{Z}, \le)$ đẳng cấu với tập sắp thứ tự đối của nó.
3. Chứng minh rằng tập sắp thứ tự bộ phận $(\mathbb{N}, \le)$ không tương đương với tập sắp thứ tự đối của nó. (Dùng @prop:eqv-preserves.)
:::

::: exercise exr:eqv-polynomials {level=2}
Cho $K$ là một trường, và với $n \ge 0$, gọi $P_n$ là không gian các đa thức trên $K$ có bậc nhỏ hơn $n$, với $P_0 = \{0\}$.

1. Chứng minh rằng phạm trù con đầy của $\mathsf{FinVect}_K$ gồm các không gian $P_n$ là một khung.
2. Với các cơ sở $1, t, \dots, t^{n-1}$, hãy mô tả một tương đương giữa khung này và $\mathrm{Mat}_K$. Nó có phải là một đẳng cấu phạm trù không?
3. Phép lấy đạo hàm $P_3 \to P_3$ cho ma trận nào?
:::

::: exercise exr:eqv-bijections-skeleton {level=2}
Cho $\mathcal{B}$ là grupoit gồm các tập hữu hạn và các song ánh giữa chúng. Cho $\mathcal{S}$ là phạm trù có các vật $0, 1, 2, \dots$, với $\mathcal{S}(n, n) = S_n$ là nhóm đối xứng trên $\{1, \dots, n\}$, trong đó $S_0$ là nhóm tầm thường, và không có cấu xạ nào giữa hai vật khác nhau. Chứng minh rằng $\mathcal{B} \simeq \mathcal{S}$. Điều này liên hệ thế nào với @ex:eqv-bijections?
:::

::: exercise exr:eqv-pointed {level=2}
Một tập có điểm gốc là một tập $X$ cùng một phần tử được chọn $x_0$, và một cấu xạ $(X, x_0) \to (Y, y_0)$ là một ánh xạ $f$ với $f(x_0) = y_0$. Một hàm bộ phận $X \rightharpoonup Y$ là một hàm $g \colon D \to Y$ đi từ một tập con $D \subseteq X$. Hợp thành của $g \colon X \rightharpoonup Y$ và $h \colon Y \rightharpoonup Z$ xác định tại $x$ khi $g$ xác định tại $x$ và $h$ xác định tại $g(x)$.

1. Chứng minh rằng các tập và các hàm bộ phận tạo thành một phạm trù $\mathsf{Par}$.
2. Chứng minh rằng $(X, x_0) \mapsto X \setminus \{x_0\}$ cho một hàm tử từ các tập có điểm gốc đến $\mathsf{Par}$, trong đó $f$ đi đến thu hẹp của $f$ trên các điểm $x$ với $f(x) \ne y_0$.
3. Chứng minh rằng hàm tử này là một tương đương. Nó có phải là một đẳng cấu phạm trù không?
:::

::: exercise exr:eqv-character-compute {level=2}
Dùng các đặc trưng của @prop:eqv-finite-abelian.

1. Liệt kê các đặc trưng của $A = \mathbb{Z}/2 \times \mathbb{Z}/4$ qua các giá trị của chúng tại $(1, 0)$ và $(0, 1)$. Chứng minh rằng $\widehat{A} \cong A$.
2. Cho $i \colon \mathbb{Z}/2 \to \mathbb{Z}/4$ là ánh xạ $x \mapsto 2x$. Tính $\widehat{i} \colon \widehat{\mathbb{Z}/4} \to \widehat{\mathbb{Z}/2}$. Chứng minh rằng $i$ là đơn ánh và $\widehat{i}$ là toàn ánh.
:::

::: exercise exr:eqv-skeletons-iso {level=3}
1. Chứng minh rằng một tương đương giữa hai phạm trù khung là một đẳng cấu phạm trù.
2. Cho $\mathcal{S}$ là một khung của $\mathcal{C}$ và $\mathcal{T}$ là một khung của $\mathcal{D}$. Chứng minh rằng $\mathcal{C} \simeq \mathcal{D}$ khi và chỉ khi $\mathcal{S} \cong \mathcal{T}$.
:::

::: exercise exr:eqv-unique-inverse {level=3}
Cho $F \colon \mathcal{C} \to \mathcal{D}$ là một hàm tử, và cho $G$ và $G'$ đều là các tương đương nghịch đảo của $F$, với các đẳng cấu tự nhiên $\eta, \varepsilon$ cho $G$ và $\eta', \varepsilon'$ cho $G'$. Chứng minh rằng $G \cong G'$, bằng một đẳng cấu tự nhiên dựng từ $\eta$ và $\varepsilon'$. Suy ra rằng các hàm tử $G$ trong chứng minh của @thm:eqv-criterion ứng với hai cách chọn khác nhau thì đẳng cấu tự nhiên với nhau.
:::

::: exercise exr:eqv-boolean-atoms {level=3}
1. Cho $B$ là tập các ước dương của $30$, với $b \wedge c = \gcd(b, c)$, $b \vee c = \operatorname{lcm}(b, c)$, $b' = 30/b$, $0 = 1$ và $1 = 30$. Chứng minh rằng $B$ là một đại số Boole. Tìm các nguyên tử của nó và một tập $X$ với $B \cong \mathcal{P}(X)$.
2. Chứng minh rằng một đại số Boole hữu hạn có $2^n$ phần tử với một $n \ge 0$ nào đó. Suy ra rằng các ước của $12$ với $\gcd$ và $\operatorname{lcm}$ không tạo thành một đại số Boole với bất kỳ phép lấy phần bù nào.
3. Theo @thm:eqv-boolean, ánh xạ nào giữa các tập hữu hạn tương ứng với đồng cấu từ các ước của $6$ đến các ước của $30$ gửi $2$ đến $2$ và gửi $3$ đến $15$?
:::

::: exercise exr:eqv-groupoid-connected {level=3}
Cho $\mathcal{G}$ là một grupoit. Với mỗi lớp $c$ các vật đẳng cấu với nhau, chọn một vật $X_c$ trong lớp đó, và gọi $G_c$ là nhóm các tự đẳng cấu của $X_c$.

1. Chứng minh rằng $\mathcal{G}$ tương đương với phạm trù có một vật cho mỗi lớp $c$, với các cấu xạ từ $c$ đến $c$ là các phần tử của $G_c$, và không có cấu xạ nào giữa hai vật khác nhau.
2. Suy ra rằng hai grupoit tương đương khi và chỉ khi có một song ánh giữa các lớp của chúng sao cho hai lớp tương ứng có các nhóm đẳng cấu với nhau.
:::

::: exercise exr:eqv-stone {level=4 source=stone1936}
Stone đã chứng minh rằng các đại số Boole cũng chính là các vành mà mọi phần tử đều thỏa mãn $x^2 = x$ [@stone1936]. Một vành như vậy có $1$ được gọi là một vành Boole.

1. Chứng minh rằng trong một vành Boole, $x + x = 0$ và $xy = yx$. (Khai triển $(x + x)^2$ và $(x + y)^2$.)
2. Trong một vành Boole, đặt $x \wedge y = xy$, $x \vee y = x + y + xy$ và $x' = 1 + x$. Chứng minh rằng ta được một đại số Boole.
3. Trong một đại số Boole, đặt $x + y = (x \wedge y') \vee (x' \wedge y)$ và $xy = x \wedge y$. Chứng minh rằng ta được một vành Boole.
4. Chứng minh rằng hai cách chuyển này là nghịch đảo của nhau, và một ánh xạ là một đồng cấu đại số Boole khi và chỉ khi nó là một đồng cấu vành giữ $1$. Suy ra rằng phạm trù các đại số Boole đẳng cấu với phạm trù các vành Boole. Trong $\mathcal{P}(X)$, $x + y$ là gì?
:::

::: exercise exr:eqv-morita {level=4 source=andersonfuller1992}
Cho $R$ là một vành, $n \ge 1$, và $S = M_n(R)$ là vành các ma trận cấp $n \times n$ trên $R$. Viết $e_{ij}$ cho ma trận có $1$ tại vị trí $(i, j)$ và $0$ ở mọi vị trí khác [@andersonfuller1992].

1. Với một môđun $M$ trên $R$, chứng minh rằng các cột $M^n$ tạo thành một môđun trên $S$ với phép nhân một ma trận với một cột. Chứng minh rằng $M \mapsto M^n$ là một hàm tử $\mathsf{Mod}_R \to \mathsf{Mod}_S$.
2. Với một môđun $N$ trên $S$, chứng minh rằng $e_{11} N$ là một môđun trên $R$, trong đó $r$ tác động như ma trận $r e_{11}$. Chứng minh rằng $N \mapsto e_{11} N$ là một hàm tử $\mathsf{Mod}_S \to \mathsf{Mod}_R$.
3. Chứng minh rằng $e_{11}(M^n) \cong M$ và $N \cong (e_{11} N)^n$, qua $u \mapsto (e_{11} u, e_{12} u, \dots, e_{1n} u)$, một cách tự nhiên. Suy ra rằng $\mathsf{Mod}_R \simeq \mathsf{Mod}_S$.
4. Cho $R = K$ là một trường và $n = 2$. Chứng minh rằng các vành $K$ và $M_2(K)$ không đẳng cấu, mặc dù các phạm trù môđun của chúng tương đương.
:::

::: exercise exr:eqv-finset-count {level=2 compute=true}
Hàm `FinSets(k)` của gói `equiv` dựng phạm trù con đầy của $\mathsf{FinSet}$ gồm các tập $\{0, \dots, n - 1\}$ với $n \le k$.

1. Chứng minh bằng tay rằng `FinSets(4)` có $499$ cấu xạ.
2. Trong số đó có bao nhiêu đẳng cấu?
3. Chạy `Classes` và `Skeleton` trên `FinSets(4)`. Kiểm tra rằng có $5$ lớp và khung có $499$ cấu xạ. Vì sao?
:::

::: exercise exr:eqv-lean-faithful {level=2 lean=true}
Trong Mathlib, một hàm tử `F : C ⥤ D` là trung thành khi nó có một thể hiện `F.Faithful`, và khi đó `F.map_injective` nói rằng `F.map` là đơn ánh trên mỗi tập hom. Hợp thành của `F` và `G` là `F ⋙ G`. Hãy chứng minh rằng hợp thành của hai hàm tử trung thành là trung thành:

```lean
import Mathlib.CategoryTheory.Equivalence
open CategoryTheory

example {C D E : Type*} [Category C] [Category D] [Category E] (F : C ⥤ D) (G : D ⥤ E)
    [F.Faithful] [G.Faithful] : (F ⋙ G).Faithful where
  map_injective := sorry
```

Mathlib có kết quả này dưới tên `Functor.Faithful.comp`. Cấu trúc `Equivalence` của Mathlib, viết là `C ≌ D`, chứa các hàm tử và các đẳng cấu tự nhiên `unitIso` và `counitIso`.
:::

::: lean exr:eqv-lean-faithful
:::

## Cùng trao đổi

- Hãy giải thích cho một người bạn biết đại số tuyến tính vì sao câu “một ma trận cũng chính là một ánh xạ tuyến tính” vừa đúng vừa sai. Nửa nào là @prop:eqv-mat-not-iso, và nửa nào là @thm:eqv-mat-vect?
- Định nghĩa của một tương đương đòi hỏi $G \circ F \cong 1$, chứ không phải $G \circ F = 1$. Hãy thảo luận vì sao các đẳng thức giữa các hàm tử là quá mạnh, lấy $\mathsf{FinSet}$ và khung của nó làm ví dụ.
- Một khung có một vật của mỗi loại, và nó duy nhất sai khác đẳng cấu. Vì sao các nhà toán học vẫn thích $\mathsf{FinVect}_K$ hơn $\mathrm{Mat}_K$, và thích $\mathsf{FinSet}$ hơn khung của nó?
- Hãy thảo luận khẳng định “một không gian được biết qua các hàm trên nó”. Những đối ngẫu nào của @sec:eqv-duality ủng hộ khẳng định này?
- Một dự án nhỏ: với gói `equiv`, hãy dựng grupoit gồm các tập hữu hạn có nhiều nhất bốn phần tử và các song ánh giữa chúng. Tính khung của nó, và so sánh các nhóm tự đẳng cấu với @exr:eqv-groupoid-connected.
