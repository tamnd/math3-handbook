---
title: Hàm tử trung thành và hàm tử đầy
source: content/F6-category-theory/02-functors/03-fnt-full-faithful.md
source_hash: "767ef4c7"
translator: agent
reviewed_by: ""
---

Một hàm tử $F \colon \mathcal{C} \to \mathcal{D}$ cho, với mỗi cặp vật $X$ và $Y$, một ánh xạ giữa các tập hom
$$ \mathcal{C}(X, Y) \to \mathcal{D}(F(X), F(Y)) , \qquad f \mapsto F(f) . $$
Một hàm tử có thể làm mất cấu xạ, khi biến hai cấu xạ thành một, và có thể bỏ sót cấu xạ, khi chỉ chạm tới một số cấu xạ giữa các ảnh. Các ánh xạ giữa các tập hom này, mỗi cặp vật một ánh xạ, đo cả hai điều đó.

## Các định nghĩa

::: definition def:fnt-full-faithful (Hàm tử trung thành, hàm tử đầy, hàm tử đầy đủ và trung thành)
Một hàm tử $F \colon \mathcal{C} \to \mathcal{D}$ là

1. một **hàm tử trung thành** khi mỗi ánh xạ $\mathcal{C}(X, Y) \to \mathcal{D}(F(X), F(Y))$ là đơn ánh;
2. một **hàm tử đầy** khi mỗi ánh xạ như vậy là toàn ánh;
3. một **hàm tử đầy đủ và trung thành** khi mỗi ánh xạ như vậy là song ánh.
:::

::: lean def:fnt-full-faithful
:::

Các điều kiện đặt trên các ánh xạ giữa các tập hom, xét từng cặp vật một. Một hàm tử trung thành có thể biến hai vật khác nhau thành một vật, và một hàm tử đầy có thể bỏ sót các vật. Vì vậy một hàm tử trung thành không nhất thiết đơn ánh trên toàn bộ các cấu xạ của $\mathcal{C}$.

::: example ex:fnt-full-faithful (Trung thành và đầy)
1. Các hàm tử quên $\mathsf{Grp} \to \mathsf{Set}$, $\mathsf{Ring} \to \mathsf{Set}$ và $\mathsf{Top} \to \mathsf{Set}$ là trung thành: hai đồng cấu hay hai ánh xạ liên tục có cùng hai đầu và cùng ánh xạ nền thì bằng nhau. Chúng không đầy. Ánh xạ $\mathbb{Z}/2 \to \mathbb{Z}/2$ đổi chỗ $0$ và $1$ không phải là một đồng cấu. Ánh xạ đồng nhất từ $\{0, 1\}$ với tôpô thô đến $\{0, 1\}$ với tôpô rời rạc không liên tục.
2. Phép nhúng $\mathsf{Ab} \to \mathsf{Grp}$ là đầy đủ và trung thành. Một đồng cấu giữa các nhóm abel là một cấu xạ của $\mathsf{Ab}$, vì $\mathsf{Ab}$ là một phạm trù con đầy. Phép nhúng của mọi phạm trù con đầy đều đầy đủ và trung thành.
3. $\pi_0 \colon \mathsf{Top} \to \mathsf{Set}$ không trung thành. Ánh xạ đồng nhất của $[0, 1]$ và ánh xạ hằng với giá trị $0$ là hai ánh xạ khác nhau $[0, 1] \to [0, 1]$. Khoảng này có một thành phần liên thông đường, nên cả hai đều đi đến ánh xạ đồng nhất của một tập một điểm.
4. Hàm tử tự do $\mathsf{Set} \to \mathsf{Vect}_K$ là trung thành và không đầy. Các ánh xạ khác nhau giữa các cơ sở cho các ánh xạ tuyến tính khác nhau. Nhưng với một tập khác rỗng $S$, ánh xạ không $K^{(S)} \to K^{(S)}$ không phải là một ảnh, vì ảnh của một ánh xạ giữa các tập biến mỗi vectơ cơ sở thành một vectơ cơ sở.
:::

Ý đầu tiên của ví dụ có một tên gọi riêng, vì nhiều phạm trù đi kèm một hàm tử như vậy.

::: definition def:fnt-concrete (Phạm trù cụ thể)
Một **phạm trù cụ thể** là một phạm trù $\mathcal{C}$ cùng với một hàm tử trung thành $U \colon \mathcal{C} \to \mathsf{Set}$.
:::

::: lean def:fnt-concrete
:::

Trong một phạm trù cụ thể, các cấu xạ từ $X$ đến $Y$, thông qua $U$, là một số ánh xạ từ $U(X)$ đến $U(Y)$. Điều này làm chính xác cụm từ “tập có cấu trúc” của Chương 1 (@ex:cat-concrete). Mọi phạm trù nhỏ đều là phạm trù cụ thể, theo cách dựng ở ý 2 của @exr:cat-freyd-outline. Freyd đã chứng minh rằng phạm trù đồng luân của các không gian có điểm gốc không phải là phạm trù cụ thể [@freyd1970].

## Ma trận và không gian vectơ

Phạm trù $\mathrm{Mat}_K$ của Chương 1 có các vật là các số $n \ge 0$, và có các ma trận $m \times n$ trên $K$ làm cấu xạ từ $n$ đến $m$ (@def:cat-matrices). Một ma trận tác động lên các vectơ cột, và tác động này là một hàm tử vào $\mathsf{Vect}_K$.

::: proposition prop:fnt-mat-vect (Ma trận là ánh xạ tuyến tính)
Quy tắc biến $n$ thành $K^n$ và biến một ma trận $m \times n$ là $A$ thành ánh xạ tuyến tính $x \mapsto Ax$ từ $K^n$ đến $K^m$ là một hàm tử đầy đủ và trung thành $\mathrm{Mat}_K \to \mathsf{Vect}_K$.
:::

::: proof
Ma trận đơn vị cho ánh xạ đồng nhất, và $(BA)x = B(Ax)$, nên quy tắc này là một hàm tử. Một ánh xạ tuyến tính $T \colon K^n \to K^m$ có dạng $x \mapsto Ax$ với đúng một ma trận $A$: đó là ma trận có các cột là $T(e_1), \dots, T(e_n)$ (A1, @thm:matrix-of-map, chứng minh ở đó đúng trên mọi trường $K$). Vậy mỗi ánh xạ giữa các tập hom là một song ánh.
:::

::: lean prop:fnt-mat-vect
:::

Hàm tử này không phải là một đẳng cấu phạm trù. Một không gian $n$ chiều khác $K^n$, chẳng hạn không gian các đa thức bậc nhỏ hơn $n$, không là ảnh của vật nào. Nhưng mỗi không gian hữu hạn chiều đều đẳng cấu với một ảnh, và Chương 3 chỉ ra rằng điều đó đủ để $\mathrm{Mat}_K$ và các không gian hữu hạn chiều tương đương với nhau.

## Đếm các tập hom

Với các phạm trù hữu hạn, định nghĩa là một phép kiểm tra trên mỗi cặp vật: gom các ảnh của các cấu xạ $x \to y$, rồi so sánh số lượng của chúng với số cấu xạ $x \to y$ và số cấu xạ $F(x) \to F(y)$.

::: algorithm alg:fnt-full-faithful (Một hàm tử có trung thành không? Có đầy không?)
1. với mỗi cặp vật $x, y$ của $\mathcal{C}$
2. | gọi $I$ là tập các $F(f)$ với $f \colon x \to y$
3. | nếu hai cấu xạ $x \to y$ có cùng ảnh, $F$ không trung thành
4. | nếu $I$ có ít phần tử hơn $\mathcal{D}(F(x), F(y))$, $F$ không đầy
:::

::: lean alg:fnt-full-faithful
:::

```go file=examples/F6/functors/functors.go region=faithful
for x := 0; x < C.Objects; x++ {
    for y := 0; y < C.Objects; y++ {
        image := map[int]bool{}
        for _, f := range C.Hom(x, y) {
            if image[F.Mor[f]] {
                faithful = false // two morphisms x → y with the same image
            }
            image[F.Mor[f]] = true
        }
        if len(image) < len(D.Hom(F.Ob[x], F.Ob[y])) {
            full = false // a morphism F(x) → F(y) that is not an image
        }
    }
}
```

Phép thử `TestFullFaithful` kiểm tra hai trường hợp nhỏ. Hàm tử từ cặp song song đến $\mathsf{2}$, biến cả hai mũi tên song song thành mũi tên duy nhất $0 \to 1$, là đầy và không trung thành. Hàm tử từ $\mathsf{2}$ đến cặp song song, biến mũi tên thành một trong hai mũi tên song song, là trung thành và không đầy.

::: check chk:fnt-full-faithful
1. Hàm tử quên $\mathsf{Ring} \to \mathsf{Ab}$ có trung thành không? Có đầy không?
2. Một hàm tử giữa các phạm trù của hai tiền thứ tự luôn trung thành. Vì sao?
3. Hàm tử abel hóa $\mathsf{Grp} \to \mathsf{Ab}$ có trung thành không?
:::
