---
title: "Bao nội xạ"
source: content/A10-homological-algebra/03-resolutions/08-resl-hulls.md
source_hash: "93dd3c4d"
translator: agent
reviewed_by: ""
---

## Mở rộng cốt yếu

Ta tìm môđun nội xạ nhỏ nhất chứa một môđun $M$ đã cho. Cho $R$ là một vành. Mọi môđun đều là $R$-môđun trái.

::: definition def:resl-essential (Mở rộng cốt yếu, bao nội xạ) {lean="none: Mathlib không có bao nội xạ của các môđun"}
Cho $M$ là một môđun con của $E$. Môđun $E$ là một **mở rộng cốt yếu** của $M$ khi $X \cap M \neq 0$ với mọi môđun con $X \neq 0$ của $E$. Một **bao nội xạ** của $M$ là một mở rộng cốt yếu của $M$ đồng thời là một môđun nội xạ.
:::

::: lemma lem:resl-essential (Ba dạng) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Cho $M \subseteq E$ là các môđun. Các khẳng định sau tương đương.

1. $E$ là một mở rộng cốt yếu của $M$.
2. Với mỗi $e \in E$ với $e \neq 0$ có một $r \in R$ với $re \in M$ và $re \neq 0$.
3. Mỗi đồng cấu $g\colon E \to X$ là đơn ánh trên $M$ thì là đơn ánh.

Nếu $E$ là một mở rộng cốt yếu của $M$ và $E'$ là một mở rộng cốt yếu của $E$, thì $E'$ là một mở rộng cốt yếu của $M$.
:::

::: proof
*1 suy ra 2.* Áp dụng 1 cho $X = Re$. *2 suy ra 3.* Nếu $e \in \ker g$ khác $0$, lấy $r$ từ 2. Khi đó $re \in M$ khác $0$ và $g(re) = 0$. *3 suy ra 1.* Cho $X \cap M = 0$. Khi đó $E \to E/X$ là đơn ánh trên $M$, nên nó là đơn ánh và $X = 0$. Khẳng định cuối cùng được suy ra từ 1: với $X \neq 0$ trong $E'$, trước hết $X \cap E \neq 0$, rồi $X \cap E \cap M \neq 0$.
:::

Ví dụ, $\mathbb{Q}$ là một mở rộng cốt yếu của $\mathbb{Z}$, vì $b \cdot \tfrac{a}{b} = a$. Không có môđun nội xạ $M$ nào có một mở rộng cốt yếu $E \neq M$: ta có $E = M \oplus X$ theo @prop:injf-injective-forms, và $X \cap M = 0$.

## Bao

::: theorem thm:resl-hull (Sự tồn tại và tính duy nhất của bao nội xạ) {lean="none: chứng minh cần bao nội xạ của các môđun, mà Mathlib không có"}
Cho $M$ là một môđun.

1. $M$ có một bao nội xạ.
2. Cho $E$ là một bao nội xạ của $M$, và cho $M \subseteq I$ với $I$ nội xạ. Có một đồng cấu $E \to I$ là đồng nhất trên $M$. Mỗi đồng cấu như vậy là đơn ánh, và ảnh của nó là một hạng tử trực tiếp của $I$.
3. Hai bao nội xạ $E$ và $E'$ của $M$ đẳng cấu với nhau qua một đẳng cấu là đồng nhất trên $M$.
:::

::: proof
*Phần 1.* Chọn một môđun nội xạ $J$ chứa $M$ (@thm:injf-enough-injectives). Xét các môđun con của $J$ là mở rộng cốt yếu của $M$. Hợp của một xích các môđun con đó lại là một môđun con như vậy, theo dạng 2 của @lem:resl-essential. Vậy theo bổ đề Zorn có một môđun con tối đại $E$. Ta chỉ ra rằng $E$ là một hạng tử trực tiếp của $J$.

Cũng theo bổ đề Zorn, có một môđun con $N \subseteq J$ tối đại với $N \cap E = 0$. Ánh xạ $E \to J/N$ là đơn ánh, và ta khẳng định rằng $J/N$ là một mở rộng cốt yếu của ảnh của nó. Một môđun con khác không của $J/N$ là $N'/N$ với $N' \supsetneq N$. Theo cách chọn $N$ có $e \neq 0$ trong $N' \cap E$, và ảnh của nó là một phần tử khác không của $N'/N$ và của ảnh của $E$.

Vì $J$ là nội xạ, phép nhúng $E \to J$ mở rộng được thành $g\colon J/N \to J$. Nó là đơn ánh trên ảnh của $E$, nên nó là đơn ánh theo dạng 3 của @lem:resl-essential. Khi đó $g(J/N) \subseteq J$ là một mở rộng cốt yếu của $E$, và do đó của $M$. Vì $E$ là tối đại, $g(J/N) = E$. Hợp thành $J \to J/N \xrightarrow{g} E$ là đồng nhất trên $E$. Vậy $E$ là một hạng tử trực tiếp của $J$, và nó là nội xạ.

*Phần 2.* Phép nhúng $M \to I$ mở rộng được lên $E$, vì $I$ là nội xạ. Một mở rộng bất kỳ của nó là đơn ánh trên $M$, nên là đơn ánh trên $E$. Ảnh của nó là nội xạ, nên là một hạng tử trực tiếp (@prop:injf-injective-forms).

*Phần 3.* Phần 2 cho $h\colon E \to E'$, đơn ánh, với $E' = h(E) \oplus X$. Bây giờ $X \cap M \subseteq X \cap h(E) = 0$. Vì $E'$ là một mở rộng cốt yếu của $M$, $X = 0$ và $h$ là một đẳng cấu.
:::

Ta viết $E(M)$ cho một bao nội xạ của $M$. Theo phần 2 nó là một môđun nội xạ nhỏ nhất chứa $M$. Đẳng cấu trong phần 3 không duy nhất, như ví dụ tiếp theo cho thấy.

::: example ex:resl-hulls (Bao của các nhóm abel)
1. $E(\mathbb{Z}) = \mathbb{Q}$, vì $\mathbb{Q}$ chia được và là một mở rộng cốt yếu của $\mathbb{Z}$. Theo cùng cách, bao của một miền iđêan chính, xem là một môđun trên chính nó, là trường các thương của nó.
2. Cho $p$ là một số nguyên tố. Nhóm Prüfer $\mathbb{Z}(p^\infty)$ chia được, và các nhóm con thực sự của nó là các $H_k \cong \mathbb{Z}/p^k$ lập thành một xích (@prop:injf-prufer). Vậy mỗi nhóm con khác không chứa $H_1$. Do đó $E(\mathbb{Z}/p) = \mathbb{Z}(p^\infty)$, và đây cũng là bao của mọi $\mathbb{Z}/p^k$ với $k \geq 1$. @fig:resl-hull cho thấy trường hợp $p = 2$.
3. Phép nhân với $3$ là một tự đẳng cấu của $\mathbb{Z}(2^\infty)$: nó là một tự đẳng cấu của mỗi $H_k$. Nó là đồng nhất trên $H_1 = \{0, \tfrac12\}$, nhưng không là đồng nhất trên $H_2$. Vậy bao của $\mathbb{Z}/2$ có nhiều hơn một đẳng cấu là đồng nhất trên $\mathbb{Z}/2$.
:::

::: figure fig:resl-hull {fig=a10-resl-hull width=0.95}
Bao nội xạ của $\mathbb{Z}/2$ dưới dạng một xích các nhóm cyclic. Các chấm của $H_k$ là các bội của $1/2^k$ modulo $1$. Các chấm có màu là $H_1 \cong \mathbb{Z}/2$, và mọi nhóm con khác không đều chứa chúng.
:::

## Giải thức nội xạ tối tiểu

Một giải thức nội xạ $I$ của $M$ là một *giải thức nội xạ tối tiểu* khi $I^0$ là một bao nội xạ của $M$ và mỗi $I^n$ với $n \geq 1$ là một bao nội xạ của ảnh của $I^{n-1} \to I^n$. Ta được một giải thức như vậy bằng $I^0 = E(M)$, $I^1 = E(I^0/M)$, và cứ thế.

::: proposition prop:resl-minimal-injective (Mỗi giải thức chứa giải thức tối tiểu) {lean="none: phát biểu dùng bao nội xạ của các môđun, mà Mathlib không có"}
Cho $I$ là một giải thức nội xạ tối tiểu của $M$, và cho $J$ là một giải thức nội xạ bất kỳ của $M$. Khi đó $J \cong I \oplus T$ với một phức co rút được $T$ các môđun nội xạ. Nói riêng, hai giải thức nội xạ tối tiểu của $M$ đẳng cấu với nhau, và độ dài của $I$ là $\operatorname{id} M$.
:::

@exr:resl-minimal-summand yêu cầu chứng minh.

::: example ex:resl-minimal-injective (Hai giải thức tối tiểu)
Giải thức $0 \to \mathbb{Z} \to \mathbb{Q} \to \mathbb{Q}/\mathbb{Z} \to 0$ là tối tiểu: $\mathbb{Q}$ là bao của $\mathbb{Z}$, và $\mathbb{Q}/\mathbb{Z}$ là nội xạ, nên nó là bao của chính nó. Giải thức tối tiểu của $\mathbb{Z}/2$ là $0 \to \mathbb{Z}/2 \to \mathbb{Z}(2^\infty) \xrightarrow{2} \mathbb{Z}(2^\infty) \to 0$. Giải thức $\mathbb{Q}/\mathbb{Z} \xrightarrow{2} \mathbb{Q}/\mathbb{Z}$ của @ex:resl-z-injective là tổng của giải thức này và các phức $\mathbb{Z}(p^\infty) \xrightarrow{2} \mathbb{Z}(p^\infty)$ với các số nguyên tố lẻ $p$. Trên các phức đó, phép nhân với $2$ là một đẳng cấu, nên chúng co rút được.
:::

Một *phủ xạ ảnh* của $M$ là một toàn cấu $f\colon P \to M$ từ một môđun xạ ảnh, sao cho không có môđun con $X \neq P$ nào có $f(X) = M$. Đây là đối ngẫu của dạng 3 trong @lem:resl-essential. Nhóm $\mathbb{Z}/2$ không có phủ xạ ảnh trên $\mathbb{Z}$, và chỉ những vành đặc biệt mới cho mọi môđun một phủ xạ ảnh (@exr:resl-perfect).

::: check chk:resl-hulls
1. Bao nội xạ của $\mathbb{Z}/12$ trên $\mathbb{Z}$ là gì?
2. $\mathbb{Q}/\mathbb{Z}$ có là một bao nội xạ của tổng trực tiếp các $\mathbb{Z}/p$ trên mọi số nguyên tố $p$ không?
3. $\mathbb{R}$ có là một bao nội xạ của $\mathbb{Z}$ không?
:::
