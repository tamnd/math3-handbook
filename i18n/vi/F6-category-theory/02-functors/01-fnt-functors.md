---
title: Hàm tử
source: content/F6-category-theory/02-functors/01-fnt-functors.md
source_hash: "e83a5285"
translator: agent
reviewed_by: ""
---

Một đồng cấu nhóm bảo toàn phép nhân và phần tử đơn vị. Hàm tử là cùng ý tưởng đó ở một tầng cao hơn: một ánh xạ giữa các phạm trù bảo toàn phép hợp thành và các cấu xạ đồng nhất.

## Định nghĩa

::: definition def:fnt-functor (Hàm tử)
Cho $\mathcal{C}$ và $\mathcal{D}$ là các phạm trù. Một **hàm tử** $F \colon \mathcal{C} \to \mathcal{D}$ gán

1. cho mỗi vật $X$ của $\mathcal{C}$ một vật $F(X)$ của $\mathcal{D}$, và
2. cho mỗi cấu xạ $f \colon X \to Y$ của $\mathcal{C}$ một cấu xạ $F(f) \colon F(X) \to F(Y)$ của $\mathcal{D}$,

sao cho $F(1_X) = 1_{F(X)}$ với mỗi vật $X$, và $F(g \circ f) = F(g) \circ F(f)$ mỗi khi $g \circ f$ xác định.
:::

::: lean def:fnt-functor
:::

Ta thường viết $FX$ và $Ff$ thay cho $F(X)$ và $F(f)$. Hai luật nói rằng $F$ biến mỗi biểu đồ giao hoán của $\mathcal{C}$ thành một biểu đồ giao hoán của $\mathcal{D}$. Một tam giác $h = g \circ f$ đi đến tam giác $F(h) = F(g) \circ F(f)$.

Hai hàm tử sau luôn tồn tại. Hàm tử đồng nhất $1_{\mathcal{C}}$ biến mỗi vật và mỗi cấu xạ thành chính nó. Với một vật $D$ của $\mathcal{D}$, hàm tử hằng với giá trị $D$ biến mỗi vật thành $D$ và mỗi cấu xạ thành $1_D$. Hai hàm tử $F \colon \mathcal{C} \to \mathcal{D}$ và $G \colon \mathcal{D} \to \mathcal{E}$ có hợp thành $G \circ F$, với $(G \circ F)(X) = G(F(X))$ và $(G \circ F)(f) = G(F(f))$. Đó là một hàm tử, vì $G(F(g \circ f)) = G(F(g) \circ F(f)) = G(F(g)) \circ G(F(f))$, và điều tương tự cũng đúng cho các cấu xạ đồng nhất.

## Hàm tử quên và hàm tử tự do

::: example ex:fnt-forgetful (Hàm tử quên)
Một **hàm tử quên** giữ lại một phần cấu trúc của một vật và quên phần còn lại.

1. $U \colon \mathsf{Grp} \to \mathsf{Set}$ biến một nhóm thành tập các phần tử của nó và biến một đồng cấu thành ánh xạ của nó. Các cấu xạ đồng nhất đi đến các ánh xạ đồng nhất, và hợp thành của các đồng cấu là hợp thành của các ánh xạ của chúng.
2. $\mathsf{Ring} \to \mathsf{Ab}$ biến một vành $R$ thành nhóm abel $(R, +)$ và quên phép nhân. Một đồng cấu vành bảo toàn phép cộng, nên nó là một đồng cấu giữa các nhóm cộng.
3. $\mathsf{Top} \to \mathsf{Set}$ quên tôpô, và $\mathsf{Vect}_K \to \mathsf{Ab}$ quên các vô hướng.
4. $\mathsf{Ab} \to \mathsf{Grp}$ quên rằng phép nhân có tính giao hoán. Hàm tử này biến mỗi vật và mỗi cấu xạ thành chính nó, như phép nhúng của một phạm trù con.
:::

Chiều ngược lại khó hơn, vì cấu trúc phải được dựng nên. Một **hàm tử tự do** dựng vật tự do trên một tập.

::: example ex:fnt-free (Hàm tử tự do)
1. Nhóm tự do cho một hàm tử $F \colon \mathsf{Set} \to \mathsf{Grp}$. Một tập $S$ đi đến nhóm $F(S)$ gồm các từ rút gọn trên $S$ (A3, Chương 11). Một ánh xạ $f \colon S \to T$ đi đến đồng cấu $F(f) \colon F(S) \to F(T)$ thay mỗi chữ cái $s$ bằng $f(s)$ rồi rút gọn. Theo tính chất phổ dụng, $F(f)$ là đồng cấu duy nhất trùng với $f$ trên các chữ cái. Các luật hàm tử suy ra từ tính duy nhất này: $F(g) \circ F(f)$ và $F(g \circ f)$ đều trùng với $g \circ f$ trên các chữ cái.
2. Không gian vectơ tự do cho $\mathsf{Set} \to \mathsf{Vect}_K$. Một tập $S$ đi đến không gian $K^{(S)}$ gồm các hàm $S \to K$ bằng không bên ngoài một tập hữu hạn, với cơ sở $e_s$, $s \in S$. Một ánh xạ $f$ đi đến ánh xạ tuyến tính với $e_s \mapsto e_{f(s)}$.
3. Tương tự, nhóm abel tự do $\mathbb{Z}^{(S)}$ cho $\mathsf{Set} \to \mathsf{Ab}$.
:::

Nhóm tự do ở hình (a) của @fig:cat-opening có hai loại mũi tên, các ánh xạ giữa các tập và các đồng cấu. Các hàm tử $F$ và $U$ nối hai loại này với nhau. Chương 6 chỉ ra rằng chúng là một cặp hàm tử liên hợp.

## Các hàm tử từ các cuốn sách trước

::: example ex:fnt-functors (Thêm các hàm tử)
1. *Abel hóa.* Biến một nhóm $G$ thành $G/G'$, thương abel lớn nhất của nó (A3, @prop:hom-abelianization). Một đồng cấu $f \colon G \to H$ biến hoán tử thành hoán tử, nên $f(G') \subseteq H'$, và $f$ cảm sinh $\bar f \colon G/G' \to H/H'$, $gG' \mapsto f(g)H'$. Các luật đúng vì $\bar f$ được tính trên các đại diện. Đây là một hàm tử $\mathsf{Grp} \to \mathsf{Ab}$.
2. *Thành phần liên thông đường.* Biến một không gian $X$ thành tập $\pi_0(X)$ các thành phần liên thông đường của nó (G1, @def:tcon-path-component). Một ánh xạ liên tục $f \colon X \to Y$ biến một đường đi từ $x$ đến $x'$ thành một đường đi từ $f(x)$ đến $f(x')$. Vậy nó biến mỗi thành phần liên thông đường vào trong một thành phần liên thông đường, và cho một ánh xạ $\pi_0(f) \colon \pi_0(X) \to \pi_0(Y)$. Đây là một hàm tử $\pi_0 \colon \mathsf{Top} \to \mathsf{Set}$.
3. *Tập lũy thừa.* Biến một tập $X$ thành tập lũy thừa $\mathcal{P}(X)$ của nó, và biến một ánh xạ $f \colon X \to Y$ thành ánh xạ ảnh trực tiếp $\mathcal{P}(f) \colon S \mapsto f(S)$. Khi đó $\mathcal{P}(g \circ f)(S) = g(f(S))$ và $\mathcal{P}(1_X)(S) = S$. Đây là hàm tử tập lũy thừa hiệp biến $\mathsf{Set} \to \mathsf{Set}$.
4. *Vị nhóm và tiền thứ tự.* Cho $M$ và $N$ là các vị nhóm. Một hàm tử $\mathsf{B}M \to \mathsf{B}N$ biến vật duy nhất thành vật duy nhất, và biến các cấu xạ, tức các phần tử của $M$, thành các phần tử của $N$. Các luật nói rằng $F(1) = 1$ và $F(ab) = F(a) F(b)$. Vậy một hàm tử $\mathsf{B}M \to \mathsf{B}N$ là một đồng cấu vị nhóm. Tương tự, một hàm tử giữa các phạm trù của hai tiền thứ tự là một ánh xạ đơn điệu, như trong @fig:fnt-functor: nếu $x \le y$ thì có một mũi tên $x \to y$, nên có một mũi tên $F(x) \to F(y)$.
:::

## Những gì một hàm tử giữ nguyên

Một hàm tử giữ nguyên mọi đẳng thức giữa các hợp thành. Vì vậy mỗi khái niệm của Chương 1 được định nghĩa bằng một đẳng thức như thế cũng được giữ nguyên.

::: proposition prop:fnt-preserves-iso (Hàm tử bảo toàn đẳng cấu)
Cho $F \colon \mathcal{C} \to \mathcal{D}$ là một hàm tử. Nếu $f \colon X \to Y$ là một đẳng cấu của $\mathcal{C}$ thì $F(f)$ là một đẳng cấu của $\mathcal{D}$, và $F(f)^{-1} = F(f^{-1})$. Vậy $X \cong Y$ kéo theo $F(X) \cong F(Y)$.
:::

::: proof
Ta có $F(f^{-1}) \circ F(f) = F(f^{-1} \circ f) = F(1_X) = 1_{F(X)}$, và tương tự $F(f) \circ F(f^{-1}) = 1_{F(Y)}$.
:::

::: lean prop:fnt-preserves-iso
:::

Mệnh đề này là một phép thử nhanh để thấy hai vật không đẳng cấu. Các không gian $\mathbb{R}$ và $\mathbb{R} \setminus \{0\}$ không đồng phôi, vì $\pi_0$ biến chúng thành các tập có $1$ và $2$ phần tử. Các nhóm $S_3$ và $\mathbb{Z}/6$ không đẳng cấu, vì abel hóa biến chúng thành $\mathbb{Z}/2$ và $\mathbb{Z}/6$. Bài tập bằng Lean ở cuối chương chứng minh mệnh đề này trong Mathlib.

Cùng chứng minh đó cho thấy một hàm tử giữ nguyên các đơn cấu chẻ và các toàn cấu chẻ. Nó không giữ nguyên mọi đơn cấu. Trong phạm trù $\mathsf{2}$, mũi tên $u \colon 0 \to 1$ là một đơn cấu, như mọi mũi tên của một tiền thứ tự. Cho $F \colon \mathsf{2} \to \mathsf{Set}$ biến $0$ thành $\{a, b\}$, biến $1$ thành $\{c\}$ và biến $u$ thành ánh xạ hằng. Đây là một hàm tử, và $F(u)$ không đơn ánh, nên nó không phải là một đơn cấu của $\mathsf{Set}$.

## Kiểm tra một hàm tử

Với các phạm trù hữu hạn, các luật là một phép kiểm tra hữu hạn. Gói `functors` lưu một hàm tử dưới dạng hai danh sách: ảnh của mỗi vật và ảnh của mỗi cấu xạ, viết thành các số trong các bảng của `fincat`.

::: algorithm alg:fnt-check (Một ánh xạ giữa các phạm trù hữu hạn có phải là hàm tử không?)
1. với mỗi cấu xạ $f \colon x \to y$ của $\mathcal{C}$
2. | nếu $F(f)$ không đi từ $F(x)$ đến $F(y)$, trả về “không”
3. với mỗi vật $x$ của $\mathcal{C}$
4. | nếu $F(1_x) \neq 1_{F(x)}$, trả về “không”
5. với mỗi cặp $g, f$ mà $g \circ f$ xác định
6. | nếu $F(g \circ f) \neq F(g) \circ F(f)$, trả về “không”
7. trả về “là một hàm tử”
:::

::: lean alg:fnt-check
:::

```go file=examples/F6/functors/functors.go region=fcheck
for f := range C.Src {
    if D.Src[F.Mor[f]] != F.Ob[C.Src[f]] || D.Tgt[F.Mor[f]] != F.Ob[C.Tgt[f]] {
        return fmt.Errorf("F(%s) does not go from F(source) to F(target)", C.Name(f))
    }
}
for x := 0; x < C.Objects; x++ {
    if F.Mor[C.Id[x]] != D.Id[F.Ob[x]] {
        return fmt.Errorf("F does not send the identity of %d to an identity", x)
    }
}
for g := range C.Src {
    for f := range C.Src {
        if gf := C.Comp[g][f]; gf != fincat.None && F.Mor[gf] != D.Comp[F.Mor[g]][F.Mor[f]] {
            return fmt.Errorf("F(%s ∘ %s) is not F(%s) ∘ F(%s)", C.Name(g), C.Name(f), C.Name(g), C.Name(f))
        }
    }
}
```

Phép thử `TestMonotoneMapIsAFunctor` dựng hàm tử của @fig:fnt-functor và kiểm tra nó. Phép thử `TestBrokenFunctor` biến cặp song song thành chính nó, biến cấu xạ đồng nhất của vật $1$ thành cấu xạ đồng nhất của $0$, và thấy phép kiểm tra thất bại. Cấu xạ đó không đi từ $F(1)$ đến $F(1)$. Với các phạm trù có $m$ cấu xạ, phép kiểm tra cần khoảng $m^2$ bước.

::: check chk:fnt-functors
1. Hàm tử abel hóa làm gì với đồng cấu $S_3 \to \{\pm 1\}$ biến mỗi hoán vị thành dấu của nó?
2. Cho $F \colon \mathsf{B}(\mathbb{Z}, +) \to \mathsf{B}(\mathbb{Z}, +)$ biến $n$ thành $3n$. Hỏi $F$ có phải là một hàm tử không? Còn $n \mapsto n + 1$ thì sao?
3. Hãy dùng $\pi_0$ để chỉ ra rằng đường tròn và hình số tám không đồng phôi với không gian gồm hai đường tròn rời nhau.
:::
