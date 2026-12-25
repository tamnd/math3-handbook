---
title: Một tiêu chuẩn
source: content/F6-category-theory/03-equivalences/04-eqv-criterion.md
source_hash: "9258d021"
translator: agent
reviewed_by: ""
---

Để kiểm tra định nghĩa, ta phải dựng tương đương nghịch đảo $G$ và cả hai đẳng cấu tự nhiên. Mục này chỉ ra rằng hai tính chất của $F$ là đủ. Khi đó $G$, $\eta$ và $\varepsilon$ có được từ một phép chọn.

## Đạt tới mọi vật sai khác đẳng cấu

::: definition def:eqv-essentially-surjective (Tính toàn ánh cốt yếu)
Một hàm tử $F \colon \mathcal{C} \to \mathcal{D}$ là **toàn ánh cốt yếu** khi mỗi vật $Y$ của $\mathcal{D}$ đẳng cấu với $F(X)$ với một vật $X$ nào đó của $\mathcal{C}$.
:::

::: lean def:eqv-essentially-surjective
:::

Một hàm tử toàn ánh trên các vật có tính chất này, và $M \colon \mathrm{Mat}_K \to \mathsf{FinVect}_K$ cũng vậy, dù nó không toàn ánh trên các vật: mỗi $V$ đẳng cấu với $K^{\dim V}$. Phép nhúng phạm trù con đầy của $\mathsf{FinSet}$ gồm các tập $\{0, \dots, n - 1\}$ cũng có tính chất này. Phép nhúng $\mathsf{Ab}$ vào $\mathsf{Grp}$ thì không, vì không có nhóm abel nào đẳng cấu với $S_3$.

Một hàm tử đầy đủ và trung thành cũng phản ánh đẳng cấu.

::: lemma lem:eqv-reflect (Hàm tử đầy đủ và trung thành phản ánh đẳng cấu)
Cho $F$ đầy đủ và trung thành, và cho $f \colon X \to X'$ là một cấu xạ sao cho $F(f)$ là một đẳng cấu. Khi đó $f$ là một đẳng cấu. Vậy $F(X) \cong F(X')$ kéo theo $X \cong X'$.
:::

::: proof
Vì $F$ đầy, $F(f)^{-1} = F(g)$ với một $g \colon X' \to X$ nào đó. Khi đó $F(g \circ f) = 1_{F(X)} = F(1_X)$, và $F$ trung thành, nên $g \circ f = 1_X$. Tương tự, $f \circ g = 1_{X'}$. Với khẳng định thứ hai, một đẳng cấu $F(X) \to F(X')$ có dạng $F(f)$ với một $f$ nào đó, vì $F$ đầy.
:::

::: lean lem:eqv-reflect
:::

## Tiêu chuẩn

::: theorem thm:eqv-criterion (Tiêu chuẩn cho một tương đương)
Một hàm tử $F \colon \mathcal{C} \to \mathcal{D}$ là một phần của một tương đương phạm trù khi và chỉ khi nó đầy đủ và trung thành và toàn ánh cốt yếu.
:::

::: proof
Trước hết, cho $(F, G, \eta, \varepsilon)$ là một tương đương. Mỗi $Y$ đẳng cấu với $F(G(Y))$ qua $\varepsilon_Y$, nên $F$ có tính chất của @def:eqv-essentially-surjective. Cho $f, f' \colon X \to X'$ với $F(f) = F(f')$. Tính tự nhiên của $\eta$ cho $f = \eta_{X'}^{-1} \circ G(F(f)) \circ \eta_X$, và cùng công thức đó cho $f'$. Vậy $f = f'$, và $F$ trung thành. Theo tính đối xứng của @prop:eqv-inverse, $G$ cũng trung thành. Bây giờ cho $g \colon F(X) \to F(X')$, và đặt $f = \eta_{X'}^{-1} \circ G(g) \circ \eta_X$. Tính tự nhiên cho $G(F(f)) = \eta_{X'} \circ f \circ \eta_X^{-1} = G(g)$. Vì $G$ trung thành, $F(f) = g$, nên $F$ đầy.

Ngược lại, cho $F$ đầy đủ và trung thành, và giả sử mỗi vật của $\mathcal{D}$ đẳng cấu với một $F(X)$ nào đó. Với mỗi vật $Y$ của $\mathcal{D}$, ta chọn một vật $G(Y)$ của $\mathcal{C}$ và một đẳng cấu $\varepsilon_Y \colon F(G(Y)) \to Y$. Với $g \colon Y \to Y'$, cấu xạ $\varepsilon_{Y'}^{-1} \circ g \circ \varepsilon_Y \colon F(G(Y)) \to F(G(Y'))$ bằng $F(h)$ với đúng một $h \colon G(Y) \to G(Y')$, và ta đặt $G(g) = h$. Đây là @fig:eqv-criterion. Khi đó
$$ F(G(g') \circ G(g)) = \varepsilon_{Y''}^{-1} \circ g' \circ \varepsilon_{Y'} \circ \varepsilon_{Y'}^{-1} \circ g \circ \varepsilon_Y = F(G(g' \circ g)) , $$
và $F(G(1_Y)) = 1 = F(1_{G(Y)})$. Vì $F$ trung thành, $G$ là một hàm tử. Theo cách dựng, $\varepsilon_{Y'} \circ F(G(g)) = g \circ \varepsilon_Y$, nên $\varepsilon \colon F \circ G \Rightarrow 1_{\mathcal{D}}$ là một đẳng cấu tự nhiên.

Với $X$ trong $\mathcal{C}$, gọi $\eta_X \colon X \to G(F(X))$ là cấu xạ duy nhất thỏa $F(\eta_X) = \varepsilon_{F(X)}^{-1}$. Nó là một đẳng cấu theo @lem:eqv-reflect. Với $f \colon X \to X'$, tính tự nhiên của $\varepsilon$ tại $F(f)$ cho
$$ F(G(F(f)) \circ \eta_X) = F(G(F(f))) \circ \varepsilon_{F(X)}^{-1} = \varepsilon_{F(X')}^{-1} \circ F(f) = F(\eta_{X'} \circ f) . $$
Vì $F$ trung thành, $G(F(f)) \circ \eta_X = \eta_{X'} \circ f$, và $\eta$ là tự nhiên.
:::

::: lean thm:eqv-criterion
:::

::: figure fig:eqv-criterion {fig=f6-eqv-criterion width=0.7}
Cách tiêu chuẩn định nghĩa $G$ trên một cấu xạ $g \colon Y \to Y'$. Các đẳng cấu $\varepsilon_Y$ và $\varepsilon_{Y'}$, vẽ màu nhấn, là các đẳng cấu được chọn. Mũi tên trên cùng $\varepsilon_{Y'}^{-1} \circ g \circ \varepsilon_Y$ bằng $F(h)$ với đúng một $h$, và $G(g)$ chính là $h$ đó. Chương trình lấy phép nhúng $\mathsf{B}S_2$ vào grupoit của @fig:eqv-equivalence, dựng $G$ theo cách này, rồi kiểm tra rằng mỗi $h$ tồn tại và duy nhất, và rằng $G$ là một hàm tử.
:::

## Phép chọn

Chứng minh chọn một vật $G(Y)$ và một đẳng cấu $\varepsilon_Y$ cho mọi vật $Y$ của $\mathcal{D}$. Với một phạm trù nhỏ, đó là tiên đề chọn cho một họ các tập khác rỗng. Với một phạm trù lớn, chẳng hạn $\mathsf{FinVect}_K$, đó là một phép chọn trên một lớp, điều mà cuốn sách này cho phép, như đã giải thích sau chứng minh của @thm:eqv-mat-vect. Các phép chọn khác nhau cho các hàm tử $G$ khác nhau, và @exr:eqv-unique-inverse chỉ ra rằng hai hàm tử bất kỳ trong số đó đẳng cấu tự nhiên với nhau. Vậy tương đương nghịch đảo là duy nhất sai khác một đẳng cấu tự nhiên, và định nghĩa không thể đòi hỏi gì hơn thế.

Định lý cũng nói rằng ma trận của một ánh xạ tuyến tính là một khái niệm chính tắc, sai khác phép chọn đó. Hàm tử $M$ đầy đủ và trung thành theo @prop:fnt-mat-vect, và mỗi không gian $V$ đẳng cấu với $K^{\dim V}$, nên @thm:eqv-criterion cho lại @thm:eqv-mat-vect, với $G$ được dựng từ các cơ sở đã chọn.

## Kiểm tra tiêu chuẩn

Với một hàm tử giữa các phạm trù hữu hạn, cả hai tính chất đều là các phép kiểm tra hữu hạn. Tính đầy và tính trung thành là phép kiểm tra của Chương 2. Với tính chất thứ hai, mỗi vật $y$ của $\mathcal{D}$ cần một vật $x$ và một đẳng cấu $F(x) \to y$.

::: algorithm alg:eqv-check (Một hàm tử có phải là một tương đương không?)
1. kiểm tra xem $F$ có trung thành và đầy hay không, như trong Chương 2
2. với mỗi vật $y$ của $\mathcal{D}$
3. | tìm trong các vật $x$ của $\mathcal{C}$ một cấu xạ $F(x) \to y$ có nghịch đảo
4. | nếu không có, $F$ không phải là một tương đương
5. $F$ là một tương đương khi và chỉ khi nó đầy đủ và trung thành và phép tìm thành công với mọi $y$
:::

::: lean alg:eqv-check
:::

```go file=examples/F6/equiv/equiv.go region=check
faithful, full := functors.FullFaithful(F)
fullyFaithful = faithful && full
essSurj = true
for y := 0; y < F.D.Objects; y++ {
    hit := false
    for x := 0; x < F.C.Objects && !hit; x++ {
        for _, f := range F.D.Hom(F.Ob[x], y) {
            if _, ok := F.D.Inverse(f); ok {
                hit = true // F(x) ≅ y
                break
            }
        }
    }
    if !hit {
        essSurj = false
    }
}
```

Phép thử `TestTwoIsNotEquivalentToOne` lấy hàm tử từ $\mathsf{2}$ đến $\mathsf{1}$. Hàm tử này đạt tới mọi vật, nhưng nó không đầy: tập hom từ $1$ đến $0$ trong $\mathsf{2}$ là rỗng, còn tập hom ảnh của nó có cấu xạ đồng nhất. Vậy $\mathsf{2}$ và $\mathsf{1}$ không tương đương qua hàm tử này, và @exr:eqv-two-one chỉ ra rằng không có hàm tử nào làm được điều đó.

::: check chk:eqv-criterion
1. Có phải mỗi tập đều đẳng cấu với tập nền của một nhóm không? Có phải mỗi nhóm đều đẳng cấu với một nhóm tự do không? Các câu trả lời này nói gì về hàm tử quên $\mathsf{Grp} \to \mathsf{Set}$ và hàm tử nhóm tự do?
2. Phép nhúng phạm trù con đầy của $\mathsf{Ab}$ gồm các nhóm abel hữu hạn có phải là một tương đương lên $\mathsf{Ab}$ không?
3. Cho $F \colon \mathcal{C} \to \mathcal{D}$ đầy đủ và trung thành, và gọi $\mathcal{D}'$ là phạm trù con đầy của $\mathcal{D}$ gồm các vật đẳng cấu với một $F(X)$ nào đó. Chứng minh rằng $F$ cho một tương đương $\mathcal{C} \simeq \mathcal{D}'$.
:::
