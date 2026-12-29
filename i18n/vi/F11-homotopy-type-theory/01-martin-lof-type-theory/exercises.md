---
title: "Bài tập"
source: content/F11-homotopy-type-theory/01-martin-lof-type-theory/exercises.md
source_hash: "0361ef5c"
translator: agent
reviewed_by: ""
---

::: exercise exr:mltt-unit-eliminator {level=1}
Hãy viết hàm khử của $\mathbf{1}$ cùng quy tắc tính của nó. Sau đó chứng minh rằng mỗi $x : \mathbf{1}$ bằng $\star$: đưa ra một phần tử của $\Pi(x : \mathbf{1})\, (x = \star)$, và nêu động cơ và trường hợp của nó.
:::

::: exercise exr:mltt-double-pred {level=1}
Hãy định nghĩa $\mathrm{double} : \mathbb{N} \to \mathbb{N}$ với $\mathrm{double}(n) = 2n$, và hàm liền trước $\mathrm{pred}_{\mathbb{N}} : \mathbb{N} \to \mathbb{N}$ với $\mathrm{pred}_{\mathbb{N}}(0) \equiv 0$, cả hai bằng hàm khử của $\mathbb{N}$. Hãy tính $\mathrm{double}(3)$ và $\mathrm{pred}_{\mathbb{N}}(3)$ từng bước, và nêu tên quy tắc của mỗi bước.
:::

::: exercise exr:mltt-sum-maps {level=1}
Cho $A$, $B$ và $C$ là các kiểu. Hãy định nghĩa một hàm $\Phi : (A + B \to C) \to (A \to C) \times (B \to C)$ và một hàm $\Psi$ theo chiều ngược lại. Chỉ ra rằng $\Phi(\Psi(u)) = u$ với mỗi $u$, và rằng $\Psi(\Phi(h))(x) = h(x)$ với mỗi $h$ và mỗi $x : A + B$. Trên một cặp $u \equiv (f, g)$, đẳng thức nào trong số này đúng theo phán đoán?
:::

::: exercise exr:mltt-swap-product {level=1}
Hãy định nghĩa $\mathrm{swap} : A \times B \to B \times A$ bằng các phép chiếu. Hãy tính $\mathrm{swap}(\mathrm{swap}((a, b)))$. Với một biến $w : A \times B$, có phải $\mathrm{swap}(\mathrm{swap}(w)) \equiv w$ không? Nếu không, hãy đưa ra một đường.
:::

::: exercise exr:mltt-smallest-universe {level=1}
Dùng các quy tắc của @sec:mltt-universes, chỉ ra rằng $\Pi(A : \mathcal{U}_0)\, (A \to A)$ là một kiểu của $\mathcal{U}_1$. Hãy giải thích vì sao các quy tắc không làm cho nó là một kiểu của $\mathcal{U}_0$, và đưa ra một phần tử của nó.
:::

::: exercise exr:mltt-sum-assoc {level=2}
Hãy định nghĩa các ánh xạ theo cả hai chiều giữa $(A + B) + C$ và $A + (B + C)$, và chứng minh rằng cả hai hợp thành đều bằng ánh xạ đồng nhất tại mỗi điểm.
:::

::: exercise exr:mltt-two-sum {level=2}
Hãy làm như vậy cho $\mathbf{2}$ và $\mathbf{1} + \mathbf{1}$. Một trong hai hợp thành cần đến hàm khử của $\mathbf{1}$. Đó là hợp thành nào, và vì sao?
:::

::: exercise exr:mltt-sigma-swap {level=2}
Cho $R(x, y)$ là một kiểu với $x : A$ và $y : B$. Hãy định nghĩa các ánh xạ theo cả hai chiều giữa $\Sigma(x : A)\, \Sigma(y : B)\, R(x, y)$ và $\Sigma(y : B)\, \Sigma(x : A)\, R(x, y)$, và chứng minh rằng cả hai hợp thành đều bằng ánh xạ đồng nhất tại mỗi điểm.
:::

::: exercise exr:mltt-add-laws {level=2}
Chứng minh rằng phép cộng trên $\mathbb{N}$ có tính kết hợp và giao hoán: đưa ra các phần tử của $\Pi(l, m, n : \mathbb{N})\, ((l + m) + n = l + (m + n))$ và của $\Pi(m, n : \mathbb{N})\, (m + n = n + m)$. Hãy dùng @ex:mltt-zero-plus, và trước hết chứng minh rằng $\mathrm{succ}(m) + n = \mathrm{succ}(m + n)$.
:::

::: exercise exr:mltt-int-add {level=2}
Hãy định nghĩa phép cộng $z + w$ trên $\mathbb{Z}$ bằng đệ quy theo $w$. Không cộng gì tại $\mathrm{zero}$, áp dụng $\mathrm{succ}$ $n + 1$ lần tại $\mathrm{pos}(n)$, và áp dụng $\mathrm{pred}$ $n + 1$ lần tại $\mathrm{neg}(n)$. Viết $1 := \mathrm{pos}(0)$. Chứng minh $z + 1 = \mathrm{succ}(z)$ với mỗi $z$. Sau đó chứng minh $1 + z = \mathrm{succ}(z)$ với mỗi $z$, trong đó một bước dùng @prop:mltt-int-successor.
:::

::: exercise exr:mltt-count-forms {level=2 compute=true}
Trong bài tập này, một dạng chuẩn tắc đóng của $\Pi(x : \mathrm{Fin}(3))\, \mathrm{Fin}(2)$ là một bảng trường hợp. Đó là một phép xét trường hợp theo $x$, với một phần tử chuẩn tắc đóng của $\mathrm{Fin}(2)$ trong mỗi trường hợp. Một dạng chuẩn tắc đóng của một kiểu Σ là một cặp dạng chuẩn tắc đóng. Hãy đếm các dạng chuẩn tắc đóng của $\Pi(x : \mathrm{Fin}(3))\, \mathrm{Fin}(2)$ và của $\Sigma(x : \mathrm{Fin}(4))\, \mathrm{Fin}(x)$, trước hết bằng tay rồi bằng một chương trình. Ở đây $x$ trong $\mathrm{Fin}(x)$ được hiểu là tên của nó, một số từ 0 đến 3. Hai kết quả là 8 và 6.
:::

::: exercise exr:mltt-j-from-based {level=2}
Hãy suy ra quy nạp đường từ quy nạp đường có gốc. Cho $C(x, y, p)$ là một động cơ của J với giá trị trong $\mathcal{U}$, và cho $c : \Pi(x : A)\, C(x, x, \mathrm{refl}_x)$. Chỉ dùng @thm:mltt-based-induction, hãy dựng $g : \Pi(x, y : A)\, \Pi(p : x = y)\, C(x, y, p)$ với $g(x, x, \mathrm{refl}_x) \equiv c(x)$.
:::

::: exercise exr:mltt-fin-sum {level=2}
Hãy định nghĩa các ánh xạ theo cả hai chiều giữa $\mathrm{Fin}(m) + \mathrm{Fin}(n)$ và $\mathrm{Fin}(m + n)$ bằng đệ quy theo $n$. Chứng minh rằng cả hai hợp thành đều bằng ánh xạ đồng nhất tại mỗi điểm. Hãy kiểm tra rằng ánh xạ của bạn đưa phần tử có tên $i$ của $\mathrm{Fin}(m)$ tới $i$ và đưa phần tử có tên $j$ của $\mathrm{Fin}(n)$ tới $m + j$.
:::

::: exercise exr:mltt-loop-fails {level=3}
Cho $x : A$ và $q : x = x$. Hãy tìm chính xác bước mà tại đó một chứng minh $q = \mathrm{refl}_x$ bằng quy nạp đường thất bại. Sau đó đặt $r := h(x, x, q)$, đường $(x, \mathrm{refl}_x) = (x, q)$ trong $\Sigma(z : A)\, (x = z)$ lấy từ @eq:mltt-h. Chứng minh rằng ảnh của $r$ qua $\mathrm{pr}_1$ bằng $q$, và giải thích vì sao $r$ không cho một đường $q = \mathrm{refl}_x$.
:::

::: exercise exr:mltt-lean-based {level=2 lean=true}
Trong Lean, hãy phát biểu quy nạp đường có gốc cho `Eq` với một động cơ trong vũ trụ `Sort v` bất kỳ, và chứng minh nó bằng `Eq.rec`. Sau đó kiểm tra quy tắc tính của @thm:mltt-based-induction bằng `rfl`.

```lean
universe u v

def basedInd {α : Sort u} {a : α} (C : (x : α) → a = x → Sort v)
    (c : C a rfl) {x : α} (p : a = x) : C x p :=
  sorry

example {α : Sort u} {a : α} (C : (x : α) → a = x → Sort v) (c : C a rfl) :
    basedInd C c rfl = c := by
  sorry
```
:::

## Cùng trao đổi

- Hãy nói với một người bạn về sự khác nhau giữa $n + 0 \equiv n$ và $0 + n = n$. Bộ kiểm tra tự tìm ra điều nào, và điều kia cần gì?
- Bảng của @sec:mltt-axioms đặt quy tắc η của các hàm ở cột bên trái và quy tắc η của các cặp ở cột bên phải. Bạn có chọn khác đi không? Bộ kiểm tra sẽ được lợi gì, và nó sẽ phải làm gì?
- Vì sao “phép chọn” của @thm:mltt-choice-map không cần tiên đề nào, trong khi tiên đề chọn của lý thuyết tập hợp là một tiên đề?
- *Dạy lại cho người khác.* Giải thích trên bảng đen vì sao quy nạp đường không thể chứng minh rằng mỗi vòng là $\mathrm{refl}$. Viết động cơ mà người ta muốn dùng, và chỉ vào hạng thức không có kiểu đúng. Sau đó vẽ @fig:mltt-j và @fig:mltt-based, và nói vì sao một vòng không có đầu mút tự do.
- Dự án: Tự viết một chương trình liệt kê các dạng chuẩn tắc đóng của các kiểu Π và các kiểu Σ trên $\mathrm{Fin}(n)$ với một họ bất kỳ các kiểu hữu hạn. So sánh nó với gói Go của @exr:mltt-count-forms. Kiểm tra trên mười họ $B$ rằng các số đếm được là tích và tổng của số phần tử của các kiểu $B(k)$. Sau đó đếm các dạng chuẩn tắc đóng của $\Sigma(x : \mathrm{Fin}(3))\, (\mathrm{Fin}(x) \to \mathrm{Fin}(2))$, trong đó một hàm từ $\mathrm{Fin}(x)$ lại là một bảng trường hợp.
